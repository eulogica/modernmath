# The audit of the roadmap exporter (21 December 2026)

Audit of eulogica/modernmath PR #243 (branch `formal/roadmap-export`, head
`1aaca98a074680f438f24157144161cfdc81c143`, exporter `formal/tools/roadmap.py`), made on
21 December 2026. It integrates the handoff patch from
`modernmath-pr243-strict-global-validation.zip` and repairs the defects found. The audit
itself committed, pushed and posted nothing. Afterwards, on the maintainer's instruction,
the change was pushed to PR #243 as two commits (see "After the audit" below).

## What is here

| Path | What it is |
| --- | --- |
| `REPORT.md` | The referee report: findings, the defects D1–D18 and their repairs, provisional conclusions, checks not performed |
| `RECONCILIATION.md` | The reconciliation table against the brief's figures and the earlier audit's records |
| `OBLIGATIONS.md` | Outstanding layer-ordering, naming, supplier-evidence and Lean-compilation obligations: the decisions the audit leaves to the maintainers |
| `review/findings.md` | The report of the separate agent that reviewed the repair, as it was delivered |
| `TAUCETI-PIN.md` | Written after the audit: the axioms of the Tau Ceti declarations (C1) and their check at the Tau Ceti commit of TauCetiRoadmap (C2), declaration by declaration |

The first four files are the audit's own, byte for byte, except that `OBLIGATIONS.md` now
records a recheck on `main` and the closing of A1 and B1, that its items C1 and C2 were brought
up to date and closed on 21 December 2026 (`TAUCETI-PIN.md`), and that B2 was rechecked on
24 December 2026.

## What is in the archive only

The reports cite the rest of the audit's archive, `pr243-audit-2026-12-21.zip` (529
files, SHA-256 `3b9d6240f3d1ccbb6ab70f9fe15230b9b34caf67667ed9f5cf36c76150e993aa`), by
paths relative to its root, which corresponds to this folder. Those files are not in the
repository:

- `patches/` and `final-files/`: the change itself. It is in the history of
  `formal/roadmap-export` as `a01f1c6` and `0f6a8ec`, whose files have the same git blob
  ids as `final-files/`.
- `exports/polish/`: the exports of the Polish trial. Roadmaps are not kept in
  ModernMath: the exporter writes them to `_roadmaps/`, which git ignores.
- `reports/` and `logs/`: the JSON evidence and the execution logs. They record the paths
  of the machine on which the audit ran.
- `tools/` and `review/scripts/`: the audit's own scripts and the reviewer's
  reproduction scripts and fuzzers. They expect the audit's scratch layout and are not
  part of the exporter.
- `MANIFEST.json`: the SHA-256 of every file of the archive, these four included.

## Inputs, verified

- Input archive `modernmath-pr243-strict-global-validation.zip`: SHA-256
  `7c6a590649ff0682aca34230207a0bd09214bcc75cf6ec0b6a5a4c0c0a82f1e9`, as stated in the
  brief. All 239 entries of its `MANIFEST.json` match.
- Handoff patch: SHA-256
  `ed686466c041893318c9b5191afda5201eab6fb0664739d1017ec794c204f9f1`, as stated. Applied
  to `1aaca98` without conflict.
- PR head: `1aaca98a074680f438f24157144161cfdc81c143`, confirmed again with
  `git ls-remote` at the end of the audit, so no newer head needed reconciling. `main`
  moved during the audit, from `a09b502` to `194e32a16b2612bfffec1effe7a146f431e23ca6`,
  12 commits after the merge base `e4c70e0`. None of them touches the patched files,
  `formal/inventories`, `formal/links` or `formal/sources.yaml`, and
  `git merge-tree --write-tree` merges the PR head into that `main` without conflict.
  They do change 182 files of content, so a corpus export from `main` would give
  different counts. All figures here are for the PR head.
- TauCetiRoadmap: local clone at `a47988c64e2efa5c54aed2e25890d6d3f5cb722a`. Its
  lake-manifest pins Tau Ceti `f98bd9c3c208db35fc8f57a4d28b8c152fb83008` and Mathlib
  `9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52` (the audit wrote the first without the `3c`
  after `f98bd9c`).
- Environment: Windows 11, Python 3.12.10, git 2.56.1, Lean 4.37.0-rc1 (Lake 5.0.0).
  The Lean workspace was ModernMath's `formal/lean`, with Mathlib `9a422c5` and Tau Ceti
  `860c6c9a179f1e0b50ebf0c325d8c7ae5242a0f1` built.

## After the audit

On the maintainer's instruction the change was committed in two commits on top of
`1aaca98`. They were pushed to `formal/roadmap-export` as a fast-forward, after a check
that the remote head was still `1aaca98`:

| Commit | Subject | Content |
| --- | --- | --- |
| `a01f1c6086fbbb474ba28c4fa542a5eaf81c4553` | Add strict and global validation to the roadmap exporter | The handoff patch, applied unchanged with `git apply --cached` |
| `0f6a8ec6986e917a4af5362b22e4af7f484d83df` | Write Needs that match the source graph, in layers in build order | The repairs D1–D18 and their tests |

Each committed file has the same git blob id as the file in the archive's `final-files/`,
and each file of `a01f1c6` has the same id as the handoff's. The full suite (204 tests)
passed on `0f6a8ec`. No comment was posted, and the PR's description was not changed.

Two more commits followed, and the audit covers neither. `main` had gained entries in
new strands, and the exporter stops on a strand without an arXiv topic, so
`test_every_strand_has_a_topic` failed on the PR as merged with `main`. `62af055` gives
47Axx and 47Bxx the topic math.FA, and `fee845d` gives 54Axx–54Dxx math.GN. Each adds a
line to `TOPIC` in `formal/tools/roadmap.py`.

## Reproducing

From a checkout of `formal/roadmap-export` at `0f6a8ec` or later:

    python -m unittest discover -s latex/tools/tests -p "test_*.py"
    python formal/tools/check.py
    python formal/tools/ledger.py --check
    python formal/tools/formalization_yaml.py --check
    python msc/tools/msc.py check
    python latex/tools/tags.py check

The regression tests of D1–D18 are in `latex/tools/tests/test_roadmap_strict.py`. Three of
the four Polish trials are runs of the exporter itself, each with `--out DIR` and
`--report FILE.json` added:

    python formal/tools/roadmap.py 03Exx --entries polish-group-actions vaught-transforms polish-subgroups complexity-classes --with-dependencies
    python formal/tools/roadmap.py 03Exx --entries polish-group-actions vaught-transforms polish-subgroups complexity-classes --strict
    python formal/tools/roadmap.py 03Exx --entries polish-group-actions vaught-transforms polish-subgroups complexity-classes --with-dependencies --strict

These are `partial`, `strict-4` and `strict-global`. The fourth, `strict-13`, runs
`--strict` on the 13 entries that the partial run lists under `exported` in its report.
`--tauceti-roadmap DIR` adds the names a TauCetiRoadmap checkout already uses. The other
checks of the audit need the archive's scripts, whose commands its own README gives:

- the whole-corpus reading of the written *Needs*;
- Tau Ceti's own tooling;
- the comparison of statement texts;
- the compilation of `Suggested.lean`;
- the reviewer's fuzzers.

## Open decisions

`OBLIGATIONS.md` lists what the audit leaves to the maintainers. Three of them are settled.
The sub-areas whose titles named them as one of their roadmaps, RiemannSurfaces and
TopologicalFields (B1): the table `NAME` of the exporter now names them
`RiemannSurfaceTheory` (30Fxx) and `TopologicalFieldsAndValuations` (12Jxx). Neither name
is used in TauCetiRoadmap. And the Tau Ceti pin, `860c6c9` in ModernMath against
`f98bd9c3c` in TauCetiRoadmap (C2): ModernMath now pins `f98bd9c3c` too
(`TAUCETI-PIN.md`). Third, the entries with no section (A1): the exporter leaves them
out, and its report lists them under `left_out`. The others remain open, among them the
names already used in TauCetiRoadmap (B2). Of these only InfinitaryLogic is a different
subject and needs a new name. BanachAlgebras and the duality entry of
LocallyCompactAbelianGroups treat what Tau Ceti has or plans.
