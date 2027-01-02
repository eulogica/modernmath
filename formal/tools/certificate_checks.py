#!/usr/bin/env python3
"""Fail-closed checks for ModernMath certificates and comparator 0.1.0 reports.

The source reconciliation mirrors the issuer's documented theorem-docstring
convention, independently of the checked-out historical issuer. It is not a
Lean parser or a human review. The comparator checks the elaborated statements.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath

TAG = re.compile(r"[0-9A-Z]{4}")
SHA = re.compile(r"[0-9a-f]{40}")
HASH = re.compile(r"[0-9a-f]{64}")
ENTRY = re.compile(r"[0-9]{2}-[a-z0-9-]+/[0-9]{2,3}-[a-z0-9-]+")
MODULE = re.compile(r"ModernMath\.(?:[A-Za-z0-9_]+\.)*[A-Za-z0-9_]+")
LABEL = re.compile(r"ModernMath,\s*`([a-z]+:[\w:.-]+)`")
DOC_THEOREM = re.compile(
    r"/--(?P<doc>(?:(?!-/).)*?)-/\s*theorem\s+(?P<name>[^\s({\[:]+)"
    r"(?P<stmt>.*?):=", re.S)
NAMESPACE = re.compile(r"^namespace\s+(\S+)", re.M)
DOCSTRING = re.compile(r"/--(?P<doc>(?:(?!-/).)*?)-/", re.S)
# Label kinds of results, which certificates cover (latex/tools/status.py flags them).
RESULT_KINDS = {"thm", "prop", "lem", "cor"}
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
STEPS = {"resolve_dependencies", "export_solution", "export_challenge",
         "compare_statements", "check_axioms", "build_solution", "build_challenge"}
KERNELS = {"nanoda", "lean4lean", "con-ron", "con-leche", "Lean paranoid", "Lean default"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_json(path):
    def invalid_constant(value):
        raise ValueError(f"invalid JSON constant {value}")
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_object, parse_constant=invalid_constant)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def names(value, description, *, empty=False):
    require(isinstance(value, list) and (empty or bool(value)),
            f"{description}: expected a {'possibly empty' if empty else 'nonempty'} list")
    require(all(isinstance(n, str) and n and not any(c.isspace() for c in n) for n in value),
            f"{description}: invalid name")
    require(len(value) == len(set(value)), f"{description}: duplicate name")
    return set(value)


def checks_ok(checks):
    require(isinstance(checks, dict) and checks.get("tool") == "lake comparator --paranoid"
            and checks.get("sandboxed") is True and checks.get("judgement") == "accepted",
            "expected accepted sandboxed paranoid comparator")
    for field, required in (("steps", STEPS), ("kernels", KERNELS)):
        actual = checks.get(field)
        require(isinstance(actual, dict) and required <= set(actual)
                and all(v == "success" for v in actual.values()),
                f"missing or unsuccessful comparator {field}")


def validate_certificate(c, tag):
    require(isinstance(c, dict), "certificate must be a JSON object")
    require(matches(TAG, tag) and c.get("tag") == tag,
            "requested tag does not match certificate tag")
    require(matches(SHA, c.get("modernmath")) and matches(SHA, c.get("mathlib")),
            "invalid ModernMath or Mathlib commit")
    require(matches(ENTRY, c.get("entry")), "invalid certificate entry")
    require(isinstance(c.get("label"), str) and re.fullmatch(r"[a-z]+:[\w:.-]+", c["label"]),
            "invalid certificate label")
    require(c.get("coverage") in ("full", "part"), "invalid coverage")
    require(isinstance(c.get("toolchain"), str) and bool(c["toolchain"].strip()),
            "missing toolchain")
    require(isinstance(c.get("sources"), dict) and bool(c["sources"])
            and all(matches(HASH, h) for h in c["sources"].values()), "invalid sources")
    require(isinstance(c.get("certified"), list) and bool(c["certified"]),
            "empty certified declarations")
    require(all(isinstance(d, dict) for d in c["certified"]), "invalid certified declaration")
    certified = names([d.get("decl") for d in c["certified"]], "certified")
    pending = names(c.get("not_yet_proved"), "not_yet_proved", empty=True)
    require(not certified & pending, "certified and pending declarations overlap")
    require((c["coverage"] == "full") == (not pending), "coverage/pending mismatch")
    for d in c["certified"]:
        require(isinstance(d.get("statement"), str) and bool(d["statement"])
                and digest(d["statement"]) == d.get("statement_sha256"),
                f"statement/hash mismatch for {d['decl']}")
        require("reviewed" in d and (d["reviewed"] is None or (isinstance(d["reviewed"], str) and bool(d["reviewed"]))),
                f"invalid review record for {d['decl']}")
    require(type(c.get("reviewed")) is bool
            and c["reviewed"] == all(bool(d["reviewed"]) for d in c["certified"]),
            "reviewed summary disagrees with declaration records")
    require(names(c.get("axioms"), "permitted axioms", empty=True) <= AXIOMS,
            "unpermitted axiom")
    checks_ok(c.get("checks"))
    if "dependency_lock" in c:
        lock = c["dependency_lock"]
        require(isinstance(lock, dict) and isinstance(lock.get("packages"), list)
                and all(isinstance(p, dict) and matches(SHA, p.get("rev")) for p in lock["packages"])
                and any(p.get("name") == "mathlib" and p.get("rev") == c["mathlib"]
                        for p in lock["packages"]),
                "invalid dependency lock")
    return c


SIGNER = ".github/workflows/certify.yml"
PREDICATE = "https://slsa.dev/provenance/v1"
TRIGGERS = {"push", "workflow_dispatch"}


def file_sha256(path):
    """SHA-256 of the exact bytes (not the decoded text) of a file."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def gh_verify_command(path, source, commit, gh="gh"):
    """The strict `gh attestation verify` policy used by every reader of certificates."""
    require(matches(SHA, commit), "invalid source commit for provenance policy")
    return [gh, "attestation", "verify", str(path), "--repo", source,
            "--signer-workflow", f"{source}/{SIGNER}",
            "--source-ref", "refs/heads/main", "--source-digest", commit,
            "--signer-digest", commit, "--deny-self-hosted-runners",
            "--predicate-type", PREDICATE, "--format", "json"]


def validate_provenance(c, source, verified, tag, sha256):
    """Check the JSON that `gh attestation verify` printed after it verified the bundle.

    Run only on the output of a successful verification with the strict policy of
    gh_verify_command: the signature itself is the CLI's job. Two kinds of fields are
    read. The Fulcio certificate extensions (verificationResult.signature.certificate)
    come from GitHub's OIDC token, not from the workflow, and bind the signing run, its
    trigger, runner, ref and commits. The in-toto subject binds the exact certificate
    bytes and the file name `<tag>.json` under which certify.yml signed them, so the
    same signed bytes cannot be presented under another tag. The SLSA predicate is
    written by the signer and is checked only for consistency.
    """
    require(matches(TAG, tag) and matches(HASH, sha256), "invalid tag or digest")
    repo = f"https://github.com/{source}"
    expected_run = c.get("run")
    require(isinstance(expected_run, str) and
            re.fullmatch(re.escape(repo) + r"/actions/runs/[0-9]+", expected_run),
            "certificate run URL does not identify the issuer")
    run_attempt = re.compile(re.escape(expected_run) + r"/attempts/[0-9]+")
    signer = f"{repo}/{SIGNER}@refs/heads/main"
    require(isinstance(verified, list) and bool(verified), "no verified attestations")
    problems = []
    for result in verified:
        try:
            vr = result["verificationResult"]
            fulcio = vr["signature"]["certificate"]
            statement = vr["statement"]
            predicate = statement["predicate"]
            build = predicate["buildDefinition"]
            workflow = build["externalParameters"]["workflow"]
            internal = build["internalParameters"]["github"]
            run = predicate["runDetails"]["metadata"]["invocationId"]
            checks = {
                "subject": any(s.get("name") == f"{tag}.json"
                               and s.get("digest", {}).get("sha256") == sha256
                               for s in statement["subject"]),
                "fulcio identity": (
                    fulcio.get("issuer") == "https://token.actions.githubusercontent.com"
                    and fulcio.get("sourceRepositoryURI") == repo
                    and fulcio.get("sourceRepositoryRef") == "refs/heads/main"
                    and fulcio.get("sourceRepositoryDigest") == c["modernmath"]
                    and fulcio.get("buildSignerURI") == signer
                    and fulcio.get("buildSignerDigest") == c["modernmath"]
                    and fulcio.get("runnerEnvironment") == "github-hosted"
                    and fulcio.get("buildTrigger") in TRIGGERS),
                "fulcio run": run_attempt.fullmatch(fulcio.get("runInvocationURI") or "") is not None,
                "predicate": (
                    statement["predicateType"] == PREDICATE
                    and workflow == {"ref": "refs/heads/main", "repository": repo, "path": SIGNER}
                    and internal["event_name"] in TRIGGERS
                    and internal["runner_environment"] == "github-hosted"
                    and run_attempt.fullmatch(run) is not None
                    and any(d.get("uri") == f"git+{repo}@refs/heads/main"
                            and d.get("digest", {}).get("gitCommit") == c["modernmath"]
                            for d in build["resolvedDependencies"])),
            }
        except (KeyError, TypeError, AttributeError) as exc:
            problems.append(f"malformed verification result ({exc!r})")
            continue
        if all(checks.values()):
            return {"run": fulcio["runInvocationURI"], "commit": c["modernmath"],
                    "trigger": fulcio["buildTrigger"], "subject": f"{tag}.json"}
        problems.append(", ".join(k for k, ok in checks.items() if not ok))
    raise ValueError("verified attestation does not reconcile with the certificate: "
                     + "; ".join(problems))


def local_file(root, name):
    """Reject absolute, traversal, backslash, and symlink paths."""
    require(isinstance(name, str) and "\\" not in name, "invalid source path")
    path = PurePosixPath(name)
    require(not path.is_absolute() and ".." not in path.parts and path.as_posix() == name,
            f"unsafe path {name!r}")
    f = root.joinpath(*path.parts)
    require(f.is_file() and f.resolve() == f.absolute(), f"missing or indirect file {name}")
    return f


def module_file(module, kind):
    require(matches(MODULE, module) and module.startswith(f"ModernMath.{kind}."),
            f"invalid {kind} module")
    return "formal/lean/" + module.replace(".", "/") + ".lean"


def declarations(text):
    """name -> (label, normalised statement) under the issuer's docstring convention.

    Fails closed on what the convention cannot read, since a labelled statement that
    the parser skipped would make a partial formalisation look complete: a docstring
    that cites a label of ModernMath must be followed directly by `theorem`, and the
    file may open at most one namespace (the prefix of every name).
    """
    spaces = set(NAMESPACE.findall(text))
    require(len(spaces) <= 1, f"statement file opens several namespaces: {sorted(spaces)}")
    prefix = spaces.pop() + "." if spaces else ""
    parsed = {m.start(): m for m in DOC_THEOREM.finditer(text)}
    theorem_labels = {lab for m in parsed.values() for lab in LABEL.findall(m.group("doc"))}
    for doc in DOCSTRING.finditer(text):
        cited = set(LABEL.findall(doc.group("doc")))
        result_labels = {lab for lab in cited
                         if lab.split(":", 1)[0] in RESULT_KINDS or lab in theorem_labels}
        if result_labels and doc.start() not in parsed:
            line = text.count("\n", 0, doc.start()) + 1
            raise ValueError(f"labelled docstring at line {line} is not followed by `theorem`; "
                             "the coverage of its label cannot be computed")
    result = {}
    for m in parsed.values():
        require(len(LABEL.findall(m.group("doc"))) <= 1,
                f"docstring of {m.group('name')} cites several labels")
        lab = LABEL.search(m.group("doc"))
        name = prefix + m.group("name")
        require(name not in result, f"duplicate declaration {name}")
        result[name] = (lab.group(1) if lab else None, " ".join(m.group("stmt").split()))
    return result


def registry(text):
    """The permanent tag registry (latex/tags) as validated (tag, label) pairs."""
    pairs = []
    for line in text.splitlines():
        parts = line.split()
        if not parts or parts[0].startswith("#"):
            continue
        require(len(parts) == 2 and matches(TAG, parts[0]), f"malformed tag registry line {line!r}")
        pairs.append((parts[0], parts[1]))
    return pairs


def bind_tag(text, tag, label):
    """The tag and the label must name each other, exactly once, in the registry."""
    pairs = registry(text)
    require([p for p in pairs if p[0] == tag] == [(tag, label)],
            "tag does not uniquely map to certificate label")
    require([p for p in pairs if p[1] == label] == [(tag, label)],
            "label does not uniquely map to requested tag")


def config_identity(config):
    require(isinstance(config, dict), "missing comparator configuration")
    require(set(config) <= {"theorem_names", "challenge_module", "solution_module",
                            "permitted_axioms", "definition_names"},
            "unsupported comparator config field (update certificate schema)")
    module_file(config.get("challenge_module"), "Statements")
    module_file(config.get("solution_module"), "Proofs")
    axioms = names(config.get("permitted_axioms"), "config permitted axioms", empty=True)
    require(axioms <= AXIOMS, "configuration permits forbidden axioms")
    theorems = names(config.get("theorem_names"), "config theorem names")
    definitions = config.get("definition_names")
    require(definitions is None or definitions == [], "definition checks need a schema extension")
    return (config["challenge_module"], config["solution_module"], theorems, axioms)


def import_lines(text):
    """Read the module header, skipping nested Lean comments and stopping at the body."""
    depth = 0
    for raw in text.splitlines():
        line = []
        for token in re.split(r"(/-|-/|--)", raw):
            if token == "/-":
                depth += 1
                line.append(" ")
            elif depth:
                if token == "-/":
                    depth -= 1
            elif token == "--":
                break
            else:
                line.append(token)
        line = "".join(line).strip()
        if not line or line in {"module", "prelude"}:
            continue
        if not re.match(r"^(?:(?:public|meta|private|all)\s+)*import\b", line):
            require(not re.search(r"\bimport\b", line), f"unknown import form: {line}")
            break
        yield line


def local_inputs(root, seeds, all_defs=True):
    """Follow local module imports. A certificate also lists every file of Defs, as those
    already issued do; a review (correspondence.py) follows the imports alone.
    Enforce the library convention of a single unquoted import per line."""
    pending = list(seeds)
    if all_defs:
        pending.extend(p.relative_to(root).as_posix()
                       for p in (root / "formal/lean/ModernMath/Defs").rglob("*.lean"))
    seen = set()
    while pending:
        name = pending.pop()
        if name in seen:
            continue
        seen.add(name)
        text = local_file(root, name).read_text(encoding="utf-8")
        for line in import_lines(text):
            m = re.fullmatch(r"\s*(?:(?:public|meta|private|all)\s+)*import\s+"
                             r"(?:all\s+)?([\w.]+)\s*(?:--.*)?", line)
            require(m is not None, f"unsupported import in {name}: {line}")
            module = m.group(1)
            if module.split(".")[0] == "ModernMath":
                require(matches(MODULE, module), f"unsupported local module {module}")
                pending.append("formal/lean/" + module.replace(".", "/") + ".lean")
    return seen


def reconcile(c, root):
    root = Path(root).resolve()
    config_path = f"formal/lean/comparator/{c['entry']}.json"
    config = read_json(local_file(root, config_path))
    challenge, solution, theorem_names, axioms = config_identity(config)
    statement_file = module_file(challenge, "Statements")
    proof_file = module_file(solution, "Proofs")
    require(c.get("statement_file") == statement_file and c.get("proof_file") == proof_file,
            "certificate modules disagree with comparator configuration")
    require(set(c["axioms"]) == axioms, "certificate axioms disagree with configuration")
    expected_sources = {config_path} | local_inputs(root, {statement_file, proof_file})
    require(expected_sources == set(c["sources"]), "certificate source set differs from issuer convention")
    for path, want in c["sources"].items():
        require(path.startswith("formal/lean/"), f"unexpected source path {path!r}")
        require(digest(local_file(root, path).read_text(encoding="utf-8")) == want,
                f"source hash mismatch: {path}")
    require(local_file(root, "formal/lean/lean-toolchain").read_text(encoding="utf-8").strip()
            == c["toolchain"], "toolchain mismatch")
    # Bind the tag in BOTH directions at the pinned commit.
    bind_tag(local_file(root, "latex/tags").read_text(encoding="utf-8"), c["tag"], c["label"])
    stmts = declarations(local_file(root, statement_file).read_text(encoding="utf-8"))
    require(theorem_names <= set(stmts), "configured theorem not found in statement docstrings")
    all_for_label = {n for n, (label, _) in stmts.items() if label == c["label"]}
    expected = all_for_label & theorem_names
    actual = {d["decl"] for d in c["certified"]}
    require(expected and actual == expected, "certified declarations differ from configured declarations for label")
    require(set(c["not_yet_proved"]) == all_for_label - expected, "pending declaration set mismatch")
    require(c["coverage"] == ("full" if all_for_label == expected else "part"), "coverage mismatch")
    for d in c["certified"]:
        require(d["statement"] == stmts[d["decl"]][1], f"statement mismatch: {d['decl']}")
    return config


def validate_report(report, config, status=0):
    require(status == 0, f"comparator exited {status}")
    require(isinstance(report, dict) and report.get("version") == "0.1.0",
            "unknown comparator report version")
    r = report.get("report")
    require(isinstance(r, dict), "missing comparator report")
    require(config_identity(r.get("config")) == config_identity(config),
            "report configuration differs from checked configuration")
    kernels = r.get("kernel_reports")
    require(isinstance(kernels, dict) and all(isinstance(v, dict) for v in kernels.values()),
            "invalid kernel reports")
    checks = dict(tool="lake comparator --paranoid", sandboxed=report.get("sandboxed"),
                  judgement=report.get("judgement"),
                  steps={k: v.get("judgement") for k, v in r.items()
                         if isinstance(v, dict) and "judgement" in v},
                  kernels={k: v.get("judgement") for k, v in kernels.items()})
    checks_ok(checks)
    return checks


def git_head(path):
    return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()


def dependency_lock(lean, mathlib):
    """Return resolved lock after checking every downloaded git dependency."""
    lean = Path(lean).resolve()
    lock = read_json(local_file(lean, "lake-manifest.json"))
    require(isinstance(lock, dict) and lock.get("packagesDir") == ".lake/packages",
            "unexpected Lake packages directory")
    packages = lock.get("packages")
    require(isinstance(packages, list) and all(isinstance(p, dict) for p in packages),
            "invalid Lake manifest packages")
    names([p.get("name") for p in packages], "Lake packages")
    revisions = {}
    for p in packages:
        name, rev = p["name"], p.get("rev")
        require(re.fullmatch(r"[A-Za-z0-9_-]+", name) and p.get("type") == "git"
                and matches(SHA, rev), "invalid or unpinned package")
        package = lean / ".lake/packages" / name
        require(package.is_dir() and package.resolve() == package
                and (package / ".git").exists() and git_head(package) == rev,
                f"actual package checkout differs from manifest: {name}")
        revisions[name] = p
    require(revisions.get("mathlib", {}).get("rev") == mathlib, "Mathlib revision mismatch")
    direct = tomllib.loads(local_file(lean, "lakefile.toml").read_text(encoding="utf-8"))["require"]
    for p in direct:
        actual = revisions.get(p["name"], {})
        require(matches(SHA, p.get("rev")) and actual.get("rev") == p["rev"]
                and actual.get("url") == p["git"], f"direct package pin mismatch: {p['name']}")
    return lock


CERTIFICATE_NAME = re.compile(r"[0-9A-Z]{4}\.json")


def publication(folder, commit, run_url):
    """Check, with trusted code and no Lean, the certificates a publisher is about to sign.

    Every file must be a regular `<tag>.json` whose tag field is its name, issued at
    this very commit by this very run, valid under validate_certificate, with one
    certificate per label. Returns the names, sorted."""
    folder = Path(folder)
    require(folder.is_dir() and not folder.is_symlink(), "missing certificate folder")
    require(matches(SHA, commit) and isinstance(run_url, str), "invalid publication identity")
    seen, labels = [], {}
    for path in sorted(folder.iterdir()):
        require(CERTIFICATE_NAME.fullmatch(path.name) is not None,
                f"unexpected file in certificate folder: {path.name!r}")
        require(path.is_file() and not path.is_symlink(), f"not a regular file: {path.name}")
        c = validate_certificate(read_json(path), path.name[:-5])
        require(c["modernmath"] == commit, f"{path.name}: issued at another commit")
        require(c.get("run") == run_url, f"{path.name}: issued by another run")
        require(c["label"] not in labels, f"{path.name}: label also certified by {labels.get(c['label'])}")
        labels[c["label"]] = path.name
        seen.append(path.name)
    require(bool(seen), "no certificates to publish")
    return seen


def write_lock(c, lean):
    """Materialise the issued dependency lock as formal/lean/lake-manifest.json, so that
    Lake fetches exactly the recorded revisions instead of resolving them anew. A commit
    that carries its own manifest must carry the issued one, and it is then left as it is."""
    require("dependency_lock" in c, "legacy certificate: no dependency lock to materialise")
    lock = c["dependency_lock"]
    require(isinstance(lock, dict) and isinstance(lock.get("packages"), list),
            "invalid issued dependency lock")
    target = Path(lean) / "lake-manifest.json"
    if target.exists() or target.is_symlink():
        require(read_json(local_file(Path(lean).resolve(), target.name)) == lock,
                "the lake-manifest.json of the certified commit differs from the issued lock")
        return
    target.write_text(json.dumps(lock, indent=1) + "\n", encoding="utf-8", newline="\n")


def run(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=["metadata", "provenance", "sources", "registry", "lock",
                                          "dependencies", "report", "publication"])
    parser.add_argument("--certificate", type=Path)
    parser.add_argument("--tag")
    parser.add_argument("--root", type=Path)
    parser.add_argument("--source")
    parser.add_argument("--attestation", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--status", type=int, default=0)
    parser.add_argument("--registry", type=Path, help="current latex/tags of the verifier")
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--commit")
    parser.add_argument("--run")
    args = parser.parse_args(argv)
    try:
        if args.phase == "publication":
            names_ = publication(args.folder, args.commit, args.run)
            print(f"{len(names_)} certificate(s) ready to sign: {', '.join(names_)}")
            return 0
        require(args.certificate is not None and args.tag is not None, "missing --certificate/--tag")
        c = validate_certificate(read_json(args.certificate), args.tag)
        if args.phase == "metadata":
            # Safe values only; stdout is consumed as a two-line GitHub output.
            print(f"commit={c['modernmath']}\nentry={c['entry']}\n"
                  f"lock={'issued' if 'dependency_lock' in c else 'legacy'}")
            return 0
        if args.phase == "provenance":
            require(args.source and args.attestation, "missing provenance inputs")
            seen = validate_provenance(c, args.source, read_json(args.attestation), args.tag,
                                       file_sha256(args.certificate))
            print(f"Signed subject {seen['subject']} (SHA-256 {file_sha256(args.certificate)}) and "
                  f"Fulcio identity reconcile: {seen['trigger']} run {seen['run']} at {seen['commit']}.")
            return 0
        if args.phase == "registry":
            # Tags are permanent: the verifier's current registry must agree as well.
            require(args.registry is not None, "missing --registry")
            bind_tag(args.registry.read_text(encoding="utf-8"), c["tag"], c["label"])
            print(f"Tag {c['tag']} names {c['label']} in the current permanent registry.")
            return 0
        require(args.root is not None, "missing source root")
        if args.phase == "lock":
            require(git_head(args.root) == c["modernmath"], "source checkout commit mismatch")
            write_lock(c, args.root / "formal/lean")
            print("The issued dependency lock is in place as lake-manifest.json.")
            return 0
        require(git_head(args.root) == c["modernmath"], "source checkout commit mismatch")
        config = reconcile(c, args.root)
        if args.phase == "sources":
            print(f"Tag {c['tag']}: {c['coverage']} coverage, {len(c['certified'])} declaration(s) reconciled")
        elif args.phase == "dependencies":
            lock = dependency_lock(args.root / "formal/lean", c["mathlib"])
            if "dependency_lock" in c:
                require(lock == c["dependency_lock"], "historical dependency lock mismatch")
                print("Resolved dependencies match the issued lock and actual git checkouts.")
            else:
                print("Legacy certificate: no historical dependency lock; direct pins and actual resolved checkouts match.")
        elif args.phase == "report":
            require(args.report is not None, "missing comparator report path")
            checks = validate_report(read_json(args.report), config, args.status)
            require(checks == c["checks"], "fresh report judgements differ from issued certificate")
            print(f"Kernel recheck passed for tag {c['tag']}, with {c['coverage']} coverage.")
            print("Certificate claims a current human statement review at issuance: " + ("yes" if c["reviewed"] else "NO"))
            print("Kernel acceptance does NOT establish agreement with the encyclopaedia or constitute human review.")
        return 0
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        print(f"Certificate check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(run())
