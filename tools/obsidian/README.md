# Obsidian vaults of ModernMath

`make_vaults.py` writes ModernMath as Obsidian vaults ("second brains") arranged in the
tree of MSC2020: one vault for the whole encyclopaedia and, by default, one for each area
that holds pages.

```sh
python3 tools/obsidian/make_vaults.py OUTDIR                 # ModernMath + one vault per area
python3 tools/obsidian/make_vaults.py OUTDIR --split none    # ModernMath only
python3 tools/obsidian/make_vaults.py OUTDIR --only 46-XX,22-XX
```

It reads everything through the tools that build the two sites: the tree and the codes of
the pages (`msc/`), the MyST pages with the numbers, `\uses` lists, proofs and figures
of their LaTeX twins (`latex/tools/site_map.py`), the flags of the results
(`latex/tools/status.py`), the formal links (`formal/`) and `references/*.bib`. It needs
Python 3 and PyYAML, as `formal/` does, and runs in a few seconds; run it again whenever
ModernMath changes. It ends by checking that every wikilink, block reference and heading
link in every vault resolves, and prints any that do not.

In each vault:

* the folders follow the tree (`46-XX Functional analysis/46Bxx/46B20/`), with a note
  for each class of MSC2020 (its title, MSC2020 notes and cross-references, children and
  pages), and each page lies in the folder of the subject of its primary code;
* each page note reproduces the page, with its label (`Page 18A05.1`): statements as callouts numbered as in the LaTeX
  version, with their labels as block ids, their flags (certified, published, only in
  preprints), and what each uses and what uses it; references to statements, sections,
  figures and equations link to their blocks, citations to the notes in `References/`;
* primary and secondary codes are properties, links to the notes of their classes, and
  nested tags (`#msc/46-XX/46Bxx/46B20`, `#msc-secondary/...`);
* in the vault of an area, pages of other areas that it refers to are stubs in
  `Elsewhere in ModernMath/`, with the statements referred to and a link to modernmath.com;
* `.obsidian/` holds the settings: graph colours by area, the CSS snippet that styles the
  statements and their flags, bookmarks; `ModernMath pages.base` and `References.base`
  are tables for the Bases core plugin.

## Publishing the vault as a website with Quartz

`quartz/` holds what is needed to publish the vault of the whole encyclopaedia as a
website with [Quartz](https://quartz.jzhao.xyz) 5, with full-text search, the graph view,
backlinks and hover previews: its configuration (`quartz.config.yaml`, the "obsidian"
template with the changes listed at its top), the styles of the statements and their
flags (`custom.scss`), and for Windows:

* `setup-quartz.ps1` installs Node.js 22.22 or later if needed, clones Quartz into
  `%USERPROFILE%\Quartz` at the tested commit, copies the configuration in and adds the
  command `modernmath-brain`:

  ```powershell
  powershell -ExecutionPolicy Bypass -File tools\obsidian\quartz\setup-quartz.ps1
  ```

* `brain.ps1`, which `modernmath-brain` runs, generates the vault, copies it into
  Quartz's `content` folder and previews the site at <http://localhost:8080>
  (`modernmath-brain -Build` writes the static site to Quartz's `public` folder).

On another system, clone Quartz, run `npm ci`, copy the two files in
(`quartz.config.yaml` to the top, `custom.scss` to `quartz/styles/`), run
`npx quartz plugin install --from-config`, put the vault `ModernMath/` in `content/` and
run `npx quartz build --serve`. `baseUrl` is set for publication at modernmath.com/brain/.

The vaults are build output: do not commit them. MSC2020 is © 2020 Mathematical Reviews
and zbMATH, under CC BY-NC-SA 4.0 (see `msc/README.md`).
