#!/usr/bin/env python3
"""formal/lean/formalization.yaml: the self-report of ModernMath's Lean library, in the
format of the Mathlib Initiative (https://github.com/mathlib-initiative/formalization.yaml,
version v0.4).

The file has two parts. Everything above the line MARKER is written by hand: the project,
how its code was produced, its fidelity, its review and its acknowledgements. Everything
below that line is written by this script from the repository:

* sources: the entries of ModernMath that the library formalises, one for each
  configuration in formal/lean/comparator/;
* classification: their MSC2020 codes (msc/entries.tsv) and the arXiv categories of their
  areas (ARXIV below);
* status: the sorries left in the proof and definition files, the axioms that
  `lake comparator` permits, and the main results, the theorems it checks;
* alignment: every definition and statement of ModernMath that the library states, with
  its Lean declaration and whether it is proved;
* related_formalizations: the libraries that formal/lean/lakefile.toml requires, at their
  pinned commits.

Run it after changing the Lean library or its comparator configurations, and commit the
result. The build runs it with --check, which fails when the file is out of date, when the
hand-written part lacks a field that the format requires, or when it says that the code
is unchecked although formal/reviews.yaml records a review of ModernMath's own code.

Usage:
  python3 formal/tools/formalization_yaml.py           write formal/lean/formalization.yaml
  python3 formal/tools/formalization_yaml.py --check   fail if it is not up to date (run by the build)
"""
import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "latex" / "tools"))
import certify  # noqa: E402
import layout  # noqa: E402

LEAN = ROOT / "formal" / "lean"
OUT = LEAN / "formalization.yaml"
SHOWN = "formal/lean/formalization.yaml"
MARKER = ("# ---- Written by formal/tools/formalization_yaml.py from here on: "
          "do not edit below this line. ----")
VERSION = "v0.4"
METHODS = {"manual", "copilot", "agent", "autonomous", "other"}
HAND_KEYS = {"version", "project", "repository", "automation", "fidelity", "review",
             "acknowledgements"}
# The arXiv category of each area of MSC2020 that holds Lean code. An area that gains Lean
# code needs its line here: --check fails until it has one.
ARXIV = {
    "03": "math.LO",  # Mathematical logic and foundations: Logic
    "46": "math.FA",  # Functional analysis
}
DOC_DEF = re.compile(r"/--(?P<doc>(?:(?!-/).)*?)-/\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?"
                     r"(?:def|abbrev|structure|class|inductive)\s+(?P<name>[^\s({\[:]+)", re.S)
DECL_START = re.compile(r"^(?:@\[|theorem\s|lemma\s|def\s|abbrev\s|instance\s|structure\s|"
                        r"class\s|inductive\s|noncomputable\s|private\s|protected\s|end\b|"
                        r"namespace\s|section\b|variable\b|open\s)", re.M)


def code_only(text):
    """The Lean code of a file without its comments, docstrings and string literals."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        two = text[i:i + 2]
        if two == "/-":
            depth, i = depth + 1, i + 2
        elif depth and two == "-/":
            depth, i = depth - 1, i + 2
        elif depth:
            i += 1
        elif two == "--":
            while i < n and text[i] != "\n":
                i += 1
        elif text[i] == '"':
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def sorries(text):
    return len(re.findall(r"\bsorry\b", code_only(text)))


def theorem_sorries(text, full_name):
    """The sorries in the declaration of one theorem of a proof file."""
    code = code_only(text)
    short = full_name.rsplit(".", 1)[-1]
    m = re.search(rf"^theorem\s+{re.escape(short)}\b", code, re.M)
    if not m:
        raise SystemExit(f"formalization_yaml.py: no theorem {short} in its proof file")
    nxt = DECL_START.search(code, m.end())
    return sorries(code[m.start():nxt.start() if nxt else len(code)])


def rel(path):
    """A path as the file formal/lean/formalization.yaml names it: from formal/lean."""
    return Path(path).relative_to(LEAN).as_posix()


def definitions(module_path):
    """The definitions of a definition file: full name -> label of ModernMath."""
    if not module_path.exists():
        return {}
    text = module_path.read_text(encoding="utf-8")
    ns = certify.NAMESPACE.search(text)
    prefix = ns.group(1) + "." if ns else ""
    out = {}
    for m in DOC_DEF.finditer(text):
        lab = certify.LABEL.search(m.group("doc"))
        out[prefix + m.group("name")] = lab.group(1) if lab else None
    return out


def entry_title(stem):
    for line in (ROOT / layout.myst_rel(stem)).read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise SystemExit(f"formalization_yaml.py: no title in {layout.myst_rel(stem)}")


def msc_codes():
    """Stem -> (primary, secondary codes), from msc/entries.tsv."""
    out = {}
    for line in (ROOT / "msc" / "entries.tsv").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        cols = line.split("\t")
        out[cols[0]] = (cols[1], cols[2].split() if len(cols) > 2 else [])
    return out


def generated():
    """The part of the file below MARKER, as a mapping."""
    tag_of, codes = certify.tags(), msc_codes()
    sources, arxiv, msc, main_results, alignment = [], set(), set(), [], []
    axioms, n_defs, n_stmts = {}, 0, 0
    for config_path in sorted((LEAN / "comparator").glob("*/*.json")):
        stem = config_path.relative_to(LEAN / "comparator").with_suffix("").as_posix()
        config = json.loads(config_path.read_text(encoding="utf-8"))
        challenge, solution = config["challenge_module"], config["solution_module"]
        proved = config.get("theorem_names") or []
        axioms.update(dict.fromkeys(config.get("permitted_axioms") or []))
        proof_file = certify.module_file(solution)
        proof_text = proof_file.read_text(encoding="utf-8")
        statement_file = certify.module_file(challenge)
        defs = definitions(certify.module_file(challenge.replace(".Statements.", ".Defs.")))
        stmts = certify.statements(challenge)
        n_defs, n_stmts = n_defs + len(defs), n_stmts + len(stmts)

        def tagged(label):
            return f"{label} (tag {tag_of[label]})" if label in tag_of else str(label)

        sources.append({
            "title": entry_title(stem),
            "contributors": [{"name": "LogicArtificialis", "role": "editor"}],
            "id": f"{layout.SITE}/{layout.myst_slug(stem)}",
            "type": "encyclopaedia entry",
            "location": ", ".join(dict.fromkeys(tagged(stmts[d][0]) for d in stmts)),
            "relationship": "formalizes",
            "note": ("An entry of ModernMath, whose own Lean library this is; each statement "
                     "of the entry cites the works it comes from."),
            "license": layout.LICENCE,
            "author_endorsement": "n/a",
        })
        primary, secondary = codes.get(stem, (None, []))
        if not primary:
            raise SystemExit(f"formalization_yaml.py: {stem} has no line in msc/entries.tsv")
        msc.update([primary, *secondary])
        area = primary[:2]
        if area not in ARXIV:
            raise SystemExit(f"formalization_yaml.py: the area {area} has Lean code; add its "
                             "arXiv category to ARXIV in formal/tools/formalization_yaml.py")
        arxiv.add(ARXIV[area])
        for decl in proved:
            label = stmts.get(decl, (None,))[0]
            main_results.append({
                "declaration": decl,
                "file": rel(proof_file),
                "sorry_count": theorem_sorries(proof_text, decl),
                "axioms": list(config.get("permitted_axioms") or []),
                "comparator_config": rel(config_path),
                "modernmath": {"label": label, "tag": tag_of.get(label),
                               "page": f"{layout.SITE}/latex/tag/{tag_of[label]}.html"
                               if label in tag_of else None},
            })
        for decl, label in defs.items():
            alignment.append({"source": tagged(label), "lean": decl,
                              "module": rel(certify.module_file(
                                  challenge.replace(".Statements.", ".Defs."))),
                              "status": "defined"})
        for decl, (label, _) in stmts.items():
            done = decl in proved
            alignment.append({
                "source": tagged(label), "lean": decl, "module": rel(statement_file),
                "status": "proved" if done else "in-progress",
                "note": (f"proved in {rel(proof_file)}; lake comparator checks it against the "
                         "statement file" if done else
                         "stated in Lean, with sorry in the statement file; not yet proved"),
            })
    proof_files = sorted((LEAN / "ModernMath" / "Proofs").rglob("*.lean"))
    def_files = sorted((LEAN / "ModernMath" / "Defs").rglob("*.lean"))
    in_defs = sum(sorries(f.read_text(encoding="utf-8")) for f in def_files)
    in_proofs = sum(sorries(f.read_text(encoding="utf-8")) for f in proof_files)
    n_proved = len(main_results)
    status = {
        "scope": (f"ModernMath's own Lean code for {len(sources)} entries of ModernMath, with "
                  f"{n_defs} definitions and {n_stmts} statements in statement files, of "
                  f"which {n_proved} are proved in proof files and checked by lake comparator "
                  f"and {n_stmts - n_proved} are stated with sorry. Other statements of "
                  "ModernMath are linked to declarations of Mathlib or Tau Ceti that "
                  "formalise them (formal/links/); that code is not part of this library."),
        "sorry_count": in_proofs + in_defs,
        "sorry_in_definitions": in_defs,
        "axioms": list(axioms),
        "main_results": main_results,
    }
    lakefile = tomllib.loads((LEAN / "lakefile.toml").read_text(encoding="utf-8"))
    libraries = yaml.safe_load((ROOT / "formal" / "sources.yaml").read_text(encoding="utf-8"))
    by_repo = {v.get("repository", "").rstrip("/"): v for v in libraries.values()
               if isinstance(v, dict)}
    related = []
    for req in lakefile.get("require", []):
        url = req.get("git", "").removesuffix(".git").rstrip("/")
        name = by_repo.get(url, {}).get("name", req["name"])
        related.append({"id": url, "relationship": "builds-on",
                        "note": f"{name}, imported at commit {req.get('rev')}",
                        "revision": req.get("rev")})
    return {
        "sources": sources,
        "classification": {"arxiv": sorted(arxiv), "msc2020": sorted(msc)},
        "status": status,
        "alignment": {"namespace": "ModernMath", "statements": alignment},
        "related_formalizations": related,
    }


def check_hand(hand_text, reviews=None):
    """The problems of the hand-written part, as messages (reviews: the records of
    formal/reviews.yaml, read from it when not given)."""
    hand = yaml.safe_load(hand_text) or {}
    problems = [f"the key {k} belongs below the marker line" for k in hand if k not in HAND_KEYS]
    if hand.get("version") != VERSION:
        problems.append(f'version must be "{VERSION}"')
    project = hand.get("project") or {}
    for k in ("name", "authors", "license"):
        if not project.get(k):
            problems.append(f"project.{k} is required")
    methods = (hand.get("automation") or {}).get("methods") or []
    if not methods:
        problems.append("automation.methods is required")
    for m in methods:
        if (m or {}).get("method") not in METHODS:
            problems.append(f"automation.methods: method must be one of {sorted(METHODS)}")
    review = hand.get("review") or {}
    if not review.get("status"):
        problems.append("review.status is required")
    if reviews is None:
        reviews = (yaml.safe_load((ROOT / "formal" / "reviews.yaml").read_text(encoding="utf-8"))
                   or {}).get("reviews") or []
    if review.get("status") == "unchecked" and any(
            r.get("source") == "modernmath" for r in reviews):
        problems.append("review.status is unchecked, but formal/reviews.yaml records a review "
                        "of ModernMath's own code: say which review the code has had")
    return problems


class Dumper(yaml.SafeDumper):
    """Writes every value where it stands, with no anchors or aliases."""
    def ignore_aliases(self, data):
        return True


# Strings that a YAML 1.2 reader (the schema's validators, for one) would take for a number,
# a boolean or null, such as the MSC2020 code 03E15, which PyYAML, a YAML 1.1 writer, leaves
# unquoted: they are written in double quotes.
NOT_A_STRING = re.compile(r"[-+]?(?:[0-9][0-9_]*(?:\.[0-9_]*)?|\.[0-9_]+)(?:[eE][-+]?[0-9]+)?"
                          r"|0[xob][0-9a-fA-F_]+|[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN)"
                          r"|true|True|TRUE|false|False|FALSE|null|Null|NULL|~|yes|no|on|off|")


def represent_str(dumper, data):
    if NOT_A_STRING.fullmatch(data):
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style='"')
    return dumper.represent_str(data)


Dumper.add_representer(str, represent_str)


def render(hand_text):
    body = yaml.dump(generated(), Dumper=Dumper, sort_keys=False, allow_unicode=True, width=92)
    return hand_text.rstrip("\n") + "\n\n" + MARKER + "\n" + body


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = OUT.read_text(encoding="utf-8")
    if MARKER not in text:
        sys.exit(f"{SHOWN}: the hand-written part must end with the line\n{MARKER}")
    hand = text.split(MARKER, 1)[0]
    problems = check_hand(hand)
    if problems:
        sys.exit(f"{SHOWN}, the part written by hand:\n  " + "\n  ".join(problems))
    new = render(hand)
    if a.check:
        if new != text:
            sys.exit(f"{SHOWN} is out of date: run "
                     "python3 formal/tools/formalization_yaml.py and commit the result")
        print(f"{SHOWN} is up to date")
        return
    OUT.write_text(new, encoding="utf-8")
    print(f"wrote {SHOWN}")


if __name__ == "__main__":
    main()
