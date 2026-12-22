"""The two ends of the Lean extraction (formal/lean/Extract.lean), for Mathlib (run by
.github/workflows/formal.yml) or for Tau Ceti (run by hand, formal/README.md):

    python3 formal/tools/lean_data.py input [SOURCE]   # write formal/lean/decls.txt
    python3 formal/tools/lean_data.py output [SOURCE]  # formal/lean/out.json -> formal/data/SOURCE-lean.json

SOURCE is mathlib (the default) or tauceti. Extract.lean imports Mathlib; Tau Ceti's root
module re-exports nothing, so for Tau Ceti `input` also writes formal/lean/ExtractTauCeti.lean,
Extract.lean with the imports of the Tau Ceti modules that hold the linked declarations
(the `module` of each in formal/data/tauceti.json, from tools/locate.py). The output is keyed
by the names as formal/links/ spells them: Lean prints `Foo.«structure»` as `Foo.structure`,
and the two spellings name one declaration. `output` fails, after writing, when a linked
declaration was not found or a name that Lean read is not linked.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

LEAN = formal.FORMAL / "lean"
SOURCES = {"mathlib": "Mathlib", "tauceti": "Tau Ceti"}
# What Extract.lean writes for each declaration, and all that the data file keeps.
FIELDS = ("lean_kind", "signature", "axioms", "uses_linked", "uses")


def linked(source):
    return sorted({d for ls in formal.links().values() for l in ls if l["source"] == source
                   for d in l["decls"]})


def plain(name):
    """A name as Lean prints it: without the «» that quote a component."""
    return re.sub(r"«([^»]*)»", r"\1", name)


def extract_tauceti(decls):
    """Extract.lean, importing the Tau Ceti modules of the linked declarations."""
    located = formal.data().get("tauceti", {}).get("declarations", {})
    unlocated = [d for d in decls if not located.get(d, {}).get("module")]
    if unlocated:
        sys.exit("Not located in formal/data/tauceti.json (run formal/tools/locate.py): "
                 + ", ".join(unlocated))
    modules = sorted({located[d]["module"] for d in decls})
    text = (LEAN / "Extract.lean").read_text(encoding="utf-8")
    if text.count("\nimport Mathlib\n") != 1:
        sys.exit("formal/lean/Extract.lean must import Mathlib on one line")
    head = ("-- Written by formal/tools/lean_data.py input tauceti from Extract.lean: "
            "do not edit.\n")
    text = head + text.replace("\nimport Mathlib\n",
                               "\n" + "".join(f"import {m}\n" for m in modules), 1)
    (LEAN / "ExtractTauCeti.lean").write_text(text, encoding="utf-8", newline="\n")
    return modules


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    source = sys.argv[2] if len(sys.argv) > 2 else "mathlib"
    if what not in ("input", "output") or source not in SOURCES or len(sys.argv) > 3:
        sys.exit(__doc__)
    decls = linked(source)
    if what == "input":
        (LEAN / "decls.txt").write_text("\n".join(decls) + "\n", encoding="utf-8", newline="\n")
        print(f"{len(decls)} declarations to read")
        if source == "tauceti":
            modules = extract_tauceti(decls)
            print(f"formal/lean/ExtractTauCeti.lean imports {len(modules)} Tau Ceti modules; "
                  "build them (lake build " + " ".join(modules[:2]) + " ...), then run "
                  "lake env lean ExtractTauCeti.lean")
        return
    out = json.loads((LEAN / "out.json").read_text(encoding="utf-8"))
    spelling = {plain(d): d for d in decls}
    respell = lambda n: spelling.get(n, n)  # noqa: E731
    declarations = {}
    for name, info in out["declarations"].items():
        record = {k: info[k] for k in FIELDS if k in info}
        record["uses_linked"] = [respell(u) for u in record.get("uses_linked", [])]
        declarations[respell(name)] = record
    src = formal.sources()[source]
    data = dict(source=source, commit=src["commit"],
                note=f"Read from {SOURCES[source]} with Lean by formal/lean/Extract.lean; "
                     f"{SOURCES[source]} is under the {src.get('licence', 'Apache License 2.0')}.",
                declarations=declarations)
    path = formal.FORMAL / "data" / f"{source}-lean.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                    encoding="utf-8", newline="\n")
    print(f"{len(declarations)} declarations in {path}")
    missing = sorted(set(decls) - set(declarations))
    unlinked = sorted(set(declarations) - set(decls))
    if missing or unlinked:
        sys.exit("The names read by Lean differ from the links. "
                 f"Not found by Lean: {', '.join(missing) or 'none'}. "
                 f"Read but not linked: {', '.join(unlinked) or 'none'}.")


if __name__ == "__main__":
    main()
