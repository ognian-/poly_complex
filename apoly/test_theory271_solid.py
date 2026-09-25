"""Finite exact controls; mathematical infinite conclusions live in the proof."""

import unittest

from theory271_solid import (PolynomialDepthAffineGap, build, cell_windows,
                             cofiber_window, convergence_guard, deceptive_gap,
                             diagonal_births, dual_syzygy_depths, formal_dual_support,
                             independent_stage_choice, shift_window, stage_depths)


class ConvergentCellTests(unittest.TestCase):
    def test_cofiber_sign_and_recursion(self):
        source = (0, 0)
        output = (-1, 1)
        for d in range(30):
            self.assertEqual(source, (-d, 0))
            self.assertEqual(output, (-d - 1, 1))
            source = cofiber_window(source, source)
            output = cofiber_window(output, output)
        self.assertEqual(cofiber_window((3, 7), (-4, 1)), (-4, 6))

    def test_shift_is_cohomological(self):
        self.assertEqual(shift_window((-3, 0), -10), (7, 10))
        self.assertEqual(shift_window((-3, 0), 10), (-13, -10))
        self.assertEqual(cell_windows(3, 10)["output"], (6, 11))

    def test_closed_quadratic_depth_schedule(self):
        schedule = PolynomialDepthAffineGap((0, 1, 1), 1, 4)
        for n in (0, 1, 9, 10**4, 10**30):
            depth, placement = schedule.at(n)
            self.assertEqual(depth, n*n + n)
            self.assertEqual(placement, n*n + 2*n + 4)
            self.assertEqual(cell_windows(depth, placement)["input"][0], n + 4)
            self.assertEqual(cell_windows(depth, placement)["output"][0], n + 3)

    def test_exact_stabilization_modulus_including_negative_intercepts(self):
        for slope in (1, 2, 7, 101):
            for intercept in (-100, -1, 0, 4, 100):
                schedule = PolynomialDepthAffineGap((2, 0, 7), slope, intercept)
                for r in (-1000, -1, 0, 1, 999, 10**25):
                    n = schedule.stabilization_stage(r)
                    self.assertGreaterEqual(slope*n + intercept - 1, r+1)
                    if n:
                        self.assertLess(slope*(n-1) + intercept - 1, r+1)

    def test_nonconvergent_slope_rejected(self):
        for slope in (0, -1, -100):
            with self.assertRaises(ValueError):
                PolynomialDepthAffineGap((0, 1), slope, 4)

    def test_strict_scalar_and_interval_validation(self):
        for value in (True, False, 1.0, "1"):
            with self.assertRaises(ValueError):
                cell_windows(value, 2)
            with self.assertRaises(ValueError):
                PolynomialDepthAffineGap((0, 1), value, 4)
        for coefficients in ((), (0, -1), (True,), [0, 1]):
            with self.assertRaises(ValueError):
                PolynomialDepthAffineGap(coefficients, 1, 4)
        with self.assertRaises(ValueError):
            cell_windows(-1, 0)
        with self.assertRaises(ValueError):
            shift_window((2, 1), 0)

    def test_finite_stage_envelope_recursion(self):
        self.assertEqual(stage_depths(0, (0, 2, 6, 12)), (0, 1, 3, 7, 13))
        self.assertEqual(stage_depths(8, (0, 0, 0)), (8, 9, 10, 11))

    def test_diagonal_birth_hostile(self):
        for n in range(30):
            now = diagonal_births(n, n+2)
            later = diagonal_births(n+1, n+2)
            self.assertFalse(now[n])
            self.assertTrue(later[n])
            self.assertEqual(now[:n], later[:n])
        # No finite stage catches every all-index birth; finite data is a shadow.

    def test_any_finite_good_prefix_can_have_bad_tail(self):
        for last in (0, 1, 17, 1000):
            self.assertEqual(deceptive_gap(last, last), last+4)
            self.assertEqual(deceptive_gap(last+1, last), 0)
            self.assertEqual(deceptive_gap(last+10**6, last), 0)

    def test_each_guard_is_required_and_abstention_is_not_negative_proof(self):
        names = ("uniform_over_family", "actual_cells_supplied", "input_tail_proved",
                 "output_tail_proved", "finite_stage_exchange_proved")
        good = {name: True for name in names}
        self.assertEqual(convergence_guard(**good)["decision"], "conditional proof applies")
        for name in names:
            bad = {**good, name: False}
            result = convergence_guard(**bad)
            self.assertEqual(result["decision"], "abstain")
            self.assertEqual(result["outer_defect"], "undecided")
            self.assertEqual(result["automatic_promotions"], 0)
            self.assertFalse(result["guards_mathematically_validated_by_code"])
        with self.assertRaises(ValueError):
            convergence_guard(**{**good, "input_tail_proved": 1})

    def test_receipt_keeps_authority_boundary(self):
        receipt = build()
        self.assertFalse(receipt["native_solid_category_evaluator"])
        self.assertFalse(receipt["solid_Tor_amplitude_inferred"])
        self.assertFalse(receipt["nonzero_outer_defect_constructed"])
        self.assertEqual(receipt["automatic_promotions"], 0)

    def test_finite_formal_dual_shift_orientation(self):
        self.assertEqual(formal_dual_support(-10, -2), (2, 10))
        self.assertEqual(formal_dual_support(7, 10**20), (-10**20, -7))
        self.assertEqual(formal_dual_support(-2, 9), (-9, 2))
        with self.assertRaises(ValueError):
            formal_dual_support(3, 2)

    def test_two_dual_fiber_steps_do_not_depend_on_amplitude(self):
        self.assertEqual(dual_syzygy_depths(2), (0, 1, 2))
        self.assertEqual(dual_syzygy_depths(0), (0,))
        with self.assertRaises(ValueError):
            dual_syzygy_depths(True)
        # This does not determine the global dimension of any ring.

    def test_independent_and_diagonal_index_distinction(self):
        result = independent_stage_choice((0, 2, 17, 1000))
        self.assertEqual(result["independent_choice"], (0, 2, 17, 1000))
        self.assertEqual(result["smallest_diagonal_choice_for_this_finite_set"], 1000)
        self.assertFalse(result["finite_max_extends_to_infinite_index_sets"])
        for diagonal_stage in (0, 1, 17, 1000):
            # For the all-index threshold i+1, coordinate i=n defeats diagonal n.
            next_threshold = diagonal_stage + 1
            self.assertGreater(next_threshold, diagonal_stage)
        with self.assertRaises(ValueError):
            independent_stage_choice((True,))


if __name__ == "__main__":
    unittest.main()
