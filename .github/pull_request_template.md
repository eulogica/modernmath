<!-- This pull request is public, with your name and the e-mail address in your commits, and
stays in the history of the repository. CONTRIBUTING.md ("What becomes public") says how to
keep your address private. -->

## What this changes

<!-- Which pages or statements, and why. -->

## Sources

<!-- The papers, with theorem or page numbers, that support any new mathematical
claim or attribution. New references go in references.bib after checking them
against the publisher, MathSciNet, zbMATH or arXiv. -->

## Checklist

- [ ] The LaTeX and MyST versions of each changed page say the same thing.
- [ ] Every new statement has a `\label` and a `\uses{...}` line, and the updated `latex/tags` file is committed (existing lines unchanged).
- [ ] Every attribution was checked against the original paper (see AGENTS.md).
- [ ] The text of each changed page names people only in the names of mathematical objects and cites no work; its History credits the original authors (`python3 latex/tools/house_style.py`; AGENTS.md, "People, works and links").
- [ ] Each new or revised definition and result names its sources, with exact places that were read; a flawed proof is recorded only with the work that reports the fault, or with the editor's approval (AGENTS.md, "Sources of the statements").
- [ ] No LaTeX stands outside formulas in the MyST pages, no text after a list stands in its last item, and no `[` or `*` comes after `\\` in a formula (`python3 latex/tools/check_myst.py`).
- [ ] Each changed page is under 2 MB on the web (its MyST file under 250 KB) and opens with a sentence that says what its topic is (CONTRIBUTING.md, "Writing pages that readers find").
- [ ] For a page that is new, moved or on another topic: the guide of its sub-area (`msc/guides/<NN>.yaml`) and the line of the sub-area in the introduction of the area, in both versions, fit it (AGENTS.md, "The pages of areas, sub-areas and subjects").
- [ ] The build workflow passes.
