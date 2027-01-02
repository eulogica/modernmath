# Obsidian vaults of ModernMath

Choose **statement cards** to follow the inputs of a result, or a **page vault** to
read the text and browse MSC2020 offline. Use a fresh destination for each.

## Statement cards

Open the [statement ZIP](https://modernmath.com/data/statements-v2.zip) in a
new folder, or download the [format 2 graph](https://modernmath.com/data/graph-v2.json)
to build a selection. Keep the graph file outside the vault. The generator needs
Python 3.10 or later and only the standard library. From the repository root run

```sh
python3 tools/obsidian/statement_vault.py graph-v2.json Ordinals --msc 03E10 --canvas 93IN --dry-run
python3 tools/obsidian/statement_vault.py graph-v2.json Ordinals --msc 03E10 --canvas 93IN

# Or import the whole graph with three diagrams.
python3 tools/obsidian/statement_vault.py graph-v2.json Statements --canvas 93IN --canvas 5014 --canvas H0CH
```

For a private preview, add `--offline` to omit links to the hosted Explorer.
Enter a tag in the standalone HTML reader instead. Source, article and
evidence links still open web pages. The generator itself makes no network
requests. The [SQLite graph](https://modernmath.com/data/graph-v2.sqlite)
is available separately for queries.

Repeat `--msc` to combine exact primary codes. Add `--secondary` to include pages
whose secondary codes match. A selected statement gets a card with every directly
declared input. An input from outside the selection gets a **boundary** card with
a link to its full statement. Its own inputs are omitted. Counts of users apply
only to this collection. The export carries no independent verdict on proofs or
formalizations.

Open the output folder as a vault and read **Start here.md**. No community plugin
is needed. Try [93IN in Explore](https://modernmath.com/explore/#tag=93IN) alongside the vault.

* In **Graph view** filter by `path:Generated`. A card links to its inputs.
  **Backlinks** lists the cards that use it and any personal references.
  A pair appears once with all its roles. External results and formal
  correspondences have their own sections and add no edges.
* For a proof with several parts, **R** identifies a complete proof route and
  **P** a component numbered in source order. Each route requires all its
  components, plus the inputs of the statement. Different routes are
  alternatives. At [H0CH](https://modernmath.com/latex/tag/H0CH.html),
  **R1 P1** uses H0CR and H0CS for the geometric assertion. **R1 P2** uses
  H0B6 for the remaining assertions. Both parts are needed. Each links
  to its own source line, even for a proof written on a different page.
* Each `--canvas TAG` adds a diagram for an included statement in `Maps/`.
  Arrows go **from an input to its user**, opposite the Markdown links.
  Each diagram shows the focus, its direct inputs and direct users. Diagrams
  of at most six statements also show links among those neighbours.
* **Statements.base** groups cards by primary subject and includes views of
  boundary cards, results sharing an input between statement and proof, and
  statements with several proof components.
  Copy the file before customizing it. Likewise copy a Canvas before moving cards.

### Updating a personal copy

Format 1 inputs remain readable. Their proof numbers identify source blocks
whose grouping is unknown. Refreshing an existing managed vault with a
format 2 graph adds the proof routes while retaining the permanent card paths.
The hidden manifest keeps its original format independently of the graph
version. Use the same `--offline` setting on refresh to preserve the link style.

Keep your own notes in a separate folder such as `Personal/` and link to permanent
paths such as `[[Generated/MM-93IN]]`. Back up the vault, close Obsidian and pause
synchronization. Run the same command with the new graph and `--dry-run`.
Review the changes, then rerun without that flag. Supply the same selection and
Canvas tags each time unless you intend to change the scope. Removing a selection
or diagram may retire generated files that your personal notes link to.

The hidden `.modernmath-statements.json` records the revision and SHA-256 digest
of each managed file. Keep it with the vault. The generator updates or retires
only unchanged files it owns. It leaves personal notes and `.obsidian/` alone.
An edited or missing managed file, a name collision, an unowned nonempty vault
or a symbolic link along a managed path stops the refresh. Resolve conflicts in a
separate copy or generate a fresh vault. If an interrupted run leaves
`.modernmath-writing/`, preserve that folder and inspect its `previous/`
backups before recovery. Do not run concurrent writers. Use a fresh, unannotated
build for redistribution.

## Page vaults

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
Python 3 and PyYAML, as `formal/` does. It stages the vaults and checks their
wikilinks, block references and heading links before installing them. Broken links
abort the installation. It can replace a previous build only while every file
and directory still matches the digest in its adjacent `.ModernMath*.generated`
file. Keep those files in the build folder outside the ZIPs. For older exports,
personal editions or vaults already opened in Obsidian, use a new output folder.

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

The Quartz helper replaces the whole `content/` directory. Use a dedicated,
disposable Quartz checkout and a freshly generated public page vault. Keep
personal notes and statement vaults out of the publish directory.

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

Run the tests with `python3 -m unittest discover -s tools/obsidian` from
the repository root with PyYAML installed.
