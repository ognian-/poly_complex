import json
import unittest
from collections import Counter
from itertools import combinations_with_replacement, permutations, product

import sympy as s

from apoly.theory301_hodge import (
    SIX_SEED, SURFACE_SEED, UNITS, bounded_multiset_audit, character,
    compile_character, differences, multiplicity_hodge, rational_hodge,
    recipe_equations, receipt, reduce_parameter, seed_determinant,
    seed_equations, seed_support, signed_coordinate_powers, unit_orbit,
)


class Theory301HodgeTests(unittest.TestCase):
    def test_exact_seed_containment_and_jacobian_targets(self):
        for kind in ("point2", "surface4", "six6"):
            x, p, power, value, f, g = seed_equations(kind)
            self.assertEqual(reduce_parameter(sum(a*b for a, b in zip(f, g))-sum(t**8 for t in x),
                                              p, power, value), 0)
            self.assertEqual(len(f), len(x)//2)
            self.assertEqual(seed_determinant(kind).total_degree(), 3*len(x))
        a, eta = s.symbols("a eta")
        self.assertEqual(seed_support("surface4")[SURFACE_SEED], -256*s.I*a)
        self.assertEqual(seed_support("six6")[SIX_SEED], 2048*s.I*a**2)
        for r in range(1, 8):
            self.assertEqual(seed_support("point2")[(r, 8-r)], 8*eta**(8-r))
        for kind, seed in (("surface4", SURFACE_SEED), ("six6", SIX_SEED)):
            self.assertTrue(set(unit_orbit(seed)) <= set(seed_support(kind)))
            self.assertTrue(all(rational_hodge(alpha) for alpha in seed_support(kind)))

    def test_surface_smoothness_exact_affine_chart_falsifier(self):
        # Saturated projective singular-locus check using four affine patches.
        x, a, _, _, f, _ = seed_equations("surface4")
        j = s.Matrix(f).jacobian(x)
        minors = [j[:, [u, v]].det() for u in range(4) for v in range(u+1, 4)]
        for patch in range(4):
            polynomials = tuple(f)+tuple(minors)+(a**4-2, x[patch]-1)
            basis = s.groebner(polynomials, *x, a, extension=s.I)
            self.assertEqual(list(basis), [1])

    def test_all_ordered_small_characters_and_unit_criterion(self):
        for length in (2, 4, 6):
            for alpha in product(range(1, 8), repeat=length):
                if sum(alpha) % 8:
                    continue
                d1, d2, d3 = differences(alpha)
                self.assertEqual(sum(alpha)-4*length, -3*d1-2*d2-d3)
                self.assertEqual(sum(3*x % 8 for x in alpha)-sum(alpha), 2*(d1+2*d2-d3))
                self.assertEqual(rational_hodge(alpha), multiplicity_hodge(alpha))
                if rational_hodge(alpha):
                    recipe = compile_character(alpha)
                    self.assertEqual(sorted(j for b in recipe["blocks"] for j in b["slots"]),
                                     list(range(length)))
                    for b in recipe["blocks"]:
                        self.assertEqual(tuple(alpha[j] for j in b["slots"]), b["source_character"])
                        self.assertIn(b["source_character"], seed_support(b["kind"]))

    def test_all_multisets_through_length16(self):
        rows = bounded_multiset_audit()
        self.assertEqual([r["length"] for r in rows], list(range(2, 17, 2)))
        self.assertEqual([r["primitive_rational_hodge_rank"] for r in rows[:3]], [7, 175, 5881])
        self.assertEqual(rows[2]["pair_free_rational_hodge_rank"], 180)
        self.assertEqual(rows[0]["pair_free_rational_hodge_rank"], 0)
        self.assertEqual(rows[1]["pair_free_rational_hodge_rank"], 48)

    def test_both_residual_parities_and_long_unbounded_recipe(self):
        for d in range(1, 26):
            for triple in ((1, 5, 6), (2, 3, 7)):
                alpha = tuple(r for r in triple for _ in range(d))+(4,)*(d % 2)
                recipe = compile_character(alpha)
                self.assertEqual(Counter(b["kind"] for b in recipe["blocks"]),
                                 Counter({"six6": d//2, "surface4": d % 2}))
                self.assertEqual(recipe["difference_d"], d if triple[0] == 1 else -d)
        recipe = compile_character((4,)*200)
        self.assertEqual(len(recipe["blocks"]), 100)
        self.assertEqual(recipe["rational_orbit_rank"], 1)

    def test_literal_equations_and_block_jacobian_product(self):
        alpha = (1, 5, 6, 4, 4, 4)
        x, f, g = recipe_equations(alpha)
        a, eta = s.symbols("a eta")
        residual = sum(p*q for p, q in zip(f, g))-sum(t**8 for t in x)
        residual = reduce_parameter(reduce_parameter(residual, a, 4, 2), eta, 8, -1)
        self.assertEqual(residual, 0)
        h = [z for fg in zip(f, g) for z in fg]
        determinant = s.Matrix(h).jacobian(x).det(method="domain-ge")
        recipe = compile_character(alpha)
        flattened = recipe["flattened_seed_to_target_permutation"]
        inversions = sum(flattened[i] > flattened[j] for i in range(len(x)) for j in range(i+1, len(x)))
        expected = (-1)**inversions
        for block in recipe["blocks"]:
            source = seed_determinant(block["kind"])
            expected *= source.as_expr().xreplace({source.gens[j]: x[target]
                                                   for j, target in enumerate(block["slots"])})
        self.assertEqual(s.expand(determinant-expected), 0)
        coefficient = s.Poly(determinant, *x).coeff_monomial(s.prod(t**(r-1) for t, r in zip(x, alpha)))
        self.assertNotEqual(coefficient, 0)
        # The join of a point and this curve is a singular projective cone.
        # At its vertex the surface block has zero gradients; do not assume smooth Z.
        surface_block = next(b for b in recipe["blocks"] if b["kind"] == "surface4")
        point_block = next(b for b in recipe["blocks"] if b["kind"] == "point2")
        vertex = {x[j]: 0 for j in surface_block["slots"]}
        vertex.update({x[point_block["slots"][0]]: eta, x[point_block["slots"][1]]: 1})
        self.assertEqual(s.Matrix(f).jacobian(x).subs(vertex).rank(), 1)
        self.assertEqual(len(f), 3)

    def test_short_orbits_and_wrong_middle_type(self):
        self.assertEqual(len(unit_orbit((4, 4))), 1)
        self.assertEqual(len(unit_orbit((2, 6))), 2)
        self.assertEqual(len(unit_orbit(SURFACE_SEED)), 4)
        hostile = (1, 1, 4, 6, 6, 6)
        self.assertEqual(sum(hostile), 24)
        self.assertFalse(rational_hodge(hostile))
        with self.assertRaises(ValueError):
            compile_character(hostile)
        # Pure non-self-dual character lines have zero self-pairing.
        self.assertNotEqual(SURFACE_SEED, tuple(-r % 8 for r in SURFACE_SEED))

    def test_signed_diagonal_change_and_noninvolutive_addressing(self):
        for signs in product((-1, 1), repeat=6):
            powers = signed_coordinate_powers(signs)
            self.assertEqual(tuple((-1)**power for power in powers), signs)
        for alpha in set(permutations(SURFACE_SEED)):
            recipe = compile_character(alpha)
            block = recipe["blocks"][0]
            target = [None]*4
            for j, slot in enumerate(block["slots"]):
                target[slot] = block["source_character"][j]
            self.assertEqual(tuple(target), alpha)

    def test_strict_guards_and_receipt(self):
        for bad in ([], (), (1, 7, 4), (True, 7), (1., 7), (0, 8), (1, 1)):
            with self.assertRaises(ValueError):
                character(bad)
        for bad in (True, 1, 3, 22):
            with self.assertRaises(ValueError):
                bounded_multiset_audit(bad)
        record = json.loads(json.dumps(receipt()))
        self.assertEqual(record["automatic_promotions"], 0)
        self.assertFalse(record["numerical_cycle_basis"])
        self.assertFalse(record["deletion_converse_used"])


if __name__ == "__main__":
    unittest.main()
