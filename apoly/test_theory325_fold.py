"""Exact and hostile companions for the actual relative AW algebra."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import unittest

import theory325_fold as f


class RelativeAW325(unittest.TestCase):
    def test_actual_AW_product_and_boundary_orientation(self):
        self.assertEqual(f.mul_cell(("a0", 2), ("g", -5)), {("b", -3): -1})
        self.assertEqual(f.mul_cell(("g", 7), ("ai", -9)), {("b", -2): 1})
        self.assertEqual(f.mul_cell(("c0", 0), ("f0", 0)), {("c0", 0): 1})
        self.assertEqual(f.mul_cell(("f0", 0), ("c0", 0)), {})
        self.assertEqual(f.mul_cell(("ci", 0), ("f0", 0)), {})
        self.assertEqual(f.aw_checks(2)["finite_inclusion_pairs"], 16)

    def test_unbounded_exponents_not_cropped(self):
        self.assertEqual(f.mul_cell(("f0", 10000), ("g", -20001)), {("g", -10001): 1})
        word = (("g", 10000), ("ai", -10001), ("fi", -3))
        self.assertFalse(f.extend(f.bar_d(word), f.bar_d))
        q = Q(7, 11)
        self.assertEqual(f.extend(f.bar_projection(word, q), lambda w: f.bar_d(w, finite=True)),
                         f.extend(f.bar_d(word), lambda w: f.bar_projection(w, q)))

    def test_finite_noncommutative_DGA_and_weight_pair(self):
        self.assertEqual(f.fmul_cell("e", "c0"), {})
        self.assertEqual(f.fmul_cell("c0", "e"), {"c0": 1})
        self.assertEqual(f.fd_cell("e"), {"c0": 1, "ci": 1})
        self.assertEqual(f.FWEIGHT, {"e": 0, "c0": -1, "ci": -1, "v": 0})
        for a, b, c in product(f.FDEG, repeat=3):
            self.assertEqual(f.multiply(f.fmul_cell(a,b), {c: Q(1)}, True),
                             f.multiply({a: Q(1)}, f.fmul_cell(b,c), True))

    def test_no_strict_projection_even_endpoint_gauges(self):
        a, v, z = ("f0",0), ("b",-1), ("fi",0)
        for q in (Q(-64), Q(0), Q(1,2), Q(1), Q(64)):
            pa, pv, pz = (f.p_cell(c,q) for c in (a,v,z))
            lhs1 = f.extend(f.mul_cell(a,v), lambda c: f.p_cell(c,q))
            lhs2 = f.extend(f.mul_cell(v,z), lambda c: f.p_cell(c,q))
            self.assertFalse(lhs1 == f.multiply(pa,pv,True) and lhs2 == f.multiply(pv,pz,True))

    def test_bar_all_arity_formula_bounded_companions(self):
        checks = f.coherence_checks(5, (Q(-2,3), Q(2,5), Q(7,8)))
        self.assertEqual(checks["checked_words"], 712)
        self.assertEqual(checks["exhaustive_through_arity"], 3)

    def test_genuinely_nonzero_higher_projection(self):
        word = (("g",0),("f0",0))
        self.assertEqual(f.corestriction(f.bar_projection(word,Q(1,2))), {"e": Q(-1,4)})
        # b1=-sds^-1 requires Kbar_1=-s T s^-1 for the old chain homotopy T.
        self.assertEqual(f.corestriction(f.gauge_homotopy((("g",0),),Q(0),Q(1))), {"e": 1})

    def test_higher_gauge_simplex_faces_and_normalization(self):
        gauges = (Q(0),Q(1,3),Q(2,3),Q(1))
        words = ((("g",0),)*n for n in range(1,6))
        for word in words:
            out = f.gauge_simplex(word,gauges)
            lhs = f.add(f.extend(out,lambda w:f.bar_d(w,finite=True)),
                        f.extend(f.bar_d(word),lambda w:f.gauge_simplex(w,gauges)))
            rhs = f.add(*(f.scale(f.gauge_simplex(word,gauges[:j]+gauges[j+1:]),f.koszul(j))
                          for j in range(len(gauges))))
            self.assertEqual(lhs,rhs)
            self.assertFalse(f.gauge_simplex(word,(Q(0),Q(1,2),Q(1,2),Q(1))))
            for c in out.values():
                self.assertIs(type(c),Q)

    def test_nonzero_relative_log_pairing_and_limited_extension(self):
        self.assertEqual(f.log_action_cell(("g",0)),{("b",-1):1})
        for q in (Q(-64),Q(0),Q(1,2),Q(1),Q(64)):
            self.assertGreater(f.log_pairing_checks(4,q)["kernel_cells_checked"],20)
        self.assertEqual(f.extend(f.fmul_cell("e","c0"),f.finite_log_action),{})
        self.assertEqual(f.multiply({"e":Q(1)},f.finite_log_action("c0"),True),{"v":1})
        for cell in (("f0",0),("fi",0),("c0",0),("ci",0)):
            with self.assertRaises(ValueError):
                f.log_action_cell(cell)

    def test_strict_input_guards(self):
        bad = (("coefficient","Q"),("product","commutative"),
               ("comparison","strict-P"),("retain_diagonal_pair",False),
               ("retain_diagonal_pair",1),("periods",["1","1"]),
               ("filtration","unshifted-W"),("window",True),("window",0),
               ("window",5),("arity",True),("arity",6),
               ("gauges",[[0,1],[2,4],[1,1]]),
               ("gauges",[[0,1],[True,2],[1,1]]),
               ("gauges",[[0,1],[1,65],[1,1]]),
               ("gauges",[[0,1],[1,0],[1,1]]))
        for key,value in bad:
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                f.receive_packet({**f.fixture(),key:value})
        for packet in (None,[],{}, {**f.fixture(),"promote":True}):
            with self.assertRaises(ValueError):
                f.receive_packet(packet)

    def test_service_receipt_no_alias_no_promotion(self):
        packet=f.fixture(); original=deepcopy(packet)
        out=f.receive_packet(packet)
        self.assertEqual(packet,original)
        out["input"]["gauges"][1][0]=7
        self.assertEqual(packet,original)
        self.assertTrue(out["strict_I"])
        for name in ("strict_P","commutative_DGA","diagonal_pair_removed",
                     "old_real_carrier_algebraized","native_categorical_arrow",
                     "full_E_infinity_comparison"):
            self.assertIs(out[name],False)
        self.assertEqual(out["automatic_promotions"],0)


if __name__ == "__main__":
    unittest.main()
