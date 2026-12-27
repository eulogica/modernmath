#!/usr/bin/env python3
"""Authenticate the certificates that a build of the sites is about to read.

The build fetches the certificates from the branch formal-data, which only certify.yml
writes but which a reader of the site cannot inspect. Before the sites read them
(formal/tools/formal.py, read_certificates), this script checks each certificate's
signed provenance with the strict policy that the workflow *Check a certificate again*
uses (certificate_checks.gh_verify_command): GitHub's artifact attestation must have
been made by certify.yml on main, on a GitHub-hosted runner, at the commit the
certificate names, over exactly these bytes and under the file name <tag>.json. It also
requires that commit to be in the history of the commit being built, so that a
certificate issued from a branch that never reached main does not count.

It writes a verification manifest, by default _certificates.verification.json beside
(never inside) the certificate folder, so that formal-data cannot supply its own. A
certificate counts on the sites only if the manifest records it as authenticated with
the SHA-256 of the file the sites read. The script never fails the build because of a
certificate: an unverifiable certificate is recorded as such and counts for nothing.

What this does NOT establish: that the Lean proofs are correct (the comparator report
inside the certificate is a claim of the signing run, which a reader can re-run with
recheck.yml), or that a person has reviewed the Lean statements (formal/reviews.yaml).

Usage: python3 formal/tools/verify_certificates.py [FOLDER] [--out FILE]
           [--repo eulogica/modernmath] [--formal-data-commit SHA] [--gh gh]
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import certificate_checks as cc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
POLICY = ("gh attestation verify: signer workflow certify.yml on refs/heads/main, source and "
          "signer digest = certificate commit, GitHub-hosted runner, SLSA v1 predicate; signed "
          "subject <tag>.json with the file's SHA-256; Fulcio run = certificate run; "
          "certificate commit is an ancestor of the built commit")


def is_ancestor(commit, root=ROOT):
    """Whether commit is in the history of the checkout being built."""
    out = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", commit, "HEAD"],
                         capture_output=True, text=True)
    if out.returncode in (0, 1):
        return out.returncode == 0
    raise ValueError(f"cannot decide ancestry of {commit} (shallow clone?): {out.stderr.strip()}")


def verify_one(path, repo, gh="gh", root=ROOT):
    """The manifest record of one certificate file. Never raises."""
    record = {"sha256": cc.file_sha256(path), "authenticated": False}
    try:
        tag = path.name[:-5]
        c = cc.validate_certificate(cc.read_json(path), tag)
        record.update(tag=tag, label=c["label"], commit=c["modernmath"], run=c.get("run"))
        command = cc.gh_verify_command(path, repo, c["modernmath"], gh=gh)
        out = subprocess.run(command, capture_output=True, text=True, timeout=300)
        if out.returncode != 0:
            raise ValueError("gh attestation verify failed: "
                             + (out.stderr.strip().splitlines() or ["no output"])[-1])
        verified = json.loads(out.stdout, object_pairs_hook=cc.unique_object)
        record["attestation"] = cc.validate_provenance(c, repo, verified, tag, record["sha256"])
        cc.require(is_ancestor(c["modernmath"], root),
                   "certificate commit is not in the history of the built commit")
        # The bytes must not have changed while they were being verified.
        cc.require(cc.file_sha256(path) == record["sha256"], "file changed during verification")
        record["authenticated"] = True
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError,
            subprocess.SubprocessError) as exc:
        record["reason"] = str(exc)
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder", nargs="?", default=str(ROOT / "_certificates"))
    ap.add_argument("--out")
    ap.add_argument("--repo", default="eulogica/modernmath")
    ap.add_argument("--formal-data-commit", default=None)
    ap.add_argument("--gh", default="gh")
    a = ap.parse_args(argv)
    folder = Path(a.folder).resolve()
    out = Path(a.out) if a.out else folder.parent / f"{folder.name}.verification.json"
    cc.require(folder not in out.resolve().parents, "the manifest must not be inside the folder")
    records, ignored = {}, []
    for path in sorted(folder.glob("*")) if folder.is_dir() else []:
        if cc.CERTIFICATE_NAME.fullmatch(path.name) and path.is_file() and not path.is_symlink():
            records[path.name] = verify_one(path, a.repo, gh=a.gh)
        else:
            ignored.append(path.name)
    manifest = dict(policy=POLICY, repository=a.repo, formal_data_commit=a.formal_data_commit,
                    verified_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    ignored=ignored, certificates=records)
    out.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    for name, r in records.items():
        print(f"{name}: {'authenticated' if r['authenticated'] else 'NOT authenticated: ' + r['reason']}")
    for name in ignored:
        print(f"{name}: ignored (not a certificate file)")
    print(f"Wrote {out}: {sum(r['authenticated'] for r in records.values())} of {len(records)} "
          "certificates authenticated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
