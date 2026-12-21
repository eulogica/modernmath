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
not rechecked. B1 has since been closed.

## A. Layer ordering

**A1. Fifteen entries have no section at all (advisory `unbuilt`).** Every statement of
these entries is either supplied by Mathlib or Tau Ceti, or prose, so their roadmaps are
text only:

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
| 46-functional-analysis/56-dynamical-spectra-af | Known realisations and the spectrum formulas; Residual comparison and the general spectra; Successor fractional realisations; Fractional realisations at limit bases |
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
(exit 1). *To close:* rename them before submission.

At the audit `CompactOperators` was one of them. `main` now holds an entry on compact
operators in both functional analysis and operator theory, and the exporter separates two
entries of the same name by their areas. They become `CompactOperatorsFunctionalAnalysis`
and `CompactOperatorsOperatorTheory`, which Tau Ceti does not use. If either entry goes,
the other is named `CompactOperators` again.

## C. Supplier evidence

**C1. No axiom audit for Tau Ceti declarations.** `formal/inventories/tauceti.json` (62
declarations) records no axioms. The report gives `axioms: null` for each Tau Ceti
declaration. The Mathlib inventory (`mathlib-lean.json`) records only `propext`,
`Classical.choice` and `Quot.sound`, and the exporter now rejects any other axiom.
*To close:* extract `#print axioms` for the Tau Ceti declarations at the pin and record
them in the inventory.

**C2. Pin difference.** ModernMath pins Tau Ceti `860c6c9a179f1e0b50ebf0c325d8c7ae5242a0f1`.
TauCetiRoadmap `a47988c` builds against Tau Ceti `f98bd9c208db35fc8f57a4d28b8c152fb83008`.
The Mathlib pins agree (`9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52`). Whether the cited Tau
Ceti declarations exist unchanged at `f98bd9c` was not checked, because that revision was
not fetched. `--tauceti-roadmap` prints the difference as a note. *To close:* re-extract
the Tau Ceti inventory at the pin TauCetiRoadmap uses, or move ModernMath's pin to it.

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
4.37.0-rc1 with Mathlib `9a422c5` and Tau Ceti `860c6c9`, ModernMath's pins, not Tau Ceti
`f98bd9c` (C2). All four exit 0 with no errors. The only warnings are
"declaration uses `sorry`": 13 in `BairePrinciples`, one per theorem, and 1 in
`BorelReducibility`. The stubs give none. Compiling shows that the signatures elaborate.
It says nothing about whether they state the ModernMath results, and nothing is proved.
The logs are in `logs/lean/`.

**D3. Not compiled.** The other `Suggested.lean` files and the ModernMath Lean library
(`formal/lean/ModernMath`). The exporter never compiles Lean.
