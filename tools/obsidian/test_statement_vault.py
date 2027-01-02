"""Run from the repository root with python3 -m unittest discover -s tools/obsidian."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import yaml

if __package__:
    from . import make_vaults, statement_vault, vault_sync
else:
    import make_vaults
    import statement_vault
    import vault_sync


def sample():
    pages = [dict(code="03E10.1", title="Ordinals", msc="03E10", secondary=[],
                  url="/mathematical-logic/ordinals/", stem="03-mathematical-logic/52-ordinals"),
             dict(code="03E04.1", title="Other page", msc="03E04", secondary=["03E10"],
                  url="/mathematical-logic/other/", stem="03-mathematical-logic/other")]
    nodes = {t: dict(page=p, tag=t, proofCount=2, label="prop:" + t, kind="proposition",
                     name=t + " [[unsafe]]", num="1", titleGiven=True, line=20, area="mathematical-logic")
             for t, p in [("0001", -1), ("0002", 1), ("0003", 0), ("0004", 0), ("0005", 1)]}
    return dict(format=1, commit="a" * 40, pages=pages, nodes=nodes, order=list(nodes),
                edges=[["0001", "0002", ["P1"]], ["0002", "0003", ["S", "P1", "P2"]],
                       ["0002", "0004", ["P1", "P2"]], ["0003", "0004", ["S"]],
                       ["0004", "0005", ["P1"]]])


def grouped():
    g = sample()
    g["format"] = 2
    g["proofs"] = [
        dict(target=t, index=i, page=p, line=ln, route=1, title=title)
        for t in list(g["nodes"])[1:]
        for i, p, ln, title in [(1, 0, 31, "Geometric assertion"), (2, 1, 58, "Remaining assertions")]]
    g["externalResults"] = [dict(target="0003", index=2, key="Book", locator="Theorem 13")]
    g["formalLinks"] = [dict(target="0003", source="modernmath", index=1, decls=["Example.lemma", "Example.extra"], match="part")]
    return g


class Cards(unittest.TestCase):
    def test_components_are_required_together_and_keep_their_sources(self):
        g = grouped()
        files = statement_vault.render(g, ["03E10"], canvases=["0003"], offline=True)
        card = files["Generated/MM-0003.md"].decode()
        props = yaml.safe_load(card.split("---")[1])
        self.assertEqual((props["proof_components"], props["proof_routes"]), (2, 1))
        self.assertIn("All parts of this route are required together", card)
        self.assertIn("**P1** · Geometric assertion", card)
        self.assertIn("**P2** · Remaining assertions", card)
        self.assertIn("52-ordinals.tex#L31", card)
        self.assertIn("other.tex#L58", card)
        self.assertIn("Statement + R1 P1 + R1 P2", card)
        self.assertIn("**R1 P2** · Book · Theorem 13", card)
        self.assertIn("## Formal correspondences", card)
        self.assertIn("modernmath · Example.lemma, Example.extra · part (jointly)", card)
        self.assertNotIn("/explore/", card)
        self.assertEqual(card.count("[[Generated/"), 1)
        self.assertEqual(props["inputs"], 1)
        diagram = json.loads(files["Maps/MM-0003.canvas"])
        legend, = [n for n in diagram["nodes"] if n["id"] == "legend"]
        self.assertIn("required together", legend["text"])
        self.assertIn("other.tex#L58", legend["text"])
        self.assertEqual(diagram["edges"][0]["label"], "Statement + R1 P1 + R1 P2")
        self.assertEqual(yaml.safe_load(files["Statements.base"])["views"][-1]["name"],
                         "Multiple proof components")
        self.assertNotIn(b"proof_routes", files["Generated/MM-0002.md"])
        g["proofs"].reverse()
        self.assertEqual(files, statement_vault.render(g, ["03E10"], canvases=["0003"], offline=True))

    def test_alternative_routes_and_legacy_unknown_grouping(self):
        g = grouped()
        g["proofs"][3].update(route=2, title="Second [[untrusted]]\n<script>")
        card = statement_vault.render(g)["Generated/MM-0003.md"].decode()
        self.assertIn("proof_routes: 2", card)
        self.assertIn("Choose one complete route", card)
        self.assertIn("Statement + R1 P1 + R2 P2", card)
        self.assertIn("**R2 P2** · Book", card)
        self.assertNotIn("[[untrusted]]", card)
        self.assertNotIn("<script>", card)
        self.assertIn("/explore/#tag=0003", card)
        old = statement_vault.render(sample())["Generated/MM-0003.md"].decode()
        self.assertIn("grouping is unknown", old)
        self.assertNotIn("proof_routes", old)

    def test_invalid_proof_metadata(self):
        for corrupt in [lambda g: g["proofs"].pop(),
                        lambda g: g["proofs"].append(g["proofs"][0]),
                        lambda g: g["proofs"][0].update(route=True),
                        lambda g: g["proofs"][0].update(route=2),
                        lambda g: g["proofs"][0].update(target="0001"),
                        lambda g: g["proofs"][0].update(title=""),
                        lambda g: g["proofs"][0].update(line=0),
                        lambda g: g["proofs"][0].update(page=-1),
                        lambda g: g["proofs"][0].update(index=3),
                        lambda g: g["pages"][0].update(stem="../bad"),
                        lambda g: g["externalResults"][0].update(index=3),
                        lambda g: g["formalLinks"][0].update(target="0001")]:
            g = grouped()
            corrupt(g)
            with self.assertRaises(ValueError):
                statement_vault.render(g)

    def test_scope_roles_and_diagram(self):
        out = statement_vault.render(sample(), ["03E10"], canvases=["0003"])
        self.assertNotIn("Generated/MM-0001.md", out)
        self.assertNotIn("Generated/MM-0005.md", out)
        self.assertIn(b'"boundary"', out["Generated/MM-0002.md"])
        card = out["Generated/MM-0003.md"].decode()
        self.assertNotIn("[[unsafe", card)
        self.assertIn("Statement + Proof 1 + Proof 2", card)
        self.assertEqual(card.count("[[Generated/MM-0002|"), 1)
        self.assertIn("52-ordinals.tex#L20", card)
        props = yaml.safe_load(card.split("---")[1])
        self.assertEqual(props["mm_tag"], "0003")
        self.assertEqual(props["both_roles"], 1)
        self.assertEqual(props["users"], 1)
        self.assertIn(b"both_roles: 0", out["Generated/MM-0004.md"])
        self.assertEqual(len(yaml.safe_load(out["Statements.base"])["views"]), 3)
        diagram = json.loads(out["Maps/MM-0003.canvas"])
        edges = {(e["fromNode"], e["toNode"]): e["label"] for e in diagram["edges"]}
        self.assertEqual(edges, {("0002", "0003"): "Statement + Proof 1 + Proof 2",
                                 ("0002", "0004"): "Proof 1 + Proof 2", ("0003", "0004"): "Statement"})
        self.assertEqual(len(diagram["nodes"]), 4)

    def test_secondary_and_repeatable_selection(self):
        out = statement_vault.render(sample(), ["03E10"], secondary=True)
        self.assertIn(b'"included"', out["Generated/MM-0002.md"])
        self.assertIn(b'"boundary"', out["Generated/MM-0001.md"])
        self.assertEqual(out, statement_vault.render(sample(), ["03E10"], True))
        self.assertEqual(out["Generated/MM-0003.md"], statement_vault.render(sample())["Generated/MM-0003.md"])
        self.assertIn("Generated/MM-0005.md", statement_vault.render(sample(), ["03E04", "03E10"]))

    def test_invalid_graph_or_selection(self):
        for change in [lambda g: g["edges"].append(g["edges"][0]),
                       lambda g: g["edges"][0][2].append("P3"),
                       lambda g: g["edges"][0][2].append("P1"),
                       lambda g: g["edges"][0][2].append("Q"),
                       lambda g: g["order"].reverse(),
                       lambda g: g["nodes"]["0001"].update(tag="../x"),
                       lambda g: g["nodes"]["0002"].update(page=2),
                       lambda g: g.update(format=2)]:
            g = sample()
            change(g)
            with self.assertRaises(ValueError):
                statement_vault.render(g)
        with self.assertRaises(ValueError):
            statement_vault.render(sample(), ["unknown"])
        with self.assertRaises(ValueError):
            statement_vault.render(sample(), ["03E10"], canvases=["0002"])


class Installation(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name).resolve()
        self.vault = self.folder / "Vault"
        self.graph = self.folder / "graph.json"
        self.g = sample()
        self.card = self.vault / "Generated/MM-0002.md"
        self.marker = self.vault / vault_sync.MANIFEST

    def run_cli(self, *flags):
        self.graph.write_text(json.dumps(self.g), encoding="utf-8")
        with redirect_stdout(StringIO()) as stdout:
            statement_vault.main([str(self.graph), str(self.vault), *flags])
        return stdout.getvalue()

    def test_upgrade_to_format_two_preserves_notes_and_respects_local_edits(self):
        self.run_cli("--canvas", "0003")
        personal = self.vault / "Annotation.md"
        personal.write_bytes(b"Private notes")
        self.g = grouped()
        self.assertIn("update Generated/MM-0003.md", self.run_cli("--canvas", "0003", "--offline", "--dry-run"))
        self.assertNotIn(b"proof_routes", self.card.read_bytes())
        self.run_cli("--canvas", "0003", "--offline")
        self.assertIn(b"proof_routes: 1", self.card.read_bytes())
        self.assertNotIn(b"/explore/", self.card.read_bytes())
        self.assertEqual(personal.read_bytes(), b"Private notes")
        self.assertIn("Files to change 0", self.run_cli("--canvas", "0003", "--offline"))
        self.card.write_bytes(b"Edited card")
        with self.assertRaisesRegex(ValueError, "No changes made"):
            vault_sync.refresh(self.vault, statement_vault.render(self.g), self.g["commit"])
        self.assertEqual(self.card.read_bytes(), b"Edited card")

    def test_dry_run_repeat_and_update(self):
        self.assertIn("add Generated/MM-0002", self.run_cli("--dry-run"))
        self.assertFalse(self.vault.exists())
        self.run_cli("--canvas", "0002")
        personal = self.vault / "Personal"
        personal.mkdir()
        (personal / "Note.md").write_bytes(b"My notes")
        (self.vault / ".obsidian").mkdir()
        (self.vault / ".obsidian/graph.json").write_bytes(b"{}")
        self.assertIn("Files to change 0", self.run_cli("--canvas", "0002"))
        before = self.marker.read_bytes()
        preview = self.run_cli("--msc", "03E10", "--dry-run")
        self.assertIn("retire Maps/MM-0002.canvas", preview)
        self.assertEqual(before, self.marker.read_bytes())
        self.run_cli("--msc", "03E10")
        self.assertFalse((self.vault / "Maps/MM-0002.canvas").exists())
        self.assertFalse((self.vault / "Generated/MM-0005.md").exists())
        self.assertEqual((personal / "Note.md").read_bytes(), b"My notes")
        self.assertEqual((self.vault / ".obsidian/graph.json").read_bytes(), b"{}")

    def test_edited_missing_or_new_conflicting_file(self):
        self.run_cli("--msc", "03E10")
        before = self.marker.read_bytes()
        original = self.card.read_bytes()
        for content in [b"My annotation", None, original]:
            if content is None:
                self.card.unlink()
            else:
                self.card.write_bytes(content)
            if content == original:
                (self.vault / "Generated/MM-0005.md").write_bytes(b"My own card")
            with self.assertRaisesRegex(ValueError, "No changes made"):
                vault_sync.refresh(self.vault, statement_vault.render(self.g), self.g["commit"])
            self.assertEqual(before, self.marker.read_bytes())
            self.assertFalse((self.vault / "Generated/MM-0001.md").exists())

    def test_unmanaged_directory_lock_and_manifest(self):
        self.vault.mkdir()
        own = self.vault / "Old.md"
        own.write_bytes(b"Private")
        with self.assertRaisesRegex(ValueError, "Unmanaged"):
            vault_sync.refresh(self.vault, {}, "")
        own.unlink()
        self.run_cli()
        lock = self.vault / vault_sync.LOCK
        lock.mkdir()
        with self.assertRaisesRegex(ValueError, "interrupted"):
            vault_sync.refresh(self.vault, {}, "")
        lock.rmdir()
        record = json.loads(self.marker.read_bytes())
        record["files"]["../outside.md"] = "0" * 64
        self.marker.write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unexpected managed path"):
            vault_sync.refresh(self.vault, {}, "")

    def test_symlink_escapes(self):
        outside = self.folder / "Outside"
        outside.mkdir()
        try:
            self.vault.symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("No local symlink support")
        with self.assertRaisesRegex(ValueError, "link"):
            vault_sync.refresh(self.vault, {}, "")
        self.vault.unlink()
        self.run_cli()
        (self.vault / "Maps").symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "link"):
            vault_sync.refresh(self.vault, {}, "")
        (self.vault / "Maps").unlink()
        self.card.unlink()
        self.card.symlink_to(outside / "missing")
        with self.assertRaisesRegex(ValueError, "link"):
            vault_sync.refresh(self.vault, {}, "")
        self.assertFalse(list(outside.iterdir()))

    def test_failed_rename_rolls_back(self):
        self.run_cli()
        snapshot = {p: p.read_bytes() for p in self.vault.rglob("*") if p.is_file()}
        replace = os.replace

        def fail_once(src, dest):
            if dest == self.marker and "new" in src.parts:
                raise OSError("full")
            replace(src, dest)

        with patch.object(vault_sync.os, "replace", fail_once), self.assertRaisesRegex(OSError, "full"):
            vault_sync.refresh(self.vault, statement_vault.render(self.g, ["03E10"]), self.g["commit"])
        self.assertEqual(snapshot, {p: p.read_bytes() for p in self.vault.rglob("*") if p.is_file()})
        self.assertFalse((self.vault / vault_sync.LOCK).exists())

    def test_page_vault_refresh(self):
        def build(data):
            with TemporaryDirectory(dir=self.folder) as stage:
                sub = Path(stage) / "ModernMath"
                sub.mkdir()
                (sub / "Ordinals.md").write_bytes(data)
                vault_sync.install_pages(self.folder, Path(stage), ["ModernMath"])

        build(b"first")
        build(b"new")
        page = self.folder / "ModernMath/Ordinals.md"
        self.assertEqual(page.read_bytes(), b"new")
        note = page.parent / "My file.md"
        note.write_bytes(b"private")
        with self.assertRaisesRegex(ValueError, "modified vault"):
            build(b"later")
        self.assertEqual(note.read_bytes(), b"private")
        self.assertEqual(page.read_bytes(), b"new")
        (self.folder / ".ModernMath.generated").unlink()
        with self.assertRaisesRegex(ValueError, "Unmanaged"):
            build(b"later")

    def test_page_vault_roles_and_link_check(self):
        mm = SimpleNamespace(src=dict(deps={"target": {"statement": ["input"], "proof": []}}, proved_in={}),
                             stmt={"input": {}}, proofs_by_target={"target": [{"uses": ["input"]}]},
                             users={}, order_labels=list, formal=SimpleNamespace(links={}), flags={})
        v = SimpleNamespace(mm=mm, anchor_link=lambda u, *args: "[[" + u + "]]", dir=self.folder,
                            notes=[], name="Vault", figures=[], build=lambda: v)
        links = make_vaults.Vault.statement_links(v, {"label": "target"}, None)
        self.assertIn("Uses in statement and proof 1", links)
        self.assertEqual(links.count("[[input]]"), 1)
        (self.folder / "Test.md").write_text(links, encoding="utf-8")
        with patch.object(make_vaults, "Vault", return_value=v), redirect_stdout(StringIO()):
            with self.assertRaisesRegex(ValueError, "unresolved vault links"):
                make_vaults.build_checked(mm, self.folder, SimpleNamespace(split="none"))
        (self.folder / "input.md").write_bytes(b"Input")
        self.assertFalse(make_vaults.check(v))


if __name__ == "__main__":
    unittest.main()
