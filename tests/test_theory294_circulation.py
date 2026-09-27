import unittest
from copy import deepcopy
from itertools import product

import sympy as s

from theory294_circulation import (
    polygon, comparison_fold, checked_cells, relative_comparison,
    registered_relative_fibres, fold_spectral, chain_compression,
    square_fold, spectrum, memory_example, common_refinement,
    open_star_history, receipt,
)
from theory293_circulation import path_lifting_condition


class FiniteHodgeTests(unittest.TestCase):
    def test_parallel_directed_routes_not_directed_loop(self):
        for n in (4, 5):
            p = polygon(n)
            self.assertEqual(p["d1"] * p["boundary"], s.zeros(n, 1))
            # Every edge strictly increases vertex number: directed acyclicity.
            self.assertTrue(all(a < b for a, b in p["edges"]))
            self.assertEqual(p["d1"].rank(), n - 1)
            self.assertEqual(set(p["boundary"]), {-1, 1})

    def test_native_cell_kills_exactly_the_cycle_mode(self):
        for n in (4, 5):
            a, b = polygon(n), polygon(n, "native")
            self.assertEqual(a["L1"] * a["boundary"], s.zeros(n, 1))
            self.assertEqual(b["L1"] * b["boundary"], n * b["boundary"])
            self.assertEqual(a["L1"].rank(), n - 1)
            self.assertEqual(b["L1"].rank(), n)
            self.assertEqual(b["L2"], s.Matrix([[n]]))

    def test_exact_spectra(self):
        self.assertEqual(spectrum(polygon(4)["L1"]), {"0": 1, "2": 2, "4": 1})
        self.assertEqual(spectrum(polygon(4, "native")["L1"]), {"2": 2, "4": 2})
        for cell in ("none", "native"):
            x = s.Symbol("x")
            expected = (x if cell == "none" else x - 5) * (x*x - 5*x + 5)**2
            self.assertEqual(s.expand(polygon(5, cell)["L1"].charpoly(x).as_expr() - expected), 0)

    def test_formal_cell_not_inserted(self):
        for n in (4, 5):
            p = polygon(n, "formal")
            self.assertFalse(p["native_comparison"])
            self.assertEqual(p["d2"].cols, 0)
            self.assertEqual(p["L1"], polygon(n)["L1"])

    def test_coefficient_torsion_spectrally_invisible_after_metric_change(self):
        primitive, torsion = polygon(4, "native"), polygon(4, "native", 2, 4)
        self.assertEqual(primitive["L1"], torsion["L1"])
        self.assertEqual(primitive["L2"], torsion["L2"])
        self.assertEqual((primitive["integral_H1"], torsion["integral_H1"]), ("0", "Z/2"))
        self.assertTrue(all(int(x) % 2 == 0 for x in torsion["d2"]))
        self.assertFalse(torsion["native_comparison"])
        self.assertEqual(torsion["d2"] * s.Matrix([s.Rational(1, 2)]), torsion["boundary"])

    def test_bad_coefficient_metric_and_size(self):
        for args in ((6,), (4, "fake"), (4, "native", 0), (4, "native", 1, -1)):
            with self.assertRaises(ValueError):
                polygon(*args)


class HigherLiftTests(unittest.TestCase):
    def test_every_path_lifts_but_relative_comparison_does_not(self):
        for n in (4, 5):
            f = comparison_fold(n)
            self.assertTrue(path_lifting_condition(f["graph"])["all_paths_lift_from_each_start"])
            rows = registered_relative_fibres(f)
            self.assertFalse(rows["all_registered_relative_fibres_inhabited"])
            self.assertEqual(rows["fibres"][0]["native_direct_fillers"], ["alpha:0"])
            self.assertTrue(rows["fibres"][1]["native_pasting_obstructed"])
            self.assertEqual(rows["fibres"][1]["relative_operator_rank"], 1)
            self.assertEqual(rows["fibres"][1]["relative_augmented_rank"], 2)

    def test_actual_native_cell_repairs_prescribed_fibre(self):
        for n in (4, 5):
            r = registered_relative_fibres(comparison_fold(n, True))
            self.assertTrue(r["all_registered_relative_fibres_inhabited"])
            self.assertTrue(all(x["rational_chain_possible"] for x in r["fibres"]))

    def test_formal_cell_rejected(self):
        f = comparison_fold(4, True)
        f["cells"][1]["authority"] = "formal"
        with self.assertRaises(ValueError):
            checked_cells(f)

    def test_wrong_cell_boundary_rejected(self):
        f = comparison_fold()
        f["cells"][0]["lower"] = list(reversed(f["cells"][0]["lower"]))
        with self.assertRaises(ValueError):
            checked_cells(f)

    def test_wrong_quotient_history_rejected(self):
        f = comparison_fold()
        with self.assertRaises(ValueError):
            relative_comparison(f, "alpha", ["e2:0", "e3:0"], ["e0:0", "e1:0"])

    def test_linear_feasibility_not_directed_fill(self):
        f = comparison_fold()
        # Whisker the native comparison by a nontrivial vertical loop. Its
        # cellular boundary is still alpha:0, but it is not a direct generator.
        left = ["v0:0", "v0:1", "e0:0", "e1:0"]
        right = ["v0:0", "v0:1", "e2:0", "e3:0"]
        r = relative_comparison(f, "alpha", left, right)
        self.assertTrue(r["rational_chain_possible"])
        self.assertEqual(r["native_direct_fillers"], [])
        self.assertFalse(r["native_pasting_obstructed"])


class FoldSpectralTests(unittest.TestCase):
    def test_exact_fold_forgets_native_filling(self):
        before, after = square_fold(), square_fold("native")
        self.assertEqual(before["coarse_L1"], s.Matrix([[3, -1], [-1, 3]]))
        self.assertEqual(before["coarse_L1"], after["coarse_L1"])
        self.assertTrue(before["spectral"]["exact_heat_intertwining"])
        self.assertTrue(after["spectral"]["exact_heat_intertwining"])
        self.assertNotEqual(before["source_spectrum"], after["source_spectrum"])

    def test_compression_is_not_intertwining(self):
        r = chain_compression(s.Matrix([[1, 1]]), s.zeros(2, 0), s.eye(1), s.Matrix([1, 0]), s.zeros(0, 0))
        self.assertTrue(r["exact_compressed_Hodge"])
        self.assertFalse(r["spectral"]["exact_heat_intertwining"])
        self.assertEqual(r["spectral"]["second_moment_defect"], s.Matrix([[1]]))

    def test_both_differential_leakage_terms_required(self):
        J = s.Matrix([1, 0])
        lower = chain_compression(s.Matrix([[1], [1]]), s.zeros(1, 0), J, s.eye(1), s.zeros(0, 0))
        upper = chain_compression(s.zeros(0, 1), s.Matrix([[1, 1]]), s.zeros(0, 0), s.eye(1), J)
        self.assertFalse(lower["exact_compressed_Hodge"])
        self.assertFalse(upper["exact_compressed_Hodge"])
        self.assertEqual(lower["compression_Hodge_defect"], s.Matrix([[1]]))
        self.assertEqual(upper["compression_Hodge_defect"], s.Matrix([[1]]))

    def test_all_27_symmetric_integer_controls(self):
        for a, b, c in product((-1, 0, 1), repeat=3):
            L = s.Matrix([[a, b], [b, c]])
            r = fold_spectral(L, s.Matrix([1, 0]))
            self.assertEqual(r["exact_heat_intertwining"], b == 0)
            self.assertEqual(r["second_moment_defect"], s.Matrix([[b*b]]))

    def test_directed_nonnormal_and_inexact_rejected(self):
        for L in (s.Matrix([[1, -1], [0, 0]]), s.Matrix([[1.0, 0], [0, 2]])):
            with self.assertRaises(ValueError):
                fold_spectral(L, s.Matrix([1, 0]))

    def test_nonisometry_rejected(self):
        with self.assertRaises(ValueError):
            fold_spectral(s.eye(2), s.Matrix([1, 1]))

    def test_wrong_receiver_rejected_by_exact_boolean(self):
        r = fold_spectral(s.diag(1, 2), s.Matrix([1, 0]), s.Matrix([[3]]))
        self.assertFalse(r["compression_matches_receiver"])
        self.assertFalse(r["exact_heat_intertwining"])

    def test_memory_retains_coupled_not_decoupled_modes(self):
        r = memory_example()
        self.assertEqual(r["retained_poles"], [1, 3])
        self.assertFalse(r["fold"]["exact_heat_intertwining"])
        self.assertTrue(r["uncoupled_hidden_mode_control"]["exact_heat_intertwining"])
        t = next(iter(r["visible_heat"].free_symbols))
        self.assertEqual(s.diff(r["visible_heat"], t, 2).subs(t, 0), 5)
        self.assertEqual(s.diff(r["naive_heat"], t, 2).subs(t, 0), 4)


class LocalHistoryTests(unittest.TestCase):
    def test_common_refinement(self):
        self.assertEqual(common_refinement([0, s.Rational(1, 3), 1], [0, s.Rational(1, 2), 1]),
                         [0, s.Rational(1, 3), s.Rational(1, 2), 1])
        with self.assertRaises(ValueError):
            common_refinement([0, .5, 1], [0, 1])

    def test_actual_open_star_subordination(self):
        r = open_star_history()
        self.assertEqual(r["common_refinement"], [0, s.Rational(1, 5), s.Rational(1, 4),
                                                  s.Rational(3, 4), s.Rational(4, 5), 1])
        self.assertEqual(len(r["parent_interval_indices"]), 5)

    def test_receipt_authority_boundary(self):
        r = receipt()
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertEqual(r["baseline_commit"], "096b55280bbcbda2765acd6cb04b03d8f07b446e")


if __name__ == "__main__":
    unittest.main()
