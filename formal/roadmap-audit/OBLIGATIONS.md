# Outstanding obligations after the PR #243 audit (21 December 2026)

PR #243 (eulogica/modernmath, branch `formal/roadmap-export`, head
`1aaca98a074680f438f24157144161cfdc81c143`), with the cumulative patch of this audit
applied. Each item says what is open, the evidence for it, and what would close it. None
of these is concealed by the exporter: each is either a validation problem (exit 1 or 2),
a printed note recorded in the report's `advisories`, or recorded here because it lies
outside what the exporter can check.

**Rechecked on 21 December 2026** on `main` at
`8d716f1e9a53c859692bde7f5d6fe592d0780ff4`, after #243 was merged and operator theory
(47Axx, 47Bxx) and general topology (54Axx–54Dxx) were imported. The whole-corpus export
has 45 sub-areas, 274 roadmaps and 3,101 sections. Its written *Needs* still agree with
the source graph: 8,158 dependencies, none omitted, none to a later layer, and no cycle.
Tau Ceti's reader finds the same 7,282 edges as ModernMath's. A1, B2 and the counts in
D1 give the figures of that check. A2, A3 and B1 were unchanged, and the other items were
not rechecked. A1, B1, C1 and C2 have since been closed, and B2 was rechecked on
24 December 2026.

## A. Layer ordering

**A1. Fifteen entries have no section at all (advisory `unbuilt`; closed on 22 December
2026).** Every statement of these entries is either supplied by Mathlib or Tau Ceti, or
prose, so their roadmaps are text only:

| Entry | Layer 1 size (characters) | Tau Ceti `check_sections` |
| --- | ---: | --- |
| 03-mathematical-logic/41-categoricity-dense-linear-orders | under 8000 | accepted |
| 03-mathematical-logic/43-model-theory-algebraically-closed-fields | 9417 | UNSECTIONED |
| 03-mathematical-logic/50-diophantine-sets | 8552 | UNSECTIONED |
| 03-mathematical-logic/53-cardinals | 15756 | UNSECTIONED |
| 03-mathematical-logic/54-cardinal-arithmetic | 14317 | UNSECTIONED |
| 03-mathematical-logic/06-groups-and-actions | under 8000 | accepted |
| 37-dynamical-systems/30-periodic-points | under 8000 | accepted |
| 54-general-topology/08-topological-spaces | 10100 | UNSECTIONED |
| 54-general-topology/09-filter-convergence | under 8000 | accepted |
| 54-general-topology/10-comparison-of-topologies | under 8000 | accepted |
| 54-general-topology/11-continuous-maps | 11408 | UNSECTIONED |
| 54-general-topology/12-subspaces | under 8000 | accepted |
| 54-general-topology/13-products-and-sums | 9021 | UNSECTIONED |
| 54-general-topology/14-quotient-spaces | under 8000 | accepted |
| 54-general-topology/15-open-closed-maps | under 8000 | accepted |

At the audit there were seven; the eight entries of general topology came with its
import: Mathlib supplies all their definitions and results. UNSECTIONED is a warning in
`check_sections.py` by default, and an error with `--strict` and for new READMEs with
`--base`, which is how a submission would be checked. On the whole-corpus export,
`check_sections.py --strict` fails with these seven errors. None of these entries is in
the Polish trial. *To close:* decide whether a roadmap with nothing to formalise is
exported at all (or filed under `Completed/`), or what its sections are. This is a
policy decision for the maintainers; the exporter reports it and does not invent
sections.

*Closed:* the maintainers decided that a roadmap with nothing to formalise is not
exported. The exporter leaves such an entry out, prints it, and lists it in the report
under `left_out` with its supplied statements (LEAN-PLAN.md, "Exporting to Tau Ceti as
roadmaps"). On `main` at `483bc9c` there are 35 of them, 34 supplied in full and one of
prose only (06-groups-and-actions). The whole-corpus export goes from 313 roadmaps to
278, and from 50 sub-areas to 46: 37Cxx, 54Axx, 54Bxx and 54Cxx have nothing to
formalise. Its 3,216 sections, their *Needs* and the 7,790 edges that Tau Ceti's reader
finds are the same as before. `check_sections.py`, which found 11 UNSECTIONED layers,
finds none. The text of four roadmaps referred to entries left out, and now links to
their pages.

**A2. Seven groups of subsections need each other (advisory `divided`).** No section
needs itself (no section cycle anywhere in the corpus), so each group was divided into
layers in build order, titled "(part j of m)":

| Entry | Subsections that need each other |
| --- | --- |
| 22-topological-groups/15-cohomological-length-groupoids | Cohomology; Comparison on the phantom scale |
| 22-topological-groups/16-exactness-amenability-groupoids | Range fibres and an amenable action; Exactness and twists; Extensions and fixed-marginal probabilities |
| 37-dynamical-systems/21-operator-algebras | The state space and the Kirchberg product formula; The residual unital quotient under the UCT |
| 46-functional-analysis/73-relative-lengths-cartan-pairs | Relative lengths of a subalgebra; Outer derivations and exact reference twists |
| 46-functional-analysis/54-dynamical-length-cartan-pairs | The dynamical-length comparison theorem; Exclusion of lower fractions at successor ordinals; Further rigidity and invariance |
| 46-functional-analysis/56-dynamical-spectra-af, split since then into 56 and 88-fractional-dynamical-lengths-af | Known realisations and the spectrum formulas; Residual comparison and the general spectra; Successor fractional realisations; Fractional realisations at limit bases |
| 46-functional-analysis/60-recursive-classification | Preliminary algebras, weighted spectra, and voltage; Reconstruction along the homogeneous filtration; Bounded presentations, rank computations, and Moore groups |

Neither division nor merging changes any statement, need or text. This was checked over
the whole corpus, comparing the statement paragraphs of every layer with the handoff
export after resolving positional ids to labels. Three kinds of difference remain:
- 17 bold titles of merged subsections, in 12 entries (a merged opening group gets no
  title);
- 25 paragraphs whose reference to a merged subsection now names the layer that holds
  its text (confirmed for each of the 8 subsections concerned);
- 2 paragraphs with renumbered references, which the comparison could not attribute and
  which were resolved by hand to the same labels.
*To close (optional):* regroup the subsections in the source entries (LaTeX and MyST) so
that each subsection uses only earlier ones. That is an editorial change to the entries
and is not made here.

**A3. Four entries' layers are not in the order of the subsections (advisory
`reordered`):** 03-mathematical-logic/30-complexity-classes, 31-operator-ranges,
37-dynamical-systems/21-operator-algebras and 46-functional-analysis/60-recursive-classification.
The layers are in build order. A subsection the entry places later is needed earlier.
*To close (optional):* reorder the subsections in the entries.

**A4. Section ids are positional.** Dividing, merging or reordering layers renumbers the
later sections (§k.i). No roadmap in TauCetiRoadmap (checked at
`a47988c64e2efa5c54aed2e25890d6d3f5cb722a`) cites any ModernMath roadmap, so nothing
outside the export breaks now. The exported roadmaps are not kept in ModernMath. *To
close:* once the roadmaps are filed in Tau Ceti and cited, a re-export must keep the ids
of filed roadmaps stable or update their citations. No stable-id mechanism exists yet.

## B. Names

**B1. A sub-area named as one of its entries.** In the whole-corpus export the default
sub-area names `RiemannSurfaces` and `TopologicalFields` equal the names of one of their
entry roadmaps. Tau Ceti's `roadmap_ids.py` rejects this ("both have the id ..."). Its
`gen_goals.py` refuses the tree, because a citation could not tell the two apart. The
exporter now refuses such an export before writing (exit 2), and `check()` reports it.
*To close:* give one of the two a distinct name (`--name` works only for the requested
sub-area), or write a distinct `id` into the sub-area's `metadata.toml`. This is a
naming decision for the maintainers. Until then, a partial export of 12Jxx or 30Fxx,
which the original exporter wrote, is refused unless `--name` renames the sub-area.
*Closed* after the recheck. The table `NAME` of the exporter names the two sub-areas
after what MSC2020 puts under them: 12Jxx is `TopologicalFieldsAndValuations` and 30Fxx
`RiemannSurfaceTheory`, and the entries keep their names. Neither name is used in
TauCetiRoadmap, at `a47988c` or at `c1c913c`, its head on 21 December 2026. Every
sub-area now exports with its default name.

**B2. Names already used in TauCetiRoadmap** (checkout `a47988c`): `BanachAlgebras` (in
the Polish trial, and in the corpus), `LocallyCompactAbelianGroups` (a sub-area name)
and `InfinitaryLogic` (in `Completed/`). `--tauceti-roadmap` reports them as problems
(exit 1).

*Rechecked on 24 December 2026*, on `main` at `0cf881d5` and TauCetiRoadmap at `d31479d`.
The same three names are taken. `UnboundedOperators` is taken too, but all 17 statements of
that entry are supplied, so the exporter leaves it out. The audit's advice was to rename
all three before submission. A new name is the remedy only where the subject is new to Tau
Ceti. Where it is not, a renamed roadmap would propose the same results twice.

- `BanachAlgebras`: the same subject, so not to be renamed. Mathlib supplies eight of the
  ten statements. The other two, on the maximal ideal space and the Gelfand transform, have
  only `partial` links. Their non-unital case is a target of Tau Ceti's own `BanachAlgebras`
  (§3.1). *To close:* link the two statements once Tau Ceti proves them.
  The exporter then leaves the entry out. Until then every export that contains it reports
  the name, the Polish trial with `--with-dependencies --strict` included.
- `LocallyCompactAbelianGroups` is the default name of the sub-area 22Bxx, which exports
  three entries.
  - `PontryaginDuality`: the same subject, so not to be proposed. The dual group is in
    Mathlib, and the duality theorem is a target of Tau Ceti's `VonNeumannAlgebras`
    (§11.12), used by its `LocallyCompactAbelianGroups` (§1.1). None of the six statements
    has a link yet.
  - `CategoriesAbelianGroups`: new in part. Tau Ceti's roadmap does not treat these groups
    as quasi-abelian categories, but its §1.6 (duality of exact sequences) and §2.3
    (injectivity and projectivity) overlap the entry.
  - `CircleGroup`: not compared statement by statement. Nine of its ten statements have
    links to Mathlib, all but one of them `partial`. That an element of infinite order
    generates a dense subgroup (`thm:circle-dense-subgroups`) is a case of Kronecker's
    theorem, a target of Tau Ceti's `LocallyCompactAbelianGroups` (§3.3).

  *To close:* when one of the last two entries is proposed, propose it as a sub-roadmap of
  Tau Ceti's `LocallyCompactAbelianGroups`, or give 22Bxx a name of its own, in the table
  `NAME` or with `--name`. Tau Ceti uses neither entry's name.
- `InfinitaryLogic`: a different subject, so to be renamed. Tau Ceti's completed roadmap of
  that name is on Scott analysis. Its other roadmaps have part of the entry as targets:
  the invariant Borel classes and the embedding of Borel S∞-spaces
  (`CountableStructureSpaces` and its Part II, §4.2), and fragments
  (`InfinitaryModelExistence`, §1.2, which defines them differently from Gao, and which the
  entry's roadmap should cite). No roadmap was found on the topology of a fragment, atomic
  models, the Miller–Suzuki theorem or the characterisation of smooth isomorphism. *To
  close:* give the entry another name. `InvariantBorelClasses`, from its title, is free. The
  exporter takes an entry's name from its file, and has no table for entries as `NAME` is
  for sub-areas.

At the audit `CompactOperators` was one of them. `main` now holds an entry on compact
operators in both functional analysis and operator theory, and the exporter separates two
entries of the same name by their areas. They become `CompactOperatorsFunctionalAnalysis`
and `CompactOperatorsOperatorTheory`, which Tau Ceti does not use. If either entry goes,
the other is named `CompactOperators` again.

## C. Supplier evidence

**C1. Axiom audit for Tau Ceti declarations (closed on 21 December 2026).** The Tau Ceti
inventory, `formal/data/tauceti.json` (this item first called the folder
`formal/inventories/`), recorded no axioms for its declarations, then 62 and now 81, and the
exporter took a missing record for an empty one. They now have a Lean shard,
`formal/data/tauceti-lean.json`, written as `mathlib-lean.json` is: signature (dropped from
both since: formal/README.md, "Credits and licences"), axioms (`#print axioms`) and
dependencies, read with Lean 4.37.0-rc1 at Tau Ceti `860c6c9`, and again
at the new pin `f98bd9c3c` (C2) with the same result, by `formal/lean/Extract.lean` through `formal/tools/lean_data.py input tauceti` and
`output tauceti` ([TAUCETI-PIN.md](TAUCETI-PIN.md)). Lean found all 81. 74 rest on `propext`,
`Classical.choice` and `Quot.sound`, one on `propext` and `Quot.sound`, one on `Quot.sound`
and five on none; none on `sorryAx` or another axiom. The exporter now applies one rule to
Mathlib and Tau Ceti: a covering declaration needs an axiom record, all of whose axioms are
standard (`test_a_declaration_without_an_axiom_audit_is_rejected`,
`test_tau_ceti_declarations_meet_the_axiom_rule_of_mathlib`); so the report gives a list of
axioms, never `null`, for every supplier. The rule found one Mathlib declaration without a
record: the links write `FirstOrder.Language.Ultraproduct.«structure»`, which Lean prints
as `...Ultraproduct.structure`, the key of `mathlib-lean.json`. `lean_data.py` now keys both
shards by the spelling of the links; the Mathlib declarations were read again with Lean
(at `9a422c5`, outside the workflow), and the new `mathlib-lean.json` differs from the old
only in that key and the 23 `uses_linked` lists that name it. All 659 covering links to
Mathlib and 20 to Tau Ceti pass the check, as before. Since 22 December 2026 the workflow
that writes the Mathlib shard writes the Tau Ceti shard too (`extract-tauceti` in
`.github/workflows/formal.yml`), when the links, the pins or `formal/data/tauceti.json`
change. As for Mathlib, its artifact must then be committed; until it is, a new covering
link to Tau Ceti is not accepted as a supplier.

**C2. Pin difference (closed on 21 December 2026).** ModernMath pinned Tau Ceti
`860c6c9a179f1e0b50ebf0c325d8c7ae5242a0f1`. TauCetiRoadmap `a47988c` builds against Tau Ceti
`f98bd9c3c208db35fc8f57a4d28b8c152fb83008` (its `lake-manifest.json`; this item first quoted
it as `f98bd9c208db…`, without the `3c`, which names no commit), and so does the head of its
`main` on 21 December 2026, `c1c913c`. The Mathlib pins agree
(`9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52`), as do the Lean toolchains and all the other
packages. `860c6c9` is an ancestor of `f98bd9c3c`, 1,290 commits earlier. All 81 Tau Ceti
declarations of the inventory were read with Lean at both commits: each exists at
`f98bd9c3c` with the same kind, printed signature and type, and the same proof or body and
axioms; `formal/tools/locate.py` finds the same code for each, and only
`TauCeti.RelationalConfiguration.instMulActionPerm` moves, from line 422 to line 430. The
files of ModernMath's own Lean code that import Tau Ceti compile against `f98bd9c3c`
([TAUCETI-PIN.md](TAUCETI-PIN.md), with the table). On the maintainer's decision ModernMath
now pins Tau Ceti `f98bd9c3c` (`formal/sources.yaml`, `formal/lean/lakefile.toml`).
`locate.py` and the Tau Ceti Lean data were run again at it: the inventory changes only in
its commit and the lines of `instMulActionPerm`, `tauceti-lean.json` only in its commit. The
link of `def:logic-action`, which names `instMulActionPerm`, was read again against the
definition and its check date updated; the ledger and `formal/lean/formalization.yaml` were
rewritten. With equal pins `--tauceti-roadmap` prints no pin note. *Not done:* ModernMath's
whole Lean library (`formal/lean`) was not built and `lake comparator` was not run at the
new pin here. `.github/workflows/certify.yml` does both (`lake build ModernMath`, then
`lake comparator`) on a pull request or a push to `main` that changes `formal/lean/`, as
this change does.

**C3. Matches are reviewed metadata.** A `same`, `general` or `definition` link is checked
for consistency: a covering match, a valid past date, every declaration present in the
pinned inventory, agreeing shard pins, and no private, axiom or `sorryAx` declaration.
Nothing checks that the Lean declaration states the ModernMath statement. Statement
equivalence remains a human review.

**C4. A roadmap is no supplier.** A roadmap that builds a statement is a requirement, not
evidence that it is proved. No verified "roadmap supplier" schema was adopted: no
reproducible evidence exists for one (a roadmap name, URL or completion claim is not
evidence), and only a Lean declaration in a pinned inventory can be.

**C5. Covering links of examples.** Three examples have `definition` links to Mathlib:
`ex:first-order-structures`, `ex:cardinality-sentences` and `ex:axioms-for-relations`
(`formal/links/03-mathematical-logic.yaml`). Only definitions and results can be
supplied, so the first two, which statements use, stay sections of their roadmaps
(REPORT D13); the third is a worked example. The note of `ex:first-order-structures`
says that the orders and groups of the example are not part of its link. *To close
(optional):* decide whether these links should read `partial`. That is a review of
the links, not of the exporter.

## D. Lean compilation

**D1. Few files suggest statements.** Of the 274 `Suggested.lean` files of the corpus,
2 state declarations. `BairePrinciples` has one definition and 13 theorems;
`BorelReducibility` has one definition and one theorem, and imports
`TauCeti.SetTheory.Descriptive.BorelReducibility`. The other 272 import only Mathlib and
say that the entry has no Lean statements yet. Every theorem is a `sorry`-form. An
exported signature file is not a formalisation.

**D2. Compilation.** Four files were compiled with `lake env lean`: the 2 above and the
stubs of PolishGroupActions and DynamicalLengthCartanPairs. The toolchain was Lean
4.37.0-rc1 with Mathlib `9a422c5` and Tau Ceti `860c6c9`, ModernMath's pins at the time, not
Tau Ceti `f98bd9c3c`, its pin since (C2). All four exit 0 with no errors. The only warnings are
"declaration uses `sorry`": 13 in `BairePrinciples`, one per theorem, and 1 in
`BorelReducibility`. The stubs give none. Compiling shows that the signatures elaborate.
It says nothing about whether they state the ModernMath results, and nothing is proved.
The logs are in `logs/lean/`.

**D3. Not compiled.** The other `Suggested.lean` files and the ModernMath Lean library
(`formal/lean/ModernMath`). The exporter never compiles Lean.
