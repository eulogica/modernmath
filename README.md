# ModernMath

*Mathematics Encyclopaedia*

<p align="center"><picture>
<source media="(prefers-color-scheme: dark)" srcset="images/modernmath/art/hero-dark.jpg">
<img src="images/modernmath/art/hero-light.jpg" width="640" alt="The emblem of ModernMath: a navy serif M entwined with a green leafy stem, in a network of blue and green nodes.">
</picture></p>

**Website: <https://modernmath.com>** (MyST version, each area at
modernmath.com/*area*/; the LaTeX version of the whole encyclopaedia is at
<https://modernmath.com/latex/>, the interactive proof tree of all statements at
<https://modernmath.com/proof-tree/>, the proof trees of the main results at
<https://modernmath.com/proof-tree/main/>, and the dependency graph of each area, with
the Obsidian vaults to download, at <https://modernmath.com/depgraph/>; each page opens
with a folded dropdown under its title, "Subjects, graph, tag", which gives
its label (such as Page 18A05.1: its primary MSC2020 code and its number among the pages
with that code), its MSC2020 codes one to a line, the primary code first, then its own graph and links to
its place in the graph of its area and in the atlas, and the introduction of each area
that holds pages opens with the same for the area (see [CONTRIBUTING.md](CONTRIBUTING.md)
and [AGENTS.md](AGENTS.md)); the atlas, every statement on one map by how much of what
it rests on remains to be formalised, is at <https://modernmath.com/atlas/>; the search of
all of them, statements by title or text, pages, areas, and classes of MSC2020, is at
<https://modernmath.com/search/>, and in a box or the menu of every page). Every page
links to its source file in
this repository. To propose a change, see [CONTRIBUTING.md](CONTRIBUTING.md).

A living, hypertextual encyclopaedia of modern mathematics. Editor:
LogicArtificialis. Its pages are arranged in the tree of the Mathematics Subject
Classification, MSC2020 ([msc/README.md](msc/README.md)): each lies in the area of its
primary MSC2020 code. The areas that hold pages so far reach from mathematical logic and
foundations to probability theory. The seed pages were drafted with AI
assistance from the literature and still await expert review. ModernMath
was formed on 28 November 2026 by merging five wikis into nine parts (MERGE-PLAN.md);
on 2 December 2026 the areas of MSC2020 replaced the parts.

The same pages currently exist in two formats, so that the two toolchains
can be compared before one is chosen:

* `latex/`: LaTeX source, built into a website with
  [plasTeX](https://github.com/plastex/plastex) and Patrick Massot's
  dependency-graph plugin, plus a PDF. Every statement has a permanent
  four-character tag (Stacks project style), a tag page with its dependencies
  and its proof tree, and a node in the dependency graph. Every page has a permanent
  tag with its MSC2020 code and a keyword, such as `05C35+triangle-removal-lemma`.
* `myst/`: MyST Markdown source, built into the website with mystmd and
  checked with Sphinx, myst-parser, and sphinx-proof. Cross-references show a
  preview when you hover over them.

A result may carry a flag for the evidence recorded here: certified by a proof assistant,
published in the literature, or only in preprints (<https://modernmath.com/latex/status.html>).
Some results have no flag.
Statements that have been formalised are linked to the declarations of Mathlib
(the Lean library) that formalise them, which the site links to, at a pinned commit, and
marks in the proof trees; see [formal/README.md](formal/README.md) and
<https://modernmath.com/latex/formalisation.html>.

Both share the bibliography in `references/` and number every statement alike. The
front page of the LaTeX version shows a map of ModernMath: the areas and what each rests on,
the pages of each area by sub-area, with the pages each one rests on, and for each
sub-area a map of its results.

## Pages

One file per page in `latex/entries/<area>/` and `myst/<area>/`, with the same file
name in both; the list of pages is the table of contents of the website.

| Topic | Where to start |
| --- | --- |
| Groups and symmetry | [Automorphism groups of countable structures](https://modernmath.com/group-theory/automorphism-groups/), [topological groups](https://modernmath.com/topological-groups/topological-groups/), and [profinite groups](https://modernmath.com/group-theory/profinite-groups/) |
| Representations and algebras | [Unitary representations](https://modernmath.com/topological-groups/unitary-representations/), [group rings and Maschke's theorem](https://modernmath.com/associative-rings/maschke/), and [C*-algebras](https://modernmath.com/functional-analysis/cstar-algebras/) |
| Functional analysis | [Normed and Banach spaces](https://modernmath.com/functional-analysis/normed-spaces/) and [classical sequence spaces](https://modernmath.com/functional-analysis/classical-sequence-spaces/) |
| Categories and logic | [Categories](https://modernmath.com/category-theory/categories/), [standard Borel spaces](https://modernmath.com/mathematical-logic/standard-borel-spaces/), and [infinitary logic](https://modernmath.com/mathematical-logic/infinitary-logic/) |

For a citation or a reading list, link to the permanent tag of the page or of the
statement. For example, the page
[05C35+triangle-removal-lemma](https://modernmath.com/latex/tag/05C35+triangle-removal-lemma.html)
is cited by its MSC2020 code and its keyword, and the
[characterisation of profinite groups (701W)](https://modernmath.com/latex/tag/701W.html)
by its four characters. The tag page of a statement gives its hypotheses, source
references, and links to the proof and its dependencies. The [Lean formalisation index](https://modernmath.com/latex/formalisation.html)
links ModernMath statements to the corresponding Mathlib declarations.

## Building locally

Requirements: TeX Live, Graphviz (with development headers), Python 3.

```sh
pip install plastex plastexdepgraph beautifulsoup4 \
            sphinx myst-parser sphinx-proof sphinx-book-theme sphinxcontrib-bibtex sphinx-tippy
(cd latex && ./build.sh)   # -> _site/latex/index.html and latex/modernmath.pdf
(cd myst && ./build.sh)    # -> _site/myst/index.html
```

The first build of the LaTeX site also needs the network: `latex/tools/libraries.py` gets
MathJax and the other libraries of the pages from npm, and puts them in `_site/libraries/`.

The MyST files also build with the newer MyST engine, mystmd (Jupyter Book 2),
which needs Node.js 22 or later:

```sh
pip install mystmd           # or: conda install -c conda-forge mystmd, or: npm install -g mystmd
cd myst
myst start                   # live preview at http://localhost:3000
myst build --html            # static site in myst/_build/html
```

The GitHub workflow builds everything on every push to `main` and on every pull
request (builds of different branches never cancel each other), and publishes the `main`
branch to <https://modernmath.com> through GitHub Pages: the mystmd
build at the root and the LaTeX build under `/latex/`.

## Licence

The text, the figures, and the data of ModernMath are under the Creative Commons
Attribution 4.0 International licence, [CC BY 4.0](LICENSE): the pages in `latex/` and
`myst/`, the figures in `figures/`, the [PDF](https://modernmath.com/latex/modernmath.pdf),
the Markdown copies, and the [data of the statements](https://modernmath.com/data/statements.json).
Anyone may copy, share, and adapt them, for any purpose, with credit: name ModernMath and its
editor, LogicArtificialis, link to the page (or to its tag or that of the statement) and to the
licence, and say whether you changed anything. For example:

> "Dual spaces and adjoint operators", ModernMath, edited by LogicArtificialis,
> <https://modernmath.com/functional-analysis/duality/>, CC BY 4.0.

The programs of ModernMath are under the [Apache License 2.0](LICENSE-APACHE): the scripts,
style sheets, page templates, and configuration that build and check the site and draw its
figures (`latex/build.sh`, `latex/depgraph.sty`, `latex/tools/`, `myst/tools/`,
`myst/widgets/`, `msc/tools/`, `formal/tools/`, `tools/`, `figures/*.py`, `.github/`, and
the like), and ModernMath's own Lean code (`formal/lean/`, [its copy of the
licence](formal/lean/LICENSE)). What they write keeps the licence of what it is made from.

Neither licence covers:

* the code, docstrings, and lists taken from Mathlib and other libraries, each under its own
  licence ([formal/README.md](formal/README.md), "Credits and licences");
* the classes of MSC2020 and the files made from them, under CC BY-NC-SA 4.0
  ([msc/README.md](msc/README.md), "Licence");
* passages quoted from other works, which remain their authors';
* the logos, emblems, and artwork in `images/`, for which no licence has been chosen yet;
* the libraries that the site serves at `/libraries/` (MathJax, KaTeX, d3, dagre, Font Awesome,
  and a style sheet of jupyter-matplotlib), each under its own licence, which is beside it there.
  They are not in this repository: `latex/tools/libraries.py` puts them on the site.

## Contributing

Changes are proposed by pull request and reviewed by the editor; see
[CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and for how to compare
revisions. Read [AGENTS.md](AGENTS.md) first. It gives the rules for content
(no unverified attributions; people and works only in the History of a page), labels,
dependencies, permanent tags, and bibliography, for human and AI contributors alike.
