"""Actual same-object filtered polynomial contraction and native inclusion."""
import sys
from pathlib import Path
import unittest
from fractions import Fraction as Q
from itertools import product

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"apoly"))
import theory315_transfer as t


class FilteredSameObjectTests(unittest.TestCase):
    def test_nontrivial_filtered_value_and_truncated_multiplication(self):
        c=t.FilteredPathContraction(phi=(0,0,1))
        # x e0, x u, u: output x^2 u in W4 intersect F2.
        self.assertEqual(c.b((3,5,2))[8],Q(1,12))
        self.assertTrue(c.filtration_checked((3,5,2)))
        self.assertFalse(any(c.b((6,5,2))))
        self.assertEqual(c.degree(8),5)

    def test_supplied_contractions_not_assumed_affine_or_invertible(self):
        base=t.FilteredPathContraction()
        for phi in ((0,0,1),(0,2,-1),(0,3,-2),(0,0,0,1)):
            c=t.FilteredPathContraction(phi=phi)
            for n in range(1,6):
                for word in product(range(3),repeat=n):
                    self.assertEqual(c.scalar_b(word),base.scalar_b(word))
                    self.assertEqual(c.scalar_lift(word),c.pullback(base.scalar_lift(word)))
                    self.assertFalse(c.scalar_inclusion_defect(word).coefficients)

    def test_both_filtrations_and_same_receiver_are_guarded(self):
        for kwargs in ({"weights":(0,2,5)}, {"hodge":(0,1,1)},
                       {"cone_coefficient_object":"noncommutative14D"},
                       {"path_coefficient_object":"different-isomorphic-algebra"},
                       {"weights":(False,2,4)}, {"max_power":True}):
            with self.assertRaises(ValueError): t.FilteredPathContraction(**kwargs)
        for phi in ((1,), (0,2), (0,True), (0,1.0), [0,1]):
            with self.assertRaises(ValueError): t.FilteredPathContraction(phi=phi)

    def test_rational_integration_not_integral_and_wrong_homotopy_sign(self):
        c=t.FilteredPathContraction()
        form=t.old.Form(1,(0,1))
        self.assertEqual(t.old.project(form)[2],Q(1,2))
        lhs=c.h(form).d().plus(c.h(form.d()))
        rhs=form.plus(c.lift_vector(t.old.project(form),1).scale(-1))
        self.assertEqual(lhs,rhs)
        self.assertNotEqual(lhs.scale(-1),rhs)

    def test_actual_odd_prefix_sign_and_basis_guards(self):
        c=t.FilteredPathContraction()
        for n in range(1,4):
            for word in product(range(c.dim),repeat=n):
                self.assertFalse(any(c.coderivation_defect(word)))
        for word in ((True,),(-1,),(9,),[],(0,)*6):
            with self.assertRaises(ValueError): c.b(word)

    def test_receipt_and_no_unsupported_receiver_promotion(self):
        r=t.receipt()
        self.assertEqual(r["automatic_promotions"],0)
        for run in r["pilots"]:
            self.assertEqual(run["all_native_basis_filtration_and_degree_checks_through5"],66429)
            self.assertEqual(run["full_path_inclusion_equations_through5"],363)
        self.assertIn("no noncommutative S,T cast",r["nonclaims"])


if __name__ == "__main__": unittest.main()
