"""Tests of the certificates of ModernMath's Lean proofs as the sites read them
(formal/tools/formal.py, read_certificates) and of their part in the flags
(latex/tools/status.py): a certificate is stale when a Lean file it read has changed or
Mathlib has moved, reviewed when a person has read its Lean statements as they are now,
and it counts for the flag certified only when it is neither stale nor partial and is
reviewed.

  python3 -m unittest discover -s latex/tools/tests -p 'test_*.py'
"""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(ROOT / "formal" / "tools"))

import formal  # noqa: E402
import ledger  # noqa: E402

# A file of the repository that a certificate can name, with its hash as certify.py
# computes it.
FILE = "formal/sources.yaml"
SHA = hashlib.sha256((ROOT / FILE).read_text(encoding="utf-8").encode("utf-8")).hexdigest()
MATHLIB = formal.sources()["mathlib"]["commit"]
STATEMENTS = "ModernMath/Statements/Test/Example.lean"


def certificate(**changes):
    c = dict(label="thm:example", tag="0000", entry="00-test/01-example", coverage="full",
             certified=[dict(decl="ModernMath.example", statement=": True",
                             statement_sha256="0", reviewed=None)],
             not_yet_proved=[], statement_file=f"formal/lean/{STATEMENTS}",
             proof_file="formal/lean/ModernMath/Proofs/Test/Example.lean",
             sources={FILE: SHA}, mathlib=MATHLIB, modernmath="0" * 40,
             issued="2026-12-11T00:00:00Z", reviewed=False)
    c.update(changes)
    return c


class CertificatesTest(unittest.TestCase):
    def read(self, *certs, reviewed=()):
        """read_certificates of a folder holding certs, with the declarations `reviewed`
        reviewed in the ledger."""
        items = [dict(decl=d, file=STATEMENTS, group=2) for d in reviewed]
        with tempfile.TemporaryDirectory() as folder:
            for c in certs:
                Path(folder, f"{c['tag']}.json").write_text(json.dumps(c), encoding="utf-8", newline="\n")
            Path(folder, "broken.json").write_text("{", encoding="utf-8", newline="\n")
            with mock.patch.object(ledger, "native", return_value=[]), \
                    mock.patch.object(ledger, "classify", return_value=items):
                return formal.read_certificates(folder)

    def test_valid_but_not_reviewed(self):
        c = self.read(certificate())["thm:example"]
        self.assertFalse(c["stale"])
        self.assertEqual(c["changed"], [])
        self.assertFalse(c["reviewed"])
        self.assertFalse(c["counts"])
        self.assertTrue(c["url"].endswith("/formal-data/certificates/0000.json"))

    def test_reviewed_in_full_counts(self):
        c = self.read(certificate(), reviewed=["ModernMath.example"])["thm:example"]
        self.assertTrue(c["reviewed"])
        self.assertTrue(c["counts"])

    def test_reviewed_in_part_does_not_count(self):
        c = self.read(certificate(coverage="part", not_yet_proved=["ModernMath.other"]),
                      reviewed=["ModernMath.example"])["thm:example"]
        self.assertTrue(c["reviewed"])
        self.assertFalse(c["counts"])

    def test_changed_file_is_stale(self):
        c = self.read(certificate(sources={FILE: "0" * 64}),
                      reviewed=["ModernMath.example"])["thm:example"]
        self.assertTrue(c["stale"])
        self.assertEqual(c["changed"], [FILE])
        self.assertFalse(c["counts"])

    def test_missing_file_is_stale(self):
        c = self.read(certificate(sources={"formal/lean/Gone.lean": SHA}))["thm:example"]
        self.assertEqual(c["changed"], ["formal/lean/Gone.lean"])
        self.assertTrue(c["stale"])

    def test_other_mathlib_is_stale(self):
        c = self.read(certificate(mathlib="1" * 40), reviewed=["ModernMath.example"])["thm:example"]
        self.assertEqual(c["changed"], [])
        self.assertTrue(c["stale"])
        self.assertFalse(c["counts"])

    def test_no_folder(self):
        self.assertEqual(formal.read_certificates(ROOT / "no-such-folder"), {})

    def test_phrase(self):
        c = dict(certificate(coverage="part", not_yet_proved=["a", "b"]), reviewed=False)
        self.assertEqual(formal.certificate_phrase(c),
                         "proved in part in ModernMath's Lean library (1 of 3 Lean statements) "
                         "and checked by machine; its Lean statement is not yet reviewed by a person")


class FlagTest(unittest.TestCase):
    def test_a_certificate_that_counts_certifies(self):
        import site_map
        import status
        src = site_map.read(ROOT / "latex")
        label = "prop:generically-ergodic-not-smooth"
        with mock.patch.object(formal, "certified_labels", return_value=set()):
            before = status.classify(src)[label]
        with mock.patch.object(formal, "certified_labels", return_value={label}):
            after = status.classify(src)[label]
        self.assertNotEqual(before, "certified")
        self.assertEqual(after, "certified")


if __name__ == "__main__":
    unittest.main()
