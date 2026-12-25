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

It reads the source as text: it follows `namespace`, `section` and `mutual` blocks, and
finds a declaration by the name it is declared with. The lists of theorems (docs/100.yaml
and docs/1000.yaml) are read from the checkout's commit with `git show`, so the sparse
checkout need not include them. The Lean extraction (formal/lean/, run by
.github/workflows/formal.yml) adds what needs Lean itself: the axioms the proof uses, and
the dependencies.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

KEYWORDS = ("theorem", "lemma", "def", "abbrev", "instance", "structure", "class",
            "inductive", "irreducible_def", "opaque", "alias")
# The name stops before the universes in `inductive BinaryTree.{u} (α : Type u)`.
DECL = re.compile(
    r"^(?:@\[.*?\]\s*)*(?P<mods>(?:(?:private|public|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*)"
    r"(?P<kw>" + "|".join(KEYWORDS) + r")\s+(?:\(priority\s*:=\s*[^)]*\)\s+)?(?P<name>[^\s:({\[⦃]+?)(?=\.\{|[\s:({\[⦃]|$)")
# A line that ends after the keyword: in Mathlib's style a name that does not fit on the
# same line stands on the next one.
NAMELESS = re.compile(r"^(?:@\[.*?\]\s*)*(?:(?:private|public|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*"
                      r"(?:" + "|".join(KEYWORDS) + r")$")
# A command that opens or closes a scope: `namespace N`, `section [N]` (possibly
# `@[expose] public noncomputable meta section`), `end [N]`, or `mutual`, whose block
# ends with a bare `end`. The name, if any, stops before a `--` comment.
SCOPE = re.compile(r"^(?:@\[.*?\]\s*)*(namespace|end|mutual|(?:(?:public|noncomputable|meta)\s+)*section)"
                   r"\b\s*([^\s-]\S*)?")


def declarations(path):
    """(full name, kind, line index, exported) of every named declaration of a Lean file.
    In a file of the module system (one that starts with `module`), a declaration is
    exported, that is visible to other files and in the documentation, only inside a
    `public section` or when marked `public`.

    It follows the scopes as Lean does: `namespace A.B` and `section A.B` open a scope for
    each component of the name and `end A.B` closes as many; a bare `end` closes one, an
    anonymous section or a `mutual` block. Block comments nest."""
    lines = path.read_text(encoding="utf-8").splitlines()
    is_module = any(l.strip() == "module" for l in lines[:20])
    stack, out, depth = [], [], 0
    for i, line in enumerate(lines):
        s = line.strip()
        if depth or s.startswith("/-"):  # inside a block comment, or a line that opens one
            depth = max(depth + s.count("/-") - s.count("-/"), 0)
            continue
        m = SCOPE.match(s)
        if m:
            what, name = m.group(1), m.group(2) or ""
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
        if NAMELESS.match(s) and i + 1 < len(lines):
            s += " " + lines[i + 1].strip()
        m = DECL.match(s)
        if not m or line[:1].isspace():
            continue
        name = m.group("name")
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


OPEN, CLOSE = "([{⦃⟨", ")]}⦄⟩"
# A line that starts with a `|` and a space, at the left margin or indented as in
# Mathlib's style: an alternative of a definition by pattern matching, or a constructor
# of an `inductive` declared without `where`. An absolute value `|x|` (Mathlib's
# notation allows no space after its `|`), `|>.` and `||` do not start such a line.
ALT = re.compile(r"\n[ \t]*\|(?=\s)")
# The alternatives that follow a `match`, or a `fun` that matches, in the statement
# itself belong to that term (Lean's parser gives them to it too).
TERM_ALTS = re.compile(r"match\b|(?:fun|λ)\s*\|(?=\s)")
WHERE = re.compile(r"where\b")


def excerpt(lines, i):
    """The docstring of the declaration at line i, its statement (up to its `:=`,
    `where` or first match alternative outside brackets), its last line, its attributes
    and its first line (that of its docstring or attributes, if any)."""
    before = "\n".join(lines[:i])
    pos = len(before.rstrip())

    def skip_line_comments(pos):
        # Line comments (-- ...) between a docstring, its attributes and the declaration.
        while True:
            start = before.rfind("\n", 0, pos) + 1
            if before[start:pos].lstrip().startswith("--"):
                pos = len(before[:start].rstrip())
            else:
                return pos

    pos = skip_line_comments(pos)
    attrs_end = pos
    while before[:pos].endswith("]"):  # attributes @[...], possibly over several lines
        depth, k = 0, pos - 1
        while k >= 0:
            c = before[k]
            if c in CLOSE:
                depth += 1
            elif c in OPEN:
                depth -= 1
                if depth == 0:
                    break
            k -= 1
        if k <= 0 or before[k - 1] != "@":
            break
        pos = skip_line_comments(len(before[:k - 1].rstrip()))
    attrs = before[pos:attrs_end]
    doc = ""
    head = before[:pos]
    start = pos
    if head.endswith("-/"):
        k = head.rfind("/-")
        if head[k:k + 3] == "/--":
            doc = head[k + 3:-2].strip()
            start = k
    while start < len(before) and before[start] in " \n":
        start += 1
    first = before[:start].count("\n") if start < len(before) else i
    text = "\n".join(lines[i:i + 60])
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
    stmt = text[:stop].rstrip()
    last = i + text[:stop].count("\n")
    # The declaration ends before the next line that starts at the left margin (blank
    # lines followed by an indented line belong to it), unless that line is one of its
    # match alternatives.
    k = last + 1
    while k < len(lines):
        if not lines[k].strip():
            k += 1
        elif lines[k][:1].isspace() or ALT.match("\n" + lines[k]):
            last, k = k, k + 1
        else:
            break
    return doc, stmt, last, attrs, first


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
    # Only read the files that mention a wanted name's last component. The names go to
    # grep on its standard input, one a line, as bytes (a text pipe would end the lines
    # with \r on Windows): on the command line they would exceed Windows' limit.
    shorts = sorted({w.rsplit(".", 1)[-1] for w in wanted})
    top = "Mathlib" if name == "mathlib" else "."
    grep = subprocess.run(["grep", "-rlwF", "--include=*.lean", "-f", "-", top],
                          input="".join(s + "\n" for s in shorts).encode("utf-8"), cwd=repo,
                          capture_output=True)
    files = [f for f in grep.stdout.decode("utf-8").splitlines() if "/.lake/" not in f]
    listed = lists_at(repo, src)
    found = {}
    for rel in sorted(files):
        lines, decls = declarations(repo / rel)
        for full, kind, i, exported in decls:
            if full in wanted and full not in found:
                _, _, end, attrs, first = excerpt(lines, i)
                rel = rel.removeprefix("./")
                found[full] = dict(file=rel, module=rel[:-5].replace("/", "."), line=i + 1,
                                   end=end + 1, start=first + 1, kind=kind)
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
