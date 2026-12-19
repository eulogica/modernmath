"""The two ends of the Lean extraction (formal/lean/Extract.lean), run by
.github/workflows/formal.yml:

    python3 formal/tools/lean_data.py input    # write formal/lean/decls.txt
    python3 formal/tools/lean_data.py output   # formal/lean/out.json -> formal/data/mathlib-lean.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

LEAN = formal.FORMAL / "lean"


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "input":
        decls = sorted({d for ls in formal.links().values() for l in ls if l["source"] == "mathlib"
                        for d in l["decls"]})
        (LEAN / "decls.txt").write_text("\n".join(decls) + "\n", encoding="utf-8", newline="\n")
        print(f"{len(decls)} declarations to read")
    elif what == "output":
        out = json.loads((LEAN / "out.json").read_text(encoding="utf-8"))
        src = formal.sources()["mathlib"]
        data = dict(source="mathlib", commit=src["commit"],
                    note="Read from Mathlib with Lean by formal/lean/Extract.lean; Mathlib is "
                         "under the Apache License 2.0.",
                    declarations=out["declarations"])
        path = formal.FORMAL / "data" / "mathlib-lean.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                        encoding="utf-8", newline="\n")
        print(f"{len(out['declarations'])} declarations in {path}")
        if out.get("missing"):
            sys.exit("Not found by Lean: " + ", ".join(out["missing"]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
