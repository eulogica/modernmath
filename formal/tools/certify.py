#!/usr/bin/env python3
"""Write the certificates of ModernMath's Lean proofs from the reports of `lake comparator`.

Run by .github/workflows/certify.yml after `lake comparator --json` has judged each entry
configured in formal/lean/comparator/<area>/<entry>.json (one report per configuration,
named <area>__<entry>.json). For every statement of ModernMath whose Lean statements the
comparison accepted, it writes <tag>.json, the certificate described in LEAN-PLAN.md
("What a certificate is").

Which statement of ModernMath a theorem of a statement file formalises is read from its
docstring, which names the label: "(ModernMath, `thm:open-mapping`)". A statement whose
Lean statements are all certified is certified in full; one with some of them certified
is certified in part, and the certificate lists which.

Usage: python3 formal/tools/certify.py REPORTS_DIR OUT_DIR [--run URL]
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
LEAN = ROOT / "formal" / "lean"
DOC_THEOREM = re.compile(r"/--(?P<doc>(?:(?!-/).)*?)-/\s*theorem\s+(?P<name>[^\s({\[:]+)"
                         r"(?P<stmt>.*?):=", re.S)
LABEL = re.compile(r"ModernMath,\s*`([a-z]+:[\w:.-]+)`")
NAMESPACE = re.compile(r"^namespace\s+(\S+)", re.M)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def module_file(module):
    return LEAN / (module.replace(".", "/") + ".lean")


def statements(module):
    """The theorems of a statement file: full name -> (label, statement text)."""
    text = module_file(module).read_text(encoding="utf-8")
    ns = NAMESPACE.search(text)
    prefix = ns.group(1) + "." if ns else ""
    out = {}
    for m in DOC_THEOREM.finditer(text):
        lab = LABEL.search(m.group("doc"))
        stmt = " ".join(m.group("stmt").split())
        out[prefix + m.group("name")] = (lab.group(1) if lab else None, stmt)
    return out


def tags():
    out = {}
    for line in (ROOT / "latex" / "tags").read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2:
            out[parts[1]] = parts[0]
    return out


def mathlib_commit():
    manifest = LEAN / "lake-manifest.json"
    if manifest.exists():
        for p in json.loads(manifest.read_text(encoding="utf-8")).get("packages", []):
            if p.get("name") == "mathlib":
                return p.get("rev")
    m = re.search(r'rev\s*=\s*"([0-9a-f]+)"', (LEAN / "lakefile.toml").read_text(encoding="utf-8"))
    return m.group(1) if m else None


def repo_commit():
    sha = os.environ.get("GITHUB_SHA")
    if sha:
        return sha
    out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True)
    return out.stdout.strip()


def judgements(report):
    """The verdict of each step of the comparison, and of each kernel."""
    r = report.get("report", {})
    steps = {k: v.get("judgement") for k, v in r.items() if isinstance(v, dict) and "judgement" in v}
    kernels = {k: v.get("judgement") for k, v in r.get("kernel_reports", {}).items()}
    return steps, kernels


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("reports")
    ap.add_argument("out")
    ap.add_argument("--run")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tag_of = tags()
    toolchain = (LEAN / "lean-toolchain").read_text(encoding="utf-8").strip()
    common = dict(toolchain=toolchain, mathlib=mathlib_commit(), modernmath=repo_commit(),
                  run=a.run, issued=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    written, failed = 0, 0
    for path in sorted(Path(a.reports).glob("*.json")):
        area, entry = path.stem.split("__", 1)
        config_path = LEAN / "comparator" / area / f"{entry}.json"
        config = json.loads(config_path.read_text(encoding="utf-8"))
        try:
            report = json.loads(path.read_text(encoding="utf-8") or "{}")
        except json.JSONDecodeError:
            report = {}
        steps, kernels = judgements(report)
        accepted = report.get("judgement") == "accepted"
        if not accepted:
            failed += 1
            print(f"{area}/{entry}: not accepted ({report.get('judgement')}); steps: {steps}")
            continue
        stmts = statements(config["challenge_module"])
        files = [module_file(config["challenge_module"]), module_file(config["solution_module"]),
                 config_path]
        files += sorted((LEAN / "ModernMath" / "Defs").rglob("*.lean"))
        sources = {f.relative_to(ROOT).as_posix(): sha256(f.read_text(encoding="utf-8")) for f in files}
        # The reviews of the statement file's declarations that are current (ledger.py).
        stmt_file = module_file(config["challenge_module"]).relative_to(LEAN).as_posix()
        reviewed = {it["decl"]: it["review"] for it in ledger.classify(ledger.native(), ledger.reviews())
                    if it["file"] == stmt_file and it["group"] == 2}
        by_label = {}
        for name in config["theorem_names"]:
            label, stmt = stmts.get(name, (None, None))
            if not label:
                print(f"{area}/{entry}: {name} names no statement of ModernMath; skipped")
                continue
            by_label.setdefault(label, []).append(dict(decl=name, statement=stmt,
                                                       statement_sha256=sha256(stmt),
                                                       reviewed=reviewed.get(name)))
        for label, decls in by_label.items():
            all_decls = [n for n, (l, _) in stmts.items() if l == label]
            tag = tag_of.get(label)
            cert = dict(
                label=label, tag=tag, entry=f"{area}/{entry}",
                coverage="full" if len(decls) == len(all_decls) else "part",
                certified=decls,
                not_yet_proved=[n for n in all_decls if n not in {d["decl"] for d in decls}],
                statement_file=module_file(config["challenge_module"]).relative_to(ROOT).as_posix(),
                proof_file=module_file(config["solution_module"]).relative_to(ROOT).as_posix(),
                axioms=config["permitted_axioms"],
                checks=dict(tool="lake comparator --paranoid", sandboxed=report.get("sandboxed"),
                            steps=steps, kernels=kernels, judgement=report.get("judgement")),
                # Whether a person has read the Lean statements against the entry, from
                # formal/reviews.yaml (see formal/LEDGER.md): until every certified Lean
                # statement has a current review, the certificate shows that the Lean
                # statements are proved, not that they say what the entry says.
                reviewed=all(d["reviewed"] for d in decls),
                sources=sources, **common)
            name = f"{tag or label.replace(':', '-')}.json"
            (out / name).write_text(json.dumps(cert, ensure_ascii=False, indent=1) + "\n",
                                     encoding="utf-8", newline="\n")
            written += 1
            print(f"{label} ({tag}): {cert['coverage']}, {len(decls)} of {len(all_decls)} Lean statements")
    print(f"Wrote {written} certificates; {failed} comparisons not accepted")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
