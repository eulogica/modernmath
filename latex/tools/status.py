#!/usr/bin/env python3
"""The status of each result of ModernMath: what evidence there is for it.

Every theorem, proposition, lemma and corollary gets one of three flags, shown on both
sites (next to the statement, on its tag page, in the proof trees and in the map):

  certified  (full green)   certified by a proof assistant: a declaration of an accepted
                            library (formal/links/) formalises it as stated or in greater
                            generality, and the library's proofs are machine-checked; or
                            ModernMath's own Lean code proves it, with a certificate;
  published  (light green)  published in a journal or a book, but not certified;
  preprint   (orange)       only in preprints or manuscripts: neither published nor
                            certified.

The flag is read off the sources, so it needs no upkeep of its own:

  1. certified, if the statement's Mathlib or Tau Ceti links include the match "same" or
     "general" (formal/README.md), or if it has a certificate that counts: one that
     certifies all its Lean statements, whose Lean files have not changed since it was
     issued, and whose Lean statements a person has reviewed (formal/tools/formal.py,
     read_certificates; LEAN-PLAN.md, "What a certificate is");
  2. otherwise from the works the statement cites (its optional argument and its text, but
     not its lines \\othername, \\othermeaning, \\otherhypotheses and \\flawed, whose works do
     not state it as it stands here, or do not prove it):
     preprint if any of them is a preprint, so that a result is orange as soon as some
     part of it rests on a preprint; published if all of them are published. A work of
     reference online (REFERENCE_WORKS: the Stacks Project) is passed over where a
     published work is cited beside it, and counts as a preprint where none is;
  3. a statement that cites nothing takes the flag of the works its proof cites;
  4. a result with no source at all, a short consequence proved here, gets no flag:
     `python3 latex/tools/status.py` lists these, so that a source can be added;
  5. the editor can set the flag of a result where the works it cites do not decide it,
     in references/status.yaml, with the reason (label: {status: ..., reason: ...}). The
     status "none" takes away a flag that would mislead; "certified" is accepted only for
     a result that is certified by 1.

Whether a work is published or a preprint is its entry type in references/*.bib: an
article, book, chapter (incollection, inbook) or paper in proceedings is published; a
preprint or manuscript is entered as misc or unpublished (AGENTS.md). When a preprint is
published, its entry becomes an article and every result that rests on it turns light
green at the next build.

Usage: python3 latex/tools/status.py    (counts by part, and the results without a flag)
"""
import re
import sys
from pathlib import Path

import layout
import site_map

sys.path.insert(0, str(layout.ROOT / "formal" / "tools"))
import formal  # noqa: E402

RESULTS = ("theorem", "proposition", "lemma", "corollary")
PUBLISHED_TYPES = {"article", "book", "incollection", "inbook", "inproceedings", "collection",
                   "proceedings", "mvbook", "bookinbook"}
PREPRINT_TYPES = {"misc", "unpublished", "online", "preprint"}
# Works of reference that are only online. They are entered as misc, but they are no
# preprints: they often restate what a book or a paper has published.
REFERENCE_WORKS = {"StacksProject"}
CERTIFIED_MATCHES = {"same", "general"}
ORDER = ("certified", "published", "preprint")
NO_FLAG = "none"
NAME = {"certified": "Certified", "published": "Published", "preprint": "Preprint"}
LONG = {"certified": "Certified by a proof assistant",
        "published": "Published in the literature",
        "preprint": "Only in preprints"}
HELP = {"certified": "certified by a proof assistant: a formal library proves it, as stated "
                     "or in greater generality, and its proofs are checked by machine",
        "published": "published in a journal or a book, but not certified by a proof "
                     "assistant",
        "preprint": "so far only in preprints or manuscripts: neither published nor "
                    "certified by a proof assistant"}
# Full green, light green, orange; and the text colour that reads on each.
COLOR = {"certified": "#2e7d32", "published": "#9ccc65", "preprint": "#f57c00"}
INK = {"certified": "#ffffff", "published": "#1b3a0e", "preprint": "#1f1300"}
ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,")
OVERRIDES = layout.ROOT / "references" / "status.yaml"


def overrides():
    """The flags set by the editor: label -> (status, reason)."""
    if not OVERRIDES.exists():
        return {}
    import yaml
    data = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    return {label: (v["status"], v.get("reason", "")) for label, v in data.items()}


def bib_types():
    """Bibliography key -> entry type (lower case), from every .bib file."""
    types = {}
    for f in layout.bibliographies():
        if f.exists():
            for m in ENTRY.finditer(f.read_text(encoding="utf-8")):
                types.setdefault(m.group(2), m.group(1).lower())
    return types


def kind_of(keys, types):
    """"preprint" if some cited work is a preprint, "published" if they all are
    published, None if none of them is in the bibliography. A work of reference counts
    only where no published work is cited beside it."""
    known = {k for k in keys if k in types}
    if any(types[k] not in PREPRINT_TYPES for k in known):
        known -= REFERENCE_WORKS
    kinds = {"preprint" if types[k] in PREPRINT_TYPES else "published" for k in known}
    if "preprint" in kinds:
        return "preprint"
    return "published" if kinds else None


def classify(src=None, links=None, types=None):
    """Label -> status, for every result; a result with no source maps to None."""
    src = src or site_map.read(layout.LATEX)
    links = formal.Formal().links if links is None else links
    types = bib_types() if types is None else types
    certified = formal.certified_labels()
    proof_cites = {}
    for p in src["proofs"]:
        proof_cites.setdefault(p["target"], []).extend(p.get("cites", []))
    out = {}
    for s in src["statements"]:
        if s["kind"] not in RESULTS:
            continue
        label = s["label"]
        if formal.status(links.get(label, [])) in CERTIFIED_MATCHES or label in certified:
            out[label] = "certified"
            continue
        status = kind_of(s.get("cites", []), types)
        if status is None:
            status = kind_of(proof_cites.get(label, []), types)
        out[label] = status
    for label, (status, reason) in overrides().items():
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{label}: a status override needs a reason")
        if status == "certified" and out.get(label) != "certified":
            raise ValueError(f"{label}: a status override cannot supply formal evidence")
        if label in out:
            out[label] = None if status == NO_FLAG else status
    return out


def unknown_types(src, types):
    """Cited works whose entry type is neither published nor preprint."""
    known = PUBLISHED_TYPES | PREPRINT_TYPES
    cited = {k for s in src["statements"] for k in s.get("cites", [])}
    cited |= {k for p in src["proofs"] for k in p.get("cites", [])}
    return sorted(k for k in cited if k in types and types[k] not in known)


def main():
    src = site_map.read(layout.LATEX)
    types = bib_types()
    odd = unknown_types(src, types)
    if odd:
        sys.exit("Works whose entry type says neither published nor preprint "
                 "(use article, book, incollection, inproceedings, misc or unpublished): "
                 + ", ".join(f"{k} (@{types[k]})" for k in odd))
    labels = {s["label"] for s in src["statements"] if s["kind"] in RESULTS}
    bad = [f"{l} ({v[0]})" for l, v in overrides().items() if l not in labels or v[0] not in (*ORDER, NO_FLAG)]
    if bad:
        sys.exit(f"{OVERRIDES.name}: not a result, or not a status: " + ", ".join(bad))
    status = classify(src, types=types)
    part = {s["label"]: layout.part_of(s["file"]) for s in src["statements"]}
    print(f"{"area":<46}" + "".join(f"{NAME[k]:>11}" for k in ORDER) + f"{'no flag':>9}")
    for slug, title, _ in layout.PARTS:
        row = [l for l in status if part[l] == slug]
        if row:
            print(f"{title:<46}" + "".join(f"{sum(status[l] == k for l in row):>11}" for k in ORDER)
                  + f"{sum(status[l] is None for l in row):>9}")
    print(f"{"all":<46}" + "".join(f"{sum(v == k for v in status.values()):>11}" for k in ORDER)
          + f"{sum(v is None for v in status.values()):>9}")
    loose = sorted(l for l, v in status.items() if v is None and l not in overrides())
    if loose:
        print("Results with no source, hence no flag:", ", ".join(loose))


if __name__ == "__main__":
    main()
