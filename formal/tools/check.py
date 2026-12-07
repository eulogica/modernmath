"""Check formal/: every link names a statement of the encyclopaedia, a known source,
an allowed match and a check date, and every linked declaration was located at the
pinned commit (formal/data/). A declaration of PaperLib that rests on a megatheorem
(an axiom) is never counted as formalising a statement: its link has match `statement`
or `related`. Run by the build workflow.

    python3 formal/tools/check.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

sys.path.insert(0, str(formal.ROOT / "latex" / "tools"))
import layout  # noqa: E402


def main():
    latex = formal.ROOT / "latex"
    labels = set()
    for stem in layout.stems(latex):
        labels |= set(re.findall(r"\\label\{([^}]+)\}", (latex / "entries" / f"{stem}.tex").read_text()))
    parts = {slug for slug, _, _ in layout.PARTS}
    sources = formal.sources()
    data = formal.data()
    problems = []
    for src, d in data.items():
        if src in sources and d["commit"] != sources[src].get("commit"):
            problems.append(f"formal/data has {src} at {d['commit']}, sources.yaml pins "
                            f"{sources[src].get('commit')}: run formal/tools/locate.py")
    links = formal.links()
    count = 0
    for label, ls in links.items():
        if label not in labels:
            problems.append(f"{label}: no such label in latex/entries")
        for l in ls:
            count += 1
            where = f"formal/links/{l['part']}.yaml, {label}"
            if l["part"] not in parts:
                problems.append(f"{where}: {l['part']} is not an area (latex/tools/layout.py)")
            if l["source"] not in sources:
                problems.append(f"{where}: unknown source {l['source']}")
                continue
            if l["match"] not in formal.MATCHES:
                problems.append(f"{where}: match must be one of {', '.join(formal.MATCHES)}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", l["checked"]):
                problems.append(f"{where}: give the date the link was checked (checked: YYYY-MM-DD)")
            for ref in re.findall(r"\\ref\{([^}]+)\}", l["note"]):
                if ref not in labels:
                    problems.append(f"{where}: the note refers to {ref}, which is not a label")
            if sources[l["source"]].get("kind") == "lean":
                for d in l["decls"]:
                    info = data.get(l["source"], {}).get("declarations", {}).get(d)
                    if info is None:
                        problems.append(f"{where}: {d} was not located; run formal/tools/locate.py")
                    elif info.get("exported") is False:
                        problems.append(f"{where}: {d} is private to its file (module system), so "
                                        "readers cannot see it; link an exported declaration")
                    elif info.get("megatheorem") and l["match"] not in ("statement", "related"):
                        what = ("is a megatheorem, an unproved statement backed by an axiom"
                                if info["megatheorem"] == "megatheorem"
                                else "is proved from megatheorems, unproved statements backed by axioms")
                        problems.append(f"{where}: {d} {what}; give it match statement or related "
                                        "(formal/README.md)")
    for p in problems:
        print(p)
    if problems:
        sys.exit(1)
    print(f"{count} links to formalisations, for {len(links)} statements: all checked.")


if __name__ == "__main__":
    main()
