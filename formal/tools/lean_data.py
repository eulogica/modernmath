"""The two ends of the Lean extraction (formal/lean/Extract.lean), for Mathlib or for Tau
Ceti, each run by a job of .github/workflows/formal.yml:

    python3 formal/tools/lean_data.py input [SOURCE]   # write formal/lean/decls.txt
    python3 formal/tools/lean_data.py output [SOURCE]  # formal/lean/out.json -> formal/data/SOURCE-lean.json
    python3 formal/tools/lean_data.py join SOURCE [FILE or REVISION ...]   # no Lean: see below
    python3 formal/tools/lean_data.py compare SOURCE OLD [NEW]             # likewise

SOURCE is mathlib (the default) or tauceti. Extract.lean imports Mathlib; Tau Ceti's root
module re-exports nothing, so for Tau Ceti `input` also writes formal/lean/ExtractTauCeti.lean,
Extract.lean with the imports of the Tau Ceti modules that hold the linked declarations
(the `module` of each in formal/data/tauceti.json, from tools/locate.py). The output is keyed
by the names as formal/links/ spells them: Lean prints `Foo.«structure»` as `Foo.structure`,
and the two spellings name one declaration, while `A.«b.c»` (whose last component is `b.c`)
and `A.b.c` are two (formal.name_parts). `output` fails, after writing, when a linked
declaration was not found or a name that Lean read is not linked.

The form of the data. `uses_linked` keeps, of the linked declarations that a declaration
depends on, only the last steps: those that it does not also reach through another one of
them (`reduced`). The whole lists grow with the square of the number of linked declarations;
these grow with the number. Nothing is lost: formal.reached follows the steps and gives the
whole list back, as the sites do. Each record takes three lines (the kind and the axioms,
`uses_linked`, `uses`), so that git shows and joins the data record by record.

`join` writes formal/data/SOURCE-lean.json from other copies of it, without Lean: from FILEs
(the artifact of the workflow, for example), from REVISIONs of git (such as HEAD MERGE_HEAD
during a merge that stops on this file), or, when none is given, from the file itself. The
copies may be in this form or in the older one, with whole lists. The result has the
declarations that formal/links/ links in this checkout, so `join` also cuts the data of a
branch to the fewer links of the branch below it. Do not let git join the lists line by line:
a declaration that only one side links is then missing from the lists of the other.

`compare` tells whether two copies, each a FILE or a REVISION, say the same: the same
declarations, with the same kind, axioms and `uses`, and the same whole lists of the linked
declarations that each depends on. NEW is the file in formal/data/ when it is not given.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formal  # noqa: E402

LEAN = formal.FORMAL / "lean"
SOURCES = {"mathlib": "Mathlib", "tauceti": "Tau Ceti"}
# What Extract.lean writes for each declaration, and all that the data file keeps.
FIELDS = ("lean_kind", "axioms", "uses_linked", "uses")


def linked(source):
    return sorted({d for ls in formal.links().values() for l in ls if l["source"] == source
                   for d in l["decls"]})


def respeller(decls):
    """name -> the spelling that formal/links/ gives to the same Lean name (formal.name_parts),
    or name itself if none is linked: Lean's `Foo.structure` is filed under `Foo.«structure»`,
    and `A.«b.c»` and `A.b.c` stay apart. If the links spell one name in two ways (check.py
    reports it), the first in sorted order is used."""
    spelling = {}
    for d in sorted(decls):
        spelling.setdefault(formal.name_parts(d), d)
    return lambda name: spelling.get(formal.name_parts(name), name)


def components(steps):
    """The names of steps (name -> names) in groups that reach each other, each group after
    all those that it reaches (Tarjan's algorithm, without recursion). In Lean only mutually
    inductive types reach each other; every other group has one name."""
    number, low, open_, out, stack = {}, {}, set(), [], []
    for root in steps:
        if root in number:
            continue
        work = [(root, iter(steps[root]))]
        number[root] = low[root] = len(number)
        stack.append(root)
        open_.add(root)
        while work:
            name, rest = work[-1]
            for u in rest:
                if u not in number:
                    number[u] = low[u] = len(number)
                    stack.append(u)
                    open_.add(u)
                    work.append((u, iter(steps.get(u, ()))))
                    break
                if u in open_:
                    low[name] = min(low[name], number[u])
            else:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[name])
                if low[name] == number[name]:
                    group = []
                    while not group or group[-1] != name:
                        group.append(stack.pop())
                    open_.difference_update(group)
                    out.append(group)
    return out


def reduced(steps):
    """The shortest lists from which formal.reached gives the same names as from steps
    (name -> names): each keeps the names that are not reached through another. They depend
    only on what reaches what, not on the lists given, so whole lists and the lists of
    Extract.lean give the same result. Names that reach each other, a to c, stand in a ring
    (a: b, b: c, c: a), and the first of them has the steps out of the ring."""
    groups = components(steps)
    place = {name: i for i, group in enumerate(groups) for name in group}
    below, out = [], {}  # below[i]: the groups that group i reaches, as the bits of a number
    for i, group in enumerate(groups):
        found, keep = 0, []
        # From the last group down: one that reaches another comes after it.
        for j in sorted({place[u] for name in group for u in steps.get(name, ())} - {i}, reverse=True):
            if not found >> j & 1:
                keep.append(min(groups[j]))
                found |= below[j] | 1 << j
        below.append(found)
        ring = sorted(group)
        for name, following in zip(ring, ring[1:] + ring[:1]):
            out[name] = [following] if len(ring) > 1 else []
        out[ring[0]] = sorted(out[ring[0]] + keep)
    return out


def cut(steps, names):
    """For each of names, those of names that it reaches through steps with none of them in
    between, as Extract.lean lists them: a declaration that is not linked is stepped over."""
    out = {}
    for start in names:
        seen, stack, hits = {start}, [start], []
        while stack:
            for u in steps.get(stack.pop(), ()):
                if u not in seen:
                    seen.add(u)
                    (hits if u in names else stack).append(u)
        out[start] = hits
    return out


def without_record(declarations):
    """The names in the lists that have no record: what they depend on is not known, and is
    missing from every list that is followed through them."""
    return sorted({u for info in declarations.values() for u in info.get("uses_linked", [])}
                  - set(declarations))


def text_of(data):
    """The text of the data file: JSON, with uses_linked reduced, in the order of the names,
    and three lines for a record."""
    dump = lambda value: json.dumps(value, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
    declarations = data["declarations"]
    lists = reduced({name: info.get("uses_linked", []) for name, info in declarations.items()})
    records = []
    for name in sorted(declarations):
        info = dict(declarations[name], uses_linked=lists[name])
        fields = [f"{dump(k)}:{dump(info[k])}" for k in FIELDS if k in info]
        first = [f for f in fields if not f.startswith('"uses')]
        rest = [f for f in fields if f.startswith('"uses')]
        records.append(f"{dump(name)}:{{" + ",\n ".join([",".join(first)] + rest) + "}")
    head = "".join(f"{dump(k)}:{dump(data[k])},\n" for k in ("source", "commit", "note") if k in data)
    return "{\n" + head + '"declarations":{\n' + ",\n".join(records) + "\n}}\n"


def path_of(source):
    return formal.FORMAL / "data" / f"{source}-lean.json"


def problems():
    """What is wrong with the form of the data files, for formal/tools/check.py."""
    out = []
    for source in SOURCES:
        if not path_of(source).exists():
            continue
        text = path_of(source).read_text(encoding="utf-8")
        data = json.loads(text)
        unknown = without_record(data["declarations"])
        if unknown:
            out.append(f"formal/data/{source}-lean.json: no record for {some(unknown)}, which "
                       "uses_linked names: take the data of a Lean run (formal/README.md)")
        elif text != text_of(data):
            out.append(f"formal/data/{source}-lean.json is not as lean_data.py writes it (edited or "
                       f"joined by hand, or in the older form with whole lists): run python3 "
                       f"formal/tools/lean_data.py join {source}")
    return out


def some(names, most=10):
    return ", ".join(names[:most]) + (f" and {len(names) - most} more" if len(names) > most else "")


def read_copy(source, place):
    """The data in a file, or in formal/data/SOURCE-lean.json at a revision of git."""
    if Path(place).is_file():
        text = Path(place).read_text(encoding="utf-8")
    else:
        name = f"{place}:formal/data/{source}-lean.json"
        shown = subprocess.run(["git", "show", name], cwd=formal.ROOT, capture_output=True)
        if shown.returncode:
            sys.exit(f"{place} is not a file, and git has no {name}")
        text = shown.stdout.decode("utf-8")
    data = json.loads(text)
    pin = formal.sources()[source]["commit"]
    if (data["source"], data["commit"]) != (source, pin):
        sys.exit(f"{place} has {data['source']} at {data['commit']}; formal/sources.yaml pins "
                 f"{source} at {pin}")
    return data


def join(source, places, decls):
    """The data of the declarations decls from the copies at places (see the top)."""
    copies = [read_copy(source, place) for place in places]
    declarations = {}
    for data in copies:
        for name, info in data["declarations"].items():
            record = declarations.setdefault(name, dict(info, uses_linked=set()))
            record["uses_linked"] |= set(info.get("uses_linked", []))
    unknown = without_record(declarations)
    if unknown:
        sys.exit(f"No record for {some(unknown)}, which uses_linked names, so what they depend on "
                 "is not known. Give a copy that has them too, or run Lean (formal/README.md).")
    names = {d for d in decls if d in declarations}
    lists = cut({name: info["uses_linked"] for name, info in declarations.items()}, names)
    if not any(set(decls) <= set(data["declarations"]) for data in copies):
        print("No copy has every linked declaration, so this is not yet exact: a dependency "
              "between declarations of two copies is missing where it passes through no linked "
              "declaration. Take the data of the Lean run on the joined links when it is done.")
    return dict(copies[0], declarations={name: dict(declarations[name], uses_linked=lists[name])
                                         for name in names})


def whole(data):
    """Name -> the set of all linked declarations that it depends on, as the sites read it
    from this copy: by following the steps, or, in the older form, from the lists as they are."""
    lists = {name: info.get("uses_linked", []) for name, info in data["declarations"].items()}
    if any(sorted(lists[name]) != steps for name, steps in reduced(lists).items() if name in lists):
        return {name: set(us) for name, us in lists.items()}
    return {name: formal.reached(lists, name) for name in lists}


def differences(old, new):
    """The differences between two copies, one line for each (see the top), and how many
    dependencies the whole lists of each have."""
    out = []
    a, b = old["declarations"], new["declarations"]
    out += [f"{name}: only in the old copy" for name in sorted(set(a) - set(b))]
    out += [f"{name}: only in the new copy" for name in sorted(set(b) - set(a))]
    before, after = whole(old), whole(new)
    for name in sorted(set(a) & set(b)):
        out += [f"{name}: another {k}" for k in FIELDS
                if k != "uses_linked" and a[name].get(k) != b[name].get(k)]
        for more, less, copy in ((before, after, "old"), (after, before, "new")):
            only = sorted(more[name] - less[name])
            if only:
                out.append(f"{name}: only the {copy} copy has it depend on {some(only)}")
    return out, sum(map(len, before.values())), sum(map(len, after.values()))


def compare(source, old, new):
    found, before, after = differences(read_copy(source, old), read_copy(source, new))
    for line in found:
        print(line)
    print(f"{before} dependencies in the old copy, {after} in the new one, "
          f"{len(found) or 'no'} difference{'' if len(found) == 1 else 's'}")
    return bool(found)


def write(source, data, decls):
    """Write the data file, then fail unless it has the declarations decls and no others."""
    declarations = data["declarations"]
    path_of(source).write_text(text_of(data), encoding="utf-8", newline="\n")
    print(f"{len(declarations)} declarations in {path_of(source)}")
    missing = sorted(set(decls) - set(declarations))
    unlinked = sorted(set(declarations) - set(decls))
    if missing or unlinked:
        sys.exit("The names read by Lean differ from the links. "
                 f"Not found by Lean: {', '.join(missing) or 'none'}. "
                 f"Read but not linked: {', '.join(unlinked) or 'none'}.")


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
    places = sys.argv[3:]
    allowed = {"input": (0,), "output": (0,), "join": range(100), "compare": (1, 2)}
    if source not in SOURCES or len(places) not in allowed.get(what, ()):
        sys.exit(__doc__)
    if what == "compare":
        sys.exit(compare(source, *(places + [path_of(source)])[:2]))
    decls = linked(source)
    if what == "join":
        write(source, join(source, places or [path_of(source)], decls), decls)
        return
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
    respell = respeller(decls)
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
    write(source, data, decls)


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # for a console that is not UTF-8
    main()
