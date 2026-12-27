"""Tests of the certificates of ModernMath's Lean proofs as the sites read them
(formal/tools/formal.py, read_certificates) and of their part in the flags
(latex/tools/status.py).

Each property is decided on its own and none implies another: a certificate is
authenticated when verify_certificates.py verified the signed provenance of exactly its
bytes at this build; stale when a Lean file it read, the toolchain or a dependency pin has
changed; consistent when its tag, declarations, statements, coverage and configuration
reconcile with the repository; reviewed when a person has read its Lean statements as
they are now (never read off the certificate). It is current when authenticated, not
stale and consistent, and it counts for the flag certified only when it is also full and
reviewed. A file that is not a valid certificate for the tag of its name, or whose tag
and label do not name each other in latex/tags, is left out.

The fixture is the exact certificate of tag 9300 issued at commit 92450a2 (run
51836222911), read against the files of that commit that it depends on
(tree-9300-92450a2.json), not against the repository as it is now: a later change of the
Lean library makes the certificate stale on the site, and must not make these tests fail.
The older 9300 at formal-data 087607f, issued at 6ccbeda from other files, is stale there.
No test here verifies a signature: verification manifests are
written by the tests.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import certificate_checks as cc  # noqa: E402
import formal  # noqa: E402
import ledger  # noqa: E402

REAL = ROOT / "formal" / "tools" / "tests" / "data" / "9300-92450a2.json"
OLD = ROOT / "formal" / "tools" / "tests" / "data" / "9300.json"
TREE = ROOT / "formal" / "tools" / "tests" / "data" / "tree-9300-92450a2.json"
LABEL = "prop:generically-ergodic-not-smooth"
DECL = "ModernMath.not_isSmooth_of_isGenericallyErgodic"
STATEMENTS = "ModernMath/Statements/MathematicalLogic/BorelReducibility.lean"
ATTESTED = {"run": "https://github.com/eulogica/modernmath/actions/runs/51836222911/attempts/1",
            "commit": "92450a21c0c348f2d9ad1d3921c1018905947f06", "trigger": "push",
            "subject": "9300.json"}


class CertificatesTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name) / "certs"
        self.folder.mkdir()
        self.manifest = Path(self.temp.name) / "certs.verification.json"
        self.root = Path(self.temp.name) / "repository"
        tree = json.loads(TREE.read_text(encoding="utf-8"))["files"]
        for name, text in tree.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        self.pins = formal.direct_pins(tree["formal/lean/lakefile.toml"])

    def put(self, name="9300.json", cert=None, raw=None):
        path = self.folder / name
        if raw is not None:
            path.write_bytes(raw)
        elif cert is None:
            shutil.copyfile(REAL, path)
        else:
            path.write_text(json.dumps(cert, indent=1) + "\n", encoding="utf-8", newline="\n")
        return path

    def authenticate(self, *names, ok=True, sha=None, where=None):
        records = {n: dict(sha256=sha or cc.file_sha256(self.folder / n), authenticated=ok,
                           tag=n[:-5], attestation=ATTESTED) for n in names}
        (where or self.manifest).write_text(json.dumps(dict(certificates=records)), encoding="utf-8")

    def read(self, reviewed=(), pins=()):
        """The certificates as read against the frozen files. pins: the dependency pins at
        issuance, None when they cannot be read, by default those of the frozen files."""
        pins = self.pins if pins == () else pins
        items = [dict(decl=d, file=STATEMENTS, group=2) for d in reviewed]
        with mock.patch.object(ledger, "native", return_value=[]), \
                mock.patch.object(ledger, "classify", return_value=items), \
                mock.patch.object(formal, "ROOT", self.root), \
                mock.patch.object(formal, "FORMAL", self.root / "formal"), \
                mock.patch.object(formal, "issuance_pins", return_value=pins), \
                mock.patch.dict("os.environ", {"MODERNMATH_CERTIFICATE_VERIFICATION": ""}):
            return formal.read_certificates(self.folder)

    def real(self):
        return json.loads(REAL.read_text(encoding="utf-8"))

    # ---- the real certificates

    def test_older_issuance_is_stale(self):
        self.put(raw=OLD.read_bytes())
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertTrue(c["authenticated"])
        self.assertTrue(c["stale"])
        self.assertTrue(c["changed"])
        self.assertFalse(c["current"])
        self.assertFalse(c["counts"])

    def test_later_changes_of_the_library_make_it_stale(self):
        self.put()
        self.authenticate("9300.json")
        new = self.root / "formal/lean/ModernMath/Defs/Other/New.lean"
        new.parent.mkdir(parents=True)
        new.write_text("module\n", encoding="utf-8")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertEqual(c["changed"], ["formal/lean/ModernMath/Defs/Other/New.lean"])
        self.assertTrue(c["authenticated"])
        self.assertFalse(c["current"])
        self.assertFalse(c["counts"])

    def test_authenticated_current_not_reviewed(self):
        self.put()
        self.authenticate("9300.json")
        c = self.read()[LABEL]
        self.assertTrue(c["authenticated"])
        self.assertEqual(c["provenance"], ATTESTED)
        self.assertFalse(c["stale"])
        self.assertTrue(c["consistent"])
        self.assertTrue(c["current"])
        self.assertEqual(c["coverage"], "full")
        self.assertFalse(c["reviewed"])
        self.assertFalse(c["counts"])
        self.assertIn("no person has reviewed its Lean statements as they are now", c["problems"])
        self.assertTrue(c["url"].endswith("/formal-data/certificates/9300.json"))

    def test_reviewed_in_full_counts(self):
        self.put()
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertTrue(c["counts"])
        self.assertEqual(c["problems"], [])

    def test_review_is_never_read_off_the_certificate(self):
        cert = self.real()
        cert["reviewed"] = True
        cert["certified"][0]["reviewed"] = "Someone, 2026-12-20"
        self.put(cert=cert)
        self.authenticate("9300.json")
        c = self.read()[LABEL]
        self.assertFalse(c["reviewed"])
        self.assertFalse(c["counts"])

    # ---- authentication

    def test_no_manifest_never_counts(self):
        self.put()
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertFalse(c["authenticated"])
        self.assertFalse(c["current"])
        self.assertFalse(c["counts"])

    def test_manifest_for_other_bytes(self):
        self.put()
        self.authenticate("9300.json", sha="0" * 64)
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertFalse(c["authenticated"])
        self.assertFalse(c["counts"])

    def test_bytes_changed_after_verification(self):
        self.put()
        self.authenticate("9300.json")
        cert = self.real()
        cert["issued"] = "2026-12-21T00:00:00Z"
        self.put(cert=cert)
        self.assertFalse(self.read(reviewed=[DECL])[LABEL]["counts"])

    def test_failed_verification(self):
        self.put()
        self.authenticate("9300.json", ok=False)
        self.assertFalse(self.read(reviewed=[DECL])[LABEL]["authenticated"])

    def test_manifest_inside_the_folder_is_ignored(self):
        # formal-data could ship its own "verification"; only the build's copy counts.
        self.put()
        self.authenticate("9300.json", where=self.folder / "certs.verification.json")
        with mock.patch.dict("os.environ", {"MODERNMATH_CERTIFICATE_VERIFICATION":
                                            str(self.folder / "certs.verification.json")}):
            self.assertEqual(formal.verification_manifest(self.folder), {})

    # ---- identity: tag, label, file name

    def test_substituted_tag_is_left_out(self):
        self.put("9301.json")
        self.authenticate("9301.json")
        self.assertEqual(self.read(), {})
        self.assertIn("requested tag", formal.rejected_certificates()["9301.json"])

    def test_label_not_named_by_tag_is_left_out(self):
        cert = self.real()
        cert["label"] = "prop:something-else"
        self.put(cert=cert)
        self.authenticate("9300.json")
        self.assertEqual(self.read(), {})
        self.assertIn("tag does not uniquely", formal.rejected_certificates()["9300.json"])

    def test_two_files_claiming_one_label_are_both_left_out(self):
        self.put()
        cert = self.real()
        cert["tag"] = "9301"
        self.put("9301.json", cert=cert)
        self.authenticate("9300.json", "9301.json")
        with mock.patch.object(cc, "bind_tag"):  # defence in depth behind the registry
            self.assertEqual(self.read(), {})
        self.assertIn("several files", formal.rejected_certificates()["9300.json"])

    def test_malformed_and_foreign_files(self):
        self.put("9300.json", raw=b"{")
        self.put("9301.json", raw=b'{"tag":"9301","tag":"9300"}')
        self.put("notes.json", raw=b"{}")
        self.assertEqual(self.read(), {})
        rejected = formal.rejected_certificates()
        self.assertEqual(set(rejected), {"9300.json", "9301.json", "notes.json"})
        self.assertIn("duplicate JSON key", rejected["9301.json"])

    def test_rejected_judgement_is_left_out(self):
        cert = self.real()
        cert["checks"]["kernels"]["nanoda"] = "failure"
        self.put(cert=cert)
        self.authenticate("9300.json")
        self.assertEqual(self.read(), {})

    # ---- staleness and consistency

    def test_changed_file_is_stale(self):
        cert = self.real()
        f = cert["statement_file"]
        cert["sources"][f] = "0" * 64
        self.put(cert=cert)
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertTrue(c["stale"])
        self.assertEqual(c["changed"], [f])
        self.assertFalse(c["current"])
        self.assertFalse(c["counts"])

    def test_new_definition_file_is_stale(self):
        cert = self.real()
        gone = sorted(p for p in cert["sources"] if "/Defs/" in p)[0]
        del cert["sources"][gone]
        self.put(cert=cert)
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertIn(gone, c["changed"])
        self.assertTrue(c["stale"])

    def test_other_toolchain_is_stale(self):
        cert = self.real()
        cert["toolchain"] = "leanprover/lean4:v4.36.0"
        self.put(cert=cert)
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertTrue(c["stale"])
        self.assertFalse(c["counts"])

    def test_other_mathlib_is_stale(self):
        cert = self.real()
        cert["mathlib"] = "1" * 40
        self.put(cert=cert)
        self.authenticate("9300.json")
        self.assertTrue(self.read(reviewed=[DECL])[LABEL]["stale"])

    def test_other_tau_ceti_pin_is_stale(self):
        self.put()
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL], pins=dict(self.pins, TauCeti="2" * 40))[LABEL]
        self.assertTrue(c["stale"])
        self.assertIn("the pin of TauCeti", c["drift"])

    def test_unknown_issuance_pins_are_stale(self):
        self.put()
        self.authenticate("9300.json")
        self.assertTrue(self.read(reviewed=[DECL], pins=None)[LABEL]["stale"])

    def test_issuance_pins(self):
        # From the lock when there is one; else from git, and None when git cannot say.
        lock = dict(packages=[dict(name="mathlib", rev="3" * 40)])
        self.assertEqual(formal.issuance_pins(dict(dependency_lock=lock)), {"mathlib": "3" * 40})
        shown = mock.Mock(returncode=0, stdout=(self.root / "formal/lean/lakefile.toml")
                          .read_text(encoding="utf-8"))
        with mock.patch.object(formal.subprocess, "run", return_value=shown):
            self.assertEqual(formal.issuance_pins(self.real()), self.pins)
        with mock.patch.object(formal.subprocess, "run", return_value=mock.Mock(returncode=128)):
            self.assertIsNone(formal.issuance_pins(self.real()))

    def test_coverage_claim_that_does_not_reconcile(self):
        cert = self.real()
        cert.update(coverage="part", not_yet_proved=["ModernMath.invented"])
        self.put(cert=cert)
        self.authenticate("9300.json")
        c = self.read(reviewed=[DECL])[LABEL]
        self.assertFalse(c["stale"])
        self.assertFalse(c["consistent"])
        self.assertFalse(c["current"])
        self.assertFalse(c["counts"])

    def test_statement_text_that_does_not_reconcile(self):
        cert = self.real()
        stmt = cert["certified"][0]["statement"] + " ∧ True"
        cert["certified"][0].update(statement=stmt, statement_sha256=cc.digest(stmt))
        self.put(cert=cert)
        self.authenticate("9300.json")
        self.assertFalse(self.read(reviewed=[DECL])[LABEL]["consistent"])

    def test_no_folder(self):
        self.assertEqual(formal.read_certificates(ROOT / "no-such-folder"), {})

    def test_phrase(self):
        c = dict(self.real(), coverage="part", not_yet_proved=["a", "b"], reviewed=False)
        self.assertEqual(formal.certificate_phrase(c),
                         "proved in part in ModernMath's Lean library (1 of 3 Lean statements) "
                         "and checked by machine; its Lean statement is not yet reviewed by a person")


class FlagTest(unittest.TestCase):
    def test_a_certificate_that_counts_certifies(self):
        import site_map
        import status
        src = site_map.read(ROOT / "latex")
        with mock.patch.object(formal, "certified_labels", return_value=set()):
            before = status.classify(src)[LABEL]
        with mock.patch.object(formal, "certified_labels", return_value={LABEL}):
            after = status.classify(src)[LABEL]
        self.assertNotEqual(before, "certified")
        self.assertEqual(after, "certified")

    def test_certified_labels_require_counts(self):
        certs = {LABEL: {"counts": False}, "thm:x": {"counts": True}}
        with mock.patch.object(formal, "certificates", return_value=certs):
            self.assertEqual(formal.certified_labels(), {"thm:x"})


if __name__ == "__main__":
    unittest.main()
