# Instructions for authors and AI agents

This file is the shared brief for anyone, human or AI, who edits this
repository: Claude, Codex, Copilot, Cursor, Gemini or a coauthor. Read it before
changing anything. (CLAUDE.md and similar files should simply point here.)

## What this is

**ModernMath**, a living, hypertextual encyclopaedia of modern mathematics,
published at <https://modernmath.com>. Editor: LogicArtificialis. Its fields are its
**parts** (see "Parts and parallel work" below). It is currently a **prototype with
two parallel versions of the same entries**, kept so the two toolchains can be
compared:

| Folder   | Source format  | Built with                         | Extras                                         |
|----------|----------------|------------------------------------|------------------------------------------------|
| `latex/` | LaTeX          | plasTeX + plastexdepgraph, pdflatex | permanent tags, dependency graph, proof trees, PDF |
| `myst/`  | MyST Markdown  | Sphinx + myst-parser + sphinx-proof | hover previews of references, search           |

Both use the bibliography in `references/`. When one version is chosen, delete
the other and this table.

## Parts and parallel work

The parts, their folders and their tag blocks are listed in
`latex/tools/layout.py`, which every tool reads:

| Part | Folder | Tag block |
|---|---|---|
| Category theory | `category-theory` | `6` |
| Noncommutative algebra | `noncommutative-algebra` | `8` |
| Ordered algebraic structures | `ordered-algebra` | `3` |
| Topological algebra | `topological-algebra` | `7` |
| Polish groups | `polish-groups` | `2` |
| Borel complexity | `borel-complexity` | `1` |
| Banach spaces | `banach-spaces` | `5` |
| C*-algebras | `c-star-algebras` | `4` |
| Topological dynamics | `topological-dynamics` | `0` |

A part owns these files, and only work on that part changes them:

* `latex/entries/<part>/`: its entries, `00-about.tex` (its introduction) and
  `part.tex` (`\part{...}`, the strands of the map, the `\input` lines in order);
* `myst/<part>/`: the MyST twins, with `index.md` as the twin of `00-about.tex`;
* `references/<part>.bib`: the works cited only in this part;
* the tags of its block in `latex/tags` (`tags.py assign` gives a new label the
  next tag of its part's block, so parts never assign the same tag);
* `formal/links/<part>.yaml`: the links from its statements to formal proofs.

Shared files change only with care, in a pull request of their own: the front
matter (`latex/entries/00-modernmath.tex`, `myst/index.md`), `latex/modernmath.tex`,
`references/shared.bib` (works cited in more than one part), `myst/myst.yml`, the
tools and this file. Several sessions can work at once, each on its own branch and
its own part, without conflicts.

A result belongs to one part, the one whose subject it is; other parts cite it
by its label instead of stating it again. Before adding a definition or theorem,
search the whole encyclopaedia for it (`grep -rn "label{" latex/entries`). To add
a part, add it to `layout.PARTS` and `latex/modernmath.tex`, create its folders,
and give it the next free block.

## Rules for content

1. **Never invent mathematics or attributions.** Every theorem attributed to
   someone must be checked against the original paper (statement, hypotheses,
   year) and cited with a key from the bibliography. If you cannot check a
   claim, do not add it; write it in an issue instead.
2. **Bibliography.** Add a BibTeX entry only after checking it against the
   publisher, MathSciNet, zbMATH or arXiv. Give a DOI only if you confirmed it.
   Put it in the part's `references/<part>.bib`, or in `references/shared.bib`
   when another part cites the same work; a key is defined in one file only.
   A work a part needs but whose full text cannot be read through the Zotero
   connector (no file, a DjVu file, a PDF that Zotero has not indexed, or an
   incomplete scan) goes in `ledger/modernmath.bib`, the single ledger of
   missing sources (biblatex, with its status in `keywords` and the Zotero
   records in `annotation`; see the header of the file). Nothing cites its
   keys. Remove an entry as soon as its full text is readable in Zotero.
3. **Keep the two versions in sync** while both exist: the same entry, the same
   statements, the same wording.
4. Language: British English ("neighbourhood", "colouring", "encyclopaedia").
5. Conventions are fixed in the introduction of each part. In topological
   dynamics: topological groups and compact spaces are Hausdorff; actions are
   left actions; uniformities as in the definition of right uniformly continuous
   functions (`def:ruc` / `def-ruc`).
6. Seed entries were drafted with AI assistance and are marked as not yet
   reviewed in the introduction of their part. Keep that note accurate.

## The tree of ModernMath (`msc/`)

ModernMath is organised as a tree: its root (rank 0) is the home page, and the
nodes of ranks 1, 2 and 3 are the classes of MSC2020, the Mathematics Subject
Classification: areas (`46-XX`), sub-areas (`46Bxx`) and subjects (`46B20`). The
cross-references of MSC2020 ("[See also ...]", "{For ..., see ...}") are the edges
of a second graph, the cross-reference graph: the tree with these edges added.
`msc/MSC_2020.csv` is the official file, kept byte for byte; never edit it. Its
letters lost to the Latin-1 encoding are restored in `msc/encoding-fixes.tsv`.
The entries are the nodes of rank 4: **every entry has a line in
`msc/entries.tsv`**, with the MSC2020 subject it is placed under (primary) and its
other subjects (secondary); the build fails on a new entry without one, so add it
with the entry. Choose the codes as for a paper, from the official list.
`python3 msc/tools/msc.py build` writes the database (SQLite and JSON), and the
workflow runs `msc/tools/pages.py`, which writes a page for every class at
/msc/<code>/ (its children, its cross-references) and the interactive tree and
cross-reference graph at /msc/. The root's page is the home page, which lists the
areas (`% areas-of-modernmath` in `myst/index.md`), and an entry's page is the entry
itself: the build writes its place in the tree under its title, on both sites, so
do not write it in the sources. See `msc/README.md`, which also
gives the licence of MSC2020 (CC BY-NC-SA 4.0).

## Flags of the results

Every theorem, proposition, lemma and corollary is flagged on the sites as
*certified* by a proof assistant (full green), *published* in a journal or a book
(light green) or *only in preprints* (orange). The flags are read off the sources
by `latex/tools/status.py`; keep them true by keeping the sources exact:

1. Cite in each result's header or statement the works it comes from. A result
   whose statement cites a preprint is flagged orange, even if it also cites
   published works, since part of it then rests on the preprint.
2. Enter a preprint or a manuscript (arXiv, Zenodo, a manuscript sent by its
   author) as `@misc` or `@unpublished`, and a published work by its type
   (`@article`, `@book`, `@incollection`, `@inproceedings`). When a preprint is
   published, change its entry to the published version: the results that rest
   on it turn light green at the next build.
3. A formal link with match `same` or `general` makes a result certified.
4. Where the works cited do not decide a result's flag, the editor sets it, with
   the reason, in `references/status.yaml`.

Run `python3 latex/tools/status.py` to see the counts by part and the results
with no source, hence no flag.

## Formalisations (`formal/`)

Statements can be linked to the declarations that formalise them in Mathlib (or
another Lean library), in `formal/links/<part>.yaml`; the site shows the links,
reproduces the declarations with credit and marks formalised statements in the
proof trees. `formal/README.md` explains the files and the steps. The rules for
content apply: link a declaration only after reading it, at the pinned commit,
against the statement, and say in the link's note how the two differ. Links
belong to their statement's part. Run `python3 formal/tools/check.py` after
changing them.

## LaTeX version (`latex/`)

* One file per entry in `latex/entries/<part>/`, input in order from the part's
  `part.tex`; `latex/modernmath.tex` inputs the front matter
  (`entries/00-modernmath.tex`) and the parts.
* Every section and statement has a `\label`. Prefixes: `sec:`, `def:`,
  `thm:`, `prop:`, `cor:`, `lem:`, `rem:`, `ex:` (and `fig:` for figures),
  followed by a descriptive
  slug (`thm:ellis`, not `thm:5-2`).
* Every statement lists what it depends on with `\uses{label1, label2}` right
  after `\label`, and a proof lists what it uses with its own `\uses` (after
  `\proves{label}` when it does not follow its statement). These build the
  dependency graph and, on tag pages, the "Uses / Used by" lists and the
  proof tree. The proof tree also shows the results of other works that a
  statement or proof cites with a locator, as in `\cite[Theorem~2.1]{Key}`;
  a citation after "see also" or "compare" counts as a pointer and is left
  out. The same data build the interactive proof tree of the whole
  encyclopaedia at `/proof-tree/` (`latex/tools/proof_tree_page.py`, called by
  `postprocess.py`), and the page `/proof-tree/main/` of the proof trees of the
  main results, the theorems that no other statement uses. A theorem that is
  really a step in a later proof becomes a main result if that proof does not
  list it in its `\uses`.
* Only standard LaTeX and AMS commands inside math. Do **not** define macros
  for use in formulas: the web version is rendered by MathJax, which does not
  see the preamble.
* Environments: `definition`, `theorem`, `proposition`, `corollary`, `lemma`
  (add with `\newtheorem` if needed), `remark`, `example`, `proof`.
* **Permanent tags** (`latex/tags`). Each label gets a four-character tag such
  as `000I`, assigned automatically by `latex/tools/tags.py assign` (run by
  `build.sh`). The first character is the block of the label's part (`2…` for
  Polish groups); topological dynamics keeps its tags from before the merge, and
  `legacy/<part>.tsv` records the old tags of the other parts. The file is **append-only**: never edit, reorder, reuse or
  delete a line, even if a statement is moved, renumbered, reworded or
  removed. Commit the updated `tags` file together with the new labels.
* **One `\label` per item.** plasTeX keeps only the last label of an item, so a
  `\uses` of another one is lost and the dependency drops out of the proof
  trees. `tags.py check` fails on an item with two labels.
* Build: `cd latex && ./build.sh` → `_site/latex/index.html` and
  `latex/modernmath.pdf`.

## MyST version (`myst/`)

* One Markdown file per entry in `myst/<part>/`, with the same file name as its
  LaTeX twin; the part's introduction is `myst/<part>/index.md`. Each part is a
  folder of the site: modernmath.com/<part>/<entry> (the number in front of the
  file name is dropped).
* Statements are `:::{prf:theorem} Title` blocks (also `prf:definition`,
  `prf:proposition`, `prf:corollary`, `prf:lemma`, `prf:remark`,
  `prf:example`, `prf:proof`) with a `:label:` line. Labels use the LaTeX label
  with `-` instead of `:` (`thm-ellis`).
* Cross-references: ``{prf:ref}`thm-ellis` `` for statements, `[](#sec-umf)`
  for sections. Citations: ``{cite}`Ellis1960` ``.
* Math between `$...$` or `$$...$$`, standard LaTeX only.
* There are no dependency lists or permanent tags in this version.
* Do not write numbers in the MyST files. Before `myst build`,
  `myst/tools/site_map.py` gives every statement the number of its LaTeX twin
  (`:enumerator: 5.2`) and leaves proofs unnumbered, so that both versions
  number statements alike and a reference to another page reads
  "Proposition 3.2". A statement whose label has no LaTeX twin keeps mystmd's
  own numbering, which starts again on every page.
* Do not write lists of dependencies or links to proofs by hand either. The
  same step labels every proof `proof-<label>` (from its LaTeX twin: the proofs
  of an entry come in the same order in both versions) and adds after every
  statement a short block of links, from the `\uses` lists: what the statement
  and its proof use, what uses it, where its proof is when that is in another
  entry, its tag and its proof tree. On the LaTeX site `postprocess.py` adds
  the same block. Its style is in `myst/encyclopaedia.css`.
* In the Proofs entries, a proof that comes straight after its statement is
  folded (click "Proof" to open it), while the proofs placed elsewhere, such as
  those of an entry's main results, stay open. Each Proofs entry opens with the
  statements of other entries that it proves, with links to their proofs and
  proof trees, and with its roadmap: its subsections in order, with an arrow
  from one subsection to each subsection that uses one of its results
  (`myst/widgets/entry-roadmap.mjs`, from `roadmap()` in
  `latex/tools/site_map.py`). A result stated in one subsection and proved in
  another, such as a main result, counts as part of the subsection of its proof.
  All of this is added at build time from the LaTeX sources, by
  `myst/tools/site_map.py` and `postprocess.py`: do not add `:class: dropdown`
  or such lists by hand. Give every subsection of a Proofs entry a `\label`, so
  that the roadmap can link to it.
* Write maths in titles and in the `.bib` files as TeX, as everywhere else.
  mystmd shows page titles and bibliography entries as plain text, so the same
  step writes the maths in MyST page titles in Unicode ("S∞") and has the build
  read copies of the `.bib` files with their maths in Unicode. `postprocess.py`
  does the same for browser-tab titles and tooltips on the LaTeX site. Never
  put Unicode maths in the `.bib` files themselves: pdflatex rejects characters
  such as 𝕊 or ∞.
* The front page of both versions shows the map of ModernMath, drawn by
  `myst/widgets/encyclopaedia-map.mjs`: the entries by strand, and for each
  strand a map of its results. Its data come from the LaTeX sources through
  `latex/tools/site_map.py`; each part's `part.tex` names the first entry of each
  of its strands in a `% strand:` line, and a new entry joins the strand of the
  entry before it. A strand whose title starts with "Proofs" holds the proofs of
  its part. In
  `myst/index.md` the line `% map-of-the-encyclopaedia` marks where the map
  goes; on the LaTeX site `postprocess.py` puts it under the title.
* The same files build with two engines:
  * Sphinx (older engine, configured in `myst/conf.py`):
    `cd myst && ./build.sh` → `_site/myst/index.html`.
  * mystmd (newer engine, Jupyter Book 2, configured in `myst/myst.yml`):
    `cd myst && myst start` for a live preview, `myst build --html` for a
    static site in `myst/_build/html`. Both pick up the files of each part whose
    names start with a digit (the `pattern:` lines of `toc:` in `myst.yml`, and a
    `:glob:` toctree in each part's `index.md`), so a new entry needs no change
    there. mystmd warns about the toctree directives; that warning is expected
    while both engines are used.

## Figures (both versions)

* Figures are SVG files in `figures/`, shared by both versions and drawn by
  one script per part, `figures/make_<part>.py` (standard library only; run it
  and commit the SVGs it writes; a figure's name is unique in the encyclopaedia). Edit the
  script, not the SVGs. Each SVG has a `<title>`, used as the alt text on both
  sites.
* LaTeX: a `figure` environment with `\includegraphics[width=\linewidth]{NAME}`,
  a `\caption`, `\label{fig:NAME}` and `\illustrates{label1, label2}`, the
  statements it illustrates (their proofs, or the statements themselves for a
  definition or an example). `build.sh` converts the SVGs to PDF
  and PNG with `rsvg-convert` in `latex/_figures/` (not committed) for pdflatex
  and plasTeX, and `postprocess.py` puts the SVG back on the web pages.
  Figures are numbered by section (Figure 12.1).
* MyST: the twin is a `:::{figure} ../../figures/NAME.svg` block with
  `:name: fig-NAME`, `:figclass: enc-figure`, `:alt:` (the SVG's title) and
  `:width: 100%`, and the same caption. `myst/tools/site_map.py` gives it the
  number of its LaTeX twin. Do not write numbers.
* Do not link figures from the statements by hand: both builds add "Illustrated
  in Fig. N" to the links block of every statement in its `\illustrates`.
* A figure `fig:NAME` gets an interactive version when there is a widget
  `myst/widgets/NAME.mjs` (an anywidget module that needs no data): both builds
  put it under the figure. The figure must make sense without it, as in the PDF.
* The Proofs entries reproduce preprints. A figure there is a supplement placed
  after the proof it illustrates, never a change to the reproduced text, and
  its caption ends with "(Illustration added for the encyclopaedia.)".
* Figures follow the rules for content: they show what the text says, with its
  notation, and add no claims of their own.
* The editor's mark, monogram, seal and emblem are not figures: they are images in
  `images/logicartificialis/`, taken from <https://logicartificialis.org> and
  resized, with no number, label or tag. The mark (`mark.svg`, and `mark.ico`
  drawn from it, since mystmd serves its favicon as `favicon.ico`) is the
  favicon and the logo in the header of both sites; the monogram is under the
  editor's name on the front page and the title page; the seal and the
  "Meaning guides" emblem stand side by side, without captions, at the end of
  the front page (MyST: a `list-table` with class `la-emblems`; LaTeX:
  `\emblem{file}{alt}`, whose alt text `postprocess.py` puts on the web page).
* The funding block at the end of the front page is one sentence: "This work
  is supported by ERC grant DAT (Definable Algebraic Topology), 101077154."
  The editor removed the DAT logo, the ERC and EU logos and the ERC's standard
  disclaimer from the site on 30 November 2026; do not add them again without
  the editor's decision.

## Workflow

* The contributor workflow, for people, is in [CONTRIBUTING.md](CONTRIBUTING.md).
* Every published page links to its source files on GitHub. On the LaTeX site
  `latex/tools/postprocess.py` adds these links; on the mystmd site the
  `github:` field of `myst/myst.yml` adds an edit link and
  `myst/tools/source_links.py`, run by the workflow before `myst build`, adds
  a footer. Neither needs maintaining by hand, provided the two versions of an
  entry keep the same file name. The workflow runs `myst/tools/site_map.py` at
  the same point, then restores the MyST files, so the Sphinx check sees them
  as they are in the repository.
* **Every push to `main` is published** at <https://modernmath.com> (mystmd build
  at the root, each part at `/<part>/`, LaTeX build at `/latex/`, proof tree at
  `/proof-tree/`). Until the switch-over in MERGE-PLAN.md, work on the branch
  `modernmath` or on branches made from it. Work on a branch and
  open a pull request; the build workflow in `.github/workflows/build.yml` must
  pass before merging.
* Besides building, the workflow fails if a label has no tag or an item has two
  labels (`latex/tools/tags.py check`); if a MyST statement has no LaTeX twin or
  the proofs of an entry are not in the LaTeX order (`myst/tools/site_map.py`);
  or if raw TeX shows anywhere on the built site, such as maths in a MyST page
  title or a stray `\label` in a MyST file (`latex/tools/check_site.py`).
* Do not commit build output (`_site/`, `*.aux`, `modernmath.pdf`, ...).
