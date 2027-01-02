"""Group individual proof environments by their mathematical purpose.

One route suffices for the target. Every component of that route is required.
Only an editor can assign these groups when there are several environments.
"""
import json
import re
from collections import defaultdict

import layout
import site_map

REGISTRY = layout.LATEX / "proof-groups.json"


def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"Repeated proof-group key {key}")
        out[key] = value
    return out


def classify(src, rules=None, *, complete=False):
    """Return target -> ordered proof blocks, preserving aliases resolved by site_map."""
    if rules is None:
        rules = json.loads(REGISTRY.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(rules, dict):
        raise ValueError("Expected proof groups keyed by target")
    groups = defaultdict(list)
    for p in src["proofs"]:
        if not p["target"]:
            raise ValueError(f"Unresolved proof at {p['file']}:{p['line']}")
        groups[p["target"]].append(p)
    if complete and rules.keys() - groups.keys():
        raise ValueError(f"Unused proof groups {sorted(rules.keys() - groups.keys())}")
    out = {}
    for target, blocks in groups.items():
        spec = rules.get(target)
        if len(blocks) == 1:
            if target in rules:
                raise ValueError(f"Unexpected single proof for grouped target {target}")
        elif not isinstance(spec, list) or len(spec) != len(blocks):
            raise ValueError(f"Classify all {len(blocks)} proofs of {target} in {REGISTRY.name}")
        entries, headings, routes = [], set(), set()
        for index, p in enumerate(blocks, 1):
            title, route = "Proof", 1
            if spec:
                row = spec[index-1]
                if not isinstance(row, dict) or set(row) != {"route", "title", "heading"}:
                    raise ValueError(f"Missing or unknown key at {target} proof {index}")
                route, title = row["route"], row["title"]
                if type(route) is not int or route < 1 or route > len(routes)+1:
                    raise ValueError(f"Use consecutive route numbers at {target} proof {index}")
                if not isinstance(title, str) or not re.fullmatch(r"[\w][\w .(),’'–-]*", title) or "_" in title:
                    raise ValueError(f"Missing short title at {target} proof {index}")
                heading = " ".join(site_map.optional_arg(p["text"].lstrip(), 0).split())
                if not heading or heading in headings or row["heading"] != heading:
                    raise ValueError(f"Check heading and order at {target} proof {index}")
                headings.add(heading)
                routes.add(route)
            entries.append(dict(index=index, route=route, title=title, uses=list(p["uses"]),
                                file=p["file"], line=p["line"]))
        out[target] = entries
    return out
