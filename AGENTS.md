# Instructions for authors and AI agents

This file is the shared brief for anyone, human or AI, who edits this
repository: Claude, Codex, Copilot, Cursor, Gemini or a coauthor. Read it before
changing anything. (CLAUDE.md and similar files should simply point here.)

## What this is

**ModernMath**, a living, hypertextual encyclopaedia of modern mathematics,
published at <https://modernmath.com>. Its subtitle is "Mathematics Encyclopaedia"
(`SUBTITLE` in `latex/tools/layout.py`). Editor: LogicArtificialis. Its pages lie in
the **areas** of MSC2020 (see "Areas and parallel work" below). We publish two
editions of the same pages. Both use the bibliography in `references/`.

| Sources | Public edition | Build |
|---|---|---|
| `myst/` | [Main site](https://modernmath.com/) | mystmd |
| `latex/` | [LaTeX site](https://modernmath.com/latex/) and PDF | plasTeX with plastexdepgraph, and pdflatex |

Sphinx checks the MyST sources separately. The [build workflow](.github/workflows/build.yml)
shows which outputs are published. For the steps that apply to your change, start with
[Your first change](CONTRIBUTING.md#your-first-change). For page content,
see [Reviewing a mathematical change](#reviewing-a-mathematical-change) and
[Sources of the statements](#sources-of-the-statements).

## Areas and parallel work

The pages of ModernMath are arranged in the tree of MSC2020 (see "The tree of
ModernMath" below): each page lies in the **area** of its primary MSC2020 code,
and within the area in the group of its **sub-area**. The areas that hold pages,
their folders and their tag blocks are listed in `latex/tools/layout.py`, which
every tool reads; in the LaTeX document and in the code of the tools an area is a
*part* (`\part{...}`, `layout.PARTS`, `part.tex`).

Look up a folder or a tag block in [`PARTS`](latex/tools/layout.py).
Use the registry itself when adding an area or checking which blocks are free.

The areas replaced, on 2 December 2026, the nine parts into which the former wikis
had been merged (category theory, noncommutative algebra, ordered algebraic
structures, topological algebra, Polish groups, Borel complexity, Banach spaces,
C*-algebras, topological dynamics). The tags those parts assigned (blocks `0`-`8`)
keep naming their items; `legacy/moved-pages.tsv` forwards their old addresses;
the `.bib` files in `references/` are still those of the parts; and the
introductions of the areas, and some pages, still speak of "the pages on
Banach spaces" and the like.

An area owns these files, and only work on that area changes them:

* `latex/entries/<area>/`: its pages, `00-about.tex` (its introduction) and
  `part.tex` (`\part{...}`, the strands of the map, the `\input` lines in order);
* `myst/<area>/`: the MyST twins, with `index.md` as the twin of `00-about.tex`;
* the tags of its block in `latex/tags` (`tags.py assign` gives a new label the
  next tag of its area's block, so areas never assign the same tag);
* `formal/links/<area>.yaml`: the links from its statements to formal proofs;
* `msc/guides/<NN>.yaml`: the guides of the area and of its sub-areas, by the two digits of
  its code ("The pages of areas, sub-areas and subjects").

The bibliography records, the lines of `msc/entries.tsv`, the guides, the introductions and
the new tags that a page needs go into the pull request of that page. Any other change to
the shared files is made with care, in a pull request of its own: the front
matter (`latex/entries/00-modernmath.tex`, `myst/index.md`, `myst/guide.md`), `latex/modernmath.tex`,
the other records of `references/*.bib`, `myst/myst.yml`, the other lines of
`msc/entries.tsv`, the tools, and this file. Before merging concurrent changes,
check the combined page order, bibliography keys, and new tags.

**Adding a page.** Choose its MSC2020 codes as for a paper, from the official
list (`msc/MSC_2020.csv`): the primary code decides where it goes. Put its two
files in the folder of the area of that code. Choose a fresh numbered filename
with the same stem in both versions. Keep existing filenames. The `\input` lines
of `part.tex` determine the reading order. Add the new line in the
strand of its sub-area (the strands are named `% strand: <first page> 46Bxx
Normed linear spaces ...`, with the title that MSC2020 gives the sub-area). The sub-areas of an area come in the order of MSC2020;
within a sub-area, put the page after the pages it relies on. If its sub-area
has no strand yet, add one, in order. If its area has no folder yet, add the area:
its folders, `part.tex`, an introduction in both versions (in the form that all
introductions have: "The pages of areas, sub-areas and subjects"), a line in
`layout.PARTS` with the first free tag block (the first of `ZM`-`ZZ` that `PARTS`
does not give yet; the areas 00, 01 and 97 get none: see "Permanent tags"), and
its `\input` line in `latex/modernmath.tex` and its `toc` entry in `myst/myst.yml`,
both in the order of MSC2020. Add the page's line to `msc/entries.tsv`: from it the build
writes the dropdown under the title, "Page 18A05.1 · subjects, graph, tag", in the same
words on every page, so do not write it in the sources (see "The tree of ModernMath").
`python3 msc/tools/msc.py check` fails when a page is not in the area and
sub-area of its primary code. Then see to the page of its sub-area: if the guide of the
sub-area in `msc/guides/<NN>.yaml`, or its line in the introduction of the area, does not
cover the topic of the new page, change it ("The pages of areas, sub-areas and subjects").
The guide of a sub-area that held no page must change: the tests fail until it names one.

Before adding a definition or theorem, search titles, alternative names, and distinctive
phrases across areas (`git grep -in -e 'search term' -- latex/entries`). Compare the
hypotheses and conclusions. Give each result one home and cite it elsewhere by its
source label. Explain how a special case follows where that helps the reader.

**Which identifier to use.** Link within the sources by label (`thm:ellis` in LaTeX,
`thm-ellis` in MyST). Cite the published page or statement by its permanent tag.
The displayed number can change with the reading order. The filename locates the
source and helps determine the public address.

**Pages and their display labels.** What readers open is a **page**. Write "page" for it everywhere,
never "section" or "entry" (in LaTeX, `Page~\ref{sec:...}`, and "on" the page, not "in" it;
"Section" stays for the `\subsection`s of a page and for the sections of other works). Each
page has a title and a **display label** formed from its primary MSC2020 code, a full stop, and its number, from 1,
among the pages with that code in document order, as in Page 18A05.1, "Categories, objects and
morphisms". Statements, figures and subsections are numbered within the page: Definition
18A05.1.1, Figure 18A05.1.1. The introduction of an area has the code of the area, 18-XX, and
the front matter 0. The build works the labels out from `msc/entries.tsv` and the order of the
`part.tex` files (`page_labels()` in `latex/tools/layout.py`; `menu.py` writes them for LaTeX
in `latex/_pagelabels.tex`). These display labels can change when a page is
inserted or reclassified. Let the build supply them. Cite by tag and link
by source label. Nothing shown to readers says how many main results a page or an area has. The programs and
their data still call a page an "entry" (`msc/entries.tsv`, `latex/entries/`, `#entry=<stem>`
in addresses, the keys `entries` and `entry` of the data): these names are part of addresses
and formats, and stay.

**Page tags.** A page is cited by its tag: its primary code, a plus sign, and its *keyword*,
which is the label of its `\section` without `sec:`, as in `05C35+triangle-removal-lemma` for
`sec:triangle-removal-lemma`. The introduction of an area has the class of the area, as in
`05-XX+about-combinatorics`; the front matter has no such tag. The keyword names the page: it
is unique in ModernMath and never changes, so choose the label of a new page with care and never
rename it. It is a few small-letter words with hyphens that say what the page is about to a
reader who sees only them: no abbreviation (`sec:universal-minimal-flow`, not `sec:umf`), and no
word that other pages could claim as well (`sec:limits-colimits`, not `sec:limits`); write
`cstar` for C*. Some older pages have labels that are not like this; `latex/page-keywords.tsv`
gives them another keyword (the label, a tab, the keyword), and their labels stay. Never change
or drop a line of it that is in `main`. The
code only says what the page is about. The tags are computed (`latex/tools/page_tags.py`), so
never write one in the sources, and a new page needs nothing more than its label and its line in
`msc/entries.tsv`. A tag that a page once had goes on naming it: when the primary code of a
page changes, or a page is merged into another, add a line to `legacy/page-tags.tsv` (the tag it
had, a tab, the label of the page that it names now), and the site forwards the old address.
`tags.py check --base origin/main` fails without the line, and prints it for a change of code.
Lines are never dropped. The four-character tag that a page also has in `latex/tags` forwards to
its tag with the keyword.

**One kind of page.** All pages are of one kind and follow the same rules. A
page treats one topic: it states the definitions and results of that topic, proves
them, and at its end tells their history, with the works they come from ("People, works
and links"). Pages are divided by topic, never by
source: the structure of ModernMath does not follow the papers and preprints it
draws on, and no page reproduces one of them.

**Results from preprints.** Put each result on the page of its topic. State its
hypotheses and adapt the proof to the page's conventions. Supply omitted deductions
and record the actual dependencies in `\uses`. A lemma used only once may sit
inside the proof. Put a reusable lemma on the page of its own topic. Include
remarks and examples where they explain the mathematics.

If the result already has a home, compare the two statements and proofs there.
Keep the clearer complete proof. Credit each work according to what it contributes
("Sources of the statements"), independently of the flag the build will display.

* Give the earliest qualifying passage inspected in `\earliest` and other selected
  proofs of the claim in `\origin`. Identify the items each passage proves.
* Give a variant with different hypotheses in `\otherhypotheses`. Explain any
  additional assertion separately and supply its own justification.
* Reserve `\source` for an external result actually used or the location of an
  omitted proof. An alternative argument mentioned only for context belongs in
  the History. Identify the version consulted and describe its publication or
  review history only as far as verified.

A retired label keeps its tag and is recorded in `legacy/merged-labels.tsv`
(old label, label that holds it), so its tag page points to the surviving statement.

**Reproduced preprints.** Before 12 December 2026 a page could reproduce the
preprints its results come from, at its end, each in a part that opened with a
subsection labelled `sec:proofs-<slug>` and titled "Proofs: ...". On 12 December 2026
all of them were rewritten by topic under the rule above, and the sites no longer
handle such parts. Do not add a reproduced part. The reproduced parts had replaced,
on 11 December 2026, the Proofs pages, which stood apart from the pages of the results;
`legacy/moved-pages.tsv` forwards their addresses.

**Where proofs go.** A proof comes straight after its statement, on the same page,
in both versions. Both sites show every proof folded under its statement: a proof
that the sources still give elsewhere, with `\proves{label}`, is moved there, and a
note stays at the old place (see "MyST version" below). Do not copy a proof by hand.

## Rules for content

1. **Never invent mathematics or attributions.** Check a mathematical attribution
   against the original work, with its statement, its hypotheses and its date, and cite
   it with a key from the bibliography. A History may also report what a review in
   MathSciNet or zbMATH, or a historical study, says: who introduced a notion, who proved
   a result, when and in what generality. Cite that account as your evidence, with the
   exact passage that you read. If you name a work that you could not read, follow
   rule 2. Leave out a claim that you cannot check; you can write it in an issue instead.
2. **Bibliography.** Add a BibTeX entry only after checking it against the
   publisher, MathSciNet, zbMATH or arXiv. Give a DOI only if you confirmed it.
   Put it in `references/shared.bib` when pages of several of the former parts
   cite it, and otherwise in the `.bib` file of the former part whose pages cite
   it (a new subject: `references/shared.bib`); a key is defined in one file only.
   Every contributor uses the complete copies that they may consult. The order of the
   search below, the attachments in Zotero and the access of the university are for the
   maintainers who have that access. In the pull request, name the works that you could
   not check and the places that you could not try, so that a maintainer can complete the
   search and the ledger.
   Look for the **full text** of a work in these places, in this order, and stop at
   the first that has it:
   * **Zotero**, through the Zotero connector;
   * **public repositories online** that are stable and open to anyone, such as arXiv,
     the Internet Archive, Numdam, or the archive of a university or an academy. The
     Zotero record of the work links to the copy;
   * **the licensed access of the University of Bologna**, with the university account
     of Martino Lupini: AlmaStart (<https://almastart.unibo.it>) for books and the
     holdings of journals, and MathSciNet, whose record of a work links to the
     publisher's copy. Work in a browser where that account is signed in. If a page
     asks for a sign-in, or checks that you are not a robot, leave it to Martino Lupini:
     never type, ask for, or store the password or a code. Download only the works that
     a page needs, one at a time, as the licence allows, and attach each to its Zotero
     record. Keep links that pass through the university's proxy out of the repository.

   Use a complete, legible copy that you may consult. Check its title, authors,
   edition or revision, and the passage itself against the citation. A Zotero
   record can have attachments for different versions. Indexing is immaterial.
   Cite the version read. Exclude previews and borrow-only copies from this
   search. Do not seek, download, or link to unauthorised copies.
   A work a page needs but whose full text is not readable (no such copy online or
   through the university, and in Zotero no file, or only an incomplete or illegible
   one) goes in `ledger/modernmath.bib`, the single
   ledger of missing sources (biblatex, with its status in `keywords` and the Zotero
   records in `annotation`; see the header of the file). If one of the three places
   could not be tried, for instance because nobody was there to sign in, the
   `annotation` says which. A History may cite a work in the ledger only if a work that
   was read reports the claim, and is cited beside it with the exact place; the work then
   has the same key in `references/` and in the ledger. Nothing else cites the keys of the
   ledger. Remove an entry as soon as its full text is readable. An entry with the
   status `unreadable` stays until somebody has opened the file: before this rule, that
   status was also given to DjVu files and to files that Zotero had not indexed.
3. **Keep the two versions in sync.** Give the same wording, mathematics, and order
   in both. Match each statement's kind and label, and each proof to the statement
   it proves. Put dependencies and statement source lines in LaTeX only. Leave
   generated numbers, proof links, and flags to the build.
4. Language: British English ("neighbourhood", "colouring", "encyclopaedia"), with the
   **serial comma**: a list of three or more items has a comma before the "and" or "or" that
   precedes its last item, in titles as in the text: "Categories, objects, and morphisms",
   not "Categories, objects and morphisms". An item that itself consists of two things
   joined by "and" has no comma inside it: "the teams are George and Mary, Mario and Maria,
   and Marius and Marika". A comma that does not separate the items of a list does not call
   for another one: "If $X$ is compact, $f$ and $g$ are bounded" is right. Titles that are
   not ours, those of the classes of MSC2020 and of the works cited, stay as they are.
   `latex/tools/house_style.py` checks the lists of surnames; the others are for you to check.
5. Conventions are fixed in the introduction of each area, for the pages they
   concern; a page that departs from them says so. In topological dynamics:
   topological groups and compact spaces are Hausdorff; actions are left actions;
   uniformities as in the definition of right uniformly continuous functions
   (`def:ruc` / `def-ruc`).
6. The editor of ModernMath is LogicArtificialis. Never call Martino Lupini
   "the editor": name him in the History of a page as its attributions do (Lupini, or
   LogicArtificialis for the preprints whose results are credited to it). The two roles are
   kept apart: Martino Lupini is the controller of personal data, and the privacy notices
   name him as that (`latex/tools/privacy.html`, `tools/logibot/privacy.html`);
   LogicArtificialis is the editor everywhere else.
   The introductions of the areas carry no status notes on the pages.
7. **Write every page so that it can become a roadmap for Tau Ceti** (LEAN-PLAN.md,
   "Exporting to Tau Ceti as roadmaps"): each statement unambiguous, with its
   hypotheses stated; no gaps, so every statement's `\uses` lists everything it
   rests on; a definition with its basic theory; the notions of Mathlib and Tau Ceti
   named as they name them; conventions fixed in the area's introduction; the text
   timeless and definite (what holds, never "optional" or "later", no account of how
   it was revised). This is the standard for the pages already written as well as
   for new ones: `python3 latex/tools/roadmap_ready.py` reports, page by page, what
   can be checked mechanically (references missing from `\uses`, statements that lean
   on text outside them, results with no proof and no source, definitions that no
   result uses, statements that depend on themselves through `\uses`: a roadmap is
   built in layers, so the dependencies have no cycles, and a proof never lists its
   own statement). A result taken from a preprint meets this rule like any other:
   an external result used in the argument goes in the appropriate `\source` line,
   an argument the preprint gives becomes the proof, a deduction it leaves out is
   written out, a statement states its hypotheses or uses a definition instead of
   leaning on the text around it, a reference that only points to another statement
   says so ("compare", "see also"), and a statement that bundles a result with a
   consequence of later results, so that it depends on itself through them, is
   split in two. The export keeps the tree of
   ModernMath: the MSC2020 codes, not Tau Ceti's list of roadmaps, decide where a
   page lies.

### Reviewing a mathematical change

* **Read the statement on its own.** A reader may arrive at its tag. Give the
  domains, quantifiers, hypotheses, and conclusion there. Link the relevant
  definitions. Make any convention that affects the truth of the claim explicit
  or point to the definition that fixes it.
* **Test the scope.** Check a relevant boundary case. For instance, if a rule
  for cardinal products says that one infinite factor suffices for the product
  to equal the larger factor, try $0\cdot\aleph_0$. Check that the opening,
  examples, proof, and History all respect the necessary restriction. A short
  counterexample can explain why a hypothesis matters. Apply the same test to
  every paraphrase in the History: a change from "countable" to "countably
  infinite" can bring in a nonemptiness requirement.
* **Settle the notation.** Where a notation has two readings, such as $F(X)$ for
  a value and for an image, write them differently or give the smallest example
  on which they differ. Where areas follow different conventions, state the one
  in force and link to the other.
* **Separate guidance from use.** Write "see also" or "compare" to point to a
  later or related result. List a dependency in `\uses` only where the argument
  uses it.
* **Trace the consequences.** When the meaning changes, follow "Used by" and
  search for the label in both sources. Check affected arguments and summaries
  until the change has no further effect. Recheck the passages cited, formal
  links, and any native formalisation against the revised claim. Report any
  unresolved mismatch to the editor in the pull request.
* **Keep separately used claims identifiable.** Number the parts of a single
  result when their proofs or references differ. Give a separate label to a
  result that needs to be cited or used independently. Preserve existing tags
  and their meaning. Give a distinct new result its own tag.

Where a proof is omitted, name the precise part omitted and give the passage
that proves it in `\source`. A special case, an unfinished formalisation, or a
citation to an ingredient cannot supply that proof. If no such passage can be
verified, supply the argument or flag the gap for the editor. Withhold new
unsupported claims and preserve the record of any correction to existing ones.
The source and roadmap reports help locate issues. Review the argument itself.

## People, works and links

The text of a page is mathematics. People, credits and the literature have places of
their own: the page's **History**, and the **sources** in the box under each statement ("Sources
of the statements", below). `python3 latex/tools/house_style.py [ENTRY ...]` checks
these rules in both versions, and the build fails when a page breaks one.

1. **People are named only in the names of mathematical objects.** The text (the opening,
   the statements and their titles, the proofs, the remarks and the prose between them,
   the captions, the `description` in the front matter) says "Glimm's theorem", "a Borel
   set", "the Effros–Borel structure", when that is what the object is called. It never says
   who proved, introduced, asked, observed or credited something, nor "a theorem of Glimm",
   "following Kechris", "in the notation of Gao", "Pedersen's proof". Do not coin a name to
   keep a person in the text: a result without an established name is described by what it
   says, or by its reference (Theorem~\ref{...}).
2. **The text cites no work and speaks of none**: no `\cite`, no "in the paper", "the
   preprint", "the Stacks Project defines", no "see [12] for more". Where an argument rests
   on a result that ModernMath does not state, the text states that result, and the
   `\source` line gives the place. A proof that is left out is said to be left out ("The
   remaining equivalences are given here without proof"), and its `\source` line says where it
   is. Where authors use a word in different ways, the text says
   which meaning it takes and what the others are, without saying whose they are: the sources of
   the definition say that.
3. **The title of a statement says what the statement is about**: its established name
   ("Hopkins–Levitzki theorem") or a short description ("Closed subgroups of Polish groups"),
   never only the name of its authors ("Kechris") or a place in a work ("Theorem 2.1"). A
   statement with neither has no title.
4. **The literature of a statement or a proof is given in the LaTeX version, in lines that
   print nothing where they stand**, after `\label` and `\uses`:
   * `\origin{\cite[Theorem~2.1]{Key}; ...}`, in a statement: where the statement itself is
     from;
   * `\source{\cite[Lemma~3.2]{Key}; ...}`, in a statement or a proof: the results of other
     works that it relies on, or, for a statement given here without proof, where its proof is;
   * `\earliest`, `\othername`, `\othermeaning`, `\otherhypotheses`, and `\flawed`, in a
     statement: see "Sources of the statements".

   They hold citations, each with its locator, separated by "; " (and "see also" before a
   mere pointer), and a few words where they are needed. The flags of the results, the proof
   trees, the data of the statements and the roadmaps read them, so they must be exact. "Sources
   of the statements", rules 5 and 8, says which statements need them.
5. **The History** ends the page: in the LaTeX version after a line `\history`, in the MyST
   version after a line `% history`, just before the note on the formalisation if there is one.
   The build shows it, folded, in a dropdown "History" at the foot of the page, right before
   the dropdown "References" (rule 6). Every page has one, and so has the introduction of every
   area that holds pages. It is running text in one to about six paragraphs, without
   headings, lists, displays, labels or statements, and it
   * outlines where the notions and the main results of the page come from, in the order of
     time: who introduced the notion, in what form and for what purpose; who proved each main
     result, when, and in what generality; the steps that led to the form given here;
   * credits the original authors, and not only the textbook or the survey that the text
     follows, and names the main contributors to the topic;
   * cites the works that its story needs, with locators where they help the reader. The works
     that the sources of a statement name are in the Bibliography of the page without it; a work
     of a `\source` line that they do not name is cited in the History, so that the reader finds
     it there. An original work that is not yet in `references/*.bib` is added (rule 2 of "Rules
     for content");
   * says what the page follows, where the definitions or the terminology of the literature
     differ, and which results come from preprints that have not been refereed;
   * points to statements of ModernMath by their references, as the text does.

   It says only what has been checked (rule 1 of "Rules for content"). When the origin of a
   notion could not be established, the History says what is known, or leaves it out: never
   "folklore" or "well known" for want of a source.
6. **Every link of a page goes to another page of modernmath.com**, but for two kinds:
   * links to the literature stand in the list "Bibliography", in the dropdown "References" at
     the foot of the page. A citation, in the History, in the note on the formalisation or in the
     sources of a statement, leads to that list: never write the address of a paper on a page;
   * links to formalisations (Mathlib and other libraries) stand in the dropdown "Dependencies
     and links" of a statement, from `formal/links/`, and in the dropdown "References" at the
     foot of the page, from the note on the formalisation. The list "Mathlib in this area" of the
     introductions is written there too (`msc/tools/mathlib.py`).

   The links that the build adds to every page (the source on GitHub, the licence) are in the
   same dropdown "References". The front matter and the guide, which are about ModernMath and
   not about mathematics, may link to the editor's site, the repository and the licence.

   **The names are fixed.** The dropdown that ends a page is called "References" on every page,
   with or without a note on the formalisation, and the list of the works that the page cites,
   at its end, is called "Bibliography". The build writes both names: never write either
   heading in the source of a page, and use the two words in this sense when you write about a
   page.

## Sources of the statements

The box under each statement, on both sites, says where the literature has it. Its title names
what it holds: "Dependencies and links", with "Lean" and "sources" where there are any, as in
"Dependencies, links, Lean, and sources". The build writes the sources, there and on the tag page
of the statement (`latex/tools/statement_sources.py`), from lines of the LaTeX version. Never
write them in the text of a page; the MyST file has no counterpart of these lines.

| Line of the statement | Row of the box | What it gives |
|---|---|---|
| `\earliest{...}` | Sources, "earliest source found" | the earliest place found where the definition appears or the result is proved |
| `\origin{...}` | Sources | the other main places where it does |
| `\othername{...}` | Other names | where the same notion or result has another name, and which |
| `\othermeaning{...}` | Other meanings of the name | where the same name means something else, and what |
| `\otherhypotheses{...}` | Other hypotheses | where the result is proved under other hypotheses or only in a special case, and which |
| `\flawed{...}` | Flawed or incomplete proofs | where its proof has a gap or a mistake, and which |

```latex
\begin{theorem}[Title]\label{thm:slug}
\uses{def:notion}
\earliest{\cite[Satz~3, p.~88]{Author1921}}
\origin{\cite[Theorem~2.1]{Book1995}; \cite[Section~4]{Author1970} for item (2)}
\otherhypotheses{\cite[Theorem~5]{Author1935} for compact spaces only}
\flawed{\cite[Theorem~1]{Author1919}: the case $x=0$ is not treated (reported in
  \cite[p.~90]{Author1921}; the result is true)}
The statement.
\end{theorem}
```

1. **Few works, and the right ones.** The earliest source, the work that the page follows, and the
   standard references: about five in `\earliest` and `\origin` together. The History tells the
   story; the sources only say where. Put each passage in the line of the claim that it supports.
   The same passage stands in only one of these two lines, in `\earliest` if it qualifies. Different
   passages of one work may stand in different lines, for different claims: say which. For different
   earliest sources of separate claims, use one `\earliest` command per source, and identify the
   claim in each command.
2. **Check the exact claim.** For a *definition*, cite a formulation of the same notion; if it is put
   in another way, the line says how in a few words. Where the same name means something else, also
   because it is used for more or for fewer objects, the line is `\othermeaning`. Where the same
   notion has another name, it is `\othername`, which also says for which objects the name is used
   if they are not all of them. A definition takes neither `\otherhypotheses` nor `\flawed`.

   For a *result*, cite a proof. A worked solution counts, and so does a sketch that gives the
   argument and leaves only routine details: say that it is a sketch. An assertion without proof, an
   axiom, an announcement, and an exercise without a solution, even with a hint, do not count; the
   History may mention them.

   * A proof of a separate assertion of the statement counts for that assertion: name the item, the
     sentence, or the direction, as in "for item (2)".
   * An equivalent formulation counts if the definitions, or an established equivalence, translate it
     in both directions: give the translation, or cite the equivalence. If our conclusion needs a
     further argument, say in the History what was proved and what remains.
   * A proof under other hypotheses, stronger, weaker, or merely different, goes into
     `\otherhypotheses`, with what differs. So does a proof for fewer objects than here, such as
     the base $\omega$ or the countable ordinals, even if it is the earliest. A proof that leaves out
     only a case that follows at once from the definitions or from a short calculation stays in
     `\earliest` or `\origin`: the line names the case, and says why it follows if that is not plain.
3. **"Earliest source found" is what the search has found, not a claim of priority**: never write
   "first" for it. Use `\earliest` for the earliest passage that qualifies under rule 2 and that you
   have read yourself, and give its exact place in the edition cited. A survey qualifies for a proof
   that it gives itself. Look for the earliest source of the main definitions and of the theorems
   that have a name or that the page is about; elsewhere give it where it is known. If it could not
   be established, leave the line out.

   **No line gives a work that you know only from another one**, as in
   `\earliest{\cite{Old1890}, according to \cite[p.~12]{Survey1980}}`: report it in the History
   ("Rules for content", rules 1 and 2). This holds for all the lines of the table and for
   `\source`, and `house_style.py` refuses the words "according to" in them. Only `\flawed` may have
   them, since it also names the work that reports the fault (rule 4).
4. **A flawed proof is a claim about somebody's work.** Say exactly what is missing or wrong, so
   that the reader can check it, and whether the result is true all the same, and cite the work that
   reports the fault: a corrigendum, a review, a later paper. A fault that no work reports is
   recorded only when the editor has approved it in the pull request, and the line then says "noted by
   ModernMath". Judge the proof, not the author.
5. **All definitions, theorems, propositions, lemmas, and corollaries** have sources where the
   literature has them. An example or a remark shows those it gives. A statement without any
   has no such row and needs no excuse: `python3 latex/tools/statement_sources.py ENTRY` lists the
   statements of a page or of an area that have none, and those without an earliest source.
6. **The words of a line are plain**: letters, formulas between dollar signs, `\S`, and `\emph`, but no
   `\ref`, since three programs write them, each in its own way.
7. **The last four lines are about names, variants, and faults.** They do not count as proofs of the
   result, so the flags, the proof trees, and the roadmaps pass over them. A work that proves the
   result under another name also stands in `\earliest` or `\origin`. If moving a citation leaves a
   result without a source, look for a work that proves it, and leave the line out if you find none.
8. **The older statements catch up when they change.** When you add a definition or a result, or
   change its mathematical content or its proof, check its sources. On many older pages the `\source`
   line of a statement says where the statement is from. The box does not show
   it, since the line means something else. Read the statement and its proof before you separate such
   a line. Move qualifying passages to `\earliest` or `\origin` under rules 1–3.
   Keep actual inputs and locators of omitted proofs in `\source`. A correction of spelling, punctuation, or formatting
   alone needs no new search. Leave unrelated statements for a separate revision. New pages follow
   these rules from the start.

`house_style.py` checks the form of the lines and the keys of the bibliography; for `\flawed` it only
looks for a second citation or for "noted by ModernMath". You must check the exact passage, the scope
of the proof, the line in which the work stands, and the approval of the editor where a report of a
fault needs it.

## Pages that readers find

[CONTRIBUTING.md](CONTRIBUTING.md), "Writing pages that readers find", gives the rules
that every new or changed page follows so that search engines, AI assistants and the
search of the site lead readers to it. Read it before writing. In short:

* **Keep rendered page content under 2 MB.** Use the size reported by
  `myst/tools/light_pages.py`. The HTML file also contains repeated data. A MyST
  file of 250 KB calls for checking the rendered size. Split by topic before the
  rendered content reaches the limit. If already over it, put new material on a
  page of its own topic.
* The title is the usual name of the topic; the first sentence says what the topic is and
  makes sense alone, in plain text of at most 300 characters, or the front matter has a
  `description`; named results carry their name, on one line.
* Addresses and labels are permanent: a moved or renamed file gets a line in
  `legacy/moved-pages.tsv`; when a page is split, the part that keeps its title keeps
  its file, the labels keep their names, and one row per moved fragment in `legacy/split-pages.tsv` sends
  links to the verified new page. Check both rendered versions and their legacy aliases.
* What tells search engines about a page (title, description, canonical address, dates,
  sitemap, `noindex`, Markdown copy, licence) is written by the build, and tested in
  `latex/tools/tests/test_search_signals.py` and `test_copies.py`. Change the tools, never
  the pages, and do not mark a class of MSC2020 `noindex`: readers arrive from search at
  classes without pages too.

## The tree of ModernMath (`msc/`)

ModernMath is organised as a tree: its root (rank 0) is the home page, and the
nodes of ranks 1, 2 and 3 are the classes of MSC2020, the Mathematics Subject
Classification: areas (`46-XX`), sub-areas (`46Bxx`) and subjects (`46B20`). The
cross-references of MSC2020 ("[See also ...]", "{For ..., see ...}") are the edges
of a second graph, the cross-reference graph: the tree with these edges added.
`msc/MSC_2020.csv` is the official file, kept byte for byte; never edit it. Its
letters lost to the Latin-1 encoding are restored in `msc/encoding-fixes.tsv`.
The pages are the nodes of rank 4: **every page has a line in
`msc/entries.tsv`**, with the MSC2020 subject it is placed under (primary) and its
other subjects (secondary); the build fails on a new page without one, so add it
with the page. Choose the codes as for a paper, from the official list; the
primary code decides the folder of the page's area and the strand of its sub-area
(see "Areas and parallel work").
`python3 msc/tools/msc.py build` writes the database (SQLite and JSON), and the
workflow runs `msc/tools/pages.py`, which writes a page for every class at
/msc/<code>/ ("The pages of areas, sub-areas and subjects") and the interactive tree and
cross-reference graph at /msc/. The root's page is the home page, which lists the
areas (`% areas-of-modernmath` in `myst/index.md`), and the node of a
page is the page itself: the build writes its place in the tree on both sites, so do not write it in
the sources. Every page opens for a reader who comes from a search: above the title, the
path in the tree is a compact breadcrumb (the build writes it on the LaTeX site; the theme
of the MyST site has its own), and right under the title the build puts a folded dropdown,
"Subjects, graph, tag". The label of the page ("Pages and their labels") is
above the title on the LaTeX site and opens the summary of the dropdown on the MyST site:
"Page 18A05.1 · subjects, graph, tag". Keep the summary this short: it stays on one line on
a phone 360 pixels wide, in the smaller type that `myst/encyclopaedia.css` gives it there.
Otherwise the dropdown is the same on every page and in both versions, and holds, in this order:

* the page's MSC2020 codes, one to a line: the primary code first, then the secondary
  codes in the order of its line in `msc/entries.tsv`. Each is the code and the title
  of its class in MSC2020, linked to the page of the class at `/msc/<code>/`. No word
  gives their role ("primary", "secondary") and nothing separates them: the first line
  is the primary code. The page of partial recursive functions shows
  "03D20 Recursive functions and relations, subrecursive hierarchies", and under it
  "03D10 Turing machines and related notions".
* the page's dependency graph: the graph of its area, opened at the page
  (`/depgraph/<area>/?embed#entry=<stem>`) and embedded at the width of the page,
  with no caption. It is 32rem high on the LaTeX site; on the MyST site its height is 60%
  of its width, and at least 24rem on a phone (`myst/encyclopaedia.css`). Embedded, it is a
  simplified proof tree: the results of the page (its definitions, if it has no results) and
  what they rest on, with one box for each other area and one for the other pages of the
  area, which opens into them. The pages that use this one are only in the full graph. A
  statement opens what it rests on, with a link to its full proof tree. Where the whole graph
  would have labels under 6 pixels, as on a phone, it opens at a part of it that can be read,
  says so, and is moved by dragging. Do not embed the full proof tree: that of a page often has
  hundreds of statements.
* one line of links: "Show this page in the full dependency graph of its area or in
  the atlas.", to `/depgraph/<area>/#entry=<stem>` and `/atlas/#entry=<stem>`.
* the tag of the page: "To cite this page, use its permanent tag,
  05C35+triangle-removal-lemma.", linked to its tag page ("Page tags").

It has no link to the tree of ModernMath (`/msc/#entry=`), and the page gives the codes
nowhere else. `entry_info_markdown` and `entry_info_html` in `msc/tools/pages.py` write
it: on the MyST site a `{dropdown}` with an `{iframe}`, which `myst/tools/site_map.py`
puts under the `# title` (a backslash at the end of a line breaks it), and on the LaTeX
site a `<details class="mm-entry-info">` with `<br>` between the codes, which
`place_entry` in `latex/tools/postprocess.py` puts under the title.

The introduction of an area has the same dropdown, for the area: the code and title of
its class (`46-XX`), the graph of the area, opened at its pages
(`/depgraph/<area>/?embed`), the line "Show this area in its full dependency graph or
in the atlas.", to `/depgraph/<area>/` and `/atlas/#area=<area>`, and the tag of the
introduction. It comes under the
title on both sites, on the MyST site below the area's banner. An area that holds
no pages yet has no graph and no dropdown; it gets both with its first page.
`area_info_markdown` and `area_info_html` write it, for the same two scripts.

`EntryInfoTest` and `AreaInfoTest` in `latex/tools/tests/test_search_signals.py` check
both dropdowns in both versions, and `SameLabelTest` that every page and area has the same
summary and no source writes it. Write none of this in the sources: to change the codes
of a page, change its line in `msc/entries.tsv`; to change the dropdowns, change
`pages.py` and the tests, for both versions at once.

**The menu** is the same tree in both versions, in four levels: the areas that have an
introduction (each opens its page, `/msc/46-XX/`, and its introduction is the first line under
it), all their sub-areas (`46Bxx Normed linear spaces ...`, each opening its page
`/msc/46Bxx/`), under each of them every subject of MSC2020 in it (`46B20 Geometry and structure of normed linear spaces`), and under
each subject the pages whose primary code it is, by the titles of their pages; a subject
that holds no page links to its page at `/msc/<code>/`. `menu()` in `msc/tools/pages.py`
builds it from `part.tex` and `msc/entries.tsv`; `myst/tools/site_map.py` writes it into the
table of contents of `myst.yml`, and `latex/tools/menu.py` into the navigation of the LaTeX
site and into the table of contents of the PDF, which lists only the subjects that hold
pages. There are thousands of tag pages, so no page of the LaTeX site carries the whole
menu: each has the areas and the branch of its own page, and `js/menu.js` (from
`latex/tools/menu.js`) completes it. `test_menu.py` and `test_latex_menu.py` in
`latex/tools/tests` check that the versions agree. To change the menu, change `menu()`, for
both versions at once.

Write the opening in both sources. Start with the subject and explain what
problem the page helps solve. The first two sentences must work in isolation
("The pages of areas, sub-areas and subjects"). Follow with a brief example
when it clarifies the definition or the point of a result. In the list
"This page contains", link to the statements on a short page or to the
subsections on a long one. Say what each establishes and keep the links current.

Arrange the body so that readers can find the definitions needed for each
result. A longer proof benefits from a sentence explaining its main idea.
Before splitting a page, identify the question each part will answer and
which definitions they will share. Link back to their home page.

Where a page is formalised, the note that says where (the files of Mathlib or another
library, their authors, what is not formalised) is not in the opening: it ends the page,
in both sources, after a line `% formalisation-note`, which follows the History. On both sites
the build puts it, folded, first in the dropdown "References" at the foot of the page. After it
come the source links, the date, the copies for programs, the licence, and the list
"Bibliography" of the works that the page cites. The dropdown is written by
`myst/tools/source_links.py` on the MyST site and by `page_foot()` in
`latex/tools/postprocess.py` on the LaTeX site. The same two programs write the dropdown
"History" right before it, from the History of the page ("People, works and links"). The two
write the same rows in the same words: change both at once. On the MyST site the theme writes the
list of works, after the page and under the heading "References": `myst/encyclopaedia.css` makes
it open and close with the dropdown, and `myst/tools/head_tags.py` changes its heading to
"Bibliography", in the pages and in the script of the theme. In the PDF, which has no dropdowns,
the History and then the note are the last paragraphs of the page. See `msc/README.md`, which
also gives the licence of MSC2020 (CC BY-NC-SA 4.0).

Search engines are told which pages to show. The sitemap lists the areas, the
sub-areas, the subjects that hold a page and the subject hubs (`Tree.is_hub` and `SUBJECT_HUBS`
in `msc/tools/pages.py`); the pages of the other classes are left out of it, but not marked
`noindex`, since readers arrive from search results at some of them. On the LaTeX site,
each page, with the pages of the areas and of their introductions, names its twin in the MyST version
as the canonical one and links to it. The tag page of a statement with a name has that name in
its title; the other tag pages (unnamed statements, sections, equations, items, figures
and tables) are marked `noindex`, and stay permanent addresses to cite.

## The pages of areas, sub-areas and subjects

Every area, sub-area and subject of MSC2020, and every hyphen class, has a page at
`/msc/<code>/`, and **all of them have the same layout**, whether or not they hold pages:
[46-XX](https://modernmath.com/msc/46-XX/), [03Cxx](https://modernmath.com/msc/03Cxx/) and
[03C07](https://modernmath.com/msc/03C07/) are examples. `page()` in `msc/tools/pages.py` writes
it, in the style of the MyST pages. Do not give a class a layout of its own: to change the
layout, change `page()`, for every class at once. From the top, a page has:

1. the breadcrumb, the title, and a line with the code, what the class holds, and its place in
   the atlas; then the note of MSC2020, if it has one, and on the page of an area its banner;
2. the **guide** of the class: what it is and, where it helps, "Start here", the pages to begin
   with. Every area and every sub-area has one; a subject has one only if readers look for it;
3. what the class holds, each item in a bar that unfolds: an area its sub-areas, each with the
   text that the introduction of the area has on it; a sub-area its subjects; a subject its
   pages. The name is the link to the page of the item, and the rest of its bar unfolds it. A
   sub-area unfolds to its subjects, and not to their pages; a subject to its pages; a page to
   its highlight. The subjects that hold no page yet come last, in one list;
4. "Related pages", the pages under other classes that have a secondary code there; the folders
   and files of Mathlib on the class (`msc/mathlib.yaml`); and the cross-references.

Three sources have text for these pages. The author of a page keeps them up to date, in the
pull request that adds, moves or changes the page:

**1. The guides**, `msc/guides/<NN>.yaml`, one file for each area, with its class first, then
its sub-areas in the order of MSC2020, each followed by those of its subjects that have a
guide. The build fails if an area or a sub-area has none. A guide has these fields:

* `title`: the usual name of the subject, without its code; `topics`: a few of its main notions
  or results, as in "structures, ultraproducts, and types". Together they are the title of the
  page in search results.
* `description`: what search engines show under it, in plain text of at most 160 characters.
* `about`: one to three short paragraphs that say what the subject is, for a reader who has
  read nothing else, with links `[words](<stem of a page>)` or `[words](<code of a class>)`.
  The guide says only what the pages that it names state. It follows the rules for the text of
  a page: people only in the names of mathematical objects, no works, no history.
* `start`: the pages to begin with, in one to three groups (`heading`, then `entries`, each
  with the stem of the page as `entry`, its name as `text`, and one line `about` it), in the
  order in which to read them. The guide of an area has no `start`, since its page goes on to
  its sub-areas. A sub-area has it once it holds six pages or more; with fewer, the list of
  its subjects is enough.

The guide of a sub-area that holds pages names at least one of them. So the first page of a
sub-area needs a new guide for it, and a later page that is a better place to begin, or treats
a topic that the guide leaves out, needs a change of the guide. The guide of a class that holds
no page yet says what the class is for, in the words of its subjects in MSC2020 and with no
mathematical claim beyond them: "This sub-area is for ...". In an area that has no folder yet,
each sub-area must begin so, because the page of the area takes its text on the sub-area from there.

**2. The introduction of the area**, `latex/entries/<area>/00-about.tex` and its twin
`myst/<area>/index.md`. All introductions have the same form:

* a first paragraph in the standard words: the area and its code, how its pages are grouped,
  the link to its page in the tree, and the letter of its permanent tags;
* **a list of all the sub-areas of the area**, in the order of MSC2020, with those that hold no
  page yet. In MyST an item is
  `* [03Cxx Model theory](https://modernmath.com/msc/03Cxx/): theories and their models, ...`,
  and in LaTeX `\item \href{https://modernmath.com/msc/03Cxx/}{03Cxx Model theory}: ...`: the code
  and the official title, linked to the page of the sub-area, a colon, and the main topics of its
  pages, or, if it holds none, of its subjects, in a line or two. If the title says it all, the
  item is the link and a full stop. The page of the area shows this text under the sub-area, so
  it has no citation, reference or other markup than formulas and links (the build fails on any
  other), and it is not a list of single pages, which the page of the sub-area has;
* the relations of the area to others, and its conventions;
* its History, and the list of Mathlib, if it has them.

**3. The opening of each page**, from which `msc/tools/highlights.py` reads the highlight that the
page of the subject shows: the first sentences, up to those that say what the page contains,
and the theorems with a name, or, if there are none, the definitions. So begin the opening with the
subject of the page, in sentences that can be read alone: no reference to a numbered statement,
and no "this page" in the first two. If the opening cannot be read so, the `description` in the
front matter of the MyST file is shown in its place.

The rest is written by the build: the numbers of pages, the lists, the menu, the breadcrumbs (that of
the MyST pages links to the area and the sub-area: `link_breadcrumbs` in
`myst/tools/head_tags.py`, which changes the pages and the scripts of the theme alike; the build
warns if the theme has changed) and the banner of an area that has no folder. To see the pages,
run `python3 msc/tools/pages.py _site`, which needs no other step of the build, and serve
`_site` with `python3 -m http.server -d _site`. `test_area_pages.py` and `test_guides.py` in
`latex/tools/tests` check the layout, the guides and the introductions.

## Flags of the results

A theorem, proposition, lemma or corollary can be flagged on the sites as
*certified* by a proof assistant (full green), *published* in a journal or a book
(light green) or *only in preprints* (orange); where the sources decide none of
these, it has no flag. The flags are read off the sources
by `latex/tools/status.py`; keep them true by keeping the sources exact:

1. Give the works that prove a result in `\earliest` and `\origin`, and in `\source` those that it
   relies on, or the place of a proof that is left out. Apart from certified results and the
   decisions of the editor (items 3 and 4), `status.py` reads the works cited in these three lines
   of the statement, and those cited in its proof only if the statement gives no flag.
   The program treats a preprint among the works it counts as sufficient for orange,
   even beside published works. The Stacks Project is the exception. Alone it makes
   the result orange, but the program passes over it beside a published work. Cite a
   published work beside it only if that work proves the result. The works of `\othername`,
   `\othermeaning`, `\otherhypotheses`, and `\flawed` do not count ("Sources of the statements").

   Then look at the flag. The program cannot read "for item (2)", nor tell a proof from something
   that the proof relies on: one published work can make the whole result green. If the works cited
   prove only a part of the result, or only something that it relies on is published, tell the editor
   in the pull request which parts have no source. Keep the citations exact whatever the flag.
2. Enter a preprint or a manuscript (arXiv, Zenodo, a manuscript sent by its
   author) as `@misc` or `@unpublished`, and a published work by its type
   (`@article`, `@book`, `@incollection`, `@inproceedings`). Before replacing a
   preprint entry, check **every use of its key** against the published version.
   Compare hypotheses, conclusions, proofs, and locators. Update all verified
   locators together. Keep distinct keys where either version is needed separately
   or a citation has yet to be checked. Move only verified citations.
3. For an external link to certify a result it must be a `same` or `general` match
   in Mathlib or Tau Ceti covering the whole result. For ModernMath's own Lean
   code the certificate must be current, full, and reviewed
   ([formal/README.md](formal/README.md)). Recheck correspondence if the
   mathematics changes under the same tag.
4. Where the works cited do not decide a result's flag, the editor may record a
   decision and its reason in `references/status.yaml`. Require the same formal
   evidence for certification and revisit the decision if the evidence changes.

Run `python3 latex/tools/status.py` to see the counts by area and results
without a flag. A result proved here can have no flag.

## Formalisations (`formal/`)

For rule 3 under "Flags of the results", only Mathlib and Tau Ceti are
eligible external libraries. ModernMath's own certificates follow their
separate rules. Check the full claim, including every part, before crediting
a result. A formalisation can be useful to readers even if it does not count
towards certification.

For other projects, deposits, and registries, follow
[Finding external Lean proofs](formal/README.md#finding-external-lean-proofs).
Identify the actual proof and the precise scope of any external verification.
An entry for a paper or a whole project cannot establish the match for a
particular statement.

Statements can be linked to the declarations that formalise them in Mathlib (or
another Lean library), in `formal/links/<area>.yaml`; the site shows the links,
points to the declarations (their documentation and their source at the pinned commit)
and marks formalised statements in the proof trees. `formal/README.md` explains the files and the steps. The rules for
content apply: link a declaration only after reading it, at the pinned commit,
against the statement, and say in the link's note how the two differ. Links
belong to the area of their statement's page. Run `python3 formal/tools/check.py` after
changing them. Link to Mathlib when it formalises the statement, and otherwise to
Tau Ceti (`source: tauceti`), a library downstream of Mathlib written by AI
contributors under human-directed roadmaps; ModernMath's Lean code imports in the
same order (formal/README.md, "Mathlib first, then Tau Ceti"). When neither has it, link to
PaperFormalizerToolkit (`source: paperformalizer`) if it does; such a link is shown and
certifies nothing (formal/README.md, "Other libraries"). The sites do not
reproduce the code of Mathlib, Tau Ceti or any other library: they link to it, at the
pinned commit, from the locations that `formal/tools/locate.py` reads from a checkout of
the library; run it again after changing links. The repository keeps no copy of that code
or of the libraries' files either: `formal/data/` holds only where the declarations are and
what Lean says of them, and `formal/tools/check.py` fails if code comes back. When two
branches have changed `formal/data/mathlib-lean.json` or `tauceti-lean.json`, do not join
them by hand or leave it to git: run `python3 formal/tools/lean_data.py join mathlib HEAD
MERGE_HEAD` (or `tauceti`) during the merge (formal/README.md, "What Lean says of the
declarations"). Only ModernMath's own Lean code is shown on the pages. LEAN-PLAN.md plans
the next step: Lean code for every definition, and Lean code and certificates for every
result, in ModernMath's own Lean library. That code is released under the Apache License 2.0,
Mathlib's licence (`formal/lean/LICENSE`), and is written to Mathlib's standards
(its file header, naming conventions, style and documentation guidelines) so that
it can be submitted to Mathlib. The workflow `certify.yml` enforces them, with Tau Ceti's
audits: run `bash formal/lean/scripts/check.sh` after changing a Lean file, and mend the
code rather than switch off a linter (formal/README.md, "The checks of the Lean code").

For native work follow [Native proofs with agents](formal/README.md#native-proofs-with-agents).
Fix the statement and its definitions before assigning the proof. Keep a record
of the assertions covered and any change of representation. Only an independent
human reviewer may approve full correspondence. Keep experimental work private
and let the established workflow issue certificates.

`formal/LEDGER.md` keeps the ledger of the Lean code by provenance and human review:
(1) native to ModernMath, not reviewed by a person; (2) native and reviewed by a person,
or from Mathlib or Tau Ceti, whose code ModernMath accepts without review (LEAN-PLAN.md,
"Decided"). Run `python3 formal/tools/ledger.py`
after changing the Lean library or the links, and commit the result: the build fails
when the ledger is out of date. Likewise run `python3 formal/tools/formalization_yaml.py`
after changing the Lean library or its comparator configurations: it writes the generated part
of `formal/lean/formalization.yaml`, the library's self-report in the format of the Mathlib
Initiative (formal/README.md, "The self-report"), which the build also checks. A review is recorded in `formal/reviews.yaml` only by
the person who made it; never add, change or remove a record yourself, and never move
code into the second group by any other means (formal/README.md, "The ledger").
`formal/upstream.yaml` records how far ModernMath's own code has gone towards Mathlib or
Tau Ceti (revising, proposed, accepted); you may add or change a record, with the link
of the proposal, only in a pull request that the editor approves (formal/README.md, "The
way upstream").

## LaTeX version (`latex/`)

* One file per page in `latex/entries/<area>/`, input in order from the area's
  `part.tex`; `latex/modernmath.tex` inputs the front matter
  (`entries/00-modernmath.tex`) and the areas, in the order of MSC2020.
* Every section and statement has a `\label`. Prefixes: `sec:`, `def:`,
  `thm:`, `prop:`, `cor:`, `lem:`, `rem:`, `ex:` (and `fig:` for figures),
  followed by a descriptive
  slug (`thm:ellis`, not `thm:5-2`).
* Every statement lists what it depends on with `\uses{label1, label2}` right
  after `\label`, and a proof lists what it uses with its own `\uses` (after
  `\proves{label}` when it does not follow its statement). Omit the `\uses`
  line when there are no dependencies. These build the
  dependency graph and, on tag pages, the "Uses / Used by" lists and the
  proof tree. Give the direct inputs of each proof separately. Repeat an input in
  the proof if the statement also uses it. Keep a direct use when a second route
  reaches the same result. For example, the proof of 93IN uses 93G3 even though
  its statement uses 93IM, which in turn relies on 93G3. After changing a claim,
  inspect its recorded users and recheck affected proofs and formal correspondences.
* The works that a statement or a proof comes from follow, in `\origin{...}` (where the
  statement is from) and `\source{...}` (what it relies on), which print nothing ("People,
  works and links"), and in the other lines of "Sources of the statements"; no other `\cite`
  stands before the History. The proof tree shows the
  results of other works of the `\source` lines with a locator, as in `\cite[Theorem~2.1]{Key}`;
  give each work its own citation with its own locator. A locator shared by
  several keys is ambiguous and omitted from the tree. A citation after
  "see also" or "compare" counts as a pointer and is left
  out, and so is `\origin`. The same data build the interactive proof tree of the whole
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
* **Permanent tags** (`latex/tags`). (For the tags by which pages are cited, see "Page
  tags" above.) Each label gets a four-character tag such
  as `000I`, assigned automatically by `latex/tools/tags.py assign` (run by
  `build.sh`). A new tag begins with the block of the label's area
  (`H…` for Functional analysis): one character, or two under Z (`Z0…` to `ZZ…`,
  1,296 tags each), the blocks of `layout.PARTS`; an area whose block is full gets a
  second one there. A block, once given, is never given to another area, and the
  blocks `0`-`8` to none: `tags.py check` fails on an area registered twice, on a
  block that is malformed, reserved or given to two areas, and on tags in a block
  that no area owns (as when an area is given a new block). Only the 14 blocks
  `ZM`-`ZZ` are free, for the 15 areas of MSC2020 that have none, so they are given
  by this rule. The areas 00 (General and overarching topics), 01 (History and
  biography) and 97 (Mathematics education) get no block and no folder: a page is
  placed by its mathematics, so its primary code is never in these three areas,
  though one of their codes can be a secondary code, and what concerns ModernMath as
  a whole belongs in the front matter. Each of the other 12 (45, 70, 74, 76,
  78, 80, 82, 83, 85, 86, 92 and 93) gets the first free block, in the order
  `ZM`, `ZN`, ..., when the area is added with its first page or its introduction,
  and not before. The last two blocks are then left for areas whose block fills
  up. Tags assigned before
  2 December 2026 begin with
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
  in the same order. The build runs `tags.py check --base` with the base of the
  pull request (on `main`, the commit before the push): it fails unless `latex/tags`
  begins with the lines of the base, unchanged and in order, and each tag added
  since lies in the block of its label's area. To resolve a conflict in
  `latex/tags`, take the base's file (`git checkout origin/main -- latex/tags`) and
  run `tags.py assign`; run `tags.py check --base origin/main` before pushing. To
  change no more of the branch's tags than must change, see "Several open branches" below.
  `tags.py check` also fails unless each area of `layout.PARTS` has its `\input`
  line in `latex/modernmath.tex` and its `toc` entry in `myst/myst.yml`, once each
  and in the same order.
* **Several open branches: tags and labels.** `tags.py check` sees one branch and its base, so
  two open branches can each pass and still collide. In two ways: they give *one tag to two
  labels*, or *one label to two items*, perhaps under tags that are all different.
  `latex/tools/tag_preflight.py` compares them before one is merged. It reads commits only:

  ```sh
  git fetch origin main formal-data pull/12/head:refs/pr/12 pull/15/head:refs/pr/15
  python3 latex/tools/tag_preflight.py --base origin/main --certificates origin/formal-data \
      --sibling '#12' refs/pr/12 --candidate refs/pr/15 --name '#15'
  ```

  Give the branches in the order in which they are to be merged, and for a branch made from
  another its parent, as `--candidate-base` or the third word of `--sibling`.
  - *Who gives tags.* Tags on a branch are **provisional** until it is merged, and so are those
    that the program forecasts. Merge one branch at a time, and let whoever merges give the tags,
    on the latest `main`. Never pick a tag by hand, fill a gap in a block or reserve tags in
    another file: `latex/tags` is the only register.
  - *A tag that is taken* (`tag-collision`). The branch merged first keeps it. In the merge of
    the other, `--base origin/main --candidate REF --certificates origin/formal-data
    --write-ledger latex/tags` writes the lines of `main`, byte for byte, and after them those
    of the branch that do not collide. Then run `tags.py assign` and
    `tags.py check --base origin/main`.
  - *A label that is taken* (`label-conflict`, `independent-definitions`). No new tag mends it:
    decide first whether the two are one item. If they are, keep one and cite it. If not, rename
    the label that no published page has, in both versions, in every `\uses` and `\ref`, in
    `formal/links/` and on its line of `latex/tags`, which keeps its tag; then run
    `formal/tools/ledger.py`. A published label is never renamed for this.
  - *A tag in use* (`binding-in-use`). A certificate, or a file of the branch, already names
    it. Stop, and look at each use. A signed certificate is never edited.
  - *When the answer expires.* The line `state` is a digest of the base, the branches, their
    order and the certificates. Just before the merge, fetch and run the program again with
    `--expect STATE`: it fails if any of them has changed, and then the tags are given anew.
  - Conflicts in `formal/links/` need the same care: formal/README.md, "Merging the links".
* **One `\label` per item.** plasTeX keeps only the last label of an item, so a
  `\uses` of another one is lost and the dependency drops out of the proof
  trees. `tags.py check` fails on an item with two labels.
* Build: `cd latex && ./build.sh` → `_site/latex/index.html` and
  `latex/modernmath.pdf`.
* **Keep the time of the build in proportion to the number of pages.** It used to grow faster,
  up to the limit of its step in `build.yml`: plasTeX read the whole encyclopaedia again for
  every page, and `postprocess.py` copied a whole page for every tag. So plasTeX runs through
  `plastex_site.py`, and in `postprocess.py` find the labels of a page with `by_id` and not
  with `soup.find(id=...)` in a loop, start a page made from another from its `frame_of`, and
  give work that is the same for many pages to `in_parallel`.

## MyST version (`myst/`)

* One Markdown file per page in `myst/<area>/`, with the same file name as its
  LaTeX twin; the area's introduction is `myst/<area>/index.md`. The front page,
  `myst/index.md`, is kept short: the search, the areas of MSC2020 that hold pages
  ("Browse by area"), a few pages and subjects to start with ("Where to start", also
  in the LaTeX front matter) and the cards of the views. "How to read ModernMath" and the
  descriptions of the areas are on the guide, `myst/guide.md` (modernmath.com/guide/),
  which has no LaTeX twin of its own: in the LaTeX version the same text is in the
  front matter (`latex/entries/00-modernmath.tex`), so a change to one goes into the
  other. Each area is a
  folder of the site: modernmath.com/<area>/<page>, where mystmd drops the
  numbers in front of the folder and file names (modernmath.com/functional-analysis/uniform-convexity/).
  Renaming a file changes its address: add the old address to
  `legacy/moved-pages.tsv`, so that it forwards to the new one.
* Statements are `:::{prf:theorem} Title` blocks (also `prf:definition`,
  `prf:proposition`, `prf:corollary`, `prf:lemma`, `prf:remark`,
  `prf:example`) with a `:label:` line. Keep the title on one line. Give a block
  inside a `:::` block a backtick fence to keep the outer block open. Use the
  LaTeX label with the prefix separator `:` changed to `-` (`thm-ellis`).
  Use `prf:proof` for a proof. The build supplies its label from the LaTeX order.
* Cross-references: ``{prf:ref}`thm-ellis` `` for statements, `[](#sec-umf)`
  for sections. Citations stand only in the History and in the note on the formalisation:
  ``{cite:p}`Ellis1960` `` after what the work is cited for, ``(Theorem 2.1 of
  {cite}`Ellis1960`)`` with a locator. The `\origin` and `\source` lines of the LaTeX version, and
  the lines like them, have no counterpart here: the build writes the sources into the box under
  the statement.
* Math between `$...$` or `$$...$$`, standard LaTeX only. No LaTeX outside formulas: write
  the letters themselves (Čech and Frédéric, not `\v{C}ech` and `Fr\'ed\'eric`) and the
  references of MyST. Leave a blank line before a display (`$$`) if it has a label, or if one
  of its lines begins with `\begin{pmatrix}` or another environment that MyST reads as a
  formula of its own (`equation`, `align`, `gather`, `matrix` and the like, but not `aligned`
  or `cases`), begins with `- ` or `+ `, or is a single `=`. Straight after a line of text MyST
  takes such a line out of the display and shows the `$$`.
* Leave a blank line after a list, and do not indent the text that follows it. Otherwise MyST
  shows this text as part of the last item, such as the conclusion of a theorem as part of its
  last condition.
* In both versions, a line of a formula that comes after `\\` and begins with `[` or `*` begins with
  `{}[` or `{}*` instead. The LaTeX site joins the lines: MathJax takes `\\[e,c]` for a line break
  with a length and shows an error in place of the whole formula, and the `*` of `\\*` vanishes.
  Lengths, such as `\\[2pt]`, are right.
* `python3 latex/tools/check_myst.py [PAGE ...]` finds all this in a few seconds, in the MyST pages
  and in the formulas of the LaTeX files: run it before you push.
* There are no dependency lists or permanent tags in this version.
* Do not write numbers in the MyST files. Before `myst build`,
  `myst/tools/site_map.py` gives every statement the number of its LaTeX twin
  (`:enumerator: 18A05.1.6`) and leaves proofs unnumbered, so that both versions
  number statements alike and a reference to another page reads
  "Proposition 18A05.1.6". An unmatched statement label fails the build.
  Correct the labels or restore the missing twin. Compare the two lists in
  both directions, including the kinds of statements and the targets of proofs.
* Do not write lists of dependencies or links to proofs by hand either. The
  same step labels every proof `proof-<label>` (from its LaTeX twin: the proofs
  of a page come in the same order in both versions) and adds after every
  statement a short block, from the `\uses` lists: the flag of the result, and
  folded under it (a dropdown titled "Dependencies and links", with "Lean" and "sources" where
  there are any: `links_summary` in `latex/tools/site_map.py`), what the statement and its proof
  use, what uses it, its formalisations and ModernMath's own Lean code, its certificate, its
  sources ("Sources of the statements"), and the links to its tag, proof tree,
  dependency graph and atlas. The folded part stays in the HTML, so that programs read
  it, but readers see it only when they open it. On the LaTeX site `postprocess.py`
  adds the same block, with the same flag above the fold. Its style is in
  `myst/encyclopaedia.css` and, with that of the other dropdowns of the LaTeX site
  (`mm-fold`), in `CSS` in `postprocess.py`.
* Every proof is shown folded under its statement, on both sites and on every
  page (click "Proof" to open it; the LaTeX site also has a button that opens all
  the proofs of a page). The PDF shows the proofs where the sources put them.
  * A proof that the sources give away from its statement (with `\proves{label}`)
    is moved under its statement, and a
    note "The proof of Theorem N is shown under its statement" stays where it was
    (`relocated()` in `latex/tools/site_map.py`).
  * A proof cites the statements it uses by link, as everywhere in ModernMath: no
    statement or proof is copied into another proof.
* All of this is added at build time from the LaTeX sources, by
  `myst/tools/site_map.py` and `postprocess.py`: do not add `:class: dropdown`,
  moved proofs or such lists by hand.
* Write maths in titles and in the `.bib` files as TeX, as everywhere else.
  mystmd shows page titles and bibliography entries as plain text, so the same
  step writes the maths in MyST page titles in Unicode ("S∞") and has the build
  read copies of the `.bib` files with their maths in Unicode. `postprocess.py`
  does the same for browser-tab titles and tooltips on the LaTeX site. Never
  put Unicode maths in the `.bib` files themselves: pdflatex rejects characters
  such as 𝕊 or ∞. In the copies the name of every journal is also marked so that
  mystmd shows it as written, not in English title case ("Journal für die reine
  und angewandte Mathematik"): write each name as the journal does. And a family
  name that begins with a small letter is put in braces in the copies, since mystmd
  would cite "von Neumann" as "Neumann": write such names as "von Neumann, John".
* The front page of the LaTeX version shows the map of ModernMath, drawn by
  `myst/widgets/encyclopaedia-map.mjs`: the areas, the pages of each by
  sub-area, and for each sub-area a map of its results. Its data come from the
  LaTeX sources through `latex/tools/site_map.py`; each area's `part.tex` names the
  first page of each of its strands, one per sub-area, in a `% strand:` line, and
  a page belongs to the strand of the page before it.
  `postprocess.py` puts the map under the title, with its data in the page. The front page
  of the MyST version lists the areas instead. Never
  write large data into the body of a MyST directive, on one line or on many: mystmd parses the
  body as Markdown first, in a time that grows much faster than its length (with 1 MB
  of data in `index.md` the build took 51 minutes).
* The same files build with two engines:
  * Sphinx (older engine, configured in `myst/conf.py`):
    `cd myst && ./build.sh` → `_site/myst/index.html`.
  * mystmd (newer engine, Jupyter Book 2, configured in `myst/myst.yml`):
    `cd myst && myst start` for a live preview, `myst build --html` for a
    static site in `myst/_build/html`. Both pick up the files of each area whose
    names start with a digit (the `pattern:` lines of `toc:` in `myst.yml`, and a
    `:glob:` toctree in each area's `index.md`), so a new page needs no change
    there; at build time `myst/tools/site_map.py` replaces the patterns by the
    menu of the site, the tree of ModernMath below each area: its sub-areas (the strands
    of `part.tex`), under each sub-area every subject of MSC2020 in it, and under each
    subject the pages whose primary code it is (`msc/entries.tsv`), in the order of
    `part.tex`; a subject that holds no page links to its page at /msc/<code>/
    (`menu()`, tested in `latex/tools/tests/test_menu.py`). Sphinx and the
    Markdown copies need the toctree directives, but mystmd would write the list of all the areas in
    their place, so `site_map.py` leaves them out of its build; without that step mystmd warns about them.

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
  Figures are numbered by page (Figure 18A05.1.1).
* MyST: the twin is a `:::{figure} ../../figures/NAME.svg` block with
  `:name: fig-NAME`, `:figclass: enc-figure`, `:alt:` (the SVG's title) and
  `:width: 100%`, and the same caption. `myst/tools/site_map.py` gives it the
  number of its LaTeX twin. Do not write numbers.
* Do not link figures from the statements by hand: both builds add "Illustrated
  in Fig. N" to the links block of every statement in its `\illustrates`.
* A figure `fig:NAME` gets an interactive version when there is a widget
  `myst/widgets/NAME.mjs` (an anywidget module that needs no data): both builds
  put it under the figure. The figure must make sense without it, as in the PDF.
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
  it when an area is added or renamed; an area without them simply has no banner on its
  introduction and the card of the front page. The page of the area in the tree (`/msc/46-XX/`)
  has the same banner; for the areas that have no folder yet, `msc/tools/pages.py` draws it. The artwork illustrates nothing in the text, so it
  never goes into a page.
* mystmd writes the `og:image` of a page only as a path within the site and no other
  tags for link previews, and it opens every full address in a new tab, including
  the top menu and the links to the search, the graphs, the atlas and the LaTeX
  version, which are not MyST pages. Right after the MyST build, `myst/tools/head_tags.py`
  completes the head of every MyST page: `og:image` as a full address (the area's
  card on the pages of an area that have no picture of their own),
  `twitter:card`, `og:url`, `og:description` (the page's `description`, otherwise
  `DESCRIPTION` in `latex/tools/layout.py`), `<link rel="canonical">`, the home-screen icon
  `/apple-touch-icon.png` (from `images/modernmath/apple-touch-icon.png`), and a small
  script that opens links to modernmath.com in the same tab (links to other sites,
  downloads and clicks with a modifier key keep their behaviour); `myst/encyclopaedia.css`
  hides mystmd's "external link" icon on these links. A page's own
  `description` in its front matter is used wherever it is given; a page without one
  gets the first sentence of its opening, as plain text. When that sentence cannot be
  written without TeX or refers to a statement by its number, the build says so in its
  log, and the page needs a `description` of its own. Once the whole
  site is built, `head_tags.py --rest` gives the other pages (the LaTeX version and
  its tag pages, the search, the graphs, the atlas, the proof trees and `/msc/`) the
  same link previews: the card of the page's area where it has one (from the source
  file of a LaTeX page or tag page, the code of a class, or the graph's area),
  otherwise the social card, and as description a tag page's "How to cite" line, the
  page's own description or `DESCRIPTION`, always in Unicode, never TeX.
* mystmd keeps all the pages in memory until the last one is written, and most of that memory
  went to the HTML of the formulas. `myst/tools/compact-formulas.mjs`, a plugin of mystmd that
  `plugins` in `myst/myst.yml` loads, keeps the HTML of each formula once and in one piece, which
  halves the memory and changes nothing on the pages. The need still grows with every page
  (2.4 GB for 983 pages on 28 December 2026): when a build stops with "JavaScript heap out of
  memory", the limit is `--max-old-space-size` in `.github/workflows/build.yml`.
* mystmd writes each formula four times (MathML and the HTML of KaTeX, in the page and again
  in the data of the theme). `myst/tools/light_pages.py`, which runs after `head_tags.py`,
  rewrites the pages of more than 2 MB so that each formula is there as MathML only, drops
  the drawing of icons that the style sheet hides, and adds a script that draws a formula
  with KaTeX when it comes near the screen: readers see the page as before. `KATEX` in that
  script must be the version that mystmd uses. It may change attributes and the inside of
  formulas, but never add or remove an element of the theme, which takes over the elements
  it finds. The build warns of a page whose content is still over 2 MB ("Pages that
  readers find").
* **No page loads anything from another host**: no script, style sheet, font, picture, or
  frame. The libraries that the pages use (MathJax, KaTeX, d3, dagre, and the style sheets that
  the theme of mystmd asks for) are on the site itself, at `/libraries/<package>@<version>/`.
  `latex/tools/libraries.py` gets them from npm in the version and with the hash that it lists,
  and gives their address on the site to the pages and the scripts of mystmd; its first lines
  say how to add one or change a version. The build fails on a page that loads anything from
  elsewhere: right after mystmd for the MyST pages, and at the end for the whole site. A new
  version of the theme can cause this, when it asks for a new version of a style sheet: add
  that version to the list. Links to other sites are not concerned.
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
  a footer. Neither needs maintaining by hand, provided the two versions of a
  page keep the same file name. The workflow runs `myst/tools/site_map.py` at
  the same point, then restores the MyST files, so the Sphinx check sees them
  as they are in the repository.
* **Every push to `main` is published** at <https://modernmath.com> (mystmd build
  at the root, each area at `/<area>/`, LaTeX build at `/latex/`, proof tree at
  `/proof-tree/`, dependency graphs and Obsidian vaults at `/depgraph/`, the atlas at
  `/atlas/`, the search at `/search/`). Start a branch from `main`, one for
  each topic, and open a pull request against `main`; the build workflow in
  `.github/workflows/build.yml` must pass before merging.
* Besides building, the workflow fails if a label has no tag or an item has two
  labels, if `latex/tags` changes, moves or drops a line of the base, or if the tag
  blocks or the registration of the areas are wrong (`latex/tools/tags.py check
  --base`); if an entry of a `.bib` file in `references/` or `ledger/` is not closed, or a key is
  defined twice in `references/` (`python3 latex/tools/bibliography.py`, in a second; run it after
  each merge that touches these files); if LaTeX stands outside formulas in a MyST page, or the text
  after a list stands in its last item there, or a literal `[` or `*` goes unprotected after `\\`
  in a formula of either version (intentional spacing such as `\\[2pt]` is valid,
  `latex/tools/check_myst.py`). The build checks for MyST statements without a LaTeX
  twin and for proofs out of order (`myst/tools/site_map.py`). It also fails
  if raw TeX shows anywhere on the built site, such as maths in a MyST page
  title, a stray `\label` or an accent written as a command, a `\ref` shows as "??", or a formula of the
  LaTeX site has a command or an environment that MathJax does not know, or a command
  inside `\text{...}`, which it shows as it is written (`latex/tools/check_site.py`, with
  recognised names in `latex/tools/mathjax_names.py`). The function `mend_formulas` in
  `latex/tools/postprocess.py` rewrites valid source formulas as needed. The build also fails if a page
  loads anything from another host (`latex/tools/libraries.py --check`).
* The dependency graph of each area (`/depgraph/<area>/`) is written by
  `latex/tools/depgraph.py` from the same `\uses` lists as the proof trees, with the
  links implied by others removed; the same step zips the Obsidian vaults of
  `tools/obsidian/make_vaults.py` for download. At build time, too, the graph of each
  page, and that of each area in its introduction, is folded under the title, with the
  MSC2020 codes, in both versions; the links block of each
  statement links to its place in the graph (`#s=<label>`), and the menus of both
  sites link to `/depgraph/`. Nothing in them is edited by hand.
* The dependency graph of the areas (`/latex/graph.html`) is written by
  `latex/tools/area_overview.py`: a box for each area that holds statements, which opens
  its graph at `/depgraph/<area>/`, and an arrow from an area to one that uses its
  statements, if it does so at least 25 times (`LEAST`) or if this is the strongest link of
  one of the two. Most links have no arrow, **on purpose**, so the drawing also hides paths
  and cycles, and a missing arrow does not show that two areas are independent. The table
  under it, plain HTML that needs no script, must therefore always have every pair of areas
  of `uses_across`, once, with its number of uses: the choice of the arrows (`arrows`)
  decides what is drawn and what the column "Arrow shown" says, never which rows the table
  has. The page does not draw the statements themselves: Graphviz needed six minutes for
  7,777 of them, more with every page, and the drawing was too wide to read.
* The atlas (`/atlas/`) is written by `latex/tools/atlas.py` from the same data: the
  `\uses` lists, the flags, the formal links and, when they are there, the ledger
  (`formal/ledger.json`) and the certificates. Each statement lies farther from the
  centre the more of what it rests on remains to be formalised (the docstring of
  `atlas.py` gives the formula; no distance is set by hand), each area in a sector in
  the order of MSC2020 and each page on a ray. The data are also published as
  `/atlas/atlas.json`. The links block of each statement, the place of each page in
  the tree, the pages of the classes of MSC2020 that hold pages, the dependency
  graphs and the notes of the Obsidian vaults link to their place in the atlas
  (`#s=<label>`, `#entry=<source file>`, `#msc=<code>`, `#area=<area>`).
* The search (`/search/`) is written by `latex/tools/search.py` from the same data: the
  statements (title, tag, label, kind, number, flag), the pages with their MSC2020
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
  its search box (the head of `search.js` gives the options). Ctrl K and the search
  button of the MyST site open the same search (`head_tags.py` adds the script to every
  MyST page); a query that finds nothing is tried again with its typing errors corrected.
* The [statement explorer](https://modernmath.com/explore/#tag=93IN) reads the declared
  inputs of statements and individual proofs. `latex/tools/knowledge_graph.py` writes
  `/data/graph-v2.json` and `/data/graph-v2.sqlite`. Use the permanent tag for links.
  The statement vault of `tools/obsidian/statement_vault.py` reads this same graph.
  Never build downloads from a personal vault. See [the schema](latex/tools/graph-v2.md).
  When several proof environments prove one statement, give them distinct
  optional headings. List them in source order under the target label in
  `latex/proof-groups.json`. Copy each heading exactly, add a short plain-text
  title and number the routes from 1. Put all required parts on the same route.
  Start a new route only for a complete alternative proof. Check that every route
  proves the entire statement. Keep numbered references and formal correspondences
  separate from dependencies. A correspondence alone does not certify a result.
* `latex/tools/copies.py` publishes each page as Markdown at its own address with
  `.md` for the last `/`, and the data of all statements at `/data/statements.json`. The
  guide describes both for their readers ("Copies for programs"): a change of the form of
  the data needs a new `FORMAT` there and a change of the guide. The build fails on a
  reference to nothing or a statement without a text in the MyST files.
* The text, the figures and the data are under CC BY 4.0 (`LICENSE`), the programs and the
  Lean code under the Apache License 2.0 (`LICENSE-APACHE`); the README says what neither
  covers. Copy code from elsewhere only if its licence allows it, with its notice. `layout.LICENCE` and `layout.LICENCE_URL` name it for the pages, the copies
  and the data, `project.license` in `myst/myst.yml` for the theme. Do not bring in text or
  figures from works whose licence does not allow it.
* **Privacy.** The notice at `/privacy/` is `latex/tools/privacy.html`, and every view links to
  it. It must stay true: a change to what the site, its host or LogiBot does with personal data
  changes the notice and its date in the same pull request. In particular:
  * no page loads anything from another host, which would then know the network address of the
    reader (`latex/tools/libraries.py`, above);
  * the site sets no cookies and counts no readers, and the words of a search stay in the
    browser: in an address they stand after `#`, as in `/search/#q=...`, never after `?`;
  * pages say of living people only what their published work shows: name, work, date, result.
    Nothing from private letters or messages without the consent of the people in them, and
    nothing about health, beliefs, family or private life;
  * a request about personal data goes to Martino Lupini the same day, since it must be answered
    within one month.
* `latex/tools/dates.py` reads from the history when the text of each page last changed
  (moves, front matter and spacing do not count), for the foot and the head of the page,
  the sitemap and the copies. The workflow checks out the whole history for it.
* Do not commit build output (`_site/`, `*.aux`, `modernmath.pdf`, ...).
