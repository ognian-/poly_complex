"""Post-freeze audit with an independent direct-column tensor construction."""
from fractions import Fraction
import importlib.util
from itertools import product
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("regular_receiver", ROOT / "apoly/theory286_search.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class IndependentTensorAudit(unittest.TestCase):
    def test_all_small_tensor_columns(self):
        for a, b in product(range(3), repeat=2):
            for left in m.words(a):
                for right in m.words(b):
                    p = {"kind":"tensor-polynomial", "coefficient":"Q", "degree_bound":[a,b], "cutoffs":[a,b], "terms":[{"left":list(left), "right":list(right), "coefficient":[2,3]}]}
                    r = m.check_regular_defect(p)
                    basis = [(tuple(x),tuple(y)) for x,y in r["basis"]]
                    expected = []
                    for j, (u,v) in enumerate(basis):
                        image = (left+u,right+v)
                        if sum(image[0]) <= a and sum(image[1]) <= b:
                            expected.append([basis.index(image),j,[2,3]])
                    self.assertEqual(sorted(expected), r["sparse_operator"])

    def test_all_small_tensor_right_laws(self):
        for a0,a1,b0,b1 in product([(),(1,)], repeat=4):
            p = {"kind":"tensor-right-law", "coefficient":"Q", "degree_bound":[sum(a0+b0),sum(a1+b1)], "cutoffs":[2,2], "a":[list(a0),list(a1)], "b":[list(b0),list(b1)], "order":"opposite"}
            self.assertEqual(m.check_regular_defect(p)["status"], "exact-zero-with-degree-bound")

    def test_tensor_size_and_shape_fail_closed(self):
        p = {"kind":"tensor-polynomial", "coefficient":"Q", "degree_bound":[0,0], "cutoffs":[6,6], "terms":[]}
        with self.assertRaises(ValueError):
            m.check_regular_defect(p)
        p["cutoffs"] = [1]
        with self.assertRaises(ValueError):
            m.check_regular_defect(p)

    def test_quotient_transition_intertwines(self):
        high = m.check_regular_defect({"kind":"polynomial", "coefficient":"Q", "degree_bound":[3], "cutoffs":[4], "terms":[{"word":[1],"coefficient":[1,2]},{"word":[2,1],"coefficient":[-2,3]}]})
        low = m.check_regular_defect({"kind":"polynomial", "coefficient":"Q", "degree_bound":[3], "cutoffs":[2], "terms":[{"word":[1],"coefficient":[1,2]},{"word":[2,1],"coefficient":[-2,3]}]})
        low_dim = low["dimension"]
        self.assertEqual([row for row in high["sparse_operator"] if row[0] < low_dim and row[1] < low_dim], low["sparse_operator"])
        self.assertFalse(any(i < low_dim <= j for i,j,_ in high["sparse_operator"]))


if __name__ == "__main__":
    unittest.main()
