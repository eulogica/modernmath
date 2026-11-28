# ModernMath: merging the five wikis into one encyclopaedia

ModernMath is the encyclopaedia. The five wikis (topological dynamics, Borel
complexity, Polish groups, ordered algebraic structures, C*-algebras) become its
parts, and Banach spaces and category theory join as new parts. This file is the
plan and the record of the merge; it is kept until the switch-over is done.

## Names

| What | Name |
|---|---|
| The encyclopaedia and the site | **ModernMath**, "a living, hypertextual encyclopaedia of modern mathematics" |
| Address | modernmath.com (modernmath.ai, www.modernmath.com and modern-math.org redirect to it) |
| Repository | `eulogica/modernmath`: this repository, renamed from `topdyn-encyclopaedia` at the switch-over (GitHub redirects the old name) |
| LaTeX document | `latex/modernmath.tex`, PDF `modernmath.pdf` |
| A field | a **part** of ModernMath, at modernmath.com/*part*/ |
| The Zenodo archive | the **ModernMath archive**, at modernmath.com/archive; its app repository `eulogica/modern-math` becomes `eulogica/modernmath-archive` |

The word "encyclopaedia" appears only in the subtitle.

## Parts

| Part | Folder and path | Tag block | Former repository | Former domain |
|---|---|---|---|---|
| Topological dynamics | `topological-dynamics` | `0…` (keeps 0001–00EA) | topdyn-encyclopaedia | topologicaldynamics.org |
| Borel complexity | `borel-complexity` | `1…` | borelcomplexity-encyclopaedia | borelcomplexity.org |
| Polish groups | `polish-groups` | `2…` | polishgroups-encyclopaedia | polishgroups.org |
| Ordered algebraic structures | `ordered-algebra` | `3…` | orderedalgebra-encyclopaedia | orderedalgebra.org |
| C*-algebras | `c-star-algebras` | `4…` | cstaralgebras-encyclopaedia | cstaralgebras.org |
| Banach spaces | `banach-spaces` | `5…` | (none yet) | banachspaces.org |
| Category theory | `category-theory` | `6…` | (none yet) | categorytheory.info |

The order of the parts is provisional; Jeff may propose another (see W5).

## Layout of the repository

```
latex/modernmath.tex                 preamble, front matter, one \input per part
latex/entries/00-modernmath.tex      the front matter: about ModernMath
latex/entries/<part>/part.tex        \part{...}, the strands of the part, its \input lines
latex/entries/<part>/NN-name.tex     the entries of the part (00-about.tex: its introduction)
latex/tags                           permanent tags, append-only, all parts
myst/index.md                        the front page of modernmath.com
myst/<part>/index.md                 the introduction of the part (twin of 00-about.tex)
myst/<part>/NN-name.md               the entries (twin of the .tex file of the same name)
references/shared.bib                works cited in more than one part
references/<part>.bib                works cited in one part
figures/<name>.svg, figures/make_<part>.py
legacy/<part>.tsv                    old tag -> new tag and old label -> new label, for redirects
tools/merge/                         the merge script (kept until the switch-over)
```

Each part owns its folders, its `part.tex`, its `.bib` file and its tag block, so
sessions working on different parts never edit the same file. The MyST table of
contents picks up each part's entries by file name, and `tags.py assign` gives a new
label the next tag of its part's block.

## Permanent tags

- Topological dynamics keeps its 514 tags (0001–00EA) unchanged and continues in block `0`.
- Every other part's tags are reassigned, in their old order, at the start of its block:
  Borel complexity from `1000`, Polish groups from `2000`, and so on. The first character
  of a tag names its part. The 724 old tags of these four parts are at most a few days old, so this is the only
  moment the change is cheap.
- `legacy/<part>.tsv` records every old tag and label with its new one. The build writes,
  at each old address under the part's path, a page that forwards to the new one: for
  example modernmath.com/polish-groups/latex/tag/0001.html to /latex/tag/2000.html.
  Together with the 301 redirects from the old domains, every old link keeps working.

## Labels that two wikis share

The merge found 17 labels used in two wikis. The merge script renames them in one
part with a suffix, so that the merged document builds; the field reviews then
consolidate them.

| Label | Wikis | Kind | Kept as is in | Renamed in |
|---|---|---|---|---|
| sec:about | all five | each wiki's introduction | topological dynamics | the others (`sec:about-bc`, ...) |
| def:g-space, def:polish-group, ex:polish-groups, prop:orbit-er-analytic, sec:actions, sec:polish-groups, thm:automatic-continuity, thm:birkhoff-kakutani, thm:effros, thm:logic-action-universal, thm:miller, thm:non-archimedean, thm:pettis, thm:universal-g-space | Borel complexity, Polish groups | the same results, written twice | Polish groups | Borel complexity (`-bc`) |
| thm:quotients | C*-algebras, Polish groups | different theorems | Polish groups | C*-algebras (`-cs`) |
| fig:bratteli | topological dynamics, C*-algebras | different figures | topological dynamics | C*-algebras (`-cs`; file `bratteli-cs.svg`) |

## Bibliography

151 keys in all; 5 keys appear in several wikis with the same work. These go to
`references/shared.bib`, the rest to the part's own file. CI checks that no key is
defined twice.

## Addresses

| Address | Content |
|---|---|
| modernmath.com/ | the ModernMath front page (MyST) |
| modernmath.com/*part*/ and /*part*/*entry* | the parts and their entries |
| modernmath.com/latex/, /latex/tag/XXXX.html, /latex/modernmath.pdf | the LaTeX version of the whole encyclopaedia |
| modernmath.com/proof-tree/ | the proof tree of the whole encyclopaedia |
| modernmath.com/archive | the ModernMath archive (the Vercel app) |

Vercel serves modernmath.com: `/archive` and the app's own files go to the archive
app, everything else to the GitHub Pages build of this repository
(`eulogica.github.io/modernmath/`). The former domains redirect with status 301,
keeping the path: polishgroups.org/x to modernmath.com/polish-groups/x, and
modern-math.org/catalog to modernmath.com/archive/catalog.

## Workstreams

| | Who | Does | Works in |
|---|---|---|---|
| W0 | coordinating session | merge script, tools, CI, routing, freeze notices, integration of W2–W5, switch-over | tools, workflow, `modernmath.tex`, `myst/myst.yml`, the archive app |
| W1 | the sessions that edit the wikis | stop editing the old repositories (notice in their AGENTS.md); continue in their part on branch `modernmath`; Banach spaces and category theory start here as parts | their part's folders |
| W2 | Slawek | consolidate the 14 duplicated results of Borel complexity and Polish groups: one home each (Polish groups), the other part cites it; check the two parts read well together | `borel-complexity/`, `polish-groups/` |
| W3 | Wilhelm | review the C*-algebras part; compare it with topological dynamics entries 20–26 (operator algebras, Cuntz algebras, Kirchberg algebras, AF algebras, inductive limits) and propose which statements belong in which part | `c-star-algebras/`, report on `topological-dynamics/` |
| W4 | Ehud | review the ordered algebraic structures part; compare it with the material on orders in topological dynamics (maximal chains, convex orders) | `ordered-algebra/`, report |
| W5 | Jeff | write the ModernMath front page and the introduction of every part, so that the encyclopaedia reads as one work: one statement of scope, editorship, status of the entries, conventions and funding (the funding statement word for word, with its two logos) | `myst/index.md`, `00-modernmath.tex`, each part's `index.md` and `00-about.tex` |

W2–W5 each work on their own branch (`modernmath-slawek`, ...), changing only their
files; W0 merges them into `modernmath`. Field reviews follow AGENTS.md: every
statement and attribution checked against the full text of the work cited.

## Phases

1. **Freeze.** A notice at the top of AGENTS.md in each old repository: no new work
   there; continue in the part on branch `modernmath`.
2. **Mechanical merge.** `tools/merge/merge.py` builds the parts from the latest `main`
   of each old repository: files moved, labels renamed as above, tags reassigned with
   their legacy tables, bibliography split, figures and widgets merged. CI must pass.
3. **Reviews.** W2–W5 in parallel.
4. **Integration.** Their branches merged into `modernmath`; CI passes; the site checked
   page by page on a local build.
5. **Switch-over** (needs your GitHub, Vercel and GoDaddy accounts):
   1. Vercel: attach modernmath.com, www.modernmath.com, modernmath.ai; set their DNS in GoDaddy.
   2. GitHub: remove the custom domain topologicaldynamics.org from this repository's
      Pages settings; merge `modernmath` into `main`; rename the repository to `modernmath`.
   3. Merge the archive app's routing change (modern-math PR #1); rename that repository
      to `modernmath-archive`.
   4. For each former domain: attach it to Vercel and replace its GitHub Pages DNS records
      with Vercel's, right after its site is taken down (a domain left pointing at GitHub
      Pages can be claimed by someone else).
   5. Archive the four other old repositories (read-only), with a README pointing to ModernMath.

## Undoing

Until step 5.2 nothing live has changed. After it: revert the merge on `main`, put
the custom domain back in Pages settings, rename the repository back, and restore the
DNS records of the former domains.

## Superseded

The five `move-to-modernmath` pull requests (one per wiki, serving each wiki at its own
path) are closed in favour of this plan.
