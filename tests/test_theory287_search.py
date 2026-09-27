import copy
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("theory287_search", ROOT / "apoly/theory287_search.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
DESIGN = json.loads((ROOT / "theory287-search-design.json").read_text())


def job(number, arm="guarded-projectives"):
    return m._request(DESIGN, DESIGN["jobs"][number - 1], arm)


def term(source, target, arrows, coefficient=1):
    return {"source": source, "target": target, "arrows": arrows, "coefficient": [coefficient, 1]}


class PathReceiverTests(unittest.TestCase):
    def test_full_and_corner_hilbert_counts(self):
        vertices, arrows, relations = m._quiver(DESIGN["quiver"])
        for cutoff in range(7):
            basis, _ = m._basis(vertices, arrows, relations, cutoff)
            self.assertEqual(len(basis), 3 * (2 ** (cutoff + 1) - 1))
            self.assertEqual(sum(p[0] == p[1] == "Phi" for p in basis), 2 ** cutoff)

    def test_quotient_corner_is_square_zero(self):
        quiver = copy.deepcopy(DESIGN["quiver"])
        quiver["relations"] = [{"source": "E", "target": "E", "arrows": ["c", "v"]}]
        vertices, arrows, relations = m._quiver(quiver)
        for cutoff in range(7):
            basis, _ = m._basis(vertices, arrows, relations, cutoff)
            corner = [p for p in basis if p[0] == p[1] == "Phi"]
            self.assertEqual(len(corner), cutoff + 1)
            for p in corner:
                for q in corner:
                    if p[2] and q[2]:
                        self.assertIsNone(m._product(p, q, arrows, relations, 12))

    def test_zero_degree_keeps_arrow_and_distinct_idempotents(self):
        r = m.check_path_defect(job(2))
        self.assertEqual(r["dimension"], 3)
        self.assertEqual(r["witness"]["input_path"], {"source": "E", "target": "E", "arrows": []})
        self.assertEqual(r["witness"]["output_path"]["arrows"], ["c"])
        self.assertEqual(r["status"], "nonzero-witness")

    def test_idempotents_orthogonal_and_sum_identity(self):
        matrices = []
        for vertex in ("E", "Phi"):
            p = job(1)
            p["cutoff"] = 2
            p["terms"] = [term(vertex, vertex, [])]
            r = m.check_path_defect(p)
            matrices.append({(i, j): Fraction(*c) for i, j, c in r["sparse_operator"]})
        e, f = matrices
        self.assertEqual(m._compose(e, f)[0], {})
        self.assertEqual(m._compose(f, e)[0], {})
        self.assertEqual(m._compose(e, e)[0], e)
        self.assertEqual(m._compose(f, f)[0], f)
        total = dict(e)
        total.update(f)
        self.assertEqual(total, {(i, i): 1 for i in range(r["dimension"])})

    def test_every_surviving_path_detected_on_correct_idempotent(self):
        vertices, arrows, relations = m._quiver(DESIGN["quiver"])
        for cutoff in range(4):
            basis, _ = m._basis(vertices, arrows, relations, cutoff)
            for path in basis:
                for side in ("left", "right"):
                    p = job(2)
                    p.update(side=side, cutoff=cutoff, degree_bound=m._weight(path, arrows),
                             terms=[term(path[0], path[1], list(path[2]))])
                    r = m.check_path_defect(p)
                    self.assertEqual(r["status"], "nonzero-witness")
                    matrix = {(i, j): Fraction(*c) for i, j, c in r["sparse_operator"]}
                    idempotent = {"source": path[0 if side == "left" else 1],
                                  "target": path[0 if side == "left" else 1], "arrows": []}
                    j = r["basis"].index(idempotent)
                    i = r["basis"].index(m._encoded_path(path))
                    self.assertEqual(matrix[i, j], 1)

    def test_monomial_ideal_and_receiver_difference(self):
        self.assertEqual(m.check_path_defect(job(6))["status"], "exact-zero-with-bound-and-coverage")
        self.assertEqual(m.check_path_defect(job(7))["status"], "nonzero-witness")

    def test_actual_missing_projective_with_relation(self):
        p = job(3, "single-E-projective")
        p["quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["c", "v"]}]
        r = m.check_path_defect(p)
        self.assertEqual(r["status"], "partial-receiver")
        self.assertFalse(r["coverage_sufficient"])
        self.assertIsNone(r["witness"])
        p["projectives"] = ["E", "Phi"]
        self.assertEqual(m.check_path_defect(p)["status"], "nonzero-witness")

    def test_coverage_is_sufficient_not_necessary(self):
        # c embeds the otherwise omitted source into P_E in this free receiver.
        r = m.check_path_defect(job(3, "single-E-projective"))
        self.assertFalse(r["coverage_sufficient"])
        self.assertEqual(r["status"], "nonzero-witness")
        self.assertEqual(r["witness"]["input_path"]["arrows"], ["c"])

    def test_right_order_rejected_even_when_low_cutoff_hides_it(self):
        p = job(8, "wrong-variance")
        r = m.check_path_defect(p)
        self.assertEqual(r["status"], "rejected-orientation")
        self.assertIsNotNone(r["witness"])
        p["cutoff"] = 0
        r = m.check_path_defect(p)
        self.assertEqual(r["status"], "rejected-orientation")
        self.assertIsNone(r["witness"])
        p.update(cutoff=1, order="opposite")
        self.assertEqual(m.check_path_defect(p)["status"], "exact-zero-with-bound-and-coverage")

    def test_low_cutoff_preserves_debt(self):
        r = m.check_path_defect(job(10, "cutoff-zero"))
        self.assertEqual(r["status"], "partial-receiver")
        self.assertEqual(m.check_path_defect(job(10))["status"], "nonzero-witness")

    def test_three_vertex_independent_explicit_matrix(self):
        p = job(2)
        p["quiver"] = {"vertices": ["A", "B", "C"], "arrows": [
            {"id": "a", "source": "A", "target": "B", "weight": 0},
            {"id": "b", "source": "B", "target": "C", "weight": 1},
            {"id": "d", "source": "A", "target": "C", "weight": 1}],
            "relations": [{"source": "A", "target": "C", "arrows": ["a", "b"]}]}
        p.update(cutoff=1, degree_bound=1, projectives=["A", "B", "C"], terms=[term("B", "C", ["b"])])
        r = m.check_path_defect(p)
        expected_basis = {("A", "A", ()), ("B", "B", ()), ("C", "C", ()),
                          ("A", "B", ("a",)), ("B", "C", ("b",)), ("A", "C", ("d",))}
        actual_basis = {(x["source"], x["target"], tuple(x["arrows"])) for x in r["basis"]}
        self.assertEqual(actual_basis, expected_basis)
        self.assertEqual(r["dimension"], 6)
        paths = r["basis"]
        i = paths.index({"source": "B", "target": "C", "arrows": ["b"]})
        j = paths.index({"source": "B", "target": "B", "arrows": []})
        self.assertEqual(r["sparse_operator"], [[i, j, [1, 1]]])

    def test_all_products_left_right_and_cross_commute(self):
        vertices, arrows, relations = m._quiver(DESIGN["quiver"])
        basis, _ = m._basis(vertices, arrows, relations, 2)
        small, _ = m._basis(vertices, arrows, relations, 1)
        for a in small:
            for b in small:
                ab = m._product(a, b, arrows, relations, 2)
                op = {ab: Fraction(1)} if ab is not None else {}
                for side in ("left", "right"):
                    ma, _ = m._matrix({a: Fraction(1)}, basis, arrows, relations, 2, side)
                    mb, _ = m._matrix({b: Fraction(1)}, basis, arrows, relations, 2, side)
                    mab, _ = m._matrix(op, basis, arrows, relations, 2, side)
                    actual = m._compose(ma, mb)[0] if side == "left" else m._compose(mb, ma)[0]
                    self.assertEqual(mab, actual)
                la, _ = m._matrix({a: Fraction(1)}, basis, arrows, relations, 2, "left")
                rb, _ = m._matrix({b: Fraction(1)}, basis, arrows, relations, 2, "right")
                self.assertEqual(m._compose(la, rb)[0], m._compose(rb, la)[0])

    def test_quotient_projection_intertwines(self):
        vertices, arrows, relations = m._quiver(DESIGN["quiver"])
        low, _ = m._basis(vertices, arrows, relations, 1)
        high, _ = m._basis(vertices, arrows, relations, 3)
        projection = {(low.index(p), j): Fraction(1) for j, p in enumerate(high) if p in low}
        for p in high:
            for side in ("left", "right"):
                hi = m._matrix({p: Fraction(1)}, high, arrows, relations, 3, side)[0]
                lo = m._matrix({p: Fraction(1)}, low, arrows, relations, 1, side)[0]
                self.assertEqual(m._compose(projection, hi)[0], m._compose(lo, projection)[0])

    def test_literal_guards(self):
        values = []
        for key, value in [("coefficient", "C"), ("cutoff", True), ("degree_bound", False),
                           ("cutoff", 7), ("projectives", []), ("side", "op")]:
            p = job(2); p[key] = value; values.append(p)
        p = job(2); p["unknown"] = 1; values.append(p)
        p = job(2); p["terms"][0]["coefficient"] = [True, 1]; values.append(p)
        p = job(2); p["terms"][0]["coefficient"] = [1, 0]; values.append(p)
        p = job(2); p["terms"][0]["target"] = "E"; values.append(p)
        p = job(2); p["quiver"]["arrows"][0]["weight"] = -1; values.append(p)
        p = job(2); p["quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": []}]; values.append(p)
        values.append(job(9))
        values.append(job(2, "erase-vertices"))
        p = job(2); p["terms"] *= 33; values.append(p)
        for p in values:
            with self.subTest(p=p), self.assertRaises(ValueError):
                m.check_path_defect(p)

    def test_cancelled_zero_and_relation_killed_terms_still_bound_checked(self):
        p = job(10)
        p["degree_bound"] = 0
        for mode in ("zero", "cancel", "killed"):
            q = copy.deepcopy(p)
            if mode == "zero":
                q["terms"][0]["coefficient"] = [0, 1]
            elif mode == "cancel":
                q["terms"].append(term("E", "E", ["n", "n", "n"], -1))
            else:
                q["quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["n"]}]
            with self.subTest(mode=mode), self.assertRaises(ValueError):
                m.check_path_defect(q)

    def test_dimension_budget_is_enforced(self):
        p = job(2)
        p["quiver"] = {"vertices": ["E"], "arrows": [
            {"id": a, "source": "E", "target": "E", "weight": 1} for a in ("a", "b", "d")], "relations": []}
        p.update(cutoff=6, degree_bound=0, projectives=["E"], terms=[])
        with self.assertRaisesRegex(ValueError, "dimension"):
            m.check_path_defect(p)

    def test_workload_calls_and_feedback_retention(self):
        r = m.run_workload(DESIGN)
        self.assertEqual(r["checker_calls"], 53)
        self.assertEqual(len(r["arms"]), 5)
        self.assertEqual(len(r["feedback"]), 3)
        self.assertTrue(all(a["checker_calls"] == 10 for a in r["arms"]))
        self.assertFalse(r["independent_holdout"])
        self.assertFalse(r["default_ranker_changed"])


if __name__ == "__main__":
    unittest.main()
