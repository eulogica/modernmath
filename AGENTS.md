# Instructions for authors and AI agents

This file is the shared brief for anyone, human or AI, who edits this
repository: Claude, Codex, Copilot, Cursor, Gemini or a coauthor. Read it before
changing anything. (CLAUDE.md and similar files should simply point here.)

## What this is

**ModernMath**, a living, hypertextual encyclopaedia of modern mathematics,
published at <https://modernmath.com>. Editor: LogicArtificialis. Its entries lie in
the **areas** of MSC2020 (see "Areas and parallel work" below). It is currently a **prototype with
two parallel versions of the same entries**, kept so the two toolchains can be
compared:

| Folder   | Source format  | Built with                         | Extras                                         |
|----------|----------------|------------------------------------|------------------------------------------------|
| `latex/` | LaTeX          | plasTeX + plastexdepgraph, pdflatex | permanent tags, dependency graph, proof trees, PDF |
| `myst/`  | MyST Markdown  | Sphinx + myst-parser + sphinx-proof | hover previews of references, search           |

Both use the bibliography in `references/`. When one version is chosen, delete
the other and this table.

## Areas and parallel work

The entries of ModernMath are arranged in the tree of MSC2020 (see "The tree of
ModernMath" below): each entry lies in the **area** of its primary MSC2020 code,
and within the area in the group of its **sub-area**. The areas that hold entries,
their folders and their tag blocks are listed in `latex/tools/layout.py`, which
every tool reads; in the LaTeX document and in the code of the tools an area is a
*part* (`\part{...}`, `layout.PARTS`, `part.tex`).

| Area of MSC2020 | Folder | Tag block |
|---|---|---|
| 03-XX Mathematical logic and foundations | `03-mathematical-logic` | `9` |
| 06-XX Order, lattices, ordered algebraic structures | `06-order` | `A` |
| 12-XX Field theory and polynomials | `12-field-theory` | `B` |
| 16-XX Associative rings and algebras | `16-associative-rings` | `C` |
| 18-XX Category theory; homological algebra | `18-category-theory` | `D` |
| 20-XX Group theory and generalizations | `20-group-theory` | `E` |
| 22-XX Topological groups, Lie groups | `22-topological-groups` | `F` |
| 30-XX Functions of a complex variable | `30-complex-variable` | `I` |
| 37-XX Dynamical systems and ergodic theory | `37-dynamical-systems` | `G` |
| 46-XX Functional analysis | `46-functional-analysis` | `H` |
| 54-XX General topology | `54-general-topology` | `J` |

The areas replaced, on 2 December 2026, the nine parts into which the former wikis
had been merged (category theory, noncommutative algebra, ordered algebraic
structures, topological algebra, Polish groups, Borel complexity, Banach spaces,
C*-algebras, topological dynamics). The tags those parts assigned (blocks `0`-`8`)
keep naming their items; `legacy/moved-pages.tsv` forwards their old addresses;
the `.bib` files in `references/` are still those of the parts; and the
introductions of the areas, and some entries, still speak of "the entries on
Banach spaces" and the like.

An area owns these files, and only work on that area changes them:

* `latex/entries/<area>/`: its entries, `00-about.tex` (its introduction) and
  `part.tex` (`\part{...}`, the strands of the map, the `\input` lines in order);
* `myst/<area>/`: the MyST twins, with `index.md` as the twin of `00-about.tex`;
* the tags of its block in `latex/tags` (`tags.py assign` gives a new label the
  next tag of its area's block, so areas never assign the same tag);
* `formal/links/<area>.yaml`: the links from its statements to formal proofs.

Shared files change only with care, in a pull request of their own: the front
matter (`latex/entries/00-modernmath.tex`, `myst/index.md`), `latex/modernmath.tex`,
`references/*.bib`, `myst/myst.yml`, `msc/entries.tsv` (one line per entry, so two
branches can each add their line), the tools and this file. Several sessions can
work at once, each on its own branch and its own area, without conflicts.

**Adding an entry.** Choose its MSC2020 codes as for a paper, from the official
list (`msc/MSC_2020.csv`): the primary code decides where it goes. Put its two
files in the folder of the area of that code, give them the same name, numbered in
the order of the area's `part.tex`, and add its `\input` line to `part.tex` in the
strand of its sub-area (the strands are named `% strand: <first entry> 46Bxx
Normed linear spaces ...`). The sub-areas of an area come in the order of MSC2020;
within a sub-area, put the entry after the entries it relies on. If its sub-area
has no strand yet, add one, in order. If its area has no folder yet, add the area:
its folders, `part.tex`, an introduction in both versions (as the other areas'
introductions: what its entries treat, the entries by sub-area, its relations to
other areas and its conventions), a line in
`layout.PARTS` with the next free tag block, and its `\input` line in
`latex/modernmath.tex` and its `toc` entry in `myst/myst.yml`, both in the order of
MSC2020. Add the entry's line to `msc/entries.tsv`. `python3 msc/tools/msc.py
check` fails when an entry is not in the area and sub-area of its primary code.

A result belongs to one entry, the one whose subject it is; other entries cite it
by its label instead of stating it again. Before adding a definition or theorem,
search the whole encyclopaedia for it (`grep -rn "label{" latex/entries`).

**One kind of entry.** All entries are of one kind and follow the same rules; none
is set apart for readers or for proofs. An entry states its definitions and results,
with the works they come from and, where it gives them, their proofs.

**Reproduced preprints.** An entry may reproduce, at its end, the preprints (or
papers) its results come from, one part for each. A reproduced part opens with a
subsection labelled `sec:proofs-<slug>` and titled "Proofs: ...", whose paragraph
says what is reproduced, from which version, and every amendment (rule 7); the
preprint's sections follow as subsections, and the part runs to the next such
subsection or to the end of the entry. A long paper may be reproduced across
consecutive entries, whose openers say so. A result is stated once: where the
preprint restates a result that the entry states before the reproduced part, the
restatement is left out, the preprint's proof of it becomes the proof of the entry's
statement (`\proves{label}`), and references to the preprint's label point to the
entry's; when the preprint's statement says more than the entry's, both stay and the
entry's statement is proved from the preprint's. A retired label keeps its tag and
is recorded in `legacy/merged-labels.tsv` (old label, label that holds it), so that
its tag page names the statement that holds it. The reproduced parts replaced, on
11 December 2026, the Proofs entries, which had pages of their own;
`legacy/moved-pages.tsv` forwards their addresses.

**Where proofs go.** A proof comes straight after its statement, in the same entry,
in both versions. The one exception is the reproduced part of an entry: there a
proof stays where the preprint puts it (the proof of a main result comes after the
lemmas it uses, whether the result is stated in the preprint or earlier in the
entry), with `\proves{label}`. A result stated outside a reproduced part whose
argument is in one, and which the preprint does not state as such, is proved
under its statement by a short proof that cites the results of the reproduced part
("This is Theorem~\ref{...}"), with those results in its `\uses`. Both sites show
every proof folded under its statement: they move the proofs placed elsewhere there,
leaving a note at the old place, and show, inside a proof outside the reproduced
parts, the statements of the reproduced parts in its `\uses` with their proofs (see
"MyST version" below). Do not copy a proof by hand.

## Rules for content

1. **Never invent mathematics or attributions.** Every theorem attributed to
   someone must be checked against the original paper (statement, hypotheses,
   year) and cited with a key from the bibliography. If you cannot check a
   claim, do not add it; write it in an issue instead.
2. **Bibliography.** Add a BibTeX entry only after checking it against the
   publisher, MathSciNet, zbMATH or arXiv. Give a DOI only if you confirmed it.
   Put it in `references/shared.bib` when entries of several of the former parts
   cite it, and otherwise in the `.bib` file of the former part whose entries cite
   it (a new subject: `references/shared.bib`); a key is defined in one file only.
   A work an entry needs but whose full text cannot be read through the Zotero
   connector (no file, a DjVu file, a PDF that Zotero has not indexed, or an
   incomplete scan) goes in `ledger/modernmath.bib`, the single ledger of
   missing sources (biblatex, with its status in `keywords` and the Zotero
   records in `annotation`; see the header of the file). Nothing cites its
   keys. Remove an entry as soon as its full text is readable in Zotero.
3. **Keep the two versions in sync** while both exist: the same entry, the same
   statements, the same wording.
4. Language: British English ("neighbourhood", "colouring", "encyclopaedia").
5. Conventions are fixed in the introduction of each area, for the entries they
   concern; an entry that departs from them says so. In topological dynamics:
   topological groups and compact spaces are Hausdorff; actions are left actions;
   uniformities as in the definition of right uniformly continuous functions
   (`def:ruc` / `def-ruc`).
6. The editor of ModernMath is LogicArtificialis. Never call Martino Lupini
   "the editor": name him as the entry's attributions do (Lupini, or
   LogicArtificialis for the preprints whose results are credited to it).
   The introductions of the areas carry no status notes on the entries.
7. **Write every entry so that it can become a roadmap for Tau Ceti** (LEAN-PLAN.md,
   "Exporting to Tau Ceti as roadmaps"): each statement unambiguous, with its
   hypotheses stated; no gaps, so every statement's `\uses` lists everything it
   rests on; a definition with its basic theory; the notions of Mathlib and Tau Ceti
   named as they name them; conventions fixed in the area's introduction; the text
   timeless and definite (what holds, never "optional" or "later", no account of how
   it was revised). This is the standard for the entries already written as well as
   for new ones: `python3 latex/tools/roadmap_ready.py` reports, entry by entry, what
   can be checked mechanically (references missing from `\uses`, statements that lean
   on text outside them, results with no proof and no source, definitions that no
   result uses, statements that depend on themselves through `\uses`: a roadmap is
   built in layers, so the dependencies have no cycles, and a proof never lists its
   own statement). In the reproduced part of an entry the reproduced text is amended
   where this rule requires it, and the paragraph that opens the part lists the
   amendments: a source the
   preprint names in its text goes into the statement's header, an argument it gives
   in its text becomes the proof, a deduction it leaves out is written as a proof that
   begins "(Added for the encyclopaedia.)", and a statement that leans on the text
   around it states its hypotheses, uses a definition, or names the place that fixes
   its notation ("With the notation of Section~\ref{...}"); a reference that only
   points to another statement says so ("compare", "see also"); and a statement that
   bundles a result with a consequence of later results, so that it depends on itself
   through them, is split in two. Apart from these
   amendments and the editorial changes each introduction names (spelling, macros,
   labels), the reproduced text is kept as it is. The export keeps the tree of
   ModernMath: the MSC2020 codes, not Tau Ceti's list of roadmaps, decide where an
   entry lies.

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
with the entry. Choose the codes as for a paper, from the official list; the
primary code decides the folder of the entry's area and the strand of its sub-area
(see "Areas and parallel work").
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

Run `python3 latex/tools/status.py` to see the counts by area and the results
with no source, hence no flag.

## Formalisations (`formal/`)

Statements can be linked to the declarations that formalise them in Mathlib (or
another Lean library), in `formal/links/<area>.yaml`; the site shows the links,
reproduces the declarations with credit and marks formalised statements in the
proof trees. `formal/README.md` explains the files and the steps. The rules for
content apply: link a declaration only after reading it, at the pinned commit,
against the statement, and say in the link's note how the two differ. Links
belong to the area of their statement's entry. Run `python3 formal/tools/check.py` after
changing them. Link to Mathlib when it formalises the statement, and otherwise to
Tau Ceti (`source: tauceti`), a library downstream of Mathlib written by AI
contributors under human-directed roadmaps; ModernMath's Lean code imports in the
same order (formal/README.md, "Mathlib first, then Tau Ceti"). Both sites show the
full code of each linked declaration, read by `formal/tools/locate.py` from a
checkout of the library at the pinned commit, with its credit; run it again after
changing links. LEAN-PLAN.md plans the next step:
Lean code for every definition, and Lean code and certificates for every result, in
ModernMath's own Lean library. That code is released under the Apache License 2.0,
Mathlib's licence (`formal/lean/LICENSE`), and is written to Mathlib's standards
(its file header, naming conventions, style and documentation guidelines) so that
it can be submitted to Mathlib.

`formal/LEDGER.md` keeps the ledger of the Lean code by provenance and human review:
(1) native to ModernMath, not reviewed by a person; (2) native and reviewed by a person,
or from Mathlib or Tau Ceti, whose code ModernMath accepts without review (LEAN-PLAN.md,
"Decided"). Run `python3 formal/tools/ledger.py`
after changing the Lean library or the links, and commit the result: the build fails
when the ledger is out of date. A review is recorded in `formal/reviews.yaml` only by
the person who made it; never add, change or remove a record yourself, and never move
code into the second group by any other means (formal/README.md, "The ledger").
`formal/upstream.yaml` records how far ModernMath's own code has gone towards Mathlib or
Tau Ceti (revising, proposed, accepted); you may add or change a record, with the link
of the proposal, only in a pull request that the editor approves (formal/README.md, "The
way upstream").

## LaTeX version (`latex/`)

* One file per entry in `latex/entries/<area>/`, input in order from the area's
  `part.tex`; `latex/modernmath.tex` inputs the front matter
  (`entries/00-modernmath.tex`) and the areas, in the order of MSC2020.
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
  `build.sh`). The first character of a new tag is the block of the label's area
  (`H…` for Functional analysis); tags assigned before 2 December 2026 begin with
  the block of the former part (`2…` for Polish groups) and keep it when their
  item moves. Topological dynamics keeps its tags from before the merge, and
  `legacy/<part>.tsv` records the old tags of the other former wikis. The file is **append-only**: never edit, reorder, reuse or
  delete a line, even if a statement is moved, renumbered, reworded or
  removed. Commit the updated `tags` file together with the new labels. Work on
  the same block done in parallel can take the same next tags; `tags.py check`
  (run by the build, on a pull request as merged with `main`) fails when `latex/tags`
  gives one tag to two labels or two tags to one label. The lines of the work not
  yet merged are the ones to change, since no published page uses them yet: drop
  them and run `tags.py assign` again, which gives their labels the next free tags
  in the same order.
* **One `\label` per item.** plasTeX keeps only the last label of an item, so a
  `\uses` of another one is lost and the dependency drops out of the proof
  trees. `tags.py check` fails on an item with two labels.
* Build: `cd latex && ./build.sh` → `_site/latex/index.html` and
  `latex/modernmath.pdf`.

## MyST version (`myst/`)

* One Markdown file per entry in `myst/<area>/`, with the same file name as its
  LaTeX twin; the area's introduction is `myst/<area>/index.md`. The front page,
  `myst/index.md`, is kept short: the search, the map of the areas, the cards of the
  views and the areas of MSC2020 that hold entries. "How to read ModernMath" and the
  descriptions of the areas are on the guide, `myst/guide.md` (modernmath.com/guide/),
  which has no LaTeX twin of its own: in the LaTeX version the same text is in the
  front matter (`latex/entries/00-modernmath.tex`), so a change to one goes into the
  other. Each area is a
  folder of the site: modernmath.com/<area>/<entry>, where mystmd drops the
  numbers in front of the folder and file names (modernmath.com/functional-analysis/uniform-convexity/).
  Renaming a file changes its address: add the old address to
  `legacy/moved-pages.tsv`, so that it forwards to the new one.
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
  and its proof use, what uses it, its tag and its proof tree. On the LaTeX site
  `postprocess.py` adds the same block. Its style is in `myst/encyclopaedia.css`.
* Every proof is shown folded under its statement, on both sites and on every
  page (click "Proof" to open it; the LaTeX site also has a button that opens all
  the proofs of a page). The PDF shows the proofs where the sources put them.
  * A proof that the sources give away from its statement (in a reproduced part,
    the proof of a main result after its lemmas, whether the result is stated in
    the preprint or earlier in the entry) is moved under its statement, and a
    note "The proof of Theorem N is shown under its statement" stays where it was
    (`relocated()` in `latex/tools/site_map.py`).
  * A proof outside the reproduced parts shows, inside it, each statement of a
    reproduced part in its `\uses` (definitions apart), with that statement's
    number, a link to it and its proofs, so that the full argument is under the
    statement (`cited_from_proofs()`). The copies drop the labels of their
    equations, so references still lead to the originals.
* Each reproduced part opens with its roadmap, after the paragraph of its opening
  subsection: the subsections of the part in order, with an arrow from one
  subsection to each subsection that uses one of its results
  (`myst/widgets/entry-roadmap.mjs`, from `roadmap()` in
  `latex/tools/site_map.py`, which reads the parts with `parts` and the part of each
  statement and proof). A result stated in one subsection and proved in another,
  such as a main result, counts as part of the subsection of its proof, and a
  result stated earlier in the entry and proved in the part is listed as proved
  there.
* All of this is added at build time from the LaTeX sources, by
  `myst/tools/site_map.py` and `postprocess.py`: do not add `:class: dropdown`,
  copies of proofs or such lists by hand. Give every subsection of a reproduced part
  a `\label`, so that the roadmap can link to it.
* Write maths in titles and in the `.bib` files as TeX, as everywhere else.
  mystmd shows page titles and bibliography entries as plain text, so the same
  step writes the maths in MyST page titles in Unicode ("S∞") and has the build
  read copies of the `.bib` files with their maths in Unicode. `postprocess.py`
  does the same for browser-tab titles and tooltips on the LaTeX site. Never
  put Unicode maths in the `.bib` files themselves: pdflatex rejects characters
  such as 𝕊 or ∞.
* The front page of both versions shows the map of ModernMath, drawn by
  `myst/widgets/encyclopaedia-map.mjs`: the areas, the entries of each by
  sub-area, and for each sub-area a map of its results. Its data come from the
  LaTeX sources through `latex/tools/site_map.py`; each area's `part.tex` names the
  first entry of each of its strands, one per sub-area, in a `% strand:` line, and
  an entry belongs to the strand of the entry before it. The map draws the main
  results of the reproduced parts, not their lemmas. In
  `myst/index.md` the line `% map-of-the-encyclopaedia` marks where the map
  goes; on the LaTeX site `postprocess.py` puts it under the title.
* The same files build with two engines:
  * Sphinx (older engine, configured in `myst/conf.py`):
    `cd myst && ./build.sh` → `_site/myst/index.html`.
  * mystmd (newer engine, Jupyter Book 2, configured in `myst/myst.yml`):
    `cd myst && myst start` for a live preview, `myst build --html` for a
    static site in `myst/_build/html`. Both pick up the files of each area whose
    names start with a digit (the `pattern:` lines of `toc:` in `myst.yml`, and a
    `:glob:` toctree in each area's `index.md`), so a new entry needs no change
    there; at build time `myst/tools/site_map.py` replaces the patterns by the
    entries grouped by sub-area, in the order of `part.tex`. mystmd warns about the toctree directives; that warning is expected
    while both engines are used.

## Figures (both versions)

* Figures are SVG files in `figures/`, shared by both versions and drawn by
  one script per former part, `figures/make_<part>.py` (standard library only; run it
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
* The reproduced parts of the entries reproduce preprints. A figure there is a supplement placed
  after the proof it illustrates, never a change to the reproduced text (rule 7
  says which changes are made), and
  its caption ends with "(Illustration added for the encyclopaedia.)".
* Figures follow the rules for content: they show what the text says, with its
  notation, and add no claims of their own.
* The logo of ModernMath is not a figure: it is in `images/modernmath/`, drawn as
  vectors in two colours (navy `#012c68`, green `#098a4d`), with no number, label or
  tag: an outlined navy M whose middle grows into roots with green leaves, traced from
  the image the editor chose. The editor made it the logo again on 11 December 2026,
  in place of a solid navy M with a small green tree that had replaced it for a few
  hours because its thin lines are faint at small sizes; do not change the logo
  without the editor's decision. `logo.svg` is the logo in the
  header of the MyST site and `logo-dark.svg`, with light lines for the navy, its
  dark-mode variant (`logo_dark` in `myst/myst.yml`); `icon.svg` is the logo on a white rounded tile, the favicon of
  the LaTeX site, the search and the "Page not found" page and the link to the
  front page at the right of the LaTeX site's header (`add_chrome()` in
  `postprocess.py`); `favicon.ico`, drawn from `icon.svg` (16 to 256 pixels), is the
  favicon of the MyST site, which mystmd serves as `/favicon.ico`, and so of the
  pages that use that address.
* The artwork of ModernMath is not a figure either: it is in `images/modernmath/art/`,
  raster pictures in the colours of the logo, cropped and compressed from images that
  the editor chose (and cleaned of generator watermarks), with no number, label or tag.
  `hero-light.jpg` is the banner under the title of the MyST front page and
  `hero-dark.jpg` its dark-mode version (two `{image}` blocks with the classes
  `mm-hero mm-hero-light` and `mm-hero mm-hero-dark`, switched in
  `myst/encyclopaedia.css`); `postprocess.py` puts `hero-light.jpg` at the top of the
  LaTeX site's title page, and both head the README. The `explore-*.jpg` pictures head
  the cards on the MyST front page that lead to the search, the dependency graphs, the
  proof trees, the atlas, the LaTeX version and the formalisation:
  `myst/tools/site_map.py` (`EXPLORE`) writes them at the comment
  `% explore-modernmath` at build time, since the Sphinx check knows no cards.
  `not-found.jpg` heads the "Page not found" page (`legacy_pages.py`), and
  `social-card.jpg` (1200 by 630 pixels, the logo's emblem with the name and subtitle
  of ModernMath) is the `thumbnail` of the MyST front page, which mystmd gives as the
  picture of links to it (`og:image`) and to every page without a picture of its own.
  `emblem.jpg` is the uncropped picture of the banner, from which the social cards
  are drawn. Each area has, in `images/modernmath/art/areas/`, a banner
  (`<area>-banner.svg`, and `<area>-banner-dark.svg` for dark mode: its code in
  MSC2020 in large numerals beside a network of nodes drawn from a seed made of the
  code), which `myst/tools/site_map.py` puts under the title of the area's
  introduction at build time, and a social card (`<area>-card.jpg`, the emblem with
  the name of ModernMath and the area's title), the picture of links to the area's
  pages. `tools/art/area_art.py` draws both from `latex/tools/layout.py` (PARTS): run
  it when an area is added or renamed; an area without them simply has no banner and
  the card of the front page. The artwork illustrates nothing in the text, so it
  never goes into an entry.
* mystmd writes the `og:image` of a page only as a path within the site and no other
  tags for link previews, and it opens every full address in a new tab, including
  the top menu and the links to the search, the graphs, the atlas and the LaTeX
  version, which are not MyST pages. Right after the MyST build, `myst/tools/head_tags.py`
  completes the head of every MyST page: `og:image` as a full address (the area's
  card on the pages of an area that have no picture of their own),
  `twitter:card`, `og:url`, `og:description` (the page's `description`, otherwise the
  subtitle of ModernMath), `<link rel="canonical">`, the home-screen icon
  `/apple-touch-icon.png` (from `images/modernmath/apple-touch-icon.png`), and a small
  script that opens links to modernmath.com in the same tab (links to other sites,
  downloads and clicks with a modifier key keep their behaviour); `myst/encyclopaedia.css`
  hides mystmd's "external link" icon on these links. A page's own
  `description` in its front matter is used wherever it is given. Once the whole
  site is built, `head_tags.py --rest` gives the other pages (the LaTeX version and
  its tag pages, the search, the graphs, the atlas, the proof trees and `/msc/`) the
  same link previews: the card of the page's area where it has one (from the source
  file of a LaTeX page or tag page, the code of a class, or the graph's area),
  otherwise the social card, and as description a tag page's "How to cite" line, the
  page's own description or the subtitle, always in Unicode, never TeX.
* The editor's mark, monogram, seal and emblem are not figures either: they are
  images in `images/logicartificialis/`, taken from <https://logicartificialis.org>
  and resized, with no number, label or tag. The monogram is under the editor's
  name on the front page and the title page (in dark mode the MyST front page shows
  `monogram-dark.png`, the same monogram in light grey and gold on a transparent
  ground, switched in `myst/encyclopaedia.css`); the seal and the "Meaning guides"
  emblem stand side by side, without captions, at the end of the front page
  (MyST: a `list-table` with class `la-emblems`; LaTeX: `\emblem{file}{alt}`, whose
  alt text `postprocess.py` puts on the web page). The mark (`mark.svg`,
  `mark.ico`) was the favicon and header logo of both sites until the logo of
  ModernMath replaced it.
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
  at the root, each area at `/<area>/`, LaTeX build at `/latex/`, proof tree at
  `/proof-tree/`, dependency graphs and Obsidian vaults at `/depgraph/`, the atlas at
  `/atlas/`, the search at `/search/`). Until the switch-over in MERGE-PLAN.md, work on the branch
  `modernmath` or on branches made from it. Work on a branch and
  open a pull request; the build workflow in `.github/workflows/build.yml` must
  pass before merging.
* Besides building, the workflow fails if a label has no tag or an item has two
  labels (`latex/tools/tags.py check`); if a MyST statement has no LaTeX twin or
  the proofs of an entry are not in the LaTeX order (`myst/tools/site_map.py`);
  or if raw TeX shows anywhere on the built site, such as maths in a MyST page
  title or a stray `\label` in a MyST file (`latex/tools/check_site.py`).
* The dependency graph of each area (`/depgraph/<area>/`) is written by
  `latex/tools/depgraph.py` from the same `\uses` lists as the proof trees, with the
  links implied by others removed; the same step zips the Obsidian vaults of
  `tools/obsidian/make_vaults.py` for download. At build time, too, the link to the
  graph goes under the title of each area's introduction, and the graph of each entry
  is folded under the head of its page, in both versions; the links block of each
  statement links to its place in the graph (`#s=<label>`), and the menus of both
  sites link to `/depgraph/`. Nothing in them is edited by hand.
* The atlas (`/atlas/`) is written by `latex/tools/atlas.py` from the same data: the
  `\uses` lists, the flags, the formal links and, when they are there, the ledger
  (`formal/ledger.json`) and the certificates. Each statement lies farther from the
  centre the more of what it rests on remains to be formalised (the docstring of
  `atlas.py` gives the formula; no distance is set by hand), each area in a sector in
  the order of MSC2020 and each entry on a ray. The data are also published as
  `/atlas/atlas.json`. The links block of each statement, the place of each entry in
  the tree, the pages of the classes of MSC2020 that hold entries, the dependency
  graphs and the notes of the Obsidian vaults link to their place in the atlas
  (`#s=<label>`, `#entry=<source file>`, `#msc=<code>`, `#area=<area>`).
* The search (`/search/`) is written by `latex/tools/search.py` from the same data: the
  statements (title, tag, label, kind, number, flag), the entries with their MSC2020
  codes, the areas and every class of MSC2020, in `/search/index-v2.json`; the text of the
  statements and proofs as plain text, in `/search/text-<id>.json`, the file that the
  index names, read once a query is typed and used only with the index of its own build
  (the docstring of `search.py` says how; a statement found by its text shows the words
  around the match); the search
  page and `/search/search.js`, the search box that every view loads: the LaTeX site (at
  the top of its navigation, `postprocess.py`), the proof tree, the dependency graphs,
  the tree of ModernMath (`/msc/`), the atlas, and on the MyST site the menu and the
  front page (`myst/widgets/search-box.mjs`, where `% search-of-modernmath` stands in
  `myst/index.md`). Each result links to every view that shows it. Nothing in it is
  edited by hand: a new view loads `/search/search.js` and calls `MMSearch.attach` on
  its search box (the head of `search.js` gives the options).
* Do not commit build output (`_site/`, `*.aux`, `modernmath.pdf`, ...).

## Still to do: one kind of entry on the site

The editor decided on 11 December 2026 that ModernMath has one kind of entry ("One
kind of entry", above). The texts and the entries say so; some views of the site
still offer to tell the former Proofs entries apart, though none remain. Bring them in
line in a pull request of its own:

* the "Proofs entry" pill and the dashed stars of the atlas (`latex/tools/atlas.html`,
  the field `p` of `atlas.py`);
* the "Proofs entries" checkbox and its note in the dependency graphs
  (`latex/tools/depgraph.html`, the field `proofs` of `depgraph.py`);
* the "Proofs entry" label of the search (`latex/tools/search.js`, `search.py`);
* the words "the area's entries of proofs" on the map
  (`myst/widgets/encyclopaedia-map.mjs`) and two comments of `myst/encyclopaedia.css`;
* and decide whether a proof should still show copies of the statements of a
  reproduced part that it uses when they are on the same page (`cited_from_proofs()`).

Remove this section when that is done.
