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
sites link to the code of these declarations under the statements.

Three decisions frame the plan.

1. ModernMath's Lean code is released under the Apache License 2.0, Mathlib's
   licence, and is written to be submitted to Mathlib, the official library,
   wherever Mathlib wants it ("Licence and the way to Mathlib").
2. Lean code is imported from **Mathlib** when Mathlib has it, and otherwise from
   **[Tau Ceti](https://github.com/TauCetiProject/TauCeti)**, a library downstream of
   Mathlib that AI contributors write under human-directed roadmaps, incubated by the
   Lean FRO and the Mathlib Initiative ("Importing Mathlib and Tau Ceti"). Only what
   neither has is written for ModernMath.
3. ModernMath's pages and their Lean code are written so that they can be
   proposed to Tau Ceti as **roadmaps with Lean code** ("Exporting to Tau Ceti as
   roadmaps").

What neither library has can thus take one of two routes: a person writes it for
ModernMath to Mathlib's standards and proposes it to Mathlib, or ModernMath proposes
it to Tau Ceti as a roadmap and imports it once Tau Ceti's contributors have built
it. Every page is written so that both routes stay open.

## What a reader will see

Under every statement, beside the folded proof, the sites show what Lean knows
about it. Nothing is written by hand on the pages: as for the links to Mathlib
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

* **Where the code comes from.** Every Lean declaration shown carries a flag:
  *Mathlib* or *Tau Ceti*, imported, or *ModernMath*, native. ModernMath's own code
  also says whether a person has reviewed it (*not reviewed by a person*, *reviewed by
  NAME, DATE*, *changed since its review*, from `formal/reviews.yaml`) and how far it
  has gone towards the library it is meant for (*candidate for Mathlib* or *for a Tau
  Ceti roadmap*, *being revised*, *proposed*, *accepted*, from `formal/upstream.yaml`),
  and the page Formalisation lists it all (formal/README.md, "What readers see of the
  Lean code" and "The way upstream").
* **The flags** (`latex/tools/status.py`): a result is *certified* (full green) when
  it has a valid certificate and a reviewed statement (below), or, as now, a link to
  Mathlib or to Tau Ceti with match `same` or `general`.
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
declaration `ModernMath.X`, `certificates/<tag>.json` on the branch `formal-data` records
(written by `formal/tools/certify.py` in `.github/workflows/certify.yml`):

| Field | What it holds |
|---|---|
| `label`, `tag`, `decl` | the statement of ModernMath and the declaration of its Lean proof |
| `certified` | declaration names, whitespace-normalised statement source text, SHA-256 of that text (not an elaborated kernel-term hash), and issuance-time review metadata |
| `reviewed` | whether all certified declarations had a current human review at issuance, from `formal/reviews.yaml` through the ledger |
| `axioms` | the permitted axiom allowlist from the comparator configuration; the comparator checks it, not an enumeration of axioms actually used |
| `checks` | the checks it passed: `lake comparator --paranoid` (below), with the Lean kernel and the other checkers bundled with Lean (`leanchecker-paranoid`, `lean4lean`, nanoda, `con-leche`, `con-ron`) |
| `toolchain`, `mathlib`, `modernmath` | the Lean version and the commits of Mathlib and of this repository |
| `sources` | text SHA-256 of the statement, proof, configuration and local definitions, not an exhaustive dependency-closure manifest |
| `dependency_lock` | resolved Lake dependency manifest, recorded for new certificates |
| `run`, `issued` | issuance run URL and date; the signed artifact attestation is stored separately by GitHub |

How the checks are made. Each page has, in Lean, a **statement file** that holds
its definitions and the statements of its results with `sorry` in place of the
proofs, and a **proof file** that proves the same results. The statement file is
short and is what a person reviews. The proof file may be long, and may be written
with any help, including AI tools: it is trusted only through the checks.
`lake comparator`, part of Lean since v4.35.0 (it replaced the Lean FRO's separate
Comparator, now deprecated), verifies that each theorem of the proof file proves exactly
the statement of the statement file, that the definitions it relies on are the same,
that the proof uses only the permitted axioms, and that the Lean kernel accepts it;
with `--paranoid` it also runs the other checkers bundled with Lean, among them
nanoda, an independent kernel written in Rust, and lean4lean. It compiles the proof
file in a bubblewrap sandbox, so that the proof cannot
change how its statement is read. The Lean reference manual calls it the gold
standard for validating a proof, above `#print axioms` and `leanchecker`.

Who checks the meaning. `lake comparator` guarantees that the Lean proof proves the Lean
statement. Whether the Lean statement says what the text says is a judgement, made
by a person, as for the links to Mathlib today: someone reads the statement file
against the page and records a review in `formal/reviews.yaml`. The ledger checks the
review against the current declaration source under its own hash convention. For the
site to flag a result Certified, it also needs a full-coverage certificate that is
authenticated when the site is built, not stale and consistent with the repository
(formal/README.md, "Certificates").
The certificate statement hash and ledger review hash use different input text; do not
compare these hashes directly. When the reviewed Lean statement changes, review it again.

How a reader checks a certificate. The section *Certificate* of each tag page gives three
ways. Without installing anything: fork the repository on GitHub, enable Actions in the
fork and run the workflow *Check a certificate again* (`.github/workflows/recheck.yml`)
with the tag and optionally the formal-data commit and certificate SHA-256 (to select exact bytes).
The workflow binds the tag to the authenticated certificate and the tag/label and
declarations in the pinned source, restricts provenance to the issuer's GitHub-hosted
main-branch certify.yml at the recorded commit, verifies source hashes and dependencies,
and reruns the sandboxed paranoid comparator with its reported configuration.
New certificates record the resolved Lake dependency manifest; old ones do not prove
historical transitive resolution. The summary distinguishes kernel checking from human
review of meaning. A different issuer is a different trust root. More quickly, verify
provenance alone with the restricted gh attestation command in formal/tools/certificates-README.md;
it is an issuance claim, not a proof or a human review.
On a Linux computer with bubblewrap: clone the recorded commit, run lake exe cache get (first
`MATHLIB_NO_CACHE_ON_UPDATE=1 lake update` only if that commit has no lake-manifest.json), then lake comparator --config comparator/<area>/<entry>.json
--paranoid in formal/lean, and independently check the certificate metadata and report.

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
    Defs/<Area>/<Entry>.lean           the page's definitions, imported by both files below
    Statements/<Area>/<Entry>.lean     the page's results stated (with sorry), reviewed by people
    Proofs/<Area>/<Entry>.lean         the same results, proved, word for word the same statements
  Extract.lean                       reads Mathlib and ModernMath for the site (extended)
  scripts/                           the checks of the library (formal/README.md)
  comparator/<area>/<entry>.json     what `lake comparator` checks for the page: the proved theorems
```

* **`ForMathlib/`** holds what Mathlib may want: definitions, general lemmas and
  theorems, each in a file at the path where it would sit in Mathlib, importing only
  Mathlib and other `ForMathlib` files, with nothing that belongs to ModernMath alone
  (no attributes of ModernMath, no references to its pages). Such a file can be
  proposed to Mathlib as it is. Links from statements to its declarations are kept in
  `formal/links/` (source `modernmath`), like links to Mathlib.
* **One pair of statement and proof files per page**, named as the page
  (`46-functional-analysis/15-uniform-convexity` →
  `ModernMath/Statements/FunctionalAnalysis/UniformConvexity.lean`), so that the
  ownership of files by areas (AGENTS.md) extends to Lean: work on an area changes
  only its own Lean files. They state ModernMath's results in the terms of Mathlib
  and `ForMathlib`, and prove them; results that only ModernMath needs (for instance
  those taken from preprints) are proved here, in Mathlib's style too.
* In the statement and proof files, a declaration names the statement it formalises
  with an attribute, so that the link sits next to the code: `@[modernmath "thm:ellis"]`.
  The extraction reads these attributes; a declaration without one is an auxiliary
  lemma.
* A page's definitions are in its `Defs` file, which both its statement file and its
  proof file import: the comparison needs the same definitions on both sides, and the
  same theorem names, so a proof file repeats the statements of the statement file
  word for word and does not import it. A statement file imports Mathlib, individual
  Tau Ceti modules, `ForMathlib` and the `Defs` files of the pages it uses, never a
  proof file; a proof file imports the proof files of the pages it uses and whatever
  it needs. Until the attribute below exists, a theorem names the statement it
  formalises in its docstring, "(ModernMath, `thm:open-mapping`)", which
  `formal/tools/certify.py` reads. A statement file is the `Suggested.lean`
  of the page's roadmap ("Exporting to Tau Ceti as roadmaps"), so it uses `sorry`
  honestly: a condition that cannot yet be stated is left out, never replaced by a
  `Prop`-valued field or a `def ... : Prop := sorry`, which assert nothing.
* Every file opts into Lean's module system (a leading `module`, then `public import`
  for what it re-exports), as Mathlib's and Tau Ceti's files do, so that each library
  can import the others' files.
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
definitions of a page come in the order of the page.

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

## Importing Mathlib and Tau Ceti

ModernMath builds on Mathlib and Tau Ceti, not beside them.

* **Mathlib first, then Tau Ceti.** For every notion and result, the order of
  preference is: Mathlib; if Mathlib does not have it, Tau Ceti; if neither has it,
  ModernMath's own code (`ForMathlib/`, or the page's files), or a roadmap for Tau
  Ceti. Links follow the same order: a statement is linked to Mathlib's declaration
  when there is one, and to Tau Ceti's otherwise (`source: tauceti` in
  `formal/links/`). When Mathlib gains something that was taken from Tau Ceti, the
  imports and the link move to Mathlib, as Tau Ceti itself adopts Mathlib's design and
  deletes its own when Mathlib's lands.
* **The dependency on Mathlib.** `formal/lean/lakefile.toml` requires Mathlib at the commit pinned
  in `formal/sources.yaml` (the two must stay equal), and `lake-manifest.json`, which is
  committed, records the versions resolved: the workflows build these, and
  `formal/tools/check.py` fails when the three disagree. The workflows download Mathlib's
  compiled files (`lake exe cache get`) instead of compiling Mathlib.
* **Imports.** Each file imports only the Mathlib modules it needs, as Mathlib's own
  files do: a file proposed to Mathlib cannot `import Mathlib`, and narrow imports
  keep builds fast.
* **Reuse, never duplicate.** Before defining a notion or stating a result, search
  Mathlib: its documentation, Loogle, the tactic `exact?`, the existing links. A notion
  that Mathlib defines is used as Mathlib defines it; a result that Mathlib proves is
  proved in one line from Mathlib's theorem, and its link records the match. Where
  ModernMath's notion must differ (other conventions, more generality), an agreement
  theorem says how the two relate.
* **Mathlib's code on the sites.** The sites do not reproduce the code of Mathlib or
  Tau Ceti (decided on 18 December 2026, to keep the pages light). For every statement
  linked to them, both sites link, under the statement and on its tag page, to the
  documentation of each declaration and to its source at the pinned commit (file and
  lines). `formal/tools/locate.py` reads those locations from a checkout of the library
  at the pinned commit (only the files it needs); the Lean extraction adds the axioms and
  the dependencies. Nothing of their code is kept in the repository either: `formal/data/`
  holds only the locations, and Mathlib's lists of theorems are read from the checkout
  instead of being copied (decided on 19 December 2026).
* **Certificates for Mathlib's results.** A result linked to Mathlib with match `same`
  or `general` is flagged certified today on the strength of the reviewed link. With
  the library it also gets a certificate: its statement file states it in ModernMath's
  terms, its proof file applies Mathlib's theorem, and `lake comparator` checks the whole
  chain, Mathlib's proof included, against the reviewed statement.
* **The dependency on Tau Ceti.** Tau Ceti tracks Mathlib's `master` branch, and each
  of its commits builds against the Mathlib commit in its `lake-manifest.json`. Once
  ModernMath's library imports Tau Ceti, `lakefile.toml` requires Tau Ceti at the
  commit pinned in `formal/sources.yaml` (key `tauceti`), and Mathlib's pin and the
  Lean version are those of that Tau Ceti commit (recorded there as `mathlib` and
  `lean`), so that the two libraries are compiled against the same Mathlib.
  Files import individual Tau Ceti modules: Tau Ceti's root module re-exports
  nothing, by design. Tau Ceti publishes the compiled files of its dated snapshots, and
  the pin is one of them, so the workflows download them (`lake cache get`, with the
  service named in `lakefile.toml`). The job that issues the certificates does not: it
  compiles the Tau Ceti modules that are imported (with their own imports), so that a
  certificate rests on no compiled files but Mathlib's; narrow imports keep this short.
* **Tau Ceti's code on the sites.** A statement linked to Tau Ceti shows its code like
  Mathlib's, with the file's notice ("The Tau Ceti contributors") and the Apache
  License; the formalisation page says that Tau Ceti is written by AI contributors.
  ModernMath accepts Tau Ceti's code and its checks without review, as it accepts
  Mathlib's ("Decided"): Tau Ceti admits no `sorry` and audits its own axioms, and a
  link to Tau Ceti with match `same` or `general` certifies its result, as a link to
  Mathlib does. Once the library imports Tau Ceti, `lake comparator` also checks the
  whole chain, Tau Ceti's proofs included, against the reviewed statement.
* **Moving to newer versions.** One pull request moves Tau Ceti (once it is imported)
  and Mathlib together: it chooses a Tau Ceti commit, takes the Mathlib commit and the
  Lean version from its manifest, changes them in `sources.yaml`, `lakefile.toml` and
  `lean-toolchain`, runs `lake update`, commits the new `lake-manifest.json`, rebuilds,
  repairs what the changes broke (renamed declarations, changed statements), runs
  `locate.py` again for both libraries, and reads again every link whose declaration
  changed (formal/README.md).
  Certificates issued at the old commits become `stale` until the workflow issues new
  ones. Moving often, for instance every month, keeps each move small and keeps the
  code close to what Mathlib would accept.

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
  `sorry` and no added axioms in proved code. The workflow runs Mathlib's linters and Tau
  Ceti's audits on the library (formal/README.md, "The checks of the Lean code"), so that a
  file needs no rewriting for style when it is proposed.
* **The layout for upstreaming**: `ForMathlib/`, above, mirrors Mathlib's folders and
  depends only on Mathlib, so that a file moves to Mathlib without changes to its
  imports.
* **The way in.** Proposals follow Mathlib's contribution guide
  (<https://mathlib.org/contribute/>, which replaced the pages on
  leanprover-community.github.io): discuss on the Lean Zulip before and while
  working, open small pull requests, and answer the reviews. Its rules on AI, as it
  states them in its mid-2026 version, are part of this plan:
  * code written by AI without the supervision of a Lean subject expert does not meet
    Mathlib's standards, and reaching them takes understanding and writing Lean by
    hand;
  * the person who opens a pull request must understand everything an AI wrote in it,
    including every design decision, and be able to justify each to the reviewers
    without the help of an AI;
  * the pull request says which AI tools were used and how; one with a substantial
    amount of LLM-generated code carries the label `LLM-generated`; and text written
    by an LLM is marked, preferably with a 🤖 before it;
  * reviewers close low-quality pull requests made with LLMs without comment, and
    repeated pull requests without the effort of learning lead to suspension from
    pull requests and from the Zulip;
  * messages on the Zulip are not written with an LLM.

  Code written with AI tools for ModernMath's certificates is therefore reworked and
  owned by a person before it goes to Mathlib, with its origin disclosed, and the
  discussions on the Zulip are written by that person.
* **Tau Ceti's material and Mathlib.** Tau Ceti does not send its material to Mathlib,
  but Mathlib contributors may take any of it for their own pull requests. A person
  working on ModernMath may do so under the same rules: Tau Ceti's code is written by
  AI, so such a pull request says so and carries the label `LLM-generated` unless the
  code has been rewritten by hand.
* **After a merge**, the ModernMath declaration is removed, its uses point to
  Mathlib's, the statement's link becomes a link to Mathlib (match `same`), and the
  certificate is issued again at the Mathlib commit that contains it. The sites then
  link to Mathlib's code, where its new copyright notice and authors are.

## Exporting to Tau Ceti as roadmaps

Tau Ceti is directed by roadmaps, kept in
[TauCetiRoadmap](https://github.com/TauCetiProject/TauCetiRoadmap): a roadmap is the
definitive specification of an area, written so that an AI contributor and its
reviewers can act on it without guessing, usually with suggested Lean signatures in a
`Suggested.lean`. Humans write and approve the roadmaps; AI contributors write the
code in Tau Ceti. ModernMath's pages already hold what a roadmap needs (statements,
the dependencies between them, references, conventions), so each page, which treats
one topic, is
written so that it can be turned into a roadmap with Lean code by a tool, and
proposed to Tau Ceti by a person.

**Following the tree of ModernMath.** The export keeps the tree that the MSC2020
codes give ModernMath (AGENTS.md, "The tree of ModernMath"); ModernMath is never
reorganised to fit Tau Ceti. Tau Ceti nests roadmaps: a top-level roadmap carries the
arXiv topic in its `metadata.toml`, and its sub-roadmaps, directories inside it,
inherit that topic. So:

* each **sub-area** of MSC2020 that holds pages (a strand of its area's `part.tex`,
  such as 46Lxx) becomes a top-level roadmap, whose topic is the arXiv class of that
  sub-area and whose overview names the area (46-XX) and the sub-area;
* each **page** of the sub-area becomes a sub-roadmap inside it, in the order of
  `part.tex`, and its overview records its MSC2020 subjects, primary and secondary, from
  `msc/entries.tsv`; a page with nothing left to formalise is no roadmap and is left out
  (below);
* the boundaries of the roadmaps are those of the MSC2020 classes. Where an existing
  roadmap of Tau Ceti covers part of the same ground (for instance its roadmaps on
  C*-algebras, their classification, and Banach spaces), the exported roadmap consumes
  that material through its supplier contracts instead of building it again, as the
  rule "Mathlib first, then Tau Ceti" asks.

**How ModernMath maps to a roadmap.** `formal/tools/roadmap.py` writes the directories
of the roadmaps of a sub-area from the sources, reading the structure (statements,
subsections, `\uses`) from the LaTeX version and the text, as Markdown, from the MyST
version:

| Roadmap | From ModernMath |
|---|---|
| `README.md`, `# Roadmap: <title>` and the overview starting **Summary.** (main objects, headline theorems with their real hypotheses, the two to five neighbouring roadmaps or library areas) | for a sub-area, the introduction of its area and the pages of its strand; for a page, its title, its introduction, the statements that no other statement of the group uses, and its MSC2020 subjects |
| `## Conventions` | the conventions in the introduction of the page's area |
| `## Layer k: …`, in build order, each with its `### Dependencies` | the subsections of the page, in the order of the dependency graph (`\uses`) where it differs from theirs; each definition and result is a section `### k.i`, with a `*Needs:*` paragraph from the `\uses` of its statement and proof, and the remarks, tables and prose between them stay in their layer |
| `## Worked examples` | the page's examples that no statement uses (an example that one uses is a section) |
| `## Scope and ownership`, `## Exact supplier contracts` (`### From …`) | the links to Mathlib and Tau Ceti (match `same`, `general` or `definition`) of the statements used: such a statement is not a target, and is cited by its declarations; and the sections needed from the other roadmaps |
| `## Provenance`, kept secondary | the page, and each section's statement in it, with its tag and the works it comes from (its `\origin` and `\source` lines) |
| `## References` | the works the roadmap cites, from the bibliography |
| `Suggested.lean`, opened with Tau Ceti's standard note that the `README.md` is definitive | the page's statement file, with the ModernMath declarations it uses written in place, so that it imports only Mathlib and Tau Ceti, in the namespace `TauCetiRoadmap.<Roadmap>.<Entry>` |
| `metadata.toml`, `topic` (an arXiv class), for the sub-area's roadmap only | the sub-area, by the table `TOPIC` of the tool: for instance 03Exx → math.LO, 37Bxx → math.DS, 46Bxx → math.FA, 46Lxx → math.OA, 22Axx → math.GR, 18Axx → math.CT, 16Dxx → math.RA, 54Hxx → math.GN |

The roadmap of a sub-area is named after its MSC2020 title (`SetTheory`, or another name
with `--name`), and the roadmap of a page after the page's file name
(`07-vaught-transforms` → `VaughtTransforms`). Where the title of a sub-area would give it
the name of one of its pages, the table `NAME` of the tool names it instead, by what
MSC2020 puts under it: 12Jxx is `TopologicalFieldsAndValuations` and 30Fxx
`RiemannSurfaceTheory`, beside their pages `TopologicalFields` and `RiemannSurfaces`. A section takes its heading from the
statement's title, or, when it has none, from its label: such headings are to be read, and
improved where the label is terse. (Titles that only attribute the statement, such as
`Becker–Kechris`, are no longer written: AGENTS.md, "People, works and links".) For example:

    python3 formal/tools/roadmap.py --list
    python3 formal/tools/roadmap.py 03Exx --entries polish-group-actions vaught-transforms \
        polish-subgroups complexity-classes --with-dependencies

writes `_roadmaps/SetTheory/`, which git ignores: the roadmaps are not kept in
ModernMath. Without `--strict`, `--with-dependencies` adds pages of the same sub-area.
This remains a **partial export**: missing external roadmaps are reported and marked
unresolved in the supplier-contract section. A successful partial check does not claim
global completeness. The reported export of 263 roadmaps on 20 December 2026 used these
local checks only.

For a global dependency export and strict validation, add `--strict`:

    python3 formal/tools/roadmap.py 03Exx --entries polish-group-actions vaught-transforms \
        polish-subgroups complexity-classes --with-dependencies --strict \
        --out _roadmaps-strict --report _roadmaps-strict/validation.json

`--strict --with-dependencies` closes across **all** sub-areas, preserves the MSC2020
hierarchy and writes one top-level directory per needed sub-area. Because a page is
exported in full, the closure includes every target of every required page, not only
the initially cited sections. `--name` changes only the requested sub-area's directory;
additional sub-areas retain their default names. Names must not collide.

`--strict` without `--with-dependencies` keeps the selected export small and fails if
its transitive requirements are not supplied. It still inspects the full reachable
source graph, so leaving a page outside the export cannot hide a cross-area cycle.
Strict validation combines:

- the raw statement and proof dependencies, including self-edges, unknown labels and
  dependencies reached through remarks or other prose;
- one graph of the rendered sections in all directories written by this invocation,
  expanding layer references and detecting cross-area cycles;
- checks that each referenced roadmap, layer and section exists, without treating stale
  sibling output directories as evidence;
- the README order and timeless-wording checks, plus duplicate-name and duplicate-ID
  checks.

In both modes, and whatever the export, the written `*Needs:*` paragraphs are read back
and compared with the source graph: a section must cite every section and supplier
declaration its statement needs, and nothing else. A remark, a conjecture or a table is
not a section, so a section that cites one needs what that prose rests on (its own
`\uses`, followed through further prose); a self-need reached that way is kept and
reported as a cycle. A subsection, or another page as a whole, stands for what it
holds: its layers that have sections, cited one by one, the declarations of its supplied
statements, and what its prose needs. Tau Ceti's tooling reads no dependency from the
bare name of a roadmap, so a bare name is a problem, as is a reference to a layer
without sections or to a later layer of the same roadmap (a gap). A section that cites
the subsection holding it, or its own page, would need itself: nothing is written for
that citation, it takes no part in the build order, and it is reported in both modes, so
that the source can cite what the section needs instead.

The layers are in build order. Subsections are ordered by what their sections need,
keeping the order of the page where it is one and, where no need forbids it, placing a
subsection before the sections that cite its remarks. Subsections that need each other
(while no section needs itself) are divided into layers titled "(part k of n)", in build
order, each remark staying with the next section of its subsection; a subsection
without sections (notation, background, remarks or supplied statements) opens the next
layer under its title in bold, as Tau Ceti reads a layer without sections as unfinished
work. No statement, need or text is dropped by this. Each such decision is printed as a
note and recorded in the report under `advisories`, as is a cycle of sections, which no
division removes.

A page with no section at all asks for no Lean code: Mathlib or Tau Ceti supplies all
its definitions and results, or it has none. No roadmap is written for it. The run prints
it as left out, and the report lists it under `left_out` with its supplied statements,
whose contracts stay under `suppliers`. No dependency is lost by this: a section that
needs such a page, or a part of it, needs the declarations that supply it and what its
prose rests on, and cites those; `--strict` follows the same needs and does not count the
page as an unresolved requirement. Where the text of another roadmap refers to the
page, it links to its page in ModernMath. A selection of such pages only writes
nothing and is no error. A page whose unsupplied definition or result is missing from
the MyST version is not left out, so that `--strict` reports what is missing.

A named external roadmap is a requirement, not evidence that its targets have been
proved. Only a covering `same`, `general` or `definition` link to Mathlib or Tau Ceti,
of a definition or a result, can terminate a source dependency: an example that a
statement uses stays a section of its roadmap whatever its links say, in the closure as
in the written Needs. Its check date must be valid and not in the future;
its declarations must all occur in the pinned inventory; every extraction shard must
agree with the source pin; and no declaration may be private, an axiom, or recorded as
depending on `sorryAx` or on any axiom beyond `propext`, `Classical.choice` and
`Quot.sound`. The axioms must be recorded: a declaration whose inventory has no
`#print axioms` record (`formal/data/mathlib-lean.json`, `formal/data/tauceti-lean.json`)
is not accepted, from Tau Ceti as from Mathlib. The report gives each supplier
declaration's recorded location and axioms.
Partial and related matches do not discharge targets. Invalid covering links remain
explicit strict-validation problems, even when another link for the statement is valid.
The checked date and mathematical match remain reviewed repository metadata: this tool
checks their consistency and does not re-prove the match or compile Lean. A URL, a
roadmap name or the heading `Exact supplier contracts` alone cannot discharge a need.

Exit status **0** means the selected mode's checks passed. Status **1** means validation
failed, including local problems in partial mode or unresolved requirements in strict
mode. Status **2** denotes usage or input/output errors. Draft files remain available
after validation failure. `--report PATH` writes a JSON report with the mode, counts,
required and exported pages, the pages left out, unresolved pages, problems, notes,
the layer `advisories`, and supplier contracts with their pins and declaration evidence.
The report must be a file outside the exported sub-area directories, neither one of them nor
above them, under directories only, so that it cannot overwrite or remove validated
roadmap files; this is checked before anything is written. On Windows, a path of
`--report` or `--out` with a name ending in a dot or a space, which Windows writes
without it, or with a `\\?\` or `\\.\` prefix, is refused. The report is checked again
before it is written, when the exported directories exist, so that a short name such as
`SETTHE~1` or a link that comes to name one of them is refused too; the export then
stands and the report is not written. Its `valid` field is relative to its `mode`.
`--name` must be a letter followed by letters and digits, the form of a Tau Ceti roadmap
id. Tau Ceti's ids are unique over all its roadmaps, those of the sub-areas included, so
a sub-area may not share its name with a roadmap of the export either: that is refused
before anything is written, and reported by the check. With `--tauceti-roadmap DIR`, a
checkout of TauCetiRoadmap, a roadmap name that it already uses (an id, read from
`metadata.toml` as its `roadmap_ids.py` reads it, or a directory name, under
`TauCetiRoadmap/` or `Completed/`) is a problem, and a difference between its Mathlib or
Tau Ceti pin and the pins of `formal/sources.yaml` is noted. The report records the
checkout's HEAD only when `DIR` is itself a git repository.

`Suggested.lean` is not compiled by the tool. A passing dependency check does not certify
mathematical completeness of the recorded dependencies, statement equivalence or Lean
compilation; the human review below remains necessary.

**What this asks of the pages.** Tau Ceti's rules for roadmaps are rules for every
page, those already written included (AGENTS.md, rule 7), and most are rules of
ModernMath already. `python3 latex/tools/roadmap_ready.py` reports what can be
checked mechanically, page by page. On 6 December 2026 it found, in the 183 pages:
80 references missing from `\uses` in the text written for ModernMath and 8 in the
reproduced preprints (each to be decided: a dependency to list, or a pointer to phrase as one); 47
definitions that no result uses (27 and 20); and, all in the reproduced preprints, 24
results stated without their argument and 8 statements that lean on text outside them
("as above", "Under these hypotheses"). The same day the reproduced text was amended
where the rule requires it ("The reproduced preprints", below): of the 24 results, 15
now name their sources in their headers, 6 have proofs set out from the preprints' own
arguments and 3 have short proofs written for the encyclopaedia and marked as added; of
the 8 statements, 5 now state their hypotheses or name the place that fixes their
notation, two of them through new definitions, and 3 had been misread by the tool,
which now reads them as meant. 99 pages now have no finding other than results that
cite their sources. Its check for dependency cycles, added the same day, found 98
proofs that listed their own statement among their dependencies and two groups of
statements that needed each other, on the pages on Cartan pairs and on recursive
classification; the first were removed and the second untangled, and the check now
finds none. The rules:

* every statement is unambiguous, with its hypotheses stated, so that a careful reader
  can tell exactly which definition or theorem is meant;
* no gaps: every statement rests on Mathlib, on Tau Ceti, on earlier statements of
  ModernMath, or on a cited result, and its `\uses` lists all of these; a result that
  ModernMath only cites becomes a target of the roadmap, or comes from a supplier;
* no cycles: no statement depends on itself through the `\uses` of statements and
  proofs, so that the roadmap's layers can be formed;
* a definition comes with its basic theory, not only the lemma that a theorem needs;
* the notions of Mathlib and Tau Ceti are named as they name them, with links;
* conventions are fixed in the introduction of the area, before the statements;
* the text is timeless and definite: it says what holds, without "optional", "later"
  or accounts of how it was revised;
* references give precise locators, as ModernMath already asks.

**The reproduced preprints.** The reproduced parts of the pages met the rule as well: their
reproduced text was amended where the rule required it (decided on 6 December 2026). A
result the preprint stated with its source named in the text named it in its header; an
argument the preprint gave in its text became the proof; a deduction it left to the
reader was written out, beginning "(Added for the encyclopaedia.)"; a statement that
leaned on the text around it stated its hypotheses, named the place that fixed its
notation ("With the notation of Section~\ref{...}"), or used a definition that set out
what the text introduced; a reference that only pointed said so ("compare"); and a
statement that bundled a result with a consequence of later results was split, so that
no statement depended on itself. The paragraph that opened each reproduced part listed
the amendments.
Nothing was added to the mathematics of the preprint beyond such deductions. Since 12
December 2026 no page reproduces a preprint: the theorems of a preprint are stated and
proved, with adapted proofs, on the pages of their topics (AGENTS.md, "Results from
preprints"); the pages that still had reproduced parts were rewritten so that day, and
the sites no longer handle such parts.

**What this asks of the Lean code.** The statement files follow Tau Ceti's rules for
`Suggested.lean`: honest `sorry`, conventions pinned, Mathlib's vocabulary, individual
imports of Tau Ceti modules; and ModernMath's own code, under the Apache License 2.0,
may be reused by Tau Ceti's contributors.

**Proposing a roadmap.** A person reads the exported roadmap in full, checks it
against Tau Ceti's guidance (the section "Writing a roadmap" of TauCetiRoadmap's
README and its CONTRIBUTING.md), and opens a pull request to TauCetiRoadmap that adds
only the roadmap's own directory, says which AI models were used, and is discussed in
the Tau Ceti channel of the Lean Zulip. A roadmap for Tau Ceti does not speak of
Mathlib as a destination: Tau Ceti never sends work to Mathlib, and a roadmap item
is never "to be upstreamed". Once Tau Ceti has built a roadmap's targets, ModernMath
links its statements to them and imports them, as above.

## The workflow

A new GitHub Actions workflow, *Check ModernMath in Lean*, replaces *Read Mathlib
with Lean* (`.github/workflows/formal.yml`) and runs on every push that changes
`formal/`:

1. installs Lean (elan) and gets Mathlib's compiled files (`lake exe cache get`), so
   that only ModernMath's files are compiled;
2. builds `ModernMath` (`lake build`), which fails on any error;
3. runs `lake comparator --paranoid` on every page with a configuration in
   `formal/lean/comparator/`, so that the other checkers bundled with Lean, nanoda among
   them, check the proofs as well as Lean's kernel;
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
download an artifact and commit it. Its size no longer asks for the move: since it keeps
only the last steps of the dependencies (formal/README.md, "What Lean says of the
declarations"), it grows with the number of linked declarations and not with its square.

Run time: with Mathlib's cache, a build of a few hundred Lean files takes minutes;
The comparison and the extra checkers add time in proportion to the proofs checked, which is why
pull requests check only the pages they change.

The site build adds the Lean blocks, the certificate lines and the statuses on both
sites, from the same data: `myst/tools/site_map.py` and `latex/tools/postprocess.py`,
as for the links to Mathlib, so that the pages themselves never change.

Highlighting. The sites already highlight the Mathlib code they show: the LaTeX
site with Pygments (its Lean 4 lexer), the MyST site with mystmd's own highlighter. A later version can use
[SubVerso](https://github.com/leanprover/subverso), the library behind Verso and
the Lean reference manual, to extract Lean's own highlighting with hovers (the type
of every name, and the proof state at every tactic); its JSON output would be
rendered by a small widget on both sites.

## Rules (to be added to AGENTS.md and formal/README.md)

1. **No unchecked claims.** A statement is marked `stated` or `certified` only after a
   person has read its Lean statement against the page, at the pinned commits, and
   recorded the match; the note says how the two differ (generality, conventions,
   universe levels, a missing half).
2. **No added axioms, no `sorry` in a proof file.** The workflow refuses both;
   a result whose proof needs a theorem that is not yet in Lean is `stated`, and the
   missing theorem is stated as its own declaration and listed in the page's file.
3. **The Lean files follow the pages.** When a statement changes, its Lean statement
   is changed in the same pull request, or its link is marked for review; the
   workflow fails when a reviewed statement no longer matches its hash.
4. **Credit.** Code taken or adapted from Mathlib or another library keeps its
   copyright notice and names its source, as `formal/README.md` asks of reproduced
   declarations. AI tools used to write proofs are named in the pull request.
5. **Areas own their Lean files**, as they own their pages; the shared files
   (`lakefile.toml`, the extraction, the workflow) change only in a pull request of
   their own.
6. **Mathlib's standards.** Every Lean file has Mathlib's copyright header and a module
   docstring, and follows Mathlib's naming conventions, style and documentation
   guidelines; the workflow runs Mathlib's linters and Tau Ceti's audits, and warnings are
   errors. What may go to Mathlib lives in
   `ForMathlib/` and depends only on Mathlib.
7. **Mathlib first, then Tau Ceti.** Lean code and links come from Mathlib when it has
   them, otherwise from Tau Ceti; only what neither has is written for ModernMath.
8. **Ready for Tau Ceti.** Pages and statement files are written so that
   `formal/tools/roadmap.py` can turn them into a roadmap with Lean code that meets Tau
   Ceti's guidance; a roadmap is proposed only after a person has read it in full.
9. **The ledger.** `formal/LEDGER.md` sorts every declaration of Lean code that
   ModernMath contains or shows: (1) native to ModernMath, not reviewed by a person;
   (2) native and reviewed by a person, or from Mathlib or Tau Ceti, whose code is
   accepted without review ("Decided"). Reviews are recorded in `formal/reviews.yaml`
   by the reviewers alone, each with the SHA-256 of the code it covers, so a
   declaration that changes goes back to the first group; the build fails when the
   ledger is out of date.

## Steps

1. **Infrastructure** (one pull request): the library skeleton in `formal/lean/`, the
   attribute, the extended extraction (reading Tau Ceti as well as Mathlib), `lake comparator`
   and nanoda in the workflow, certificates and their publication, the statuses in
   `status.py`, the Lean blocks on both sites, the page *How to check a certificate*,
   and the rules above in AGENTS.md and formal/README.md. Pilot: one short page whose notions are all in
   Mathlib, so that the whole path, from statement file to certificate on the site,
   is exercised end to end: the page on the uniform boundedness principle and the
   open mapping theorem (`46-functional-analysis/02-baire-principles`), begun on
   6 December 2026.
2. **The pages up to rule 7**, area by area, from the report of
   `latex/tools/roadmap_ready.py`: decide each missing `\uses` (dependency or pointer),
   and give each definition its basic theory. The findings in the reproduced preprints
   were settled on 6 December 2026 by amending the reproduced text.
3. **Links to Tau Ceti** (Tau Ceti is pinned in `sources.yaml` already): read Tau
   Ceti's declarations against the statements that Mathlib does not formalise and link
   those that match, beginning with descriptive set theory, where Tau Ceti proves
   Silver's theorem, the G₀ dichotomy and the basic theory of Borel reducibility and
   E₀, and with C*-algebras and Banach spaces, which have roadmaps there; then the
   tool `formal/tools/roadmap.py`, and a first roadmap proposed to Tau Ceti from a
   page whose foundations are in Mathlib.
4. **Definitions**, area by area, starting where Mathlib already has the foundations
   (order, general topology, category theory, topological groups, Banach spaces):
   each definition either reuses Mathlib's or is defined, with its agreement theorem
   when Mathlib has an equivalent notion.
5. **Statements** of the results, page by page, in the order of `part.tex` (a page's
   statements may use only definitions that are already in Lean), each reviewed.
6. **Proofs**, starting with the results whose proofs in ModernMath are short and rest
   on Mathlib, then the main results of the pages, then the results taken from
   preprints, whose adapted proofs give complete arguments to follow. The
   draft-formalization workflow (Phat and PaperFormalizerToolkit) suits the results
   of a whole preprint.
7. **Upstreaming**, from the first definitions on, not at the end: when a `ForMathlib`
   file is stable, used and reviewed, a person discusses it on the Lean Zulip and
   proposes it to Mathlib in small pull requests; once merged, the ModernMath
   declaration gives way to Mathlib's (see "Licence and the way to Mathlib").

Some areas will wait for Mathlib: much of the theory of C*-algebras, Polish group
actions and Borel reducibility is not in Mathlib yet, so for these the first goal is
`stated`, with the missing foundations listed as the work to do.

## Decided

Decided on 6 December 2026:

* **Who is named in the headers.** The editor, Martino Lupini, is the copyright holder
  and the author named in the header of every Lean file written for ModernMath; the
  module docstring of each file says that it was written with the assistance of an AI
  model, and names it. Pull requests to Mathlib are opened, and the discussions on the
  Lean Zulip written, by the editor or by a Lean collaborator he names, after reworking
  the code, as Mathlib's rules require.
* **One repository.** The Lean library stays in this repository, in `formal/lean/`, so
  that a statement and its Lean code change in one pull request; its workflow runs only
  when `formal/lean/` changes. A folder ready for Mathlib can be split off later if
  Mathlib's contributors ask for it.
* **Where the certificates are published.** On the branch `formal-data`, written only
  by `.github/workflows/certify.yml` on `main` and protected against rewriting
  (`certificates/<tag>.json`); a release at each move to a newer Mathlib keeps a fixed,
  citable set.
* **The second kernel.** `lake comparator --paranoid` runs the checkers bundled with
  Lean (nanoda, lean4lean and the others) besides Lean's kernel; no checker needs to be
  installed separately.

Decided on 8 December 2026:

* **Tau Ceti's code is accepted without review**, as Mathlib's is. A link to Tau Ceti
  with match `same` or `general` certifies its result, as a link to Mathlib does, and
  Tau Ceti's declarations are in the second group of the ledger, with Mathlib's.
  Reviews in `formal/reviews.yaml` are for ModernMath's own code. The links themselves
  are still read against the statements, and the order "Mathlib first, then Tau Ceti"
  still holds.

## Decisions for the editor

* **How often to move to newer versions** of Mathlib and Tau Ceti (monthly is
  suggested above).
* **Which route for what**: which material people write for Mathlib, and which is
  proposed to Tau Ceti as roadmaps; which pages become the first roadmaps; and who
  writes and files them.
* **Who reviews Lean statements**, and whether a review by a person other than the
  author of the Lean code is required for `certified`.
