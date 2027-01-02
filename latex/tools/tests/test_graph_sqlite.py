"""SQLite export tests. Run with python3 -m unittest discover -s latex/tools/tests -p test_graph_sqlite.py."""

import sqlite3
import sys
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from graph_sqlite import write_db  # noqa: E402


def graph():
    def node(tag, page, proofs):
        return dict(tag=tag, page=page, proofCount=proofs, label="thm:" + tag,
                    href="/latex/tag/" + tag + ".html", num="", kind="theorem",
                    name="A theorem", titleGiven=True)

    return dict(format=2, externalResults=[], formalLinks=[], commit="a" * 40, scope="pilot", credit="ModernMath", licence="CC BY 4.0",
                pages=[dict(stem="a", code="03E10.1", tag="page-a", title="Ordinals", url="/ordinals/",
                            source="a.tex", msc="03E10", secondary=["06A05", "03E50"])],
                nodes={"A001": node("A001", -1, None), "A002": node("A002", 0, 2)},
                proofs=[dict(target="A002", index=i, page=0, line=10 * i, route=1, title=f"Part {i}") for i in (1, 2)],
                order=["A001", "A002"], edges=[["A001", "A002", ["S", "P1", "P2"]]])


class SQLiteExport(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "export" / "graph.sqlite"
        write_db(graph(), self.path)

    def test_uses_retain_proof_identity(self):
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute("SELECT scope FROM build").fetchone(), ("pilot",))
            self.assertEqual(db.execute("SELECT code FROM secondary_msc ORDER BY position").fetchall(),
                             [("06A05",), ("03E50",)])
            self.assertEqual(db.execute("SELECT tag, page, reading_position FROM item ORDER BY reading_position").fetchall(),
                             [("A001", None, 1), ("A002", "a", 2)])
            self.assertEqual(db.execute("SELECT * FROM dependency").fetchall(), [("A001", "A002", 1, 1)])
            self.assertEqual(db.execute("""
                SELECT role, line FROM edge LEFT JOIN proof
                ON consumer = target AND edge.proof_index = proof.proof_index
                ORDER BY edge.proof_index
            """).fetchall(), [("statement", None), ("proof", 10), ("proof", 20)])
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))

    def test_missing_proof_cannot_replace_database(self):
        before = self.path.read_bytes()
        g = graph()
        g["edges"][0][2].append("P3")
        with self.assertRaises(sqlite3.IntegrityError):
            write_db(g, self.path)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_reject_inconsistent_graph(self):
        for change in ({"order": ["A001", "A001"]}, {"edges": [["A001", "A002", ["P0"]]]},
                       {"proofs": [], "edges": []}, {"edges": [["A001", "A002", []]]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                write_db({**graph(), **change}, self.path)

    def test_replace_pilot_with_complete_graph(self):
        g = graph()
        g["scope"] = "complete"
        g["nodes"]["A001"].update(page=0, proofCount=0)
        write_db(g, self.path)
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute("SELECT scope FROM build").fetchone(), ("complete",))
            self.assertEqual(db.execute("SELECT count(*) FROM item WHERE boundary").fetchone(), (0,))
