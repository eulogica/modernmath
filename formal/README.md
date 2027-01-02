# Formalisations

ModernMath points to formal proofs of its statements in public libraries of
formalised mathematics, above all [Mathlib](https://github.com/leanprover-community/mathlib4)
for the Lean proof assistant. It does not copy their code onto the pages: it links
to it, at the commit pinned in `sources.yaml`, and keeps no copy of it, nor of any of
their files. This folder holds the links and what is read from the libraries for them
(where each declaration is, the axioms it rests on, its dependencies), which the tools
use to point to the code and to draw the proof trees. The site shows them:

* below each linked statement, in the folded box of its links, a line **Lean** names
  the declarations, says how they relate to the statement, and links to their
  documentation and to their source at the pinned commit (file and lines). Only
  ModernMath's own code (`lean/ModernMath`) is shown in full, in a folded block
  *Lean code in ModernMath*;
* the statement's tag page has a section *Formalisation* with the same links, the
  axioms its proof rests on, and the other formalised statements its formal proof
  depends on;
* in the proof trees (on the tag pages and the interactive one) and in the
  dependency graph, formalised statements have a green outline, dashed when only
  part of the statement is formalised;
* the page *Formalisation* of the LaTeX site lists every link, area by area. When
  the Lean data are present, it also draws how the formalisations depend on each
  other, and it credits the sources.

## Files

| Path | What it is |
|---|---|
| `sources.yaml` | the libraries (Mathlib, Tau Ceti, PaperFormalizerToolkit) and lists used, each pinned to a commit, with its licence; and ModernMath's own library (`modernmath`), read from this repository |
| `links/<area>.yaml` | for statements of the pages of an area, the declarations that formalise them, checked by hand |
| `data/<source>.json` | where the linked declarations of Mathlib (`mathlib.json`) and Tau Ceti (`tauceti.json`) are at the pinned commit: file, module and lines, for the links to their source; their kind; Mathlib's `@[wikidata]` and `@[stacks]` tags; and the pages of Mathlib's lists of theorems that name them (`tools/locate.py`). No code, docstring or file notice: those stay in the library |
| `data/<source>-lean.json` | what Lean itself says about them (`mathlib-lean.json`, `tauceti-lean.json`): kind, axioms, dependencies (`lean/Extract.lean`; "What Lean says of the declarations" below) |
| `vendor/1000-plus/` | the [1000+ theorems](https://1000-plus.github.io) data (public domain), compacted to one JSON file |
| `tools/` | `formal.py` (read by the site tools), `locate.py`, `check.py`, `suggest.py`, `lean_data.py`, `certify.py`, `ledger.py`, `formalization_yaml.py`, `roadmap.py` (writes the pages as roadmaps for Tau Ceti: LEAN-PLAN.md, "Exporting to Tau Ceti as roadmaps") |
| `roadmap-audit/` | the audit of `tools/roadmap.py` of 21 December 2026: its report, the reconciliation of its figures, the obligations it leaves to the maintainers, and the findings of the agent that reviewed its repair |
| `lean/` | a Lake project that depends on Mathlib at the pinned commit: the extraction script, and ModernMath's own Lean library (`lean/ModernMath`: definitions, statement files and proof files, with `lean/comparator/`), under the Apache License 2.0 (`lean/LICENSE`), and its self-report, `lean/formalization.yaml` ("The self-report") |
| `LEDGER.md`, `ledger.json` | the ledger of ModernMath's Lean code by provenance and human review (`tools/ledger.py`) |
| `reviews.yaml` | the human reviews of Lean code native to ModernMath, recorded by the reviewers |
| `upstream.yaml` | the way of ModernMath's own Lean code to Mathlib or Tau Ceti: the stages it has reached ("The way upstream") |

## A link

```yaml
thm:jacobson-density:            # the statement's LaTeX label
  - decl: jacobson_density       # one declaration, or a list of them
    source: mathlib              # optional; mathlib by default (a key of sources.yaml)
    match: same                  # how the declaration relates to the statement
    note: >-                     # what the reader needs to compare the two
      For a semisimple left R-module M, ... which is Definition~\ref{def:dense-action}.
    checked: 2026-11-29          # when someone read the declaration against the statement
```

`match` is one of the following:

* `same`: the declaration states this result, up to notation and the usual
  translation of definitions;
* `general`: the declaration proves a more general result, which gives this one
  at once (say how in the note);
* `partial`: the declaration proves part of the result, or a special case (say which);
* `definition`: the declaration defines this notion (say where conventions differ);
* `statement`: the result is stated in Lean, but the proof is not finished;
* `related`: a declaration on the same subject that does not formalise the statement.

Only links from Mathlib and Tau Ceti count towards coverage. For these libraries,
`same`, `general` and `definition` count as formalised and `partial` as partly formalised.
Only `same` and `general` can certify a result through a link. The area table excludes
examples and remarks. Its Linked column includes links from every library.

The rules are those of the encyclopaedia (AGENTS.md, "Rules for content"):

* **Read before linking.** Add a link only after reading the declaration in the
  library's source at the pinned commit: its hypotheses (including the `variable`
  lines in force), its conclusion and its conventions, against the statement.
  A matching name or a list entry is a lead, not a reason.
* **Say how they differ.** The note says what a reader must know to compare the
  two: generality, a missing half, a different but equivalent definition, universe
  restrictions. In a note, `Theorem~\ref{label}` becomes a link; the rest is shown as
  plain text, so write formulas in Unicode (`2⁻ᴺ`, not `2^{-N}`).
* **Recheck a changed claim.** When a hypothesis, conclusion, part, or definition
  changes in the prose, compare the revised claim with the pinned declarations
  and any native Lean statements again. For each affected part, identify what
  follows and under which assumptions. A special case warrants `partial`. For
  `general`, give the specialisation. Update affected links and notes. Report a
  gap in native coverage to the editor before merging. An unchanged tag and
  unchanged Lean code do not establish correspondence to new prose.
* **No new mathematics or attributions.** Links never change the pages. They only
  point from them.

## Finding external Lean proofs

Start with [Mathlib and Tau Ceti](#mathlib-first-then-tau-ceti). Keep the
existing precedence for [other libraries](#other-libraries). If coverage
is incomplete, search for the missing assertion. An additional proof of a
covered result is worth suggesting when it clarifies a different foundation,
hypothesis, or proof method. Explain that difference in the proposal.

### Where to look

* [Palomar](https://palomar-registry.org/about) records checks of named
  statements at fixed revisions. Cite the ID **and version** and identify
  the target in the comparator configuration. Read its formal statement
  and the proof in the corresponding solution. Its automated comparison
  with the submitted prose leaves the comparison with ModernMath to us.
* [Hexagon](https://hexagonmath.org/about) can lead to an ancillary file
  or a separate repository. Follow the link from a specific version of the
  work. Hexagon does not check the Lean files. A verification log alone
  cannot establish what a declaration says.
* Search specialist libraries, public blueprint repositories, and completed
  results in [Prove2Me's Formalpedia](https://prove2.me/). Follow each lead
  to the actual statement and proof. Give a fixed public reference where
  available. Keep untraceable leads out of the formal links.

### What to compare

1. Read the ModernMath statement and its definitions. Record the tag and,
   where needed, the part, direction, or equation covered. Check domains,
   quantifiers, parameters, universes, definitions, hypotheses, and conclusion.
   Identify any change in the underlying theory or interpretation.
2. Record the project, revision, module, fully qualified name, and source
   location of the proof. When a challenge and a solution give the same
   name to different declarations, identify **both** files and their roles.
   Check the link after locating it. If the locator chooses an ambiguous or
   incorrect target, report it and withhold that link until resolved.
3. Distinguish a statement read in the source, a proof checked by an external
   service, and a check reproduced here. Give the corresponding evidence.
   Record the toolchain, dependency revisions, and actual axiom report where
   available. Identify assumptions supplied as parameters as well as axioms.
   Mark missing evidence as unknown. A command asking Lean for axioms does
   not establish its output.
4. Use the [existing match vocabulary](#a-link). Explain which declarations
   cover which parts, and name separately a declaration that supplies a boundary
   case, such as the empty set. For dual statements give both names and check the
   direction of each inequality. Where it matters to the reader, say how the
   witness constructed or the axioms used differ from the proof on the page. A
   list of partial matches requires an explicit argument
   before it can support the whole result. A result using our theorem as a
   prerequisite provides no proof of that theorem.
5. Recheck the comparison when either the mathematics or the code changes.
   A new registry version needs its own inspection. Preserve the reference
   to the version actually checked.

### What to record now

Use the existing link format for registered libraries. For an unregistered
project, put the evidence in the issue or pull request and follow
[Other libraries](#other-libraries) before adding links. A registry or
repository of papers can refer to many independent projects, each with its
own revision. Do not use the service name as a library key. Keep external
URLs out of the mathematical body of a page.

An external record alone changes no result flag, formal coverage count, or
roadmap dependency. Keep publication evidence separate from formal evidence.
The same proof reached via a paper, a registry, and its repository is one
proof.

## Adding links

1. Find candidates. `python3 tools/suggest.py <mathlib checkout>` lists statements
   without links whose names match pages of Mathlib's lists of theorems.
   Mathlib's own `@[wikidata ...]` and `@[stacks ...]` attributes are further
   leads, as are its documentation search and the
   [1000+ theorems](https://1000-plus.github.io) list.
2. Read the declaration against the statement, and write the link in
   `links/<area>.yaml`, the file of the area of the statement's page.
3. Run `python3 tools/locate.py <mathlib checkout>` (the checkout at the commit in
   `sources.yaml`; the comment at the top of `locate.py` says how to get it) and
   `python3 tools/check.py`. Commit `links/` and `data/`.
4. A push that changes `links/` runs the workflow *Read Mathlib with Lean*
   (`.github/workflows/formal.yml`), which reads the linked Tau Ceti declarations as well.
   Download its artifact `mathlib-lean` and commit `data/mathlib-lean.json`; for links to
   Tau Ceti, download `tauceti-lean` and commit `data/tauceti-lean.json`. When `main` or
   another branch has changed these files too, join them as the next section says.

## What Lean says of the declarations

`data/mathlib-lean.json` and `data/tauceti-lean.json` have a record of three lines for each
linked declaration, in the order of their names: its kind and the axioms it rests on;
`uses_linked`, the other linked declarations that it depends on; and `uses`, the first 80
named declarations that it refers to directly. `tools/lean_data.py` writes them, and
`tools/check.py` fails when they are in another form.

`uses_linked` keeps only the last steps: if *a* depends on *b* and *b* on *c*, the record of
*a* names *b* and not *c*. The whole list of *a* is what is reached by following the steps
(`reached` in `tools/formal.py`), and the sites show the whole lists. Until December 2026 the
file had the whole lists themselves, which grow with the square of the number of links: for
12,223 declarations, 155 names in a list on average, where the last steps are about 5.

**Merging the links.** Branches add records at the end of the same files of `links/`. Keeping
the lines of both sides can lose a field where they meet, such as a `checked` date, and the
file still parses. After solving such a conflict, before the commit of the merge, compare the
records themselves:

    python3 formal/tools/links_union.py --ours HEAD --theirs MERGE_HEAD

It names each field that the merge lost or changed, each label or key given twice, and what
both sides changed in different ways, which an editor decides.

**Joining and cutting.** Do not edit these files by hand, and do not trust git to join them
line by line: when each side has links that the other has not, the declarations of one side
lack their dependencies on those of the other. During a merge, settle `links/` first, and then
write the files from both sides, without Lean:

    python3 formal/tools/lean_data.py join mathlib HEAD MERGE_HEAD
    python3 formal/tools/lean_data.py join tauceti HEAD MERGE_HEAD

Each argument is a revision of git or a file, such as an artifact of the workflow, in the
present form or the older one. The result has the declarations linked in this checkout and no
others, so for branches stacked on each other one run of Lean on the last branch is enough:
`join mathlib <its artifact>`, in each branch below, cuts the data to the links of that branch,
as Lean would read them there. When no copy has all the linked declarations, `join` says that
its result is not yet exact: it has what follows from the steps of both sides, but not a
dependency between declarations of two sides that passes through no linked declaration. The
workflow, which the push of the merge starts, then gives the exact data.
`python3 formal/tools/lean_data.py compare mathlib <old> [<new>]` lists the differences between
two copies, whatever their forms, and compares the whole lists.

## The ledger

`LEDGER.md` lists every declaration of Lean code that ModernMath contains or links to, in
two groups: (1) native to ModernMath and not reviewed by a person; (2) native to
ModernMath and reviewed by a person, or imported from Mathlib, whose maintainers review
its code before it is merged, or from Tau Ceti, whose code ModernMath accepts without
review, as it accepts Mathlib's (see "Mathlib first, then Tau Ceti" below). It covers
the Mathlib and Tau Ceti declarations linked in `links/` and every declaration of
`lean/ModernMath`. `tools/ledger.py` writes it (and `ledger.json`, the same data for
tools); the build fails when it is out of date, so a change to the Lean code or to the
links is committed with the ledger rewritten.

A review is recorded in `reviews.yaml` by the person who made it, and by nobody else:
an AI tool never adds or changes a record. Reading a theorem means reading its statement
against the statement of ModernMath that it formalises (its proof is checked by
machine); reading a definition means reading all of it. The record holds the SHA-256 of
the declaration's code when it was read, which
`python3 formal/tools/ledger.py --hash DECL --file FILE` prints with the rest of the
record. When the code changes, the declaration goes back to the first group until
it is read again. Keep each previous record and add new ones at the end, with dates in order. The last record
for the same source, file and declaration supersedes all earlier records, including an
earlier approval. Where an earlier record has a later date, none counts until the
register is corrected.

For native code, the reviewer fills in their name, a calendar date in YYYY-MM-DD
format and, only after a full independent review, `decision: approved`,
`scope: full` and `independent: true`. The template starts pending. A person
other than the preparer compares the statement and its effective definitions.
An author of the Lean code is not independent: the approval of a person whom the
`Authors:` line of the module names, or that of a local file it imports, does not
count, also with initials in place of the first names.
The editor must verify identity and independence in the review history. The
program can check the recorded fields but cannot authenticate a person's judgement.

Keep the printed `sha256` and `context_sha256`. The latter covers the full
module, the local files that it imports, directly or not, the Lake files and the
toolchain. For statements it also covers the tag, its row of `native-coverage.json`
and both source pages; for definitions, both editions of the pages that they serve.
This conservative check reopens a review after a wording or formatting edit, and
after a change of the pins. A new file of definitions that the module does not
import leaves it as it is. List other pages whose definitions enter the comparison in
`also_read` as entry paths without extensions. Both editions of those pages
enter the context hash too. Editing a separate proof file calls
for proof checks and leaves an unchanged statement context intact.

In `native-coverage.json` map each permanent tag to its entry and label. Give
every target a description of the assertions it represents and list the gaps,
including translations still to justify. An empty list is a proposal for
review. `tools/check.py` refuses a row that disagrees with the tags, the statement
file or the pages. Missing rows, open gaps and partial native links prevent
a certificate from counting for the whole result. A separate qualifying
Mathlib or Tau Ceti link keeps its own standing.

## What readers see of the Lean code

Every declaration of Lean code that the sites show carries a flag for where it comes
from: **Mathlib** or **Tau Ceti**, imported (whose code ModernMath accepts as it is), or
**ModernMath**, native (`formal.PROVENANCE`). ModernMath's own code carries two more
flags: its review by a person, from `reviews.yaml` through the ledger (*not reviewed by a
person*, *reviewed by NAME, DATE*, or *no current full approval*), and its way upstream,
from `upstream.yaml` (*candidate for a Tau Ceti roadmap*, *being revised for Mathlib*,
*proposed to Mathlib*, …). The build reads both files again, so a flag changes as soon as
a review or a stage is recorded. The page *Formalisation* of the LaTeX site lists
ModernMath's own declarations with these flags, and explains them.

A link to ModernMath's own code (`source: modernmath`, its declaration's name, and the
statement it formalises) is written like any other; its code is read from `lean/` as it
is. Such a link shows the code but does not count the statement as formalised: native
results count through their certificates and reviewed statements (LEAN-PLAN.md).

### Certificates

`.github/workflows/certify.yml` checks ModernMath's own Lean proofs at every change to
`lean/` on `main` and publishes a certificate for each result whose Lean statements pass,
as `certificates/<tag>.json` on the branch `formal-data` (LEAN-PLAN.md, "What a certificate
is"). The build of the site fetches the files named `<tag>.json` into `_certificates/` (not
committed); `tools/verify_certificates.py` checks the signed provenance of each with the
strict policy of `recheck.yml` (certify.yml on `main`, GitHub-hosted, at the commit the
certificate names, over exactly its bytes and under the name `<tag>.json`, issued from a
commit in the history of the build) and writes `_certificates.verification.json` beside the
folder; then `tools/formal.py` (`read_certificates`) reads them against the repository as it
is. Each property below is decided on its own, and none implies another:

* a file is **left out** when it is not a valid certificate for the tag of its name (with
  an accepted, sandboxed comparison in every step and checker), when its tag and label do
  not name each other in `latex/tags`, or when another file claims the same label;
* a certificate is **authenticated** when the verification manifest records its exact
  bytes as verified; this says who issued it, not that the proof is correct;
* it is **stale** when a Lean file it read has changed since it was issued (the SHA-256 in
  `sources`), a local definition file has been added, or the complete Lake lock, Lean toolchain, direct pins
  of Mathlib and Tau Ceti, or the Mathlib commit of `sources.yaml` have changed;
* it is **consistent** when, not being stale, its tag, label, declarations, statements,
  coverage and comparator configuration reconcile with the repository
  (`certificate_checks.reconcile`);
* it is **reviewed** when every Lean statement it certifies has a current review in
  `reviews.yaml`, which may be recorded after the certificate was issued; this is never read
  off the certificate, and no tool writes a review;
* it is **current** when it is authenticated, not stale and consistent, and it **counts**
  when it covers all targets, the page mapping has no gaps and the independent
  review is current. The result is then eligible for *certified*
  (`latex/tools/status.py`).

Under each statement with a current certificate, both sites add a line *Certificate*. The
tag page has a section *Certificate* with the certified Lean statements, the checks, the
provenance verified at the build (or why it was not), the commits, and how to check it
again, and the page *Formalisation* lists every certificate with its provenance, coverage,
review and state. The atlas gives a current certificate partial credit until all criteria
for full coverage hold. To see the certificates in a local build, put them in
`_certificates/` and authenticate them (with `gh` logged in):

    mkdir -p _certificates && git fetch origin formal-data && \
      git archive FETCH_HEAD certificates | tar -x -C _certificates --strip-components=1 \
        --wildcards 'certificates/[0-9A-Z][0-9A-Z][0-9A-Z][0-9A-Z].json'
    python3 formal/tools/verify_certificates.py _certificates

Without the second command no certificate is authenticated, so none counts.

`.github/workflows/recheck.yml`, *Check a certificate again*, checks one certificate again
from scratch, for a reader who runs it from a fork of ModernMath with the tag of the
statement: it requires the requested tag to agree with the signed certificate, verifies
main-branch GitHub-hosted provenance at the recorded commit, checks the tag/label,
declaration texts and hashes, coverage, comparator configuration, source files and
dependency pins, and reruns the sandboxed paranoid comparator. New certificates record
the full Lake dependency manifest; legacy ones cannot establish the historical transitive
resolution. Optional formal-data commit and SHA-256 inputs fix the historical file and its bytes. Its summary
reports kernel acceptance separately from the certificate's human-review metadata. A
failed run only uploads diagnostic evidence; no review record is written. Changing the
issuer changes the trust root. PR tests exercise validation and recheck tag 9300.

### The self-report

`lean/formalization.yaml` reports on ModernMath's Lean library in the format
[formalization.yaml](https://github.com/mathlib-initiative/formalization.yaml) (version
v0.4) of the Mathlib Initiative: what it formalises, how its code was produced, how
faithfully it follows the pages and how it has been reviewed. The fields above its marker
line are written by hand: the project, its automation, its fidelity, its review and its
acknowledgements. Everything below the marker is written by `tools/formalization_yaml.py`
from the repository: the pages formalised, one for each configuration in
`lean/comparator/`, with their MSC2020 codes and the arXiv categories of their areas; the
sorries of the proof and definition files, the axioms that `lake comparator` permits and the
main results, the theorems it checks; every definition and statement of ModernMath that the
library states, with its Lean declaration and whether it is proved; and the libraries that
`lean/lakefile.toml` requires, at their pinned commits. Run it after changing the Lean
library or its comparator configurations, and commit the result: the build runs it with
`--check`, which fails when the file is out of date, when the hand-written part lacks a
field that the format requires, or when it says that the code is unchecked although
`reviews.yaml` records a review of ModernMath's own code. An area that gains Lean code needs
its arXiv category in `ARXIV` in the script.

## The checks of the Lean code

ModernMath's own Lean code is held to the standards that Mathlib and Tau Ceti enforce on
theirs, so that it can be proposed to either. The job `lean-library` of
`.github/workflows/certify.yml` runs the checks at every change to `lean/`, and no
certificate is issued for a library that fails them. To run them on your own machine, in a
checkout of ModernMath with [Lean](https://lean-lang.org/install/) installed:

    cd formal/lean && lake exe cache get
    lake cache get --package=TauCeti --service=TauCetiProject-TauCeti-trusted --mappings-only
    bash scripts/check.sh

The first command downloads Mathlib's compiled files, and the second the index of Tau
Ceti's, from which Lake then takes those that it needs. `lean/scripts/check.sh` makes these
checks, and reports all that fail:

1. **The build**, with Mathlib's standard set of linters and every warning an error, as in
   Tau Ceti (`lean/lakefile.toml`). A proof with `sorry` does not build. The statement files
   are a library of their own, `ModernMathStatements`, where `sorry` gives no warning. A file
   has at most 1250 lines, Tau Ceti's limit for a new file.
2. **The audit**, `lean/scripts/Audit.lean`, reads the compiled library: every file has
   Mathlib's copyright header and opts into the module system; the definition and proof files
   can be imported together, declare no name twice, and rest on no axiom beyond `propext`,
   `Classical.choice` and `Quot.sound`; in the statement files only a theorem may rest on
   `sorry`, never a definition.
3. **Mathlib's environment linters** (`runLinter`, from Batteries), on every file: missing
   docstrings of definitions, simp lemmas that cannot apply, unused arguments, and the rest
   of the default set.
4. **Mathlib's text linters** (`lint-style`): Windows line endings, Unicode characters outside
   Mathlib's list, a space before a semicolon, and the names of the files.

`tools/check.py` adds the rules that can be read from the source (`tools/lean_guards.py`), and
so also runs in the build of the site: no `set_option`, no `nolint`, no metaprogramming except
a `local macro`, no import of a whole library, and no import of a proof file by a statement
file or the reverse. These too are Tau Ceti's rules, but for the last two, which are those of
LEAN-PLAN.md. An exception is a change of these files, in a pull request that the editor
approves, not a line in a Lean file. For the environment linters it is a line of
`lean/scripts/nolints.json`, as in Mathlib. The list is empty.

For tag 9300, `IsGenericallyErgodic.not_isSmooth` works on a nonempty Baire space with
any measurable structure. The comparator checks `not_isSmooth_of_isGenericallyErgodic`,
the specialisation to a nonempty Polish space. Both predicates use `borel X` explicitly,
so the statement tests invariant Borel sets and excludes Borel reductions.

Tau Ceti has further checks that need its own repository or its reviewers: the limits on the
size of a pull request, and the review by AI models of what a statement says. Whether a Lean
statement says what its page says is for a person to judge ("The ledger").

## Native proofs with agents

One ModernMath statement can have several assertions. A successful comparison
covers the Lean theorems that were compared. A person must still decide which
assertions those theorems establish.

### Agree on the target

1. Start from the permanent tag, source label, and revision of the page.
   Read both versions and the relevant definitions. List every assertion,
   including converses, sharpness, and claims that a hypothesis is necessary.
   Identify each assertion by a brief description as well as its number.
2. Check the pinned Mathlib and Tau Ceti libraries first. Reuse an existing
   theorem, specifying any specialisation. Record what still needs a proof.
3. For native work, map each assertion to a Lean declaration or mark it open.
   Explain any change of representation and identify the equivalence needed
   to recover the result on the page. Include ambient variables, typeclass
   assumptions, and the local definitions and imports the statement uses.
4. Fix the target and allowed imports before delegating a proof. Give the
   agent the statement, the relevant definitions, a proof sketch, and the
   permitted files. Changes of meaning or new assumptions require a separate
   proposal. Never repair both sides of a comparison to make a proof pass.

### Produce and check the proof

* Use an isolated checkout with the project's pinned toolchain. For a proof
  task, change only the assigned proof code and its local auxiliary lemmas.
  Keep the statements, shared definitions, dependency pins, comparator inputs,
  checks, reviews, and publication credentials outside the agent's control.
  An integrator checks the diff and registers completed targets separately.
* Use interactive Lean feedback for development. For a paper-scale project,
  [PaperFormalizer](https://github.com/Jiyuan-Tan/PaperFormalizer) can help
  identify dependencies and audit the translation. Review proposed corrections
  before proceeding. Discharge deferred results and account for every hypothesis
  when transferring a proof. Rebuild in ModernMath at its own pins.
* Keep the accepted sources in `lean/ModernMath/`. Use `Defs/` for shared
  definitions, `Statements/` for the reference statements, and `Proofs/` for
  completed proofs. Keep reusable Mathlib candidates in `ForMathlib/`.
  Theorems in `Statements/` may use `sorry` as a placeholder. Definitions and
  completed proofs may not. Keep experimental work and logs private.
* Follow [the library checks](#the-checks-of-the-lean-code). Run the sandboxed
  comparator in paranoid mode on the affected configuration. Reconcile the
  target list with the assertions on the page. Report missing clauses even
  when all selected targets pass. Leave signing and publication to the existing
  workflow on `main`.

### Review the translation

Have a person independent of the statement's preparation compare the target
with the page before approving full native coverage. For a definition, read
its entire body. For a theorem, inspect the elaborated statement, its context,
and the definitions it depends on. Check each direction of any translation.
A formal proof of a weaker conclusion or a special case remains partial.

Only the human reviewer records a review. If coverage is partial, document the
gap in the proposal and keep full approval pending. Repeat this comparison
when the mathematics, the statement, or a relevant definition changes.
A proof-only revision requires fresh proof checks. Update the ledger and
self-report, including the tools and models actually used.

In the pull request, report the tag, source revision, clauses covered, open
clauses, Lean declarations, changes to assumptions, checks run, and outstanding
review. Distinguish the proof of the theorem from any claim that the formal
proof follows the same argument as the text.

## The way upstream

ModernMath's own Lean code is written to be proposed, after revision, to Mathlib or to
Tau Ceti (LEAN-PLAN.md, "Licence and the way to Mathlib" and "Exporting to Tau Ceti as
roadmaps"). Where a declaration is meant to go follows from its folder: the files of
`lean/ModernMath/ForMathlib/` go to Mathlib, and the `Defs`, `Statements` and `Proofs`
files of the pages go to Tau Ceti, as the Lean code of a roadmap. Every declaration
starts as a *candidate*; `upstream.yaml` records the later stages, for a declaration or
for a whole file:

```yaml
upstream:
  - file: ModernMath/ForMathlib/Analysis/Normed/Operator/Complemented.lean
    decl: ModernMath.IsComplementedSubspace   # optional: without it, the whole file
    stage: proposed                           # revising, proposed or accepted
    link: https://github.com/leanprover-community/mathlib4/pull/00000
    date: 2027-01-15                          # optional, as are target and note
```

`proposed` and `accepted` need the link of the pull request or the roadmap. Once the code
is accepted, ModernMath imports it from there and drops its own copy. An AI tool may add
or change a record only in a pull request that the editor approves. `tools/check.py`
checks the records, and `LEDGER.md` shows the stage of every declaration.

## Moving to a newer Mathlib

Change the commit (and the Lean version, from Mathlib's `lean-toolchain`) in
`sources.yaml` and in `lean/lakefile.toml` and `lean/lean-toolchain`, then run
`lake update` in `lean/` and commit the new `lean/lake-manifest.json`: the workflows build
the commits that it names, and `tools/check.py` fails when these files disagree. Run
`tools/locate.py` and the workflow again. Then read again every link whose
declaration has changed or moved, and update its `checked` date.

## Mathlib first, then Tau Ceti

A statement is linked, and ModernMath's Lean code imports what it needs, **from
Mathlib when Mathlib has it, and otherwise from [Tau Ceti](https://github.com/TauCetiProject/TauCeti)**,
a library downstream of Mathlib written by AI contributors under human-directed
roadmaps (`sources.yaml`, key `tauceti`, under the Apache License 2.0). Only what
neither library has is written for ModernMath. When Mathlib later gains something
that was taken from Tau Ceti, the link and the imports move to Mathlib, as Tau Ceti
itself defers to Mathlib. A link to Tau Ceti is written and checked like a link to
Mathlib, with `source: tauceti`, and counts like one: ModernMath accepts Tau Ceti's code
and its checks without review, as it accepts Mathlib's, so a link to Tau Ceti with match
`same` or `general` certifies its result (LEAN-PLAN.md, "Decided"). Its place is read from
a checkout of Tau Ceti at the commit pinned in `sources.yaml`:

    git clone --filter=blob:none https://github.com/TauCetiProject/TauCeti t
    git -C t checkout <commit in formal/sources.yaml>
    python3 formal/tools/locate.py t tauceti

Both sites then link to its documentation and to its source at that commit, as for
Mathlib.
What Lean says about the linked declarations (kind, axioms, dependencies:
`data/tauceti-lean.json`) is read as for Mathlib, by `lean/Extract.lean`, in a job of its own
of the same workflow (`extract-tauceti` in `.github/workflows/formal.yml`). Tau Ceti's root
module imports nothing, so the job builds and imports the modules that `data/tauceti.json`
gives for the linked declarations: run `tools/locate.py` first, or it stops. It downloads
their compiled files, which Tau Ceti publishes for its dated snapshots, such as the commit
pinned here; for another commit, Lake compiles them. To do the same on your own machine,
in the Lake project `lean/`, which requires Tau Ceti and Mathlib at the pinned commits:

    python3 formal/tools/lean_data.py input tauceti   # lean/decls.txt, lean/ExtractTauCeti.lean
    cd formal/lean && lake exe cache get
    lake cache get --package=TauCeti --service=TauCetiProject-TauCeti-trusted --mappings-only
    lake build $(sed -n 's/^import \(TauCeti\..*\)/\1/p' ExtractTauCeti.lean)
    lake env lean ExtractTauCeti.lean                 # lean/out.json
    cd ../.. && python3 formal/tools/lean_data.py output tauceti

Commit the new file whenever the links to Tau Ceti or its pin change: the roadmap exporter
accepts a declaration of Tau Ceti, like one of Mathlib, as a supplier only when its axioms
are recorded and are among `propext`, `Classical.choice` and `Quot.sound`.
The Lean library imports Tau Ceti at that commit, with Mathlib at the commit of Tau
Ceti's `lake-manifest.json`, so that both are compiled against the same Mathlib
(`lean/lakefile.toml`; LEAN-PLAN.md, "Importing Mathlib and Tau Ceti"). LEAN-PLAN.md also
says how ModernMath's pages are written so that they can be proposed to Tau Ceti as
roadmaps.

## Other libraries

Another Lean library, for instance the formalisation project behind a blueprint,
is added to `sources.yaml` with `kind: lean`, its repository, commit, licence and
the patterns of its documentation and source links. Its links name it in
`source:`, and `tools/locate.py <checkout> <source>` reads where its declarations are.
The Lean extraction reads Mathlib and Tau Ceti only, for now. As for these, nothing of the
library is copied into ModernMath; say its licence in `sources.yaml` all the same. Give the
library a line in `PROVENANCE` in `tools/formal.py`, the words of its flag on the sites. Its
links do not count as formalised, and certify no result, unless `COUNTING_SOURCES` there
names it, which only the editor decides.

[PaperFormalizerToolkit](https://github.com/eulogica/PaperFormalizerToolkit)
(`source: paperformalizer`) is such a library. It comes third: link to it only when neither
Mathlib nor Tau Ceti has the statement. Some of its proofs assume published theorems, as
axioms or as hypotheses, so before linking read what its report of axioms
(`modernmath/formal/axioms/REPORT.md` in that repository) says of the declaration, and name
in the note every axiom beyond Lean's three and every theorem that is a hypothesis.
Check for the exact declaration name in the saved output and compare the reported
revision with the source pin. An omitted declaration has unknown axiom status unless
separate output is available. A command in a source file alone gives no output.
At bb588eeb the report records 96140d9a. Its output names 16 of the 56 declarations
linked at introduction. A separate run of `#print axioms` at bb588eeb on 31 December 2026
found only Lean's three standard axioms for all 56. These links supply no roadmap entries
and certify no results.

Read locations from a checkout at the commit pinned in `sources.yaml`:

    git clone https://github.com/eulogica/PaperFormalizerToolkit p
    git -C p checkout <commit in formal/sources.yaml>
    python3 formal/tools/locate.py p paperformalizer

## Credits and licences

ModernMath copies no code of Mathlib, Tau Ceti or any other Lean library, nor any of
their files (Mathlib's lists of theorems included): the sites link to each declaration's
documentation and to its source file at the pinned commit, where its copyright notice and
authors are, and `data/` holds only where the declarations are and what Lean says of them
(their axioms and dependencies). `tools/check.py`, run by the build, fails if code, a
docstring, a signature or a file notice of another library comes back into `data/`, or if
`vendor/mathlib/` does. Mathlib and Tau Ceti are distributed under the Apache License 2.0
(`sources.yaml`). The 1000+ theorems data are in the public domain
(`vendor/1000-plus/LICENSE`).

ModernMath's own Lean code, in `lean/`, is released under the same licence, the
Apache License 2.0 (`lean/LICENSE`, a copy of Mathlib's), and is written to
Mathlib's standards so that it can be proposed to Mathlib: each file starts with
Mathlib's copyright header ("Copyright (c) YEAR AUTHORS. All rights reserved. /
Released under Apache 2.0 license as described in the file LICENSE. / Authors:
..."), and follows Mathlib's naming conventions, style and documentation
guidelines. LEAN-PLAN.md describes the library and the way to Mathlib.

## Roadmap export validation

`python3 formal/tools/roadmap.py --list` lists the sub-areas available for export.
The default mode supports partial exports and reports dependencies outside their scope.
Use `--strict --with-dependencies` to export the transitive page closure across sub-areas
and validate it globally. Use `--strict` alone to keep an explicitly selected subset and
fail on requirements that the subset does not supply. Full usage, supplier trust rules
and exit statuses are in [LEAN-PLAN.md](../LEAN-PLAN.md#exporting-to-tau-ceti-as-roadmaps).

Strict mode checks the raw source graph as well as a single graph over the written
roadmap directories, and detects cross-area cycles. In both modes the written `*Needs:*`
paragraphs are compared with the source graph, so that a dependency that rendering
would omit, including one reached through a remark, is a problem. It accepts a library
supplier only when its covering link agrees with the pinned declaration inventories, which
must record the axioms of each declaration (Mathlib's and Tau Ceti's alike); an
external roadmap reference remains a required target, not a proved supplier. This is
metadata and dependency validation, not a Lean build.

Exit status is 0 for success in the selected mode, 1 for validation problems, and 2 for
usage or input/output errors. `--report PATH` saves the validation evidence as JSON;
written drafts remain available when validation returns 1. Regression tests are in
`latex/tools/tests/test_roadmap.py` and `test_roadmap_strict.py` and run with the normal
`python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'` suite.

The exporter was audited on 21 December 2026 ([roadmap-audit/](roadmap-audit/README.md)).
The decisions that the audit leaves to the maintainers are in
[roadmap-audit/OBLIGATIONS.md](roadmap-audit/OBLIGATIONS.md). They include the names that
Tau Ceti already uses. A page with nothing left to formalise is left out of the export,
and the report lists it under `left_out`.
