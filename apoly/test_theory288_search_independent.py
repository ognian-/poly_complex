"""Independent ideal-span reconstruction of small dual-path presentations.

This does not use the author's normalizer, product, parent monomial checker,
or block-matrix oracle to compute its expected quotient dimensions.
"""
from fractions import Fraction
import unittest

from theory288_search import check_dual_path_defect


def raw_words(vertices, arrows, max_length):
    words = [(v, v, ()) for v in vertices]
    current = list(words)
    for _ in range(max_length):
        new = []
        for source, target, word in current:
            for name, (start, end) in arrows.items():
                if start == target:
                    new.append((source, end, word + (name,)))
        words.extend(new)
        current = new
    return words


def exact_rank(rows, columns):
    pivots = {}
    for row in rows:
        row = {i: Fraction(a) for i, a in row.items() if a}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                coefficient = row[pivot]
                pivots[pivot] = {i: a / coefficient for i, a in row.items()}
                break
            coefficient = row[pivot]
            for i, a in pivots[pivot].items():
                row[i] = row.get(i, 0) - coefficient * a
                if not row[i]:
                    del row[i]
    assert all(0 <= i < columns for i in pivots)
    return len(pivots)


def ideal_span_dimension(vertices, base, forbidden=(), length=5):
    loops = {v: "eps" + v for v in vertices}
    arrows = {**base, **{loops[v]: (v, v) for v in vertices}}
    words = raw_words(vertices, arrows, length)
    index = {path: i for i, path in enumerate(words)}
    relations = []
    for path, column in index.items():
        source, target, word = path
        for pos in range(len(word)):
            if pos + 1 < len(word):
                # Genuine raw square relation, with arbitrary contexts.
                if word[pos] == word[pos + 1] and word[pos] in loops.values():
                    relations.append({column: 1})
                # Genuine nonmonomial transport generator in contexts.
                arrow = word[pos]
                if arrow in base and word[pos + 1] == loops[base[arrow][1]]:
                    other = word[:pos] + (loops[base[arrow][0]], arrow) + word[pos + 2:]
                    relations.append({column: 1, index[(source, target, other)]: -1})
            for killed in forbidden:
                if word[pos:pos + len(killed)] == killed:
                    relations.append({column: 1})
    return len(words) - exact_rank(relations, len(words)), len(words), len(relations)


def request(vertices, base, forbidden=()):
    return {"kind": "polynomial", "coefficient": "Q", "cutoff": 0,
            "degree_bound": 0, "side": "left", "projectives": list(vertices),
            "observer": "regular", "terms": [], "receiver": {
                "presentation": "central-dual-number", "base_quiver": {
                    "vertices": list(vertices), "arrows": [
                        {"id": a, "source": s, "target": t, "weight": 0}
                        for a, (s, t) in base.items()],
                    "relations": [{"source": base[word[0]][0],
                                   "target": base[word[-1]][1], "arrows": list(word)}
                                  for word in forbidden]},
                "epsilon_loops": [{"id": "eps" + v, "vertex": v} for v in vertices]}}


class IndependentDualPathReview(unittest.TestCase):
    def test_actual_relation_ideal_two_vertices(self):
        vertices, base = ("S", "T"), {"a": ("S", "T")}
        dimension, raw_dimension, rows = ideal_span_dimension(vertices, base)
        self.assertEqual(dimension, 6)
        self.assertGreater(raw_dimension, dimension)
        self.assertGreater(rows, 0)
        result = check_dual_path_defect(request(vertices, base))
        self.assertEqual(result["full_algebra_dimension"], dimension)

    def test_transported_monomial_in_full_relation_span(self):
        vertices, base = ("S", "M", "T"), {"a": ("S", "M"), "b": ("M", "T")}
        dimension, _, _ = ideal_span_dimension(vertices, base, (("a", "b"),))
        self.assertEqual(dimension, 10)
        payload = request(vertices, base, (("a", "b"),))
        payload["terms"] = [{"source": "S", "target": "T",
                             "arrows": ["a", "epsM", "b"], "coefficient": [1, 1]}]
        result = check_dual_path_defect(payload)
        self.assertEqual(result["full_algebra_dimension"], dimension)
        self.assertTrue(result["normal_form_zero"])
        self.assertEqual(result["status"], "exact-zero-with-bound-and-coverage")

    def test_actual_relation_ideal_stable_across_raw_bounds(self):
        vertices, base = ("S", "M", "T"), {"a": ("S", "M"), "b": ("M", "T")}
        for length in (3, 4, 5, 6):
            self.assertEqual(ideal_span_dimension(vertices, base, length=length)[0], 12)

    def test_disconnected_idempotents_are_not_conflated(self):
        payload = request(("S", "T"), {})
        payload["projectives"] = ["S"]
        payload["terms"] = [{"source": "T", "target": "T", "arrows": ["epsT"],
                             "coefficient": [1, 1]}]
        result = check_dual_path_defect(payload)
        self.assertFalse(result["normal_form_zero"])
        self.assertEqual(result["sparse_operator"], [])
        self.assertEqual(result["status"], "partial-receiver")
        self.assertFalse(result["coverage_sufficient"])

    def test_zero_opposite_order_cannot_validate_wrong_variance(self):
        payload = request(("S", "T"), {})
        payload.pop("terms")
        payload.update(kind="right-law", side="right", order="same",
                       a={"source": "S", "target": "S", "arrows": ["epsS"]},
                       b={"source": "T", "target": "T", "arrows": ["epsT"]})
        result = check_dual_path_defect(payload)
        self.assertEqual(result["sparse_operator"], [])
        self.assertEqual(result["status"], "rejected-orientation")


if __name__ == "__main__":
    unittest.main()
