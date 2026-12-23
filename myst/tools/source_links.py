#!/usr/bin/env python3
"""Add links to the GitHub source of every MyST page.

Run by the build workflow, before `myst build`, on the checked-out working
copy. It appends to each page a short footer that links to the page's MyST
file and to its LaTeX twin on GitHub, with their history and the GitHub
editor, and gives its licence, the date when its text last changed (latex/tools/dates.py) and its
copy for programs (latex/tools/copies.py). The files in the repository never contain the footer, so authors do
not need to maintain it. Running the script twice does nothing the second time.

The footer is folded, in a dropdown that stays in the page for programs and that readers open
when they want it. When an entry ends with a note on its formalisation, after the line
`% formalisation-note` (where it was moved from the opening on 18 December 2026), the note goes
into the same dropdown, first. The dropdown is called "References" on every page. The list of the
works cited, the Bibliography, which the theme writes after the page, is hidden while the dropdown
is closed (myst/encyclopaedia.css), so that it opens with it; head_tags.py gives it its name.

The History of an entry, which follows the line `% history` before that note, goes into a
dropdown of its own just before this one. It is the only text of an entry, with the note, that
credits people and cites their works (AGENTS.md).

Usage: python3 tools/source_links.py        (from the myst/ folder or anywhere)
"""
import os
import sys
from pathlib import Path

MYST = Path(__file__).resolve().parent.parent
ROOT = MYST.parent
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import dates  # noqa: E402  (latex/tools/dates.py)
import layout  # noqa: E402  (latex/tools/layout.py)

if os.environ.get("GITHUB_REPOSITORY"):
    REPO = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}"
else:
    REPO = layout.REPO
BRANCH = "main"
# A MyST comment: mystmd prints an HTML comment as text.
MARK = "% source-links"
NOTE = "% formalisation-note"
HISTORY = "% history"
FOOT = "mm-page-foot"
TITLE = "References"   # of the dropdown, as in page_foot() of latex/tools/postprocess.py


def links(path):
    return (f"[`{path}`]({REPO}/blob/{BRANCH}/{path}) "
            f"([history]({REPO}/commits/{BRANCH}/{path}), "
            f"[edit]({REPO}/edit/{BRANCH}/{path}))")


def main():
    pages = layout.myst_pages()
    changed = dates.modified()
    added = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if MARK in text:
            continue
        added += 1
        rel = page.relative_to(ROOT).as_posix()
        stem = layout.stem_of_myst(page)
        tex = layout.tex_rel(stem)
        sources = links(rel)
        if (ROOT / tex).exists():
            sources += f" and {links(tex)}"
        note = ""
        if NOTE in text.split("\n"):
            text, _, note = text.partition(f"\n{NOTE}\n")
            note = note.strip("\n")
        past = ""
        if HISTORY in text.split("\n"):
            text, _, past = text.partition(f"\n{HISTORY}\n")
            past = f"::::{{dropdown}} History\n\n{past.strip(chr(10))}\n::::\n\n"
        footer = (f"*Source of this page:* {sources}. To propose a change, see "
                  f"[how to contribute]({REPO}/blob/{BRANCH}/CONTRIBUTING.md).\n")
        # The front page shows every entry, so the date of its own text would mislead.
        if stem != layout.FRONT:
            if rel in changed:
                footer += f"\n*Last changed:* {dates.written(changed[rel])}.\n"
            footer += (f"\n*For programs:* [this page as Markdown]({layout.SITE}/"
                       f"{layout.markdown_rel(stem)}), and "
                       f"[the data of all statements](#sec-copies-for-programs).\n")
        footer += (f"\n*Licence of the text and the figures:* [{layout.LICENCE}]({layout.LICENCE_URL}). "
                   f"[How to reuse them](#sec-licence).\n")
        body = (f"{note}\n\n" if note else "") + footer
        # The div marks the dropdown for encyclopaedia.css, which also hides the Bibliography
        # (written by the theme after the page) while the dropdown is closed.
        footer = (f"\n\n{MARK}\n\n---\n\n{past}::::{{dropdown}} {TITLE}\n\n:::{{div}}\n:class: {FOOT}\n\n"
                  f"{body.rstrip()}\n:::\n::::\n")
        page.write_text(text.rstrip("\n") + footer, encoding="utf-8", newline="\n")
    print(f"Added source links to {added} of {len(pages)} pages")


if __name__ == "__main__":
    main()
