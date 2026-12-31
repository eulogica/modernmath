#!/usr/bin/env python3
"""Compare the permanent tags of branches that are not merged yet.

Two branches made from the same commit take the same next tags of a block, and each
passes tags.py check on its own. This program compares them before one is integrated. It
reads commits with git, so it needs no checkout, no network and no package, and it runs no
code of the branches. It writes nothing, unless --write-ledger names a file.

Usage (the refs must be in this clone: fetch them first):
    python3 latex/tools/tag_preflight.py --base origin/main --candidate REF [--name '#619']
        [--candidate-base REF]            # the branch it is stacked on; default: --base
        [--sibling NAME REF [BASE]] ...   # branches to integrate before it, in that order
        [--certificates origin/formal-data]
        [--expect STATE] [--json] [--write-ledger FILE]

What a branch adds is what its latex/tags has and that of its merge base with its own BASE
has not. A branch stacked on another names that one as BASE, and comes after it. The
branches are then added to --base one after the other, as they would be merged, and each
is compared with all that came before.

It finds lines of the base that were changed, moved or dropped, malformed and repeated
lines, a tag of two labels, a label of two tags, a label defined twice, a new tag outside
the block of its area or of a label that no page defines, a label without a tag, full or
doubly given blocks, and certificates that disagree with the file. A pair that two branches
share is one of three things: *inherited*, if it lies in a common ancestor; *copied*, if
it does not but names the same text in both, as after a squash merge; or two definitions
that happen to have the same label and tag, which is an error.

For each tag that is taken it gives the one that tags.py assign would give now. This is a
forecast: only the integration of the branch, on the latest base, gives a tag for good. The
line "state" is a digest of the base, the branches in their order, their files and the
certificates. --expect STATE fails when any of them has changed since.

--write-ledger FILE is the step before tags.py assign in a merge (AGENTS.md, "Permanent
tags"). It writes the file of the base, byte for byte, and after it the lines that the
candidate adds, in their order, but those whose tag is taken. It takes one candidate and no
sibling, needs --certificates, and writes nothing if anything else is wrong.

Exit status: 0 if nothing is wrong (or the ledger was written), 1 if something is, 2 if the
input does not allow an answer.
"""
import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from functools import cached_property, lru_cache
from pathlib import Path

import layout
import tags

sys.path.insert(0, str(layout.ROOT / "formal" / "tools"))
import certificate_checks  # noqa: E402

LEDGER = "latex/tags"
SOURCES = (LEDGER, f"latex/{layout.MAIN}", "latex/entries", "latex/tools/layout.py")
ENVIRONMENT = re.compile(r"\\(begin|end)\{([^}]+)\}")
# What --write-ledger mends: the line of the candidate is dropped, and the label keeps the
# tag that it has at the base or gets a new one from tags.py assign.
MENDED = {"tag-collision", "same-item-retagged"}


class Incomplete(Exception):
    """The input does not allow an answer."""


def git(root, *args, data=None, codes=(0,)):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    done = subprocess.run(["git", "-C", str(root), *args], input=data, capture_output=True, env=env)
    if done.returncode not in codes:
        raise Incomplete(f"git {args[0]}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


class Clone:
    """The commits of a clone, each file read once."""

    def __init__(self, root):
        self.root, self.blobs = root, {}
        if git(root, "rev-parse", "--is-shallow-repository").strip() == b"true":
            raise Incomplete("this clone is shallow, so merge bases can be wrong: git fetch --unshallow")
        self.commit = lru_cache(None)(lambda sha: Commit(self, sha))
        self.resolve, self.common = lru_cache(None)(self._resolve), lru_cache(None)(self._common)

    def _resolve(self, ref):
        sha = git(self.root, "rev-parse", "--verify", "--quiet", "--end-of-options",
                  f"{ref}^{{commit}}", codes=(0, 1, 128)).decode().strip()
        if not sha:
            raise Incomplete(f"{ref}: no such commit in this clone (fetch it)")
        return sha

    def _common(self, a, b):
        """The best common ancestors of two commits."""
        if a == b:
            return [a]
        return git(self.root, "merge-base", "--all", a, b, codes=(0, 1)).decode().split()

    def files(self, sha, *paths):
        """{path: contents} of the files under these paths at a commit."""
        found = {}
        for line in git(self.root, "ls-tree", "-r", "-z", sha, "--", *paths).split(b"\0"):
            if line:
                meta, path = line.split(b"\t", 1)
                found[path.decode("utf-8")] = meta.split()[2]
        need = list(dict.fromkeys(b for b in found.values() if b not in self.blobs))
        out, i = git(self.root, "cat-file", "--batch", data=b"".join(b + b"\n" for b in need)), 0
        for blob in need:  # "<id> blob <size>\n<contents>\n" for each, in the same order
            end = out.index(b"\n", i)
            head = out[i:end].split()
            if len(head) != 3:
                raise Incomplete(f"the object {blob.decode()} of {sha[:12]} is not in this clone")
            size = int(head[2])
            self.blobs[blob] = out[end + 1:end + 1 + size]
            i = end + size + 2
        return {path: self.blobs[blob] for path, blob in found.items()}


class Commit:
    """latex/tags, the labels of the entries and the blocks of the areas at a commit."""

    def __init__(self, clone, sha):
        self.clone, self.sha = clone, sha

    @cached_property
    def files(self):
        return self.clone.files(self.sha, *SOURCES)

    def text(self, path):
        if path not in self.files:
            raise Incomplete(f"{self.sha[:12]} has no {path}")
        try:
            return self.files[path].decode("utf-8")
        except UnicodeDecodeError as error:
            raise Incomplete(f"{self.sha[:12]}: {path} is not UTF-8 ({error})")

    @cached_property
    def raw(self):
        self.text(LEDGER)
        return self.files[LEDGER]

    @cached_property
    def digest(self):
        return hashlib.sha256(self.raw).hexdigest()

    @cached_property
    def rows(self):
        """(line number, tag, label) of latex/tags; self.unread holds the lines that are not pairs."""
        self.unread, out = [], []
        for n, line in enumerate(self.text(LEDGER).splitlines(), 1):
            try:
                out += [(n, *pair) for pair in tags.parse_tags(line)]
            except SystemExit:
                self.unread.append((n, line))
        return out

    @cached_property
    def pairs(self):
        return {(tag, label) for _, tag, label in self.rows}

    @cached_property
    def parts(self):
        """(area, blocks) for each line of layout.PARTS, read without running the file."""
        for node in ast.parse(self.text("latex/tools/layout.py")).body:
            if isinstance(node, ast.Assign) and [getattr(t, "id", "") for t in node.targets] == ["PARTS"]:
                return [(slug, (block,) if isinstance(block, str) else tuple(block))
                        for slug, _, block in ast.literal_eval(node.value)]
        raise Incomplete(f"{self.sha[:12]}: latex/tools/layout.py has no list PARTS")

    @cached_property
    def labels(self):
        """(label, stem) in document order, as tags.labels_in_order gives them."""
        return [(label, stem) for stem in layout.stems_of(lambda name: self.text(f"latex/{name}"))
                for label in tags.LABEL_RE.findall(self.text(layout.tex_rel(stem)))]

    @cached_property
    def definitions(self):
        """{label: how often each entry defines it}."""
        out = {}
        for label, stem in self.labels:
            out.setdefault(label, Counter())[stem] += 1
        return out

    def place(self, label):
        """Where a label is defined, as path:line, or None."""
        for stem in self.definitions.get(label, ()):
            text = self.text(layout.tex_rel(stem))
            line = text[:text.index(f"\\label{{{label}}}")].count("\n") + 1
            return f"{layout.tex_rel(stem)}:{line}"
        return None

    def item(self, label):
        """The text of what a label names, but for its spacing: the innermost environment
        around it, or its line, as for a section. None if no entry defines it."""
        for stem in self.definitions.get(label, ()):
            text, opened = self.text(layout.tex_rel(stem)), []
            at = text.index(f"\\label{{{label}}}")
            for m in ENVIRONMENT.finditer(text):
                if m.group(1) == "begin":
                    opened.append(m.start())
                elif opened:
                    start = opened.pop()
                    if start < at < m.start():  # the first to close around the label
                        return " ".join(text[start:m.end()].split())
            return " ".join(text[text.rfind("\n", 0, at) + 1:].split("\n", 1)[0].split())
        return None


def prefix_errors(old, new):
    """tags.ledger_errors for the files of two commits, and what lines do not show."""
    errors = tags.ledger_errors(old.text(LEDGER).splitlines(), new.text(LEDGER).splitlines())
    if not errors and not new.raw.startswith(old.raw):
        errors = ["latex/tags: the lines of the base have other line endings or spaces now"]
    return errors


class Preflight:
    def __init__(self, clone, base, certificates=None):
        self.clone, self.findings, self.notes, self.known = clone, [], [], set()
        sha = clone.resolve(base)
        self.base = clone.commit(sha)
        self.steps = [dict(name="base", ref=base, head=sha)]
        self.owner, self.tag_of, self.seen = {}, {}, set(self.base.pairs)
        for tag, label in self.base.pairs:
            self.owner[tag] = (label, self.steps[0])
            self.tag_of[label] = tag
        self.defined = dict(self.base.definitions)
        self.blocks = dict(self.base.parts)
        self.certified, self.certificates = set(), None
        self.forecast, self.kept = [], b""
        self.own_errors(self.steps[0], self.base, set())
        if certificates:
            self.read_certificates(certificates)

    def report(self, kind, step, reason, action, **more):
        key = (kind, more.get("tag"), more.get("label"), None if more.get("tag") or more.get("label") else reason)
        if key not in self.known:  # a branch does not answer for what it inherited
            self.known.add(key)
            self.findings.append(dict(kind=kind, owner=step["name"], base=step.get("merge_base"),
                                      head=step["head"], **more, reason=reason, action=action))

    def read_certificates(self, ref):
        """The certificates must agree with latex/tags at the base, tag, label and file name
        alike. A pair that is only on a branch and has a certificate is never dropped."""
        sha = self.clone.resolve(ref)
        self.certificates = sha
        step = dict(name="certificates", head=sha)
        files = {p: raw for p, raw in self.clone.files(sha, "certificates").items() if p.endswith(".json")}
        if not files:
            raise Incomplete(f"{ref} has no certificate in certificates/")
        for path, raw in files.items():
            try:
                c = json.loads(raw, object_pairs_hook=certificate_checks.unique_object)
                tag, label = c["tag"], c["label"]
                certificate_checks.require(path == f"certificates/{tag}.json",
                                           f"the certificate in {path} is for the tag {tag}")
                if tag in self.owner or label in self.tag_of:
                    certificate_checks.bind_tag(self.base.text(LEDGER), tag, label)
                self.certified.add((tag, label))
            except (ValueError, KeyError, TypeError) as error:
                self.report("certificate-identity", step, f"{path}: {error}",
                            "never edit a signed certificate: find out which of the two is wrong, and "
                            "ask the editor whether a new one is to be issued", path=path)

    def own_errors(self, step, commit, old):
        """What is wrong with a commit by itself; old: the pairs of its merge base."""
        fix = "correct the line on this branch; a line of main stays as it is"
        line_of = {(tag, label): n for n, tag, label in commit.rows}
        pairs = [(tag, label) for _, tag, label in commit.rows]
        for n, line in commit.unread:  # set by rows, above
            self.report("malformed", step, f"{LEDGER}:{n} does not hold a tag and a label: {line!r}", fix)
        for tag in tags.malformed_tags(pairs):
            self.report("malformed", step, f"the tag {tag} is not four digits and capital letters", fix, tag=tag)
        for (tag, label), n in Counter(pairs).items():
            if n > 1:
                self.report("duplicate-line", step, f"{LEDGER} has the line of {tag} {n} times",
                            "keep the first", tag=tag, label=label)
        for tag, labels in tags.tags_used_twice(sorted(set(pairs))).items():
            self.report("tag-reuse", step, f"{LEDGER} gives {tag} to {', '.join(labels)}",
                        "keep the published line, drop the others and run tags.py assign", tag=tag)
        for label, found in tags.labels_tagged_twice(sorted(set(pairs))).items():
            self.report("label-retagged", step, f"{LEDGER} gives {label} the tags {', '.join(found)}",
                        "keep the published line and drop the others", label=label)
        for label, stems in commit.definitions.items():
            if sum(stems.values()) > 1:
                self.report("duplicate-definition", step, f"{label} is defined in {', '.join(stems.elements())}",
                            "rename all but the published one, in both versions", label=label)
        for error in tags.block_errors(commit.parts):
            self.report("block", step, error, "correct PARTS in latex/tools/layout.py")
        for block, n in tags.stray_blocks(pairs, commit.parts).items():
            self.report("block", step, f"{n} tags lie in the block {block}, which no area owns",
                        "give it back to the area of those tags")
        where = dict(commit.labels)
        for tag, label in pairs:
            if (tag, label) not in old and step["name"] != "base":
                for error in tags.new_tag_errors([], [(tag, label)], where, dict(commit.parts)):
                    self.report("wrong-block" if label in where else "missing-label", step, error,
                                "correct it on this branch, then run tags.py assign", tag=tag, label=label,
                                path=f"{LEDGER}:{line_of[tag, label]}", defined=commit.place(label))
        tagged = {label for _, label in pairs}
        for label in dict.fromkeys(label for label, _ in commit.labels if label not in tagged):
            self.report("untagged-label", step, f"{label} has no tag", "run tags.py assign on this branch",
                        label=label, defined=commit.place(label))

    def add(self, name, ref, base_ref=None):
        """Integrate a branch, after the base and the branches already added."""
        clone, sha = self.clone, self.clone.resolve(ref)
        parent = clone.resolve(base_ref) if base_ref else self.base.sha
        common = clone.common(parent, sha)
        if len(common) != 1:
            raise Incomplete(f"{name}: {len(common)} merge bases of {ref} and {base_ref or 'the base'}; "
                             "name as its base the commit that it was made from")
        head, own = clone.commit(sha), clone.commit(common[0])
        step = dict(name=name, ref=ref, head=sha, base=parent, merge_base=own.sha,
                    contains_base=clone.common(self.base.sha, sha) == [self.base.sha])
        for error in prefix_errors(own, head):
            self.report("altered-prefix", step, error, f"take {LEDGER} of the base, then run tags.py assign")
        if own.sha in clone.common(own.sha, self.base.sha):
            for error in prefix_errors(own, self.base):
                self.report("altered-prefix", self.steps[0], f"{error} (since {own.sha[:12]})",
                            "a published line never changes: put it back on the base first")
        elif own.pairs - self.seen:
            tag, label = min(own.pairs - self.seen)
            raise Incomplete(f"{name} is stacked on {own.sha[:12]}, {len(own.pairs - self.seen)} of whose tags "
                             f"(such as {tag} {label}) are neither at the base nor on a branch before it: "
                             "give its parent first, with --sibling")
        self.own_errors(step, head, own.pairs)
        self.compare(step, head, own)
        self.merge_definitions(step, head, own)
        self.merge_blocks(step, head, own)
        self.assign(step, head)
        self.steps.append(step)
        self.seen |= head.pairs

    def compare(self, step, head, own):
        """The lines that a branch adds, against all that came before it."""
        inherited = set().union(*(self.clone.commit(c).pairs for e in self.steps
                                  for c in self.clone.common(e["head"], step["head"])))
        rows = {n: (tag, label) for n, tag, label in head.rows}
        skip, kept, count = len(own.text(LEDGER).splitlines()), [], Counter()
        self.moving = {}  # label: the tag that it loses
        taken = {tag for tag, label in rows.values() if tag in self.owner and (tag, label) not in inherited}
        used, done = self.uses(taken, own, head), set()
        for n, line in enumerate(head.text(LEDGER).splitlines(keepends=True), 1):
            pair = rows.get(n)
            if pair is None:
                kept += [line] if n > skip else []
                continue
            if pair in own.pairs or pair in done:  # own_errors tells of a line that is repeated
                continue
            done.add(pair)
            count["added"] += 1
            tag, label = pair
            about = dict(tag=tag, label=label, path=f"{LEDGER}:{n}", defined=head.place(label))
            if pair in inherited:
                count["inherited"] += 1
            elif label in self.tag_of:
                holder = self.owner[self.tag_of[label]][1]
                there = self.clone.commit(holder["head"])
                same = there.item(label) is not None and there.item(label) == head.item(label)
                about.update(accepted_tag=self.tag_of[label], accepted_owner=holder["name"],
                             accepted_defined=there.place(label))
                if pair in self.seen and same:
                    count["copied"] += 1
                elif pair in self.seen:
                    self.report("independent-definitions", step, f"{holder['name']} has the line {tag} {label} "
                                "too, but neither has it from the other, and their texts differ",
                                "if they are one item, merge the branch of the one into the other; if not, "
                                "rename the label of this branch, in both versions", **about)
                elif same and pair not in self.certified and tag not in used:
                    self.report("same-item-retagged", step, f"{label} has the tag {self.tag_of[label]} of "
                                f"{holder['name']}, for the same text", f"drop the line of {tag}", **about)
                else:
                    self.report("label-conflict", step, f"{label} has the tag {self.tag_of[label]} of {holder['name']}"
                                + (", for the same text, but this one is in use" if same else ", for another text"),
                                "find out which tag is published" if same else "two items cannot share a label: rename "
                                "that of this branch, in both versions, or merge the two items", **about)
                    self.owner.setdefault(tag, (label, step))  # its item keeps it under another label
            elif tag in self.owner:
                other, holder = self.owner[tag]
                about.update(accepted_label=other, accepted_owner=holder["name"],
                             accepted_defined=self.clone.commit(holder["head"]).place(other))
                if pair in self.certified or tag in used:
                    self.report("binding-in-use", step, f"{tag} names {other} ({holder['name']}), but "
                                + (f"a certificate gives it to {label}" if pair in self.certified else
                                   f"this branch also cites it in {', '.join(used[tag])}"),
                                "do not change either tag before each use has been looked at", **about)
                else:
                    self.report("tag-collision", step, f"{tag} names {other} ({holder['name']})",
                                "when this branch is integrated, drop its line and run tags.py assign", **about)
                    self.moving[label] = tag
            else:
                self.owner[tag], self.tag_of[label] = (label, step), tag
                kept.append(line)
        step.update({k: count[k] for k in ("added", "inherited", "copied")})
        self.kept = "".join(kept).encode("utf-8")

    def uses(self, taken, own, head):
        """{tag: places} where the branch cites one of these tags outside latex/tags."""
        out, path, n = {}, None, 0
        if not taken:
            return out
        word = re.compile(rb"(?<![0-9A-Za-z])(" + "|".join(sorted(taken)).encode() + rb")(?![0-9A-Za-z])")
        for line in git(self.clone.root, "diff", "-U0", "--no-color", "--no-ext-diff", "--no-textconv",
                        "--no-renames", own.sha, head.sha, "--", ".", f":(exclude){LEDGER}").split(b"\n"):
            if line.startswith(b"+++ "):
                path = line[6:].decode("utf-8", "replace").strip()
            elif line.startswith(b"@@"):
                n = int(re.search(rb"\+(\d+)", line).group(1)) - 1
            elif line.startswith(b"+"):
                n += 1
                for tag in dict.fromkeys(word.findall(line[1:])):
                    out.setdefault(tag.decode(), []).append(f"{path}:{n}")
        return out

    def merge_definitions(self, step, head, own):
        """The entries that define each label once the branch is merged: one at most."""
        told = {f.get("label") for f in self.findings if f["kind"] == "label-conflict"}
        for label in sorted(head.definitions.keys() | own.definitions.keys()):
            old, new = own.definitions.get(label, Counter()), head.definitions.get(label, Counter())
            if old == new:
                continue
            before = self.defined.get(label, Counter())
            after = (before - (old - new)) | (new - old)
            if sum(after.values()) > 1 and label not in told:
                self.report("duplicate-definition", step, f"{label} would be defined in "
                            f"{', '.join(after.elements())}", "rename that of this branch, in both versions, "
                            "or keep one of the two items", label=label, defined=head.place(label))
            self.defined[label] = after

    def merge_blocks(self, step, head, own):
        """The blocks of the areas once the branch is merged: a block has one owner for ever."""
        old, new = dict(own.parts), dict(head.parts)
        for part, blocks in new.items():
            if blocks != old.get(part):
                if self.blocks.get(part, blocks) not in (blocks, old.get(part)):
                    self.report("block", step, f"{part} has the blocks {', '.join(self.blocks[part])} before this "
                                f"branch, which gives it {', '.join(blocks)}", "keep the first")
                for block in blocks:
                    holder = next((p for p, b in self.blocks.items() if block in b and p != part), None)
                    if holder:
                        self.report("block", step, f"the block {block} of {part} is already that of {holder}",
                                    "give the area the next free block, and its labels new tags")
                self.blocks[part] = blocks

    def assign(self, step, head):
        """The tags that tags.py assign would give now, in document order."""
        used = set(self.owner)
        for label, stem in dict(head.labels).items():
            if label in self.moving:
                try:
                    tag = tags.next_tag(tags.block_of(stem, self.blocks), used)
                except SystemExit as error:
                    self.report("exhausted-block", step, f"no tag is left for {label}: {error}",
                                "give the area another block first", label=label)
                    continue
                used.add(tag)
                self.owner[tag], self.tag_of[label] = (label, step), tag
                self.forecast.append(dict(owner=step["name"], label=label, old=self.moving[label], new=tag))

    def state(self):
        """A digest of all that the answer rests on."""
        rests = [self.certificates] + [[s["head"], s.get("merge_base"), self.clone.commit(s["head"]).digest]
                                       for s in self.steps]
        return hashlib.sha256(json.dumps(rests).encode()).hexdigest()

    def answer(self):
        steps = [dict(s, ledger_sha256=self.clone.commit(s["head"]).digest,
                      tags=len(self.clone.commit(s["head"]).pairs)) for s in self.steps]
        return dict(format=1, status="conflicts" if self.findings else "clean", state=self.state(),
                    certificates=self.certificates, base=steps[0], branches=steps[1:],
                    findings=self.findings, forecast=self.forecast)


def write_ledger(run, path):
    """Write the file of the base and the lines that the candidate keeps, unless more is wrong
    than tags.py assign mends. Whether it did."""
    if any(f["kind"] not in MENDED for f in run.findings):
        return False
    raw = run.base.raw
    Path(path).write_bytes(raw + (b"" if raw.endswith(b"\n") or not run.kept else b"\n") + run.kept)
    return True


def show(answer):
    """The answer in words."""
    b = answer["base"]
    print(f"base {b['ref']} {b['head'][:12]}: {b['tags']} tags")
    for s in answer["branches"]:
        print(f"{s['name']} {s['head'][:12]}, from {s['merge_base'][:12]}: adds {s['added']} tags"
              + "".join(f", {s[k]} of them {k}" for k in ("inherited", "copied") if s[k])
              + ("" if s["contains_base"] else "; it does not contain the base"))
    for f in answer["findings"]:
        print(f"\n{f['owner']}: {f['kind']}" + "".join(f" {f[k]}" for k in ("tag", "label") if f.get(k))
              + "".join(f"\n  {f[k]}" for k in ("path", "defined") if f.get(k))
              + (f"\n  {f['accepted_defined']} ({f['accepted_owner']})" if f.get("accepted_defined") else "")
              + f"\n  {f['reason']}\n  -> {f['action']}")
    if answer["forecast"]:
        print("\nprovisional: what tags.py assign would give now")
        for f in answer["forecast"]:
            print(f"  {f['owner']} {f['label']}: {f['old']} -> {f['new']}")
    kinds = Counter(f["kind"] for f in answer["findings"])
    print("\n" + (", ".join(f"{n} {kind}" for kind, n in kinds.items()) or "nothing is wrong"))
    if not answer["certificates"]:
        print("certificates not checked (--certificates origin/formal-data)")
    print(f"state {answer['state']}")


def main(argv=None, root=layout.ROOT):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base", required=True)
    p.add_argument("--candidate", required=True)
    p.add_argument("--candidate-base")
    p.add_argument("--name", default="candidate")
    p.add_argument("--sibling", nargs="+", action="append", default=[], metavar=("NAME REF", "BASE"))
    p.add_argument("--certificates", metavar="REF")
    p.add_argument("--expect", metavar="STATE")
    p.add_argument("--json", action="store_true")
    p.add_argument("--write-ledger", metavar="FILE")
    args = p.parse_args(argv)
    names = [s[0] for s in args.sibling] + [args.name]
    if any(len(s) not in (2, 3) for s in args.sibling):
        p.error("--sibling takes a name, a ref and, if it is stacked, its base")
    if len(set(names)) < len(names) or {"base", "certificates"} & set(names):
        p.error("each branch needs a name of its own")
    if args.write_ledger and (args.sibling or not args.certificates):
        p.error("--write-ledger takes one candidate, no sibling, and --certificates")
    try:
        run = Preflight(Clone(root), args.base, args.certificates)
        for sibling in args.sibling:
            run.add(*sibling)
        run.add(args.name, args.candidate, args.candidate_base)
        if args.expect and args.expect != run.state():
            run.report("stale", run.steps[0], "the base, a branch, their order or the certificates changed since "
                       f"the state {args.expect}", "do not use that answer; go on from this one")
        answer = run.answer()
        if args.write_ledger:
            answer["written"] = write_ledger(run, args.write_ledger)
    except Incomplete as error:
        if args.json:
            print(json.dumps(dict(format=1, status="incomplete", error=str(error)), indent=1))
        else:
            print(f"tag_preflight.py: {error}", file=sys.stderr)
        return 2
    print(json.dumps(answer, indent=1)) if args.json else show(answer)
    if args.write_ledger:
        print(f"wrote {args.write_ledger}: now run tags.py assign" if answer["written"] else
              f"{args.write_ledger} was not written: more is wrong than tags.py assign mends", file=sys.stderr)
        return int(not answer["written"])
    return int(bool(run.findings))


if __name__ == "__main__":
    sys.exit(main())
