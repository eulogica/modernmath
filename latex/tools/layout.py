#!/usr/bin/env python3
"""The layout of ModernMath: its areas, and where the files of each entry are.

Every tool reads the structure of the encyclopaedia from here (standard library only).

ModernMath is made of *pages*. The code calls the source of a page an *entry*, and names
it by its *stem*, its path under latex/entries/ without ".tex":

  * ``00-modernmath``                          the front matter, twin of myst/index.md;
  * ``22-topological-groups/00-about``         the introduction of an area, twin of
                                               myst/22-topological-groups/index.md;
  * ``22-topological-groups/07-polish-groups`` a page of the encyclopaedia, twin of
                                               myst/22-topological-groups/07-polish-groups.md.

Readers know a page by its *label* and its title: "Page 18A05.1, Categories, objects and
morphisms". The label is the primary MSC2020 code of the page (msc/entries.tsv) and its
place, from 1, among the pages with the same code (page_labels()).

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
SUBTITLE = "Mathematics Encyclopaedia"
# What ModernMath is, in one line: the description, in link previews, of a page without
# one of its own (myst/tools/head_tags.py).
DESCRIPTION = "A living, hypertextual encyclopaedia of modern mathematics"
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
CODES = "msc/entries.tsv"  # the MSC2020 codes of each page, by its stem

# The areas of MSC2020 that hold entries, in the order of MSC2020: (folder and path,
# title as in MSC2020, tag block). The folder is the area's two-digit code and a short
# name; the MyST site drops the code from addresses (modernmath.com/functional-analysis/).
# Tags are four characters, digits and capital letters; a new tag begins with its
# area's block, so that work on different areas never assigns the same tag. A block is
# one character (36^3 = 46,656 tags) or, under Z, two characters Z0 ... ZZ (36^2 =
# 1,296 tags each); an area whose block fills up is given a second one, as a tuple
# ("Z3", "ZJ"), and tags.py takes the first block of the tuple that has room. The
# blocks 0-8 belonged to the nine parts that the areas replaced (2 December 2026); the
# tags they assigned keep naming their items. Blocks 0-Y and Z0-ZL are assigned. The
# 14 blocks ZM-ZZ are for the 12 areas of MSC2020 still without one, each taking the
# first free block when it is added, and then for second blocks; the areas 00, 01 and
# 97 get none (AGENTS.md, "Permanent tags"). Never reuse an assigned or legacy prefix.
PARTS = [
    ("03-mathematical-logic", "Mathematical logic and foundations", "9"),  # 03-XX, tags 9...
    ("05-combinatorics", "Combinatorics", "L"),  # 05-XX, tags L...
    ("06-order", "Order, lattices, ordered algebraic structures", "A"),  # 06-XX, tags A...
    ("08-general-algebraic-systems", "General algebraic systems", "ZJ"),  # 08-XX, tags ZJ...
    ("11-number-theory", "Number theory", "M"),  # 11-XX, tags M...
    ("12-field-theory", "Field theory and polynomials", "B"),  # 12-XX, tags B...
    ("13-commutative-algebra", "Commutative algebra", "N"),  # 13-XX, tags N...
    ("14-algebraic-geometry", "Algebraic geometry", "O"),  # 14-XX, tags O...
    ("15-linear-algebra", "Linear and multilinear algebra; matrix theory", "P"),  # 15-XX, tags P...
    ("16-associative-rings", "Associative rings and algebras", "C"),  # 16-XX, tags C...
    ("17-nonassociative-rings", "Nonassociative rings and algebras", "Q"),  # 17-XX, tags Q...
    ("18-category-theory", "Category theory; homological algebra", "D"),  # 18-XX, tags D...
    ("19-k-theory", "K-theory", "ZK"),  # 19-XX, tags ZK...
    ("20-group-theory", "Group theory and generalizations", "E"),  # 20-XX, tags E...
    ("22-topological-groups", "Topological groups, Lie groups", "F"),  # 22-XX, tags F...
    ("26-real-functions", "Real functions", "R"),  # 26-XX, tags R...
    ("28-measure-and-integration", "Measure and integration", "S"),  # 28-XX, tags S...
    ("30-complex-variable", "Functions of a complex variable", "I"),  # 30-XX, tags I...
    ("31-potential-theory", "Potential theory", "Z0"),  # 31-XX, tags Z0...
    ("32-several-complex-variables", "Several complex variables and analytic spaces", "Z1"),  # 32-XX, tags Z1...
    ("33-special-functions", "Special functions", "T"),  # 33-XX, tags T...
    ("34-ordinary-differential-equations", "Ordinary differential equations", "Z2"),  # 34-XX, tags Z2...
    ("35-partial-differential-equations", "Partial differential equations", "Z3"),  # 35-XX, tags Z3...
    ("37-dynamical-systems", "Dynamical systems and ergodic theory", "G"),  # 37-XX, tags G...
    ("39-difference-and-functional-equations", "Difference and functional equations", "Z4"),  # 39-XX, tags Z4...
    ("40-sequences-series-summability", "Sequences, series, summability", "U"),  # 40-XX, tags U...
    ("41-approximations-and-expansions", "Approximations and expansions", "Z5"),  # 41-XX, tags Z5...
    ("42-harmonic-analysis", "Harmonic analysis on Euclidean spaces", "Z6"),  # 42-XX, tags Z6...
    ("43-abstract-harmonic-analysis", "Abstract harmonic analysis", "Z7"),  # 43-XX, tags Z7...
    ("44-integral-transforms", "Integral transforms, operational calculus", "Z8"),  # 44-XX, tags Z8...
    ("45-integral-equations", "Integral equations", "ZM"),  # 45-XX, tags ZM...
    ("46-functional-analysis", "Functional analysis", "H"),  # 46-XX, tags H...
    ("47-operator-theory", "Operator theory", "K"),  # 47-XX, tags K...
    ("49-calculus-of-variations", "Calculus of variations and optimal control; optimization", "Z9"),  # 49-XX, tags Z9...
    ("51-geometry", "Geometry", "V"),  # 51-XX, tags V...
    ("52-convex-and-discrete-geometry", "Convex and discrete geometry", "W"),  # 52-XX, tags W...
    ("53-differential-geometry", "Differential geometry", "ZA"),  # 53-XX, tags ZA...
    ("54-general-topology", "General topology", "J"),  # 54-XX, tags J...
    ("55-algebraic-topology", "Algebraic topology", "X"),  # 55-XX, tags X...
    ("57-manifolds-and-cell-complexes", "Manifolds and cell complexes", "ZB"),  # 57-XX, tags ZB...
    ("58-global-analysis", "Global analysis, analysis on manifolds", "ZC"),  # 58-XX, tags ZC...
    ("60-probability", "Probability theory and stochastic processes", "Y"),  # 60-XX, tags Y...
    ("62-statistics", "Statistics", "ZD"),  # 62-XX, tags ZD...
    ("65-numerical-analysis", "Numerical analysis", "ZE"),  # 65-XX, tags ZE...
    ("68-computer-science", "Computer science", "ZF"),  # 68-XX, tags ZF...
    ("70-particle-mechanics", "Mechanics of particles and systems", "ZN"),  # 70-XX, tags ZN...
    ("74-deformable-solids", "Mechanics of deformable solids", "ZO"),  # 74-XX, tags ZO...
    ("76-fluid-mechanics", "Fluid mechanics", "ZP"),  # 76-XX, tags ZP...
    ("78-optics-electromagnetism", "Optics, electromagnetic theory", "ZQ"),  # 78-XX, tags ZQ...
    ("80-thermodynamics", "Classical thermodynamics, heat transfer", "ZR"),  # 80-XX, tags ZR...
    ("81-quantum-theory", "Quantum theory", "ZL"),  # 81-XX, tags ZL...
    ("82-statistical-mechanics", "Statistical mechanics, structure of matter", "ZS"),  # 82-XX, tags ZS...
    ("83-relativity", "Relativity and gravitational theory", "ZT"),  # 83-XX, tags ZT...
    ("85-astronomy-astrophysics", "Astronomy and astrophysics", "ZU"),  # 85-XX, tags ZU...
    ("86-geophysics", "Geophysics", "ZV"),  # 86-XX, tags ZV...
    ("90-operations-research", "Operations research, mathematical programming", "ZG"),  # 90-XX, tags ZG...
    ("91-game-theory-economics", "Game theory, economics, finance, and other social and behavioral sciences", "ZH"),  # 91-XX, tags ZH...
    ("92-biology", "Biology and other natural sciences", "ZW"),  # 92-XX, tags ZW...
    ("93-systems-control", "Systems theory; control", "ZX"),  # 93-XX, tags ZX...
    ("94-information-and-communication-theory", "Information and communication theory, circuits", "ZI"),  # 94-XX, tags ZI...
]
BLOCK = {slug: (block,) if isinstance(block, str) else tuple(block) for slug, _, block in PARTS}
PART_TITLE = {slug: title for slug, title, _ in PARTS}

INPUT = re.compile(r"^\s*\\input\{entries/([^}]+)\}", re.M)
STRAND = re.compile(r"^%\s*strand:\s*(\S+)\s+(.+?)\s*$", re.M)


def series(items):
    """The items in words, with the serial comma (AGENTS.md, "Rules for content", 4):
    "A", "A and B", "A, B, and C"."""
    items = list(items)
    if len(items) < 3:
        return " and ".join(items)
    return ", ".join(items[:-1]) + ", and " + items[-1]


def part_files(latex_dir=LATEX):
    """The part.tex files, as stems ("polish-groups/part"), in document order."""
    main = (Path(latex_dir) / MAIN).read_text(encoding="utf-8")
    return [name for name in INPUT.findall(main) if name.endswith("/part")]


def toc_areas(myst_dir=MYST):
    """The areas in the table of contents of myst.yml (the lines of their index.md), in
    order."""
    text = (Path(myst_dir) / "myst.yml").read_text(encoding="utf-8")
    start, end = text.find("  toc:\n"), text.find("  exclude:\n")
    toc = text[start:end] if 0 <= start < end else ""
    return re.findall(r"^    - file: ([^/\n]+)/index\.md$", toc, re.M)


def registration_errors(latex_dir=LATEX, myst_dir=MYST):
    """What is wrong with the registration of the areas: each area of PARTS has its
    part.tex input once in latex/modernmath.tex and its index.md once at the top of the
    table of contents of myst/myst.yml, both in the order of PARTS (that of MSC2020).
    The build rewrites that table of contents from the part.tex files
    (myst/tools/site_map.py), so a stale one shows only in a local build of the MyST
    site; tags.py check finds it."""
    areas = list(dict.fromkeys(slug for slug, _, _ in PARTS))
    errors = []
    for where, found in ((f"latex/{MAIN}", [name.split("/")[0] for name in part_files(latex_dir)]),
                         ("the toc of myst/myst.yml", toc_areas(myst_dir))):
        twice = sorted({area for area in found if found.count(area) > 1})
        missing = [area for area in areas if area not in found]
        unknown = [area for area in dict.fromkeys(found) if area not in areas]
        if twice:
            errors.append(f"{where}: {', '.join(twice)} listed more than once")
        if missing:
            errors.append(f"{where}: no line for {', '.join(missing)}")
        if unknown:
            errors.append(f"{where}: {', '.join(unknown)} is not an area of "
                          "latex/tools/layout.py (PARTS)")
        if not (twice or missing or unknown) and found != areas:
            k = next(i for i, (a, b) in enumerate(zip(found, areas)) if a != b)
            errors.append(f"{where}: the areas are not in the order of PARTS (that of "
                          f"MSC2020): {found[k]} comes where {areas[k]} should")
    return errors


def stems(latex_dir=LATEX):
    """Every entry file, as a stem, in document order."""
    return stems_of(lambda name: (Path(latex_dir) / name).read_text(encoding="utf-8"))


def stems_of(read):
    """The same, given what reads a file of latex/ by its name there, as from a commit that
    is not checked out (tag_preflight.py)."""
    out = []
    for name in INPUT.findall(read(MAIN)):
        out += INPUT.findall(read(f"entries/{name}.tex")) if name.endswith("/part") else [name]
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


def primary_codes(latex_dir=LATEX):
    """The primary MSC2020 code of each page, by its stem (msc/entries.tsv, beside the folder
    of the LaTeX sources). msc/tools/msc.py check says what is wrong with the file."""
    return read_codes((Path(latex_dir).resolve().parent / CODES).read_text(encoding="utf-8"))


def read_codes(text):
    """The same, from the text of msc/entries.tsv."""
    lines = text.splitlines()
    if not lines:
        return {}
    rows = [line.split("\t") for line in lines if line.strip() and not line.startswith("#")]
    stem, primary = rows[0].index("stem"), rows[0].index("primary")
    return {row[stem].strip(): row[primary].strip() for row in rows[1:]}


def page_labels(latex_dir=LATEX):
    """The label of each page, by its stem, in document order: "18A05.1" is the first page,
    in document order, whose primary MSC2020 code is 18A05. That order is also the order of
    the pages under a subject in the menu. An introduction has the class of its area, as
    "18-XX", and the front matter, the root of the tree, has "0".

    The labels are not stored: a new page, or a page whose code changes, can change those of
    the pages after it under its code. The permanent name of a page is its tag
    (page_tags.py), as 05C35+triangle-removal-lemma."""
    codes, count, out = primary_codes(latex_dir), {}, {}
    for stem in stems(latex_dir):
        if stem == FRONT:
            out[stem] = "0"
        elif is_intro(stem):
            out[stem] = f"{part_of(stem)[:2]}-XX"
        else:
            code = codes.get(stem)
            if not code:
                raise SystemExit(f"{stem} has no line in {CODES}: its page has no label. Add the "
                                 "line, with its primary MSC2020 code")
            count[code] = count.get(code, 0) + 1
            out[stem] = f"{code}.{count[code]}"
    return out


PAGE_LABEL = r"(?:0|\d\d-XX|\d\d[A-Z]\d\d\.\d+)"  # what page_labels() gives, as a pattern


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
