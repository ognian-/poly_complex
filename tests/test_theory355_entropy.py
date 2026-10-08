"""Independent native reconstructions and entropy-specific hostile guards."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
import unittest

import theory355_entropy as n


VERTICES = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(VERTICES)}


def independent_shift(index, vertex):
    return INDEX[tuple((x+y) % 3 for x, y in zip(VERTICES[index], vertex))]


def independent_ad(vertex, matrix):
    return {(independent_shift(i, vertex), independent_shift(j, vertex)): c
            for (i, j), c in matrix.items()}


def independent_average(matrix):
    result = {}
    for vertex in VERTICES:
        for ij, c in independent_ad(vertex, matrix).items():
            result[ij] = result.get(ij, n.ZERO)+c/81
    return {ij: c for ij, c in result.items() if c}


def independent_trace(matrix):
    return sum((matrix.get((i, i), n.ZERO) for i in range(81)), n.ZERO)/81


def independent_product(a, b):
    result = {}
    for (i, k), c in a.items():
        for (kk, j), d in b.items():
            if k == kk:
                result[i, j] = result.get((i, j), n.ZERO)+c*d
    return {ij: c for ij, c in result.items() if c}


def independent_character(chi, vertex):
    power = sum(x*y for x, y in zip(chi, vertex)) % 3
    return (n.ONE, n.Q(0, 1), n.Q(-1, -1))[power]


def add_scaled(result, matrix, scale):
    result = dict(result)
    for ij, c in matrix.items():
        result[ij] = result.get(ij, n.ZERO)+c*scale
        if not result[ij]:
            del result[ij]
    return result


class FixedAlgebraEntropy(unittest.TestCase):
    def test_actual_density_normalized_trace_and_noncommutative_entries(self):
        data = n.density(n.factor_fixture())
        expected = {(i, i): n.Q(F(81, 83)) for i in range(81)}
        expected[0, 0] = expected[1, 1] = n.Q(F(162, 83))
        expected[0, 1] = n.Q(F(81, 83))*n.Q(-1, -1)
        expected[1, 0] = n.Q(0, F(81, 83))
        self.assertEqual(data["rho"], expected)
        self.assertEqual(data["normalization"], F(83, 81))
        self.assertEqual(data["rho_rank"], 81)
        self.assertEqual(independent_trace(expected), n.ONE)
        self.assertNotEqual(independent_ad((0, 0, 0, 1), expected), expected)

    def test_expectation_is_independent_all81_average_and_fixed(self):
        data = n.density(n.factor_fixture())
        averaged = independent_average(data["rho"])
        self.assertEqual(n.expectation(data["rho"]), averaged)
        expected = n.identity()
        for i in range(81):
            expected[independent_shift(i, (0, 0, 0, 1)), i] = n.Q(0, F(1, 83))
            expected[independent_shift(i, (0, 0, 0, 2)), i] = n.Q(F(-1, 83), F(-1, 83))
        self.assertEqual(averaged, expected)
        self.assertEqual(n.expectation(averaged), averaged)
        self.assertEqual(independent_trace(averaged), n.ONE)
        for vertex in VERTICES:
            self.assertEqual(independent_ad(vertex, averaged), averaged)

    def test_actual_expectation_bimodule_and_trace_pairing(self):
        x = {(0, 1): n.Q(1, 2), (5, 12): n.Q(F(1, 3)), (6, 6): n.Q(2)}
        a = {(independent_shift(i, (2, 0, 1, 0)), i): n.ONE for i in range(81)}
        b = {(independent_shift(i, (0, 1, 0, 2)), i): n.ONE for i in range(81)}
        self.assertEqual(n.expectation(independent_product(independent_product(a, x), b)),
                         independent_product(independent_product(a, n.expectation(x)), b))
        self.assertEqual(independent_trace(independent_product(n.expectation(x), a)),
                         independent_trace(independent_product(x, a)))

    def test_character_spectrum_on_actual_expectation_matrix(self):
        data = n.density(n.factor_fixture())
        self.assertEqual(Counter(e["eigenvalue"] for e in data["fourier"]),
                         Counter({F(85, 83): 27, F(82, 83): 54}))
        by_row = {}
        for (i, j), c in data["sigma"].items():
            by_row.setdefault(i, []).append((j, c))
        for record in data["fourier"]:
            chi, eigen = record["character"], record["eigenvalue"]
            for i in range(81):
                applied = sum((c*independent_character(chi, VERTICES[j])
                               for j, c in by_row.get(i, [])), n.ZERO)
                self.assertEqual(applied, eigen*independent_character(chi, VERTICES[i]))

    def test_exact_Gram_positivity_identity_and_sparse_rank(self):
        factor = dict(kind="gram-plus-identity", columns=3, epsilon="0",
            entries=[[0, 0, ["1", "1"]], [1, 0, ["2", "-1"]],
                     [0, 1, ["2", "2"]], [1, 1, ["4", "-2"]],
                     [2, 2, ["1/3", "2/5"]]])
        data = n.density(factor)
        self.assertEqual(data["rho_rank"], 2)  # second column exactly twice first
        vector = {0: n.Q(2, -1), 1: n.Q(F(1, 2), F(-1, 3)), 2: n.ONE}
        left = sum((vector[i].conjugate()*c*vector[j]
                    for (i, j), c in data["rho"].items()), n.ZERO)
        right = n.ZERO
        for column in data["factor_columns"]:
            amplitude = sum((c.conjugate()*vector.get(i, n.ZERO)
                             for i, c in column.items()), n.ZERO)
            right += amplitude.conjugate()*amplitude/data["normalization"]
        self.assertEqual(left, right)
        self.assertEqual(left.b, 0)
        self.assertGreater(left.a, 0)

    def test_rank_one_symbolic_log_projection_and_exact_production(self):
        data = n.density(n.factor_fixture())
        b = {0: n.ONE, 1: n.Q(0, 1)}
        p = {(i, j): c*d.conjugate()/2 for i, c in b.items() for j, d in b.items()}
        self.assertEqual(independent_product(p, p), p)
        self.assertEqual(independent_trace(p), n.Q(F(1, 81)))
        high, low = data["rho_functional"]["high_eigenvalue"], data["rho_functional"]["low_eigenvalue"]
        self.assertEqual((high, low), (F(243, 83), F(81, 83)))
        self.assertEqual(data["rho"], add_scaled(n.clock.xscale(low, n.identity()), p, high-low))
        receipt = n.faithful_witness_production(data)
        self.assertEqual(receipt["log_ratio"], 3)
        self.assertEqual(receipt["production_Psi_coefficients"],
                         [F(7, 2241), F(2, 249), F(20, 2241), F(8, 2241)])
        for record in receipt["terms"]:
            vertex = record["vertex"]
            shifted_p = independent_ad(vertex, p)
            overlap = 81*independent_trace(independent_product(shifted_p, p))
            expected_overlap = F(1, 4) if vertex in ((0, 0, 0, 1), (0, 0, 0, 2)) else F(0)
            self.assertEqual(overlap, n.Q(expected_overlap))
            self.assertEqual(record["relative_entropy_log_ratio_coefficient"],
                             F(2, 83)*(1-expected_overlap))

    def test_rate_minimum_coefficients_and_rational_integral_certificate(self):
        receipt = n.rate_receipt()
        self.assertEqual(n.MIN_RATE_PSI, (F(4, 81), F(-6, 81), F(4, 81), F(-1, 81)))
        self.assertEqual(n.DOEBLIN_PSI, (4, -6, 4, -1))
        minimum = [r for r in receipt["off_identity_rates"] if r["Hamming_weight"] == 4]
        self.assertEqual(len(minimum), 16)
        self.assertTrue(all(r["Psi_coefficients"] == n.MIN_RATE_PSI for r in minimum))
        endpoint = F(1, 2)
        integral = endpoint-endpoint**2/2-F(8, 9)*endpoint**3
        self.assertEqual(integral/4, F(19, 288))
        self.assertEqual(n.RATE_LOWER, F(45619, 95551488))
        self.assertEqual(n.DECAY_LOWER, F(45619, 1179648))
        self.assertGreater(1+3+F(9, 2), 8)
        self.assertEqual(81*n.RATE_LOWER, n.DECAY_LOWER)
        self.assertTrue(receipt["identity_rate_integral_diverges"])
        self.assertEqual(len(receipt["off_identity_rates"]), 80)

    def test_dephasing_residual_generator_identity_on_actual_matrices(self):
        rho = n.density(n.factor_fixture())["rho"]
        sigma = independent_average(rho)
        for s in range(1, 5):
            actual, residual = {}, {}
            for vertex in VERTICES[1:]:
                moved = independent_ad(vertex, rho)
                difference = add_scaled(moved, rho, -1)
                q_coefficient = -n.clock.projector_kernel(s, vertex)
                actual = add_scaled(actual, difference, q_coefficient)
                residual = add_scaled(residual, difference, q_coefficient-n.MIN_RATE_PSI[s-1])
            dephasing = add_scaled(sigma, rho, -1)
            reconstructed = add_scaled(residual, dephasing, n.DOEBLIN_PSI[s-1])
            self.assertEqual(actual, reconstructed)
            self.assertEqual(independent_trace(actual), n.ZERO)

    def test_rank_deficient_reference_support_and_positive_time_log_guards(self):
        packet = n.fixture("entropy-dissipation")
        packet["factor"]["epsilon"] = "0"
        for u, expected in (("0", False), ("1/1000000", True), ("64", True)):
            packet["u"] = u
            result = n.receive_packet(packet)["analysis"]["result"]["construction"]
            self.assertEqual(result["density"]["rho_rank"], 1)
            self.assertEqual(result["density"]["E_rho_rank"], 81)
            self.assertEqual(result["dissipation"]["log_formula_admitted_at_supplied_time"], expected)
            self.assertTrue(result["relative_entropy"]["finite_for_every_admitted_density"])
            self.assertIsNone(result["dissipation"]["initial_witness"])

    def test_proper_fixed_support_keeps_Tr81_normalization(self):
        chi = (1, 0, 2, 1)
        factor = dict(kind="gram-plus-identity", columns=1, epsilon="0",
            entries=[[i, 0, n.clock.encode(independent_character(chi, v))]
                     for i, v in enumerate(VERTICES)])
        data = n.density(factor)
        self.assertEqual(data["rho_rank"], 1)
        self.assertEqual(data["sigma_rank"], 1)
        self.assertEqual(data["rho"], data["sigma"])
        self.assertEqual(data["normalization"], 1)
        self.assertEqual(Counter(r["eigenvalue"] for r in data["fourier"]), Counter({F(81): 1, F(0): 80}))
        self.assertEqual(independent_trace(data["rho"]), n.ONE)
        self.assertTrue(data["faithful_on_sigma_support"])
        self.assertTrue(n.dissipation(data, F(0))["log_formula_admitted_at_supplied_time"])
        self.assertEqual(n.symbolic_entropy(data)["value"], "0")

    def test_faithful_nonscalar_fixed_hostile_and_primitive_cast(self):
        data = n.density(n.fixed_factor_fixture())
        self.assertEqual(data["rho_rank"], 81)
        self.assertNotEqual(data["rho"], n.identity())
        self.assertEqual(data["rho"], independent_average(data["rho"]))
        self.assertEqual(Counter(e["eigenvalue"] for e in data["fourier"]),
                         Counter({F(9, 5): 27, F(3, 5): 54}))
        hostile = n.nonprimitive_hostile()
        self.assertTrue(hostile["scalar_entropy_D_rho_I_positive"])
        self.assertTrue(hostile["relative_entropy_to_E_exact_zero"])
        packet = n.fixture("relative-entropy"); packet["reference"] = "scalar-I"
        with self.assertRaises(ValueError):
            n.receive_packet(packet)

    def test_all_modes_json_native_parent_and_zero_endpoint(self):
        for mode in n.MODES:
            packet = n.fixture(mode)
            received = n.receive_packet(packet)
            round_trip = json.loads(json.dumps(received))
            self.assertEqual(round_trip, received)
            result = received["analysis"]["result"]
            self.assertEqual(result["output_sort"], n.OUTPUT_SORT)
            self.assertEqual(result["automatic_promotions"], 0)
            self.assertFalse(result["numerical_Gamma_evaluation"])
            self.assertFalse(result["matrix_log_numerical_evaluation"])
            self.assertFalse(result["normalized_diffuse_RDIC_entropy_closure"])
            self.assertFalse(result["formal_verification"])
            if mode != "nonprimitive-hostile":
                self.assertEqual(result["construction"]["native_parent_input"], n.clock.fixture("quantum-channel"))
        packet = n.fixture("entropy-decay"); packet["u"] = "0"
        result = n.receive_packet(packet)["analysis"]["result"]["construction"]
        self.assertEqual(result["fixed_dimension_at_supplied_single_channel"], 6561)
        self.assertEqual(result["semigroup_fixed_dimension"], 81)
        self.assertEqual(result["decay"]["decay_multiplier"], "1")
        self.assertEqual(result["decay"]["rational_decay_multiplier"], "1")

    def test_strict_native_packet_and_canonical_time_guards(self):
        for field, bad in (("trace", "Tr81"), ("sign", "positive-Laplace"),
                           ("carrier", "M3(C)"), ("automatic_promotions", False),
                           ("branch", "unmatched-Gamma"), ("mode", True)):
            packet = n.fixture(); packet[field] = bad
            with self.assertRaises(ValueError):
                n.receive_packet(packet)
        for bad in (True, 0, 0.0, "0.0", "2/2", "-1", "65", "1/1000001", "1e-3"):
            packet = n.fixture(); packet["u"] = bad
            with self.assertRaises(ValueError):
                n.receive_packet(packet)
        packet = n.fixture(); packet["extra"] = "not-admitted"
        with self.assertRaises(ValueError):
            n.receive_packet(packet)

    def test_factor_allocation_and_coefficient_admission_guards(self):
        mutations = [
            {"columns": True}, {"columns": 82}, {"columns": 0},
            {"epsilon": "-1"}, {"epsilon": 0.0},
            {"entries": [[0, 0, ["1", "0"]]]*257},
            {"entries": [[81, 0, ["1", "0"]]]},
            {"entries": [[True, 0, ["1", "0"]]]},
            {"entries": [[0, 1, ["1", "0"]]]},
            {"entries": [[0, 0, ["1", "0"]], [0, 0, ["2", "0"]]]},
            {"entries": [[0, 0, ["0", "0"]]]},
            {"entries": [[0, 0, ["1/1000001", "0"]]]},
            {"entries": [[0, 0, ["2/2", "0"]]]},
            {"entries": [[0, 0, [1.0, "0"]]]},
            {"entries": [], "epsilon": "0"},
        ]
        for mutation in mutations:
            factor = deepcopy(n.factor_fixture()); factor.update(mutation)
            with self.assertRaises(ValueError):
                n.density(factor)
        identity_density = n.density(dict(kind="gram-plus-identity", columns=81, entries=[], epsilon="1"))
        self.assertEqual(identity_density["rho"], n.identity())
        boundary = n.factor_fixture()
        boundary["entries"][0][2] = ["1000000", "1/1000000"]
        self.assertEqual(independent_trace(n.density(boundary)["rho"]), n.ONE)
        packet = n.fixture("nonprimitive-hostile"); packet["factor"]["epsilon"] = "1"
        with self.assertRaises(ValueError):
            n.receive_packet(packet)

    def test_sharp_capacity_and_exact_entangled_finite_amplification(self):
        capacity = n.capacity_witness()
        self.assertEqual(capacity["relative_entropy"]["value"], "log(81)")
        self.assertEqual(capacity["density"]["rho_rank"], 1)
        self.assertEqual(capacity["density"]["E_rho_rank"], 81)
        witness = n.finite_amplification_witness()
        rho = {(i, j): n.decode_q(c) for i, j, c in witness["actual_rho"]}
        sigma = {(i, j): n.decode_q(c) for i, j, c in witness["actual_E2_rho"]}
        def amplified_shift(address, vertex):
            i, a = divmod(address, 2)
            return 2*independent_shift(i, vertex)+a
        average = {}
        for vertex in VERTICES:
            shifted = {(amplified_shift(i, vertex), amplified_shift(j, vertex)): c
                       for (i, j), c in rho.items()}
            average = add_scaled(average, shifted, F(1, 81))
        self.assertEqual(sigma, average)
        self.assertEqual(independent_product(rho, rho),
                         {ij: 162*c for ij, c in rho.items()})
        self.assertEqual(independent_product(sigma, sigma),
                         {ij: 2*c for ij, c in sigma.items()})
        self.assertEqual(independent_product(sigma, rho),
                         {ij: 2*c for ij, c in rho.items()})
        for matrix in (rho, sigma):
            self.assertEqual(sum((matrix.get((i, i), n.ZERO) for i in range(162)), n.ZERO)/162, n.ONE)
        reduced = {(a, b): sum((rho.get((2*i+a, 2*i+b), n.ZERO)
                                for i in range(81)), n.ZERO)/81
                   for a in range(2) for b in range(2)}
        self.assertEqual(reduced, {(0, 0): n.ONE, (0, 1): n.ZERO,
                                   (1, 0): n.ZERO, (1, 1): n.ONE})
        self.assertEqual(witness["rho_positive_eigenvalue"], 162)
        self.assertEqual(witness["E2_positive_eigenvalue"], 2)
        self.assertEqual(witness["fixed_algebra_dimension"], 324)
        self.assertFalse(witness["native_ancilla_allocation_api"])
        self.assertFalse(witness["infinite_amplification_claimed"])
        packet = n.fixture("entropy-decay")
        result = n.receive_packet(packet)["analysis"]["result"]
        self.assertTrue(result["written_complete_finite_amplification_entropy_bound"])
        self.assertFalse(result["native_ancilla_allocation_api"])
        self.assertEqual(result["construction"]["density"]["rho_rank"], 81)
        packet["ancilla_dimension"] = 2
        with self.assertRaises(ValueError):
            n.receive_packet(packet)


if __name__ == "__main__":
    unittest.main()
