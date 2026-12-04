# ModernMath: merging the five wikis into one encyclopaedia

ModernMath is the encyclopaedia. The five wikis (topological dynamics, Borel
complexity, Polish groups, ordered algebraic structures, C*-algebras) become its
parts, and Banach spaces, category theory, topological algebra and noncommutative
algebra join as new parts. This file is the
plan and the record of the merge; it is kept until the switch-over is done.

**Later change (2 December 2026).** The parts described here gave way to the areas
of MSC2020: each entry now lies in the area of its primary MSC2020 code, in
`latex/entries/<area>/` and `myst/<area>/`, and the old addresses of the parts'
pages forward to the new ones (`legacy/moved-pages.tsv`). AGENTS.md describes the
areas; the rest of this file records the merge as it was done.

## Names

| What | Name |
|---|---|
| The encyclopaedia and the site | **ModernMath**, "a living, hypertextual encyclopaedia of modern mathematics" |
| Address | modernmath.com, served by GitHub Pages from this repository; the former domains, modernmath.ai, www.modernmath.com and modern-math.org redirect to it |
| Repository | `eulogica/modernmath`: this repository, renamed from `topdyn-encyclopaedia` at the switch-over (GitHub redirects the old name) |
| LaTeX document | `latex/modernmath.tex`, PDF `modernmath.pdf` |
| A field | a **part** of ModernMath, at modernmath.com/*part*/ |
| The redirects | `eulogica/modernmath-redirects` (the former `eulogica/modern-math`, whose archive app goes offline): a Vercel project that only redirects the former domains |

The word "encyclopaedia" appears only in the subtitle.

## Parts

| Part | Folder and path | Tag block | Former repository | Former domain |
|---|---|---|---|---|
| Category theory | `category-theory` | `6…` | (none yet) | categorytheory.info |
| Noncommutative algebra | `noncommutative-algebra` | `8…` | (none) | (none) |
| Ordered algebraic structures | `ordered-algebra` | `3…` | orderedalgebra-encyclopaedia | orderedalgebra.org |
| Topological algebra | `topological-algebra` | `7…` | (none) | (none) |
| Polish groups | `polish-groups` | `2…` | polishgroups-encyclopaedia | polishgroups.org |
| Borel complexity | `borel-complexity` | `1…` | borelcomplexity-encyclopaedia | borelcomplexity.org |
| Banach spaces | `banach-spaces` | `5…` | (none yet) | banachspaces.org |
| C*-algebras | `c-star-algebras` | `4…` | cstaralgebras-encyclopaedia | cstaralgebras.org |
| Topological dynamics | `topological-dynamics` | `0…` (keeps 0001–00EA) | topdyn-encyclopaedia | topologicaldynamics.org |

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

modernmath.com is the encyclopaedia and nothing else. GitHub Pages serves this
repository's build there (custom domain modernmath.com, HTTPS by GitHub):

| Address | Content |
|---|---|
| modernmath.com/ | the ModernMath front page, with the map |
| modernmath.com/*part*/ and /*part*/*entry* | the parts and their entries |
| modernmath.com/latex/, /latex/tag/XXXX.html, /latex/modernmath.pdf | the LaTeX version of the whole encyclopaedia |
| modernmath.com/proof-tree/ | the proof tree of the whole encyclopaedia |
| modernmath.com/*part*/latex/..., /*part*/proof-tree/ | pages forwarding the former wikis' LaTeX and proof-tree addresses |

## The former domains and the archive

The Modern Math archive (the Zenodo catalog at modern-math.org, a Node app on Vercel
built from `eulogica/modern-math`) goes offline; the deposits stay on Zenodo. Its last
state stays in the history of that repository (commit 6fd5ad5 on `main`), which becomes
`eulogica/modernmath-redirects`: a Vercel project with no build and no server code,
only a list of permanent (301) redirects in `vercel.json`, keeping the path.

| From | To |
|---|---|
| topologicaldynamics.org/x | modernmath.com/topological-dynamics/x |
| borelcomplexity.org/x | modernmath.com/borel-complexity/x |
| polishgroups.org/x | modernmath.com/polish-groups/x |
| orderedalgebra.org/x | modernmath.com/ordered-algebra/x |
| cstaralgebras.org/x | modernmath.com/c-star-algebras/x |
| banachspaces.org/x, categorytheory.info/x | modernmath.com/banach-spaces/x, /category-theory/x |
| any former wiki domain /latex/encyclopaedia.pdf | modernmath.com/latex/modernmath.pdf |
| modernmath.ai/x | modernmath.com/x |
| modern-math.org/anything | modernmath.com/ |

Each also answers on its www form. (www.modernmath.com is not on this list: GitHub Pages
redirects it to modernmath.com itself.) GitHub Pages serves one domain per site and does
not redirect others, and GoDaddy's forwarding does not reliably keep the path, hence
Vercel, which also gives each domain its HTTPS certificate.

How an old link arrives:

- a page of a former wiki's MyST site: directly on the same page in its part, since
  page names did not change;
- a page of a former wiki's LaTeX site or proof tree: Vercel sends it to
  /*part*/latex/... or /*part*/proof-tree/..., and the forwarding page there sends it
  to the new address (for a tag of a renumbered part, the new tag:
  polishgroups.org/latex/tag/0001.html ends at /latex/tag/2000.html).

## Workstreams

| | Who | Does | Works in |
|---|---|---|---|
| W0 | coordinating session | merge script, tools, CI, redirects, freeze notices, integration of W2–W5, switch-over | tools, workflow, `modernmath.tex`, `myst/myst.yml`, `eulogica/modern-math` (the redirects) |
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
5. **Switch-over** (needs your GitHub, Vercel and GoDaddy accounts). Before it: the
   reviews merged into `modernmath` with CI passing, the freeze notices merged, and
   modernmath.com's for-sale listing or parking switched off in GoDaddy.
   1. Vercel: merge the redirect list into `main` of `eulogica/modern-math`. Its
      production deployment replaces the archive app: from then on modern-math.org,
      already attached to that project, redirects to modernmath.com, so the archive is
      offline. Rename the repository `modernmath-redirects`.
   2. GoDaddy: point modernmath.com at GitHub Pages (A records 185.199.108.153,
      185.199.109.153, 185.199.110.153, 185.199.111.153; `www` CNAME to `eulogica.github.io`).
   3. GitHub, this repository: merge `modernmath` into `main` (topologicaldynamics.org
      briefly shows ModernMath); in Settings → Pages, replace the custom domain
      topologicaldynamics.org by modernmath.com and, once GitHub has issued the
      certificate (up to an hour), turn on Enforce HTTPS; rename the repository
      `modernmath`; set `REPO` in `latex/tools/layout.py` to the new name.
   4. Vercel and GoDaddy, at once after step 3: attach topologicaldynamics.org and its
      www form to the redirect project and point their DNS there (until then, deep
      links into the former topological dynamics wiki find nothing).
   5. For each of the other four wikis: attach its domain and www form to the redirect
      project and point their DNS there (the old site answers until the change takes
      effect, so there is no downtime); then turn off that repository's GitHub Pages
      site and archive the repository, with a README pointing to ModernMath.
   6. Attach modernmath.ai, banachspaces.org and categorytheory.info (and their www
      forms) to the redirect project and point their DNS there.

## Undoing

Until step 5.1 nothing live has changed. After it: revert the merges on `main`, put
the custom domains back in the Pages settings, rename the repositories back, and
restore the DNS records of the former domains. The archive app can be restored from
commit 6fd5ad5 of `eulogica/modern-math`.

## Superseded

Closed in favour of this plan: the five `move-to-modernmath` pull requests (one per wiki,
serving each wiki at its own path) and pull request #1 of `eulogica/modern-math` (a
front page and the archive under modernmath.com/archive).
