import json
import unittest
from collections import Counter
from itertools import combinations_with_replacement, permutations

import sympy as s

from apoly.theory300_hodge import (
    SEED, SIGNS, UNITS, all_characters, character, classification_audit,
    differences, exceptional_route, inherited_comparison, multiplicity_hodge,
    opposite_pairs, pair_route, producer_audit, pullback_character,
    rational_hodge, receipt, signed_automorphism, unit_orbit,
)


class Theory300HodgeTests(unittest.TestCase):
    def test_complete_multiplicity_criterion_not_just_middle_type(self):
        for a in all_characters():
            self.assertEqual(rational_hodge(a), multiplicity_hodge(a))
            d1, d2, d3 = differences(a)
            self.assertEqual(sum(a) - 24, -3 * d1 - 2 * d2 - d3)
            self.assertEqual(sum(3 * x % 8 for x in a) - sum(a),
                             2 * (d1 + 2 * d2 - d3))
        hostile = (1, 1, 4, 6, 6, 6)
        self.assertEqual([sum(u * x % 8 for x in hostile) // 8 for u in UNITS],
                         [3, 2, 4, 3])
        self.assertFalse(rational_hodge(hostile))

    def test_pair_free_classification_independently_by_multisets(self):
        exceptional = []
        for a in combinations_with_replacement(range(1, 8), 6):
            n = Counter(a)
            if not (n[1] - n[7] == n[6] - n[2] == n[5] - n[3]):
                continue
            if any(n[k] and n[8-k] for k in (1, 2, 3)) or n[4] >= 2:
                continue
            exceptional.append(a)
        self.assertEqual(exceptional, [(1, 1, 5, 5, 6, 6), (2, 2, 3, 3, 7, 7)])
        expected = set(permutations(exceptional[0])) | set(permutations(exceptional[1]))
        actual = {a for a in all_characters() if rational_hodge(a) and not opposite_pairs(a)}
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 180)

    def test_signed_coordinate_automorphisms_for_all_720_permutations(self):
        for sigma in permutations(range(6)):
            exponents = signed_automorphism(sigma)
            transformed = [None] * 6
            for j, target in enumerate(sigma):
                transformed[target] = SIGNS[j] * (-1 if exponents[j] % 2 else 1)
            self.assertEqual(tuple(transformed), SIGNS)
            # Exact pullback is a permutation, not a coefficient-conjugation rule.
            inverse = tuple(sigma.index(j) for j in range(6))
            self.assertEqual(pullback_character(pullback_character(SEED, sigma), inverse), SEED)

    def test_opposite_pair_routes_are_rational_orbit_routes(self):
        for a in all_characters():
            if not rational_hodge(a) or not opposite_pairs(a):
                continue
            sigma = pair_route(a)
            for row in unit_orbit(a):
                target = pullback_character(row, sigma)
                self.assertEqual(target[0] + target[1], 8)

    def test_literal_CI_coverage_and_orthogonality(self):
        rows = producer_audit()["exceptional_rational_orbits"]
        supports = []
        for row in rows:
            sigma = tuple(row["pullback_permutation"])
            support = {pullback_character(a, sigma) for a in unit_orbit(SEED)}
            self.assertEqual(len(support), 4)
            self.assertEqual(support, set(unit_orbit(tuple(row["orbit_representative"]))))
            self.assertFalse(any(support & prior for prior in supports))
            # Opposite characters are in the same orbit; distinct supports
            # are polarization-orthogonal by diagonal-group invariance.
            self.assertEqual({tuple(-x % 8 for x in a) for a in support}, support)
            supports.append(support)
        self.assertEqual(len(supports), 45)
        self.assertEqual(len(set().union(*supports)), 180)

    def test_dimensions_and_inherited_receiver_comparison(self):
        row = classification_audit()
        self.assertEqual((row["primitive_Betti_rank"], row["primitive_complex_h22"],
                          row["primitive_rational_Hodge_rank"]), (14707, 9331, 5881))
        self.assertEqual(row["opposite_pair_rational_Hodge_rank"], 5701)
        self.assertEqual(row["pair_free_projector_rank"], 1464)
        self.assertEqual(row["opposite_pair_projector_rank"], 13243)
        old = inherited_comparison()
        self.assertEqual(old["Fermat_rational_Hodge_distribution"]
                         ["new_Fermat_only_nonTate_Hodge_coverage"], 1672)
        self.assertFalse(old["new_result_extends_to_all_smooth_fibres"])

    def test_imprimitive_unit_orbits_are_not_counted_as_free(self):
        self.assertEqual(unit_orbit((4, 4, 4, 4, 4, 4)), ((4, 4, 4, 4, 4, 4),))
        self.assertEqual(len(unit_orbit((2, 2, 2, 6, 6, 6))), 2)
        self.assertEqual(producer_audit()["opposite_pair_orbit_size_histogram"],
                         {1: 1, 2: 70, 4: 1390})

    def test_family_symmetry_hostile_and_integral_boundary(self):
        y = s.symbols("y0:6")
        parameter, parameter_t = s.symbols("s t")
        f = sum(x**8 for x in y) + parameter*y[0]**4*y[1]**4 + parameter_t*y[3]**4*y[4]**4
        swapped = f.xreplace({y[1]: y[2], y[2]: y[1]})
        self.assertEqual(s.expand(swapped-f), s.expand(parameter*y[0]**4*(y[2]**4-y[1]**4)))
        debt = inherited_comparison()
        self.assertFalse(debt["integral_glued_half_classes_represented_by_integral_cycles"])
        self.assertFalse(debt["graph_ABCD_absolute_coefficients_computed"])

    def test_strict_inputs_and_json(self):
        for bad in ([1, 1, 6, 5, 5, 6], (True, 1, 6, 5, 5, 6),
                    (1.0, 1, 6, 5, 5, 6), (0, 2, 6, 5, 5, 6), (1, 1, 1, 1, 1, 1)):
            with self.assertRaises(ValueError):
                character(bad)
        with self.assertRaises(ValueError):
            pair_route(SEED)
        with self.assertRaises(ValueError):
            exceptional_route((1, 1, 4, 6, 6, 6))
        encoded = json.loads(json.dumps(receipt()))
        self.assertEqual(encoded["Fermat_algebraicity_projector"]["residual_rational_Hodge_rank_at_Fermat"], 0)
        self.assertEqual(encoded["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
