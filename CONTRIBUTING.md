# Contributing to ModernMath

ModernMath, at <https://modernmath.com>, is built from this
repository. Every change goes through a pull request. The editor,
LogicArtificialis, reviews it, and the site is rebuilt automatically when the change is
merged into `main`. Comments, corrections and new pages are welcome from
invited collaborators and from anyone with a GitHub account.

Before editing, read [AGENTS.md](AGENTS.md), the shared instructions for authors
and AI contributors. Start with the [guide to your change](#your-first-change)
and use the linked sections for details.

By proposing a change you agree that your contribution is published under the licence of
what it changes: [CC BY 4.0](LICENSE) for the text, the figures and the data, the
[Apache License 2.0](LICENSE-APACHE) for the programs and the Lean code. Propose only what you may
publish under it; the [README](README.md) says what each licence covers.

## Your first change

To report an error, [open an issue](https://github.com/eulogica/modernmath/issues/new).
Include the page or statement tag, the problematic passage, and a correction or
counterexample if you have one. A report needs no checkout.

For a pull request, find the [source files](#where-each-page-comes-from),
read the relevant conventions, and choose the rows that apply.

| Change | What to edit and check |
|---|---|
| Spelling or layout | Correct shared text in both editions. A format-specific fix can stay in one. No new literature search is needed. |
| Dependencies, source lines, or formal links | Put `\uses` and statement source lines in LaTeX. Record formal links in `formal/links/`. Check the [dependency rules](#recording-dependencies-and-proofs), evidence and any affected History, proof tree, or flag. |
| Definition, result, or proof | Edit both texts. Check the exact passages, the argument, and the claims that depend on the change. Follow [Reviewing a mathematical change](AGENTS.md#reviewing-a-mathematical-change). |
| New, moved, or split page | Check for an existing home. Follow the [MSC instructions](#the-pages-of-areas-sub-areas-and-subjects), preserve tags and old links, and test both destinations. |

Use one branch. [Check the change](#proposing-a-change), commit any new tags,
and explain what changed and why. Give the passages you checked and identify
any gap. Use the missing-source report to guide your search. Leave the
attribution line out if you could not verify a suitable passage.


## What becomes public

This repository is public, and so is all that you send to it. Every commit records the name
and the e-mail address that you have set in Git, and GitHub shows your account beside your
commits, pull requests, issues, and comments. Anyone can read and copy them. They stay in the
history of the repository, and in the copies that others have made of it, even if the text is
changed later or you close your account: treat them as permanent.

To keep your e-mail address out of your commits, before you make the first one:

1. On GitHub, open **Settings**, then **Emails**, and choose **Keep my email addresses
   private**. GitHub then uses a no-reply address, which ends in `users.noreply.github.com`,
   for what you change in the browser.
2. For commits made on your computer, set that address in your copy of the repository:

   ```sh
   git config user.email "YOUR-NO-REPLY-ADDRESS"
   ```

3. With **Block command line pushes that expose my email**, on the same page of the settings,
   GitHub refuses a push that would show your own address.

This does not change the commits that you have already made.

## Where each page comes from

Every page links to its sources:

* **MyST version** (the site root). The pencil icon next to the title opens the
  page's Markdown file in the GitHub editor. The footer of each page links to
  the MyST file, to its LaTeX twin, and to their histories.
* **LaTeX version** (`/latex/`). Open **References** at the foot of the
  page for the source files and their histories. A statement's tag page
  links to its source line.

The two versions of a page share a file name, in the folder of its area of
MSC2020, the area of its primary MSC2020 code (`msc/entries.tsv`):
`latex/entries/54-general-topology/06-automatic-continuity.tex` and
`myst/54-general-topology/06-automatic-continuity.md`. The introduction of an area
is `latex/entries/<area>/00-about.tex` and `myst/<area>/index.md`. The LaTeX
front matter (`latex/entries/00-modernmath.tex`) shares text with both
`myst/index.md` and `myst/guide.md`. Update the corresponding passages.
The bibliography for both editions is in `references/`, with one file for each
of the nine parts that the areas
replaced, and `shared.bib` for works cited in several of them. A new page also
needs its MSC2020 codes; [AGENTS.md](AGENTS.md) says where it goes. All pages are
of one kind and follow the same rules: a page treats one topic, and the theorems
of a preprint go into the pages of their topics, with adapted proofs (AGENTS.md,
"Results from preprints").

### Suggesting a Lean formalisation

Give the ModernMath tag and the precise assertion covered. Link the public
declaration at a fixed revision, including its module and name. If a separate
file contains the proof, link that too. Mention any changed assumptions or
missing parts. A versioned registry entry can document the checks performed.
If you have only a lead, say so in the issue or pull request.

See [Finding external Lean proofs](formal/README.md#finding-external-lean-proofs)
for Palomar, Hexagon, and specialist libraries.

### People, works and links

The text of a page is mathematics. It names people only in the names of mathematical
objects (Glimm's theorem, a Borel set), cites no work, and links only to other pages of
modernmath.com. Credits and the literature have places of their own:

* the **History** of the page, a dropdown at the foot of the page, tells where its notions
  and results come from: who introduced and proved them, when, and in which works. In the
  sources it is the text after the line `\history` (LaTeX) or `% history` (MyST) at the end of
  the page;
* the dropdown after it, **References**, ends the page. It holds the note on the formalisation
  of the page, if there is one, with the links to Mathlib and other libraries; the links to the
  source files, the date of the last change, and the licence; and the **Bibliography**, the list
  of the works that the page cites, with links to them. Every page uses these two names. The
  build writes them, so do not write either heading in the source of a page;
* the **sources** of a statement stand in the box under it, whose title is then "Dependencies,
  links, and sources" or "Dependencies, links, Lean, and sources". For a definition they are the most
  important places in the literature where it appears, if possible with the earliest, and the places
  where it has another name or where its name means something else. For a theorem they are the
  places where it is proved, if possible with the earliest, and those where it has other hypotheses,
  is proved only in a special case, or has a flawed proof;
* in LaTeX, `\earliest` identifies the earliest qualifying passage inspected for a
  claim and `\origin` gives other selected sources of that claim. Use `\othername`,
  `\othermeaning`, `\otherhypotheses`, and `\flawed` for the distinctions they name.
  Use `\source` for external results actually used or the exact location of an
  omitted proof. AGENTS.md, "Sources of the
  statements", says what belongs in each line and what has to be checked first. Check the flag of a
  result against the evidence for the whole result (AGENTS.md, "Flags of the results").

When you add or mathematically revise a definition, a result, or a proof, look for sources. Give the
exact passages that you read, in the editions cited, and put statement source lines in
LaTeX only. If you find no source, omit the line. A work that you know only from another one goes
into the History, never into a source line. If a proof is omitted, supply a verified proof locator
or give the argument. Spelling and formatting alone need no search.

[AGENTS.md](AGENTS.md) ("People, works and links") gives the rules in full. To check a page:

```sh
python3 latex/tools/house_style.py 54-general-topology/19-t0-t1-spaces
python3 latex/tools/statement_sources.py 54-general-topology/19-t0-t1-spaces   # what has no source yet
```

### The pages of areas, sub-areas and subjects

Every area, sub-area and subject of MSC2020 has a page at `https://modernmath.com/msc/<code>/`,
and all of them have the same layout: what the class is, the pages to start with, what the class
holds, each item in a bar that unfolds, and the cross-references of MSC2020. Examples are the area
[46-XX](https://modernmath.com/msc/46-XX/), the sub-area
[03Cxx](https://modernmath.com/msc/03Cxx/) and the subject
[03C07](https://modernmath.com/msc/03C07/). The build writes these pages. If you add a page, or
change what one treats, look at three things in the same pull request:

* **the guide of its sub-area**, in `msc/guides/<NN>.yaml`, where `<NN>` is the two digits of the
  area. It says in one to three short paragraphs what the sub-area is, with links to its pages.
  From six pages on, it also lists the pages to start with. If the page is the first of its sub-area, the
  guide still begins "This sub-area is for ...": write a new one that names the page. The guide says only what the
  pages that it names state;
* **the line of its sub-area in the introduction of the area**, in both versions
  (`latex/entries/<area>/00-about.tex` and `myst/<area>/index.md`):
  `* [03Cxx Model theory](https://modernmath.com/msc/03Cxx/): theories and their models, ...`. The
  page of the area shows it under the sub-area. It names the topics of the sub-area in a line or two,
  and does not list single pages;
* **the opening of the page**: its first sentences and its named theorems are what the page of
  its subject shows of it, so they must make sense alone.

To see the result, run `python3 msc/tools/pages.py _site`, then
`python3 -m http.server -d _site`, and open <http://localhost:8000/msc/03Cxx/>.
[AGENTS.md](AGENTS.md) ("The pages of areas, sub-areas and subjects") gives the full
specification, with the fields of a guide and the form of an introduction.

## Recording dependencies and proofs

List direct inputs in `\uses` separately for the statement and for each proof.
Repeat an input if both use it. Keep a direct use even when a longer path reaches
the same statement. After changing a claim, use
[Impact in the statement explorer](https://modernmath.com/explore/#tag=93IM&view=impact)
to find its recorded users and recheck affected proofs and formal correspondences.

When several proof environments prove one statement, give them distinct optional
headings. Under the target label in [the proof register](latex/proof-groups.json),
list the headings in source order. Copy each heading exactly and add a short
plain-text title. Number the routes starting at 1. Put all required parts on
the same route. A different route must prove the whole statement independently.
For example, the geometric assertion and the remaining assertions of
[H0CH](https://modernmath.com/explore/#tag=H0CH) belong to one route.

Keep citations and formal correspondences separate from dependencies. Where
several declarations together match a result, keep them in a single link.
A correspondence alone does not certify a result.

## Proposing a change

### Small corrections, in the browser

1. Click the pencil icon, or an "edit" link in the source links of the page.
2. Make the change on GitHub. On the same branch, make the same change in the twin file of
   the other version, unless you changed only the lines that stand in the LaTeX file alone,
   such as `\uses` and the sources.
3. Choose **Propose changes**, then **Create pull request**. Describe what you
   changed and why, with references for any new mathematical or historical claim.

If you are not a collaborator, GitHub first makes a copy (a fork) of the
repository under your account, and the pull request comes from there.

### Larger changes, on your computer

Start from the project repository. This keeps `origin/main` as the base for
the tag check even if you push to a fork.

```sh
git clone https://github.com/eulogica/modernmath.git
cd modernmath
git switch -c my-change
```

After editing, run the applicable checks from the repository root. Include
the [page checks](#people-works-and-links) for changed pages.

```sh
git diff --check
python3 latex/tools/check_myst.py
python3 latex/tools/bibliography.py       # if bibliography records changed
python3 msc/tools/msc.py check           # if page classification or order changed
```

For new labels, assign the tags before submitting. Review the appended lines.
Use the actual target branch for the base check if it differs from `origin/main`.
If the target has advanced, reconcile changes before comparing tags.

```sh
python3 latex/tools/tags.py assign
git diff -- latex/tags
python3 latex/tools/tags.py check --base origin/main
```

See the [README](README.md) for build requirements. The local LaTeX build
also assigns tags. The Sphinx check is separate from the public mystmd build.
The full build workflow must pass before merging.

```sh
(cd latex && ./build.sh)
(cd myst && ./build.sh)
```

Stage the intended files, including new ones, and inspect the diff. Replace
the example paths with yours and include `latex/tags` if it changed.

```sh
git status --short
git add -- latex/entries/54-general-topology/06-automatic-continuity.tex \
  myst/54-general-topology/06-automatic-continuity.md
git diff --cached --check
git diff --cached
git commit -m "Describe the change"
```

Collaborators can push with `git push -u origin my-change`. To contribute
from a fork, first create the fork on GitHub, then use your account name below.
Add the remote only once.

```sh
git remote add fork https://github.com/YOUR-ACCOUNT/modernmath.git
git push -u fork my-change
```

Open a pull request against `eulogica/modernmath` on `main`. Preserve every
existing line in `latex/tags`. New tags are provisional until merge. The person
merging resolves any collisions (AGENTS.md, "Several open branches").
The tag of a page, such as `05C35+triangle-removal-lemma`, is
made from its primary MSC2020 code and its label (or the keyword that
`latex/page-keywords.tsv` gives to the label), so never rename the label of a page. If
you change its primary code, or merge it into another page, record the tag it had in
`legacy/page-tags.tsv` (`python3 latex/tools/tags.py check --base origin/main` says how).

### What happens next

* The build workflow runs on every pull request. It must pass before merging.
  Its log shows any LaTeX error, any missing tag, and the MyST build.
* The editor reviews the pull request. Discussion happens in its comments, and
  line-by-line suggestions can be accepted with one click.
* Once merged, the change is live on the website when the site has been rebuilt, usually
  within two hours.

## Writing pages that readers find

Readers can enter through a subject, a search result, or a single statement.
Check what they see at each of these starting points.

* **Keep rendered page content under 2 MB.** At 250 KB of MyST source, check
  the rendered size. The build reports oversized content. Split by topic
  before reaching 2 MB, taking care of old addresses and fragments as below.
* **Give the page the title a reader would search for**: the usual name of its topic, in
  words rather than symbols, and different from the titles of other pages.
* **Open with the topic and its purpose.** The first two sentences should
  make sense alone, without a numbered reference or "this page". Give a
  concrete example where it helps. In "This page contains", link to the
  statements or, on a long page, to the subsections. Explain the main results early.
* **Check the description in plain text.** The site takes up to 300 characters
  from the opening. If that loses a necessary qualification or depends on
  formula layout, supply a self-contained `description` in MyST front matter.
* **Name the results that have a name** ("Hopkins–Levitzki theorem"), in the usual
  spelling, on one line. For other central results, give a short descriptive title
  where useful. Read it alongside the opening on the MSC subject page.
* **Use descriptive links.** Link a notion at its first appearance, using
  the name of the notion as the link text.
* **Describe every figure** in its alternative text: what it shows, not that it is a figure.
* **Keep addresses and labels.** Other sites link to them. If a file has to be moved or
  renamed, add its old address to `legacy/moved-pages.tsv`. To split a page, keep its
  file, title and labels for one part, give the other part a new file, and add the two
  pages and each verified moved fragment to `legacy/split-pages.tsv` (old page,
  destination page, exact fragment). Compare the published HTML from both versions;
  unknown fragments stay on the original page. Test actual navigation before merging.

The rest is written by the build, so do not add it by hand: the dropdown "Subjects, graph,
tag" under the title, descriptions taken from the opening, dates of the
last change, the sitemap, the Markdown copies, the data of the
statements, and the licence.

## The dropdown under the title of a page

Right under the title of every page, on both sites, the build puts a folded dropdown,
**Subjects, graph, tag**. On the MyST site it opens with the label of the page, which is its
primary MSC2020 code and its number among the pages with that code, as in
"Page 18A05.1 · subjects, graph, tag"; on the LaTeX site the label is above the title. On the page of
[partial recursive functions](https://modernmath.com/mathematical-logic/partial-recursive-functions/)
it opens on:

> [03D20 Recursive functions and relations, subrecursive hierarchies](https://modernmath.com/msc/03D20/)\
> [03D10 Turing machines and related notions](https://modernmath.com/msc/03D10/)
>
> *(the dependency graph of the page)*
>
> Show this page in [the full dependency graph of its area](https://modernmath.com/depgraph/mathematical-logic/#entry=03-mathematical-logic/46-partial-recursive-functions)
> or [in the atlas](https://modernmath.com/atlas/#entry=03-mathematical-logic/46-partial-recursive-functions).
>
> To cite this page, use its permanent tag, [03D20+partial-recursive-functions](https://modernmath.com/latex/tag/03D20+partial-recursive-functions.html).

* **The subjects** are the codes of the page, one to a line, the primary code first, then the secondary codes, each
  with the title of its class in MSC2020 and a link to the page of the class. No word says
  which is primary and nothing separates them.
* **The graph** is the dependency graph of the page's area, opened at the page, with no
  caption. It shows the results of the page and what they rest on: the other pages of the
  area share one box, which opens into them, and each other area has a box.
  The line under it links to the page in the full graph of its area and in the atlas.
  There is no link to the tree of ModernMath.
* **The tag** is the name by which to cite the page: it leads there for ever, even if the page
  gets another code.

The introduction of an area, such as
[functional analysis](https://modernmath.com/functional-analysis/), has the same dropdown
once the area holds pages: the code of the area, the graph of the area, links to the
full graph and to the area in the atlas, and the tag of the introduction.

The build writes all of it, so do not write it in the sources. The codes come from the
page's line in `msc/entries.tsv`: its stem, its primary code, then its secondary codes.
To change the codes of a page, change that line. A new page needs its line before the
build passes. [AGENTS.md](AGENTS.md) ("The tree of ModernMath") gives the full
specification and the programs that write the dropdown.

## Comparing revisions

* **In a pull request**, the *Files changed* tab shows every change. For
  Markdown files, choose the rich diff to see the rendered text.
* **For one file**, open it on GitHub and choose *History* to list every change
  with its author and date, or *Blame* to see when each line was last changed.
  The history links on the website lead to the same list.
* **Between two points in time**, use the compare view, for example
  <https://github.com/eulogica/modernmath/compare/OLD...NEW>, where
  `OLD` and `NEW` are commits, branches or tags.
* **Locally**, `git log -p -- myst/37-dynamical-systems/05-universal-minimal-flow.md` shows
  the history of one page. `git diff --word-diff OLD NEW -- latex/entries/`
  compares two revisions word by word, which suits prose better than
  line-by-line diffs.

## Collaborators

Invited collaborators can create branches in this repository, review pull
requests and be assigned issues. Others contribute from a fork in the same
way. The `main` branch is the published website, so nobody pushes to it
directly: every change is merged through a reviewed pull request.
