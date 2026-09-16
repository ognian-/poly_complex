#!/usr/bin/env python3
"""Focused exact tests for the Theory 163 multiplicity-aware Mobius phase."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))

from theory163_mobius import (  # noqa: E402
    act_mask_chain,
    alternating_cycle,
    boundary,
    bounded_patterns,
    chart_calculus_census,
    divided_power_product,
    equal_colour_transpositions,
    equitable_quotient,
    exponent_chart,
    fibre_counts,
    fibre_formula,
    grid,
    occurrence_mobius_census,
    pushforward_chain,
    reduce_chain,
    squarefree,
)
from theory163_mobius_phase import FIXTURES, compute  # noqa: E402


class OccurrenceMobiusTests(unittest.TestCase):
    def test_named_factor_charts(self):
        expected = {
            4: ((2,), (2,)),
            6: ((2, 3), (1, 1)),
            12: ((2, 3), (2, 1)),
            18: ((2, 3), (1, 2)),
            36: ((2, 3), (2, 2)),
            72: ((2, 3), (3, 2)),
        }
        self.assertEqual(tuple(expected), FIXTURES)
        for n, row in expected.items():
            self.assertEqual(exponent_chart(n), row)

    def test_binomial_fibres_and_augmented_chain_map(self):
        for n in FIXTURES:
            primes, exponents = exponent_chart(n)
            row = occurrence_mobius_census(primes, exponents)
            counts = fibre_counts(exponents)
            self.assertTrue(all(counts[state] == fibre_formula(state, exponents)
                                for state in grid(exponents, proper=True)))
            self.assertEqual(row["chain_map"]["boundary_violations"], 0)
            self.assertTrue(row["chain_map"]["surjective_on_simplices"])

    def test_orientation_pushforward_dichotomy(self):
        for n in FIXTURES:
            primes, exponents = exponent_chart(n)
            row = occurrence_mobius_census(primes, exponents)
            self.assertTrue(row["occurrence_cycle_boundary_zero"])
            self.assertTrue(row["occurrence_cycle_primitive"])
            if squarefree(exponents):
                self.assertTrue(row["squarefree_pushforward_exact"])
                self.assertFalse(row["pushforward_zero"])
            else:
                self.assertTrue(row["repeated_cancellation_exact"])
                self.assertTrue(row["sign_line_in_kernel"])

    def test_characteristic_two_is_a_guard_not_a_failure(self):
        exponents = (2, 1)
        cycle = alternating_cycle(sum(exponents))
        transposition = equal_colour_transpositions(exponents)[0]
        acted = act_mask_chain(cycle, transposition)
        self.assertEqual(acted, Counter({key: -value for key, value in cycle.items()}))
        self.assertEqual(reduce_chain(acted, 2), reduce_chain(cycle, 2))
        self.assertNotEqual(reduce_chain(acted, 3), reduce_chain(cycle, 3))
        self.assertFalse(pushforward_chain(reduce_chain(cycle, 2), exponents, modulus=2))

    def test_divisor_cyclic_and_residual_receivers(self):
        for n in FIXTURES:
            primes, exponents = exponent_chart(n)
            row = occurrence_mobius_census(primes, exponents)
            self.assertTrue(row["divisor_cyclic"]["order_isomorphism"])
            self.assertTrue(row["divisor_cyclic"]["chain_isomorphism"])
            self.assertTrue(row["multiplicity"]["reconstructs_integer"])
            for state in grid(exponents):
                complement = tuple(e - a for e, a in zip(exponents, state))
                coefficient, target = divided_power_product(state, complement)
                self.assertEqual(target, exponents)
                self.assertEqual(coefficient, fibre_formula(state, exponents))

    def test_equitable_weighted_quotient(self):
        for n in FIXTURES:
            primes, exponents = exponent_chart(n)
            for weights in (None, primes):
                row = equitable_quotient(exponents, weights)
                self.assertTrue(row["equitable"])
                self.assertTrue(row["formula_exact"])
                self.assertTrue(row["detailed_balance"])
                self.assertGreaterEqual(row["noninvariant_vertex_dimension"], 0)

    def test_chart_relative_polynomial_calculus(self):
        for exponents in ((2,), (1, 1), (2, 1), (2, 2), (3, 2)):
            row = chart_calculus_census(exponents)
            for key in (
                "interpolation_exact", "arbitrary_reconstructs",
                "forward_difference_exact", "up_commutator_exact",
                "down_commutator_exact", "sl2_exact", "vandermonde_exact",
                "chart_relative",
            ):
                self.assertTrue(row[key], (exponents, key))

    def test_full_omega_six_panel_and_hostile(self):
        panel = compute()
        self.assertEqual(len(bounded_patterns(6)), 62)
        self.assertEqual(len(panel["bounded_census"]), 62)
        self.assertTrue(panel["bounded_all_exact"])
        self.assertTrue(all(panel["twelve_eighteen_hostile"].values()))
        self.assertIn("complete-irreducible-decomposition-of-kernel-pi",
                      panel["authority"]["theorem_targets_not_claimed"])
        self.assertEqual(panel["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
