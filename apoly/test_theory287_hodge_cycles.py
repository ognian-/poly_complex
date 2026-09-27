import unittest
import sympy as sp
from theory287_hodge import stratum_checks, e1_terms, nearby_checks, hodge_guard_checks
from theory287_cycles import homogeneous_homotopy_checks, face_inventory, signed_chain_checks


class Theory287HodgeCyclesTests(unittest.TestCase):
    def test_full_projector_cosets(self):
        result = stratum_checks()
        self.assertEqual(result["scalar_coset_differences"]["sigma"], [2, 2, 0, 2])
        self.assertEqual(result["scalar_coset_differences"]["eta"], [2, 2, 6, 0])

    def test_toric_intersections_do_not_invent_a_triple(self):
        rows = stratum_checks()["purely_toric_strata_at_one_quotient"]
        absent = {tuple(row["rays"]) for row in rows if not row["nonempty"]}
        self.assertEqual(absent, {("v1", "v3"), ("v1", "v2", "v3")})

    def test_incoming_component_slot_source(self):
        incoming = e1_terms(-1, 4)
        self.assertEqual([(row["components"], row["cohomological_degree"])
                          for row in incoming], [(2, 2), (4, 0)])

    def test_middle_higher_strata_retained(self):
        self.assertEqual([row["components"] for row in e1_terms(0, 4)], [1, 3, 5])

    def test_rank_agreement_is_not_a_survival_proof(self):
        result = nearby_checks()
        self.assertEqual(result["rank_only_hostile_middle_dimension"], 2)
        self.assertEqual(result["rank_only_hostile_E2_dimension"], 0)

    def test_contraction_and_nearby_have_different_kernels(self):
        result = nearby_checks()
        self.assertEqual(result["central_contraction_on_same_pair"]["kernel_dimension"], 2)
        self.assertEqual(result["comparison_on_named_pair"]["kernel_dimension"], 0)

    def test_limiting_hodge_type_does_not_persist_automatically(self):
        result = hodge_guard_checks()
        self.assertEqual(result["rational_vector_pairing"], "-2*t")
        self.assertFalse(result["nearby_same_rational_vector_Hodge"])

    def test_third_cube_endpoint_equations(self):
        result = homogeneous_homotopy_checks()
        self.assertEqual(result["translation_jacobian"], 1)
        self.assertEqual(set(result["r_face_equations"]),
                         {"Gamma_u", "Gamma_y", "W1", "W2_y", "W2"})

    def test_all_26_faces_including_infinity(self):
        result = face_inventory()
        self.assertEqual((result["total"], result["without_r"], result["with_r"]), (26, 8, 18))
        self.assertEqual(sum(row["face_codimension"] == 3 for row in result["faces"]), 8)

    def test_vertical_face_orders_remain_two(self):
        self.assertEqual(face_inventory()["vertical_orders"], [2, 2, 2])

    def test_boundary_movement_orientation(self):
        result = signed_chain_checks()
        self.assertEqual(result["boundary_T_Z"], {"Z_plus": 1, "Z_old": -1})
        self.assertEqual(result["raw_boundary_H"]["B_old"], 1)
        self.assertEqual(result["raw_boundary_H"]["B_plus"], -1)

    def test_old_defects_and_distinct_relative_domains(self):
        result = signed_chain_checks()
        self.assertEqual(result["old_vertical_residual"], -6)
        self.assertEqual(result["homotopy_vertical_residual"], -6)
        self.assertEqual(result["old_nonadmissible_flat_fibre"]["s_infinity_face_surface"], 2)
        self.assertEqual(result["old_nonadmissible_flat_fibre"]["w_zero_face_surface"], 1)
        self.assertNotEqual(result["comparison_relative_base"], result["corrected_family_relative_base"])


if __name__ == "__main__":
    unittest.main()
