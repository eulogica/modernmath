# The declared graph, version 2

Generate it from a Git checkout with Python 3.11+, PyYAML, Beautiful Soup and SQLite 3.31+.

```sh
python3 latex/tools/copies.py _site
python3 latex/tools/knowledge_graph.py _site --check-copies
```

The normal site workflow supplies the search index and builds the Obsidian ZIP.
For a standalone reader with a seven-page selection, run
`python3 latex/tools/knowledge_graph.py preview --pilot --portable`, then open
`preview/explore/index.html`. The revision identifies the sources. Run on a clean
checkout to reproduce the sources exactly. Personal choices stay in memory.

## Files and identifiers

`data/graph-v2.json` and `data/graph-v2.sqlite` describe the same directed acyclic
graph of declared inputs. A prerequisite points to the statement that uses it.
The order is one possible reading order. A path shows a recorded use, without
asserting logical necessity. A downstream statement may merit review after a
change. The graph includes no inferred prerequisites, MSC links, historical
priority claims or Lean certification decisions.

* `format` is 2. `scope` is `complete` or `pilot`. `commit` is the full source SHA.
  `credit` and `licence` travel with the data. Join other exports only at the same
  revision. Use the permanent tag as the key across revisions.
* `pages` lists the page tag, source stem, primary and secondary MSC codes,
  current number (`code`), title, page URL and source URL. `nodes` maps each tag
  to a statement. The zero-based `page` indexes `pages`. A boundary reference has
  page −1 and unknown proof count. Pilot counts and paths stop at the boundary.
  `titleGiven` distinguishes a title from a name derived from the label.
* Each `edges` row is `[prerequisite, consumer, roles]`. There is one row per
  directed pair. `S` identifies the statement and `P1`, `P2` and so on identify its
  proofs in source order. A role can coexist with all others. A direct use remains
  even if another path exists. The older `statements.json` omits a proof input
  also used in the statement. The release check compares this projection.
* Each `proofs` row identifies the target, the one-based proof index, the proof's
  own page and its opening line, including relocated and empty-input proofs.
  Source line numbers for statements and proofs start at 1. Proof indices can
  change when the sources change. `order` lists each tag once, prerequisites first.
* The database has `build`, `page`, `secondary_msc`, `item`, `proof` and `edge` tables.
  An item points to its page by stem, or NULL at a boundary. An edge records
  one role, with index 0 for a statement. The `dependency` view groups each pair.
  For instance, the following query finds the roles by which 5014 uses its inputs.

```sql
SELECT prerequisite, role, proof_index FROM edge
WHERE consumer = '5014' ORDER BY prerequisite, proof_index;
```

The explorer uses `/explore/#tag=93IN`. Its reading view includes the union of
routes by default. Choosing a complete route restricts only the selected
conclusion. Impact always uses the union. [Obsidian instructions](../../tools/obsidian/README.md)
cover generation, preview and refresh. Never publish from a personal vault.

## Proof routes and evidence

Each proof row carries a short plain title and a positive integer `route`.
All parts with the same target and route are required together. Distinct
routes describe alternatives. For H0CH, route 1 requires both P1 and P2.
Grouping comes from [the editorial register](../proof-groups.json). A single
proof defaults to route 1. A title may contain letters, digits, spaces and
simple punctuation. The SQL view `route_input` lists each direct prerequisite
once per target and route, including statement inputs and all required parts.

`externalResults` contains selected single-key citations to located results
in source fields. Each row has `target`, `index` (0 for statement, n for Pn),
`key` and `locator`. Extraction is conservative and incomplete. Check the cited
text before relying on a locator. These records make no claim of priority.

`formalLinks` records `target`, `index` (one-based within a target), `source`,
`decls`, `match`, `note` and `checked` for each formal correspondence. The match
applies jointly to all declarations in its list. Keep any qualifications in
the note with the group. A date or match alone does not certify a result.
The SQL tables `external_result`, `formal_link` and `formal_declaration` preserve
these records. Neither evidence collection contributes to reachability.

The interactive Proof Tree uses a small index and loads previews on demand
when the graph is large. Keep its full graph, index and preview files together.
