#!/usr/bin/env python3
"""The ledger of ModernMath's Lean code, by provenance and human review: formal/LEDGER.md.

Every declaration of Lean code that ModernMath contains or links to is in one of two groups:

  1. native to ModernMath (formal/lean/ModernMath), and not reviewed by a person;
  2. native to ModernMath and reviewed by a person; or imported from Mathlib, whose code
     its own maintainers review before it is merged, or from Tau Ceti, whose code
     ModernMath accepts without review, as it accepts Mathlib's (LEAN-PLAN.md, "Decided").

The declarations are: the Mathlib and Tau Ceti declarations that formal/links/ links to
statements of ModernMath (whose code ModernMath does not copy: formal/data/<source>.json
says where it is), and every declaration of the library in formal/lean/ModernMath. A
review is recorded in formal/reviews.yaml by the person who made it. It covers the
declaration's code as it was then: the SHA-256 of that code is part of the record, so a
declaration that has changed since its review is back in group 1 until it is reviewed
again.

Usage:
  python3 formal/tools/ledger.py            write formal/LEDGER.md and formal/ledger.json
  python3 formal/tools/ledger.py --check    fail if they are not up to date (run by the build)
  python3 formal/tools/ledger.py --hash DECL [--file FILE]
      print the record a reviewer adds to formal/reviews.yaml for DECL (FILE, under
      formal/lean, tells apart a theorem that a statement file and a proof file both
      declare); the reviewer supplies their name, date, decision, scope and independence
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402
import locate  # noqa: E402
import correspondence  # noqa: E402

FORMAL = formal.FORMAL
LEAN = FORMAL / "lean"
LIB = LEAN / "ModernMath"
LEDGER = FORMAL / "LEDGER.md"
JSON = FORMAL / "ledger.json"
REVIEWS = FORMAL / "reviews.yaml"
LABEL = re.compile(r"ModernMath,\s*`([a-z]+:[\w:.-]+)`")
NAMES = {"mathlib": "Mathlib", "tauceti": "Tau Ceti", "modernmath": "ModernMath"}


def sha256(code):
    return hashlib.sha256(code.strip().encode("utf-8")).hexdigest()


def native():
    """Every declaration of formal/lean/ModernMath: dicts with decl, file, kind, line,
    code, labels, and the lines of its code (start, end) and its file's notice (copyright,
    authors), which the sites show with it."""
    out = []
    for path in sorted(LIB.rglob("*.lean")):
        lines, decls = locate.declarations(path)
        copyright_, authors = locate.header(lines)
        for full, kind, i, _ in decls:
            doc, _, end, _, first = locate.excerpt(lines, i)
            code = "\n".join(lines[first:end + 1]).rstrip()
            out.append(dict(decl=full, source="modernmath", file=path.relative_to(LEAN).as_posix(),
                            kind=kind, line=i + 1, code=code,
                            labels=sorted(set(LABEL.findall(doc))), start=first + 1,
                            end=end + 1, copyright=copyright_, authors=authors))
    return out


def imported():
    """The Mathlib and Tau Ceti declarations that formal/links/ links to. Those of a library
    that certifies no result (formal.py, COUNTING_SOURCES) are left out."""
    data = formal.data()
    by_decl = {}
    for label, ls in formal.links().items():
        for l in ls:
            if l["source"] not in formal.COUNTING_SOURCES:
                continue
            for d in l["decls"]:
                key = (l["source"], d)
                if key not in by_decl:
                    info = data.get(l["source"], {}).get("declarations", {}).get(d, {})
                    by_decl[key] = dict(decl=d, source=l["source"], file=info.get("file", ""),
                                        kind=info.get("kind", ""), line=info.get("line"),
                                        code="", labels=[])
                by_decl[key]["labels"].append(label)
    for v in by_decl.values():
        v["labels"] = sorted(set(v["labels"]))
    return [by_decl[k] for k in sorted(by_decl)]


def reviews():
    doc = yaml.safe_load(REVIEWS.read_text(encoding="utf-8")) if REVIEWS.exists() else None
    return (doc or {}).get("reviews") or []


def classify(items, revs):
    """Group 1 or 2 for each declaration, with its review, or why it has none."""
    for it in items:
        it["sha256"] = sha256(it["code"]) if it["code"] else None
        if it["source"] in formal.COUNTING_SOURCES:  # accepted without review
            it["group"], it["review"] = 2, NAMES[it["source"]]
            continue
        mine = [r for r in revs if isinstance(r, dict) and r.get("decl") == it["decl"]
                and r.get("source", "modernmath") == it["source"]
                and (it["source"] != "modernmath" or r.get("file") in (it["file"], None))]
        # The last record supersedes older decisions, even if an old hash matches. One that
        # names no file approves nothing, but it still supersedes.
        r = correspondence.latest(mine)
        if r and correspondence.approved(formal.ROOT, it, r):
            it["group"], it["review"] = 2, f"{r.get('reviewer')}, {r.get('date')}"
            if r.get("scope"):
                it["review"] += f" ({r['scope']})"
        else:
            it["group"] = 1
            it["review"] = "no current full approval" if mine else ""
    return items


def rows(items, group):
    out = []
    for it in items:
        if it["group"] != group:
            continue
        where = f"`{it['file']}`" + (f", line {it['line']}" if it.get("line") else "") if it["file"] else ""
        labels = ", ".join(f"`{l}`" for l in it["labels"]) or ""
        up = ""
        if it.get("upstream"):
            up = formal.upstream_phrase(it["upstream"])
            if it["upstream"].get("link"):
                up = f"[{up}]({it['upstream']['link']})"
        out.append(f"| `{it['decl']}` | {NAMES[it['source']]} | {it['kind']} | {where} | "
                   f"{labels} | {it['review']} | {up} |")
    return out


HEAD = """# Ledger of ModernMath's Lean code

This file is written by `formal/tools/ledger.py`; do not edit it by hand. It sorts every
declaration of Lean code that ModernMath contains or links to by provenance and human
review (ModernMath copies no code of Mathlib or Tau Ceti: it links to it). Links to a library
that certifies no result, such as PaperFormalizerToolkit, are not listed:

1. **Not reviewed by a person:** native to ModernMath (the library in
   `formal/lean/ModernMath`), with no current review in `formal/reviews.yaml`.
2. **Reviewed by a person, or from Mathlib or Tau Ceti:** native to ModernMath and
   reviewed by a person; or imported from Mathlib, whose code its own maintainers review
   before it is merged, or from Tau Ceti, whose code ModernMath accepts without review,
   as it accepts Mathlib's (`LEAN-PLAN.md`, "Decided").

A review covers a declaration's code as it was when it was made: if the code changes, the
declaration goes back to the first group until it is reviewed again. For ModernMath's own
code, the last column says how far it has gone towards Mathlib or Tau Ceti: where its folder
sends it (`ForMathlib/` to Mathlib, the files of the pages to a Tau Ceti roadmap) and the
stage recorded in `formal/upstream.yaml` (`formal/README.md`, "The way upstream"). Only the person who
made a review records it (`formal/README.md`, "The ledger"); the proofs themselves are
checked by machine, by `lake comparator` (`.github/workflows/certify.yml`), whatever the
group.

"""


def render(items):
    counts = {}
    for it in items:
        counts[(it["group"], it["source"])] = counts.get((it["group"], it["source"]), 0) + 1
    summary = ["| | Mathlib | Tau Ceti | ModernMath | All |", "|---|---:|---:|---:|---:|"]
    for g, name in ((1, "1. Not reviewed by a person"),
                    (2, "2. Reviewed by a person, or from Mathlib or Tau Ceti")):
        n = [counts.get((g, s), 0) for s in ("mathlib", "tauceti", "modernmath")]
        summary.append(f"| {name} | {n[0]} | {n[1]} | {n[2]} | {sum(n)} |")
    table = ["| Declaration | Library | Kind | File | ModernMath statements | Review | Upstream |",
             "|---|---|---|---|---|---|---|"]
    out = [HEAD, "## Summary", "", *summary, ""]
    for g, title in ((1, "1. Not reviewed by a person (ModernMath)"),
                     (2, "2. Reviewed by a person (ModernMath), or from Mathlib or Tau Ceti")):
        r = rows(items, g)
        out += [f"## {title}", ""] + ((table + r) if r else ["None."]) + [""]
    return "\n".join(out)


# What formal/ledger.json leaves out: the code, and what the sites read from the files.
NOT_IN_JSON = ("code", "start", "end", "copyright", "authors")


def build():
    items = classify(native() + imported(), reviews())
    records = formal.upstream_records()
    for it in items:
        if it["source"] == "modernmath":
            it["upstream"] = formal.upstream_of(it["decl"], it["file"], records)
    md = render(items)
    js = json.dumps([{k: v for k, v in it.items() if k not in NOT_IN_JSON} for it in items],
                    ensure_ascii=False, indent=1) + "\n"
    return md, js


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--hash")
    ap.add_argument("--file")
    a = ap.parse_args()
    if a.hash:
        found = [it for it in native() + imported() if it["decl"] == a.hash
                 and (not a.file or it["file"] == a.file)]
        if not found:
            sys.exit(f"No declaration {a.hash}" + (f" in {a.file}" if a.file else ""))
        if len(found) > 1:
            sys.exit(f"{len(found)} declarations named {a.hash}: give --file, one of "
                     + ", ".join(it["file"] for it in found))
        it = found[0]
        rec = dict(decl=it["decl"], source=it["source"], sha256=sha256(it["code"]),
                   reviewer="YOUR NAME", date="YYYY-MM-DD")
        if it["source"] == "modernmath":
            rec["file"] = it["file"]
            rec.update(context_sha256=correspondence.context(formal.ROOT, it),
                       decision="pending", scope="pending", independent=False)
        print(yaml.safe_dump([rec], sort_keys=False, allow_unicode=True))
        return
    md, js = build()
    if a.check:
        stale = [p for p, text in ((LEDGER, md), (JSON, js))
                 if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            sys.exit("Out of date: " + ", ".join(p.relative_to(formal.ROOT).as_posix() for p in stale)
                     + ". Run python3 formal/tools/ledger.py and commit the result.")
        print("The ledger of the Lean code is up to date.")
        return
    LEDGER.write_text(md, encoding="utf-8", newline="\n")
    JSON.write_text(js, encoding="utf-8", newline="\n")
    print(f"Wrote {LEDGER.relative_to(formal.ROOT).as_posix()} and {JSON.relative_to(formal.ROOT).as_posix()}")


if __name__ == "__main__":
    main()
