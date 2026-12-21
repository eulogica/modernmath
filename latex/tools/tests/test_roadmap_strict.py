"""Regression tests for global roadmap validation and the supplier trust boundary.

Small two-area examples exercise failures which a single-area export cannot see.
The Polish actions trial also checks that the original partial export remains usable.
"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "formal" / "tools"))
import roadmap  # noqa: E402


PIN = "a" * 40
A = "03-mathematical-logic/01-alpha"
B = "22-topological-groups/01-beta"


class TinyLibrary(roadmap.Library):
    """Two entries with real Library resolution methods and no filesystem reads."""

    def __init__(self):
        self.alias = {}
        self.statements = {}
        self.src = dict(statements=[], deps={}, aliases=self.alias)
        self.links = {}
        self.sources = {"mathlib": dict(kind="lean", commit=PIN)}
        self.data = {"mathlib": dict(commit=PIN, declarations={
            "Fixture.proved": dict(file="Mathlib/Fixture.lean", line=1, end=2,
                                   kind="theorem", exported=True),
        })}
        self.source_data_problems = {}
        self.strands = {"03Exx": ("Set theory", [A]),
                        "22Axx": ("Topological groups", [B])}
        self.subarea = {A: "03Exx", B: "22Axx"}
        self.name = {A: "Alpha", B: "Beta"}
        self.entry_label = {A: "sec:alpha", B: "sec:beta"}
        self.entry_title = {A: "Alpha", B: "Beta"}
        self.section_entry = {v: k for k, v in self.entry_label.items()}
        self.subsection = {}
        self.tables = {}
        self.used = set()
        self._plans = {}
        self.add("thm:a", A, ["thm:b"])
        self.add("thm:b", B)

    def add(self, label, stem, needs=(), kind="theorem"):
        st = dict(label=label, file=stem, kind=kind, title=label, num="1.1")
        self.statements[label] = st
        self.src["statements"].append(st)
        self.src["deps"][label] = dict(statement=list(needs), proof=[])
        self.used.update(needs)

    def contract(self, label="thm:b", **changes):
        link = dict(source="mathlib", match="same", decls=["Fixture.proved"],
                    checked="2026-12-20", note="Fixture equivalence.",
                    part="22-topological-groups")
        link.update(changes)
        self.links[label] = [link]
        return link

    def plan(self, stem):
        items, where, heads = [], {}, {}
        for st in self.src["statements"]:
            if st["file"] != stem:
                continue
            role = ("prose" if st["kind"] == "remark" else
                    "supplied" if self.supplied(st["label"]) else "target")
            number = f"1.{len(heads) + 1}"
            it = dict(st, role=role, body="Fixture statement.")
            if role == "target":
                it["id"] = number
                where[st["label"]] = f"§{number}"
                heads[f"§{number}"] = st["label"]
            else:
                where[st["label"]] = "Layer 1"
            items.append(it)
        for label, subsection in self.subsection.items():
            if subsection["file"] == stem:
                where[label] = "Layer 1"
        return SimpleNamespace(
            stem=stem, name=self.name[stem], title=self.name[stem], opening="Fixture.",
            layers=[dict(n=1, title="First", label=None, items=items)],
            where=where, heads=heads, built={"Layer 1"} if heads else set(),
            notes=[], examples=[], prefix=None,
        )


def readme(name, first="Mathlib.", second="Mathlib."):
    return f"""# Roadmap: {name}

**Summary.** Fixture.

## Conventions

None.

## Layer 1: First

### 1.1 First

**Theorem.** A.

*Needs:* {first}

### 1.2 Second

**Theorem.** B.

*Needs:* {second}

## Scope and ownership

Both sections.

## Exact supplier contracts

None beyond Mathlib.

## Provenance

Fixture.

## References

None.
"""


class GlobalReadmes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.left = Path(self.tmp.name) / "SetTheory"
        self.right = Path(self.tmp.name) / "TopologicalGroups"
        self.left.mkdir()
        self.right.mkdir()

    def write(self, root, name, first="Mathlib.", second="Mathlib."):
        path = root / name / "README.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(readme(name, first, second), encoding="utf-8")
        return path

    def check(self, **kwargs):
        return roadmap.check(self.left, other_roots=[self.right], **kwargs)

    def test_partial_missing_is_allowed_but_strict_missing_fails(self):
        self.write(self.left, "Alpha", "Beta §1.1.")
        self.assertEqual(self.check(), [])
        found = self.check(strict=True)
        self.assertTrue(any("Beta" in p for p in found), found)

    def test_cross_area_cycle_is_seen(self):
        self.write(self.left, "Alpha", "Beta §1.1.")
        self.write(self.right, "Beta", "Alpha §1.1.")
        found = self.check(strict=True)
        self.assertTrue(any("cycle" in p and "Alpha" in p and "Beta" in p
                            for p in found), found)

    def test_cross_area_acyclic_graph_passes(self):
        self.write(self.left, "Alpha", "Beta §1.2.")
        self.write(self.right, "Beta", second="§1.1.")
        self.assertEqual(self.check(strict=True), [])

    def test_wrapped_needs_paragraph_keeps_cross_area_dependency(self):
        self.write(self.left, "Alpha", "Mathlib;\nBeta §1.1.")
        self.write(self.right, "Beta", "Alpha §1.1.")
        found = self.check(strict=True)
        self.assertTrue(any("cycle" in p and "Alpha" in p and "Beta" in p
                            for p in found), found)

    def test_whole_roadmap_reference_checks_every_section(self):
        self.write(self.left, "Alpha", "Beta.")
        self.write(self.right, "Beta", second="Alpha §1.1.")
        self.assertTrue(any("cycle" in p for p in self.check(strict=True)))

    def test_multiple_needs_paragraphs_are_allowed_and_all_are_used(self):
        path = self.write(self.left, "Alpha", "Beta §1.1.")
        path.write_text(path.read_text().replace(
            "*Needs:* Beta §1.1.", "*Needs:* Beta §1.1.\n\n*Needs:* Mathlib."),
            encoding="utf-8")
        self.write(self.right, "Beta", "Alpha §1.1.")
        found = self.check(strict=True)
        self.assertTrue(any("cycle" in p for p in found), found)
        self.write(self.right, "Beta")
        self.assertEqual(self.check(strict=True), [])

    def test_missing_external_section_is_not_satisfied_by_roadmap(self):
        self.write(self.left, "Alpha", "Beta §9.1.")
        self.write(self.right, "Beta")
        found = self.check(strict=True)
        self.assertTrue(any("§9.1" in p for p in found), found)

    def test_missing_external_layer_is_not_satisfied_by_roadmap(self):
        self.write(self.left, "Alpha", "Beta Layer 9.")
        self.write(self.right, "Beta")
        found = self.check(strict=True)
        self.assertTrue(any("Layer 9" in p for p in found), found)

    def test_duplicate_roadmap_names_are_rejected(self):
        self.write(self.left, "Alpha")
        self.write(self.right, "Alpha")
        found = self.check(strict=True)
        self.assertTrue(any("duplicate" in p.lower() and "Alpha" in p for p in found), found)

    def test_duplicate_section_ids_are_rejected(self):
        path = self.write(self.left, "Alpha")
        path.write_text(path.read_text().replace("### 1.2 Second", "### 1.1 Second"),
                        encoding="utf-8")
        found = self.check(strict=True)
        self.assertTrue(any("duplicate" in p.lower() and "1.1" in p for p in found), found)

    def test_library_name_prefix_does_not_hide_a_missing_roadmap(self):
        for name in ("MathlibFake", "Tau Cetious"):
            with self.subTest(name=name):
                self.write(self.left, "Alpha", f"{name} §1.1.")
                self.assertTrue(roadmap.parse_needs(f"{name} §1.1."))
                found = self.check(strict=True)
                self.assertTrue(found)

    def test_unverified_library_declaration_is_not_a_leaf(self):
        self.write(self.left, "Alpha", "Mathlib `Fixture.proved`.")
        found = self.check(strict=True)
        self.assertTrue(any("Fixture.proved" in p for p in found), found)
        self.assertEqual(self.check(strict=True,
                                    supplier_declarations={("mathlib", "Fixture.proved")}), [])

    def test_one_verified_declaration_does_not_cover_another(self):
        self.write(self.left, "Alpha", "Mathlib `Fixture.proved`, `Fixture.missing`.")
        found = self.check(strict=True,
                           supplier_declarations={("mathlib", "Fixture.proved")})
        self.assertTrue(any("Fixture.missing" in p for p in found), found)


class SupplierContracts(unittest.TestCase):
    def setUp(self):
        self.lib = TinyLibrary()
        self.link = self.lib.contract()

    def test_pinned_covering_contract_is_accepted(self):
        self.assertEqual(self.lib.supplied("thm:b"), [self.link])

    def test_old_inventory_without_exported_field_is_supported(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"].pop("exported")
        self.assertEqual(self.lib.supplied("thm:b"), [self.link])

    def test_stale_inventory_is_rejected(self):
        self.lib.data["mathlib"]["commit"] = "b" * 40
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_unpinned_source_is_rejected(self):
        self.lib.sources["mathlib"]["commit"] = "main"
        self.lib.data["mathlib"]["commit"] = "main"
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_missing_declaration_is_rejected(self):
        self.lib.data["mathlib"]["declarations"].clear()
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_empty_declaration_record_is_not_inventory_evidence(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"] = {}
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_private_declaration_is_rejected(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"]["exported"] = False
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_inventory_evidence_of_sorry_is_rejected(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"]["axioms"] = ["sorryAx"]
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_null_axioms_are_rejected_without_a_type_error(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"]["axioms"] = None
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_noncovering_links_are_rejected(self):
        for match in ("partial", "related", "statement"):
            with self.subTest(match=match):
                self.link["match"] = match
                self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_all_declarations_of_a_contract_are_required(self):
        self.link["decls"].append("Fixture.missing")
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_empty_declaration_list_is_not_a_contract(self):
        self.link["decls"] = []
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_invalid_or_missing_check_date_is_rejected(self):
        for checked in ("", "2026-02-31", "yesterday"):
            with self.subTest(checked=checked):
                self.link["checked"] = checked
                self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_a_conflicting_raw_inventory_cannot_be_hidden_by_merge(self):
        self.lib.source_data_problems["mathlib"] = ["conflicting extracted commit"]
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_every_raw_inventory_shard_has_its_pin_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name, commit in (("first.json", PIN), ("second.json", "b" * 40)):
                (folder / name).write_text(json.dumps({
                    "source": "mathlib", "commit": commit, "declarations": {},
                }), encoding="utf-8")
            found = roadmap.inventory_problems(self.lib.sources, folder)
            self.assertIn("mathlib", found)
            self.assertTrue(any("second.json" in p for p in found["mathlib"]), found)


class SourceGraph(unittest.TestCase):
    def setUp(self):
        self.lib = TinyLibrary()

    def test_global_closure_crosses_area_boundaries(self):
        self.assertEqual(roadmap.closure(self.lib, [A], "03Exx"), [A])
        self.assertEqual(roadmap.closure(self.lib, [A]), [A, B])

    def test_source_cycle_is_found_even_before_other_area_is_exported(self):
        self.lib.src["deps"]["thm:b"]["proof"] = ["thm:a"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertTrue(any("cycle" in p and "thm:a" in p and "thm:b" in p
                            for p in found["problems"]), found)

    def test_unknown_label_is_reported_instead_of_dropped(self):
        self.lib.src["deps"]["thm:a"]["proof"] = ["thm:missing"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertTrue(any("thm:missing" in p for p in found["problems"]), found)

    def test_self_dependency_is_reported(self):
        self.lib.src["deps"]["thm:a"]["proof"] = ["thm:a"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertTrue(any("cycle" in p and "thm:a" in p for p in found["problems"]), found)

    def test_prose_dependency_does_not_hide_a_cycle(self):
        self.lib.add("rem:bridge", A, ["thm:b"], kind="remark")
        self.lib.src["deps"]["thm:a"]["statement"] = ["rem:bridge"]
        self.lib.src["deps"]["thm:b"]["proof"] = ["thm:a"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertIn("rem:bridge", found["graph"])
        self.assertTrue(any("cycle" in p for p in found["problems"]), found)

    def test_verified_supplier_is_a_leaf_and_does_not_export_its_proof(self):
        self.lib.contract()
        self.lib.src["deps"]["thm:b"]["proof"] = ["thm:a"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertEqual(found["stems"], [A])
        self.assertIn("thm:b", found["suppliers"])
        self.assertFalse(found["graph"].get("thm:b", set()))
        self.assertEqual(found["problems"], [])

    def test_partial_supplier_does_not_break_a_cycle(self):
        self.lib.contract(match="partial")
        self.lib.src["deps"]["thm:b"]["proof"] = ["thm:a"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertIn(B, found["stems"])
        self.assertNotIn("thm:b", found["suppliers"])
        self.assertTrue(any("cycle" in p for p in found["problems"]), found)

    def test_alias_chain_resolves_before_dependency_traversal(self):
        self.lib.alias.update({"thm:old": "thm:middle", "thm:middle": "thm:b"})
        self.lib.src["deps"]["thm:a"]["statement"] = ["thm:old"]
        found = roadmap.analyse_dependencies(self.lib, [A])
        self.assertIn("thm:b", found["graph"]["thm:a"])
        self.assertEqual(found["problems"], [])

    def test_alias_cycle_is_rejected(self):
        self.lib.alias.update({"thm:old": "thm:middle", "thm:middle": "thm:old"})
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.lib.canon("thm:old")


class PolishTrialAndStatuses(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lib = roadmap.Library()

    def run_main(self, args):
        output = io.StringIO()
        with patch.object(roadmap, "Library", return_value=self.lib), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            try:
                status = roadmap.main(args)
            except SystemExit as error:
                status = error.code
        return status, output.getvalue()

    def test_original_polish_trial_remains_a_successful_partial_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "vaught-transforms",
                "polish-subgroups", "complexity-classes", "--with-dependencies", "--out", tmp,
            ])
            self.assertEqual(status, 0, output)
            roots = list(Path(tmp).glob("*/metadata.toml"))
            readmes = list(Path(tmp).glob("*/*/README.md"))
            self.assertEqual(len(roots), 1)
            self.assertEqual(len(readmes), 13)
            self.assertIn("229 sections", output)
            self.assertTrue(any("PolishGroups" in p.read_text() for p in readmes))

    def test_strict_partial_trial_fails_without_losing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            # A previous invocation's sibling export must not satisfy this invocation.
            stale = Path(tmp) / "EarlierExport" / "PolishGroups" / "README.md"
            stale.parent.mkdir(parents=True)
            stale.write_text(readme("PolishGroups"), encoding="utf-8")
            report_path = Path(tmp) / "validation.json"
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "--strict", "--out", tmp,
                "--report", str(report_path),
            ])
            self.assertEqual(status, 1, output)
            self.assertTrue((Path(tmp) / "SetTheory" / "PolishGroupActions" / "README.md").is_file())
            self.assertTrue(stale.is_file())
            self.assertIn("PolishGroups", output)
            report = json.loads(report_path.read_text())
            self.assertFalse(report["valid"])
            self.assertTrue(report["unresolved"])

    def test_strict_global_trial_exports_required_areas_and_writes_valid_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            report_path = Path(tmp) / "validation.json"
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "vaught-transforms",
                "polish-subgroups", "complexity-classes", "--with-dependencies",
                "--strict", "--out", tmp, "--report", str(report_path),
            ])
            self.assertEqual(status, 0, output)
            self.assertGreater(len(list(Path(tmp).glob("*/metadata.toml"))), 1)
            self.assertEqual(len(list(Path(tmp).glob("*/PolishGroups/README.md"))), 1)
            report = json.loads(report_path.read_text())
            self.assertEqual(report["mode"], "strict-global")
            self.assertTrue(report["valid"])
            self.assertEqual(report["unresolved"], [])
            self.assertEqual(set(report["exported"]), set(report["required"]))

    def test_validation_problem_changes_exit_status_in_partial_mode_too(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(roadmap, "check", return_value=["fixture invalid section"]):
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "--out", tmp,
            ])
            self.assertEqual(status, 1, output)
            self.assertIn("fixture invalid section", output)

    def test_invalid_selection_has_usage_status(self):
        status, _ = self.run_main(["03Exx", "--entries", "not-an-entry"])
        self.assertEqual(status, 2)

    def test_report_artifact_collision_fails_before_deleting_existing_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "SetTheory"
            root.mkdir()
            (root / "sentinel.txt").write_text("Keep the existing export.\n", encoding="utf-8")
            for relative in ("README.md", "metadata.toml", "PolishGroupActions/README.md",
                             "PolishGroupActions/Suggested.lean"):
                with self.subTest(report=relative):
                    report_path = root / relative
                    report_path.parent.mkdir(parents=True, exist_ok=True)
                    report_path.write_text("Existing artifact.\n", encoding="utf-8")
                    before = {p.relative_to(root): p.read_bytes()
                              for p in root.rglob("*") if p.is_file()}
                    status, output = self.run_main([
                        "03Exx", "--entries", "polish-group-actions", "--out", tmp,
                        "--report", str(report_path),
                    ])
                    self.assertEqual(status, 2, output)
                    after = {p.relative_to(root): p.read_bytes()
                             for p in root.rglob("*") if p.is_file()}
                    self.assertEqual(after, before)
                    self.assertNotIn("Traceback", output)


class InventorySchemaErrors(unittest.TestCase):
    def check_invalid_inventory(self, document):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "formal"
            (folder / "data").mkdir(parents=True)
            (folder / "sources.yaml").write_text(
                (ROOT / "formal" / "sources.yaml").read_text(encoding="utf-8"), encoding="utf-8")
            (folder / "data" / "malformed.json").write_text(json.dumps(document), encoding="utf-8")
            output = io.StringIO()
            # Only the source-tree scan is stubbed: formal.data() parses the actual
            # temporary JSON bytes, and Library's input boundary must handle them.
            with patch.object(roadmap.formal, "FORMAL", folder), \
                    patch.object(roadmap.site_map, "read", return_value={"aliases": {}, "statements": []}), \
                    contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                status = roadmap.main(["03Exx", "--out", str(Path(tmp) / "out")])
            self.assertEqual(status, 2, output.getvalue())
            self.assertNotIn("Traceback", output.getvalue())
            self.assertFalse((Path(tmp) / "out").exists())

    def test_inventory_without_source_returns_input_status(self):
        self.check_invalid_inventory({"commit": PIN, "declarations": {}})

    def test_nonmapping_inventory_returns_input_status(self):
        self.check_invalid_inventory([])

    def test_nonmapping_declarations_return_input_status(self):
        self.check_invalid_inventory({"source": "mathlib", "commit": PIN, "declarations": []})

    def test_null_axioms_return_input_status(self):
        self.check_invalid_inventory({"source": "mathlib", "commit": PIN, "declarations": {
            "Fixture.proved": {"kind": "theorem", "axioms": None},
        }})

    def test_nonboolean_exported_field_returns_input_status(self):
        self.check_invalid_inventory({"source": "mathlib", "commit": PIN, "declarations": {
            "Fixture.proved": {"kind": "theorem", "exported": "false"},
        }})


if __name__ == "__main__":
    unittest.main()
