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
    takes the first that has room. A block is never given to another part, and
    the blocks 0-8 of the former parts to none.

A page is cited by a tag of another kind, its code and keyword, as in
05C35+triangle-removal-lemma, which is computed and not kept in the file
(page_tags.py); its four-character tag forwards there.

Open branches are compared with each other by tag_preflight.py, before they are merged.

Usage:
    python3 tools/tags.py assign    # give every new \\label a tag (appends)
    python3 tools/tags.py check     # fail if some \\label has no tag, if an
                                    # item has two labels, if two items (in
                                    # any parts) have the same label, if
                                    # latex/tags gives one tag to two labels or
                                    # two tags to one label (as when work on the
                                    # same block, done in parallel, is merged),
                                    # if a tag is malformed or lies in a block
                                    # that no part owns, or if the tag blocks or
                                    # the registration of the parts are wrong, or
                                    # if the label of a page gives it no tag, two
                                    # pages have the same keyword, or
                                    # latex/page-keywords.tsv or
                                    # legacy/page-tags.tsv is wrong
    python3 tools/tags.py check --base REV
                                    # also fail unless latex/tags begins with
                                    # its lines at the commit REV, unchanged and
                                    # in order, and each tag added since REV is
                                    # in the block of its label's part (the
                                    # build: REV is the base of the pull
                                    # request, or main before the push), and
                                    # each tag of a page at REV still names a
                                    # page (legacy/page-tags.tsv)
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import layout
import page_tags

ROOT = Path(__file__).resolve().parent.parent
TAGS = ROOT / "tags"
MAIN = ROOT / layout.MAIN
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# The blocks of the nine former parts (2 December 2026), whose tags keep naming their
# items: no area is given one. 0 is also the block of the front matter (block_of).
LEGACY = tuple("012345678")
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


def parse_tags(text, name="latex/tags"):
    """(tag, label) for each line of a text of latex/tags, but blank lines and comments."""
    pairs = []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if line and not line.startswith("#"):
            fields = line.split()
            if len(fields) != 2:
                sys.exit(f"{name}:{n}: a line holds a tag and a label: {line!r}")
            pairs.append((fields[0], fields[1]))
    return pairs


def read_tags():
    return parse_tags(TAGS.read_text(encoding="utf-8")) if TAGS.exists() else []


def malformed_tags(pairs):
    """The tags that are not four characters, digits and capital letters."""
    return [tag for tag, _ in pairs if len(tag) != 4 or any(c not in ALPHABET for c in tag)]


def block_of_tag(tag):
    """The block a tag lies in: its first character, or its first two under Z."""
    return tag[:2] if tag.startswith("Z") else tag[:1]


def ledger_at(rev):
    """The lines of latex/tags at the commit rev (none if the file did not exist yet)."""
    def git(*args):
        return subprocess.run(["git", "-C", str(layout.ROOT), *args], capture_output=True,
                              text=True, encoding="utf-8")
    path = TAGS.relative_to(layout.ROOT).as_posix()
    if git("rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").returncode:
        sys.exit(f"tags.py check --base {rev}: no such commit in this clone (fetch it)")
    if git("cat-file", "-e", f"{rev}:{path}").returncode:
        return []
    shown = git("show", f"{rev}:{path}")
    if shown.returncode:
        sys.exit(f"tags.py check --base {rev}: {shown.stderr.strip()}")
    return shown.stdout.splitlines()


def ledger_errors(old, new):
    """What breaks the rule that latex/tags is append-only, given its lines at the base
    (old) and now (new): the lines of the base must begin the file, unchanged and in
    order. Only the first difference is reported."""
    for n, line in enumerate(old, 1):
        if n > len(new):
            return [f"latex/tags has {len(new)} lines, against {len(old)} at the base: "
                    f"its lines {n}-{len(old)} were dropped"]
        if new[n - 1] != line:
            if line in new[n:]:
                return [f"latex/tags:{n}: lines were inserted before the line {line!r} of the "
                        "base; new lines go at the end"]
            return [f"latex/tags:{n}: the line {line!r} of the base was changed or dropped "
                    f"(the file now has {new[n - 1]!r} there)"]
    return []


def new_tag_errors(old_pairs, pairs, where, blocks=None):
    """What is wrong with the tags added since the base, the tags of pairs that old_pairs
    does not have: each must name a label that an entry defines and begin with a block
    of that entry's part (the front matter's: 0), as tags.py assign gives them. They are
    not published yet, so their lines can be dropped. where: {label: stem}; blocks: the
    blocks of the parts, if not those of layout.py here (block_of)."""
    owned = layout.BLOCK if blocks is None else blocks
    old = {tag for tag, _ in old_pairs}
    errors = []
    for tag, label in pairs:
        if tag in old:
            continue
        stem = where.get(label)
        part = layout.part_of(stem) if stem else None
        if stem is None:
            errors.append(f"latex/tags: the new tag {tag} names {label}, which no page "
                          "defines; drop its line")
        elif part and part not in owned:
            errors.append(f"latex/tags: the new tag {tag} of {label} is in {part}, which has no "
                          "tag block: it is not in latex/tools/layout.py (PARTS)")
        elif not tag.startswith(block_of(stem, owned)):
            errors.append(f"latex/tags: the new tag {tag} of {label} is not in the block of "
                          f"{layout.part_of(stem) or 'the front matter'} "
                          f"({', '.join(block_of(stem, owned))}); drop its line and run tools/tags.py assign")
    return errors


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


def block_of(stem, blocks=None):
    """The tag blocks of an entry, as prefixes: its part's, or ("0",) for the front matter.
    blocks: {part: blocks} of another commit, if not those of layout.py here."""
    return (layout.BLOCK if blocks is None else blocks).get(layout.part_of(stem) or "", ("0",))


def registered_blocks():
    """(part, blocks) for each line of layout.PARTS, a part registered twice included
    (layout.BLOCK, a dict, keeps only its last line)."""
    return [(slug, (block,) if isinstance(block, str) else tuple(block))
            for slug, _, block in layout.PARTS]


def block_errors(blocks=None):
    """What is wrong with the tag blocks of layout.PARTS: a part registered twice or with
    no block, a block that is not one character or Z and a second one, a block of the
    former parts (0-8), a block given to two parts, or a block under Z beside Z itself,
    which would share its tags. blocks: (part, blocks) pairs, or a dict."""
    blocks = registered_blocks() if blocks is None else blocks
    errors, owner, seen = [], {}, set()
    for slug, prefixes in (blocks.items() if isinstance(blocks, dict) else blocks):
        if slug in seen:
            errors.append(f"{slug}: registered twice in latex/tools/layout.py (PARTS); keep one line")
            continue
        seen.add(slug)
        if not prefixes:
            errors.append(f"{slug}: no tag block")
        for p in prefixes:
            if not (len(p) == 1 and p in ALPHABET and p != "Z"
                    or len(p) == 2 and p[0] == "Z" and p[1] in ALPHABET):
                errors.append(f"{slug}: the tag block {p!r} is neither one character "
                              "(0-9, A-Y) nor Z and one character (Z0 ... ZZ)")
            elif p in LEGACY:
                errors.append(f"{slug}: the tag block {p} is reserved: 0 is the block of the "
                              "front matter, and 0-8 were those of the former parts, whose "
                              "tags keep naming their items")
            if p in owner:
                errors.append(f"{slug}: the tag block {p} is also the block of {owner[p]}")
            owner.setdefault(p, slug)
    return errors


def stray_blocks(pairs, blocks=None):
    """{block: number of tags} for each block that holds tags in latex/tags but belongs
    to no part of layout.PARTS and to none of the former parts (0-8): its part has lost
    it, as when a part is given another block, and it could be given to a new part,
    which would assign again tags that pages already use."""
    blocks = registered_blocks() if blocks is None else blocks
    owned = {p for _, prefixes in (blocks.items() if isinstance(blocks, dict) else blocks)
             for p in prefixes} | set(LEGACY)
    return dict(Counter(block_of_tag(t) for t, _ in pairs if block_of_tag(t) not in owned))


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
    args = sys.argv[1:]
    cmd = args.pop(0) if args else "check"
    base = None
    if cmd == "check" and len(args) == 2 and args[0] == "--base":
        base = args[1]
    elif args:
        sys.exit(__doc__)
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
        malformed = malformed_tags(pairs)
        if malformed:
            print("latex/tags has tags that are not four digits and capital letters:",
                  ", ".join(malformed))
        stray = stray_blocks(pairs)
        for block, n in stray.items():
            print(f"latex/tags has {n} tags in the block {block}, which no part of "
                  "latex/tools/layout.py (PARTS) owns: give it back to the part of those tags "
                  "(a block is never given to another part)")
        now, former = page_tags.current(), page_tags.read_former()
        wrong = (block_errors() + layout.registration_errors() + page_tags.errors(now, former)
                 + page_tags.keyword_errors(now))
        for line in wrong:
            print(line)
        grown = fresh = lost = []
        if base:
            old = ledger_at(base)
            grown = ledger_errors(old, TAGS.read_text(encoding="utf-8").splitlines()
                                  if TAGS.exists() else [])
            for line in grown:
                print(line)
            if grown:
                print(f"latex/tags is append-only: take its version of {base} "
                      f"(git checkout {base} -- latex/tags), then run tools/tags.py assign, "
                      "which appends tags for the labels left without one")
            old_pairs = parse_tags("\n".join(old), f"latex/tags at {base}")
            fresh = new_tag_errors(old_pairs, pairs, dict(labels_in_order()))
            for line in fresh:
                print(line)
            lost = page_tags.lost(*page_tags.at(base), now, former)
            for line in lost:
                print(line)
        if (doubled or missing or twice or shared or retagged or malformed or stray or wrong
                or grown or fresh or lost):
            sys.exit(1)
        kept = (f"; it begins with the {len(old_pairs)} tags of {base} and adds "
                f"{len(pairs) - len(old_pairs)}" if base else "")
        print(f"All labels have tags ({len(pairs)} tags){kept}. {len(now)} pages have tags with a "
              f"keyword; {len(former)} former tags of pages forward.")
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
