"""Exact hostile and reconstruction tests for the Theory 253 advisory packet."""

from __future__ import annotations

import unittest
from fractions import Fraction
from itertools import product

from theory253_hpl_etp import (
    Jet, addressed_fibre, coefficient_solve, determinant_inverse, etp_hostiles,
    etp_receipt, eye, hpl_data, hpl_hostiles, iterate_correction, madd, mmul,
    mneg, project, zero,
)


class QuotientOperations(unittest.TestCase):
    def test_ring_and_projection(self) -> None:
        A = 5
        sample = [Jet.of(A, c) for c in
                  ((0,), (1,), (0, 1), (1, -2, 3), (2, 0, 1, -1))]
        one = Jet.monomial(A, 0)
        additive_zero = Jet.monomial(A, A)
        for x, y, z in product(sample, repeat=3):
            self.assertEqual((x + y) + z, x + (y + z))
            self.assertEqual((x * y) * z, x * (y * z))
            self.assertEqual(x * (y + z), x * y + x * z)
            self.assertEqual(x * one, x)
            self.assertEqual(x + additive_zero, x)
        for x, y in product(sample, repeat=2):
            for B in (1, 2, 4):
                self.assertEqual((x + y).project(B), x.project(B) + y.project(B))
                self.assertEqual((x * y).project(B), x.project(B) * y.project(B))
        for x in sample:
            if x.c[0]:
                self.assertEqual(x * x.inv_unit(), one)
            else:
                with self.assertRaises(ValueError):
                    x.inv_unit()

    def test_target_guard(self) -> None:
        with self.assertRaises(ValueError):
            Jet.of(0, ())
        with self.assertRaises(ValueError):
            Jet.of(3, (1,)).project(4)
        with self.assertRaises(ValueError):
            _ = Jet.of(2, (1,)) + Jet.of(3, (1,))


class TwoTermHPL(unittest.TestCase):
    def test_independent_local_solves_and_chain_identities(self) -> None:
        for A in (1, 2, 3, 4, 7, 11):
            d = hpl_data(A)  # Executes all finite chain-map/retract identities.
            self.assertEqual(d["inverse"], determinant_inverse(d["U"]))
            self.assertEqual(d["inverse"], coefficient_solve(d["M"], eye(A, 2)))
            correction, depth = iterate_correction(d["M"], d["C"])
            self.assertEqual(depth, A - 1)
            self.assertEqual(correction, d["correction"])
            self.assertEqual(madd(d["C"], mmul(d["U"], correction)), zero(A, 2, 1))
            self.assertEqual(mmul(d["D"], d["i1"]), mmul(d["i0"], d["transfer"]))

    def test_closed_rational_reconstruction(self) -> None:
        # U=[[1+t,t],[t^2,1]], C=(t,t), B=(t,t^2).
        # Thus D_H=t-(t^2+t^4-t^5)/(1+t-t^3).
        for A in (4, 7, 11):
            d = hpl_data(A)
            one, t = Jet.monomial(A, 0), Jet.monomial(A, 1)
            t2, t3 = Jet.monomial(A, 2), Jet.monomial(A, 3)
            t4, t5 = Jet.monomial(A, 4), Jet.monomial(A, 5)
            rational = t - (t2 + t4 - t5) * (one + t - t3).inv_unit()
            self.assertEqual(d["transfer"][0][0], rational)

    def test_compatible_quotients(self) -> None:
        large = hpl_data(12)
        for A in (1, 2, 4, 7, 11):
            small = hpl_data(A)
            for name in ("D", "U", "M", "B", "C", "inverse", "correction",
                         "transfer", "i1", "i0", "p1", "p0", "h"):
                self.assertEqual(project(large[name], A), small[name])

    def test_hostiles(self) -> None:
        receipt = hpl_hostiles()
        self.assertTrue(receipt["zero_gain_rejected"])
        self.assertTrue(receipt["singular_rejected"])
        A = 4
        one, z = Jet.monomial(A, 0), Jet.monomial(A, A)
        bad_M = ((one, z), (z, z))
        with self.assertRaises(ValueError):
            iterate_correction(bad_M, ((z,), (z,)))
        with self.assertRaises(ValueError):
            determinant_inverse(((z, z), (z, one)))


class AddressedETP(unittest.TestCase):
    def test_bounded_native_path_search_grade(self) -> None:
        forward = addressed_fibre()
        reverse = addressed_fibre(reverse=True)
        self.assertEqual(forward["addresses"], [[], [2], [2, 0], [2, 3]])
        self.assertEqual(forward["grades"], [0, 1, 2, 2])
        self.assertEqual(forward["paths"], [[2, 0], [2, 3]])
        self.assertEqual(forward["paths"], reverse["paths"])
        self.assertEqual(forward["higher_cell"], reverse["higher_cell"])
        self.assertEqual(forward["exact_reductions"], 3)
        self.assertEqual(reverse["exact_reductions"], 3)
        self.assertTrue(forward["kernel_stable"])
        self.assertTrue(forward["quotient_intertwining"])
        self.assertEqual(forward["residuals"][-1]["quotient_coordinates"],
                         ["1", "1", "1", "1"])

    def test_candidate_failures_and_hostiles(self) -> None:
        result = etp_receipt()
        self.assertEqual(result["order_perturbation"]["exact_route_recall"], "2/2")
        self.assertEqual(result["order_perturbation"]["false_history_merges"], 0)
        selected = result["selected"]
        self.assertEqual(selected["failed_candidate_total_degree"], 4)
        self.assertTrue(selected["failed_candidate_leading_difference"]
                        ["post_reduction_difference_unchanged"])
        hostile = etp_hostiles()
        self.assertTrue(hostile["omitted_1342_generator_nonzero_remainder"])
        self.assertEqual(hostile["omitted_1342_remainder_terms"], 2)
        self.assertEqual(hostile["tame_peak_degrees"], [2, 4])
        self.assertEqual(hostile["seedless_scc_least_fixed_point"], [])
        self.assertTrue(hostile["zero_grade_swap_nonunique"])


if __name__ == "__main__":
    unittest.main()
