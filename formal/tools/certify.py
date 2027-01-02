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
from certificate_checks import (declarations, dependency_lock, git_head, local_inputs, read_json, reconcile,
                                require, validate_certificate, validate_report)


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def module_file(module):
    return LEAN / (module.replace(".", "/") + ".lean")


def statements(module):
    """The theorems of a statement file: full name -> (label, statement text), read with
    the shared fail-closed docstring convention (certificate_checks.declarations); also
    used by formalization_yaml.py."""
    return declarations(module_file(module).read_text(encoding="utf-8"))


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


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("reports")
    ap.add_argument("out")
    ap.add_argument("--run")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    require(not any(out.iterdir()), "certificate output directory is not empty")
    tag_of = tags()
    toolchain = (LEAN / "lean-toolchain").read_text(encoding="utf-8").strip()
    commit = repo_commit()
    require(commit == git_head(ROOT), "issuer checkout commit mismatch")
    mathlib = mathlib_commit()
    lock = dependency_lock(LEAN, mathlib)
    common = dict(toolchain=toolchain, mathlib=mathlib, modernmath=commit,
                  dependency_lock=lock,
                  run=a.run, issued=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    issued = {}  # name -> certificate; nothing is written until every report has passed
    reports = sorted(Path(a.reports).glob("*.json"))
    configs = {f"{p.parent.name}__{p.stem}.json"
               for p in (LEAN / "comparator").glob("*/*.json")}
    require(bool(configs) and {p.name for p in reports} == configs,
            "reports do not cover the complete nonempty configuration set")
    for path in reports:
        area, entry = path.stem.split("__", 1)
        config_path = LEAN / "comparator" / area / f"{entry}.json"
        config = read_json(config_path)
        report = read_json(path)
        # The workflow has already required every comparator exit status to be 0.
        # Independently require all report judgements and the reported config here.
        checks = validate_report(report, config)
        # The shared, fail-closed reading of the docstring convention (certificate_checks).
        stmts = declarations(module_file(config["challenge_module"]).read_text(encoding="utf-8"))
        files = [module_file(config["challenge_module"]), module_file(config["solution_module"]),
                 config_path]
        inputs = local_inputs(ROOT, {f.relative_to(ROOT).as_posix() for f in files[:2]})
        inputs.add(config_path.relative_to(ROOT).as_posix())
        sources = {p: sha256((ROOT / p).read_text(encoding="utf-8")) for p in sorted(inputs)}
        # The reviews of the statement file's declarations that are current (ledger.py).
        stmt_file = module_file(config["challenge_module"]).relative_to(LEAN).as_posix()
        reviewed = {it["decl"]: it["review"] for it in ledger.classify(ledger.native(), ledger.reviews())
                    if it["file"] == stmt_file and it["group"] == 2}
        by_label = {}
        for name in config["theorem_names"]:
            label, stmt = stmts.get(name, (None, None))
            if not label:
                raise ValueError(f"{area}/{entry}: {name} names no statement of ModernMath")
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
                checks=checks,
                # Whether a person has read the Lean statements against the entry, from
                # formal/reviews.yaml (see formal/LEDGER.md): until every certified Lean
                # statement has a current review, the certificate shows that the Lean
                # statements are proved, not that they say what the entry says.
                reviewed=all(d["reviewed"] for d in decls),
                sources=sources, **common)
            validate_certificate(cert, tag)
            reconcile(cert, ROOT)
            name = f"{tag}.json"
            require(name not in issued, f"duplicate certificate for {tag}")
            issued[name] = cert
            print(f"{label} ({tag}): {cert['coverage']}, {len(decls)} of {len(all_decls)} Lean statements")
    require(bool(issued), "no certificates produced")
    # Every report and certificate has passed: only now is anything written, so that a
    # failure never leaves a partial set of certificates behind.
    for name, cert in sorted(issued.items()):
        (out / name).write_text(json.dumps(cert, ensure_ascii=False, indent=1) + "\n",
                                encoding="utf-8", newline="\n")
    print(f"Wrote {len(issued)} certificates; every comparison accepted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
