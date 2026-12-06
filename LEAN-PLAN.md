# ModernMath in Lean: a plan for Lean code and certificates

ModernMath already points from its statements to the declarations of Mathlib that
formalise them (`formal/`, see `formal/README.md`). This plan goes further: every
definition of ModernMath gets **Lean code**, and every theorem, proposition, lemma
and corollary gets **Lean code for its statement and its proof** and a **Lean
certificate**, a machine-checkable record that the proof was accepted. This file is
the plan; it is kept until the steps below are done, and then becomes the record of
how they were done, as MERGE-PLAN.md is for the merge.

Scale, on 6 December 2026: 2187 statements, of which 325 definitions and 1486
theorems, propositions, lemmas and corollaries (the rest are remarks, examples and
conjectures); 27 statements are linked to 36 declarations of Mathlib so far, and the
sites already show the full code of these declarations under the statements.

Two decisions frame the plan. ModernMath's Lean code is released under the Apache
License 2.0, Mathlib's licence; and it is written to be submitted to Mathlib, the
official library, wherever Mathlib wants it (see "Licence and the way to Mathlib").

## What a reader will see

Under every statement, beside the folded proof, the sites show what Lean knows
about it. Nothing is written by hand in the entries: as for the links to Mathlib
today, both builds add it from the data in `formal/`.

* **A definition.** A folded block *Lean* with its Lean definition, highlighted, and
  a link to its file. When Mathlib defines the same notion, the block names
  Mathlib's definition and the Lean theorem that the two agree (see "Definitions"
  below).
* **A result.** A folded block *Lean* with its statement in Lean. When the result is
  proved in Lean, a second folded block, *Lean proof*, shows the proof (or, when it
  is long, its first lines and a link to the file), and a line names the
  certificate:

  > **Certified in Lean** · Lean v4.xx, Mathlib `02a839b`, ModernMath `fd3ef2d` ·
  > axioms: propext, Classical.choice, Quot.sound · checked by the Lean kernel and
  > by nanoda · [certificate](#) · [how to check it](#)

* **The flags** (`latex/tools/status.py`): a result is *certified* (full green) when
  it has a valid certificate and a reviewed statement (below), or, as now, a link to
  Mathlib with match `same` or `general`.
* **The tag page** of each statement keeps its section *Formalisation*, which now
  also shows the certificate in full, and the Lean declarations that the proof
  depends on.
* **The proof trees and the dependency graph** fill certified statements in green
  and outline in green those whose statement only is in Lean, so that a reader sees
  at a glance how much of an argument is checked.
* **The page Formalisation** of the LaTeX site lists, area by area, every statement
  with its Lean status, and counts them.
* Every Lean block has a link that opens the code in the Lean web editor
  (live.lean-lang.org), so that a reader can run it without installing anything.

The PDF does not reproduce Lean code; it keeps the flags as they are.

## What a certificate is

The Lean kernel checks every proof when a file is compiled, but a reader of a
website cannot see that it did, nor what was checked. A certificate says it, in a
form that anyone can check again. For a result with label `thm:x` and Lean
declaration `ModernMath.X`, `formal/certificates/<tag>.json` records:

| Field | What it holds |
|---|---|
| `label`, `tag`, `decl` | the statement of ModernMath and the declaration of its Lean proof |
| `statement` | the Lean statement, as Lean prints it, and the hash of its kernel term |
| `reviewed` | who read the Lean statement against the text, when, and with which match (`same`, `general`), from `formal/links/` |
| `axioms` | the axioms the proof rests on (`#print axioms`); a certificate is issued only when these are among propext, Classical.choice and Quot.sound, so that no `sorry` and no added axiom can hide |
| `checks` | the checks it passed: Comparator (below), the Lean kernel, a second kernel (nanoda), and `leanchecker` on the compiled files |
| `toolchain`, `mathlib`, `modernmath` | the Lean version and the commits of Mathlib and of this repository |
| `sources` | the hash of the Lean files read, so that a certificate whose files have changed is known to be stale |
| `run`, `attestation` | the GitHub Actions run that issued it, and its signed provenance |

How the checks are made. Each entry has, in Lean, a **statement file** that holds
its definitions and the statements of its results with `sorry` in place of the
proofs, and a **proof file** that proves the same results. The statement file is
short and is what a person reviews. The proof file may be long, and may be written
with any help, including AI tools: it is trusted only through the checks.
[Comparator](https://github.com/leanprover/comparator), the checker maintained by
the Lean FRO, verifies that each theorem of the proof file proves exactly the
statement of the statement file, that the definitions it relies on are those of the
statement file, that the proof uses only the permitted axioms, and that the Lean
kernel accepts it; it can also replay the proofs in nanoda, an independent kernel
written in Rust. It compiles the proof file in a sandbox, so that the proof cannot
change how its statement is read. The Lean reference manual calls it the gold
standard for validating a proof, above `#print axioms` and `leanchecker`.

Who checks the meaning. Comparator guarantees that the Lean proof proves the Lean
statement. Whether the Lean statement says what the text says is a judgement, made
by a person, as for the links to Mathlib today: someone reads the statement file
against the entry and records the match and the date in `formal/links/<area>.yaml`.
A certificate counts for the flags only when this review exists and the reviewed
statement is the one certified (the hash in the certificate equals the hash in the
review); when the Lean statement changes, the review must be made again.

How a reader checks a certificate. The page *How to check a certificate* explains,
in a few commands: clone the repository at the commit named in the certificate, run
`lake exe cache get` and `lake build`, then run Comparator on the entry; or, more
quickly, verify the signed provenance with `gh attestation verify`, which proves that
the certificate was issued by this repository's workflow at that commit.

## The Lean library

`formal/lean/`, today a Lake project that only reads Mathlib, becomes the Lean
library of ModernMath, `ModernMath`, depending on Mathlib at the commit pinned in
`formal/sources.yaml`.

```
formal/lean/
  LICENSE                            the Apache License 2.0 (a copy of Mathlib's)
  lakefile.toml, lean-toolchain, lake-manifest.json
  ModernMath/
    ForMathlib/<path in Mathlib>.lean  definitions and results meant for Mathlib, in its layout and style
    Statements/<Area>/<Entry>.lean     the entry's results stated (with sorry), reviewed by people
    Proofs/<Area>/<Entry>.lean         the same results, proved
  Extract.lean                       reads Mathlib and ModernMath for the site (extended)
  comparator/<area>/<entry>.json     what Comparator checks for the entry (written by a tool)
```

* **`ForMathlib/`** holds what Mathlib may want: definitions, general lemmas and
  theorems, each in a file at the path where it would sit in Mathlib, importing only
  Mathlib and other `ForMathlib` files, with nothing that belongs to ModernMath alone
  (no attributes of ModernMath, no references to its entries). Such a file can be
  proposed to Mathlib as it is. Links from statements to its declarations are kept in
  `formal/links/` (source `modernmath`), like links to Mathlib.
* **One pair of statement and proof files per entry**, named as the entry
  (`46-functional-analysis/15-uniform-convexity` →
  `ModernMath/Statements/FunctionalAnalysis/UniformConvexity.lean`), so that the
  ownership of files by areas (AGENTS.md) extends to Lean: work on an area changes
  only its own Lean files. They state ModernMath's results in the terms of Mathlib
  and `ForMathlib`, and prove them; results that only ModernMath needs (for instance
  those of the reproduced preprints) are proved here, in Mathlib's style too.
* In the statement and proof files, a declaration names the statement it formalises
  with an attribute, so that the link sits next to the code: `@[modernmath "thm:ellis"]`.
  The extraction reads these attributes; a declaration without one is an auxiliary
  lemma.
* A statement file imports Mathlib, `ForMathlib` and the statement files of the
  entries it uses, never a proof file; a proof file imports its statement file and
  whatever it needs.
* A result proved in Mathlib is not proved again: its proof file applies Mathlib's
  theorem, and the existing link records the match.
* A result cited from the literature without proof in ModernMath may still be
  stated in Lean; it is then marked `statement` until someone proves it.

### Definitions

A definition cannot be certified, since nothing is proved, but it can be checked
in three ways, which the site shows:

1. it compiles, in the statement file, with no `sorry`;
2. a person has reviewed it against the text (`formal/links/`, match `definition`);
3. when Mathlib defines the same notion, ModernMath uses Mathlib's definition
   directly, or proves a Lean theorem that the two agree (`@[modernmath_agrees
   "def:x"]`), which is then certified like any result.

ModernMath's own definitions are kept only for notions that Mathlib does not have
(for instance phantom length and dynamical length), and the
definitions of an entry come in the order of the entry.

### Status of a statement

Each statement has one of these Lean statuses, computed by the tools:

| Status | Meaning | On the sites |
|---|---|---|
| none | nothing in Lean yet | no Lean block |
| `defined` | a definition, compiled and reviewed | *Lean* block |
| `stated` | the statement is in Lean (with `sorry`) and reviewed | *Lean* block, green outline in the proof trees |
| `certified` | proved in Lean, with a valid certificate and a review of the same statement | *Lean* and *Lean proof* blocks, certificate line, full green flag |
| `stale` | a certificate exists but the Lean files or the review have changed | shown as `stated` until the workflow issues a new certificate |

The existing matches of links to Mathlib (`same`, `general`, `partial`,
`definition`, `statement`, `related`) stay as they are and are combined with these
statuses on the sites.

## Importing Mathlib

ModernMath builds on Mathlib, not beside it.

* **The dependency.** `formal/lean/lakefile.toml` requires Mathlib at the commit pinned
  in `formal/sources.yaml` (the two must stay equal), and `lake-manifest.json` records
  the versions resolved. The workflows download Mathlib's compiled files
  (`lake exe cache get`) instead of compiling Mathlib.
* **Imports.** Each file imports only the Mathlib modules it needs, as Mathlib's own
  files do: a file proposed to Mathlib cannot `import Mathlib`, and narrow imports
  keep builds fast.
* **Reuse, never duplicate.** Before defining a notion or stating a result, search
  Mathlib: its documentation, Loogle, the tactic `exact?`, the existing links. A notion
  that Mathlib defines is used as Mathlib defines it; a result that Mathlib proves is
  proved in one line from Mathlib's theorem, and its link records the match. Where
  ModernMath's notion must differ (other conventions, more generality), an agreement
  theorem says how the two relate.
* **Mathlib's code on the sites.** For every statement linked to Mathlib, both sites
  show, folded under the statement and on its tag page, the full code of the linked
  declarations as written in Mathlib (docstring, attributes, statement, and proof or
  definition), unmodified, with Lean's full statement (which shows the `variable`
  lines in force) and the credit the Apache License asks for: file, lines, commit,
  copyright notice, authors and licence. `formal/tools/locate.py` reads the code
  from a checkout of Mathlib at the pinned commit (only the files it needs); the Lean
  extraction adds the full statements and the axioms.
* **Certificates for Mathlib's results.** A result linked to Mathlib with match `same`
  or `general` is flagged certified today on the strength of the reviewed link. With
  the library it also gets a certificate: its statement file states it in ModernMath's
  terms, its proof file applies Mathlib's theorem, and Comparator checks the whole
  chain, Mathlib's proof included, against the reviewed statement.
* **Moving to a newer Mathlib.** One pull request changes the commit in `sources.yaml`
  and `lakefile.toml` and the version in `lean-toolchain`, runs `lake update`,
  rebuilds, repairs what Mathlib's changes broke (renamed declarations, changed
  statements), runs `locate.py` again, and reads again every link whose declaration
  changed (formal/README.md). Certificates issued at the old commit become `stale`
  until the workflow issues new ones. Moving often, for instance every month, keeps
  each move small and keeps the code close to what Mathlib would accept.

## Licence and the way to Mathlib

ModernMath's Lean code is released under the Apache License 2.0, Mathlib's licence
(`formal/lean/LICENSE`, and `license = "Apache-2.0"` in `lakefile.toml`). The aim is
that it end up in Mathlib, the official library, wherever Mathlib wants it:
ModernMath is the place where the code is written, used and checked, and from which
it is proposed to Mathlib when it is ready. This asks of the code, from its first
line:

* **Mathlib's file header.** Every Lean file starts with

  ```lean
  /-
  Copyright (c) 2026 <names>. All rights reserved.
  Released under Apache 2.0 license as described in the file LICENSE.
  Authors: <names>
  -/
  ```

  then its imports, then a module docstring (`/-! ... -/`) with a title, a summary
  of its main definitions and results, its notation and its references. Mathlib's
  header linter checks this format.
* **Mathlib's standards**: its naming conventions, style guide and documentation
  guidelines; a docstring for every definition and main theorem; statements in the
  generality that is natural for them, since Mathlib prefers the general form; no
  `sorry` and no added axioms in proved code. The workflow runs Mathlib's linters on
  the library, so that a file needs no rewriting for style when it is proposed.
* **The layout for upstreaming**: `ForMathlib/`, above, mirrors Mathlib's folders and
  depends only on Mathlib, so that a file moves to Mathlib without changes to its
  imports.
* **The way in.** Proposals follow Mathlib's contribution process
  (<https://leanprover-community.github.io/contribute/>): discuss on the Lean Zulip
  before and while working, open small pull requests, and answer the reviews. Each
  pull request is opened and defended by a person who understands every line of it.
  Mathlib's guide warns that code written by AI does not, at present, meet its
  standards of generality, integration and style, and that reaching them takes Lean
  written and understood by hand; it asks that pull requests with much LLM-generated
  code carry a label saying so. Code written with AI tools for ModernMath's
  certificates is therefore reworked and owned by a person before it goes to
  Mathlib, and its origin is disclosed.
* **After a merge**, the ModernMath declaration is removed, its uses point to
  Mathlib's, the statement's link becomes a link to Mathlib (match `same`), and the
  certificate is issued again at the Mathlib commit that contains it. The sites then
  show Mathlib's code, with its new copyright notice and authors.

## The workflow

A new GitHub Actions workflow, *Check ModernMath in Lean*, replaces *Read Mathlib
with Lean* (`.github/workflows/formal.yml`) and runs on every push that changes
`formal/`:

1. installs Lean (elan) and gets Mathlib's compiled files (`lake exe cache get`), so
   that only ModernMath's files are compiled;
2. builds `ModernMath` (`lake build`), which fails on any error;
3. runs Comparator on every entry whose files changed (all entries on `main`), with
   nanoda as the second kernel, and `leanchecker` on the compiled files;
4. runs the extraction (`Extract.lean`, extended): for every declaration with a
   `@[modernmath ...]` attribute, its code, its statement as Lean prints it, its
   axioms, its dependencies and its file and lines; and, as now, the same for the
   linked Mathlib declarations;
5. writes the certificates of the results that passed and signs them with GitHub's
   build provenance (`actions/attest-build-provenance`);
6. publishes the data and the certificates for the site.

Where the certificates live. A certificate names the commit it was issued at, so it
cannot be committed in that same commit. The workflow therefore publishes them as
the assets of a release named after the commit (or on a branch `formal-data`), and
the build of the site (`build.yml`) downloads the newest set issued for the Lean
files it builds, checking the hash of the files; certificates for files that have
since changed are shown as `stale`. The data that today is committed by hand
(`formal/data/mathlib-lean.json`) moves to the same place, so that nobody needs to
download an artifact and commit it.

Run time: with Mathlib's cache, a build of a few hundred Lean files takes minutes;
Comparator and nanoda add time in proportion to the proofs checked, which is why
pull requests check only the entries they change.

The site build adds the Lean blocks, the certificate lines and the statuses on both
sites, from the same data: `myst/tools/site_map.py` and `latex/tools/postprocess.py`,
as for the links to Mathlib, so that the entries themselves never change.

Highlighting. The sites already highlight the Mathlib code they show: the LaTeX
site with Pygments (its Lean 4 lexer), the MyST site with mystmd's own highlighter. A later version can use
[SubVerso](https://github.com/leanprover/subverso), the library behind Verso and
the Lean reference manual, to extract Lean's own highlighting with hovers (the type
of every name, and the proof state at every tactic); its JSON output would be
rendered by a small widget on both sites.

## Rules (to be added to AGENTS.md and formal/README.md)

1. **No unchecked claims.** A statement is marked `stated` or `certified` only after a
   person has read its Lean statement against the entry, at the pinned commits, and
   recorded the match; the note says how the two differ (generality, conventions,
   universe levels, a missing half).
2. **No added axioms, no `sorry` in a proof file.** The workflow refuses both;
   a result whose proof needs a theorem that is not yet in Lean is `stated`, and the
   missing theorem is stated as its own declaration and listed in the entry's file.
3. **The Lean files follow the entries.** When a statement changes, its Lean statement
   is changed in the same pull request, or its link is marked for review; the
   workflow fails when a reviewed statement no longer matches its hash.
4. **Credit.** Code taken or adapted from Mathlib or another library keeps its
   copyright notice and names its source, as `formal/README.md` asks of reproduced
   declarations. AI tools used to write proofs are named in the pull request.
5. **Areas own their Lean files**, as they own their entries; the shared files
   (`lakefile.toml`, the extraction, the workflow) change only in a pull request of
   their own.
6. **Mathlib's standards.** Every Lean file has Mathlib's copyright header and a module
   docstring, and follows Mathlib's naming conventions, style and documentation
   guidelines; the workflow runs Mathlib's linters. What may go to Mathlib lives in
   `ForMathlib/` and depends only on Mathlib.

## Steps

1. **Infrastructure** (one pull request): the library skeleton in `formal/lean/`, the
   attribute, the extended extraction, Comparator and nanoda in the workflow,
   certificates and their publication, the statuses in `status.py`, the Lean blocks
   on both sites, the page *How to check a certificate*, and the rules above in
   AGENTS.md and formal/README.md. Pilot: one short entry whose notions are all in
   Mathlib, so that the whole path, from statement file to certificate on the site,
   is exercised end to end.
2. **Definitions**, area by area, starting where Mathlib already has the foundations
   (order, general topology, category theory, topological groups, Banach spaces):
   each definition either reuses Mathlib's or is defined, with its agreement theorem
   when Mathlib has an equivalent notion.
3. **Statements** of the results, entry by entry, in the order of `part.tex` (an entry's
   statements may use only definitions that are already in Lean), each reviewed.
4. **Proofs**, starting with the results whose proofs in ModernMath are short and rest
   on Mathlib, then the main results of the entries, then the reproduced preprints,
   whose Proofs entries give complete arguments to follow. The draft-formalization
   workflow (Phat and PaperFormalizerToolkit) suits a whole Proofs entry.
5. **Upstreaming**, from the first definitions on, not at the end: when a `ForMathlib`
   file is stable, used and reviewed, a person discusses it on the Lean Zulip and
   proposes it to Mathlib in small pull requests; once merged, the ModernMath
   declaration gives way to Mathlib's (see "Licence and the way to Mathlib").

Some areas will wait for Mathlib: much of the theory of C*-algebras, Polish group
actions and Borel reducibility is not in Mathlib yet, so for these the first goal is
`stated`, with the missing foundations listed as the work to do.

## Decisions for the editor

* **One repository or two.** The plan keeps the Lean library in this repository, so
  that a statement and its Lean code change in one pull request; a separate
  repository (`eulogica/modernmath-lean`) would keep the site's builds lighter but
  would split each change in two.
* **Who is named in the headers.** Mathlib's header names people in its copyright
  and `Authors:` lines; decide who is named for code written for ModernMath (its
  human authors, and whether LogicArtificialis appears), and who opens the pull
  requests to Mathlib.
* **How often to move to a newer Mathlib** (monthly is suggested above).
* **The second kernel.** nanoda, as Comparator supports it; another independent
  checker can be added later.
* **Where the certificates are published**: release assets or a `formal-data` branch.
* **Who reviews Lean statements**, and whether a review by a person other than the
  author of the Lean code is required for `certified`.
