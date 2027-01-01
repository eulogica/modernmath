<!-- This pull request is public, with your name and the e-mail address in your commits, and
stays in the history of the repository. CONTRIBUTING.md ("What becomes public") says how to
keep your address private. -->

## What this changes

<!-- Which pages or statements, and why. -->

## Sources

<!-- The exact passages that you read for new or revised mathematical claims and for historical
reports; say which reports are indirect. Check a new record against the publisher, MathSciNet,
zbMATH or arXiv, and add it to the right file in references/ (AGENTS.md, "Rules for content",
rule 2). -->

## Checklist

- [ ] The LaTeX and MyST versions of each changed page say the same thing.
- [ ] Every new statement has a `\label`. Each new statement and proof lists its dependencies, where it has any, in its own `\uses{...}` line. The updated `latex/tags` file is committed (existing lines unchanged).
- [ ] The attributions were checked against the original works, and a historical report taken from another work is given as one, in the History (AGENTS.md, "Rules for content", rules 1 and 2).
- [ ] The text of each changed page names people only in the names of mathematical objects and cites no work; its History credits the original authors (`python3 latex/tools/house_style.py`; AGENTS.md, "People, works and links").
- [ ] For each new or mathematically revised definition, result or proof, sources were looked for, and the exact places that were read are given; where no source was found, the line is left out. A flawed proof is recorded only with the work that reports the fault, or with the editor's approval and the words "noted by ModernMath" (AGENTS.md, "Sources of the statements").
- [ ] No LaTeX stands outside formulas in the MyST pages, no text after a list stands in its last item, and no `[` or `*` comes after `\\` in a formula (`python3 latex/tools/check_myst.py`).
- [ ] Each changed page opens with a sentence that says what its topic is and makes sense alone, and is under 2 MB on the web; if its MyST file is 250 KB or more, the size was checked in the build (CONTRIBUTING.md, "Writing pages that readers find").
- [ ] For a page that is new, moved or on another topic: the guide of its sub-area (`msc/guides/<NN>.yaml`) and the line of the sub-area in the introduction of the area, in both versions, fit it (AGENTS.md, "The pages of areas, sub-areas and subjects").
- [ ] The build workflow passes.
