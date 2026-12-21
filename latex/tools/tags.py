#!/usr/bin/env python3
"""Permanent tags for the LaTeX version of the encyclopaedia.

The file ``latex/tags`` maps permanent tags to LaTeX labels, one pair per line:

    0001 sec:about
    0002 sec:flows
    ...

Rules (also stated in AGENTS.md):
  * The file is append-only. Never edit, reorder, reuse or delete a line.
  * A tag keeps pointing to its item even if the label's item moves, is
    renumbered or reworded. If an item is removed for good, keep its line: the
    tag page will say the item no longer exists.
  * Tags are four characters, digits and capital letters, assigned in order
    within the block of the entry's part: a tag begins with its block, one
    character (A...) or, under Z, two (Z0 ... ZZ) (latex/tools/layout.py), so work
    on different parts never assigns the same tag. A part with several blocks
    takes the first that has room.

Usage:
    python3 tools/tags.py assign    # give every new \\label a tag (appends)
    python3 tools/tags.py check     # fail if some \\label has no tag, if an
                                    # item has two labels, if two items (in
                                    # any parts) have the same label, or if
                                    # latex/tags gives one tag to two labels or
                                    # two tags to one label (as when work on the
                                    # same block, done in parallel, is merged)
"""
import re
import sys
from pathlib import Path

import layout

ROOT = Path(__file__).resolve().parent.parent
TAGS = ROOT / "tags"
MAIN = ROOT / layout.MAIN
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
# A \label names the last item opened before it: a section, an environment, an
# \item or a line of a displayed equation.
ITEM_OR_LABEL_RE = re.compile(r"\\label\{([^}]+)\}|\\begin\{[^}]+\}|"
                              r"\\(?:(?:sub)*section|paragraph|item)(?![A-Za-z])|\\\\")
INPUT_RE = re.compile(r"^\s*\\input\{([^}]+)\}", re.M)


def to_tag(n: int) -> str:
    s = ""
    for _ in range(4):
        n, r = divmod(n, 36)
        s = ALPHABET[r] + s
    return s


def from_tag(t: str) -> int:
    n = 0
    for ch in t:
        n = 36 * n + ALPHABET.index(ch)
    return n


def read_tags():
    pairs = []
    if TAGS.exists():
        for line in TAGS.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                tag, label = line.split()
                pairs.append((tag, label))
    return pairs


def tags_used_twice(pairs):
    """{tag: labels} for each tag that latex/tags gives to more than one label."""
    by_tag = {}
    for tag, label in pairs:
        by_tag.setdefault(tag, []).append(label)
    return {tag: labels for tag, labels in by_tag.items() if len(labels) > 1}


def labels_tagged_twice(pairs):
    """{label: tags} for each label that latex/tags gives more than one tag."""
    by_label = {}
    for tag, label in pairs:
        by_label.setdefault(label, []).append(tag)
    return {label: tags for label, tags in by_label.items() if len(tags) > 1}


def entry_files():
    """(stem, path) of every entry file, in document order (latex/tools/layout.py)."""
    return [(stem, ROOT / "entries" / f"{stem}.tex") for stem in layout.stems(ROOT)]


def labels_in_order():
    """(label, stem) in document order."""
    out = []
    for stem, path in entry_files():
        out += [(label, stem) for label in LABEL_RE.findall(path.read_text(encoding="utf-8"))]
    return out


def block_of(stem):
    """The tag blocks of an entry, as prefixes: its part's, or ("0",) for the front matter."""
    return layout.BLOCK.get(layout.part_of(stem) or "", ("0",))


def block_errors(blocks=None):
    """What is wrong with the tag blocks of layout.PARTS: a block that is not one
    character or Z and a second one, a block given to two parts, or a block under Z
    beside Z itself, which would share its tags."""
    blocks = layout.BLOCK if blocks is None else blocks
    errors, owner = [], {}
    for slug, prefixes in blocks.items():
        for p in prefixes:
            if not (len(p) == 1 and p in ALPHABET and p != "Z"
                    or len(p) == 2 and p[0] == "Z" and p[1] in ALPHABET):
                errors.append(f"{slug}: the tag block {p!r} is neither one character "
                              "(0-9, A-Y) nor Z and one character (Z0 ... ZZ)")
            if p in owner:
                errors.append(f"{slug}: the tag block {p} is also the block of {owner[p]}")
            owner.setdefault(p, slug)
    return errors


def next_tag(prefixes, used):
    """The next free tag of a part whose blocks are these prefixes: one after the last
    tag of the first block with room. A block is full when its last tag is used."""
    for p in prefixes:
        last = max((t for t in used if t.startswith(p)), default=None)
        n = from_tag(p.ljust(4, "0")) if last is None else from_tag(last) + 1
        if n <= from_tag(p.ljust(4, "Z")):
            return to_tag(n)
    sys.exit(f"The tag blocks {', '.join(prefixes)} are full: give the area another "
             "block in latex/tools/layout.py (PARTS)")


def items_with_two_labels():
    """Groups of labels that name the same item. plasTeX keeps only the last label
    of an item: a \\uses of another one is lost, so the dependency silently drops out
    of the proof trees, and the other label's tag never gets a page."""
    groups = []
    for _, path in entry_files():
        text = re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8"))
        current = []
        for m in ITEM_OR_LABEL_RE.finditer(text):
            if not m.group(1):
                current = []
                continue
            current.append(m.group(1))
            if len(current) == 2:
                groups.append((path.name, text[:m.start()].count("\n") + 1, current))
    return groups


def labels_used_twice():
    """Labels defined by more than one item, in any parts: LaTeX keeps the last one,
    so every reference to the others silently points to the wrong statement."""
    seen = {}
    for label, stem in labels_in_order():
        seen.setdefault(label, []).append(stem)
    return {label: stems for label, stems in seen.items() if len(stems) > 1}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    pairs = read_tags()
    known = {label for _, label in pairs}
    missing = [(l, stem) for l, stem in labels_in_order() if l not in known]
    if cmd == "check":
        doubled = items_with_two_labels()
        for name, line, labels in doubled:
            print(f"{name}:{line}: one item has the labels {', '.join(labels)}; keep one")
        twice = labels_used_twice()
        for label, stems in twice.items():
            print(f"The label {label} is defined in {', '.join(stems)}; rename all but one")
        if missing:
            print("Labels without a tag:", ", ".join(l for l, _ in missing))
            print("Run: python3 tools/tags.py assign")
        shared = tags_used_twice(pairs)
        for tag, labels in shared.items():
            print(f"latex/tags gives the tag {tag} to {', '.join(labels)}: keep the line that a "
                  "published page uses and give the others new tags (drop their lines, then "
                  "run tools/tags.py assign)")
        retagged = labels_tagged_twice(pairs)
        for label, tags in retagged.items():
            print(f"latex/tags gives the label {label} the tags {', '.join(tags)}; keep one")
        wrong = block_errors()
        for line in wrong:
            print(line)
        if doubled or missing or twice or shared or retagged or wrong:
            sys.exit(1)
        print(f"All labels have tags ({len(pairs)} tags).")
        return
    if cmd != "assign":
        sys.exit(__doc__)
    # A new tag begins with one of its part's blocks (block_of, next_tag).
    wrong = block_errors()
    if wrong:
        sys.exit("\n".join(wrong))
    used = {t for t, _ in pairs}
    new_lines = []
    for label, stem in missing:
        tag = next_tag(block_of(stem), used)
        used.add(tag)
        new_lines.append(f"{tag} {label}")
    if new_lines:
        header = "" if TAGS.exists() else (
            "# Permanent tags: TAG LABEL. Append-only; never edit or delete lines.\n")
        with TAGS.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write(header + "\n".join(new_lines) + "\n")
    print(f"Assigned {len(new_lines)} new tag(s); {len(pairs) + len(new_lines)} in total.")


if __name__ == "__main__":
    main()
