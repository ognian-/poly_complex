from fractions import Fraction as Q
from itertools import combinations
import unittest

import theory348_integral as native
import theory349_integral as period
import theory359_work2 as work
import theory358_flow as old_flow


class ChangedStarInputs(unittest.TestCase):
    def check(self, packet):
        result = work.receive_star(packet)
        f = old_flow.decode(3, result["input_cochain"])
        g = old_flow.decode(3, result["output_cochain"])
        h = work.decode_derived(2, result["coboundary_primitive"])
        integer = old_flow.decode(3, result["integral_correction"], integral=True)
        self.assertEqual(g, native.add((f, 1), (period.arithmetic_delta(2, h), 1), (integer, 1)))
        before, after = period.periods(f), period.periods(g)
        self.assertEqual(len(before), 85)
        self.assertTrue(all((after[label]-v).denominator == 1 for label, v in before.items()))
        total = sum(old_flow.decode(3, packet["amplitudes"]).values(), Q(0))
        self.assertEqual(native.inf_norm(g), total/8)
        cycle = old_flow.decode(3, result["lower_cycle"], integral=True)
        self.assertEqual(native.boundary(3, cycle), {})
        self.assertEqual(sum(abs(v) for v in cycle.values()), 8)
        self.assertEqual(abs(period.centered(native.evaluate(f, cycle))), total)
        return result

    def test_changed_dense_three_phase_input(self):
        self.check(work.star_packet())

    def test_all81_multi_edge_stars_and_both_orientations(self):
        for root in range(81):
            addresses = sorted(work.star(root))
            for orientation in (-1, 1):
                self.check(work.star_packet(root, {addresses[1]: Q(1, 11), addresses[6]: Q(2, 13)},
                                            dense=False, orientation=orientation))

    def test_full_eight_edge_centered_wall(self):
        for root in (0, 39, 80):
            self.check(work.star_packet(root, {a: Q(1, 16) for a in work.star(root)}, dense=True))

    def test_star_deck_transport(self):
        packet = work.star_packet(7, dense=False)
        result = self.check(packet)
        shift = (1, 2, 0, 1)
        def translated(degree, chain):
            out = {}
            for a, value in chain.items():
                vertex, axes = native.decode_cell(degree, a)
                moved = tuple((v+s) % 3 for v, s in zip(vertex, shift))
                out[native.cell_address(moved, axes)] = value
            return out
        amplitudes = translated(3, old_flow.decode(3, packet["amplitudes"]))
        root_vertex = native.VERTICES[packet["root"]]
        new_root = native.cubical.VERTEX_INDEX[tuple((v+s) % 3 for v, s in zip(root_vertex, shift))]
        moved = self.check(work.star_packet(new_root, amplitudes, dense=False))
        self.assertEqual(old_flow.decode(3, moved["output_cochain"]),
                         translated(3, old_flow.decode(3, result["output_cochain"])))

    def test_sign_nonstar_overwall_and_oneedge_rejected(self):
        a = sorted(work.star(0))
        cases = [{a[0]: Q(-1, 10), a[1]: Q(1, 10)},
                 {a[0]: Q(3, 10), a[1]: Q(3, 10)},
                 {a[0]: Q(1, 10)}, {a[0]: Q(1, 10), 323: Q(1, 10)}]
        for amplitudes in cases:
            packet = work.star_packet(0, {a[0]: Q(1, 10), a[1]: Q(1, 10)}, dense=False)
            packet["amplitudes"] = old_flow.encode(amplitudes)
            with self.assertRaisesRegex(ValueError, "aligned incident"):
                work.receive_star(packet)

    def test_unrelated_period_and_false_authority_rejected(self):
        packet = work.star_packet(dense=False)
        packet["input_cochain"].append([323, "1/17"])
        with self.assertRaisesRegex(ValueError, "outside proved"):
            work.receive_star(packet)
        for key, value in [("automatic_promotions", True), ("orientation", True),
                           ("given_integer_cochain", [[0, "1/2"]])]:
            packet = work.star_packet(dense=False)
            packet[key] = value
            with self.assertRaises(ValueError):
                work.receive_star(packet)

    def test_actual_guard_omission_counterexamples(self):
        result = work.hostile_corrections()
        self.assertEqual(result["opposite_sign"]["actual_feasible_norm"], "17/720")
        self.assertLess(Q(result["opposite_sign"]["actual_feasible_norm"]), Q(1, 40))
        self.assertEqual(result["beyond_total_wall"]["actual_feasible_norm"], "55/162")
        self.assertLess(Q(result["beyond_total_wall"]["actual_feasible_norm"]), Q(1, 2))


class ChosenHigherComparison(unittest.TestCase):
    def test_laurent_subdivision_and_nonzero_higher_sphere(self):
        result = work.higher_comparison()
        self.assertEqual(result["source_original_pi1"], "F14")
        self.assertEqual(result["chosen_quotient_pi1"], "Z4")
        self.assertEqual(result["subdivision_columns_checked"], 15)
        self.assertEqual(len(result["triple_relations"]), 4)
        self.assertEqual(len(result["degree4_relation"]), 8)
        kernel = result["chosen_kernel_abelianization"]
        self.assertEqual(len(kernel["actual_based_loops_at_vertex29"]), 14)
        self.assertEqual(len(kernel["commutator_generators"]), 6)
        self.assertEqual(len(kernel["killed_loop_generators"]), 10)
        self.assertEqual(kernel["fraction_field_rank"], 13)
        self.assertTrue(result["induced_pi3_universal_cover_chain"])
        self.assertEqual(result["induced_pi3_ordinary_chain"], [])
        self.assertEqual(result["original_target_C4_added"], 0)
        self.assertEqual(result["finite_integral_filtered_kernel"]["dimensions"], [70, 140, 90, 20, 1])
        self.assertEqual(result["finite_integral_filtered_kernel"]["literal_y_basis_homotopy_checks"], 321)
        self.assertEqual(result["finite_integral_filtered_kernel"]["literal_T_basis_homotopy_checks"], 321)
        self.assertEqual(result["finite_integral_filtered_kernel"]["finite_native_deck_chain_map_checks"], 251)

    def test_all_native_deck_wrap_columns(self):
        # New universal-cover receiver changes the dependency: check every
        # native column against its actual ordinary incidence augmentation.
        count = 0
        for degree in range(1, 5):
            receiver = native.COMPLETED if degree == 4 else native.RETAINED
            for address in range(native.CELL_COUNTS[degree]):
                one = {(address, (1, -1, 2, 0)): 1}
                boundary = work.native_cover_boundary(degree, one)
                self.assertEqual(work.augment(boundary), native.boundary(degree, {address: 1}, receiver))
                if degree > 1:
                    self.assertEqual(work.native_cover_boundary(degree-1, boundary), {})
                count += 1
        self.assertEqual(count, 1215)

    def test_ordered_relation_cannot_be_replaced_by_augmentation(self):
        for axes in combinations(range(4), 3):
            relation = work.minimal_boundary(axes)
            self.assertTrue(relation)
            self.assertEqual(work.augment(relation), {})
            self.assertEqual(work.minimal_differential(relation), {})
        for filtration in (0, 1, 2, 3, 5):
            work.higher_comparison(filtration)


if __name__ == "__main__":
    unittest.main()
