"""Changed unary domain and full lower-moduli tests, exact rational native S,T."""
import sys
from pathlib import Path
import unittest
from fractions import Fraction as Q

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory315_hom as h
from theory313_hom import HomMap, hom_basis


class VaryingHomTests(unittest.TestCase):
    def test_all_unary_coordinates_and_complete_recovery(self):
        hc = h.old.contraction()
        d = h.native_pair()
        count = 0
        for native in hom_basis(hc, 1, 0):
            theta = hc.project(native)
            f = h.linear_component(theta)
            self.assertTrue(h.check_linear(f))
            self.assertEqual(h.linear_component(hc.project(f), h.old.native_h(f)), f)
            count += 1
        self.assertEqual(count, 51)
        for lam in hom_basis(hc, 1, -1):
            f = h.linear_component(HomMap(1, 0, {}), lam)
            self.assertTrue(h.check_linear(f))
            self.assertEqual(h.linear_component(hc.project(f), h.old.native_h(f)), f)

    def test_varying_linear_positive_not_strict_and_degenerate(self):
        for s, k in ((Q(2),Q(3)), (Q(-1,2),Q(0)), (Q(0),Q(5)), (Q(1),Q(-7))):
            f = h.continue_family(h.dilation_linear(s,k))
            self.assertEqual(f["solved_through"],5)
            self.assertEqual(f["components"],h.dilation_formula(s,k))
            self.assertFalse(any(v.entries for v in h.defects(f["components"]).values()))
        self.assertTrue(h.residual(2,{1:h.dilation_linear(2,3)}).entries)
        self.assertFalse(h.old.contraction().project(h.dilation_linear(0,5)).entries)

    def test_direct_full_bar_equations_and_identity_stratum(self):
        d = h.native_pair()
        D = HomMap(1,1,{((j,),o):q for j,col in enumerate(d["sdr"].differential)
                       for o,q in enumerate(col) if q})
        for f in (h.dilation_formula(2,3), h.dilation_formula(0,5), h.old.canonical()):
            left = h.old.substitute({1:D,2:d["bt"]},f)
            right = h.old.compose_coderivations(f,{1:D,2:d["bs"]})
            for n in range(1,6):
                self.assertEqual(left[n].plus(right[n].scaled(-1)),h.defects(f)[n])
                self.assertFalse(left[n].plus(right[n].scaled(-1)).entries)
        for n in range(2,6):
            self.assertEqual(h.residual(n,h.old.canonical()),h.old.residual(n,h.old.canonical()))

    def test_genuine_first_obstruction_is_not_invertibility(self):
        f1 = h.product_hostile()
        self.assertTrue(h.check_linear(f1))
        result = h.continue_family(f1)
        self.assertEqual(result["first_obstructed_arity"],2)
        self.assertTrue(result["obstructions"][2].entries)
        a = h.native_pair()["a"]
        theta = HomMap(2,0,{((a,a),a):Q(11)})
        self.assertEqual(h.continue_family(f1,theta={2:theta})["residual"],result["residual"])

    def test_full_lower_choices_and_gauges_remain_active(self):
        base = h.dilation_formula(2,3)
        z = h.old.family_add(h.old.cohomological_log_example(),h.old.exact_gauge_log_example())
        f = h.old.substitute(base,h.old.exp_coderivation(z))
        self.assertFalse(any(x.entries for x in h.defects(f).values()))
        theta,gauges = h.parameters_of(f)
        rebuilt = h.continue_family(h.linear_component(theta[1],gauges[1]),
            {n:x for n,x in theta.items() if n>1},{n:x for n,x in gauges.items() if n>1})
        self.assertEqual(rebuilt["components"],f)
        self.assertTrue(any(x.entries for n,x in gauges.items() if n>1))
        f_coh=h.old.substitute(base,h.old.exp_coderivation(h.old.cohomological_log_example()))
        theta,gauges=h.parameters_of(f_coh)
        cut=h.continue_family(f_coh[1],{2:theta[2]},{n:x for n,x in gauges.items() if n>1})
        self.assertEqual(cut["first_obstructed_arity"],4)

    def test_malformed_and_nonchain_linear_terms(self):
        d=h.native_pair()
        entries=dict(h.old.identity().entries)
        entries[((d["u"],),d["u"])]=Q(2)
        with self.assertRaises(ValueError): h.continue_family(HomMap(1,0,entries))
        for bad in (True,1.0):
            with self.assertRaises(ValueError): h.dilation_linear(bad,1)
            with self.assertRaises(ValueError): h.continue_family(h.old.identity(),through=bad)
        with self.assertRaises(ValueError): h.continue_family(h.old.empty(2))
        with self.assertRaises(ValueError): h.linear_component(HomMap(1,1,{}))
        with self.assertRaises(ValueError): h.continue_family(h.old.identity(),theta={2:{}})

    def test_receipt(self):
        r=h.receipt()
        self.assertEqual(r["full_unary_coordinates"],{"raw_degree_zero":51,"cohomology":35,"redundant_exact_gauges":38})
        self.assertEqual(r["varying_f1_lower_moduli_exhibit"]["zeroing_theta3_and_above_first_failure"],4)
        self.assertEqual(r["automatic_promotions"],0)


if __name__ == "__main__": unittest.main()
