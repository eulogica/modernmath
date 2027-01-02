"""External evidence must agree in graph exports and proof trees."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import knowledge_graph


class ResultCitations(unittest.TestCase):
    def test_proof_tree_and_export_agree(self):
        statement = r"""\origin{\cite[Theorem~1]{Origin}}
        See \cite[Theorem~2]{Prose}.
        \source{\cite[Theorem~3]{A,B}; \cite[Theorem]{Bare};
                cf. \cite[Theorem~4]{Pointer}; \cite[Lemma~1.2]{Good}}"""
        proof = r"""\source{see also \cite[Claim~2]{Other}; \cite[Theorem~A]{Book}}"""
        expected = [("Good", "Lemma 1.2"), ("Book", "Theorem A")]
        self.assertEqual(list(knowledge_graph.external_results(statement + proof)), expected)

        with tempfile.TemporaryDirectory() as tmp, patch.object(sys, "argv", ["postprocess.py", tmp]):
            import postprocess
            entries = Path(tmp) / "entries"
            entries.mkdir()
            (entries / "test.tex").write_text(
                r"\begin{theorem}\label{thm:test}" + statement + r"\end{theorem}"
                r"\begin{proof}" + proof + r"\end{proof}", encoding="utf-8")
            with patch.object(postprocess, "ROOT", Path(tmp)), patch.object(
                    postprocess.layout, "stems", return_value=["test"]):
                self.assertEqual(postprocess.source_dependencies()["thm:test"]["cites"], expected)

    def test_pointers_stop_at_a_new_item_or_sentence(self):
        text = r"""\source{Cf.~\cite[Fact~4]{A}. \cite[proof of Proposition~IV]{B};
                  see~also \cite[Lemma~1]{C}; \cite[Theorem, p.~205]{D};
                  \cite{E}; \cite[Theorem~2]{}; \cite[Section~3]{F}}"""
        self.assertEqual(list(knowledge_graph.external_results(text)),
                         [("B", "proof of Proposition IV"), ("D", "Theorem, p. 205")])
