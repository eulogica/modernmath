#!/usr/bin/env python3
"""The layout of ModernMath: its parts, and where the files of each entry are.

Every tool reads the structure of the encyclopaedia from here (standard library only).

An entry is named by its *stem*, its path under latex/entries/ without ".tex":

  * ``00-modernmath``               the front matter, twin of myst/index.md;
  * ``polish-groups/00-about``      the introduction of a part, twin of myst/polish-groups/index.md;
  * ``polish-groups/03-automatic-continuity``  an entry, twin of myst/polish-groups/03-automatic-continuity.md.

latex/modernmath.tex inputs the front matter and one ``entries/<part>/part.tex`` per
part; each part.tex starts with ``\\part{...}``, names the strands of the map of the
encyclopaedia in comments (``% strand: 03-automatic-continuity Baire category``) and
inputs the entries of the part in order.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LATEX = ROOT / "latex"
MYST = ROOT / "myst"

TITLE = "ModernMath"
SUBTITLE = "A living, hypertextual encyclopaedia of modern mathematics"
SITE = "https://modernmath.com"
# The repository is renamed eulogica/modernmath at the switch-over (MERGE-PLAN.md);
# GitHub redirects the old name, so links made with it keep working.
REPO = "https://github.com/eulogica/topdyn-encyclopaedia"
BRANCH = "main"
MAIN = "modernmath.tex"
PDF = "modernmath.pdf"
FRONT = "00-modernmath"

# The parts, in the order of the encyclopaedia (each relies mostly on the parts
# before it): (folder and path, title, tag block).
# Tags are four characters, digits and capital letters; the first one is the part's
# block, so that work on different parts never assigns the same tag.
PARTS = [
    ("category-theory", "Category theory", 6),
    ("noncommutative-algebra", "Noncommutative algebra", 8),
    ("ordered-algebra", "Ordered algebraic structures", 3),
    ("topological-algebra", "Topological algebra", 7),
    ("polish-groups", "Polish groups", 2),
    ("borel-complexity", "Borel complexity", 1),
    ("banach-spaces", "Banach spaces", 5),
    ("c-star-algebras", "C*-algebras", 4),
    ("topological-dynamics", "Topological dynamics", 0),
]
BLOCK = {slug: block for slug, _, block in PARTS}
PART_TITLE = {slug: title for slug, title, _ in PARTS}

INPUT = re.compile(r"^\s*\\input\{entries/([^}]+)\}", re.M)
STRAND = re.compile(r"^%\s*strand:\s*(\S+)\s+(.+?)\s*$", re.M)
PROOFS = "Proofs"  # a strand whose title starts with this holds the proofs of its part


def part_files(latex_dir=LATEX):
    """The part.tex files, as stems ("polish-groups/part"), in document order."""
    main = (Path(latex_dir) / MAIN).read_text()
    return [name for name in INPUT.findall(main) if name.endswith("/part")]


def stems(latex_dir=LATEX):
    """Every entry file, as a stem, in document order."""
    latex_dir = Path(latex_dir)
    out = []
    for name in INPUT.findall((latex_dir / MAIN).read_text()):
        if name.endswith("/part"):
            out += INPUT.findall((latex_dir / "entries" / f"{name}.tex").read_text())
        else:
            out.append(name)
    return out


def strands(latex_dir=LATEX):
    """The strands of the map: (first stem, title), in document order."""
    latex_dir = Path(latex_dir)
    out = []
    for name in part_files(latex_dir):
        part = name.split("/")[0]
        text = (latex_dir / "entries" / f"{name}.tex").read_text()
        out += [(f"{part}/{stem}", title) for stem, title in STRAND.findall(text)]
    return out


def part_of(stem):
    return stem.split("/", 1)[0] if "/" in stem else None


def is_intro(stem):
    """The front matter or the introduction of a part: in no strand of the map."""
    return stem == FRONT or stem.endswith("/00-about")


def tex_rel(stem):
    return f"latex/entries/{stem}.tex"


def myst_rel(stem):
    if stem == FRONT:
        return "myst/index.md"
    part, name = stem.split("/", 1)
    return f"myst/{part}/index.md" if name == "00-about" else f"myst/{stem}.md"


def stem_of_myst(path):
    """The stem of a MyST page, given its path."""
    rel = Path(path).resolve().relative_to(MYST.resolve()).as_posix()
    if rel == "index.md":
        return FRONT
    part, name = rel.split("/", 1)
    return f"{part}/00-about" if name == "index.md" else f"{part}/{name[:-3]}"


def stem_of_tex(path):
    rel = Path(path).resolve().relative_to((LATEX / "entries").resolve()).as_posix()
    return rel[:-4]


def myst_slug(stem):
    """The page of a stem on the MyST site, relative to its front page."""
    if stem == FRONT:
        return ""
    part, name = stem.split("/", 1)
    if name == "00-about":
        return f"{part}/"
    return f"{part}/{re.sub(r'^\d+-', '', name)}/"


def myst_pages(latex_dir=LATEX):
    """Every MyST page, in document order."""
    return [ROOT / myst_rel(stem) for stem in stems(latex_dir)]


def bibliographies():
    """The .bib files: the shared one first, then one per part that has one."""
    files = [ROOT / "references" / "shared.bib"]
    files += [ROOT / "references" / f"{slug}.bib" for slug, _, _ in PARTS]
    return [f for f in files if f.exists()]
