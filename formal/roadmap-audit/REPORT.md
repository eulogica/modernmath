# Referee report: strict global roadmap validation for ModernMath PR #243

21 December 2026. PR #243 of eulogica/modernmath, branch `formal/roadmap-export`, head
`1aaca98a074680f438f24157144161cfdc81c143`. Subject: `formal/tools/roadmap.py`, with the
handoff patch of `modernmath-pr243-strict-global-validation.zip` (SHA-256
`ed686466c041893318c9b5191afda5201eab6fb0664739d1017ec794c204f9f1`).

## Summary

The handoff patch does what its earlier audit said, as far as that audit measured. Every
count of the Polish trial and of the whole-corpus baseline replays exactly
(`RECONCILIATION.md`). Those counts are not enough, though, because they are taken from
the source graph and not from what the exporter writes.

Reading the written `*Needs:*` paragraphs back independently found defects:
- The emitted Needs silently drop 76 source dependencies in 15 entries. Each is a
  dependency reached through a remark or a table (D1).
- They contain 205 edges that no source dependency supports (D1).
- They contain 16 references to a later layer of the same roadmap, which Tau Ceti counts
  as gaps (D4).
- 26 layers have no sections, and 7 of those are long enough for Tau Ceti's
  `check_sections.py` to flag them (D5).

Running TauCetiRoadmap's own tooling found two more classes of name clash: names already
used in Tau Ceti, and in the whole corpus a sub-area named as one of its own roadmaps
(D9). Neither the handoff nor its audit had seen them.

An independent review of the repair (section 6) found six more defects, D13–D18; it ran
its own scripts. Two matter in practice:
- Two examples that statements use have covering Mathlib links. They were sections of
  their roadmaps, but the closures took them as leaves, and four paragraphs of running
  text in three READMEs cited them as Mathlib declarations. One link, by its own note,
  covers only part of its example (D13). The handoff behaves the same way.
- On Windows a report path could still land on an output: `OUT\SETTHE~1\README.md`
  overwrote the exported sub-area README with the JSON report. This was reproduced on the
  handoff (D17).

All of these are repaired in the cumulative patch, each with a regression test that fails
before the repair. After the repair:
- the written Needs of all 3,100 sections agree exactly with the source graph (8,122
  expected dependencies, 0 omitted, 0 unsupported);
- no layer cites a later one;
- Tau Ceti's reader and ModernMath's parser find the same edges (7,360 in the corpus,
  2,275 in the Polish export);
- every statement text is preserved.

Seven entries, which have no section to formalise, and the name clashes remain. Both need
decisions by the maintainers, and both are reported by the exporter and listed in
`OBLIGATIONS.md`.

The audit committed, pushed and posted nothing. Afterwards, on the user's instruction,
the change was pushed to PR #243 as two commits. `a01f1c6` is the handoff patch
unchanged, and `0f6a8ec` holds the repairs and tests. Their files are identical to
`final-files/` (README, "After the audit").

## 1. Established findings

These were verified directly. The evidence is under `reports/` and `logs/`.

1. **Inputs.** The archive's SHA-256 and all 239 `MANIFEST.json` entries match, as does
   the patch's SHA-256. The PR head was unchanged throughout. The patch applies to it
   without conflict.

2. **Replay.** The four Polish trials and the strict global graph replay exactly on the
   handoff and on the repaired version:
   - partial: 13/1/229/15 direct, exit 0;
   - strict-13: 13/1/229/58, exit 1;
   - strict-4: 4/1/75/67, exit 1;
   - strict-global: 71/13/1,069/0, exit 0;
   - graph: 1,132 nodes, 2,400 edges, 56 supplier labels, 0 problems.

   The whole-corpus baseline also replays exactly on the handoff: 263 roadmaps, 40
   sub-areas, 3,100 sections, 3,708 nodes, 8,128 edges, 574 supplier labels, 0 problems
   and 13 notes. The strict failures are what they claim to be: their 113 and 91 problems
   are unresolved requirements. The repaired version differs from that baseline in two
   counts, 8,134 edges and 572 supplier labels. Both come from D13: the two used examples
   with covering links are now sections in the closure too, so it follows their 6
   dependencies instead of stopping at them.

3. **Exit statuses and drafts.**
   - 0 means the selected mode's checks passed.
   - 1 means a validation failure; the drafts are written and kept.
   - 2 means a usage or input/output error, raised before anything is written.

   This holds on the handoff and on the repaired version; the test classes
   `PolishTrialAndStatuses` and `ReportAndNames` cover it. A report destination that
   could overwrite or remove an output is refused with exit 2 before any export directory
   is touched (D6 and D17 below close the gaps). One case is refused only after the
   export: a short name or a link that names an exported directory only once that
   directory exists. Then the export stands and no report is written.

4. **Raw graph validation.** The handoff detects the following, each with a test:
   - cross-area cycles, including a cycle through an area not yet exported;
   - self-dependencies, unknown labels and alias cycles;
   - a missing external section or layer, and duplicate roadmap names or section ids;
   - wrapped and repeated Needs paragraphs.

   Stale exports are not evidence. A strict global run was made into an output
   directory, then the 4-entry strict trial into the same directory, with the 12 other
   sub-area directories left over. It still exits 1 with the same 67 unresolved entries
   and 91 problems as a clean run (`logs/stale-siblings/`). On the corpus no section
   needs itself, directly or through prose. All 7 cycles of the corpus are between
   subsections, not sections.

5. **Supplier contracts.** In the handoff, a library supplier needs:
   - a covering match (`same`, `general` or `definition`) and a valid check date;
   - every declaration present in the pinned inventory, with agreeing shard pins;
   - no private, axiom or `sorryAx` declaration;
   - well-formed metadata.

   `partial` and `related` links never discharge a target. These are checks of
   repository metadata against declaration inventories: they are neither a Lean build
   nor a check that a declaration states the ModernMath result.

6. **No verified roadmap-supplier schema exists.** A roadmap is a requirement, not a
   proof. TauCetiRoadmap records no machine-checkable evidence that a roadmap's targets
   are proved, so none was implemented (`OBLIGATIONS.md` C4).

7. **Partial-output compatibility with the original exporter** (1aaca98, without the
   handoff). The partial trial writes the same 13 roadmaps and the same 229 sections,
   with the same numbering. Its `Suggested.lean` and `metadata.toml` are byte-identical.
   The READMEs differ in three ways:
   - the handoff's pin statement in the supplier-contract section (13 READMEs);
   - four self-links that now read "this roadmap" (D11);
   - three *Needs* of OperatorRanges. Each cited "OperatorImageTopology Layer 4", the
     layer of a remark; it now cites the sections the remark rests on (D1).

8. **Tau Ceti tooling** (TauCetiRoadmap `a47988c`, its own scripts, in detached
   worktrees):
   - `check_roadmap_topics.py` accepts every export.
   - `roadmap_ids.py` rejects the Polish export (CompactOperators and BanachAlgebras are
     existing ids) and the corpus (also LocallyCompactAbelianGroups, InfinitaryLogic,
     RiemannSurfaces and TopologicalFields).
   - After renaming those in the copy only, the repaired Polish export passes
     `check_sections.py` with 0 errors and 0 warnings. It also passes with `--strict`,
     and with `--strict --base HEAD`, which treats all 84 READMEs as new.
   - The repaired corpus passes with 4 UNSECTIONED warnings, which come from entries
     with no section (A1).
   - `gen_goals.py`'s reader finds exactly the edges ModernMath's parser finds, with no
     cycle.
   - Tau Ceti's reader takes **no** dependency from a bare roadmap name: checked with a
     fixture, "ZzBareBeta." gives no edge and no warning.
   - Tau Ceti's `check_sections.py` does not report a reference to a later layer.

9. **Lean.** Four `Suggested.lean` files compile with `lake env lean` (Lean 4.37.0-rc1,
   Mathlib `9a422c5`, Tau Ceti `860c6c9`): exit 0, no errors. The only warnings are 14
   "declaration uses `sorry`". Only 2 of the corpus's 263 files state anything. The
   other 261 are stubs (`OBLIGATIONS.md` D1, D2). These files are signatures with
   `sorry`, not formalisations.

## 2. Defects found and repaired

Each repair has a regression test in `latex/tools/tests/test_roadmap_strict.py`, which
now holds 82 tests: the handoff's 48 and 34 new ones. The handoff runs unchanged with the
final test file (`logs/tests/failing-first-handoff.log`). Its own 48 tests pass, and all
34 new tests fail: 28 by assertion (31 records, counting subtests) and 6 with an error,
because the function they test does not exist there.

The 9 tests for D13–D18 were also run on the repair as it stood before the independent
review, and all 9 fail there (`logs/tests/failing-first-review.log`, 11 records). All
pass after the repair. "Latent" means that the corpus has no instance today.

**D1. Needs lost, and Needs invented, through prose (important).** A section that cites a
remark, a table or a conjecture needs what that prose rests on. The handoff wrote the
remark's layer ("Layer k") instead, or nothing:
- 76 source dependencies were omitted in 15 entries: UnitRegular 28, OperatorRanges 8,
  Semigroup 8, OperatorAlgebras 8, ReducibilityMap 6, and others.
- 205 "Layer k" edges were written that no source dependency supports. Tau Ceti reads a
  layer reference as every section of the layer.

*Repair.* `Library.terminals` sees through prose, transitively, and keeps a section that
prose leads back to, so that a cycle stays visible. `Writer.layer`, `Writer.summary` and
`check()` use it.

A new `coverage_problems()` reads every written *Needs* back. It compares them with
`expected_needs()` in both modes, and reports an omitted section, an extra section or a
missing supplier declaration.

*Tests.*
- `test_a_remark_of_the_same_layer_passes_on_its_needs`
- `…_passes_on_a_need_of_another_sub_area`
- `test_a_chain_of_remarks_and_a_supplied_statement_are_seen_through`
- `test_a_remark_leading_back_to_its_section_keeps_the_cycle_visible`
- `test_needs_lost_through_prose_are_detected_in_what_is_written`, which reproduces the
  handoff's behaviour by patching `terminals`
- `test_a_reference_that_the_statement_does_not_need_is_detected`

*Effect.* The corpus has 0 omissions and 0 coverage problems. Of the edges, 205 are
removed and 73 added, all classified, none unexplained
(`reports/compare/corpus-handoff-vs-repaired.json`).

**D2. A whole roadmap beside a section collapsed to the section (latent).** "Beta
Layer 1, §1.1, Layer 2" and a reference to a whole entry could emit an incomplete *Needs*.

*Repair.* A whole roadmap, or a subsection, is written as its layers that have sections,
each named. The independent review showed that this was not yet all it holds: D14 and
D15 complete it.

*Tests.* `test_a_whole_roadmap_is_written_as_its_layers_even_beside_a_section`,
`test_a_divided_subsection_is_cited_as_all_of_its_layers`.

**D3. A bare roadmap name (latent).** Tau Ceti reads no dependency from it.

*Repair.* `check()` reports it in both modes, and the writer never emits one.

*Test.* `test_a_bare_roadmap_name_is_reported`.

**D4. References to a later layer (important).** In 7 entries some subsections need each
other: entries 15, 16, 21, 54, 56, 60 and 73. The handoff kept them in entry order, and
16 *Needs* cited a later layer. These are gaps in Tau Ceti's sense, and Tau Ceti's
tooling does not catch them.

*Repair.* `Plan.order` orders subsections by Tarjan components and Kahn's algorithm on
the needs of their sections. It keeps the entry's order where it can. `Plan.divide`
splits mutually dependent subsections into layers "(part j of m)" in build order, with
each remark kept next to its section. A cycle of sections, which division cannot remove,
is reported (`unsplittable`). `check()` reports a reference to a later layer in both
modes.

*Tests.*
- `test_subsections_that_need_each_other_are_divided_in_build_order`
- `test_a_cycle_of_sections_cannot_be_divided_and_is_reported`
- `test_a_need_of_a_later_layer_is_a_gap`

*Effect.* 0 forward references. All 7 groups were divisible.

**D5. Layers without sections (important).** The handoff wrote a subsection with no
target (notation, background, remarks or supplied statements only) as a layer of its
own. Tau Ceti reads such a layer as unfinished work, and flags it UNSECTIONED above 8,000
characters. A *Needs* citing it was accepted. There were 26 such layers; 7 were
UNSECTIONED, 2 of them in the Polish export.

*Repair.* `Plan.merge` opens the next layer with that text under its title in bold, or
closes the last layer. `check()` rejects "Name Layer k" when layer k has no sections.

*Tests.* `test_a_layer_without_sections_satisfies_no_need`,
`test_a_subsection_without_sections_opens_the_next_layer`.

*Effect.* 7 layers without sections remain, all in the 7 entries that have no section
at all (A1). UNSECTIONED drops from 7 to 4 in the corpus and from 2 to 0 in the Polish
export.

**D6. Report destinations (important).** The handoff's pre-check allowed:
- a report below a regular file. The handoff replaced the existing export directory,
  deleting what it held, and only then failed to write the report.
- a report at or above `--out`;
- an `--out` that is a file.

*Repair.* All are refused with exit 2 before anything is written.

*Tests.* `test_a_report_under_a_regular_file_is_refused_before_exporting`,
`test_a_report_at_or_above_the_output_directory_is_refused`.

The report is now written with LF line endings on every platform, and records the layer
advisories and each supplier declaration's evidence: file, line, and axioms or `null`.

*Test.* `test_the_report_records_advisories_and_declaration_evidence`.

**D7. Supplier contracts (repaired).** The handoff accepted a check date in the future
and declarations that depend on axioms beyond `propext`, `Classical.choice` and
`Quot.sound`.

*Tests.* `test_a_check_date_in_the_future_is_rejected`,
`test_nonstandard_axioms_are_rejected`.

The Tau Ceti inventory records no axioms, so for its 62 declarations the axiom check
cannot be made (`OBLIGATIONS.md` C1).

**D8. Names Tau Ceti cannot use (repaired).**
- `--name` accepted `Set_Theory`, which is not a Tau Ceti id. It is now refused (exit 2).
- New `--tauceti-roadmap DIR` reports a name that a TauCetiRoadmap checkout already uses
  (exit 1), and notes pin differences.

*Tests.* `test_a_name_that_is_no_tau_ceti_id_is_refused`,
`test_a_name_taken_in_tau_ceti_is_a_problem`.

**D9. A sub-area named as one of its roadmaps (important, found with Tau Ceti's
tooling).** The handoff compared sub-area names with each other and entry names with each
other, but never a sub-area with an entry. `check()` skipped sub-area READMEs entirely.
In the corpus the default names RiemannSurfaces and TopologicalFields each name both a
sub-area and one of its roadmaps. Tau Ceti's `roadmap_ids.py` rejects this, and
`gen_goals.py` refuses the tree.

*Repair.* `run()` refuses such an export (exit 2), and `check()` reports it.

*Tests.* `test_a_sub_area_named_as_one_of_its_roadmaps_is_refused`,
`test_a_sub_area_and_a_roadmap_of_the_same_name_are_reported`.

*Effect.* The corpus now has 2 problems where the handoff had 0, which is the correct
outcome.

**D10. Partial closure (latent).** `--with-dependencies` missed the owner of a cited
subsection, entry or table label.

*Test.* `test_partial_closure_follows_a_subsection_reference_in_the_same_sub_area`.

**D11. A link to the entry itself rendered as "Layer 1" (repaired).** The link pointed to
whatever happened to be the first layer. It now reads "this roadmap"; this occurs in 55
paragraphs of 52 READMEs.

*Test.* `test_a_link_to_the_entry_itself_is_not_its_first_layer`.

**D12. Tests on Windows (repaired).** Two handoff tests read files without an encoding
and failed under cp1252. They now read UTF-8, and pass with `PYTHONUTF8` set or unset.

The independent review (section 6) found D13–D18 in the repair. Each was reproduced
here, by the reviewer's script and by a new test, before it was fixed.

**D13. A used example with a covering link was both a section and a declaration
(important; in the corpus).** Two examples have covering Mathlib links and are used by
statements:
- `ex:first-order-structures` (FirstOrderStructures §1.1, match `definition`). Its note
  says that the orders and groups of the example are not part of the link.
- `ex:cardinality-sentences` (FirstOrderFormulas §1.5, match `definition`).

`Plan` made them sections, since only definitions and results become supplied
statements. The strict and partial closures, `Writer.locate` and the supplier list
treated them as supplied. In the handoff, and in this repair before the review, four
paragraphs of running text cited them as declarations, for instance "Sets, graphs,
ordered sets, groups (Mathlib `FirstOrder.Language.emptyStructure`)". These are the
summaries of FirstOrderStructures and FirstOrderFormulas, and a worked example in each of
FirstOrderFormulas and UltraproductsCompactness. No *Needs* paragraph cited them, because
only supplied statements and worked examples use them. The first section to use one would
have cited a Mathlib declaration for a section of the export.

*Repair.* `Library.supplied` returns contracts only for definitions and results, and every
caller reads it. The four paragraphs now cite §1.1 or "FirstOrderStructures §1.1".

*Effect.* Corpus supplier labels 574 → 572, source edges 8,128 → 8,134: the closure
follows the two examples' own 1 + 5 dependencies. The Polish trial is unchanged.

*Test.* `test_an_example_with_a_covering_link_stays_a_section_everywhere`.

**D14. A whole roadmap lost its supplied statements (latent).** A *Needs* citing another
roadmap as a whole named only its layers with sections. A roadmap whose statements are
all supplied therefore gave an empty need. The supplier-contract section then carried a
bare "the roadmap as a whole" row, the bare reference D3 removes. `expected_needs()`
made the same omission, so the check was silent.

*Repair.* A subsection, or a roadmap as a whole, stands for what it holds (`held()`): its
layers with sections, the declarations of its supplied statements, and what its prose
needs. `Writer.need`, `expected_needs()`, the closure graph and `Plan.order` all read this
same rule. A roadmap of which nothing is cited is not recorded as built on.

*Test.* `test_a_whole_roadmap_of_supplied_statements_is_cited_by_their_declarations`.

**D15. A cited subsection lost what its remarks need (latent).** Prose was seen through
only when cited directly. Citing a subsection that holds only a remark, which is merged
into another layer, wrote nothing at all, and the remark's own dependency disappeared.
The bookkeeping still recorded the roadmap, so there was a bare row and an "unresolved"
warning. The same repair as D14 fixes it; the closure graph now follows the prose of a
cited subsection or roadmap too.

*Test.* `test_a_cited_subsection_passes_on_what_its_remarks_need`.

**D16. A section citing the subsection that holds it (latent).** The planner expanded the
citation into all of the subsection's sections. Two sections that both cited it waited
on each other, so division gave up ("unsplittable") and left a later-layer reference,
although a valid order exists. Meanwhile the Writer wrote nothing for the citation, the
check expected nothing, and only the strict closure saw a cycle.

*Repair.* Such a citation, or a citation of the section's own roadmap, means the section
needs itself. It is now reported in both modes ("cite what it needs instead"). It writes
nothing and takes no part in the build order.

*Tests.* `test_a_section_citing_its_own_subsection_is_reported_and_divides_nothing`,
`test_a_section_citing_its_own_roadmap_is_reported`.

**D17. Report paths that Windows renames or aliases (important on Windows).** The
pre-check compared resolved paths, but four kinds of path got past it:
- Windows writes `SetTheory.` and `SetTheory ` as `SetTheory`;
- a `\\?\` path is not normalised;
- an 8.3 short name (`SETTHE~1`) names an exported directory only once it exists;
- so does a link.

With a fresh `--out`, `--report OUT\SetTheory.\README.md` overwrote the sub-area README
with the JSON report and exited 0 (the reviewer's run). So did `OUT\SETTHE~1\README.md`,
on the repair and on the handoff alike (`logs/review/shortname-report.log`).

*Repair.*
- On Windows, a name of `--report` or `--out` that ends in a dot or a space, and a
  device or verbatim prefix, are refused before anything is written.
- The report is checked again just before it is written, when the exported directories
  exist. A short name or a link is then refused: the export stands and the report is not
  written (exit 2).

*Tests.* `test_a_report_path_that_windows_would_rename_is_refused` (Windows only) and
`test_a_report_that_resolves_into_the_export_once_written_is_refused`. The second uses a
junction on Windows and a symbolic link elsewhere.

**D18. Reading a TauCetiRoadmap checkout (latent).** Tau Ceti's `roadmap_ids.py` reads the
top-level `id` with `tomllib`, but `tauceti_ids()` used a regular expression. It missed a
TOML literal string (`id = 'GroupTheory'`) and matched an `id` inside a table. Its HEAD
also came from any enclosing repository when the checkout's `.git` was not a repository
(git looks upwards past an empty `.git`), and without git the run failed with exit 2.

*Repair.* The id is read with `tomllib`, as `roadmap_ids.py` does: the top-level key, and
only a well-formed one. The HEAD is recorded only when the checkout is the top level of
its repository, and is `null` without git.

*Tests.* `TauCetiCheckout` (2 tests).

## 3. Layer-ordering advisories (brief, item 5)

**The 7 notes of the Polish strict global trial.** Two report a reordering, in entries 30
and 31. The layers are in build order where the entry's subsection order is not; nothing
depends on a later layer. The other five concern subsection cycles in entries 15, 16, 54
and 73. Each is a **grouping** cycle: subsections need each other, but no section needs
itself. Section cycles: none.

**The repair.** Each grouping cycle is divided into layers in build order, which removes
the gap. No mathematics changes: over the whole corpus the statement paragraphs agree
with the handoff once positional ids are resolved to labels. The only differences are 17
bold titles of merged subsections, and 25 references that now name the layer holding the
merged subsection's text, each checked (`reports/compare/text-preserved-*.json`).

**What is preserved.** Labels, headings and provenance are unchanged, and every
dependency is still written. Section ids (§k.i) are positional and renumber after a
divided layer. No TauCetiRoadmap file cites a ModernMath roadmap today, so no external
reference breaks. Before the roadmaps are filed, though, a re-export policy that keeps
filed ids stable is needed (`OBLIGATIONS.md` A4).

**What is not done.** Regrouping the subsections in the source entries is an editorial
change to the entries, for their authors. It would remove the "(part j of m)" titles
(A2, A3).

## 4. Provisional conclusions

- *Prose transparency* follows the source graph: a section needs what the prose it cites
  rests on. An alternative convention would cite the remark's layer, as the handoff did.
  That over-approximates by every section of the layer and can still omit what the
  remark rests on in other layers. The repaired choice is the one that makes written
  *Needs* equal to the source graph. Tau Ceti's maintainers may prefer another. The same
  convention applies to the prose held by a cited subsection or roadmap (D15). Worked
  examples are left out of what a subsection holds, since nothing can cite them: an
  example that is cited is a section.
- *A section citing the subsection that holds it, or its own roadmap, is reported, not
  interpreted* (D16). The alternative was to read it as the earlier parts of a divided
  subsection. No dependency in the corpus cites a subsection, an entry or a table: all
  10,803 statement and proof dependencies cite statements. The stricter choice costs
  nothing today.
- *Only definitions and results are supplied* (D13), as `Plan` already decided. The
  alternative, treating a used example with a covering link as supplied, would hide what
  the link leaves out of the example (`OBLIGATIONS.md` C5).
- *Build order is not unique.* `Plan.order` and `Plan.divide` choose one, as close to the
  entry's order as the needs allow (lowest first index among ready components). Another
  valid order could be chosen; the tests fix the behaviour, not a uniqueness claim.
- *Compatibility with Tau Ceti* is established against one TauCetiRoadmap revision
  (`a47988c`) and its scripts, not against future rules.
- *The four compiled `Suggested.lean` files* elaborate against ModernMath's Tau Ceti pin
  `860c6c9`. TauCetiRoadmap builds against `f98bd9c`, which was not checked.

## 5. Checks not performed

- No commit, push, PR change, comment or publication.
- Tau Ceti `f98bd9c` was neither fetched nor built. The Tau Ceti inventory was not
  re-extracted at that pin.
- The other 259 `Suggested.lean` files of the corpus were not compiled, nor was the
  ModernMath Lean library (`formal/lean/ModernMath`).
- Whether a Lean declaration states the ModernMath result (statement equivalence) was
  not examined for any supplier link.
- No axiom extraction for Tau Ceti declarations.
- No regrouping of entries in LaTeX or MyST.
- Only Windows 11 with Python 3.12 was used, not Linux or macOS. Line endings and
  encodings were checked explicitly (D6, D12). On other systems the link variant of the
  D17 test runs but was not run here.
- No linter (pyflakes, flake8) was run: none is installed here, and the repository's
  checks include none.
- No run against `main` at `194e32a`. The PR head merges into it without conflict, but
  its content differs.

## 6. Independent review of this patch

A separate reviewing agent, working read-only on the repository, reviewed the change to
`formal/tools/roadmap.py` from the handoff to the repair. It wrote its own fixtures,
reproduction scripts and fuzzers (`review/scripts/`) and reported six findings. Each was
checked here:

| Finding | Reproduced | Outcome |
| --- | --- | --- |
| A used example with a covering link: written as a declaration, expected as a section | yes; 2 used examples in the corpus, 4 paragraphs affected | D13, repaired |
| A whole roadmap drops its supplied declarations; bare "as a whole" row | yes | D14, repaired |
| A subsection without sections, cited, drops what its remark needs | yes | D15, repaired |
| A section citing its own subsection makes division give up | yes | D16, repaired; the citation is now reported |
| Report paths with a trailing dot or space, or `\\?\`, get past the check | yes; also with an 8.3 short name, on the handoff too | D17, repaired |
| `tauceti_ids`: no git, an enclosing repository's HEAD, TOML literal ids | yes | D18, repaired |

It also noted something that is not a defect. Because of D9, a partial export of 12Jxx
or 30Fxx is refused unless `--name` renames the sub-area, which is the intended outcome
(`OBLIGATIONS.md` B1).

The reviewer's scripts were rerun on the final code (`logs/review/`):
- `e1`–`e8` all give the repaired behaviour. The path scripts were run on clean
  directories, because the reviewer's earlier output was still in them.
- `fuzz1`: 3,000 random single-entry plans. No later-layer reference, no "unsplittable"
  on an acyclic input, no layer without sections next to one with, and every item kept:
  0 bad.
- `fuzz2`: 1,500 random two-roadmap plans, written and checked with their coverage,
  run once acyclic and once cyclic. No problem on acyclic input, and on cyclic input
  only cycles and later-layer references: 0 bad in each mode.
- `fuzz3`: 2,000 two-roadmap plans with subsection and whole-roadmap citations, written,
  checked and compared with the source graph. No problem of any kind; it had found D14
  and D15 before the repair.
- `fuzz4` measures against its own graph, which reads a section's citation of its own
  subsection as all of the subsection's sections. That is the reading D16 replaces, so
  its gap counts no longer apply. `tools/fuzz_own_subsection.py` checks the same 4,000
  random entries against the final rule. All 3,316 acyclic ones have no later-layer
  reference, no "unsplittable" and no coverage problem other than the self-need reports,
  and every citation of the subsection holding a section is reported: 0 bad.

The reviewer confirmed, by its own experiments, the planner's Tarjan and Kahn ordering on
random fixtures, `Library.terminals` (it terminates on cycles and keeps a self-need
visible), division of a subsection cited from another roadmap, the self-link, `check()`'s
new problems, and the case-insensitive report-path comparison. On the real data, a
partial export of all 40 sub-areas gave 0 problems, and strict exports from 03Exx and 46Lxx
gave 0 problems. Those experiments ran before the D13–D18 fixes. The
final-code evidence is in sections 1 and 2 and in `RECONCILIATION.md`.
