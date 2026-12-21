#!/usr/bin/env python3
"""The folders and files of Mathlib on the classes of MSC2020 (msc/mathlib.yaml).

msc/mathlib.yaml gives, for a class of MSC2020 (an area 13-XX, a sub-area 13Axx or a
subject 13A15), the folders and files of Mathlib that are mainly about it, at the commit
of Mathlib pinned in formal/sources.yaml. Each path is listed under the most specific
class that it fits, never also under an ancestor of that class. The file only points to
Mathlib: it copies none of its code or text.

From it this script writes, into the introduction of every area that it covers, in both
versions, the list "Mathlib in this area": the area's folders and files by sub-area and
subject, each linked to Mathlib's source at the pinned commit and each class to its page
in the tree of ModernMath. The list stands between the lines

    % begin mathlib (msc/tools/mathlib.py)
    % end mathlib

of latex/entries/<area>/00-about.tex and myst/<area>/index.md; do not edit it by hand.
msc/tools/pages.py shows the same paths on the page of each class at /msc/<code>/.

Usage:
    python3 msc/tools/mathlib.py check [CHECKOUT]  # check the file, and that the lists are
                                                   # written; with a checkout of Mathlib at
                                                   # the pinned commit, that every path is there
    python3 msc/tools/mathlib.py write             # write the lists into the introductions
"""

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import layout  # noqa: E402
import msc  # noqa: E402

MAP = ROOT / "msc" / "mathlib.yaml"
SOURCES = ROOT / "formal" / "sources.yaml"
BEGIN = "% begin mathlib (msc/tools/mathlib.py)"
END = "% end mathlib"
PATH = re.compile(r"Mathlib(/[A-Za-z0-9_.']+)+")


def pinned():
    """Mathlib's repository and commit, from formal/sources.yaml."""
    import yaml
    lib = yaml.safe_load(SOURCES.read_text(encoding="utf-8"))["mathlib"]
    return lib["repository"], lib["commit"]


def source_url(path):
    repo, commit = pinned()
    return f"{repo}/{'blob' if path.endswith('.lean') else 'tree'}/{commit}/{path}"


def sort_key(code):
    """The order of MSC2020: an area, then each sub-area followed by its subjects."""
    rank = msc.rank_of(code)
    return (code[:2], "" if rank == 1 else code[2], rank, code)


def read(classes=None):
    """{code: [paths]} in the order of MSC2020, checked against MSC2020."""
    import yaml
    classes = msc.read() if classes is None else classes
    found = yaml.safe_load(MAP.read_text(encoding="utf-8")) or {}
    problems = []
    for code, paths in found.items():
        if code not in classes or msc.rank_of(code) not in (1, 2, 3):
            problems.append(f"{code}: not an area, sub-area or subject of MSC2020")
            continue
        if not isinstance(paths, list) or not paths:
            problems.append(f"{code}: give a list of paths")
            continue
        for p in paths:
            if not isinstance(p, str) or not PATH.fullmatch(p):
                problems.append(f"{code}: {p!r} is not a path of Mathlib (Mathlib/...)")
        if len(set(paths)) != len(paths):
            problems.append(f"{code}: a path is listed twice")
    for code, paths in found.items():
        ancestor = msc.parent_of(code)
        while ancestor and ancestor != msc.ROOT:
            for p in set(paths) & set(found.get(ancestor) or []):
                problems.append(f"{code}: {p} is also listed under its ancestor {ancestor}; "
                                "keep it at the most specific class")
            ancestor = msc.parent_of(ancestor)
    if problems:
        raise SystemExit("\n".join(f"{MAP.name}: {p}" for p in problems))
    return {code: found[code] for code in sorted(found, key=sort_key)}


def by_area(mapping):
    """{area code: [codes]}, each in the order of MSC2020."""
    out = {}
    for code in mapping:
        out.setdefault(f"{code[:2]}-XX", []).append(code)
    return out


def folder_of(area):
    """The folder of an area of ModernMath, or None."""
    return next((slug for slug, _, _ in layout.PARTS if slug[:2] == area[:2]), None)


def outline(area, mapping):
    """[(code, paths, subjects)]: the area itself and its sub-areas, each with the
    subjects under it that have paths: [(code, paths)]."""
    codes = by_area(mapping).get(area, [])
    rows = [(area, mapping.get(area, []), [])] if area in mapping else []
    for sub in sorted({c[:3] + "xx" for c in codes if msc.rank_of(c) > 1}):
        subjects = [(c, mapping[c]) for c in codes if msc.rank_of(c) == 3 and c[:3] == sub[:3]]
        rows.append((sub, mapping.get(sub, []), subjects))
    return rows


INTRO = ("Mathlib, the community library of formalised mathematics for the Lean theorem "
         "prover, treats the subjects of this area in the folders and files below, at the "
         "commit to which the formal links of ModernMath are pinned ({commit}). Each is "
         "listed under the most specific class of MSC2020 that it fits, and links to its "
         "source; each class links to its page in the tree of ModernMath.")


def tex_text(s):
    return s.replace("\\", "\\textbackslash{}").replace("&", "\\&").replace("_", "\\_").replace("#", "\\#")


MATH = re.compile(r"(\$[^$]*\$|\\\(.*?\\\))")


def tex_title(title):
    """A title of MSC2020 for LaTeX: its maths, $...$ or \\(...\\), kept, the rest escaped."""
    return "".join(p if MATH.fullmatch(p) else tex_text(p) for p in MATH.split(title))


def myst_title(title):
    """A title of MSC2020 for MyST, whose maths is written $...$."""
    return MATH.sub(lambda m: "$" + m.group(0)[2:-2] + "$" if m.group(0).startswith("\\(") else m.group(0), title)


def latex_block(area, mapping, classes):
    repo, commit = pinned()
    def cls(code):
        return (f"\\href{{{layout.SITE}/msc/{code}/}}{{\\textbf{{{code}}}}} "
                f"{tex_title(msc.title(code, classes[code]))}")
    def paths(ps):
        return ", ".join(f"\\href{{{source_url(p)}}}{{\\nolinkurl{{{p}}}}}" for p in ps)
    lines = [BEGIN, "\\subsection*{Mathlib in this area}", "",
             INTRO.format(commit=f"\\href{{{repo}/tree/{commit}}}{{\\texttt{{{commit[:7]}}}}}"), "",
             "{\\sloppy", "\\begin{itemize}"]
    for code, ps, subjects in outline(area, mapping):
        lines.append(f"\\item {cls(code)}" + (f": {paths(ps)}" if ps else ""))
        if subjects:
            lines.append("  \\begin{itemize}")
            lines += [f"  \\item {cls(c)}: {paths(sp)}" for c, sp in subjects]
            lines.append("  \\end{itemize}")
    lines += ["\\end{itemize}", "\\par}", END]
    return "\n".join(lines)


def myst_block(area, mapping, classes):
    repo, commit = pinned()
    def cls(code):
        return f"[**{code}**]({layout.SITE}/msc/{code}/) {myst_title(msc.title(code, classes[code]))}"
    def paths(ps):
        return ", ".join(f"[`{p}`]({source_url(p)})" for p in ps)
    lines = [BEGIN, "## Mathlib in this area", "",
             INTRO.format(commit=f"[`{commit[:7]}`]({repo}/tree/{commit})"), ""]
    for code, ps, subjects in outline(area, mapping):
        lines.append(f"* {cls(code)}" + (f": {paths(ps)}" if ps else ""))
        lines += [f"  * {cls(c)}: {paths(sp)}" for c, sp in subjects]
    lines.append(END)
    return "\n".join(lines)


BLOCK = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)


def targets(mapping, classes):
    """[(file, text it should have)] for the introduction of every area covered."""
    out, problems = [], []
    for area in by_area(mapping):
        slug = folder_of(area)
        if not slug:
            problems.append(f"{area} has Mathlib paths but no folder in latex/tools/layout.py (PARTS)")
            continue
        for rel, block in ((layout.tex_rel(f"{slug}/00-about"), latex_block(area, mapping, classes)),
                           (layout.myst_rel(f"{slug}/00-about"), myst_block(area, mapping, classes))):
            path = ROOT / rel
            text = path.read_text(encoding="utf-8")
            if not BLOCK.search(text):
                problems.append(f"{rel}: add the lines {BEGIN!r} and {END!r} where the list goes")
                continue
            out.append((path, BLOCK.sub(lambda _: block, text)))
    if problems:
        raise SystemExit("\n".join(problems))
    return out


def check_checkout(mapping, checkout):
    _, commit = pinned()
    head = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    problems = [] if head == commit else [f"{checkout} is at {head or '?'}, not at the pinned commit {commit}"]
    for code, paths in mapping.items():
        for p in paths:
            target = Path(checkout) / p
            if not (target.is_file() if p.endswith(".lean") else target.is_dir()):
                problems.append(f"{code}: {p} is not in the checkout")
    return problems


def main(argv):
    if len(argv) < 2 or argv[1] not in ("check", "write"):
        print(__doc__)
        return 2
    classes = msc.read()
    mapping = read(classes)
    files = targets(mapping, classes)
    if argv[1] == "write":
        changed = 0
        for path, text in files:
            if path.read_text(encoding="utf-8") != text:
                path.write_text(text, encoding="utf-8", newline="\n")
                changed += 1
        print(f"Wrote the lists of Mathlib into {changed} of {len(files)} introductions")
        return 0
    problems = [f"{path.relative_to(ROOT).as_posix()}: the list of Mathlib is out of date; "
                "run python3 msc/tools/mathlib.py write"
                for path, text in files if path.read_text(encoding="utf-8") != text]
    if len(argv) > 2:
        problems += check_checkout(mapping, argv[2])
    if problems:
        print("\n".join(problems))
        return 1
    n = sum(len(p) for p in mapping.values())
    print(f"{MAP.name}: {n} paths of Mathlib under {len(mapping)} classes of MSC2020 in "
          f"{len(by_area(mapping))} areas" + (", all in the checkout" if len(argv) > 2 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
