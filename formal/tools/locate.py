"""Find the declarations linked in formal/links/ in a checkout of a Lean library,
and write formal/data/<source>.json: for each, where it is (its file, its module, the
line of its name and the lines of its code), its kind, Mathlib's own cross-references
(@[wikidata ...], @[stacks ...]) and, for Mathlib, the entries of its lists of
theorems that name it. ModernMath copies none of the library's code: the sites link to
the declaration's documentation and to its source at the pinned commit
(formal/sources.yaml), from these locations.

    git clone --filter=blob:none --sparse https://github.com/leanprover-community/mathlib4 m
    git -C m checkout <commit in formal/sources.yaml>
    git -C m sparse-checkout set Mathlib
    python3 formal/tools/locate.py m            # Mathlib
    python3 formal/tools/locate.py m <source>   # another Lean library of sources.yaml

It reads the source as text: it tells code from comments, strings and quotations, follows
`namespace`, `section` and `mutual` blocks, and finds a declaration by the name it is
declared with. Its lines go from its docstring, attributes or modifiers to its last line
of code, as in Lean's own records (the .ilean files of a compiled library). The lists of
theorems (docs/100.yaml and docs/1000.yaml) are read from the checkout's commit with
`git show`, so the sparse checkout need not include them. The Lean extraction
(formal/lean/, run by .github/workflows/formal.yml) adds what needs Lean itself: the axioms
the proof uses, and the dependencies.
"""
import bisect
import concurrent.futures
import functools
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

KEYWORDS = ("theorem", "lemma", "def", "abbrev", "instance", "structure", "class",
            "inductive", "irreducible_def", "opaque", "alias")
MODIFIERS = r"(?:(?:private|public|protected|noncomputable|partial|unsafe|nonrec|scoped|meta)(?:\s+|$))*"
# Attributes @[...], whose brackets may hold two levels of others.
ATTRS = r"^(?:@\[(?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\])*\]\s*)*"
HEAD = ATTRS + r"(?P<mods>" + MODIFIERS + r")(?P<kw>" + "|".join(KEYWORDS) + r")"
# The name stops before the universes in `inductive BinaryTree.{u} (α : Type u)`.
DECL = re.compile(HEAD + r"\s+(?:\(priority\s*:=\s*[^)]*\)\s+)?(?P<name>[^\s:({\[⦃]+?)(?=\.\{|[\s:({\[⦃]|$)")
# What may be a declaration, in a comment or not: a quick look at a file before scan().
NAMED = re.compile(r"\b(?:" + "|".join(KEYWORDS) + r")\s+(?:\(priority\s*:=\s*[^)]*\)\s+)?([^\s:({\[⦃]+?)(?=\.\{|[\s:({\[⦃]|$)")
# A declaration, with or without a name (an `instance`, an `example`).
DECL_START = re.compile(HEAD[:-1] + r"|example)(?=[\s:({\[⦃]|$)")
# A line that ends after the keyword: in Mathlib's style a name that does not fit on the
# same line stands on the next one.
NAMELESS = re.compile(HEAD + r"$")
# A line of attributes or modifiers only, such as `noncomputable`: it belongs to the
# declaration below it.
DETACHED = re.compile(ATTRS + r"(?P<mods>" + MODIFIERS + r")$")
# A command that opens or closes a scope: `namespace N`, `section [N]` (possibly
# `@[expose] public noncomputable meta section`), `end [N]`, or `mutual`, whose block
# ends with a bare `end`.
SCOPE = re.compile(ATTRS + r"(namespace|end|mutual|(?:(?:public|noncomputable|meta)\s+)*section)(?=\s|$)\s*(\S+)?")
# At the left margin every line begins a command, whatever its name, unless it begins as
# CONTINUES says or the line above ends as UNFINISHED says.
CONTINUES = re.compile(r"\|(?=\s)|(?:termination_by|decreasing_by|where|deriving(?!\s+instance)|with|by)\b|[()\[\]{}⦃⦄⟨⟩·\"]")
UNFINISHED = re.compile(r"(?::=|:|=>|↦|<\||,|(?<!\S)(?:by|from|then|else|do))$")
# A note whose text, a docstring, begins on the next line.
NOTE_LINE = re.compile(r"(?:#adaptation_note|library_note\b(?:(?!/--).)*)$")
# Other commands that may be indented, as far as the declaration above them or less.
OTHER = re.compile(r"(?:#\w+|(?:export|open|variable|universe|attribute|set_option|syntax|macro|macro_rules|"
                   r"notation3?|infix[lr]?|prefix|postfix|axiom|import|include|omit|add_decl_doc|"
                   r"declare_syntax_cat|elab|local|scoped|deriving\s+instance)\b)")

OPEN, CLOSE = "([{⦃⟨", ")]}⦄⟩"
# What a Lean file is made of besides plain code: comments, strings (r#"..."# are raw),
# characters, names in «...», and brackets.
TOKEN = re.compile(r"""/-|--[^\n]*|(?<![\w'])r(?P<hash>\#*)"|"|«[^»\n]*»|[(\[{⦃⟨)\]}⦄⟩]"""
                   r"""|(?<![\w'])'(?:\\u[0-9a-fA-F]{4}|\\x[0-9a-fA-F]{2}|\\.|[^\\'\n])'""")
COMMENT = re.compile(r"/-|-/")
STRING_REST = re.compile(r'(?:[^"\\]|\\.)*"', re.S)
NOT_NEWLINE = re.compile(r"[^\n]")


@functools.lru_cache(maxsize=2)
def scan(text):
    """What is code in the text of a Lean file: (code, inside, docs). code is its lines with
    the comments blanked out, and with `_` for what strings, characters and «names» say, so
    that each character of code keeps its place; inside is the set of the lines that begin
    in a bracket or a string opened above, where no command begins; docs has the docstrings
    that no code precedes on their line, first line -> last line: not that of a
    `@[to_additive /-- ... -/]`.
    Comments nest. A comment or string that is never closed is passed over, and so is a
    bracket without its pair: one oddity does not hide the rest of the file."""
    out, spans, docs, opened = [], [], [], []
    done = k = 0
    while (m := TOKEN.search(text, k)):
        start, k = m.span()
        token, blank = m.group(), ""
        if token == "/-":
            end, depth = k, 1
            while depth and (c := COMMENT.search(text, end)):
                depth += 1 if c.group() == "/-" else -1
                end = c.end()
            if not depth:
                k, blank = end, " "
                if text.startswith("/--", start):
                    docs.append((start, k))
        elif token.startswith("--"):
            blank = " "
        elif token == '"':
            if (rest := STRING_REST.match(text, k)):
                k, blank = rest.end(), "_"
                spans.append((start, k))
        elif token.endswith('"') and token.startswith("r"):
            end = text.find('"' + m.group("hash"), k)
            if end >= 0:
                k, blank = end + 1 + len(m.group("hash")), "_"
                spans.append((start, k))
        elif token in OPEN:
            opened.append((token, start))
        elif token in CLOSE:
            pair = OPEN[CLOSE.index(token)]
            at = next((j for j in reversed(range(len(opened))) if opened[j][0] == pair), None)
            if at is not None:
                spans.append((opened[at][1], k))
                del opened[at:]
        else:
            blank = "_"
        if blank:
            out += text[done:start], NOT_NEWLINE.sub(blank, text[start:k])
            done = k
    out.append(text[done:])
    starts = [0] + [m.end() for m in re.finditer("\n", text)]

    def line_of(pos):
        return bisect.bisect_right(starts, pos) - 1

    inside = {i for a, b in spans for i in range(line_of(a) + 1, line_of(b - 1) + 1)}
    code = "".join(out).split("\n")
    first_on_line = {line_of(a): line_of(b - 1) for a, b in docs
                     if line_of(a) not in inside and not code[line_of(a)][:a - starts[line_of(a)]].strip()}
    return code, inside, first_on_line


def commands(lines):
    """The commands of a Lean file, in order, each as (i, first, text, code): i is the index
    of its line, and first that of the docstring, attributes or modifiers above it, if any;
    text is that line, joined to the attributes and modifiers above it and, if it ends before
    the name, to the next line; code is the same text as scan() gives it, each character in
    its place."""
    code, inside, docs = scan("\n".join(lines))

    def piece(j):
        start = len(code[j]) - len(code[j].lstrip())
        return lines[j][start:len(code[j].rstrip())], code[j].strip()

    first, above, indent, last = None, ("", ""), 0, ""
    i = -1
    while i + 1 < len(code):
        i += 1
        if i in docs and not (i and NOTE_LINE.match(lines[i - 1].rstrip())):
            first, above = i, ("", "")  # it comes before the attributes and the modifiers
        here = piece(i)
        if not here[1]:
            continue
        if i in inside:
            last = here[1]
            continue
        margin = len(code[i]) - len(code[i].lstrip())
        start = i if first is None else first
        while here[1].startswith("@[") and i + 1 in inside:  # attributes over several lines
            i += 1
            here = tuple(f"{a} {b}" for a, b in zip(here, piece(i)))
        here = tuple(a + b for a, b in zip(above, here))
        if DETACHED.match(here[1]):  # `last` is no longer the line above
            first, above, last = start, tuple(a + " " for a in here), ""
            continue
        own = here[1][len(above[1]):]
        if (DECL_START.match(here[1]) or SCOPE.match(here[1])
                or margin <= indent and OTHER.match(own)
                or not margin and not CONTINUES.match(own) and not UNFINISHED.search(last)):
            if NAMELESS.match(here[1]) and i + 1 < len(code):
                here = tuple(f"{a} {b}" for a, b in zip(here, piece(i + 1)))
            yield i, start, *here
            indent = margin
        first, above, last = None, ("", ""), own


def declarations(path):
    """(full name, kind, line index, exported) of every named declaration of a Lean file.
    In a file of the module system (one that starts with `module`), a declaration is
    exported, that is visible to other files and in the documentation, only inside a
    `public section` or when marked `public`.

    It follows the scopes as Lean does: `namespace A.B` and `section A.B` open a scope for
    each component of the name and `end A.B` closes as many; a bare `end` closes one, an
    anonymous section or a `mutual` block. Declarations may be indented, as in a `mutual`
    block; what stands in a comment, a string or a quotation `(command| ...) is none."""
    lines = path.read_text(encoding="utf-8").splitlines()
    is_module = next((s for s in map(str.split, scan("\n".join(lines))[0]) if s), [""])[0] == "module"
    stack, out = [], []
    for i, _, text, code in commands(lines):
        m = SCOPE.match(code)
        if m:
            what, name = m.group(1), text[slice(*m.span(2))] if m.group(2) else ""
            parts = name.split(".")
            if what == "namespace":
                stack += [("ns", p) for p in parts]
            elif what == "mutual":
                stack.append(("mutual", ""))
            elif what == "end":
                del stack[max(len(stack) - len(parts), 0):]
            else:
                stack += [("pub" if "public" in what else "sec", p) for p in parts]
            continue
        m = DECL.match(code)
        if not m:
            continue
        name = text[slice(*m.span("name"))]
        if name.startswith("_root_."):
            full = name[len("_root_."):]
        else:
            ns = ".".join(n for kind, n in stack if kind == "ns" and n)
            full = f"{ns}.{name}" if ns else name
        mods = m.group("mods").split()
        exported = (not is_module or "public" in mods or any(k == "pub" for k, _ in stack)) \
            and "private" not in mods
        out.append((full, m.group("kw"), i, exported))
    return lines, out


# A line that starts with a `|` and a space, at the left margin or indented as in
# Mathlib's style: an alternative of a definition by pattern matching, or a constructor
# of an `inductive` declared without `where`. An absolute value `|x|` (Mathlib's
# notation allows no space after its `|`), `|>.` and `||` do not start such a line.
ALT = re.compile(r"\n[ \t]*\|(?=\s)")
# The alternatives that follow a `match`, or a `fun` that matches, in the statement
# itself belong to that term (Lean's parser gives them to it too).
TERM_ALTS = re.compile(r"match\b|(?:fun|λ)\s*\|(?=\s)")
WHERE = re.compile(r"where\b")


@functools.lru_cache(maxsize=2)
def command_lines(text):
    """The line indices of the commands of a file, and the first lines of each (commands())."""
    found = [(i, first) for i, first, _, _ in commands(text.split("\n"))]
    return [i for i, _ in found], [first for _, first in found]


def excerpt(lines, i):
    """The docstring of the declaration at line i, its statement (up to its `:=`,
    `where` or first match alternative outside brackets), its last line, its attributes
    and its first line (that of its docstring, attributes or modifiers, if any)."""
    code, _, docs = scan("\n".join(lines))
    at, firsts = command_lines("\n".join(lines))
    n = at.index(i)
    first = firsts[n]
    doc = ""
    if first in docs:
        doc = "\n".join(lines[first:docs[first] + 1])
        doc = doc[doc.index("/--") + 3:doc.rindex("-/")].strip()
    # The declaration ends with the last line of code before the next command and its
    # docstring, attributes and modifiers.
    last = (firsts[n + 1] if n + 1 < len(at) else len(lines)) - 1
    while last > i and not code[last].strip():
        last -= 1
    text = "\n".join(code[i:last + 1])
    head = " ".join(filter(None, map(str.strip, code[first:i + 1])))
    m = DECL_START.match(head)
    attrs = head[:m.start("mods")] if m else ""
    depth, k, stop, term_alts = 0, 0, len(text), False
    while k < len(text):
        c = text[k]
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth -= 1
        elif depth == 0:
            if text.startswith(":=", k) or (not term_alts and ALT.match(text, k)):
                stop = k
                break
            if k == 0 or not (text[k - 1].isalnum() or text[k - 1] in "_.'"):
                if WHERE.match(text, k):
                    stop = k
                    break
                term_alts = term_alts or bool(TERM_ALTS.match(text, k))
        k += 1
    return doc, "\n".join(lines[i:last + 1])[:stop].rstrip(), last, attrs, first


def choose(name, places):
    """Of the places (file, line, exported, ...) where a name is declared, the one that other
    files see: a private declaration may have the name of a public one. Two that are equally
    visible stop the run, since the source read as text does not tell which is meant."""
    seen = [p for p in places if p[2]] or places
    if len(seen) > 1:
        sys.exit(f"{name} is declared more than once: " + ", ".join(f"{p[0]}:{p[1]}" for p in seen))
    return seen[0]


NOTE = ("Where the declarations linked in formal/links/ are in the source of {name} at this "
        "commit, for the links to them; ModernMath copies none of their code.")


def header(lines):
    text = "\n".join(lines[:12])
    c = re.search(r"Copyright \(c\) (.*?)\.? All rights reserved", text)
    a = re.search(r"Authors?: (.*)", text)
    return (c.group(1).strip() if c else ""), (a.group(1).strip() if a else "")


def list_entries(texts):
    """The entries of a library's lists of theorems that name a declaration:
    decl -> [[list, id, title]], from texts, list name -> the YAML text of the list
    (Mathlib's docs/100.yaml and docs/1000.yaml)."""
    import yaml
    out = {}
    for name, text in texts.items():
        for key, entry in (yaml.safe_load(text) or {}).items():
            entry = entry or {}
            decls = entry.get("decls") or entry.get("decl") or []
            for d in decls if isinstance(decls, list) else [decls]:
                out.setdefault(d, []).append([name, str(key), entry.get("title", "")])
    return out


def lists_at(repo, src):
    """list_entries() of the lists of src (formal/sources.yaml, key lists), read from the
    commit of the checkout repo."""
    texts = {}
    for name in src.get("lists") or {}:
        texts[name] = subprocess.run(["git", "-C", str(repo), "show", f"HEAD:docs/{name}.yaml"],
                                     capture_output=True, text=True, encoding="utf-8",
                                     check=True).stdout
    return list_entries(texts)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    repo = Path(sys.argv[1])
    name = sys.argv[2] if len(sys.argv) == 3 else "mathlib"
    src = formal.sources()[name]
    head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True,
                          text=True, check=True).stdout.strip()
    if head != src["commit"]:
        sys.exit(f"The checkout is at {head}, but formal/sources.yaml pins {src['commit']}.")
    wanted = sorted({d for ls in formal.links().values() for l in ls if l["source"] == name
                     for d in l["decls"]})
    # Only the files that seem to declare a name with a wanted last component are read closely.
    shorts = {w.rsplit(".", 1)[-1] for w in wanted}
    top = repo / "Mathlib" if name == "mathlib" else repo
    files = []
    for folder, below, inside in os.walk(top):
        if ".lake" in below:
            below.remove(".lake")  # the libraries that this one uses
        files += [(Path(folder) / f).relative_to(repo).as_posix() for f in inside if f.endswith(".lean")]
    listed = lists_at(repo, src)
    places = {}
    wanted_names = set(wanted)

    def may_declare(rel):
        text = (repo / rel).read_text(encoding="utf-8")
        return any(n.rsplit(".", 1)[-1] in shorts for n in NAMED.findall(text))

    files.sort()
    with concurrent.futures.ThreadPoolExecutor(16) as pool:  # most of the time goes into opening them
        near = list(pool.map(may_declare, files))
    for rel in (f for f, yes in zip(files, near) if yes):
        lines, decls = declarations(repo / rel)
        for full, kind, i, exported in decls:
            if full in wanted_names:
                _, _, end, attrs, first = excerpt(lines, i)
                places.setdefault(full, []).append((rel, i + 1, exported, kind, first + 1, end + 1, attrs))
    found = {}
    for full in places:
        rel, line, exported, kind, start, end, attrs = choose(full, places[full])
        found[full] = dict(file=rel, module=rel[:-5].replace("/", "."), line=line, end=end,
                           start=start, kind=kind)
        if full in listed:
            found[full]["lists"] = listed[full]
        # Mathlib's own cross-references: @[wikidata Q...] and @[stacks TAG].
        wd = re.findall(r"\bwikidata\s+(Q\d+)", attrs)
        st = re.findall(r"\bstacks\s+([0-9A-Z]{4})", attrs)
        if wd:
            found[full]["wikidata"] = wd
        if st:
            found[full]["stacks"] = st
        if not exported:
            found[full]["exported"] = False
    missing = [w for w in wanted if w not in found]
    out = dict(source=name, commit=src["commit"], note=NOTE.format(name=src["name"]),
               declarations={k: found[k] for k in sorted(found)})
    path = formal.FORMAL / "data" / f"{name}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(found)} of {len(wanted)} declarations located, in {path}")
    if missing:
        sys.exit("Not found (check the name and namespace): " + ", ".join(missing))


if __name__ == "__main__":
    main()
