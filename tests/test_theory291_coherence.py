"""Arity-four signs, gluing, strict ETP interpretations, and hostile controls."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory291_coherence as c
import theory291_etp as e
import theory291_coherence_assembly as assembly
from theory290_coherence import Cochain, coordinate, dupont, integration, whitney, parity_sign


class ArityFour(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report()

    def test_complete_basis_and_gluing_counts(self):
        self.assertEqual(self.report["local"]["2"]["nonzero_b4_tuples"], 288)
        self.assertEqual(self.report["local"]["2"]["coderivation_checks"], 2401)
        self.assertEqual(self.report["local"]["1"]["nonzero_b4_tuples"], 0)
        self.assertEqual(self.report["gluing"]["two_triangles"]["arity4_overlap_checks"], 14641)
        saved = Path(__file__).resolve().parents[1]/"theory291-coherence.json"
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()), json.loads(json.dumps(self.report)))

    def test_five_tree_independent_reconstruction(self):
        basis = c.cochain_basis(2)
        def t(a, b):
            return (a*b).scale(parity_sign(a.degree))
        a, b, z, w = map(whitney, (basis[0], basis[1], basis[6], basis[6]))
        h = dupont
        five = (t(a,h(t(b,h(t(z,w)))))+t(a,h(t(h(t(b,z)),w)))
                +t(h(t(a,b)),h(t(z,w)))+t(h(t(a,h(t(b,z)))),w)
                +t(h(t(h(t(a,b)),z)),w))
        self.assertEqual(integration(five), c.b(basis[0],basis[1],basis[6],basis[6]))
        self.assertEqual(integration(five).values, (-Q(1,540),))

    def test_omission_of_fourth_operation_is_detected(self):
        b = c.cochain_basis(2)
        args = (b[0], b[0], b[3], b[6])
        self.assertEqual(c.coderivation_residual(args, omit_b4=True).values, (Q(1,144),))
        self.assertTrue(c.coderivation_residual(args).is_zero())

    def test_dense_input_and_units(self):
        a = Cochain(2,0,(Q(2,3),-1,4))
        b = Cochain(2,1,(2,Q(3,7),-5))
        z = Cochain(2,1,(-1,3,Q(2,5)))
        w = Cochain(2,2,(Q(5,11),))
        self.assertTrue(c.coderivation_residual((a,b,z,w)).is_zero())
        for p in (1,2,3):
            self.assertTrue(c.shuffle_residual((a,b,z,w),p).is_zero())
        unit = Cochain(2,0,(1,1,1))
        for pos in range(4):
            args = [a,b,w]
            args.insert(pos,unit)
            self.assertTrue(c.b(*args).is_zero())

    def test_actual_gluing_and_differential(self):
        k = c.Complex(((0,1,2),(1,2,3)))
        a = c.GlobalCochain(k,0,(1,2,3,4))
        self.assertEqual(c.glue(k,tuple(a.restrict(f) for f in k.facets)),a)
        self.assertEqual(c.global_b(a).values,tuple(-x for x in a.d().values))
        left = Cochain(2,1,(0,0,1))
        right = Cochain(2,1,(0,0,0))
        with self.assertRaisesRegex(ValueError,"common-face mismatch"):
            c.glue(k,(left,right))
        with self.assertRaises(ValueError):
            c.Complex(((1,0,2),))
        with self.assertRaises(ValueError):
            c.GlobalCochain(k,0,(1,2,3,0.5))

    def test_integration_kernel_is_not_an_ideal(self):
        t = coordinate(1,0)
        f = t*t-t
        self.assertTrue(integration(f).is_zero())
        self.assertEqual(integration(f*t.d()).values,(-Q(1,6),))

    def test_literal_arity_four_service(self):
        value = {"dimension":2,"inputs":[{"degree":0,"values":[1,0,0]},
            {"degree":0,"values":[0,1,0]}, {"degree":2,"values":[1]},
            {"degree":2,"values":[1]}]}
        self.assertEqual(c.service(value)["b4_values"],["-1/540"])
        value["inputs"][0]["values"][0] = 0.5
        with self.assertRaises(ValueError):
            c.service(value)


class NativeETP(unittest.TestCase):
    def test_literal_polynomial_service(self):
        value = {"receiver":"two-triangles-aw","law_id":4512,"model_class":"general"}
        self.assertTrue(e.service(value)["certificate"]["holds_for_all_rational_cochains"])
        value["receiver"] = "two-triangles-whitney"
        with self.assertRaises(ValueError):
            e.service(value)
        value["receiver"] = "two-triangles-aw"
        value["model_class"] = "finite"
        with self.assertRaises(ValueError):
            e.service(value)
    def test_polynomial_laws_not_sampling(self):
        k = c.Complex(((0,1,2),(1,2,3)))
        for law in (1,4380,4396,4435,4473,4512):
            self.assertTrue(e.law_certificate(k,law)["holds_for_all_rational_cochains"])
        for law in (2,3,4,5,43):
            self.assertFalse(e.law_certificate(k,law)["holds_for_all_rational_cochains"])
        self.assertEqual(e.law_certificate(k,4512)["independent_variables"],33)

    def test_actual_source_interpretation_and_hostiles(self):
        k = c.Complex(((0,1), (1,2)))
        packet = e.interpreted_implication(k,4512,4396)
        self.assertTrue(packet["native_interpretation"])
        self.assertEqual(packet["actual_receiver"]["underlying_set"],"infinite")
        with self.assertRaisesRegex(ValueError,"finite-magma"):
            e.interpreted_implication(k,63,1692,"finite")
        with self.assertRaisesRegex(ValueError,"premise"):
            e.interpreted_implication(k,3,4512)
        with self.assertRaises(ValueError):
            e.aw(k,(0.5,)*5,(1,)*5)

    def test_aw_associativity_dense_and_noncommutative(self):
        k = c.Complex(((0,1),))
        a,b,z = (Q(2,3),-1,Q(3,5)), (3,Q(1,7),-2), (Q(5,9),4,11)
        self.assertEqual(e.aw(k,e.aw(k,a,b),z),e.aw(k,a,e.aw(k,b,z)))
        self.assertEqual(e.aw(k,(1,0,0),(0,0,1)),(0,0,1))
        self.assertEqual(e.aw(k,(0,0,1),(1,0,0)),(0,0,0))
        with self.assertRaises(ValueError):
            e.aw(k,(1,0),(0,0))


class ActualGeometricAssembly(unittest.TestCase):
    def test_real_producer_image_pairings(self):
        packet = assembly.assemble_image_pairings(["16","32/3"])
        self.assertEqual(packet["cycle_coefficients"],["1/2","1/3"])
        self.assertEqual(packet["reconstructed_coordinates"],["16","32/3"])
        self.assertEqual(packet["sufficient_integral_cycle_combination_denominator"],6144)
        self.assertFalse(packet["denominator_is_minimal"])
        self.assertFalse(packet["external_target_membership_decided"])

    def test_target_and_coefficient_casts_rejected(self):
        with self.assertRaises(ValueError):
            assembly.service({"receiver":"Theory284-target","pairings":[16,0]})
        with self.assertRaises(ValueError):
            assembly.service({"receiver":"theory291-native-cycle-image",
                              "pairings":[16,0],"target":"arbitrary Hodge class"})
        with self.assertRaises(ValueError):
            assembly.assemble_image_pairings([0.5,0])


if __name__ == "__main__":
    unittest.main()
