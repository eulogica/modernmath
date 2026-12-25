"""What the source files of ModernMath's Lean library may not contain (formal/README.md, "The
checks of the Lean code"): Tau Ceti's rules on options, metaprogramming and imports, and the
rules of LEAN-PLAN.md on what each folder imports. They keep a file from switching off the
linters that the build runs, and keep the library ready to be proposed to Tau Ceti.

It reads the source as text, without Lean, so that formal/tools/check.py can run it in the
build of the site. It is a check of tokens, not a parser: the names below are refused
wherever they stand outside comments and strings, as words of their own.

The rules follow check_source_options.py and ImportHeaders.lean of
https://github.com/TauCetiProject/TauCetiTools.
"""
import re
from pathlib import Path

LEAN = Path(__file__).resolve().parent.parent / "lean"

OPTIONS = "options are set in lakefile.toml, for the whole library"
META = "the library holds no metaprogramming"
FORBIDDEN = {
    "set_option": OPTIONS, "count_heartbeats": OPTIONS, "guard_min_heartbeats": OPTIONS,
    "nolint": "the linters run on every declaration",
    "axiom": "the library adds no axioms",
    "admit": "a proof is complete, and a statement file writes sorry",
    "native_decide": "it rests on the compiler, an axiom beyond the three of a clean proof",
    "#eval": "a command that prints does not belong in the library",
    **{word: META for word in (
        "meta", "unsafe", "elab", "elab_rules", "initialize", "builtin_initialize", "run_cmd",
        "run_elab", "run_tac", "run_meta", "by_elab")},
}
# Lean's identifiers, roughly: a word next to one of these, or after a dot, is part of a name.
WORD = r"[\w'!?₀-₉]"
TOKEN = re.compile(
    "(?<!" + WORD + r")(?<!\.)(?:" + "|".join(re.escape(w) for w in sorted(FORBIDDEN, key=len, reverse=True))
    + ")(?!" + WORD + ")")
# A macro may be local to its file, as in Tau Ceti.
MACRO = re.compile(r"(?<!" + WORD + r")(?<!\.)(local\s+)?(macro(?:_rules)?)(?!" + WORD + ")")
IMPORT = re.compile(r"^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)", re.M)
OPEN = re.compile(r'--|/-|r#*"|"')
CHAR = re.compile(r"'(?:\\.[^']*|[^\\'])'")

# What the files of each folder may import from ModernMath itself (LEAN-PLAN.md, "The Lean
# library"): a proof file does not import the statements it proves, nor a statement file a
# proof, and what is meant for Mathlib depends on nothing else.
FOLDERS = {
    "ForMathlib": {"ForMathlib"},
    "Defs": {"ForMathlib", "Defs"},
    "Statements": {"ForMathlib", "Defs"},
    "Proofs": {"ForMathlib", "Defs", "Proofs"},
}


def code(text):
    """The text of a Lean file with its comments and strings blanked, line by line the same."""
    out, i = [], 0

    def blank(j):
        out.append(re.sub(r"[^\n]", " ", text[i:j]))
        return j

    while i < len(text):
        if text[i] == "'" and not re.match(WORD, text[i - 1:i] or " "):
            m = CHAR.match(text, i)  # '"' opens no string
            if m:
                i = blank(m.end())
                continue
        m = OPEN.match(text, i)
        if not m or (m.group().startswith("r") and re.match(WORD, text[i - 1:i] or " ")):
            out.append(text[i])
            i += 1
        elif m.group() == "--":
            end = text.find("\n", i)
            i = blank(len(text) if end < 0 else end)
        elif m.group() == "/-":  # block comments nest
            depth, j = 1, i + 2
            while depth and j < len(text):
                pair = text[j:j + 2]
                depth += (pair == "/-") - (pair == "-/")
                j += 2 if pair in ("/-", "-/") else 1
            i = blank(j)
        elif m.group() == '"':
            j = i + 1
            while j < len(text) and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            i = blank(min(j + 1, len(text)))
        else:  # a raw string, r"..." or r#"..."#
            close = '"' + "#" * m.group().count("#")
            end = text.find(close, m.end())
            i = blank(len(text) if end < 0 else end + len(close))
    return "".join(out)


def import_problem(folder, module):
    """Why a file of `folder` may not import `module`, or None."""
    parts = module.split(".")
    if parts[0] in ("Lean", "Lake") or parts[:2] == ["Mathlib", "Lean"]:
        return "a module for programs, not mathematics"
    if module in ("Mathlib", "Mathlib.Tactic", "TauCeti"):
        return "a whole library: import the modules that the file needs"
    if parts[0] == "TauCeti" and folder == "ForMathlib":
        return "ForMathlib/ imports only Mathlib"
    if parts[0] == "ModernMath" and (parts + [""])[1] not in FOLDERS[folder]:
        return f"{folder}/ does not import {(parts + [''])[1] or 'it'}"
    return None


def file_problems(name, text):
    """The problems of a file, `name` its path under ModernMath/, as (line, message)."""
    src, out = code(text), []

    def at(pos):
        return src.count("\n", 0, pos) + 1

    for m in TOKEN.finditer(src):
        out.append((at(m.start()), f"{m.group()} is not allowed: {FORBIDDEN[m.group()]}"))
    for m in MACRO.finditer(src):
        if not m.group(1):
            out.append((at(m.start()), f"{m.group(2)} is not allowed unless local: {META}"))
    folder = name.split("/")[0]
    if folder in FOLDERS:  # Audit.lean refuses any other
        for m in IMPORT.finditer(src):
            why = import_problem(folder, m.group(1))
            if why:
                out.append((at(m.start()), f"import {m.group(1)} is not allowed: {why}"))
    return sorted(out)


def problems(root=LEAN):
    """The problems of every file of the library, as check.py prints them."""
    library = root / "ModernMath"
    return [f"{path.relative_to(root).as_posix()}:{line}: {message}"
            for path in sorted(library.rglob("*.lean"))
            for line, message in file_problems(path.relative_to(library).as_posix(),
                                               path.read_text(encoding="utf-8"))]
