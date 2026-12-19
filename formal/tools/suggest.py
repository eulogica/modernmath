"""Suggest declarations to link, for whoever checks the links: statements of the
encyclopaedia without a link whose name matches an entry of Mathlib's lists of
theorems (formal/vendor/mathlib/docs/100.yaml and 1000.yaml), and, given a Mathlib
checkout, declarations that Mathlib itself tags with the Wikidata item of such an
entry (@[wikidata Q...]). A suggestion is only a lead: link a declaration only
after reading it against the statement (formal/README.md).

    python3 formal/tools/suggest.py [mathlib-checkout] > candidates.md
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

sys.path.insert(0, str(formal.ROOT / "latex" / "tools"))
import layout  # noqa: E402

ENV = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition)\}"
                 r"(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}")
STOP = {"the", "theorem", "lemma", "of", "s", "a", "an", "on", "for", "and", "in"}


def words(title):
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\\[a-z]+|[{}$~\\]", " ", t)
    return frozenset(w for w in re.findall(r"[a-z0-9]+", t) if w not in STOP)


def main():
    latex = formal.ROOT / "latex"
    linked = set(formal.links())
    entries = {}
    for name in ("100", "1000"):
        doc = yaml.safe_load((formal.FORMAL / "vendor" / "mathlib" / "docs" / f"{name}.yaml").read_text(encoding="utf-8"))
        for key, e in doc.items():
            entries.setdefault(words(e["title"]), []).append((name, str(key), e))
    tagged = {}
    if len(sys.argv) > 1:
        out = subprocess.run(["grep", "-rnoE", r"wikidata Q[0-9]+", "Mathlib"], cwd=sys.argv[1],
                             capture_output=True, text=True).stdout
        for line in out.splitlines():
            path, n, q = line.split(":", 2)
            tagged.setdefault(q.split()[1], []).append(f"{path}:{n}")
    print("| Statement | Part | Mathlib list entry | Declaration | Tagged in Mathlib |")
    print("|---|---|---|---|---|")
    for stem in layout.stems(latex):
        for kind, title, label in ((m.group(1), m.group(2), m.group(3)) for m in
                                   ENV.finditer((latex / "entries" / f"{stem}.tex").read_text(encoding="utf-8"))):
            if not title or label in linked:
                continue
            w = words(title)
            if len(w) < 2:
                continue
            for name, key, e in entries.get(w, []):
                decl = e.get("decls") or e.get("decl") or ""
                where = "; ".join(tagged.get(key, [])[:3]) if name == "1000" else ""
                print(f"| `{label}` ({title}) | {layout.part_of(stem)} | {name}: {key} {e['title']} "
                      f"| `{decl}` | {where} |")


if __name__ == "__main__":
    main()
