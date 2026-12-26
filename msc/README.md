# The tree of ModernMath: MSC2020

ModernMath is organised as a tree. Its root, of rank 0, is the home page of
ModernMath; the nodes of ranks 1 to 3 are the classes of the Mathematics Subject
Classification, MSC2020, and those of rank 4 its pages:

| Rank | Node | MSC2020 class | Example |
|---|---|---|---|
| 0 | root | | ModernMath |
| 1 | area | two digits | `46-XX` Functional analysis |
| 2 | sub-area | three characters | `46Bxx` Normed linear spaces and Banach spaces; Banach lattices |
| 3 | subject | five characters | `46B20` Geometry and structure of normed linear spaces |
| 4 | page | | Uniform convexity and uniform smoothness, under `46B20` |

The pages of ModernMath are the nodes of rank 4. `entries.tsv` gives, for every
page, the subject of its primary MSC2020 code, under which it is placed, and its
secondary codes, which are edges of the cross-reference graph (type `secondary
code`). Every page has exactly one line there: `tools/msc.py check` fails on a
page with no line, a line for no page, or a code that is not a subject.

The hyphen classes (`46-01` Introductory exposition, `46-02` Research exposition,
...) say what kind of work something is, not what it is about. The database keeps
them as *forms*, outside the tree.

MSC2020 also points from one class to others, in notes after its title: "[See also
46G10]", "[See mainly 22Fxx, and also 32M25]", "{For operator ergodic theory, see
mainly 47A35}". These pointers are the edges of a second graph, the
**cross-reference graph**: the tree with the cross-references added as edges. Each
edge has a type, `see also`, `see mainly` or `for ... see`; for the last, its scope
(the topic after "For"); a qualifier when the note has one (`also`, `mainly`,
`especially`, `in particular`, `through`); and the clause of MSC2020 that gives
it. A note without a code, such as "[See also the classification number -03 in the
other sections]", gives no edge.

## Files

* `MSC_2020.csv`: the official file of MSC2020, from <https://msc2020.org/MSC_2020.csv>,
  retrieved on 1 December 2026, kept byte for byte (Latin-1, CRLF; see
  `.gitattributes`). SHA-256
  `f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c`. It has 63
  areas, 534 sub-areas, 5,503 subjects and 503 hyphen classes.
* `entries.tsv`: the MSC2020 codes of the pages (above).
* `guides.yaml`: the reading guides of some classes (`03-XX` Mathematical logic and
  foundations and its sub-areas, `46Lxx` Operator algebras, `03E15` Descriptive set theory), which `tools/pages.py` writes on their pages above the
  classification. The file says what each field is.
* `encoding-fixes.tsv`: the letters that the file's Latin-1 encoding lost, written
  as `?` (Łukasiewicz, Kreĭn, Erdős, Čech, ...): 12 classes, each in its text and
  its description. The restored letters come from MSC2020-SKOS
  (<https://github.com/runnwerth/MSC2020_SKOS>), the Linked Open Data version of
  MSC2020 (Arndt et al., arXiv:2107.13877).
* `tools/msc.py`: reads both, checks them and builds the database (standard
  library only).

```sh
python3 msc/tools/msc.py check            # check the data, print the counts
python3 msc/tools/msc.py build [OUTDIR]   # msc.sqlite, msc-tree.json, msc-crossref.json
```

The output (default `msc/_build/`, not committed):

* `msc.sqlite`: tables `node` (every class, with its rank, kind, title, parent and
  the two columns of the official file; the title has typographic quotation marks and
  dashes in place of the file's TeX ones), `tree_edge`, `crossref_edge` and `meta`;
  views `tree_graph` and `crossref_graph` (the tree edges, then the
  cross-references).
* `msc-tree.json`: the tree, nested from the root.
* `msc-crossref.json`: the nodes and edges of the cross-reference graph (tree edges
  have type `tree`).

## Links to Mathlib

`mathlib.yaml` lists folders and files of Mathlib under MSC2020 classes, at the
commit in `formal/sources.yaml`. Each exact path belongs under the most specific
class that fits its main topic. Repeating the same path under that class and an
MSC ancestor is rejected. Links from other classes can record different
mathematical viewpoints, such as real elementary functions and classical special
functions.

A folder link provides navigation to material whose contents may span several
classes. It does not recursively assign every file to that MSC code. A folder and
a more specific descendant may therefore both be listed. The class pages collect
the explicitly listed links of their MSC descendants; they do not expand
directories into files. Folder containment alone cannot establish whether a
classification is useful or misleading.

The map covers the 33 areas that were added with it, whose introductions carry the
generated list, and two areas that ModernMath already had, 46-XX and 47-XX, on the
class pages only (`PAGES_ONLY` in `tools/mathlib.py`). In these two areas it lists
only the twelve modules of `Analysis/SpecialFunctions/ContinuousFunctionalCalculus`,
under both 46H30 and 47A60. Their introductions therefore carry no list, which would
understate Mathlib there, and `check` fails if one gains the lines of the list; their
class pages say that the map is partial. Their pages link the Mathlib declarations
that formalise their statements (`formal/links/`). That is a different level from
the module links of the map, which do not repeat them: a page that links, say,
`CFC.sqrt` leaves its module in the map. Mathlib material whose main subject lies in
another area is not recorded here, so a missing link is not a claim that Mathlib
lacks the subject.

```sh
python3 msc/tools/mathlib.py check [CHECKOUT]
python3 msc/tools/mathlib.py audit
python3 msc/tools/mathlib.py audit --json
python3 msc/tools/mathlib.py write
```

`check` validates the YAML structure, MSC codes, canonical paths, exact repeated
paths under MSC ancestors and generated introductions. With `CHECKOUT`, it also
checks the pinned Git commit, and that each path is a file (`.lean`) or folder
that Git tracks at that commit, spelt exactly as in the repository: the paths
are read with `git ls-tree`, so a case-insensitive file system or an untracked
file cannot hide a broken link. It does not verify mathematical suitability.
`audit` reports exact sharing and strict directory containment, with the
relationship between the two MSC classes, for human review. Its overlaps are
informational and do not make a valid map fail. The JSON report counts
code/path placements separately from distinct paths; each overlap record
describes a pair of placements. `write` regenerates both versions
of the area introductions, except those of `PAGES_ONLY`.

For every proposed classification, compare MSC2020's title and cross-references
with the module documentation at the pinned Mathlib commit. Retain a shared link
when it serves a distinct supported subject; narrow a mixed directory when its
placement would suggest specialist coverage that its contents do not support.

## On the site

`tools/pages.py SITE`, run by the workflow after the two versions are built, writes
the pages of the tree into the site:

* `/msc/<code>/` for every class (and every hyphen class, which cross-references can
  point to): its place in the tree, **all its children**, its note, the
  cross-references from it and to it, and a drawing of its neighbourhood in the
  cross-reference graph. A subject's children are the pages of ModernMath placed
  under it (rank 4); its page also lists the pages that have it as a secondary
  code. The areas of `AREA_LAYOUT` in `tools/pages.py` (a pilot: `03-XX` alone) have a
  page of another form, in the style of the MyST pages (`tools/area.css`, `tools/area.js`):
  the guide of `guides.yaml` first, then the sub-areas, each with the text that the
  introduction of the area (`myst/<area>/index.md`) gives it in its list of sub-areas, which
  unfold to their subjects (without listing their individual pages), and the cross-references
  last. Their sub-areas
  (`/msc/03Cxx/`) and subjects (`/msc/03C07/`) have the same form: a sub-area lists its
  subjects, which unfold to their pages, and a subject its pages, which unfold to a highlight
  of each, read off its sources by `tools/highlights.py`; both list the pages under other
  classes that have a secondary code there. The menu of both versions links to the areas and
  the sub-areas, and the home page to the areas alone.
* `/msc/`, the interactive tree and cross-reference graph (`tools/viewer.html`,
  styled by `tools/msc.css`): "ModernMath" shows the classes that the pages are
  placed under or name, with the pages as the outer ring, and "All of MSC2020"
  every class. `/msc/#class=46B20` opens it at a class, and
  `/msc/#entry=46-functional-analysis/15-uniform-convexity` at a page.
* `/msc/data/`: `msc.sqlite`, `msc-tree.json`, `msc-crossref.json`, and `msc.json`,
  which the interactive page reads.

The root's page is the home page of ModernMath: the line `% areas-of-modernmath` in
`myst/index.md` becomes the list of its children, the areas (`myst/tools/site_map.py`),
and `latex/tools/postprocess.py` puts the same list under "The tree of ModernMath" on
the front page of the LaTeX site.

The node of rank 4 is the page itself, on both sites. Under its title, the build writes a
folded dropdown, "Subjects, graph, tag" (on the MyST site after the label of
the page, "Page 18A05.1": its primary code and its number among the pages with that code;
on the LaTeX site the label is above the title): its place in the tree, that is its
codes from `entries.tsv`, one to a line, the primary code first and then the secondary
codes, each as the code and the title of its class linked to the page of the class at
`/msc/<code>/`, with no word for its role and no separator; then its dependency graph,
with no caption; then links to its place in the dependency graph of its area and in the
atlas, then its tag, and no link to the tree at `/msc/` (`entry_info_markdown` and `entry_info_html` in
`tools/pages.py`, called by `myst/tools/site_map.py` and `latex/tools/postprocess.py`;
AGENTS.md, "The tree of ModernMath", gives the full specification). The introduction of an
area that holds pages has the same dropdown for the area, with its class, such as `46-XX`
(`area_info_markdown` and `area_info_html`). The path from the root is a
breadcrumb at the top of the page: on the LaTeX site down to the subject of the primary
code (`crumbs_html`), on the MyST site the theme's own, down to the subject as in the
menu (`menu()` in `myst/tools/site_map.py`).

The sitemap (`tools/sitemap.py`) lists the classes that hold a page, the areas and
`SUBJECT_HUBS` (`tools/pages.py`). The pages of the other classes only repeat MSC2020 and
are left out of it, but search engines may show them.

## Updating

If MR and zbMATH revise the file, download it again, put the new SHA-256 in
`tools/msc.py` and here, and run `check`: it stops on a letter lost to the encoding
that `encoding-fixes.tsv` does not restore, and on a fix that no longer applies.

## Licence

MSC2020 is © 2020 Mathematical Reviews and zbMATH, published under the Creative
Commons licence CC BY-NC-SA 4.0
(<https://creativecommons.org/licenses/by-nc-sa/4.0/>). The files in this folder,
and the database built from them, are under the same licence, with this
attribution.
