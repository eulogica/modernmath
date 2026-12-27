"""Issuer failure-path tests with temporary fixtures and no network/Lean execution."""
import contextlib
import io
import json
import sys
import unittest
from unittest.mock import patch

import test_certificate_checks as fixture
import certify


class IssuanceTests(unittest.TestCase):
    def setUp(self):
        self.f = fixture.CertificateTests()
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        self.root = self.f.root
        self.reports = self.root / "reports"
        self.reports.mkdir()
        self.out = self.root / "out"
        self.report = self.reports / "01-area__02-entry.json"
        self.report.write_text(json.dumps(self.f.report), encoding="utf-8")
        self.addCleanup(patch.stopall)
        patch.object(certify, "ROOT", self.root).start()
        patch.object(certify, "LEAN", self.root / "formal/lean").start()
        patch.object(certify, "repo_commit", return_value=self.f.c["modernmath"]).start()
        patch.object(certify, "git_head", return_value=self.f.c["modernmath"]).start()
        patch.object(certify, "mathlib_commit", return_value=self.f.c["mathlib"]).start()
        # Real package-HEAD verification is independently exercised in validator tests.
        patch.object(certify, "dependency_lock", return_value={"packages": [
            {"name": "mathlib", "rev": self.f.c["mathlib"], "type": "git"}]}).start()
        patch.object(certify.ledger, "native", return_value=[]).start()
        patch.object(certify.ledger, "reviews", return_value=[]).start()
        patch.object(certify.ledger, "classify", return_value=[]).start()

    def issue(self):
        with patch.object(sys, "argv", ["certify.py", str(self.reports), str(self.out)]), \
                contextlib.redirect_stdout(io.StringIO()):
            return certify.main()

    def test_issue_two_labels_one_comparator(self):
        self.assertEqual(self.issue(), 0)
        self.assertEqual({p.name for p in self.out.iterdir()}, {"9300.json", "9301.json"})
        cert = json.loads((self.out/"9300.json").read_text())
        self.assertEqual(cert["coverage"], "part")
        self.assertEqual(cert["not_yet_proved"], ["ModernMath.b"])
        self.assertFalse(cert["reviewed"])
        self.assertIn("dependency_lock", cert)

    def test_no_reports_fails(self):
        self.report.unlink()
        with self.assertRaisesRegex(ValueError, "complete nonempty"):
            self.issue()

    def test_extra_report_fails(self):
        (self.reports/"01-area__03-other.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "complete nonempty"):
            self.issue()

    def test_accepted_with_failed_step_fails(self):
        self.f.report["report"]["check_axioms"]["judgement"] = "failure"
        self.report.write_text(json.dumps(self.f.report))
        with self.assertRaisesRegex(ValueError, "steps"):
            self.issue()

    def test_config_accepted_for_wrong_theorem_fails(self):
        self.f.report["report"]["config"]["theorem_names"] = ["ModernMath.other"]
        self.report.write_text(json.dumps(self.f.report))
        with self.assertRaisesRegex(ValueError, "report configuration differs"):
            self.issue()

    def test_unmapped_theorem_fails(self):
        self.f.put("latex/tags", "9300 prop:target\n")
        with self.assertRaisesRegex(ValueError, "requested tag"):
            self.issue()

    def test_duplicate_tag_fails(self):
        self.f.put("latex/tags", "9300 prop:target\n9300 prop:other\n")
        with self.assertRaisesRegex(ValueError, "tag does not uniquely"):
            self.issue()

    def test_output_must_be_fresh(self):
        self.out.mkdir()
        (self.out/"old.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "not empty"):
            self.issue()

    def test_hidden_pending_statement_blocks_issuance(self):
        # A `lemma` citing the label would have been skipped, and 9300 issued as full.
        text = (self.root/self.f.statement_file).read_text()
        self.f.put(self.f.statement_file, text.replace(
            "end ModernMath", "/-- (ModernMath, `prop:other`) -/\nlemma extra : True := sorry\nend ModernMath"))
        with self.assertRaisesRegex(ValueError, "not followed by `theorem`"):
            self.issue()
        self.assertFalse(any(self.out.iterdir()) if self.out.exists() else False)

    def test_failure_in_a_later_report_writes_nothing(self):
        # Replayed for real on 2026-12-20: the bundle's issuer wrote 9300.json before it
        # rejected the Baire report. Every certificate is now written only at the end.
        later = self.reports / "02-zzz__01-later.json"
        later.write_text(json.dumps(self.f.report), encoding="utf-8")
        cfg = self.root / "formal/lean/comparator/02-zzz/01-later.json"
        cfg.parent.mkdir(parents=True)
        cfg.write_text(json.dumps(dict(self.f.config, theorem_names=["ModernMath.missing"])))
        with self.assertRaises(ValueError):
            self.issue()
        self.assertEqual(list(self.out.iterdir()), [])

    def test_wrong_issuer_checkout_fails(self):
        with patch.object(certify, "git_head", return_value="0"*40):
            with self.assertRaisesRegex(ValueError, "checkout commit mismatch"):
                self.issue()


if __name__ == "__main__":
    unittest.main()
