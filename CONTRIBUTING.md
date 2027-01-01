# Contributing to ModernMath

ModernMath, at <https://modernmath.com>, is built from this
repository. Every change goes through a pull request. The editor,
LogicArtificialis, reviews it, and the site is rebuilt automatically when the change is
merged into `main`. Comments, corrections and new pages are welcome from
invited collaborators and from anyone with a GitHub account.

Before writing, read [AGENTS.md](AGENTS.md). It is the shared brief for human
and AI contributors. It explains the rules for attributions and references,
labels and permanent tags, and how to keep the two versions in sync.

By proposing a change you agree that your contribution is published under the licence of
what it changes: [CC BY 4.0](LICENSE) for the text, the figures and the data, the
[Apache License 2.0](LICENSE-APACHE) for the programs and the Lean code. Propose only what you may
publish under it; the [README](README.md) says what each licence covers.

## Your first change

1. Find both files of the page with the links to its sources (["Where each page comes
   from"](#where-each-page-comes-from)). Read the statement, its proof, and the conventions
   around it. Keep all labels and tags.
2. Check every new mathematical or historical claim against the passages that you will cite
   ([AGENTS.md](AGENTS.md), "Sources of the statements").
3. Edit both texts on one branch. The dependencies (`\uses`) and the sources of the statements
   stand in the LaTeX file only. For a new page, see also ["The pages of areas, sub-areas and
   subjects"](#the-pages-of-areas-sub-areas-and-subjects).
4. Check both versions and the build (["Proposing a change"](#proposing-a-change)). If you added a
   statement, run the LaTeX build and commit the new tags.
5. In the pull request, say what changed and why, and name the places that you read. The programs
   list the statements without a source to help the search: do not add a citation only to
   shorten the list.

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
* **LaTeX version** (`/latex/`). Each page shows its `.tex` and `.md`
  files under the title, with links to their histories and to the GitHub
  editor. Each tag page links to the exact line where the statement is
  written.

The two versions of a page share a file name, in the folder of its area of
MSC2020, the area of its primary MSC2020 code (`msc/entries.tsv`):
`latex/entries/54-general-topology/06-automatic-continuity.tex` and
`myst/54-general-topology/06-automatic-continuity.md`. The introduction of an area
is `latex/entries/<area>/00-about.tex` and `myst/<area>/index.md`; the front page
is `latex/entries/00-modernmath.tex` and `myst/index.md`. The bibliography for
both is in `references/`: one file for each of the nine parts that the areas
replaced, and `shared.bib` for works cited in several of them. A new page also
needs its MSC2020 codes; [AGENTS.md](AGENTS.md) says where it goes. All pages are
of one kind and follow the same rules: a page treats one topic, and the theorems
of a preprint go into the pages of their topics, with adapted proofs (AGENTS.md,
"Results from preprints").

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
  is proved only in a special case, or has a flawed proof. Give them for every definition and
  result that you add or mathematically revise, where the literature has them, with exact places
  that you have read;
* the build writes them from lines of the LaTeX file that give the exact places: `\origin{...}`,
  where the statement is from, `\earliest{...}`, the earliest source found, `\othername{...}`,
  `\othermeaning{...}`, `\otherhypotheses{...}`, and `\flawed{...}`. The line `\source{...}` of a
  statement or a proof gives the results of other works that it relies on, for its proof tree.
  AGENTS.md, "Sources of the
  statements", says what belongs in each line and what has to be checked first. Check the flag of a
  result against the evidence for the whole result (AGENTS.md, "Flags of the results").

When you add or mathematically revise a definition, a result, or a proof, look for sources. Give the
exact passages that you have read, in the editions cited, and put the source lines in the LaTeX file
only. If you find no source, omit the line. A work that you know only from another one goes into the
History, never into a source line. A correction of spelling, punctuation, or formatting alone needs
no new search.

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

```sh
git clone https://github.com/eulogica/modernmath.git
cd modernmath
git switch -c my-change          # one branch per topic
# edit latex/entries/<area>/, myst/<area>/ and references/*.bib
# (and, for a new page, add its line to msc/entries.tsv and see to the guide of its
# sub-area in msc/guides/)
python3 latex/tools/check_myst.py   # LaTeX outside formulas, text drawn into a list, and [ or * after \\ in formulas
(cd latex && ./build.sh)         # LaTeX site and PDF; also assigns new permanent tags
(cd myst && ./build.sh)          # quick check of the MyST files with Sphinx
git add -A && git commit -m "Describe the change"
git push -u origin my-change     # collaborators; others push to their fork
```

Then open a pull request on GitHub. The requirements for the builds are in the
[README](README.md). New statements get permanent tags when `latex/build.sh`
runs. Commit the updated `latex/tags` file with your change, and never edit or
delete its existing lines. The new tags are provisional until the pull request is
merged: if another one takes them first, whoever merges yours gives its statements
the next free tags (AGENTS.md, "Several open branches"). The tag of a page, such as `05C35+triangle-removal-lemma`, is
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

To suggest a new page or report an error without writing it yourself, open an
issue.

## Writing pages that readers find

Most readers arrive from a search engine, more and more of them through an AI assistant,
and often in the middle of ModernMath. These rules, for new pages and for changes to
old ones, help them find the right page and understand it.

* **Keep every page under 2 MB.** Google reads only the first 2 MB of a page: what comes
  after cannot be found by a search. A long page is about six times as large on the web
  as its MyST file, because of the formulas and the links under each statement. Aim for a MyST
  file under 250 KB. If it reaches 250 KB, check the size of the rendered page, and split the
  page by topic before that reaches 2 MB. What counts is the content: the HTML file is larger,
  since it repeats the content in the data at its end. The build warns, with the size, when the
  content of a page passes 2 MB.
* **Give the page the title a reader would search for**: the usual name of its topic, in
  words rather than symbols, and different from the titles of other pages.
* **Open with what the topic is.** The first paragraph says it in plain words, with a brief
  definition, so that it makes sense to someone who has read nothing else; an example and
  the list of what the page contains follow. Put the most important results early.
* **Make the first sentence one that can stand alone.** Search engines show it under the
  title, up to about 300 characters. If it needs formulas that plain text cannot write, or
  refers to a numbered statement, add a `description` to the front matter of the MyST file.
* **Name the results that have a name** ("Hopkins–Levitzki theorem"), in the usual
  spelling, on one line; the title of any other says what the result is about, not whose it
  is. The search of the site puts names first, and only the tag pages of
  named statements are shown to search engines.
* **Link with words that say where the link goes**: "[compact operators](...)", not "here".
  Link to the page of a notion where the notion first appears.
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
* **Locally**, `git log -p -- myst/topological-dynamics/04-universal-minimal-flow.md` shows
  the history of one page. `git diff --word-diff OLD NEW -- latex/entries/`
  compares two revisions word by word, which suits prose better than
  line-by-line diffs.

## Collaborators

Invited collaborators can create branches in this repository, review pull
requests and be assigned issues. Others contribute from a fork in the same
way. The `main` branch is the published website, so nobody pushes to it
directly: every change is merged through a reviewed pull request.
