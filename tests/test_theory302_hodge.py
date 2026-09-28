import json
import unittest
from itertools import product

import sympy as s

from apoly.theory302_hodge import (
    DEGREES, block_kinds, containment_residual, deformation_profile,
    hilbert_coefficients, joined_equations, receipt, skew_family, skew_matrix,
)


class Theory302HodgeTests(unittest.TestCase):
    def test_historical_fourfold_normal_space_reconstructed(self):
        p = deformation_profile((2, 2, 4))
        self.assertEqual([p[k] for k in ("ambient_normal_dimension", "target_degree8_dimension",
                                         "artinian_degree8_dimension", "normal_map_rank",
                                         "fixed_hypersurface_tangent_dimension")],
                         [122, 404, 282, 122, 0])

    def test_koszul_and_hilbert_counts_independent_all_small_multidegrees(self):
        for count in range(1, 7):
            for degrees in product((1, 2, 4), repeat=count):
                p = deformation_profile(degrees)
                k = degrees.count(4)
                self.assertEqual(p["fixed_hypersurface_tangent_dimension"], k*(k-1)//2)
                self.assertEqual(len(p["kernel_basis"]), k*(k-1)//2)
        self.assertEqual(deformation_profile((4,)*8)["fixed_hypersurface_tangent_dimension"], 28)

    def test_two_surface_native_equations_and_first_order_kernel(self):
        t = s.Symbol("t")
        p = skew_family(("surface4", "surface4"), (t,))
        self.assertEqual(containment_residual(p), 0)
        self.assertEqual(p["profile"]["fixed_hypersurface_tangent_dimension"], 1)
        f, g = p["f"], p["g"]
        tangent = tuple(s.diff(z, t) for z in f)
        self.assertTrue(all(s.expand(a-b) == 0 for a, b in zip(tangent, (0, g[3], 0, -g[1]))))
        self.assertEqual(s.expand(sum(a*b for a, b in zip(tangent, g))), 0)
        # Recover old generators using the retained cofactors: equal full ideals.
        for i, address in enumerate(p["quartic_addresses"]):
            recovered = f[address] - sum(p["skew_matrix"][i, j]*g[b]
                                        for j, b in enumerate(p["quartic_addresses"]))
            self.assertEqual(s.expand(recovered-p["original_f"][address]), 0)

    def test_three_quartic_parameters_and_mixed_blocks(self):
        t, u, v = s.symbols("t u v")
        for kinds, parameters in ((("six6",)*3, (t, u, v)),
                                  (("point2", "surface4", "six6"), (t,)),
                                  (("point2",)*3, ())):
            p = skew_family(kinds, parameters)
            self.assertEqual(containment_residual(p), 0)
            self.assertEqual(p["skew_matrix"] + p["skew_matrix"].T,
                             s.zeros(len(p["quartic_addresses"])))
            for equation, degree in zip(p["f"], p["profile"]["multidegree"]):
                self.assertEqual(s.Poly(equation, *p["variables"]).total_degree(), degree)

    def test_all_scalar_values_not_just_small_parameters(self):
        for value in (0, 1, -1, s.I, 1+s.I, s.Rational(17, 3)):
            p = skew_family(("surface4", "surface4"), (value,))
            self.assertEqual(containment_residual(p), 0)
            self.assertTrue(p["all_parameter_values_flat_CI"])
            self.assertFalse(p["all_parameter_values_smooth_cycles"])

    def test_nonskew_and_singular_ambient_hostiles(self):
        x, f, g = joined_equations(("surface4", "surface4"))
        t = s.Symbol("t")
        wrong = list(f)
        wrong[1], wrong[3] = f[1]+t*g[3], f[3]+t*g[1]
        self.assertEqual(s.expand(sum(p*q for p, q in zip(wrong, g))
                                 -sum(p*q for p, q in zip(f, g))), s.expand(2*t*g[1]*g[3]))
        self.assertNotEqual(s.expand(2*t*g[1]*g[3]), 0)
        # F=x0^8, f=g=x0^4 violates ambient smoothness: g is zero modulo f,
        # so the degree4 normal map has a large kernel although k4=1.
        z0, z1 = s.symbols("z0 z1")
        self.assertEqual(s.rem(z0**4*z1**4, z0**4, z0), 0)
        self.assertNotEqual(s.rem(z1**4, z0**4, z0), 0)

    def test_the_join_chart_does_not_certify_smooth_cycle(self):
        p = skew_family(("surface4", "surface4"), (0,))
        x = p["variables"]
        # The second block vanishes at a first-block endpoint. Its two rows
        # have zero differential: four-equation CI rank is at most two.
        endpoint = {v: 0 for v in x[4:]}
        jac = s.Matrix(p["f"]).jacobian(x).subs(endpoint)
        self.assertEqual(jac[2:4, :], s.zeros(2, 8))
        self.assertFalse(p["all_parameter_values_smooth_cycles"])

    def test_scalar_and_degree_guards(self):
        for bad in ([], (), ("fake",), (True,)):
            with self.assertRaises(ValueError):
                block_kinds(bad)
        for bad in ((), (5,), (True,), (2., 4), [2, 4]):
            with self.assertRaises(ValueError):
                deformation_profile(bad)
        for bad in ((True,), (0.5,), (s.Float("0.5"),), ("1",), (), (1, 2)):
            with self.assertRaises(ValueError):
                skew_family(("surface4", "surface4"), bad)
        with self.assertRaises(ValueError):
            skew_family(("surface4", "surface4"), (s.Symbol("x0"),))
        with self.assertRaises(ValueError):
            skew_matrix(2, (s.Symbol("T", commutative=False),))
        t = s.Symbol("t")
        for bad in (s.oo, -s.oo, s.zoo, s.nan, 1/t, s.exp(t), s.oo*t):
            with self.assertRaises(ValueError):
                skew_matrix(2, (bad,))
        self.assertEqual(skew_matrix(2, (t*t+1,))[0, 1], t*t+1)

    def test_receipt_authority_and_historical_scope(self):
        r = json.loads(json.dumps(receipt()))
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertEqual([row["profile"]["fixed_hypersurface_tangent_dimension"] for row in r["examples"]],
                         [0, 1, 3, 1])
        self.assertIn("full Hilbert component compactification", r["not_claimed"])


if __name__ == "__main__":
    unittest.main()
