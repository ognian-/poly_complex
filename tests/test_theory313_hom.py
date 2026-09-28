import sys
from pathlib import Path
import unittest
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory313_hom import (
    ComplexSDR, HomMap, HomContraction, arity_three_lower, native_pair,
    native_receipt, hom_basis, basis, zero, apply_word_map, sparse_add,
)


class NonminimalHomTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = native_pair()
        cls.sdr = cls.data["sdr"]
        cls.hc = HomContraction(cls.sdr, cls.sdr)

    def test_actual_dgas_nonzero_d_and_active_multiplication(self):
        d = self.data
        for kind in ("source", "target"):
            self.assertTrue(d[kind].validate())
            self.assertEqual(d[kind].d(basis(14,d["u"]+1)), basis(14,d["v"]+1))
            self.assertEqual(d[kind].mul(basis(14,d["u"]+1),basis(14,d["b"]+1)),basis(14,d["v"]+1))
        self.assertEqual(d["source"].mul(basis(14,1),basis(14,1)),zero(14))
        self.assertEqual(d["target"].mul(basis(14,1),basis(14,1)),basis(14,d["v"]+1))

    def test_exact_positive_repair_on_every_arity_three_coordinate(self):
        d = self.data
        r2 = d["bs"].plus(d["bt"].scaled(-1))
        f2 = self.hc.repair(r2)["primitive"]
        self.assertEqual(self.hc.delta(f2),r2)
        r3 = arity_three_lower(f2,d["bs"],d["bt"],self.sdr)
        fixed = self.hc.repair(r3)
        self.assertTrue(fixed["solvable"])
        self.assertTrue(r3.entries)
        self.assertEqual(self.hc.delta(fixed["primitive"]),r3)
        self.assertEqual(fixed["primitive"].entries,{((d["a"],d["a"],d["b"]),d["u"]):Q(1)})

    def test_unrepaired_nonzero_cochain_is_not_an_obstruction_class(self):
        d = self.data
        raw = HomMap(3,1,{((d["a"],d["a"],d["b"]),d["v"]):Q(1)})
        self.assertTrue(raw.entries)
        self.assertTrue(self.hc.repair(raw)["solvable"])
        self.assertFalse(self.hc.project(raw).entries)

    def test_nonclosed_residual_rejected(self):
        d = self.data
        raw = HomMap(3,0,{((d["a"],d["a"],d["b"]),d["u"]):Q(1)})
        with self.assertRaisesRegex(ValueError,"not delta-closed"):
            self.hc.repair(raw)

    def test_tensor_koszul_sign_and_all_native_tensor_basis_words(self):
        for arity in (1,2,3):
            for word in product(range(self.sdr.dim),repeat=arity):
                lhs = apply_word_map(self.sdr.tensor_d,self.sdr.tensor_k(word))
                for key,q in apply_word_map(self.sdr.tensor_k,self.sdr.tensor_d(word)).items(): sparse_add(lhs,key,q)
                rhs = {word:Q(1)}
                for key,q in self.sdr.tensor_e(word).items(): sparse_add(rhs,key,-q)
                self.assertEqual(lhs,rhs)
        odd = self.data["labels"].index("ac")
        self.assertEqual(self.sdr.tensor_d((odd,self.data["u"])),{(odd,self.data["v"]):Q(1)})
        self.assertNotEqual(self.sdr.tensor_d((odd,self.data["u"])),{(odd,self.data["v"]):Q(-1)})

    def test_generic_hom_identity_all_maps_on_small_nonminimal_complex(self):
        # x is a cohomology class of odd shifted degree; du=v is nonzero.
        s = ComplexSDR((1,0,1),(zero(3),basis(3,2),zero(3)),(1,),
                       (basis(3,0),),(basis(1,0),zero(1),zero(1)),
                       (zero(3),zero(3),basis(3,1)))
        self.assertTrue(s.validate())
        hc = HomContraction(s,s)
        for arity in (1,2,3):
            for degree in range(-arity,2):
                for f in hom_basis(hc,arity,degree):
                    self.assertFalse(hc.delta(hc.delta(f)).entries)
                    lhs = hc.delta(hc.k(f)).plus(hc.k(hc.delta(f)))
                    self.assertEqual(lhs,f.plus(hc.include(hc.project(f)).scaled(-1)))

    def test_noncycle_boundary_gauge_changes_R3_with_explicit_transport(self):
        d = self.data
        lam = HomMap(2,-1,{((d["v"],d["a"]),d["a"]):Q(1)})
        gauge = self.hc.delta(lam)
        self.assertEqual(gauge.entries,{((d["u"],d["a"]),d["a"]):Q(-1)})
        left = arity_three_lower(gauge,d["bs"],d["bt"],self.sdr)
        right = self.hc.delta(arity_three_lower(lam,d["bs"],d["bt"],self.sdr))
        self.assertTrue(left.entries)
        self.assertEqual(left,right)
        self.assertFalse(self.hc.project(left).entries)

    def test_all_boundary_gauges_have_exact_arity_three_transport(self):
        d = self.data
        for lam in hom_basis(self.hc,2,-1):
            left = arity_three_lower(self.hc.delta(lam),d["bs"],d["bt"],self.sdr)
            right = self.hc.delta(arity_three_lower(lam,d["bs"],d["bt"],self.sdr))
            self.assertEqual(left,right)

    def test_wrong_homotopy_and_degree_and_inexact_guards(self):
        with self.assertRaisesRegex(ValueError,"contraction identity"):
            replace(self.sdr,homotopy=tuple(zero(self.sdr.dim) for _ in range(self.sdr.dim))).validate()
        for q in (True,1.0):
            with self.assertRaisesRegex(ValueError,"exact rational"):
                self.hc.delta(HomMap(2,0,{((0,0),0):q}))
        with self.assertRaisesRegex(ValueError,"degree guard"):
            self.hc.delta(HomMap(2,1,{((0,0),0):Q(1)}))
        with self.assertRaises(ValueError):
            self.hc.delta(HomMap(True,0,{((0,),0):Q(1)}))

    def test_complete_affine_moduli_and_retained_heisenberg_obstruction(self):
        r = native_receipt()
        self.assertEqual(r["all_raw_f2_parameters"],449)
        self.assertEqual(r["all_cohomological_f2_parameters"],255)
        self.assertEqual(r["full_relevant_cohomological_f2_parameters"],12)
        self.assertEqual(r["complete_affine_f2_solution_dimension"],
                         255+r["all_boundary_f2_directions_rank"])
        self.assertEqual(r["pair_ambiguity_rank"],4)
        self.assertEqual(r["detected_residual"],[1,-1])
        self.assertFalse(r["nonformal_zero_in_full_affine_obstruction_set"])


if __name__ == "__main__":
    unittest.main()
