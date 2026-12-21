#!/usr/bin/env python3
"""The layout of ModernMath: its areas, and where the files of each entry are.

Every tool reads the structure of the encyclopaedia from here (standard library only).

An entry is named by its *stem*, its path under latex/entries/ without ".tex":

  * ``00-modernmath``                          the front matter, twin of myst/index.md;
  * ``22-topological-groups/00-about``         the introduction of an area, twin of
                                               myst/22-topological-groups/index.md;
  * ``22-topological-groups/07-polish-groups`` an entry, twin of
                                               myst/22-topological-groups/07-polish-groups.md.

ModernMath is a tree whose root is the front matter: below it come the areas of
MSC2020 (msc/), and each area holds the entries whose primary MSC2020 code lies in it
(msc/entries.tsv). In the LaTeX document, and in the code of the tools, an area is a
*part*: latex/modernmath.tex inputs the front matter and one ``entries/<area>/part.tex``
per area; each part.tex starts with ``\\part{...}``, names the strands of the map of
the encyclopaedia in comments (``% strand: 04-normed-spaces 46Bxx Normed linear
spaces ...``: one strand for each sub-area of MSC2020) and inputs the entries of the area in order: by sub-area, in the order of
MSC2020, and within a sub-area in an order where each entry relies mostly on those
before it. msc/tools/msc.py check enforces this placement.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LATEX = ROOT / "latex"
MYST = ROOT / "myst"

TITLE = "ModernMath"
SUBTITLE = "A living, hypertextual encyclopaedia of modern mathematics"
SITE = "https://modernmath.com"
# The licence of the text, the figures and the data (LICENSE; README.md, "Licence").
LICENCE = "CC BY 4.0"
LICENCE_URL = "https://creativecommons.org/licenses/by/4.0/"
# The repository is renamed eulogica/modernmath at the switch-over (MERGE-PLAN.md);
# GitHub redirects the old name, so links made with it keep working.
REPO = "https://github.com/eulogica/modernmath"
BRANCH = "main"
MAIN = "modernmath.tex"
PDF = "modernmath.pdf"
FRONT = "00-modernmath"

# The areas of MSC2020 that hold entries, in the order of MSC2020: (folder and path,
# title as in MSC2020, tag block). The folder is the area's two-digit code and a short
# name; the MyST site drops the code from addresses (modernmath.com/functional-analysis/).
# Tags are four characters, digits and capital letters; a new tag begins with its
# area's block, so that work on different areas never assigns the same tag. A block is
# one character (36^3 = 46,656 tags) or, under Z, two characters Z0 ... ZZ (36^2 =
# 1,296 tags each); an area whose block fills up is given a second one, as a tuple
# ("Z3", "Z4"), and tags.py takes the first block of the tuple that has room. The
# blocks 0-8 belonged to the nine parts that the areas replaced (2 December 2026); the
# tags they assigned keep naming their items. The free blocks are K-Y and Z0-ZZ: give
# an area with much to come a free one-character block, any other a block under Z.
PARTS = [
    ("03-mathematical-logic", "Mathematical logic and foundations", "9"),  # 03-XX, tags 9...
    ("06-order", "Order, lattices, ordered algebraic structures", "A"),  # 06-XX, tags A...
    ("12-field-theory", "Field theory and polynomials", "B"),  # 12-XX, tags B...
    ("16-associative-rings", "Associative rings and algebras", "C"),  # 16-XX, tags C...
    ("18-category-theory", "Category theory; homological algebra", "D"),  # 18-XX, tags D...
    ("20-group-theory", "Group theory and generalizations", "E"),  # 20-XX, tags E...
    ("22-topological-groups", "Topological groups, Lie groups", "F"),  # 22-XX, tags F...
    ("30-complex-variable", "Functions of a complex variable", "I"),  # 30-XX, tags I...
    ("37-dynamical-systems", "Dynamical systems and ergodic theory", "G"),  # 37-XX, tags G...
    ("46-functional-analysis", "Functional analysis", "H"),  # 46-XX, tags H...
    ("54-general-topology", "General topology", "J"),  # 54-XX, tags J...
]
BLOCK = {slug: (block,) if isinstance(block, str) else tuple(block) for slug, _, block in PARTS}
PART_TITLE = {slug: title for slug, title, _ in PARTS}

INPUT = re.compile(r"^\s*\\input\{entries/([^}]+)\}", re.M)
STRAND = re.compile(r"^%\s*strand:\s*(\S+)\s+(.+?)\s*$", re.M)


def part_files(latex_dir=LATEX):
    """The part.tex files, as stems ("polish-groups/part"), in document order."""
    main = (Path(latex_dir) / MAIN).read_text(encoding="utf-8")
    return [name for name in INPUT.findall(main) if name.endswith("/part")]


def stems(latex_dir=LATEX):
    """Every entry file, as a stem, in document order."""
    latex_dir = Path(latex_dir)
    out = []
    for name in INPUT.findall((latex_dir / MAIN).read_text(encoding="utf-8")):
        if name.endswith("/part"):
            out += INPUT.findall((latex_dir / "entries" / f"{name}.tex").read_text(encoding="utf-8"))
        else:
            out.append(name)
    return out


def strands(latex_dir=LATEX):
    """The strands of the map: (first stem, title), in document order."""
    latex_dir = Path(latex_dir)
    out = []
    for name in part_files(latex_dir):
        part = name.split("/")[0]
        text = (latex_dir / "entries" / f"{name}.tex").read_text(encoding="utf-8")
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


def unnumbered(name):
    """A file or folder name without its leading number, as mystmd writes addresses."""
    return re.sub(r"^[0-9_.-]+", "", name)


def myst_slug(stem):
    """The page of a stem on the MyST site, relative to its front page."""
    if stem == FRONT:
        return ""
    part, name = stem.split("/", 1)
    if name == "00-about":
        return f"{unnumbered(part)}/"
    return f"{unnumbered(part)}/{unnumbered(name)}/"


def myst_id(label):
    """The anchor of a label on the MyST site: mystmd writes ids in lower case."""
    return label.replace(":", "-", 1).lower()


def markdown_rel(stem):
    """The Markdown copy of an entry, relative to the front page of the site (copies.py)."""
    return f"{myst_slug(stem).rstrip('/')}.md"


def myst_pages(latex_dir=LATEX):
    """Every MyST page, in document order."""
    return [ROOT / myst_rel(stem) for stem in stems(latex_dir)]


# The .bib files, as listed in latex/modernmath.tex and myst/myst.yml: the shared one,
# then one for each of the nine former parts (the works cited in its entries).
BIBLIOGRAPHY_FILES = ["shared", "category-theory", "noncommutative-algebra", "ordered-algebra",
                      "topological-algebra", "polish-groups", "borel-complexity",
                      "banach-spaces", "c-star-algebras", "topological-dynamics"]


def bibliographies():
    """The .bib files, the shared one first."""
    files = [ROOT / "references" / f"{name}.bib" for name in BIBLIOGRAPHY_FILES]
    return [f for f in files if f.exists()]
