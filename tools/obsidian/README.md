# Obsidian vaults of ModernMath

`make_vaults.py` writes ModernMath as Obsidian vaults ("second brains") arranged in the
tree of MSC2020: one vault for the whole encyclopaedia and, by default, one for each area
that holds entries.

```sh
python3 tools/obsidian/make_vaults.py OUTDIR                 # ModernMath + one vault per area
python3 tools/obsidian/make_vaults.py OUTDIR --split none    # ModernMath only
python3 tools/obsidian/make_vaults.py OUTDIR --only 46-XX,22-XX
```

It reads everything through the tools that build the two sites: the tree and the codes of
the entries (`msc/`), the MyST entries with the numbers, `\uses` lists, proofs and figures
of their LaTeX twins (`latex/tools/site_map.py`), the flags of the results
(`latex/tools/status.py`), the formal links (`formal/`) and `references/*.bib`. It needs
Python 3 and PyYAML, as `formal/` does, and runs in a few seconds; run it again whenever
ModernMath changes. It ends by checking that every wikilink, block reference and heading
link in every vault resolves, and prints any that do not.

In each vault:

* the folders follow the tree (`46-XX Functional analysis/46Bxx/46B20/`), with a note
  for each class of MSC2020 (its title, MSC2020 notes and cross-references, children and
  entries), and each entry lies in the folder of the subject of its primary code;
* each entry note reproduces the entry: statements as callouts numbered as in the LaTeX
  version, with their labels as block ids, their flags (certified, published, only in
  preprints), and what each uses and what uses it; references to statements, sections,
  figures and equations link to their blocks, citations to the notes in `References/`;
* primary and secondary codes are properties, links to the notes of their classes, and
  nested tags (`#msc/46-XX/46Bxx/46B20`, `#msc-secondary/...`);
* in the vault of an area, entries of other areas that it refers to are stubs in
  `Elsewhere in ModernMath/`, with the statements referred to and a link to modernmath.com;
* `.obsidian/` holds the settings: graph colours by area, the CSS snippet that styles the
  statements and their flags, bookmarks; `ModernMath entries.base` and `References.base`
  are tables for the Bases core plugin.

The vaults are build output: do not commit them. MSC2020 is © 2020 Mathematical Reviews
and zbMATH, under CC BY-NC-SA 4.0 (see `msc/README.md`).
