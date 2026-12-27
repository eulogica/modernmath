"""Offline regression tests; never execute Lean or call GitHub."""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import certificate_checks as cc


class CertificateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.config_path = "formal/lean/comparator/01-area/02-entry.json"
        self.statement_file = "formal/lean/ModernMath/Statements/Area/Entry.lean"
        self.proof_file = "formal/lean/ModernMath/Proofs/Area/Entry.lean"
        self.def_file = "formal/lean/ModernMath/Defs/Foo.lean"
        self.config = dict(challenge_module="ModernMath.Statements.Area.Entry",
                           solution_module="ModernMath.Proofs.Area.Entry",
                           theorem_names=["ModernMath.a", "ModernMath.other"],
                           permitted_axioms=["propext", "Quot.sound", "Classical.choice"])
        self.put(self.config_path, self.config)
        self.put(self.statement_file, """namespace ModernMath
/-- (ModernMath, `prop:target`) -/
theorem a : True := sorry
/-- (ModernMath, `prop:target`) -/
theorem b : True := sorry
/-- (ModernMath, `prop:other`) -/
theorem other : True := sorry
end ModernMath
""")
        self.put(self.proof_file, "namespace ModernMath\ntheorem a : True := trivial\nend ModernMath\n")
        self.put(self.def_file, "-- defs\n")
        self.put("latex/tags", "9300 prop:target\n9301 prop:other\n")
        self.put("formal/lean/lean-toolchain", "leanprover/lean4:v4.37.0-rc1\n")
        checks = dict(tool="lake comparator --paranoid", sandboxed=True, judgement="accepted",
                      steps={k: "success" for k in cc.STEPS}, kernels={k: "success" for k in cc.KERNELS})
        self.c = dict(tag="9300", label="prop:target", modernmath="a"*40, mathlib="b"*40,
                      entry="01-area/02-entry", coverage="part", statement_file=self.statement_file,
                      proof_file=self.proof_file, axioms=self.config["permitted_axioms"], checks=checks,
                      reviewed=False, not_yet_proved=["ModernMath.b"],
                      certified=[dict(decl="ModernMath.a", statement=": True",
                                      statement_sha256=cc.digest(": True"), reviewed=None)],
                      toolchain="leanprover/lean4:v4.37.0-rc1",
                      sources={p: cc.digest((self.root/p).read_text()) for p in
                               [self.config_path, self.statement_file, self.proof_file, self.def_file]})
        self.report = dict(version="0.1.0", sandboxed=True, judgement="accepted",
                           report=dict(config=dict(self.config, definition_names=None),
                                       kernel_reports={k: {"judgement": "success"} for k in cc.KERNELS},
                                       **{k: {"judgement": "success"} for k in cc.STEPS}))

    def put(self, p, data):
        p = self.root/p
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data) if isinstance(data, dict) else data, encoding="utf-8")

    def verify(self, c=None, tag="9300"):
        c = self.c if c is None else c
        return cc.reconcile(cc.validate_certificate(c, tag), self.root)

    def test_partial_coverage_multiple_labels(self):
        self.assertEqual(self.verify(), self.config)
        self.assertEqual(cc.validate_report(self.report, self.config), self.c["checks"])

    def test_full_coverage(self):
        self.config["theorem_names"].append("ModernMath.b")
        self.put(self.config_path, self.config)
        self.c["sources"][self.config_path] = cc.digest((self.root/self.config_path).read_text())
        self.c["certified"].append(dict(self.c["certified"][0], decl="ModernMath.b"))
        self.c.update(coverage="full", not_yet_proved=[])
        self.verify()

    def test_tag_substitution_same_signed_bytes(self):
        with self.assertRaisesRegex(ValueError, "requested tag"):
            self.verify(tag="9301")

    def test_wrong_tag_mapping(self):
        self.put("latex/tags", "9300 prop:other\n")
        with self.assertRaisesRegex(ValueError, "tag does not uniquely"):
            self.verify()

    def test_duplicate_tag_mapping(self):
        self.put("latex/tags", "9300 prop:target\n9300 prop:else\n")
        with self.assertRaisesRegex(ValueError, "tag does not uniquely"):
            self.verify()

    def test_duplicate_label_mapping(self):
        self.put("latex/tags", "9300 prop:target\n9302 prop:target\n")
        with self.assertRaisesRegex(ValueError, "label does not uniquely"):
            self.verify()

    def test_wrong_declaration_from_same_config(self):
        self.c["certified"][0]["decl"] = "ModernMath.other"
        with self.assertRaisesRegex(ValueError, "certified declarations differ"):
            self.verify()

    def test_duplicate_declaration(self):
        self.c["certified"].append(copy.deepcopy(self.c["certified"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate name"):
            self.verify()

    def test_wrong_statement_with_recomputed_hash(self):
        self.c["certified"][0].update(statement=": False", statement_sha256=cc.digest(": False"))
        with self.assertRaisesRegex(ValueError, "statement mismatch"):
            self.verify()

    def test_wrong_statement_hash(self):
        self.c["certified"][0]["statement_sha256"] = "0"*64
        with self.assertRaisesRegex(ValueError, "statement/hash mismatch"):
            self.verify()

    def test_empty_certified(self):
        self.c["certified"] = []
        with self.assertRaisesRegex(ValueError, "empty certified"):
            self.verify()

    def test_coverage_lie(self):
        self.c.update(coverage="full", not_yet_proved=[])
        with self.assertRaisesRegex(ValueError, "pending declaration set mismatch"):
            self.verify()

    def test_pending_wrong_declaration(self):
        self.c["not_yet_proved"] = ["ModernMath.other"]
        with self.assertRaisesRegex(ValueError, "pending declaration set mismatch"):
            self.verify()

    def test_review_flag_mismatch(self):
        self.c["reviewed"] = True
        with self.assertRaisesRegex(ValueError, "reviewed summary"):
            self.verify()

    def test_legacy_recorded_review_string(self):
        self.c["certified"][0]["reviewed"] = "Reviewer, 2026-01-01"
        self.c["reviewed"] = True
        self.verify()  # consistency only, not a verification of review identity

    def test_wrong_module(self):
        self.c["proof_file"] = self.statement_file
        with self.assertRaisesRegex(ValueError, "modules disagree"):
            self.verify()

    def test_missing_config_hash(self):
        del self.c["sources"][self.config_path]
        with self.assertRaisesRegex(ValueError, "source set differs"):
            self.verify()

    def test_missing_def_hash(self):
        del self.c["sources"][self.def_file]
        with self.assertRaisesRegex(ValueError, "source set differs"):
            self.verify()

    def test_altered_proof(self):
        self.put(self.proof_file, "edited")
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            self.verify()

    def test_path_escape(self):
        self.c["sources"]["../../outside"] = "0"*64
        with self.assertRaisesRegex(ValueError, "source set differs"):
            self.verify()

    def test_symlink_source(self):
        p = self.root/self.def_file
        p.rename(self.root/"elsewhere.lean")
        try:
            p.symlink_to(self.root/"elsewhere.lean")
        except OSError as exc:  # Windows without the symlink privilege
            self.skipTest(f"cannot create symlinks here: {exc}")
        with self.assertRaisesRegex(ValueError, "indirect file"):
            self.verify()

    def test_forbidden_axiom(self):
        self.c["axioms"] = ["sorryAx"]
        with self.assertRaisesRegex(ValueError, "unpermitted axiom"):
            self.verify()

    def test_malformed_and_duplicate_json(self):
        for text in ('{"tag":"9300","tag":"9301"}', '{"x":NaN}', '{bad'):
            self.put("bad.json", text)
            with self.assertRaises(ValueError):
                cc.read_json(self.root/"bad.json")

    def test_report_nonzero_exit_even_if_accepted(self):
        with self.assertRaisesRegex(ValueError, "exited"):
            cc.validate_report(self.report, self.config, 7)

    def test_report_missing_sandbox(self):
        self.report["sandboxed"] = False
        with self.assertRaisesRegex(ValueError, "sandboxed"):
            cc.validate_report(self.report, self.config)

    def test_report_missing_step(self):
        del self.report["report"]["check_axioms"]
        with self.assertRaisesRegex(ValueError, "steps"):
            cc.validate_report(self.report, self.config)

    def test_report_failed_kernel(self):
        self.report["report"]["kernel_reports"]["nanoda"]["judgement"] = "failure"
        with self.assertRaisesRegex(ValueError, "kernels"):
            cc.validate_report(self.report, self.config)

    def test_report_missing_kernel(self):
        del self.report["report"]["kernel_reports"]["Lean paranoid"]
        with self.assertRaisesRegex(ValueError, "kernels"):
            cc.validate_report(self.report, self.config)

    def test_report_accepted_wrong_configuration(self):
        self.report["report"]["config"]["theorem_names"] = ["ModernMath.other"]
        with self.assertRaisesRegex(ValueError, "report configuration differs"):
            cc.validate_report(self.report, self.config)

    def test_report_wrong_axioms(self):
        self.report["report"]["config"]["permitted_axioms"] = ["propext"]
        with self.assertRaisesRegex(ValueError, "report configuration differs"):
            cc.validate_report(self.report, self.config)

    def test_report_rejected(self):
        self.report["judgement"] = "rejected"
        with self.assertRaisesRegex(ValueError, "accepted"):
            cc.validate_report(self.report, self.config)

    def test_report_unknown_schema(self):
        self.report["version"] = "0.2.0"
        with self.assertRaisesRegex(ValueError, "version"):
            cc.validate_report(self.report, self.config)

    def attestation(self):
        repo = "https://github.com/eulogica/modernmath"
        self.c["run"] = f"{repo}/actions/runs/123"
        build = {"externalParameters": {"workflow": {"ref": "refs/heads/main", "repository": repo,
                                                      "path": ".github/workflows/certify.yml"}},
                 "internalParameters": {"github": {"event_name": "push", "runner_environment": "github-hosted"}},
                 "resolvedDependencies": [{"uri": f"git+{repo}@refs/heads/main",
                                           "digest": {"gitCommit": self.c["modernmath"]}}]}
        predicate = {"buildDefinition": build,
                     "runDetails": {"metadata": {"invocationId": self.c["run"] + "/attempts/1"}}}
        self.sha = "c" * 64
        self.fulcio = {"issuer": "https://token.actions.githubusercontent.com",
                       "sourceRepositoryURI": repo, "sourceRepositoryRef": "refs/heads/main",
                       "sourceRepositoryDigest": self.c["modernmath"],
                       "buildSignerURI": f"{repo}/.github/workflows/certify.yml@refs/heads/main",
                       "buildSignerDigest": self.c["modernmath"],
                       "runnerEnvironment": "github-hosted", "buildTrigger": "push",
                       "runInvocationURI": self.c["run"] + "/attempts/1"}
        self.subject = [{"name": "9300.json", "digest": {"sha256": self.sha}},
                        {"name": "9301.json", "digest": {"sha256": "d" * 64}}]
        verified = [{"verificationResult": {
            "signature": {"certificate": self.fulcio},
            "statement": {"predicateType": "https://slsa.dev/provenance/v1",
                          "subject": self.subject, "predicate": predicate}}}]
        return verified, build

    def provenance(self, verified, tag="9300", sha=None):
        return cc.validate_provenance(self.c, "eulogica/modernmath", verified, tag,
                                      self.sha if sha is None else sha)

    def test_provenance_metadata_consistency(self):
        verified, _ = self.attestation()
        self.provenance(verified)

    def test_provenance_wrong_issuance_run(self):
        verified, _ = self.attestation()
        self.c["run"] = "https://github.com/eulogica/modernmath/actions/runs/456"
        with self.assertRaisesRegex(ValueError, "does not reconcile"):
            self.provenance(verified)

    def test_provenance_wrong_source_digest(self):
        verified, build = self.attestation()
        build["resolvedDependencies"][0]["digest"]["gitCommit"] = "f"*40
        with self.assertRaisesRegex(ValueError, "does not reconcile"):
            self.provenance(verified)

    def test_provenance_pull_request_event(self):
        verified, build = self.attestation()
        build["internalParameters"]["github"]["event_name"] = "pull_request"
        with self.assertRaisesRegex(ValueError, "does not reconcile"):
            self.provenance(verified)

    def test_provenance_self_hosted(self):
        verified, build = self.attestation()
        build["internalParameters"]["github"]["runner_environment"] = "self-hosted"
        with self.assertRaisesRegex(ValueError, "does not reconcile"):
            self.provenance(verified)

    def test_provenance_no_verified_bundle(self):
        self.attestation()
        with self.assertRaisesRegex(ValueError, "no verified"):
            self.provenance([])

    # ---- signed subject and Fulcio identity (added by the revised audit)

    def test_provenance_same_bytes_under_another_tag(self):
        verified, _ = self.attestation()
        self.c["tag"] = "9301"  # what a tag-substitution would present
        with self.assertRaisesRegex(ValueError, "subject"):
            self.provenance(verified, tag="9301")

    def test_provenance_subject_digest_mismatch(self):
        verified, _ = self.attestation()
        with self.assertRaisesRegex(ValueError, "subject"):
            self.provenance(verified, sha="e" * 64)

    def test_provenance_fulcio_run_differs_from_certificate(self):
        verified, _ = self.attestation()
        self.fulcio["runInvocationURI"] = "https://github.com/eulogica/modernmath/actions/runs/999/attempts/1"
        with self.assertRaisesRegex(ValueError, "fulcio run"):
            self.provenance(verified)

    def test_provenance_fulcio_pull_request_trigger(self):
        verified, _ = self.attestation()
        self.fulcio["buildTrigger"] = "pull_request"
        with self.assertRaisesRegex(ValueError, "fulcio identity"):
            self.provenance(verified)

    def test_provenance_fulcio_self_hosted_even_if_predicate_says_hosted(self):
        verified, _ = self.attestation()
        self.fulcio["runnerEnvironment"] = "self-hosted"
        with self.assertRaisesRegex(ValueError, "fulcio identity"):
            self.provenance(verified)

    def test_provenance_fulcio_other_commit(self):
        verified, _ = self.attestation()
        self.fulcio["sourceRepositoryDigest"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "fulcio identity"):
            self.provenance(verified)

    def test_provenance_fulcio_other_branch(self):
        verified, _ = self.attestation()
        self.fulcio["sourceRepositoryRef"] = "refs/heads/formal-data"
        with self.assertRaisesRegex(ValueError, "fulcio identity"):
            self.provenance(verified)

    def test_provenance_missing_signature_block(self):
        verified, _ = self.attestation()
        del verified[0]["verificationResult"]["signature"]
        with self.assertRaisesRegex(ValueError, "malformed"):
            self.provenance(verified)

    def test_gh_command_policy(self):
        cmd = cc.gh_verify_command("9300.json", "eulogica/modernmath", "a" * 40)
        for flag in ("--signer-workflow", "--source-ref", "--source-digest", "--signer-digest",
                     "--deny-self-hosted-runners", "--predicate-type", "--format"):
            self.assertIn(flag, cmd)
        self.assertEqual(cmd[cmd.index("--source-ref") + 1], "refs/heads/main")
        with self.assertRaises(ValueError):
            cc.gh_verify_command("9300.json", "eulogica/modernmath", "HEAD")

    # ---- the docstring convention must fail closed

    def put_statements(self, body):
        self.put(self.statement_file, "namespace ModernMath\n" + body + "end ModernMath\n")
        self.c["sources"][self.statement_file] = cc.digest((self.root/self.statement_file).read_text())

    BASE = ("/-- (ModernMath, `prop:target`) -/\ntheorem a : True := sorry\n"
            "/-- (ModernMath, `prop:target`) -/\ntheorem b : True := sorry\n"
            "/-- (ModernMath, `prop:other`) -/\ntheorem other : True := sorry\n")

    def test_hidden_pending_statement_lemma(self):
        # A third Lean statement of prop:target written as `lemma` would be invisible to
        # the convention, so coverage could not be computed: fail closed.
        self.put_statements(self.BASE + "/-- (ModernMath, `prop:target`) -/\nlemma c : True := sorry\n")
        with self.assertRaisesRegex(ValueError, "not followed by `theorem`"):
            self.verify()

    def test_hidden_pending_statement_attribute(self):
        self.put_statements(self.BASE + "/-- (ModernMath, `prop:target`) -/\n@[simp] theorem c : True := sorry\n")
        with self.assertRaisesRegex(ValueError, "not followed by `theorem`"):
            self.verify()

    def test_definition_docstring_with_label_is_allowed(self):
        self.put_statements("/-- (ModernMath, `def:thing`) -/\ndef thing : Prop := True\n" + self.BASE)
        self.verify()

    def test_two_namespaces(self):
        self.put(self.statement_file, "namespace ModernMath\n" + self.BASE
                 + "end ModernMath\nnamespace Other\nend Other\n")
        self.c["sources"][self.statement_file] = cc.digest((self.root/self.statement_file).read_text())
        with self.assertRaisesRegex(ValueError, "several namespaces"):
            self.verify()

    def test_docstring_citing_two_labels(self):
        self.put_statements(self.BASE.replace("(ModernMath, `prop:other`)",
                                              "(ModernMath, `prop:other`) (ModernMath, `prop:target`)"))
        with self.assertRaisesRegex(ValueError, "several labels"):
            self.verify()

    # ---- the permanent tag registry

    def test_registry_comments_and_current_registry(self):
        cc.bind_tag("# header\n9300 prop:target\n9301 prop:other\n", "9300", "prop:target")
        with self.assertRaisesRegex(ValueError, "tag does not uniquely"):
            cc.bind_tag("9300 prop:renamed\n", "9300", "prop:target")

    def test_malformed_registry_line(self):
        with self.assertRaisesRegex(ValueError, "malformed tag registry"):
            cc.bind_tag("9300 prop:target extra\n", "9300", "prop:target")

    def test_cli_registry_phase_rejects_changed_registry(self):
        cert = self.root/"cert.json"
        cert.write_text(json.dumps(self.c), encoding="utf-8")
        reg = self.root/"current-tags"
        reg.write_text("9300 prop:moved\n", encoding="utf-8")
        self.assertEqual(cc.run(["registry", "--certificate", str(cert), "--tag", "9300",
                                 "--registry", str(reg)]), 1)
        reg.write_text("9300 prop:target\n", encoding="utf-8")
        self.assertEqual(cc.run(["registry", "--certificate", str(cert), "--tag", "9300",
                                 "--registry", str(reg)]), 0)

    def test_cli_metadata_rejects_substituted_tag(self):
        cert = self.root/"cert.json"
        cert.write_text(json.dumps(self.c), encoding="utf-8")
        self.assertEqual(cc.run(["metadata", "--certificate", str(cert), "--tag", "9301"]), 1)

    # ---- what the publisher signs

    def publishable(self):
        folder = self.root/"publish"
        folder.mkdir()
        self.c["run"] = "https://github.com/eulogica/modernmath/actions/runs/7"
        (folder/"9300.json").write_text(json.dumps(self.c), encoding="utf-8")
        return folder

    def test_publication_accepts_this_run(self):
        folder = self.publishable()
        self.assertEqual(cc.publication(folder, "a"*40, self.c["run"]), ["9300.json"])

    def test_publication_other_commit_or_run(self):
        folder = self.publishable()
        with self.assertRaisesRegex(ValueError, "another commit"):
            cc.publication(folder, "b"*40, self.c["run"])
        with self.assertRaisesRegex(ValueError, "another run"):
            cc.publication(folder, "a"*40, self.c["run"] + "0")

    def test_publication_rejects_misnamed_and_extra_files(self):
        folder = self.publishable()
        (folder/"9300.json").rename(folder/"9301.json")
        with self.assertRaisesRegex(ValueError, "requested tag"):
            cc.publication(folder, "a"*40, self.c["run"])
        (folder/"9301.json").rename(folder/"9300.json")
        (folder/"notes.txt").write_text("x")
        with self.assertRaisesRegex(ValueError, "unexpected file"):
            cc.publication(folder, "a"*40, self.c["run"])

    def test_publication_rejects_empty(self):
        (self.root/"empty").mkdir()
        with self.assertRaisesRegex(ValueError, "no certificates"):
            cc.publication(self.root/"empty", "a"*40, "x")

    # ---- the issued dependency lock

    def test_write_lock(self):
        lean = self.root/"formal/lean"
        with self.assertRaisesRegex(ValueError, "legacy"):
            cc.write_lock(self.c, lean)
        self.c["dependency_lock"] = {"packagesDir": ".lake/packages",
                                     "packages": [{"name": "mathlib", "rev": "b"*40, "type": "git"}]}
        cc.validate_certificate(self.c, "9300")
        cc.write_lock(self.c, lean)
        self.assertEqual(cc.read_json(lean/"lake-manifest.json"), self.c["dependency_lock"])
        # A commit with a manifest of its own (main since c460c78c): kept when it is the
        # issued one, byte for byte, and refused, unchanged, when it is another.
        manifest = lean/"lake-manifest.json"
        manifest.write_text(json.dumps(self.c["dependency_lock"]), encoding="utf-8")
        before = manifest.read_bytes()
        cc.write_lock(self.c, lean)
        self.assertEqual(manifest.read_bytes(), before)
        other = copy.deepcopy(self.c["dependency_lock"])
        other["packages"][0]["rev"] = "c"*40
        manifest.write_text(json.dumps(other), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "differs from the issued lock"):
            cc.write_lock(self.c, lean)
        self.assertEqual(cc.read_json(manifest), other)

    def test_invalid_dependency_lock(self):
        self.c["dependency_lock"] = {"packages": [{"name": "mathlib", "rev": "c"*40}]}
        with self.assertRaisesRegex(ValueError, "invalid dependency lock"):
            cc.validate_certificate(self.c, "9300")

    def test_dependency_head_mismatch(self):
        lean = self.root/"formal/lean"
        package = lean/".lake/packages/mathlib"
        package.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(package)], check=True)
        subprocess.run(["git", "-C", str(package), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "test",
                        "--allow-empty"], check=True)
        head = cc.git_head(package)
        self.put("formal/lean/lakefile.toml", f'[[require]]\nname="mathlib"\ngit="https://example.invalid/mathlib"\nrev="{head}"\n')
        p = dict(name="mathlib", type="git", rev=head, url="https://example.invalid/mathlib")
        lock = dict(packagesDir=".lake/packages", packages=[p])
        self.put("formal/lean/lake-manifest.json", lock)
        self.assertEqual(cc.dependency_lock(lean, head), lock)
        p["rev"] = "f"*40
        self.put("formal/lean/lake-manifest.json", lock)
        with self.assertRaisesRegex(ValueError, "actual package checkout"):
            cc.dependency_lock(lean, p["rev"])


DATA = Path(__file__).resolve().parent / "data"


class EntryPatternTests(unittest.TestCase):
    """Pages may have three-digit numbers (main since 36b1fa7b); nothing else is widened."""

    def test_two_and_three_digit_pages(self):
        for entry in ("03-mathematical-logic/09-borel-reducibility", "03-mathematical-logic/100-x"):
            self.assertIsNotNone(cc.ENTRY.fullmatch(entry), entry)

    def test_other_shapes_rejected(self):
        for entry in ("03-x/1000-y", "3-x/09-y", "03-x/9-y", "03-x/09-y/z", "../09-y", "03-X/09-y"):
            self.assertIsNone(cc.ENTRY.fullmatch(entry), entry)


class RealCertificate9300Tests(unittest.TestCase):
    """The exact issuance of tag 9300 at formal-data 087607f and the JSON that a real,
    successful `gh attestation verify` (strict policy, gh 2.106.1, 2026-12-20) printed for
    it. These replay recorded evidence offline; they do not verify a signature."""

    def setUp(self):
        self.cert = DATA / "9300.json"
        self.c = cc.validate_certificate(cc.read_json(self.cert), "9300")
        self.att = cc.read_json(DATA / "attestation-9300.json")

    def test_pinned_bytes(self):
        self.assertEqual(cc.file_sha256(self.cert),
                         "7f5c90f292141c17aca2eb79eee4ff0305dd5c9e26ae2453caea989d3a910e6a")

    def test_real_attestation_reconciles(self):
        seen = cc.validate_provenance(self.c, "eulogica/modernmath", self.att, "9300",
                                      cc.file_sha256(self.cert))
        self.assertEqual(seen["run"], "https://github.com/eulogica/modernmath/actions/runs/50607007666/attempts/1")

    def test_real_bytes_under_tag_9301_rejected(self):
        with self.assertRaises(ValueError):
            cc.validate_certificate(cc.read_json(self.cert), "9301")
        c = dict(self.c, tag="9301")
        with self.assertRaisesRegex(ValueError, "subject"):
            cc.validate_provenance(c, "eulogica/modernmath", self.att, "9301", cc.file_sha256(self.cert))

    def test_real_attestation_other_certificate_bytes_rejected(self):
        with self.assertRaisesRegex(ValueError, "subject"):
            cc.validate_provenance(self.c, "eulogica/modernmath", self.att, "9300", "0" * 64)

    def test_real_attestation_for_another_issuer(self):
        with self.assertRaisesRegex(ValueError, "run URL"):
            cc.validate_provenance(self.c, "someone/modernmath", self.att, "9300", cc.file_sha256(self.cert))


if __name__ == "__main__":
    unittest.main()
