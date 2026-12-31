#!/usr/bin/env python3
"""Check that a merge of formal/links/ keeps what both sides changed.

Branches add records at the end of the same files, so git often stops there, and a conflict
solved by keeping the lines of both sides can lose a field at the seam (a `checked` date, a
`match`) or leave a label twice, of which YAML keeps the last. Such a file still parses. This
program compares the records themselves, by label, link and field:

    python3 formal/tools/links_union.py --ours REV --theirs REV [--base REV] [--merged REV]

The base is the merge base of the two sides unless it is given, and the merge is the files
of this checkout unless --merged names a commit. What only one side changed must be in the
merge as that side has it, and what neither changed must be as it was. What both changed in
different ways is listed for an editor to decide. It writes nothing.

Exit status: 0 if the merge is the union of the two sides, 1 if not, 2 if a commit is missing.
"""
import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import tag_preflight  # noqa: E402

LINKS = "formal/links"
ABSENT = "(nothing)"


class Loader(getattr(yaml, "CSafeLoader", yaml.SafeLoader)):
    """YAML that refuses a key given twice, and leaves dates as they are written."""


def mapping(loader, node):
    keys = [loader.construct_object(k) for k, _ in node.value]
    twice = sorted({str(k) for k in keys if keys.count(k) > 1})
    if twice:
        raise ValueError(f"line {node.start_mark.line + 1}: {', '.join(twice)} given twice")
    return {k: loader.construct_object(v, deep=True) for k, (_, v) in zip(keys, node.value)}


Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
Loader.add_constructor("tag:yaml.org,2002:timestamp", lambda loader, node: node.value)


def records(text):
    """{label: {(source, declarations): {field: value}}} of a file of formal/links/."""
    out = {}
    for label, links in (yaml.load(text, Loader) or {}).items():
        out[label] = {}
        for link in links:
            decl = link["decl"] if isinstance(link["decl"], list) else [link["decl"]]
            key = (link.get("source", "mathlib"), *decl)
            if key in out[label]:
                raise ValueError(f"{label} has the link to {', '.join(decl)} twice")
            out[label][key] = link
    return out


def union(base, ours, theirs, where=(), clashes=None):
    """The three-way union of nested mappings; what both sides changed goes to clashes."""
    if ours == theirs or theirs == base:
        return ours
    if ours == base:
        return theirs
    if isinstance(ours, dict) and isinstance(theirs, dict):
        base = base if isinstance(base, dict) else {}
        out = {}
        for key in dict.fromkeys([*ours, *theirs]):
            value = union(base.get(key, ABSENT), ours.get(key, ABSENT), theirs.get(key, ABSENT),
                          (*where, key), clashes)
            if value is not ABSENT:
                out[key] = value
        return out
    clashes.append((where, ours, theirs))
    return ours


def differences(want, have, where=()):
    """(where, what the union has, what the merge has) for each difference."""
    if isinstance(want, dict) and isinstance(have, dict):
        return [d for key in dict.fromkeys([*want, *have])
                for d in differences(want.get(key, ABSENT), have.get(key, ABSENT), (*where, key))]
    return [] if want == have else [(where, want, have)]


def name(where):
    return ", ".join(" ".join(w) if isinstance(w, tuple) else str(w) for w in where)


def short(value):
    text = " ".join(str(value).split())
    return text if len(text) < 90 else text[:87] + "..."


def problems(base, ours, theirs, merged):
    """What a merge lost, changed or left open. Each argument: {path: text}."""
    out = []
    for path in sorted({*base, *ours, *theirs, *merged}):
        texts = [side.get(path, "") for side in (base, ours, theirs, merged)]
        if union(*texts[:3], clashes=[]) == texts[3] and (texts[0] in texts[1:3] or texts[1] == texts[2]):
            continue  # one side at most changed the file, and the merge has it
        try:
            b, o, t, m = map(records, texts)
        except (ValueError, KeyError, TypeError, yaml.YAMLError) as error:
            out.append(f"{path}: {' '.join(str(error).split())}")
            continue
        clashes = []
        want = union(b, o, t, clashes=clashes)
        out += [f"{path}: {name(where)}: both sides changed it, to {short(x)} and {short(y)}: decide"
                for where, x, y in clashes]
        out += [f"{path}: {name(where)}: the merge has {short(have)}, the two sides give {short(value)}"
                for where, value, have in differences(want, m) if where not in [c[0] for c in clashes]]
    return out


def at(clone, rev):
    """{path: text} of formal/links/ at a commit."""
    return {path: raw.decode("utf-8") for path, raw in clone.files(clone.resolve(rev), LINKS).items()
            if path.endswith(".yaml")}


def main(argv=None, root=ROOT):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for side in ("ours", "theirs"):
        p.add_argument(f"--{side}", required=True, metavar="REV")
    for side in ("base", "merged"):
        p.add_argument(f"--{side}", metavar="REV")
    args = p.parse_args(argv)
    try:
        clone = tag_preflight.Clone(root)
        common = [args.base] if args.base else clone.common(clone.resolve(args.ours), clone.resolve(args.theirs))
        if len(common) != 1:
            raise tag_preflight.Incomplete(f"{len(common)} merge bases: name one with --base")
        merged = at(clone, args.merged) if args.merged else {
            f.relative_to(root).as_posix(): f.read_text(encoding="utf-8") for f in (Path(root) / LINKS).glob("*.yaml")}
        found = problems(at(clone, common[0]), at(clone, args.ours), at(clone, args.theirs), merged)
    except tag_preflight.Incomplete as error:
        print(f"links_union.py: {error}", file=sys.stderr)
        return 2
    print("\n".join(found) or f"{LINKS} has all that {args.ours} and {args.theirs} changed since {common[0][:12]}")
    return int(bool(found))


if __name__ == "__main__":
    sys.exit(main())
