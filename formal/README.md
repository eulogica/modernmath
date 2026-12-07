# Formalisations

ModernMath points to formal proofs of its statements in public libraries of
formalised mathematics, above all [Mathlib](https://github.com/leanprover-community/mathlib4)
for the Lean proof assistant. It also reproduces, with credit, what helps a reader
see whether a result has been formalised, where, and how its formal proof depends
on others. This folder holds the links and the reproduced data. The site shows them:

* below each linked statement, a line **Lean** names the declarations, says how
  they relate to the statement, and links to their documentation; under it, a
  folded block *Lean code in Mathlib* holds the full code of each declaration as
  written in its source file (docstring, attributes, statement, and proof or
  definition), its full statement as Lean prints it, with the `variable` lines in
  force, and the credit: file, lines, commit, copyright notice, authors and licence;
* the statement's tag page has a section *Formalisation* with the same code (folded
  when it is long), its file, lines and authors, the axioms its proof rests on, and
  the other formalised statements its formal proof depends on;
* in the proof trees (on the tag pages and the interactive one) and in the
  dependency graph, formalised statements have a green outline, dashed when only
  part of the statement is formalised;
* the page *Formalisation* of the LaTeX site lists every link, area by area. When
  the Lean data are present, it also draws how the formalisations depend on each
  other, and it credits the sources.

## Files

| Path | What it is |
|---|---|
| `sources.yaml` | the libraries (Mathlib, Tau Ceti, PaperLib) and lists used, each pinned to a commit, with its licence |
| `links/<area>.yaml` | for statements of the entries of an area, the declarations that formalise them, checked by hand |
| `data/mathlib.json` | the code of the linked declarations as written in Mathlib's source at the pinned commit, with their files, lines, docstrings, copyright notices and authors (`tools/locate.py`) |
| `data/mathlib-lean.json` | what Lean itself says about them: full signature, axioms, dependencies (`lean/Extract.lean`) |
| `vendor/mathlib/` | Mathlib's lists of theorems (`docs/100.yaml`, `1000.yaml`, `overview.yaml`, `undergrad.yaml`), unmodified, with Mathlib's licence |
| `vendor/1000-plus/` | the [1000+ theorems](https://1000-plus.github.io) data (public domain), compacted to one JSON file |
| `tools/` | `formal.py` (read by the site tools), `locate.py`, `check.py`, `suggest.py`, `lean_data.py` |
| `lean/` | a Lake project that depends only on Mathlib at the pinned commit, and the extraction script; ModernMath's own Lean code will go here, under the Apache License 2.0 (`lean/LICENSE`) |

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

`same`, `general` and `definition` count as formalised in the proof trees and on
the coverage table. `partial` counts as partly formalised.

The rules are those of the encyclopaedia (AGENTS.md, "Rules for content"):

* **Read before linking.** Add a link only after reading the declaration in the
  library's source at the pinned commit: its hypotheses (including the `variable`
  lines in force), its conclusion and its conventions, against the statement.
  A matching name or a list entry is a lead, not a reason.
* **Say how they differ.** The note says what a reader must know to compare the
  two: generality, a missing half, a different but equivalent definition, universe
  restrictions. In a note, `Theorem~\ref{label}` becomes a link.
* **No new mathematics or attributions.** Links never change the entries; they only
  point from them.

## Adding links

1. Find candidates. `python3 tools/suggest.py <mathlib checkout>` lists statements
   without links whose names match entries of Mathlib's lists of theorems.
   Mathlib's own `@[wikidata ...]` and `@[stacks ...]` attributes are further
   leads, as are its documentation search and the
   [1000+ theorems](https://1000-plus.github.io) list.
2. Read the declaration against the statement, and write the link in
   `links/<area>.yaml`, the file of the area of the statement's entry.
3. Run `python3 tools/locate.py <mathlib checkout>` (the checkout at the commit in
   `sources.yaml`; the comment at the top of `locate.py` says how to get it) and
   `python3 tools/check.py`. Commit `links/` and `data/`.
4. A push that changes `links/` runs the workflow *Read Mathlib with Lean*
   (`.github/workflows/formal.yml`). Download its artifact and commit
   `data/mathlib-lean.json`.

## Moving to a newer Mathlib

Change the commit (and the Lean version, from Mathlib's `lean-toolchain`) in
`sources.yaml` and in `lean/lakefile.toml` and `lean/lean-toolchain`. Run
`tools/locate.py` and the workflow again. Then read again every link whose
declaration has changed or moved, and update its `checked` date.

## Mathlib first, then Tau Ceti, then PaperLib

A statement is linked, and ModernMath's Lean code imports what it needs, **from
Mathlib when Mathlib has it, otherwise from [Tau Ceti](https://github.com/TauCetiProject/TauCeti),
and otherwise from [PaperLib](https://github.com/google-deepmind/formal-papers)**.
Only what none of the three has is written for ModernMath.

* **Tau Ceti** is a library downstream of Mathlib written by AI contributors under
  human-directed roadmaps (`sources.yaml`, key `tauceti`, under the Apache License 2.0).
* **PaperLib** is the shared library of Google DeepMind's Formal Papers, kept in the
  repository `google-deepmind/formal-papers` (`sources.yaml`, key `formal-papers`,
  under the Apache License 2.0). It is downstream of Mathlib, Tau Ceti and cslib,
  generated by AI systems, and broader and less curated than Mathlib and Tau Ceti:
  its own README asks readers to expect mistakes in its definitions and statements.
  The formalised papers themselves live in the separate repositories
  `formal-papers-<period>`, which are not among ModernMath's sources.

Each library defers to the ones before it: when Mathlib gains something that was
taken from Tau Ceti or PaperLib, or Tau Ceti something that was taken from PaperLib,
the link and the imports move to the earlier library, as Tau Ceti and PaperLib
themselves remove their material once it lands upstream.

A link to Tau Ceti or PaperLib is written and checked like a link to Mathlib, with
`source: tauceti` or `source: formal-papers`; its code is read from a checkout of the
library at the commit pinned in `sources.yaml`:

    git clone --filter=blob:none https://github.com/TauCetiProject/TauCeti t
    git -C t checkout <commit in formal/sources.yaml>
    python3 formal/tools/locate.py t tauceti

    git clone --filter=blob:none https://github.com/google-deepmind/formal-papers p
    git -C p checkout <commit in formal/sources.yaml>
    python3 formal/tools/locate.py p formal-papers

Both sites then show its code, folded under the statement, with the file's notice
("The Tau Ceti contributors", "The PaperLib contributors").

**Megatheorems.** PaperLib states results from the literature that it does not prove
as *megatheorems*: a declaration made with the command `megatheorem` is a theorem
whose proof is a private axiom (`<name>.megatheoremAx`), and the declarations of
PaperLib proved from megatheorems are tagged `@[megatheorem_corollary]`; the pinned
commit has some six hundred megatheorems. So:

* a megatheorem, and a declaration that depends on one, is linked with match
  `statement` (or `related`), never with a match that counts it as formalised
  (`same`, `general`, `partial`, `definition`), and its note names the megatheorems it
  rests on. `tools/locate.py` records both kinds, and `tools/check.py` refuses any
  other match for them;
* the tags are a lead, not a proof: before a link to PaperLib is given a match that
  counts, its axioms are checked in a build of PaperLib at the pinned commit
  (`bash scripts/bootstrap.sh` and `lake exe cache get`, as its README says, then
  `printf 'import M\n#print axioms D\n' | lake env lean --stdin` for the module `M`
  and the declaration `D`), and the link is written only if they are among `propext`,
  `Classical.choice` and `Quot.sound`. The Lean extraction does not read PaperLib yet;
* ModernMath's own Lean code may import a megatheorem only to state something, never
  in a proof that is to be certified: the certificate's check of axioms refuses it
  (LEAN-PLAN.md).

**Statements in PaperLib.** Its declarations were generated by AI and are less
curated than Mathlib's or Tau Ceti's, so "Read before linking" applies with special
force: a statement of PaperLib can misstate, specialise or oversimplify the result it
names, and the link's note says exactly how it differs from ModernMath's.

LEAN-PLAN.md says how the Lean library will import Tau Ceti and PaperLib, and how
ModernMath's entries are written so that they can be proposed to Tau Ceti as roadmaps.

## Other libraries

Another Lean library, for instance the formalisation project behind a blueprint, is
added to `sources.yaml` with `kind: lean`, its repository, commit, licence and the
patterns of its documentation and source links (a documentation pattern may use
`{path}`, the declaration's file without `.lean`, where the documentation is found
by module, as PaperLib's is). Its links name it in `source:`, and `tools/locate.py
<checkout> <source>` reads its declarations. The Lean extraction reads Mathlib only,
for now. Before reproducing anything from a library, check its licence and say it in
`sources.yaml`.

## Credits and licences

Mathlib is distributed under the Apache License 2.0 (`vendor/mathlib/LICENSE`), and
so are Tau Ceti and PaperLib (`sources.yaml` links to each licence at the pinned commit).
Each declaration reproduced here is shown on the site unmodified, with its file's
copyright notice and authors, its lines, and the commit it was read from. The files in
`vendor/mathlib/` are unmodified copies; `data/` holds excerpts and data derived
from Mathlib's sources. The 1000+ theorems data are in the public domain
(`vendor/1000-plus/LICENSE`).

ModernMath's own Lean code, in `lean/`, is released under the same licence, the
Apache License 2.0 (`lean/LICENSE`, a copy of Mathlib's), and is written to
Mathlib's standards so that it can be proposed to Mathlib: each file starts with
Mathlib's copyright header ("Copyright (c) YEAR AUTHORS. All rights reserved. /
Released under Apache 2.0 license as described in the file LICENSE. / Authors:
..."), and follows Mathlib's naming conventions, style and documentation
guidelines. LEAN-PLAN.md describes the library and the way to Mathlib.
