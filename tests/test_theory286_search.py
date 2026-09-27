import copy
from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("theory286_search", ROOT / "apoly/theory286_search.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def polynomial(word, cutoff, bound=None):
    return {"kind": "polynomial", "coefficient": "Q", "degree_bound": [sum(word) if bound is None else bound], "cutoffs": [cutoff], "terms": [{"word": word, "coefficient": [1,1]}]}


class RegularReceiverTests(unittest.TestCase):
    def test_basis_dimension_and_words(self):
        for n in range(7):
            self.assertEqual(len(m.words(n)), 2**n)
            self.assertEqual(len(set(m.words(n))), 2**n)
            self.assertTrue(all(sum(w) <= n for w in m.words(n)))

    def test_low_cutoff_is_partial_not_zero(self):
        self.assertEqual(m.check_regular_defect(polynomial([4], 1))["status"], "partial-cutoff")
        r = m.check_regular_defect(polynomial([4], 4))
        self.assertEqual(r["status"], "nonzero-witness")
        self.assertEqual(r["witness"]["words"], [[4]])

    def test_every_basis_word_detected_at_unit(self):
        for n in range(6):
            for word in m.words(n):
                r = m.check_regular_defect(polynomial(list(word), n))
                self.assertEqual(r["witness"]["words"], [list(word)])

    def test_full_operators_multiply_with_orientation(self):
        for n in range(1, 5):
            basis = tuple((w,) for w in m.words(n))
            for a in m.words(min(n, 2)):
                for b in m.words(min(n, 2)):
                    ab = (a+b,)
                    for side in ("left", "right"):
                        ma, _ = m._matrix({(a,): Fraction(1)}, basis, (n,), side)
                        mb, _ = m._matrix({(b,): Fraction(1)}, basis, (n,), side)
                        expected, _ = m._matrix({ab: Fraction(1)}, basis, (n,), side)
                        actual, _ = m._compose(ma, mb) if side == "left" else m._compose(mb, ma)
                        self.assertEqual(expected, actual)

    def test_right_order_hostile(self):
        p = {"kind":"right-law", "coefficient":"Q", "degree_bound":[3], "cutoffs":[3], "a":[1], "b":[2], "order":"opposite"}
        self.assertEqual(m.check_regular_defect(p)["status"], "exact-zero-with-degree-bound")
        p["order"] = "same"
        r = m.check_regular_defect(p)
        self.assertEqual(r["status"], "rejected-orientation")
        self.assertIsNotNone(r["witness"])

    def test_harmonic_missing_middle_and_sign(self):
        p = {"kind":"harmonic-defect", "coefficient":"Q", "degree_bound":[1,1], "cutoffs":[1,1], "generator":2}
        r = m.check_regular_defect(p)
        self.assertEqual(r["witness"], {"words":[[1],[1]], "coefficient":[1,1], "on_unit":True})
        # x_n = -y_n: Delta(x2)-primitive(x2)=-x1 tensor x1.
        q = {"kind":"tensor-polynomial", "coefficient":"Q", "degree_bound":[1,1], "cutoffs":[1,1], "terms":[{"left":[1], "right":[1], "coefficient":[-1,1]}]}
        self.assertEqual(m.check_regular_defect(q)["witness"]["coefficient"], [-1,1])

    def test_tensor_rectangular_faithful(self):
        p = {"kind":"tensor-polynomial", "coefficient":"Q", "degree_bound":[4,1], "cutoffs":[1,1], "terms":[{"left":[4], "right":[1], "coefficient":[1,1]}]}
        self.assertEqual(m.check_regular_defect(p)["status"], "partial-cutoff")
        p["cutoffs"] = [4,1]
        self.assertEqual(m.check_regular_defect(p)["witness"]["words"], [[4],[1]])

    def test_word_reversal_changes_corner(self):
        # e-word reverse(y2) = -e1 e0, not an element ending in e1.
        word = (0,1)
        self.assertEqual(word[::-1], (1,0))
        self.assertNotEqual(word[::-1][-1], 1)

    def test_degree_and_literal_guards(self):
        valid = polynomial([2], 2)
        mutations = []
        for key, value in [("coefficient","C"),("cutoffs",[True]),("cutoffs",[7]),("degree_bound",[1]),("degree_bound",[False])]:
            p = copy.deepcopy(valid); p[key] = value; mutations.append(p)
        p = copy.deepcopy(valid); p["unexpected"] = 0; mutations.append(p)
        p = copy.deepcopy(valid); p["terms"][0]["word"] = [True]; mutations.append(p)
        p = copy.deepcopy(valid); p["terms"][0]["coefficient"] = [1,0]; mutations.append(p)
        p = copy.deepcopy(valid); p["terms"][0]["coefficient"] = [True,1]; mutations.append(p)
        p = copy.deepcopy(valid); p["terms"] *= 33; mutations.append(p)
        p = copy.deepcopy(valid); p["terms"][0]["coefficient"] = [1,1,1]; mutations.append(p)
        for p in mutations:
            with self.subTest(payload=p), self.assertRaises(ValueError):
                m.check_regular_defect(p)

    def test_cancellation_zero_certificate_needs_bound(self):
        p = polynomial([3], 1)
        p["terms"].append({"word":[3],"coefficient":[-1,1]})
        self.assertEqual(m.check_regular_defect(p)["status"], "partial-cutoff")
        p["cutoffs"] = [3]
        self.assertEqual(m.check_regular_defect(p)["status"], "exact-zero-with-degree-bound")


if __name__ == "__main__":
    unittest.main()
