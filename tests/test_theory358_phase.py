import unittest
from fractions import Fraction as Q
from itertools import product

import theory358_phase as phase


class ActualPhaseConstruction(unittest.TestCase):
    def test_actual_point_and_addressed_endpoint(self):
        p = phase.receive_packet(phase.fixture())["analysis"]["result"]["construction"]
        self.assertTrue(p["affine_equation_exact"])
        self.assertEqual(p["endpoint_turns"], ["1/6", "5/6", "0", "0"])
        self.assertEqual(p["native_endpoint"], {
            "degree": 2, "address": 161, "origin": [0, 2, 2, 2],
            "axes": [2, 3], "local_coordinates": ["1/2", "1/2"]})
        self.assertEqual(p["original_C4_added"], 0)
        self.assertFalse(p["homotopy_inverse_supplied"])

    def test_all_deck_elements_act_on_actual_affine_points(self):
        theta = tuple(Q(a) for a in phase.fixture()["phase_turns"])
        start, _ = phase.phase_retract(theta)
        for shift in product(range(3), repeat=4):
            moved = tuple(phase.modulo(a+Q(k, 3)) for a, k in zip(theta, shift))
            packet = phase.fixture()
            packet["phase_turns"] = [str(a) for a in moved]
            output = phase.receive_packet(packet)["analysis"]["result"]["construction"]
            self.assertEqual(output["endpoint_turns"],
                             [str(phase.modulo(a+Q(k, 3))) for a, k in zip(start, shift)])
            self.assertEqual(output["native_endpoint"]["origin"],
                             [(v+k) % 3 for v, k in zip((0, 2, 2, 2), shift)])

    def test_phase_homotopy_never_hits_deleted_centres(self):
        theta = tuple(Q(a) for a in phase.fixture()["phase_turns"])
        for n in range(13):
            moved, _ = phase.phase_retract(theta, Q(n, 12))
            _, radius = phase.phase_retract(moved)
            self.assertGreaterEqual(radius, Q(1, 9))
        self.assertEqual(phase.phase_retract(theta, Q(0))[0], theta)

    def test_wall_gluing_is_literal_identity(self):
        p = phase.fixture()
        p["phase_turns"] = ["1/6", "1/6", "0", "0"]
        p["cubed_moduli"] = ["3/2", "3/2", "1", "1"]
        output = phase.receive_packet(p)["analysis"]["result"]["construction"]
        self.assertEqual(output["endpoint_turns"], p["phase_turns"])

    def test_changed_actual_equation_rejected(self):
        p = phase.fixture()
        p["cubed_moduli"][0] = "4"
        with self.assertRaisesRegex(ValueError, "literal point fails"):
            phase.receive_packet(p)

    def test_excluded_positive_cube_phases_rejected(self):
        p = phase.fixture()
        p["phase_turns"] = ["0", "1/3", "2/3", "0"]
        with self.assertRaisesRegex(ValueError, "literal point fails"):
            phase.receive_packet(p)
        with self.assertRaisesRegex(ValueError, "excluded"):
            phase.phase_retract((Q(0),)*4)

    def test_strict_coefficient_and_authority_guards(self):
        for key, value in [("automatic_promotions", False), ("automatic_promotions", 1),
                           ("time", "2"), ("cubed_moduli", ["0", "3", "1", "1"])]:
            p = phase.fixture()
            p[key] = value
            with self.assertRaises(ValueError):
                phase.receive_packet(p)

    def test_torus_interior_is_not_native_three_cell(self):
        with self.assertRaisesRegex(ValueError, "outside native"):
            phase.addressed_point((Q(0),)*4)

    def test_literal_native_cellular_singular_chain_square(self):
        count = 0
        for degree in range(1, 4):
            for address in range(phase.native.CELL_COUNTS[degree]):
                chain = {address: 1}
                lhs = phase.singular_boundary(phase.cellular_triangulation(degree, chain))
                rhs = phase.cellular_triangulation(
                    degree-1, phase.native.boundary(degree, chain, phase.native.RETAINED))
                self.assertEqual(lhs, rhs)
                count += 1
        self.assertEqual(count, 1134)

    def test_native_top_basis_has_literal_geometric_cycles(self):
        for chain in phase.native.top_basis().values():
            self.assertEqual(phase.singular_boundary(
                phase.cellular_triangulation(3, chain)), {})

    def test_independent_vertex_wrapping_loses_actual_edge(self):
        edge = tuple((Q(5, 6)+Q(k, 3), Q(1, 6), Q(1, 6), Q(1, 6))
                     for k in range(2))
        self.assertEqual(phase.simplex_key(edge), edge)
        incorrectly_wrapped = tuple(tuple(phase.modulo(a) for a in v) for v in edge)
        self.assertNotEqual(phase.simplex_key(edge), phase.simplex_key(incorrectly_wrapped))

    def test_retained_four_cell_not_triangulated(self):
        with self.assertRaises(ValueError):
            phase.cellular_triangulation(4, {0: 1})


if __name__ == "__main__":
    unittest.main()
