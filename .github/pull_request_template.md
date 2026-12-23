## What this changes

<!-- Which entries or statements, and why. -->

## Sources

<!-- The papers, with theorem or page numbers, that support any new mathematical
claim or attribution. New references go in references.bib after checking them
against the publisher, MathSciNet, zbMATH or arXiv. -->

## Checklist

- [ ] The LaTeX and MyST versions of each changed entry say the same thing.
- [ ] Every new statement has a `\label` and a `\uses{...}` line, and the updated `latex/tags` file is committed (existing lines unchanged).
- [ ] Every attribution was checked against the original paper (see AGENTS.md).
- [ ] The text of each changed entry names people only in the names of mathematical objects and cites no work; its History credits the original authors (`python3 latex/tools/house_style.py`; AGENTS.md, "People, works and links").
- [ ] Each changed entry is under 2 MB as a page (its MyST file under 250 KB) and opens with a sentence that says what its topic is (CONTRIBUTING.md, "Writing entries that readers find").
- [ ] The build workflow passes.
