#!/usr/bin/env python3
r"""Fail if an entry of a .bib file is not closed, or if two entries have the same key.

When two branches that each add entries at the same place are merged, the closing brace of an
entry can be lost. BibTeX then stops, but only in the LaTeX step, after an hour or more of the
build, and never for the ledger, which no build reads. This check reads the files of references/
and ledger/ in a few seconds, at the start of the build. It finds

* an entry that is not closed when the next one begins, or at the end of the file. The line is the
  one on which the entry begins, since the place of the lost brace is not known;
* a brace outside the entries: the entry before it has a brace too many and closes too early.
  BibTeX reports nothing then, and leaves out the fields that follow;
* a key defined twice in references/, in one file or in two. As for BibTeX, small and capital
  letters are the same in a key. The ledger is left out, since it has the keys of some works
  that references/ has too (AGENTS.md, "Rules for content", rule 2).

An entry begins on a line of its own. Lines between entries that start with % are comments. A
brace after a backslash, \{ or \}, does not count here; BibTeX does count it, so write \lbrace and
\rbrace for a brace without its partner.

Usage: python3 latex/tools/bibliography.py
"""
import re
import sys
from pathlib import Path

import site_map

ROOT = Path(__file__).resolve().parents[2]
ENTRY = re.compile(r"^[ \t]*@(\w+)\s*\{\s*([^\s,{}]*)", re.M)
NO_KEY = ("comment", "preamble", "string")   # not works: what follows their brace is no key
OUTSIDE = re.compile(r"^(?![ \t]*%).*?[{}]", re.M)


def read(text):
    """The keys of a .bib file, as (line, key), and its faults, as (line, what is wrong)."""
    keys, faults = [], []

    def line(i):
        return text.count("\n", 0, i) + 1

    at, before = 0, ""
    while True:
        entry = ENTRY.search(text, at)
        stray = OUTSIDE.search(text[at:entry.start() if entry else len(text)])
        if stray:
            faults.append((line(at + stray.end() - 1), f"a brace stands outside the entries{before}"))
        if not entry:
            return keys, faults
        first, key = line(entry.start()), entry.group(2)
        if entry.group(1).lower() not in NO_KEY:
            keys.append((first, key))
        brace = text.index("{", entry.start())
        body, at = site_map.balanced(text, brace)
        after = ENTRY.search(text, entry.end(), at)
        if after:
            faults.append((first, f"the entry {key} is not closed before the next one, {after.group(2)}, "
                                  f"which begins on line {line(after.start())}"))
            at = after.start()
        elif at != brace + len(body) + 2:   # balanced() came to the end without a closing brace
            faults.append((first, f"the entry {key} is not closed at the end of the file"))
            at = len(text)
        before = f": the entry {key}, which begins on line {first}, is closed before it, on line {line(at - 1)}"


def check(root=ROOT):
    """The number of files and of entries, and the faults, each as "file:line: what is wrong"."""
    files = [*sorted((root / "references").glob("*.bib")), *sorted((root / "ledger").glob("*.bib"))]
    count, faults, defined = 0, [], {}
    for path in files:
        name = path.relative_to(root).as_posix()
        keys, found = read(path.read_text(encoding="utf-8"))
        count += len(keys)
        if path.parent.name == "references":
            for line, key in keys:
                place = defined.setdefault(key.lower(), f"{name}:{line}")
                if place != f"{name}:{line}":
                    found.append((line, f"the key {key} is already defined at {place}"))
        faults += [f"{name}:{line}: {what}" for line, what in sorted(found)]
    return len(files), count, faults


def main():
    files, count, faults = check()
    for fault in faults:
        print(fault)
    if faults:
        sys.exit(f"Faults in the .bib files (latex/tools/bibliography.py): {len(faults)}")
    print(f"The {count} entries of the {files} .bib files are closed, and no key is defined twice in references/")


if __name__ == "__main__":
    main()
