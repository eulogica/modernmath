# Independent review of the repair: the reviewer's report

This is the report of the separate reviewing agent, as it was delivered, on the change to
`formal/tools/roadmap.py` from the handoff to the repair (before D13–D18). Its file
references are to that version. How each finding was checked and repaired is in
`REPORT.md`, sections 2 (D13–D18) and 6. The scripts it names are in `scripts/`; they
were rerun on the final code (`../logs/review/`).

---

## Review of the `formal/tools/roadmap.py` change: verified findings

I made no edits and ran no state-changing git commands. All experiments are in
`scratchpad/review-agent/` (scripts `e1.py` to `e8.py` and `fuzz1.py` to `fuzz4.py`, run
with `python -B`).

One fact about the real data matters for findings 2–4: no `\uses` in `latex/entries`
cites a `sec:` or `tab:` label. There are 4711 `\uses`, all def, thm, lem, prop, cor, ex,
rem or conj. So the "layer" and "entry" roles never occur today, and those findings are
latent.

### 1. The coverage check disagrees with the Writer for an example that has a covering contract (latent, but the real data qualifies)
- **Where:** `Library.role` (l.404–412) checks `kind in TARGETS` before `supplied()`. A
  used example therefore gets role `"target"`. `Writer.locate` (l.768) returns
  `("lib", …)` for any supplied statement, examples included.
- **Repro (`e4.py`):** `ex:e` is an example with a Mathlib "same" contract, and `thm:t`
  needs it.
  - Written: `Mathlib \`Fixture.proved\``.
  - `expected_needs` returns `{(None,'§1.1')}`.
  - `coverage_problems` then reports "omit §1.1" and "cite Mathlib … does not need",
    which is a false failure in both modes.
- **Real data:** `ex:first-order-structures` and `ex:cardinality-sentences` (03Cxx) are
  used examples with covering links. Today only supplied statements and worked examples
  use them, so nothing fails yet. The first section that uses either one will fail
  validation.
- **Confidence:** high.

### 2. A need of a whole roadmap drops its supplied declarations (`Writer.need` l.818–821, `expected_needs` l.1594)
- The layer role adds the subsection's supplied declarations (l.824–827). The entry role
  does not.
- **Repro (`e1.py`):** Beta holds only a supplied `thm:b`.
  - `thm:whole` needs `sec:beta` and is written as `*Needs:* Mathlib.`
  - `thm:sub` needs `sec:beta-first` and is written as `Mathlib \`Fixture.proved\``.
- `w.other == {'Beta': set()}`, so the contracts still print "### From Beta … – the
  roadmap as a whole" and the summary says it "builds on Beta". That is a bare-roadmap
  reference, which the change meant to remove.
- `expected_needs` mirrors the omission, so coverage stays silent.
- **Confidence:** high (latent).

### 3. Citing a subsection without sections drops what its remarks use (Writer.need layer branch, `expected_needs`)
- **Repro (`e2.py`):** In Beta, the "Background" subsection holds only `rem:bg`, which
  uses `thm:b2`. Merge folds it into Beta Layer 1. Alpha's `thm:a` needs `sec:beta-bg`.
  - Written: `*Needs:* Mathlib.` The dependency on Beta §1.1 is lost.
  - Prose is seen through only for remarks cited directly, not for remarks inside a
    cited subsection.
- `w.other` and `w.missing` still record Beta, which gives the "roadmap as a whole" row
  and an "unresolved: needs Beta" warning.
- Coverage agrees with the Writer, so the loss is silent.
- **Confidence:** high (latent).

### 4. A section citing its own subsection makes `divide` give up when a valid order exists (`order.needs` l.562, `divide` l.620)
- `needs()` expands the section's own subsection into all of its sibling sections. Two
  siblings that both cite the subsection then wait on each other, and the cycle fallback
  places a section before what it needs.
- **Repro (`e3.py`):** First holds t2 and t1 (t1 needs u1). Second holds u1 (needs t2,
  sec:second) and u2 (needs sec:second).
  - Result: layers First p1 [t2], First p2 [t1], Second [u1, u2]. §2.1 needs §3.1, which
    is a gap, and the advisory is "unsplittable".
  - A valid order exists: First p1, Second, First p2. The written graph has no cycle,
    because own-layer subsection refs are filtered out.
- **Confidence:** high (latent).

### 5. Report-path checks can be bypassed on Windows (`run` l.1764–1771)
- `resolve()` does not normalise a `\\?\` prefix, or trailing dots on directories that
  don't exist yet.
- `--report OUT\SetTheory.\README.md` on a fresh OUT (`e8.py`) exits 0. The sub-area
  index `OUT\SetTheory\README.md` is overwritten with the JSON report.
- `\\?\C:\…\OUT\SetTheory\r.json` (`e7.py`) is accepted, and the report lands inside the
  export.
- `--report OUT/SetTheory /r.json` (trailing space) writes the export, then exits 2, so
  the check did not run "before anything is written".
- **Confidence:** high (reproduced).

### 6. `tauceti_ids` (l.1549, l.1561)
- If git is not on PATH, it raises `FileNotFoundError` and the run exits 2 with an
  input/output error, although HEAD is only informational.
- If `DIR/.git` exists but is not a valid repo, `git rev-parse` walks up to an enclosing
  repository. In my test it returned this machine's ancestor repo HEAD (`1d54152…`),
  which the report would record as TauCetiRoadmap's head.
- A TOML literal string (`id = 'GroupTheory'`) is not matched by the regex, so that id
  is missed.
- **Confidence:** high (reproduced). I could not compare against the real
  `roadmap_ids.py`; no checkout is available.

### Checked and found correct
- **Tarjan + Kahn:** 3000 random acyclic single-entry fixtures (remarks, text, a
  pre-subsection entry group, unlabelled subsections) gave no gaps, no "unsplittable",
  no section-less layers left after merge, and every item kept exactly once. 4000 runs
  with own-subsection needs gave no gaps whenever the expanded graph was acyclic.
- **Two-roadmap fuzz (1500 acyclic, 1500 cyclic, 2000 with subsection and whole-roadmap
  needs):** `check()` plus `coverage_problems` on what the Writer actually wrote found
  no mismatches beyond findings 2–3. Cycles were the only problems in cyclic mode.
- **`Library.terminals`:** cycles through prose terminate; a self-dependency stays
  visible; caching is safe because callers never mutate the list.
- **Other planning cases:** a divided subsection cited from another roadmap gives all of
  its parts; a link to the entry itself becomes "this roadmap"; the entry-label group
  works in both `merge` and `divide`.
- **`check()`:** the new problems for bare names, layers without sections, gaps and
  sub-area/roadmap name clashes all behave as intended.
- **Report path:** case-insensitive matching is correct. Report paths under a regular
  file, at or above `--out`, or inside a sub-area directory are refused, and the
  existing export is untouched.
- **Real data:**
  - A partial export of all 40 sub-areas gave 0 problems.
  - 12Jxx (TopologicalFields) and 30Fxx (RiemannSurfaces) are now always refused
    without `--name`, because the sub-area and one of its entries share a default name.
    This is the intended refusal, but it is worth knowing.
  - A strict `--with-dependencies` export from 03Exx and from 46Lxx gave 0 problems.
    22Axx exits 2 for the same name clash.

---

Notes added in the audit: the reviewer's count of 4,711 is of `\uses` commands; counted
by label, the corpus has 10,803 statement and proof dependencies, all to statements. Its
statement that no TauCetiRoadmap checkout was available was true for it; the audit had
one, and D18 follows its `roadmap_ids.py`.
