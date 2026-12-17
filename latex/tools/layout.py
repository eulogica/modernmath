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
# Tags are four characters, digits and capital letters; the first one of a new tag is
# its area's block, so that work on different areas never assigns the same tag. The
# blocks 0-8 belonged to the nine parts that the areas replaced (2 December 2026); the
# tags they assigned keep naming their items.
PARTS = [
    ("03-mathematical-logic", "Mathematical logic and foundations", 9),  # 03-XX, tags 9...
    ("06-order", "Order, lattices, ordered algebraic structures", 10),  # 06-XX, tags A...
    ("12-field-theory", "Field theory and polynomials", 11),  # 12-XX, tags B...
    ("16-associative-rings", "Associative rings and algebras", 12),  # 16-XX, tags C...
    ("18-category-theory", "Category theory; homological algebra", 13),  # 18-XX, tags D...
    ("20-group-theory", "Group theory and generalizations", 14),  # 20-XX, tags E...
    ("22-topological-groups", "Topological groups, Lie groups", 15),  # 22-XX, tags F...
    ("30-complex-variable", "Functions of a complex variable", 18),  # 30-XX, tags I...
    ("37-dynamical-systems", "Dynamical systems and ergodic theory", 16),  # 37-XX, tags G...
    ("46-functional-analysis", "Functional analysis", 17),  # 46-XX, tags H...
    ("54-general-topology", "General topology", 19),  # 54-XX, tags J...
]
# The entries that open for a reader who comes from a search: a compact breadcrumb under
# the title, then the opening of the entry (a definition, an example and a list of what it
# contains, written in the sources), and only then the dependency graph, the place in the
# tree of MSC2020 and, on the LaTeX site, the links to the sources. The opening is
# everything before the first statement, figure or subsection. The other entries keep all
# of these under the title.
OPENING_FIRST = {
    "16-associative-rings/15-group-rings",
    "20-group-theory/01-automorphism-groups",
    "20-group-theory/03-profinite-groups",
    "22-topological-groups/01-topological-groups",
    "22-topological-groups/22-unitary-representations",
    "54-general-topology/02-sequence-spaces",
}
BLOCK = {slug: block for slug, _, block in PARTS}
PART_TITLE = {slug: title for slug, title, _ in PARTS}

INPUT = re.compile(r"^\s*\\input\{entries/([^}]+)\}", re.M)
STRAND = re.compile(r"^%\s*strand:\s*(\S+)\s+(.+?)\s*$", re.M)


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
