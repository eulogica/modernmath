"""Find the declarations linked in formal/links/ in a checkout of a Lean library,
and write formal/data/<source>.json: for each, its file and lines, its module, its
docstring, its statement and its full code (docstring, attributes, statement and
proof or definition) as written in the source, and the file's copyright notice and
authors. This is what ModernMath reproduces of the library, with that
notice, under the library's licence (formal/sources.yaml).

    git clone --filter=blob:none --sparse https://github.com/leanprover-community/mathlib4 m
    git -C m checkout <commit in formal/sources.yaml>
    git -C m sparse-checkout set Mathlib
    python3 formal/tools/locate.py m            # Mathlib
    python3 formal/tools/locate.py m <source>   # another Lean library of sources.yaml

It reads the source as text: it follows `namespace` and `section`, and finds a
declaration by the name it is declared with. The Lean extraction
(formal/lean/, run by .github/workflows/formal.yml) adds what needs Lean itself:
the full signature, the axioms the proof uses, and the dependencies.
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
MODIFIERS = r"private|public|protected|noncomputable|partial|unsafe|nonrec|scoped"
MODIFIER_LINE = re.compile(r"^(?:" + MODIFIERS + r")(?:\s+(?:" + MODIFIERS
                           + r"))*\s*(?:--.*)?$")
DECL_PREFIX = (r"^(?:@\[.*?\]\s*)*(?P<mods>(?:(?:" + MODIFIERS + r")\s+)*)"
               r"(?P<kw>" + "|".join(KEYWORDS) + r")")
DECL_HEAD = re.compile(DECL_PREFIX + r"\b")
DECL = re.compile(DECL_PREFIX + r"\s+(?:\(priority\s*:=\s*[^)]*\)\s+)?(?P<name>[^\s:({\[⦃]+)")
SCOPE = re.compile(r"^(?:@\[.*?\]\s*)*(namespace|mutual|end|(?:public |noncomputable |public noncomputable )*section)\b\s*(\S*)")


# Common non-declaration commands. The indentation constraint in excerpt()
# avoids treating a nested term-level open or set_option as a command boundary.
OTHER_COMMAND = re.compile(
    r"^(?:#\w+|(?:export|open|variable|universe|attribute|set_option|syntax|macro|"
    r"notation|infix[lr]?|prefix|postfix|example|axiom|import|include|omit|"
    r"add_decl_doc|declare_syntax_cat|elab|local|scoped)\b)")

OPEN, CLOSE = "([{⦃⟨", ")]}⦄⟩"


class CommandLex:
    """Track lexical nesting across lines, not Lean's command grammar.

    A command can have a different indentation from its siblings. A declaration
    inside a bracketed syntax quotation, string or comment is not a command.
    """
    def __init__(self):
        self.depth = self.comment = 0
        self.string = False
        self.raw_end = None

    def command_text(self, line, top_level=None):
        """Return the possible command prefix, ignoring leading block comments."""
        eligible = not (self.depth or self.string or self.raw_end)
        prefix = None
        k = 0
        while k < len(line):
            c = line[k]
            if self.comment:
                if line.startswith("/-", k):
                    self.comment += 1
                    k += 1
                elif line.startswith("-/", k):
                    self.comment -= 1
                    k += 1
            elif self.raw_end is not None:
                if line.startswith(self.raw_end, k):
                    k += len(self.raw_end) - 1
                    self.raw_end = None
            elif self.string:
                if c == "\\":
                    k += 1
                elif c == '"':
                    self.string = False
            elif line.startswith("--", k):
                break
            elif line.startswith("/-", k):
                self.comment = 1
                k += 1
            else:
                if eligible and prefix is None and not c.isspace():
                    prefix = k
                if top_level is not None and not self.depth and not c.isspace():
                    top_level.append(k)
                raw = (re.match(r'r(#{0,})"', line[k:])
                       if c == "r" and (k == 0 or not (line[k - 1].isalnum()
                                                        or line[k - 1] in "_'")) else None)
                if raw:
                    self.raw_end = '"' + raw.group(1)
                    k += len(raw.group()) - 1
                elif c == '"':
                    self.string = True
                elif c == "«":
                    end = line.find("»", k + 1)
                    if end >= 0:
                        k = end
                elif c == "'" and (k == 0 or not (line[k - 1].isalnum()
                                                   or line[k - 1] in "_'")):
                    # A character literal, rather than a prime in an identifier.
                    literal = re.match(r"'(?:\\.|[^'\\])'", line[k:])
                    if literal:
                        k += len(literal.group()) - 1
                elif c in OPEN:
                    self.depth += 1
                elif c in CLOSE:
                    self.depth = max(0, self.depth - 1)
            k += 1
        return line[prefix:].strip() if prefix is not None else ""


def declarations(path, mutual_members=None):
    """(full name, kind, line index, exported) of every named declaration of a Lean file.
    In a file of the module system (one that starts with `module`), a declaration is
    exported, that is visible to other files and in the documentation, only inside a
    `public section` or when marked `public`. If supplied, mutual_members is
    populated with the line indices of mutual declarations for excerpt()."""
    lines = path.read_text().splitlines()
    lex = CommandLex()
    is_module = None
    stack, out = [], []
    pending = []
    for i, line in enumerate(lines):
        s = lex.command_text(line)
        if not s:
            continue
        if is_module is None:
            is_module = bool(re.match(r"module\b", s))
        if MODIFIER_LINE.fullmatch(s):
            pending.extend(s.split("--", 1)[0].split())
            continue
        if pending:
            s = " ".join(pending + [s])
            pending.clear()
        m = SCOPE.match(s)
        if m:
            what, name = m.groups()
            if what == "namespace":
                stack.append(("ns", name))
            elif what == "mutual":  # closed by an `end` of its own
                stack.append(("mutual", ""))
            elif what.endswith("section"):
                stack.append(("pub" if "public" in what else "sec", name))
            elif stack:
                stack.pop()
            continue
        m = DECL.match(s)
        if not m:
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
        if mutual_members is not None and any(k == "mutual" for k, _ in stack):
            mutual_members.add(i)
    return lines, out


def leading(lines, i):
    """Docstring, attributes and first line of a declaration.

    Ordinary comments between attached components belong in the excerpt, but
    standalone comments before the first component do not.
    """
    before = "\n".join(lines[:i])
    pos = len(before.rstrip())
    first = len(before)

    def comment_start(pos):
        depth = 0
        for marker in reversed(list(re.finditer(r"/-|-/", before[:pos]))):
            depth += 1 if marker.group() == "-/" else -1
            if depth == 0:
                return marker.start()
        return None

    def skip_trivia(pos):
        while pos:
            start = before.rfind("\n", 0, pos) + 1
            line = before[start:pos]
            if line.lstrip().startswith("--"):
                pos = len(before[:start].rstrip())
            elif (m := re.search(r"\]\s*--", line)):
                # An attribute may be followed by a line comment on the same line.
                pos = start + m.start() + 1
            elif before[:pos].endswith("-/"):
                k = comment_start(pos)
                if k is None or before.startswith("/--", k):
                    break
                pos = len(before[:k].rstrip())
            else:
                break
        return pos

    pos = skip_trivia(pos)
    while pos:
        start = before.rfind("\n", 0, pos) + 1
        if not MODIFIER_LINE.fullmatch(before[start:pos].strip()):
            break
        first = start
        pos = skip_trivia(len(before[:start].rstrip()))
    attrs_end = pos
    attrs_start = pos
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
        attrs_start = first = k - 1
        pos = skip_trivia(len(before[:attrs_start].rstrip()))
    attrs = before[attrs_start:attrs_end]
    doc = ""
    if before[:pos].endswith("-/"):
        k = comment_start(pos)
        if k is not None and before.startswith("/--", k):
            doc = before[k + 3:pos - 2].strip()
            first = k
    first = before[:first].count("\n") if first < len(before) else i
    return doc, attrs, first


def excerpt(lines, i, mutual=False):
    """The docstring of the declaration at line i, its statement (up to its `:=` or
    `where` outside brackets), its last line, its attributes and its first line (that
    of its docstring or attributes, if any)."""
    doc, attrs, first = leading(lines, i)
    member = mutual or lines[i][:1].isspace()
    # Find the next lexical command before scanning the statement. In particular,
    # an equation-style definition may have no := before the next theorem.
    lex = CommandLex()
    lex.command_text(lines[i])
    boundary = len(lines)
    indent = len(lines[i]) - len(lines[i].lstrip())
    # Lines that begin inside a string, raw string or bracket of this declaration
    # continue it, even at the left margin.
    continued = set()
    for j in range(i + 1, len(lines)):
        if lex.depth or lex.string or lex.raw_end is not None:
            continued.add(j)
        stripped = lex.command_text(lines[j])
        if not stripped:
            continue
        if DECL_HEAD.match(stripped) or SCOPE.match(stripped) or (
                not mutual and len(lines[j]) - len(lines[j].lstrip()) <= indent
                and OTHER_COMMAND.match(stripped)):
            _, _, boundary = leading(lines, j)
            break
    else:
        if lex.depth or lex.string or lex.raw_end is not None or lex.comment:
            continued.clear()  # still open at the end of the file: not to be trusted
    member_end = max(i, boundary - 1)
    while member_end > i and not lines[member_end].strip():
        member_end -= 1
    # Match the first statement delimiter outside strings, comments and brackets.
    # This also handles signatures containing literal occurrences of := or where.
    lex = CommandLex()
    statement_lines = []
    last = i
    for j in range(i, member_end + 1):
        line = lines[j]
        positions = []
        lex.command_text(line, positions)
        stop = None
        for k in positions:
            if line.startswith(":=", k) or (j > i and line[k] == "|"
                                             and not line[:k].strip()):
                stop = k
                break
            if ((k == 0 or not (line[k - 1].isalnum() or line[k - 1] in "_.'"))
                    and re.match(r"\bwhere\b", line[k:])):
                stop = k
                break
        statement_lines.append(line if stop is None else line[:stop])
        last = j
        if stop is not None:
            # A leading equation clause begins on the next line, not in the signature.
            if not line[:stop].strip():
                last = max(i, j - 1)
            break
    stmt = "\n".join(statement_lines).rstrip()
    if member:
        return doc, stmt, member_end, attrs, first
    # Keep the legacy left-margin cutoff for ordinary declarations unless
    # a lexical boundary is earlier; equation and termination clauses can
    # themselves begin at the left margin.
    last = min(last, member_end)
    k = last + 1
    while k <= member_end:
        if not lines[k].strip():
            k += 1
        elif lines[k][:1].isspace() or k in continued or re.match(
                r"^(?:\||termination_by\b|decreasing_by\b|where\b|deriving\b)", lines[k]):
            last, k = k, k + 1
        else:
            break
    return doc, stmt, last, attrs, first


def header(lines):
    text = "\n".join(lines[:12])
    c = re.search(r"Copyright \(c\) (.*?)\.? All rights reserved", text)
    a = re.search(r"Authors?: (.*)", text)
    return (c.group(1).strip() if c else ""), (a.group(1).strip() if a else "")


def choose_candidate(name, candidates):
    """Prefer a unique public declaration over private namesakes; fail on ambiguity.

    The locator cannot choose which of two separate modules a reader intended.
    Keep a unique private candidate so the formal checker can diagnose visibility.
    """
    public = [item for item in candidates if item[4]]
    eligible = public or candidates
    if len(eligible) != 1:
        locations = ", ".join(f"{rel}:{i + 1}" for rel, _, _, i, _, _ in eligible)
        raise ValueError(f"Ambiguous declaration {name}: {locations}")
    return eligible[0]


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
    # Only read the files that mention a wanted name's last component.
    shorts = {w.rsplit(".", 1)[-1] for w in wanted}
    top = "Mathlib" if name == "mathlib" else "."
    files = [f for f in subprocess.run(["grep", "-rlwE", "--include=*.lean", "|".join(re.escape(s) for s in shorts), top],
                                      cwd=repo, capture_output=True, text=True).stdout.split()
             if "/.lake/" not in f]
    candidates = {}
    wanted_set = set(wanted)
    for rel in sorted(files):
        mutual_members = set()
        lines, decls = declarations(repo / rel, mutual_members)
        for full, kind, i, exported in decls:
            if full in wanted_set:
                candidates.setdefault(full, []).append(
                    (rel.removeprefix("./"), lines, kind, i, exported, i in mutual_members))
    found = {}
    for full, choices in candidates.items():
        try:
            rel, lines, kind, i, exported, member = choose_candidate(full, choices)
        except ValueError as exc:
            sys.exit(str(exc))
        doc, stmt, end, attrs, first = excerpt(lines, i, member)
        copyright_, authors = header(lines)
        found[full] = dict(file=rel, module=rel[:-5].replace("/", "."), line=i + 1,
                           end=end + 1, start=first + 1, kind=kind, doc=doc, statement=stmt,
                           code="\n".join(lines[first:end + 1]).rstrip(),
                           copyright=copyright_, authors=authors)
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
    out = dict(source=name, commit=src["commit"],
               note=f"Excerpts of {src['name']} ({src['repository']}), {src['licence']}; "
                    "each with its file's copyright notice.",
               declarations={k: found[k] for k in sorted(found)})
    path = formal.FORMAL / "data" / f"{name}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(found)} of {len(wanted)} declarations located, in {path}")
    if missing:
        sys.exit("Not found (check the name and namespace): " + ", ".join(missing))


if __name__ == "__main__":
    main()
