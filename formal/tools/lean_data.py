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


def wanted_names():
    return sorted({d for ls in formal.links().values() for l in ls if l["source"] == "mathlib"
                   for d in l["decls"]})


def validate_names(out, wanted):
    wanted = set(wanted)
    actual = set(out["declarations"])
    if out.get("missing") or actual != wanted:
        raise ValueError(f"Lean extraction names differ: missing={sorted(wanted - actual)}, "
                         f"extra={sorted(actual - wanted)}, Lean missing={out.get('missing', [])}")
    for name, info in out["declarations"].items():
        unknown = set(info.get("uses_linked", [])) - wanted
        if unknown:
            raise ValueError(f"Unknown linked dependencies for {name}: {sorted(unknown)}")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "input":
        decls = wanted_names()
        (LEAN / "decls.txt").write_text("\n".join(decls) + "\n")
        print(f"{len(decls)} declarations to read")
    elif what == "output":
        out = json.loads((LEAN / "out.json").read_text())
        try:
            validate_names(out, wanted_names())
        except ValueError as exc:
            sys.exit(str(exc))
        src = formal.sources()["mathlib"]
        data = dict(source="mathlib", commit=src["commit"],
                    note="Read from Mathlib with Lean by formal/lean/Extract.lean; Mathlib is "
                         "under the Apache License 2.0.",
                    declarations=out["declarations"])
        path = formal.FORMAL / "data" / "mathlib-lean.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
        print(f"{len(out['declarations'])} declarations in {path}")

    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
