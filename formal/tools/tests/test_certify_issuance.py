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


class ReviewTests(unittest.TestCase):
    """No network, real approvals or writes to the review register."""

    def setUp(self):
        self.f = fixture.CertificateTests()
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        self.root = self.f.root
        self.ledger = certify.ledger
        self.cc = self.ledger.correspondence
        self.formal = self.ledger.formal
        self.addCleanup(patch.stopall)
        patch.object(self.formal, "ROOT", self.root).start()
        patch.object(self.formal, "FORMAL", self.root / "formal").start()
        # The statement file imports the definitions, as those of the library do.
        statements = "import ModernMath.Defs.Foo\n" + (self.root / self.f.statement_file).read_text()
        self.f.put(self.f.statement_file, statements)
        self.f.c["sources"][self.f.statement_file] = fixture.cc.digest(statements)
        self.f.put("formal/lean/lakefile.toml", "")
        self.f.put("formal/lean/lake-manifest.json", {"packages": []})
        self.tex = "latex/entries/01-area/02-entry.tex"
        self.md = "myst/01-area/02-entry.md"
        self.f.put(self.tex, r"\label{prop:target} A")
        self.f.put(self.md, ":label: prop-target\nA")
        self.row = dict(entry="01-area/02-entry", label="prop:target",
                        targets={"ModernMath.a": "A", "ModernMath.b": "B"}, gaps=[])
        self.rows = {"9300": self.row}
        self.f.put("formal/native-coverage.json", self.rows)
        self.item = dict(source="modernmath", file=self.f.statement_file.removeprefix("formal/lean/"),
                         decl="ModernMath.a", labels=["prop:target"], code="theorem a : True := sorry")
        self.record = dict(decl=self.item["decl"], source="modernmath", file=self.item["file"],
                           reviewer="R. Example", date="2026-01-01", decision="approved",
                           scope="full", independent=True, sha256=self.ledger.sha256(self.item["code"]),
                           context_sha256=self.cc.context(self.root, self.item))

    def group(self, *records):
        return self.ledger.classify([self.item.copy()], list(records))[0]["group"]

    def test_synthetic_current_and_invalid_records(self):
        self.assertEqual(self.group(self.record), 2)
        for k in self.record:
            with self.subTest(omitted=k):
                self.assertEqual(self.group({a: b for a, b in self.record.items() if a != k}), 1)
        for k, v in (("scope", "partial"), ("decision", "pending"), ("date", "2099-01-01"),
                     ("date", "2026-02-29"), ("reviewer", "YOUR NAME"), ("reviewer", "Claude"),
                     ("independent", "yes"), ("reviewer", "  "), ("context_sha256", "0" * 64),
                     ("decision", "rejected"), ("date", "1 January 2026"), ("independent", False)):
            with self.subTest(field=k, value=v):
                self.assertEqual(self.group(dict(self.record, **{k: v})), 1)

    def test_latest_record_supersedes_old_approval(self):
        self.assertEqual(self.group(self.record, dict(self.record, decision="withdrawn")), 1)
        self.assertEqual(self.group(self.record, dict(self.record, sha256="f" * 64)), 1)

    def test_partial_approval_then_full_then_withdrawn(self):
        partial = dict(self.record, scope="the first assertion")
        self.assertEqual(self.group(partial), 1)
        self.assertEqual(self.group(partial, self.record), 2)
        self.assertEqual(self.group(self.record, partial), 1)

    def test_withdrawal_without_a_file_still_supersedes(self):
        withdrawn = {k: v for k, v in dict(self.record, decision="withdrawn").items() if k != "file"}
        self.assertEqual(self.group(self.record, withdrawn), 1)
        # Another file's record of a declaration with the same name is about that file.
        self.assertEqual(self.group(self.record, dict(self.record, decision="withdrawn",
                                                      file="ModernMath/Proofs/Area/Entry.lean")), 2)

    def test_records_out_of_order_approve_nothing(self):
        later = dict(self.record, date="2026-02-01", decision="withdrawn")
        self.assertEqual(self.group(later, self.record), 1)
        self.assertEqual(self.group(later, dict(self.record, date="2026-02-02")), 2)

    def test_names_of_programs_and_people(self):
        for name in ("Claude Opus 5.6", "claude-opus-5-6", "Claude (Anthropic)", "GPT-5", "ChatGPT 5.5 Pro",
                     "github-actions[bot]", "AI assistant", "Reviewer 2", "An LLM", "Claude Code reviewer",
                     "Gemini 3 Pro", "n/a", "42", None, 7):
            with self.subTest(name=name):
                self.assertEqual(self.group(dict(self.record, reviewer=name)), 1)
        for name in ("Claude Chevalley", "Ai Weiwei", "Frédéric Mistral", "J.-P. Serre", "李雅"):
            with self.subTest(name=name):
                self.assertEqual(self.group(dict(self.record, reviewer=name)), 2)

    def test_an_author_of_the_lean_code_is_not_independent(self):
        """Neither an author of the statements nor one of the definitions that they import."""
        for file, others in ((self.f.statement_file, 2), ("formal/lean/ModernMath/Defs/Foo.lean", 2),
                             ("formal/lean/ModernMath/Defs/Other.lean", None)):
            path = self.root / file
            before = path.read_text() if path.exists() else ""
            self.f.put(file, "/-\nAuthors: Zoë Example-Noether, Ada B. Writer and\n  Ute Third\n-/\n" + before)
            record = dict(self.record, context_sha256=self.cc.context(self.root, self.item))
            for name in ("Zoë Example-Noether", "zoe example noether", "Example-Noether, Zoë", "Z. Example-Noether",
                         "Ada Writer", "A. B. Writer", "Ute Third (University of Somewhere)", "Third"):
                with self.subTest(file=file, name=name):
                    self.assertEqual(self.group(dict(record, reviewer=name)), 1 if others else 2)
            for name in ("R. Example", "Ada Third", "Adam Writer", "A. Ada", "李雅"):
                with self.subTest(file=file, name=name):
                    self.assertEqual(self.group(dict(record, reviewer=name)), 2)
            self.f.put(file, before)

    def test_a_new_hypothesis_or_a_lost_clause_in_lean(self):
        """An extra hypothesis, or a conclusion with a part fewer, is new code to read, even
        when the certificate is issued again and every target passes."""
        for code in ("theorem a (h : False) : True := sorry", "theorem a [Nonempty Nat] : True := sorry"):
            with self.subTest(code=code):
                changed = dict(self.item, code=code)
                self.assertEqual(self.ledger.classify([changed], [self.record])[0]["group"], 1)
        text = (self.root / self.f.statement_file).read_text()
        self.f.put(self.f.statement_file, text.replace("namespace ModernMath\n",
                                                       "namespace ModernMath\nvariable (h : False)\n", 1))
        self.assertEqual(self.group(self.record), 1)     # an ambient hypothesis: same code, new context

    def test_a_clause_omitted_from_the_inventory(self):
        del self.row["targets"]["ModernMath.b"]
        self.f.put("formal/native-coverage.json", self.rows)
        self.assertEqual(self.group(self.record), 1)
        self.assertTrue(any("disagrees with the statement file" in p
                            for p in self.cc.problems(self.root, [self.item], [])))

    def definition(self):
        code = "def Foo : Prop := True"
        self.f.put("formal/lean/comparator/01-area/02-entry.json",
                   dict(self.f.config, challenge_module="ModernMath.Statements.Foo"))
        item = dict(self.item, file="ModernMath/Defs/Foo.lean", decl="ModernMath.Foo", labels=[], code=code)
        return item, dict(self.record, file=item["file"], decl=item["decl"],
                          sha256=self.ledger.sha256(code), context_sha256=self.cc.context(self.root, item))

    def test_a_definition_is_bound_to_its_page(self):
        item, record = self.definition()

        def group():
            return self.ledger.classify([item.copy()], [record])[0]["group"]

        self.assertEqual(group(), 2)
        for p in (self.tex, self.md):
            with self.subTest(page=p):
                before = (self.root / p).read_text()
                self.f.put(p, before + " and one more condition")
                self.assertEqual(group(), 1)
                self.f.put(p, before)
        self.f.put("myst/01-area/03-other.md", "unrelated")
        self.assertEqual(group(), 2)

    def test_a_definition_file_that_is_not_imported(self):
        """It makes every certificate stale, and the workflow issues them again. A person's
        reading of a statement that does not use it stands."""
        self.f.put("formal/lean/ModernMath/Defs/Other.lean", "-- another page's definitions")
        self.assertEqual(self.group(self.record), 2)
        with self.assertRaisesRegex(ValueError, "source set"):
            self.f.verify()

    def test_register_problems(self):
        self.assertEqual(self.cc.review_problems([self.record]), [])
        for bad in ("text", dict(self.record, reviewer="Claude Opus 5.6"), dict(self.record, date="2026-2-1"),
                    dict(self.record, decision="ok"), {k: v for k, v in self.record.items() if k != "file"}):
            with self.subTest(record=bad):
                self.assertEqual(len(self.cc.review_problems([bad])), 1)

    def test_inventory_problems(self):
        items = [self.item, dict(self.item, decl="ModernMath.b")]
        self.assertEqual(self.cc.problems(self.root, items, []), [])
        self.rows["9301"] = dict(self.row, label="prop:other")
        self.f.put("formal/native-coverage.json", self.rows)
        self.assertEqual(len(self.cc.problems(self.root, items, [])), 1)
        del self.rows["9301"]
        # A definition that the statement uses names a label of a page that nobody is asked to read.
        self.f.put("latex/entries/01-area/03-definition.tex", r"\label{def:foo}")
        self.f.put("myst/01-area/03-definition.md", ":label: def-foo")
        self.f.put("latex/tags", "9300 prop:target\n9301 prop:other\n9302 def:foo\n")
        self.f.put("formal/native-coverage.json", self.rows)
        items.append(dict(self.item, file="ModernMath/Defs/Foo.lean", decl="ModernMath.Foo", labels=["def:foo"]))
        found = self.cc.problems(self.root, items, [])
        self.assertEqual(len(found), 1)
        self.assertIn("also_read lacks 01-area/03-definition", found[0])
        self.row["also_read"] = ["01-area/03-definition"]
        self.f.put("formal/native-coverage.json", self.rows)
        self.assertEqual(self.cc.problems(self.root, items, []), [])

    def test_mathlib_and_tau_ceti_need_no_native_review(self):
        for source in ("mathlib", "tauceti"):
            with self.subTest(source=source):
                item = dict(self.item, source=source, code="")
                self.assertEqual(self.ledger.classify([item], [])[0]["group"], 2)
                self.assertEqual(self.formal.status([dict(source=source, match="same")]), "same")
                self.assertEqual(self.formal.status([dict(source=source, match="general"),
                                                     dict(source="modernmath", match="partial")]), "general")

    def test_context_change(self):
        for p in [self.tex, self.md, self.f.statement_file, self.f.def_file,
                  "formal/lean/lake-manifest.json", "formal/lean/lean-toolchain"]:
            with self.subTest(path=p):
                before = (self.root / p).read_text()
                self.f.put(p, before + "\n-- new clause")
                self.assertEqual(self.group(self.record), 1)
                self.f.put(p, before)
        self.f.put(self.f.proof_file, "new proof")
        self.f.put("myst/01-area/03-other.md", "unrelated")
        self.assertEqual(self.group(self.record), 2)

    def test_operating_definition_on_another_page(self):
        page = "01-area/03-definition"
        self.row["also_read"] = [page]
        self.f.put("formal/native-coverage.json", self.rows)
        self.f.put("latex/entries/" + page + ".tex", "Definition")
        self.f.put("myst/" + page + ".md", "Definition")
        record = dict(self.record, context_sha256=self.cc.context(self.root, self.item))
        self.assertEqual(self.group(record), 2)
        self.f.put("myst/" + page + ".md", "Definition changed")
        self.assertEqual(self.group(record), 1)

    def test_new_gap_invalidates_review(self):
        self.row["gaps"].append("Missing counterexample")
        self.f.put("formal/native-coverage.json", self.rows)
        self.assertEqual(self.group(self.record), 1)

    def test_full_target_set_is_insufficient(self):
        c = self.f.c
        self.assertEqual(self.cc.coverage(c, self.rows, {}), "partial")
        c.update(coverage="full", not_yet_proved=[])
        c["certified"].append(dict(decl="ModernMath.b"))
        self.assertEqual(self.cc.coverage(c, self.rows, {}), "mapped")
        self.assertEqual(self.cc.coverage(c, {}, {}), "unmapped")
        link = dict(source="modernmath", match="partial")
        self.assertEqual(self.cc.coverage(c, self.rows, {"prop:target": [link]}), "partial")
        self.row["gaps"].append("Missing ordinal representation")
        self.assertEqual(self.cc.coverage(c, self.rows, {}), "partial")
        del self.row["targets"]["ModernMath.b"]
        self.assertEqual(self.cc.coverage(c, self.rows, {}), "unmapped")

    def test_transitive_local_proof_and_comment(self):
        p = "formal/lean/ModernMath/Proofs/Helper.lean"
        q = "formal/lean/ModernMath/ForMathlib/Fact.lean"
        self.f.put(p, "import ModernMath.ForMathlib.Fact")
        self.f.put(q, "-- shared lemma")
        self.f.put(self.f.proof_file, "/- x /- y -/\nimport a false match\n-/\nmodule\n"
                   "public import ModernMath.Proofs.Helper\n")
        self.assertEqual(fixture.cc.local_inputs(self.root, {self.f.proof_file}),
                         {self.f.def_file, self.f.proof_file, p, q})
        for f in (self.f.proof_file, p, q):
            self.f.c["sources"][f] = fixture.cc.digest((self.root / f).read_text())
        self.f.verify()
        self.f.put(q, "-- different lemma")
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            self.f.verify()

    def test_reader_requires_independent_checks(self):
        folder = self.root / "certificates"
        cert = self.f.c
        self.f.config["theorem_names"].append("ModernMath.b")
        self.f.put(self.f.config_path, self.f.config)
        cert["sources"][self.f.config_path] = fixture.cc.digest((self.root / self.f.config_path).read_text())
        cert["certified"].append(dict(cert["certified"][0], decl="ModernMath.b"))
        lock = {"packages": [{"type": "git", "name": "mathlib", "rev": cert["mathlib"]}]}
        cert.update(coverage="full", not_yet_proved=[], dependency_lock=lock)
        self.f.put("formal/lean/lake-manifest.json", lock)
        self.f.put("certificates/9300.json", cert)
        info = {"tag": "9300", "authenticated": True, "sha256": fixture.cc.file_sha256(folder / "9300.json")}
        self.f.put("formal/sources.yaml", {"mathlib": {"commit": cert["mathlib"]}})
        patch.object(self.formal, "verification_manifest", return_value={"9300.json": info}).start()
        items = [dict(self.item, decl=d["decl"], group=2) for d in cert["certified"]]
        patch.object(self.ledger, "classify", return_value=items).start()
        patch.object(self.ledger, "native", return_value=[]).start()

        def read():
            return self.formal.read_certificates(folder)[cert["label"]]

        self.assertTrue(read()["counts"])
        info["authenticated"] = False
        self.assertFalse(read()["counts"])
        info["authenticated"] = True
        items[1]["group"] = 1
        self.assertFalse(read()["counts"])
        items[1]["group"] = 2
        self.row["gaps"].append("missing assertion")
        self.f.put("formal/native-coverage.json", self.rows)
        self.assertFalse(read()["counts"])
        self.assertIn("partial", self.formal.certificate_phrase(read()))
        self.f.put("formal/lean/lake-manifest.json", dict(lock, version="different"))
        self.assertTrue(read()["stale"])
        self.assertFalse(read()["counts"])


if __name__ == "__main__":
    unittest.main()
