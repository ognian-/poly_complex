"""Nonzero-differential, endpoint-constrained, signed same-object transfer."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"apoly"))
import theory316_transfer as t


class DifferentialEndpointTransferTests(unittest.TestCase):
    def test_actual_cdga_differential_and_koszul_product(self):
        basis = [t.Path.monomial(j,e,r,(0,1)) for j,e in t.COEFF for r in (0,1)]
        for a,(j,e,r) in zip(basis,((j,e,r) for j,e in t.COEFF for r in (0,1))):
            self.assertFalse(a.d().d())
            for b,(k,f,s) in zip(basis,((j,e,r) for j,e in t.COEFF for r in (0,1))):
                self.assertEqual(a.times(b).d(),a.d().times(b).plus(a.times(b.d()).scale(t.sign(2*j+e+r))))
                self.assertEqual(a.times(b),b.times(a).scale(t.sign((e+r)*(f+s))))
        self.assertEqual(t.Path.monomial(0,1,0).d(),t.Path.monomial(1,0,0))

    def test_endpoint_constraint_is_actual_and_differential_stable(self):
        c=t.DifferentialFilteredTransfer()
        for p in ((1,),(0,1)):
            with self.assertRaises(ValueError): c.project(t.Path.monomial(0,1,0,p))
        good=t.Path.monomial(0,1,0,(0,1,-1))
        self.assertTrue(good.admissible())
        self.assertTrue(good.d().admissible())
        self.assertTrue(c.h(good.d()).admissible())
        self.assertEqual(c.project(good),t.ZERO)

    def test_independent_cone_differential_and_cohomology_ring(self):
        c=t.DifferentialFilteredTransfer()
        for i in range(12):
            v=tuple(Q(int(i == j)) for j in range(12))
            self.assertEqual(t.cone_d(t.cone_d(v)),t.ZERO)
            self.assertEqual(c.include(t.cone_d(v)),c.include(v).d())
        one,r,s,rr,ss,z=t.cohomology_representatives()
        for v in (one,r,s,rr,ss,z):
            self.assertEqual(t.cone_d(v),t.ZERO)
            self.assertEqual(c.product(one,v),v)
        self.assertEqual(c.product(r,r),rr)
        self.assertEqual(c.product(s,s),ss)
        self.assertEqual(c.product(r,s),t.ZERO)
        self.assertEqual(c.product(r,rr),z)
        self.assertEqual(c.product(s,ss),tuple(-q for q in z))
        # Endpoint B classes x,x² are boundaries in A, so this is not an
        # unexamined mixed-Hodge comparison quasi-isomorphism.
        self.assertEqual(t.Path.monomial(1,1,0).d(),t.Path.monomial(2,0,0))

    def test_odd_homotopy_sign_and_nonzero_differential_cubic(self):
        c=t.DifferentialFilteredTransfer()
        a=t.Path.monomial(0,1,1,(0,1))
        rhs=a.plus(c.include(c.project(a)).scale(-1))
        self.assertEqual(c.h(a).d().plus(c.h(a.d())),rhs)
        self.assertNotEqual(c.h(a,koszul=False).d().plus(c.h(a.d(),koszul=False)),rhs)
        self.assertEqual(c.b((9,0,2))[9],Q(1,6))
        self.assertEqual(t.cone_d(c.b((9,0,2)))[5],Q(1,6))
        self.assertFalse(any(c.coderivation_defect((9,0,2))))
        self.assertFalse(c.inclusion_defect((9,0,2)))

    def test_endpoint_reparametrization_with_all_nonzero_differential_words(self):
        base=t.DifferentialFilteredTransfer()
        for phi in ((0,0,1),(0,2,-1),(0,0,0,1)):
            c=t.DifferentialFilteredTransfer(phi=phi)
            for word in ((9,0,2),(9,2,0),(10,0,2),(9,0,2,2),(9,0,2,2,2),(3,9,2)):
                self.assertEqual(c.b(word),base.b(word))
                self.assertEqual(c.lift(word),c.pullback(base.lift(word)))
                self.assertFalse(c.inclusion_defect(word))
                self.assertFalse(any(c.coderivation_defect(word)))

    def test_filtration_differential_not_only_multiplication_guards(self):
        # Giving y weight1 passes many product checks but dy=x raises W.
        for kwargs in ({"weights":(0,1,2,3,4,5)},
                       {"hodge":(0,2,1,3,2,4)},
                       {"weights":(False,2,2,4,4,6)},
                       {"path_coefficient_object":"same dimensions, d=0"},
                       {"cone_coefficient_object":"noncommutative S,T"},
                       {"endpoint_object":"all endpoint values allowed"}):
            with self.assertRaises(ValueError):t.DifferentialFilteredTransfer(**kwargs)
        for phi in ((1,),(0,2),(0,True),(0,1.0),[0,1],(0,)*8):
            with self.assertRaises(ValueError):t.DifferentialFilteredTransfer(phi=phi)

    def test_literal_receiver_hostiles_and_rational_boundary(self):
        packet=t.fixture()
        result=t.receive_packet(packet)
        self.assertEqual(result["operation"][9],"1/6")
        self.assertFalse(result["geometric_DB_identification"])
        packet["word"][0]=0
        self.assertEqual(result["input"]["word"][0],9)
        for field,value in (("coefficient","Z"),("word",[True]),("word",[12]),
                            ("word",[0]*6),("phi",[0,1.0]),("phi",[0,"1e0"]),
                            ("phi",[0,"1/0"]),("phi",[0,2]),("endpoint_object","isomorphic B")):
            bad=t.fixture();bad[field]=value
            with self.assertRaises(ValueError):t.receive_packet(bad)
        bad=t.fixture();bad["preverified"]=True
        with self.assertRaises(ValueError):t.receive_packet(bad)
        c=t.DifferentialFilteredTransfer()
        self.assertEqual(c.project(t.Path.monomial(0,0,1,(0,1)))[2],Q(1,2))

    def test_actual_free_cdga_comparison_not_only_cohomology_ring(self):
        for phi in ((0,1),(0,0,1),(0,2,-1)):
            r=t.projective_bundle_certificate(phi)
            self.assertTrue(r["checked_generator_differentials"])
            self.assertFalse(r["geometric_DB_identification"])
            self.assertEqual(set(r["images"]),{"X","C","a","b"})

    def test_bounded_receipt_has_honest_check_counts(self):
        r=t.receipt()
        self.assertEqual(r["automatic_promotions"],0)
        self.assertEqual(r["cohomology"]["degrees"],[0,2,2,4,4,6])
        for run in r["runs"]:
            self.assertEqual(run["all_native_words_through3"],1884)
            self.assertEqual(run["selected_native_words_at4_and5"],660)
        self.assertIn("not all 12^5 native words exhaustively tested",r["nonclaims"])


if __name__ == "__main__":unittest.main()
