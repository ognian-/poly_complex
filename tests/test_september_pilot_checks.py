from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from september_pilot_checks import (check_02778, check_matrix_mechanisms,
                                    check_commutator_encoding_and_witness,
                                    check_divisor_pair_controls,
                                    check_lefschetz_characteristic_controls,
                                    check_colon_variable_controls)


class SeptemberLocalChecks(unittest.TestCase):
    def test_same_graded_profile_different_lefschetz_ranks(self):
        result = check_lefschetz_characteristic_controls()
        self.assertEqual(result["two_variable_graded_dimensions"], [1, 2, 1])
        self.assertEqual(result["adjacent_ranks_by_characteristic"],
                         {"2": [1, 1], "3": [1, 1]})
        self.assertEqual(result["square_ranks_by_characteristic"], {"2": 0, "3": 1})
        self.assertEqual(result["three_variable_middle_ranks"], {"2": 2, "3": 3})
        self.assertEqual(result["automatic_promotions"], 0)

    def test_variable_tests_do_not_replace_full_colon_generators(self):
        result = check_colon_variable_controls()
        self.assertEqual(result["lost_generator"], [0, 2])
        self.assertFalse(result["hostile_is_edge_ideal"])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_divisor_identity_does_not_certify_inverse_sampler(self):
        result = check_divisor_pair_controls()
        self.assertEqual(result["positive"]["minimum_defect"], 1)
        self.assertEqual(result["accepted_invalid"]["minimum_defect"], 0)
        self.assertEqual(result["N8_accepted_candidates"], [5])
        self.assertEqual(result["empty_acceptance_windows_N4_to_300"],
                         [4, 6, 9, 10, 18, 25])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_complete_source_fiber_and_height_certificate(self):
        result = check_02778()
        self.assertEqual(len(result["fiber_monomials"]), 5)
        self.assertEqual(sorted(map(len, result["components"])), [1, 4])
        self.assertEqual(result["Pstar_decompositions"], [])
        self.assertTrue(all(value == 0 for value in result["height_sum"].values()))
        self.assertEqual(result["automatic_promotions"], 0)

    def test_commutator_transverse_witness_and_characteristic_guard(self):
        result = check_commutator_encoding_and_witness()
        self.assertEqual(result["matrix_pair_cases"], 6561)
        self.assertEqual(result["inherited_rank"], 2)
        self.assertEqual(result["zero_padding_rank"], 0)
        self.assertEqual(result["transverse_extension_rank"], 2)
        self.assertEqual(result["characteristic_two_image"], [0, 0, 0])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_exact_matrix_hessian_and_compression_controls(self):
        result = check_matrix_mechanisms()
        self.assertEqual(result["real_two_by_one_hessian_cases"], 81)
        self.assertEqual(result["repeated_singular_value_control"], 10)
        self.assertEqual(result["zero_limit_hostile_hessian"], 0)
        self.assertEqual(result["compression_of_swap"], 0)
        self.assertEqual(result["compression_of_swap_squared"], 1)
        self.assertEqual(result["automatic_promotions"], 0)
