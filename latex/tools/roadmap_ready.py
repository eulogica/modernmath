#!/usr/bin/env python3
"""How far each entry is from the standard of AGENTS.md, rule 7: written so that it can
become a roadmap for Tau Ceti (LEAN-PLAN.md, "Exporting to Tau Ceti as roadmaps").

The standard holds for every entry, those already written included, and the export
keeps the tree of ModernMath given by the MSC2020 codes. This tool checks
what can be checked mechanically, in the LaTeX sources, and reports it; it changes
nothing, and it never fails the build. What it cannot check (whether a statement says
exactly what is meant, whether a notion is named as Mathlib or Tau Ceti names it) is
left to the reader.

  * uses: a definition, result or example, or a proof, refers with \\ref to a
    statement that its \\uses does not list (for a proof, neither its own \\uses nor its
    statement's). A reference after "see also", "compare" or "cf." is a pointer, not a
    use, and is left out, as the proof trees do for citations. The heading of a proof
    ("Proof of Theorems~\\ref{...} and~\\ref{...}") names what the proof proves: a
    statement it names is a target of the proof, not a use, wherever the proof refers
    to it. Each finding needs a decision: either
    the statement depends on the one it names, and \\uses should list it, or it only
    points to it (a contrast, a historical remark, an analogy), and the text should
    say so with "compare" or "see also".
  * context: a definition or result that leans on text outside it ("Then", "as above",
    "Under these hypotheses", "With the notation" not followed by a reference, ...), so
    that it is not unambiguous on its own. A statement may adopt the notation of a
    place it names ("With the notation of Page~\\ref{...}").
  * remarks: a remark that refers to a statement that its \\uses does not list, by the rule of
    "uses". A remark has no proof, so what it asserts on the strength of a result is seen
    only here; it is counted apart, since many remarks only point to other places.
  * gap: a result (theorem, proposition, lemma, corollary) with no proof, no citation
    in its header or statement, and no link to a formal library.
  * sourced: a result with no proof that cites the literature or is linked to a formal
    library: in a roadmap it becomes a target, or comes from a supplier (reported, not
    a fault).
  * theory: a definition that no result or example uses, directly: a definition
    without its basic theory.
  * scope words: "optional", "deferred", "for later", "to be added", "upstream",
    "TODO" and the like, which a roadmap never uses. Optional stopping, optional
    sampling, and optional times are terms of probability theory, and not meant.
  * cycles: a statement that depends on itself, through the \\uses of statements and
    proofs. A roadmap is built in layers, each resting on the ones before, so its
    dependencies have no cycles. A proof never lists its own statement; where two
    statements need each other, one of them bundles a result with a consequence of
    later results, and is split.

Usage: python3 latex/tools/roadmap_ready.py                 (summary by area and entry)
       python3 latex/tools/roadmap_ready.py --entry STEM    (every finding of an entry)
       python3 latex/tools/roadmap_ready.py --details       (every finding)
       python3 latex/tools/roadmap_ready.py --json FILE     (the findings, for tools)
"""
import argparse
import json
import re
import sys
from pathlib import Path

import layout
import site_map

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "formal" / "tools"))
import formal  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ("theorem", "proposition", "lemma", "corollary")
CHECKED = RESULTS + ("definition", "example")
REF = re.compile(r"\\ref\{([^}]*)\}")
POINTER = re.compile(r"(see also|compare|cf\.)[^.;]{0,60}$", re.I)
# "With the notation of <a reference>" names the place that fixes the notation, and is
# allowed; "With the notation" alone, or "these hypotheses" opening the statement, is
# not. "These hypotheses" inside a statement refers to its own hypotheses.
CONTEXT_START = re.compile(r"^\s*(Then|Moreover|Furthermore|In addition|Conversely|In this case|"
                           r"In this setting|In the setting|Under these|"
                           r"With (the|this) notation(?!\s+(of|from|in)\s[^.;]{0,60}\\(ref|eqref)\{))\b")
CONTEXT_ANY = re.compile(r"\b(as above|the above|above notation|the same hypotheses|"
                         r"the previous (result|theorem|lemma|proposition)|the preceding (result|theorem|"
                         r"lemma|proposition))\b", re.I)
SCOPE = re.compile(r"\b(optionally|optional(?!\s+(stopping|sampling|times?)\b)|deferred|"
                   r"for later(?! (use|reference))|to be added|will be added|"
                   r"upstream(ed|ing)?|future work|TODO|blocked)\b", re.I)
KINDS_RE = "|".join(site_map.KINDS)
ENV = re.compile(r"\\begin\{(%s|proof)\}" % KINDS_RE)


def items(latex_dir):
    """Every statement and proof of the entries, with its body, label, \\uses and \\refs."""
    out = []
    for stem in layout.stems(latex_dir):
        if layout.is_intro(stem):
            continue
        text = re.sub(r"(?<!\\)%.*", "", (latex_dir / "entries" / f"{stem}.tex").read_text(encoding="utf-8"))
        last = None
        for m in ENV.finditer(text):
            env = m.group(1)
            end = text.find(f"\\end{{{env}}}", m.end())
            body = text[m.end():end if end >= 0 else len(text)]
            nested = site_map.NESTED.search(body) if env != "proof" else None
            own = body[:nested.start()] if nested else body
            uses = [x.strip() for u in site_map.USES.findall(own) for x in u.split(",") if x.strip()]
            # Labels and \uses are read before the first nested environment (as
            # site_map.read does); references, citations and wording in the whole body,
            # lists included.
            refs = []
            for r in REF.finditer(body):
                if not POINTER.search(body[max(0, r.start() - 80):r.start()]):
                    refs.append(r.group(1).strip())
            if env == "proof":
                pv = site_map.PROVES.search(body)
                heading = site_map.optional_arg(text, m.end()) or ""
                named = [x.strip() for x in REF.findall(heading)]
                out.append(dict(file=stem, kind="proof", target=pv.group(1).strip() if pv else last,
                                uses=uses, refs=refs, named=named, body=body))
                continue
            title = site_map.optional_arg(text, m.end())
            labels = site_map.LABEL.findall(own)
            label = labels[-1] if labels else None
            last = label or last
            out.append(dict(file=stem, kind=env, label=label, title=title, uses=uses, refs=refs,
                            body=body,
                            text=re.sub(r"\\(label|uses)\{[^}]*\}", "", site_map.without_literature(body))))
    return out


def check(latex_dir):
    src = site_map.read(latex_dir)
    st = {s["label"]: s for s in src["statements"]}
    linked = set(formal.links())
    aliases = src["aliases"]
    canon = lambda l: aliases.get(l, l)  # noqa: E731
    found = {}  # stem -> list of findings

    def add(stem, what, label, detail):
        found.setdefault(stem, []).append(dict(check=what, label=label, detail=detail))

    all_items = items(latex_dir)
    statements = {canon(i["label"]): i for i in all_items if i["kind"] != "proof" and i["label"]}
    proved = {canon(i["target"]) for i in all_items if i["kind"] == "proof" and i["target"]}
    used_by_result = {}
    for i in all_items:
        users = [canon(u) for u in i["uses"]]
        who = canon(i["target"]) if i["kind"] == "proof" else canon(i["label"] or "")
        kind = st.get(who, {}).get("kind")
        if kind in RESULTS + ("example",):
            for u in users:
                used_by_result.setdefault(u, set()).add(who)
    for i in all_items:
        stem = i["file"]
        if i["kind"] == "proof":
            target = canon(i["target"] or "")
            listed = {canon(u) for u in i["uses"]} | {canon(u) for u in statements.get(target, {}).get("uses", [])}
            named = {canon(n) for n in i["named"]}
            for r in dict.fromkeys(i["refs"]):
                r = canon(r)
                if r in st and r != target and r not in listed and r not in named:
                    add(stem, "uses", target, f"the proof refers to {r}, not in its \\uses")
            continue
        label = canon(i["label"]) if i["label"] else None
        if i["kind"] in CHECKED + ("remark",) and label:
            listed = {canon(u) for u in i["uses"]}
            for r in dict.fromkeys(i["refs"]):
                r = canon(r)
                if r in st and r != label and r not in listed:
                    add(stem, "remarks" if i["kind"] == "remark" else "uses", label,
                        f"refers to {r}, not in its \\uses")
        if i["kind"] in RESULTS + ("definition",) and label:
            text = i["text"]
            m = CONTEXT_START.search(text) or CONTEXT_ANY.search(text)
            if m:
                add(stem, "context", label, f'"{m.group(0).strip()}"')
        if i["kind"] in RESULTS and label and label not in proved:
            keys = site_map.cite_keys(i["title"] + i["body"])
            if keys:
                add(stem, "sourced", label, "no proof; cites " + ", ".join(keys[:3]))
            elif label in linked:
                add(stem, "sourced", label, "no proof; linked to a formal library")
            else:
                add(stem, "gap", label, "no proof, no citation, no formal link")
        if i["kind"] == "definition" and label and not used_by_result.get(label):
            add(stem, "theory", label, "no result or example uses it")
    for stem in layout.stems(latex_dir):
        if layout.is_intro(stem):
            continue
        text = re.sub(r"(?<!\\)%.*", "", (latex_dir / "entries" / f"{stem}.tex").read_text(encoding="utf-8"))
        text = site_map.without_literature(text)
        text = re.sub(r"\\(cite|ref|label|uses|eqref)[a-z]*\*?(\[[^\]]*\])*\{[^}]*\}", "", text)
        for m in SCOPE.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            add(stem, "scope words", None, f'"{m.group(0)}" near line {line}')
    graph = {}
    for k, v in src["deps"].items():
        graph.setdefault(canon(k), set()).update(canon(x) for x in v["statement"] + v["proof"])
    for comp in cycles(graph):
        for lab in sorted(comp):
            others = sorted(comp - {lab})
            detail = ("its \\uses or its proof's name it" if not others else
                      "depends on itself through " + ", ".join(others[:3])
                      + (f" and {len(others) - 3} more" if len(others) > 3 else ""))
            add(st.get(lab, {}).get("file"), "cycles", lab, detail)
    return src, found


def cycles(graph):
    """The strongly connected components of the graph that contain a cycle (Tarjan,
    without recursion): sets of two or more statements, or one that uses itself."""
    index, low, on, stack, out, counter = {}, {}, set(), [], [], [0]
    for root in graph:
        if root in index:
            continue
        work = [(root, iter(graph.get(root, ())))]
        index[root] = low[root] = counter[0]; counter[0] += 1
        stack.append(root); on.add(root)
        while work:
            v, it = work[-1]
            w = next(it, None)
            if w is not None:
                if w not in index:
                    index[w] = low[w] = counter[0]; counter[0] += 1
                    stack.append(w); on.add(w)
                    work.append((w, iter(graph.get(w, ()))))
                elif w in on:
                    low[v] = min(low[v], index[w])
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = set()
                while True:
                    w = stack.pop(); on.discard(w); comp.add(w)
                    if w == v:
                        break
                if len(comp) > 1 or v in graph.get(v, ()):
                    out.append(comp)
    return out


CHECKS = ("uses", "remarks", "context", "gap", "sourced", "theory", "scope words", "cycles")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--entry")
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    src, found = check(ROOT)
    counts = {s: {c: 0 for c in CHECKS} for s in found}
    for stem, fs in found.items():
        for f in fs:
            counts[stem][f["check"]] += 1
    if a.json:
        Path(a.json).write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    if a.entry:
        for f in found.get(a.entry, []):
            print(f'{f["check"]:12} {f["label"] or "":45} {f["detail"]}')
        return
    stems = [s for s in layout.stems(ROOT) if not layout.is_intro(s)]
    n_st = {}
    for s in src["statements"]:
        n_st[s["file"]] = n_st.get(s["file"], 0) + 1
    print("Readiness of the pages for Tau Ceti roadmaps (AGENTS.md rule 7). Columns: findings by check;")
    print("'sourced' results are not faults: in a roadmap they become targets or come from suppliers.\n")
    head = f'{"page":52} {"stmts":>5} ' + " ".join(f"{c:>11}" for c in CHECKS)
    totals = {c: 0 for c in CHECKS}
    area = None
    for stem in stems:
        a_name = stem.split("/")[0]
        if a_name != area:
            area = a_name
            print("\n" + head.replace("page", a_name, 1))
        c = counts.get(stem, {k: 0 for k in CHECKS})
        for k in CHECKS:
            totals[k] += c[k]
        print(f'{stem.split("/")[1][:52]:52} {n_st.get(stem, 0):5} ' + " ".join(f"{c[k]:11}" for k in CHECKS))
        if a.details:
            for f in found.get(stem, []):
                print(f'    {f["check"]:12} {f["label"] or "":45} {f["detail"]}')
    print("\n" + f'{"all pages":52} {sum(n_st.get(s, 0) for s in stems):5} '
          + " ".join(f"{totals[k]:11}" for k in CHECKS))
    clean = [s for s in stems if not any(counts.get(s, {}).get(k) for k in CHECKS if k not in ("sourced", "remarks"))]
    print(f"\n{len(clean)} of {len(stems)} pages have no finding other than sourced results and remarks.")


if __name__ == "__main__":
    sys.exit(main())
