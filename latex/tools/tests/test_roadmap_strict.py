"""Regression tests for global roadmap validation and the supplier trust boundary.

Small two-area examples exercise failures which a single-area export cannot see.
The Polish actions trial also checks that the original partial export remains usable.
"""
import contextlib
import io
import json
import os
import shutil
import subprocess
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
                                   kind="theorem", exported=True,
                                   axioms=["propext", "Classical.choice", "Quot.sound"]),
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
        path.write_text(path.read_text(encoding="utf-8").replace(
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
        path.write_text(path.read_text(encoding="utf-8").replace("### 1.2 Second", "### 1.1 Second"),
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
            self.assertTrue(any("PolishGroups" in p.read_text(encoding="utf-8") for p in readmes))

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
            report = json.loads(report_path.read_text(encoding="utf-8"))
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
            report = json.loads(report_path.read_text(encoding="utf-8"))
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


# ------------------------------------------------------------------ the real planner
#
# The tests below run the real Plan and Writer on entries given as MyST items (read_myst
# is patched), so that what is written can be compared with what the statements need.


class PlannedLibrary(TinyLibrary):
    """Two (or three) entries whose MyST items are given here, planned by the real Plan."""

    def __init__(self):
        super().__init__()
        self.statements.clear()
        self.src["statements"].clear()
        self.src["deps"].clear()
        self.used.clear()
        self.codes, self.msc_title, self.bib, self.tags = {}, {}, {}, {}
        self.myst = {A: [], B: []}

    def section(self, stem, title, label=None):
        self.myst[stem].append(dict(type="section", label=label and label.replace(":", "-", 1),
                                    title=title))
        if label:
            self.subsection[label] = dict(file=stem, label=label, title=title)

    def item(self, stem, label, kind="theorem", needs=(), body=None):
        self.add(label, stem, needs, kind)
        self.myst[stem].append(dict(type="block", kind=kind, label=label.replace(":", "-", 1),
                                    title=label, body=body or f"Statement {label}."))

    def text(self, stem, body):
        self.myst[stem].append(dict(type="block", kind="text", label=None, title="", body=body))

    def read(self, stem):
        return self.name[stem], "Fixture.", [dict(x) for x in self.myst[stem]]

    def plan(self, stem):
        return super(TinyLibrary, self).plan(stem)   # the real one, also when Library is patched


def needs_of(markdown):
    """{section id: its Needs value} of a written layer or README."""
    out, cur = {}, None
    for line in markdown.split("\n"):
        if line.startswith("### "):
            cur = line.split()[1]
        elif line.startswith("*Needs:*") and cur:
            out[cur] = line[len("*Needs:*"):].strip()
    return out


class RealPlanner(unittest.TestCase):
    def setUp(self):
        self.lib = PlannedLibrary()
        patcher = patch.object(roadmap, "read_myst", side_effect=self.lib.read)
        patcher.start()
        self.addCleanup(patcher.stop)

    def written(self, stem=A):
        plan = self.lib.plan(stem)
        w = roadmap.Writer(self.lib, plan, {A, B})
        return plan, w, "\n".join(w.layer(g) for g in plan.layers)

    # A dependency through prose (defect D1: the emitted Needs dropped it).

    def test_a_remark_of_the_same_layer_passes_on_its_needs(self):
        lib = self.lib
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:s")
        lib.item(A, "rem:r", "remark", ["thm:s"])
        lib.item(A, "thm:t", needs=["rem:r"])
        _, _, md = self.written()
        self.assertEqual(needs_of(md)["1.2"], "§1.1.", md)

    def test_a_remark_passes_on_a_need_of_another_sub_area(self):
        lib = self.lib
        lib.section(B, "Beta layer", "sec:beta-layer")
        lib.item(B, "thm:b")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "rem:bridge", "remark", ["thm:b"])
        lib.item(A, "thm:a", needs=["rem:bridge"])
        plan, w, md = self.written()
        self.assertEqual(needs_of(md)["1.1"], "Beta §1.1.", md)
        self.assertEqual(w.other, {"Beta": {"§1.1"}})

    def test_a_chain_of_remarks_and_a_supplied_statement_are_seen_through(self):
        lib = self.lib
        lib.contract("thm:lib")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:lib")
        lib.item(A, "rem:one", "remark", ["rem:two"])
        lib.item(A, "rem:two", "remark", ["thm:lib"])
        lib.item(A, "thm:t", needs=["rem:one"])
        _, w, md = self.written()
        self.assertEqual(needs_of(md)["1.1"], "Mathlib `Fixture.proved`.", md)
        self.assertIn("thm:lib", w.supplier)

    def test_a_remark_leading_back_to_its_section_keeps_the_cycle_visible(self):
        lib = self.lib
        lib.section(A, "Only", "sec:only")
        lib.item(A, "rem:loop", "remark", ["thm:t"])
        lib.item(A, "thm:t", needs=["rem:loop"])
        _, _, md = self.written()
        self.assertEqual(needs_of(md)["1.1"], "§1.1.", md)

    # A whole roadmap (defects D2 and D3: collapsed to its sections, or written bare).

    def test_a_whole_roadmap_is_written_as_its_layers_even_beside_a_section(self):
        lib = self.lib
        lib.section(B, "First", "sec:beta-first")
        lib.item(B, "thm:b")
        lib.section(B, "Second", "sec:beta-second")
        lib.item(B, "thm:b2")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:whole", needs=["sec:beta"])
        lib.item(A, "thm:mixed", needs=["sec:beta", "thm:b"])
        _, w, md = self.written()
        needs = needs_of(md)
        self.assertEqual(needs["1.1"], "Beta Layer 1, Layer 2.", md)
        self.assertEqual(needs["1.2"], "Beta Layer 1, §1.1, Layer 2.", md)
        self.assertTrue(all(ids for _, ids in roadmap.parse_needs(needs["1.1"])))

    def test_a_divided_subsection_is_cited_as_all_of_its_layers(self):
        self.divided_entry()
        lib = self.lib
        lib.section(B, "Beta layer", "sec:beta-layer")
        lib.item(B, "thm:b", needs=["sec:first"])
        _, _, md = self.written(B)
        self.assertEqual(needs_of(md)["1.1"], "Alpha Layer 1, Layer 3.", md)

    # Layers whose subsections need each other (the layer-ordering advisories).

    def divided_entry(self):
        lib = self.lib
        lib.section(A, "First", "sec:first")
        lib.item(A, "thm:t2")
        lib.text(A, "Before the next statement.")
        lib.item(A, "thm:t1", needs=["thm:u1"])
        lib.section(A, "Second", "sec:second")
        lib.item(A, "thm:u1", needs=["thm:t2"])
        lib.item(A, "thm:u2")

    def test_subsections_that_need_each_other_are_divided_in_build_order(self):
        self.divided_entry()
        plan, _, md = self.written()
        self.assertEqual([g["title"] for g in plan.layers],
                         ["First (part 1 of 2)", "Second", "First (part 2 of 2)"])
        self.assertEqual({k: plan.where[k] for k in ("thm:t2", "thm:u1", "thm:u2", "thm:t1")},
                         {"thm:t2": "§1.1", "thm:u1": "§2.1", "thm:u2": "§2.2", "thm:t1": "§3.1"})
        for label, where in plan.where.items():
            if where.startswith("§"):
                for u in self.lib.terminals(label):
                    if plan.where.get(u, "").startswith("§"):
                        self.assertLessEqual(roadmap.section_key(plan.where[u])[0],
                                             roadmap.section_key(where)[0], (label, u))
        # The prose before thm:t1 stays with it, in its layer.
        self.assertLess(md.index("Before the next statement."), md.index("### 3.1"))
        self.assertGreater(md.index("Before the next statement."), md.index("## Layer 3"))
        self.assertEqual([a["kind"] for a in plan.advisories], ["divided"])

    def test_a_cycle_of_sections_cannot_be_divided_and_is_reported(self):
        lib = self.lib
        lib.section(A, "First", "sec:first")
        lib.item(A, "thm:t1", needs=["thm:u1"])
        lib.section(A, "Second", "sec:second")
        lib.item(A, "thm:u1", needs=["thm:t1"])
        plan, _, _ = self.written()
        self.assertEqual(sorted(plan.where[x] for x in ("thm:t1", "thm:u1")), ["§1.1", "§2.1"])
        self.assertIn("unsplittable", [a["kind"] for a in plan.advisories])

    def test_a_subsection_without_sections_opens_the_next_layer(self):
        lib = self.lib
        lib.section(A, "Background", "sec:background")
        lib.item(A, "rem:notation", "remark", body="The notation.")
        lib.section(A, "Main", "sec:main")
        lib.item(A, "thm:m", needs=["rem:notation"])
        plan, _, md = self.written()
        self.assertEqual([g["title"] for g in plan.layers], ["Main"])
        self.assertTrue(all(any(it["role"] == "target" for it in g["items"]) for g in plan.layers))
        self.assertLess(md.index("**Background.**"), md.index("The notation."))
        self.assertLess(md.index("The notation."), md.index("### 1.1"))
        self.assertEqual(plan.where["sec:background"], "Layer 1")
        self.assertEqual([a["kind"] for a in plan.advisories], ["merged"])

    def test_a_link_to_the_entry_itself_is_not_its_first_layer(self):
        lib = self.lib
        lib.item(A, "thm:first")
        lib.text(A, "The notation of [](#sec-alpha).")
        _, w, md = self.written()
        self.assertIn("The notation of this roadmap.", md)

    # The check of what is written against the source graph.

    def readme_tree(self, tmp):
        for stem in (A, B):
            plan = self.lib.plan(stem)
            path = Path(tmp) / self.lib.subarea[stem] / plan.name / "README.md"
            path.parent.mkdir(parents=True)
            path.write_text(roadmap.Writer(self.lib, plan, {A, B}).readme(), encoding="utf-8")
        return [Path(tmp) / code for code in ("03Exx", "22Axx")]

    def test_needs_lost_through_prose_are_detected_in_what_is_written(self):
        lib = self.lib
        lib.section(B, "Beta layer", "sec:beta-layer")
        lib.item(B, "thm:b")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:s")
        lib.item(A, "rem:r", "remark", ["thm:s", "thm:b"])
        lib.item(A, "thm:t", needs=["rem:r"])
        with tempfile.TemporaryDirectory() as tmp:
            # Written as the exporter did before: direct needs only, so the remark is dropped.
            with patch.object(PlannedLibrary, "terminals", lambda self, label: self.needs(label)):
                roots = self.readme_tree(tmp)
            parsed = {}
            self.assertEqual(roadmap.check(roots[0], strict=True, other_roots=roots[1:],
                                           parsed=parsed), [])
            found = roadmap.coverage_problems(lib, [lib.plan(A), lib.plan(B)], parsed)
            self.assertTrue(any("Alpha §1.2" in p and "omit §1.1" in p for p in found), found)
            self.assertTrue(any("Alpha §1.2" in p and "omit Beta §1.1" in p for p in found), found)
        with tempfile.TemporaryDirectory() as tmp:
            roots = self.readme_tree(tmp)
            parsed = {}
            self.assertEqual(roadmap.check(roots[0], strict=True, other_roots=roots[1:],
                                           parsed=parsed), [])
            self.assertEqual(roadmap.coverage_problems(lib, [lib.plan(A), lib.plan(B)], parsed), [])

    def test_a_reference_that_the_statement_does_not_need_is_detected(self):
        lib = self.lib
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:s")
        lib.item(A, "thm:t")
        parsed = dict(sections={"Alpha": ["1.1", "1.2"]}, layers={"Alpha": {"1"}},
                      needs={("Alpha", "1.1"): ["Mathlib."], ("Alpha", "1.2"): ["§1.1; Mathlib `X.y`."]})
        found = roadmap.coverage_problems(lib, [lib.plan(A)], parsed)
        self.assertTrue(any("cite §1.1" in p for p in found), found)
        self.assertTrue(any("Mathlib `X.y`" in p for p in found), found)

    def test_partial_closure_follows_a_subsection_reference_in_the_same_sub_area(self):
        lib = self.lib
        c = "03-mathematical-logic/02-gamma"
        lib.strands["03Exx"][1].append(c)
        lib.subarea[c], lib.name[c], lib.entry_label[c] = "03Exx", "Gamma", "sec:gamma"
        lib.section_entry["sec:gamma"] = c
        lib.myst[c] = []
        lib.section(c, "Gamma layer", "sec:gamma-layer")
        lib.item(c, "thm:c")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:a", needs=["sec:gamma-layer"])
        self.assertEqual(roadmap.closure(lib, [A], "03Exx"), [A, c])

    # What the independent review of the repair found (latent in the corpus, but for 1).

    def coverage(self, stem=A):
        """The coverage problems of a roadmap as written, read back from its layers."""
        plan, _, md = self.written(stem)
        needs = needs_of(md)
        parsed = dict(sections={plan.name: list(needs)},
                      needs={(plan.name, k): [v] for k, v in needs.items()})
        return roadmap.coverage_problems(self.lib, [plan], parsed)

    def test_an_example_with_a_covering_link_stays_a_section_everywhere(self):
        # ex:first-order-structures and ex:cardinality-sentences: used examples with a
        # covering link were sections of their roadmaps, yet cited as Mathlib declarations
        # and taken as leaves by the closures.
        lib = self.lib
        lib.contract("ex:e")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "ex:e", "example")
        lib.item(A, "thm:t", needs=["ex:e"])
        plan, w, md = self.written()
        self.assertEqual(plan.where["ex:e"], "§1.1")
        self.assertEqual(needs_of(md)["1.2"], "§1.1.", md)
        self.assertEqual((lib.supplied("ex:e"), w.supplier), ([], {}))
        self.assertNotIn("ex:e", roadmap.analyse_dependencies(lib, [A])["suppliers"])
        self.assertEqual(self.coverage(), [])

    def test_a_whole_roadmap_of_supplied_statements_is_cited_by_their_declarations(self):
        lib = self.lib
        lib.contract("thm:b")
        lib.section(B, "Beta first", "sec:beta-first")
        lib.item(B, "thm:b")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:whole", needs=["sec:beta"])
        _, w, md = self.written()
        self.assertEqual(needs_of(md)["1.1"], "Mathlib `Fixture.proved`.", md)
        self.assertEqual(w.other, {})
        self.assertNotIn("the roadmap as a whole", w.contracts())
        self.assertEqual(self.coverage(), [])

    def test_a_cited_subsection_passes_on_what_its_remarks_need(self):
        lib = self.lib
        lib.section(B, "Background", "sec:beta-bg")
        lib.item(B, "rem:bg", "remark", ["thm:b2"])
        lib.section(B, "Main", "sec:beta-main")
        lib.item(B, "thm:b2")
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:a", needs=["sec:beta-bg"])
        lib.item(A, "thm:whole", needs=["sec:beta"])
        _, w, md = self.written()
        # The background holds no section: what its remark needs is the need.
        self.assertEqual(needs_of(md)["1.1"], "Beta §1.1.", md)
        # The whole roadmap is its layer; the section the remark needs is in it.
        self.assertEqual(needs_of(md)["1.2"], "Beta Layer 1.", md)
        self.assertEqual(w.other, {"Beta": {"§1.1", "Layer 1"}})
        self.assertEqual(self.coverage(), [])
        graph = roadmap.analyse_dependencies(lib, [A])["graph"]
        self.assertIn("rem:bg", graph["sec:beta-bg"])
        self.assertIn("thm:b2", graph["rem:bg"])

    def test_a_section_citing_its_own_subsection_is_reported_and_divides_nothing(self):
        lib = self.lib
        lib.section(A, "First", "sec:first")
        lib.item(A, "thm:t2")
        lib.item(A, "thm:t1", needs=["thm:u1"])
        lib.section(A, "Second", "sec:second")
        lib.item(A, "thm:u1", needs=["thm:t2", "sec:second"])
        lib.item(A, "thm:u2", needs=["sec:second"])
        plan, _, md = self.written()
        # A valid build order exists; the reference to the subsection holding a section
        # makes its sections no needs of each other.
        self.assertEqual([g["title"] for g in plan.layers],
                         ["First (part 1 of 2)", "Second", "First (part 2 of 2)"])
        self.assertEqual([a["kind"] for a in plan.advisories], ["divided"])
        self.assertEqual(needs_of(md), {"1.1": "Mathlib.", "2.1": "§1.1.", "2.2": "Mathlib.",
                                        "3.1": "§2.1."}, md)
        found = self.coverage()
        for at, label in (("Alpha §2.1", "thm:u1"), ("Alpha §2.2", "thm:u2")):
            self.assertTrue(any(p.startswith(at) and "sec:second" in p and "holding it" in p
                                for p in found), found)

    def test_a_section_citing_its_own_roadmap_is_reported(self):
        lib = self.lib
        lib.section(A, "Only", "sec:only")
        lib.item(A, "thm:s")
        lib.item(A, "thm:t", needs=["sec:alpha"])
        _, _, md = self.written()
        self.assertEqual(needs_of(md)["1.2"], "Mathlib.", md)
        self.assertTrue(any("Alpha §1.2" in p and "holding it" in p for p in self.coverage()))


class NothingToFormalise(unittest.TestCase):
    """An entry without a section (every definition and result supplied, or prose only)
    asks for no Lean code: it is left out of the export, and the report names it."""

    C = "03-mathematical-logic/02-gamma"

    def setUp(self):
        self.lib = lib = PlannedLibrary()
        lib.strands["03Exx"][1].append(self.C)
        lib.subarea = {A: "03Exx", self.C: "03Exx", B: "22Axx"}
        lib.name[self.C] = lib.entry_title[self.C] = "Gamma"
        lib.entry_label[self.C] = "sec:gamma"
        lib.section_entry["sec:gamma"] = self.C
        lib.myst[self.C] = []
        # Gamma: a supplied theorem, and a remark that rests on it.
        lib.contract("thm:c")
        lib.section(self.C, "Gamma first", "sec:gamma-first")
        lib.item(self.C, "thm:c")
        lib.item(self.C, "rem:c", "remark", ["thm:c"])
        patcher = patch.object(roadmap, "read_myst", side_effect=lib.read)
        patcher.start()
        self.addCleanup(patcher.stop)

    run_main = PolishTrialAndStatuses.run_main

    def target(self, **kwargs):
        self.lib.section(A, "Only", "sec:only")
        self.lib.item(A, "thm:a", **kwargs)

    def export(self, *args, code="03Exx"):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = Path(tmp.name) / "out"
        status, output = self.run_main([code, "--out", str(out), "--report",
                                        str(Path(tmp.name) / "report.json"), *args])
        self.assertNotIn("Traceback", output)
        report = json.loads((Path(tmp.name) / "report.json").read_text(encoding="utf-8"))
        return status, output, report, out

    def test_it_is_left_out_and_the_report_names_it(self):
        self.target()
        status, output, report, out = self.export()
        self.assertEqual(status, 0, output)
        self.assertEqual([p.parent.name for p in out.glob("*/*/README.md")], ["Alpha"])
        self.assertNotIn("Gamma", (out / "SetTheory" / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(report["exported"], [A])
        self.assertEqual(report["counts"]["roadmaps"], 1)
        self.assertEqual(report["counts"]["left_out"], 1)
        self.assertEqual(report["left_out"], [dict(entry=self.C, name="Gamma", supplied=["thm:c"])])
        self.assertIn(f"left out: Gamma ({self.C})", output)
        # What supplies its statements stays in the report, with its evidence.
        self.assertIn("thm:c", report["suppliers"])

    def test_strict_validation_requires_nothing_of_it(self):
        # A section that needs the entry as a whole, and one that needs its remark, need the
        # declaration behind them; the entry itself is no unresolved requirement.
        self.target(needs=["sec:gamma"])
        self.lib.item(A, "thm:a2", needs=["rem:c"])
        for args in (["--strict"], ["--strict", "--with-dependencies"]):
            for chosen in ([], ["--entries", "alpha"]):
                with self.subTest(args=args + chosen):
                    status, output, report, out = self.export(*args, *chosen)
                    self.assertEqual(status, 0, output)
                    self.assertEqual(report["unresolved"], [])
                    self.assertEqual(report["exported"], [A])
                    self.assertEqual(report["required"], [A])
                    self.assertEqual(report["counts"]["required_roadmaps"], 1)
                    text = (out / "SetTheory" / "Alpha" / "README.md").read_text(encoding="utf-8")
                    self.assertEqual(needs_of(text), {"1.1": "Mathlib `Fixture.proved`.",
                                                      "1.2": "Mathlib `Fixture.proved`."})

    def test_a_dependency_reached_through_it_is_still_required(self):
        # Its remark rests on a target of Beta: leaving the entry out must not hide that.
        self.lib.section(B, "Beta first", "sec:beta-first")
        self.lib.item(B, "thm:b")
        self.lib.item(self.C, "rem:c2", "remark", ["thm:b"])
        self.target(needs=["rem:c2"])
        status, output, report, out = self.export("--strict")
        self.assertEqual(status, 1, output)
        self.assertEqual(report["unresolved"], [B])
        status, output, report, out = self.export("--strict", "--with-dependencies")
        self.assertEqual(status, 0, output)
        self.assertEqual(set(report["exported"]), {A, B})
        text = (out / "SetTheory" / "Alpha" / "README.md").read_text(encoding="utf-8")
        self.assertEqual(needs_of(text), {"1.1": "Beta §1.1."})

    def test_a_mention_of_it_links_to_the_entry_and_names_no_roadmap(self):
        self.target(body="As in [the topic](#sec-gamma) and {prf:ref}`rem-c`; see "
                         "{prf:ref}`thm-c`.")
        status, output, _, out = self.export()
        self.assertEqual(status, 0, output)
        text = (out / "SetTheory" / "Alpha" / "README.md").read_text(encoding="utf-8")
        url = "https://modernmath.com/mathematical-logic/gamma/"
        self.assertIn(f"As in the topic (the ModernMath entry [Gamma]({url})) and "
                      f"the ModernMath entry [Gamma]({url}#rem-c); see thm:c (Mathlib "
                      "`Fixture.proved`).",
                      text)

    def test_a_selection_with_nothing_to_formalise_writes_no_roadmap(self):
        for args in ([], ["--strict"], ["--strict", "--with-dependencies"]):
            with self.subTest(args=args):
                status, output, report, out = self.export("--entries", "gamma", *args)
                self.assertEqual(status, 0, output)
                self.assertFalse(out.exists())
                self.assertIn("Nothing to export", output)
                self.assertTrue(report["valid"])
                self.assertEqual(report["exported"], [])
                self.assertEqual([x["entry"] for x in report["left_out"]], [self.C])

    def test_an_earlier_export_is_left_as_it_is_when_nothing_is_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "SetTheory" / "Gamma" / "README.md"
            old.parent.mkdir(parents=True)
            old.write_text("An earlier export.\n", encoding="utf-8")
            status, output = self.run_main(["03Exx", "--entries", "gamma", "--out", tmp])
            self.assertEqual(status, 0, output)
            self.assertEqual(old.read_text(encoding="utf-8"), "An earlier export.\n")
            self.assertIn("earlier export", output)
            # The report may not be written into it either, as when roadmaps are written.
            status, output = self.run_main(["03Exx", "--entries", "gamma", "--out", tmp,
                                            "--report", str(old)])
            self.assertEqual(status, 2, output)
            self.assertEqual(old.read_text(encoding="utf-8"), "An earlier export.\n")

    def test_a_target_missing_from_the_myst_version_keeps_its_roadmap(self):
        # Only the LaTeX version has the unsupplied thm:lost: the entry has something to
        # formalise, whatever its plan says, and the strict check must still report it.
        self.target()
        self.lib.add("thm:lost", self.C)
        status, output, report, out = self.export("--strict")
        self.assertEqual(status, 1, output)
        self.assertEqual(report["left_out"], [])
        self.assertIn(self.C, report["exported"])
        self.assertTrue(any("thm:lost" in p for p in report["problems"]), report["problems"])


def empty_layer_readme(name, first):
    return readme(name, first).replace("## Scope and ownership",
                                       "## Layer 2: Text only\n\nProse.\n\n## Scope and ownership")


class CheckedReferences(unittest.TestCase):
    setUp, write, check = GlobalReadmes.setUp, GlobalReadmes.write, GlobalReadmes.check

    def test_a_layer_without_sections_satisfies_no_need(self):
        self.write(self.left, "Alpha", "Beta Layer 2.")
        path = self.right / "Beta" / "README.md"
        path.parent.mkdir(parents=True)
        path.write_text(empty_layer_readme("Beta", "Mathlib."), encoding="utf-8")
        found = self.check(strict=True)
        self.assertTrue(any("Beta Layer 2" in p and "no sections" in p for p in found), found)

    def test_a_need_of_a_later_layer_is_a_gap(self):
        path = self.left / "Alpha" / "README.md"
        path.parent.mkdir(parents=True)
        text = readme("Alpha", "§2.1.").replace(
            "## Scope and ownership",
            "## Layer 2: Later\n\n### 2.1 Later\n\n**Theorem.** C.\n\n*Needs:* Mathlib.\n\n"
            "## Scope and ownership")
        path.write_text(text, encoding="utf-8")
        for strict in (False, True):
            found = self.check(strict=strict)
            self.assertTrue(any("§2.1" in p and "later layer" in p for p in found), (strict, found))

    def test_a_bare_roadmap_name_is_reported(self):
        self.write(self.left, "Alpha", "Beta.")
        self.write(self.right, "Beta")
        found = self.check()
        self.assertTrue(any("names the roadmap Beta without a section or a layer" in p
                            for p in found), found)

    def test_a_sub_area_and_a_roadmap_of_the_same_name_are_reported(self):
        # Tau Ceti's ids are unique over every roadmap, the sub-area's included
        # (roadmap_ids.py): RiemannSurfaces/RiemannSurfaces is refused there.
        (self.right / "metadata.toml").write_text('topic = "math.GR"\n', encoding="utf-8")
        (self.right / "README.md").write_text("# Roadmap: the sub-area\n", encoding="utf-8")
        self.write(self.left, "Alpha")
        self.write(self.right, "TopologicalGroups")
        for strict in (False, True):
            found = self.check(strict=strict)
            self.assertTrue(any("TopologicalGroups" in p and "both" in p for p in found),
                            (strict, found))


class StricterContracts(unittest.TestCase):
    setUp = SupplierContracts.setUp

    def test_nonstandard_axioms_are_rejected(self):
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"]["axioms"] = [
            "propext", "Fixture.extraAxiom"]
        self.assertEqual(self.lib.supplied("thm:b"), [])
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"]["axioms"] = [
            "propext", "Classical.choice", "Quot.sound"]
        self.assertEqual(self.lib.supplied("thm:b"), [self.link])

    def test_a_check_date_in_the_future_is_rejected(self):
        self.link["checked"] = "2999-01-01"
        self.assertEqual(self.lib.supplied("thm:b"), [])

    def test_a_declaration_without_an_axiom_audit_is_rejected(self):
        # An inventory that records no axioms (#print axioms) is no evidence that the
        # declaration rests on the standard ones only (formal/roadmap-audit/OBLIGATIONS.md, C1).
        self.lib.data["mathlib"]["declarations"]["Fixture.proved"].pop("axioms")
        self.assertEqual(self.lib.supplied("thm:b"), [])
        self.assertTrue(any("no axiom audit" in p
                            for p in roadmap.supplier_problems(self.lib, self.link)))

    def test_tau_ceti_declarations_meet_the_axiom_rule_of_mathlib(self):
        absent = object()
        cases = ((absent, False), ([], True), (["propext", "Classical.choice", "Quot.sound"], True),
                 (["sorryAx"], False), (["propext", "TauCeti.extraAxiom"], False))
        self.lib.sources["tauceti"] = dict(kind="lean", commit=PIN, mathlib=PIN)
        for axioms, accepted in cases:
            with self.subTest(axioms=axioms):
                info = dict(file="TauCeti/Fixture.lean", line=1, end=2, kind="theorem")
                if axioms is not absent:
                    info["axioms"] = axioms
                self.lib.data["tauceti"] = dict(commit=PIN, declarations={"TauCeti.proved": info})
                link = self.lib.contract(source="tauceti", decls=["TauCeti.proved"])
                self.assertEqual(self.lib.supplied("thm:b"), [link] if accepted else [])


class ReportAndNames(unittest.TestCase):
    setUpClass = classmethod(PolishTrialAndStatuses.setUpClass.__func__)
    run_main = PolishTrialAndStatuses.run_main

    def unchanged(self, tmp, args):
        root = Path(tmp) / "SetTheory"
        root.mkdir(exist_ok=True)
        (root / "sentinel.txt").write_text("Keep the existing export.\n", encoding="utf-8")
        before = sorted(p.relative_to(tmp) for p in Path(tmp).rglob("*"))
        status, output = self.run_main(["03Exx", "--entries", "polish-group-actions",
                                        "--out", tmp] + args)
        self.assertEqual(status, 2, output)
        self.assertEqual(sorted(p.relative_to(tmp) for p in Path(tmp).rglob("*")), before)
        self.assertNotIn("Traceback", output)

    def test_a_report_under_a_regular_file_is_refused_before_exporting(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "plain").write_text("A file.\n", encoding="utf-8")
            self.unchanged(tmp, ["--report", str(Path(tmp) / "plain" / "report.json")])

    def test_a_report_at_or_above_the_output_directory_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            for report in (out, Path(tmp) / "out" / "SetTheory"):
                with self.subTest(report=report):
                    status, output = self.run_main([
                        "03Exx", "--entries", "polish-group-actions", "--out", str(out),
                        "--report", str(report)])
                    self.assertEqual(status, 2, output)
                    self.assertFalse(out.exists())

    @unittest.skipUnless(os.name == "nt", "Windows renames these paths when it writes them")
    def test_a_report_path_that_windows_would_rename_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            for report in (f"{out}\\SetTheory.\\README.md", f"{out}\\SetTheory \\r.json",
                           f"\\\\?\\{out}\\SetTheory\\r.json"):
                with self.subTest(report=report):
                    status, output = self.run_main([
                        "03Exx", "--entries", "polish-group-actions", "--out", str(out),
                        "--report", report])
                    self.assertEqual(status, 2, output)
                    self.assertFalse(out.exists())

    def test_a_report_that_resolves_into_the_export_once_written_is_refused(self):
        # A short name (SETTHE~1) or a link that comes to name an exported directory only
        # once it exists: the report is checked again before it is written.
        with tempfile.TemporaryDirectory() as tmp:
            out, alias = Path(tmp) / "out", Path(tmp) / "alias"
            real_export = roadmap.export

            def export_then_alias(*args, **kwargs):
                result = real_export(*args, **kwargs)
                if os.name == "nt":
                    import _winapi
                    _winapi.CreateJunction(str(out / "SetTheory"), str(alias))
                else:
                    alias.symlink_to(out / "SetTheory", target_is_directory=True)
                return result
            with patch.object(roadmap, "export", side_effect=export_then_alias):
                status, output = self.run_main([
                    "03Exx", "--entries", "polish-group-actions", "--out", str(out),
                    "--report", str(alias / "README.md")])
            self.assertEqual(status, 2, output)
            self.assertTrue((out / "SetTheory" / "README.md").read_text(encoding="utf-8")
                            .startswith("# Roadmap"))

    def test_a_name_that_is_no_tau_ceti_id_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            status, output = self.run_main(["03Exx", "--entries", "polish-group-actions",
                                            "--name", "Set_Theory", "--out", tmp])
            self.assertEqual(status, 2, output)
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_a_sub_area_named_as_one_of_its_roadmaps_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            status, output = self.run_main(["03Exx", "--entries", "polish-group-actions",
                                            "--name", "PolishGroupActions", "--out", tmp])
            self.assertEqual(status, 2, output)
            self.assertIn("PolishGroupActions", output)
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_no_two_roadmaps_of_an_export_of_everything_share_a_name(self):
        # Tau Ceti's ids are unique over all its roadmaps (roadmap_ids.py), the sub-areas'
        # included, so the default names of all sub-areas and entries are distinct.
        subareas = [roadmap.subarea_name(code, title)
                    for code, (title, _) in self.lib.strands.items()]
        names = subareas + list(self.lib.name.values())
        self.assertEqual(sorted(n for n in set(names) if names.count(n) > 1), [])
        for name in subareas:
            self.assertRegex(name, r"\A[A-Za-z][A-Za-z0-9]*\Z")
        self.assertEqual(sorted(set(roadmap.NAME) - set(self.lib.strands)), [])

    def test_a_sub_area_titled_as_its_entry_exports_under_its_name_in_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            status, output = self.run_main(["30Fxx", "--out", tmp])
            self.assertEqual(status, 0, output)
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["RiemannSurfaceTheory"])
            self.assertTrue((Path(tmp) / "RiemannSurfaceTheory" / "RiemannSurfaces"
                             / "README.md").is_file())

    def test_a_name_taken_in_tau_ceti_is_a_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            tauceti = Path(tmp) / "TauCetiRoadmap-checkout"
            taken = tauceti / "TauCetiRoadmap" / "Elsewhere" / "PolishGroupActions" / "README.md"
            taken.parent.mkdir(parents=True)
            taken.write_text("# Roadmap: taken\n", encoding="utf-8")
            report = Path(tmp) / "report.json"
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "--out", str(Path(tmp) / "out"),
                "--tauceti-roadmap", str(tauceti), "--report", str(report)])
            self.assertEqual(status, 1, output)
            self.assertIn("PolishGroupActions is taken in TauCetiRoadmap", output)
            self.assertIn("tauceti_roadmap", json.loads(report.read_text(encoding="utf-8")))

    def test_the_report_records_advisories_and_declaration_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            report_path = Path(tmp) / "validation.json"
            status, output = self.run_main([
                "03Exx", "--entries", "polish-group-actions", "vaught-transforms",
                "polish-subgroups", "complexity-classes", "--with-dependencies",
                "--strict", "--out", tmp, "--report", str(report_path)])
            self.assertEqual(status, 0, output)
            raw = report_path.read_bytes()
            self.assertNotIn(b"\r\n", raw)
            report = json.loads(raw.decode("utf-8"))
            self.assertTrue(all({"entry", "kind", "text"} <= set(a) for a in report["advisories"]))
            self.assertIn("divided", {a["kind"] for a in report["advisories"]})
            contracts = [l for links in report["suppliers"].values() for l in links]
            self.assertTrue(contracts)
            self.assertTrue(all(set(l["evidence"]) == set(l["decls"]) for l in contracts))


@unittest.skipUnless(shutil.which("git"), "needs git")
class TauCetiCheckout(unittest.TestCase):
    @staticmethod
    def git(*args, cwd):
        return subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@localhost",
                               *args], cwd=cwd, capture_output=True, text=True, check=True).stdout

    def checkout(self, tmp):
        tc = Path(tmp) / "checkout"
        for rel, meta in (("Area/Literal", "id = 'GroupTheory'\n"),
                          ("Area/Nested", '[extra]\nid = "Inner"\n')):
            folder = tc / "TauCetiRoadmap" / rel
            folder.mkdir(parents=True)
            (folder / "README.md").write_text("# Roadmap: fixture\n", encoding="utf-8")
            (folder / "metadata.toml").write_text(meta, encoding="utf-8")
        return tc

    def test_ids_are_read_as_tau_ceti_reads_them(self):
        # roadmap_ids.py reads the top-level `id` of metadata.toml with tomllib.
        with tempfile.TemporaryDirectory() as tmp:
            ids = roadmap.tauceti_ids(self.checkout(tmp))["ids"]
            self.assertIn("GroupTheory", ids)
            self.assertNotIn("Inner", ids)
            self.assertIn("Literal", ids)

    def test_the_head_is_the_checkout_s_own(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.git("init", "-q", ".", cwd=tmp)
            self.git("commit", "-q", "--allow-empty", "-m", "enclosing", cwd=tmp)
            tc = self.checkout(tmp)
            # Not a repository of its own (git passes over an empty .git and finds the
            # enclosing one): no head, not the enclosing repository's.
            (tc / ".git").mkdir()
            self.assertIsNone(roadmap.tauceti_ids(tc)["head"])
            with patch.object(roadmap.subprocess, "run", side_effect=FileNotFoundError("git")):
                self.assertIsNone(roadmap.tauceti_ids(tc)["head"])
            (tc / ".git").rmdir()
            self.git("init", "-q", ".", cwd=tc)
            self.git("commit", "-q", "--allow-empty", "-m", "checkout", cwd=tc)
            self.assertEqual(roadmap.tauceti_ids(tc)["head"], self.git("rev-parse", "HEAD", cwd=tc).strip())


if __name__ == "__main__":
    unittest.main()
