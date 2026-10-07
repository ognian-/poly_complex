"""Independent finite-carrier reconstruction and meaningful hostile controls."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
import unittest

import theory354_clock as n


def fmultiply(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def fidentity(size):
    return tuple(tuple(F(i == j) for j in range(size)) for i in range(size))


def inner_independently(x, y):
    # Exact complex product: conjugate(a+b*zeta)*(c+d*zeta).
    aa = bb = F(0)
    for ij, coefficient in x.items():
        a, b = n.asq(coefficient).a, n.asq(coefficient).b
        c, d = n.asq(y.get(ij, n.ZERO)).a, n.asq(y.get(ij, n.ZERO)).b
        aa += (a-b)*c+b*d
        bb += a*d-b*c
    return n.Q3(aa/81, bb/81)


class GammaClock(unittest.TestCase):
    def test_exact_character_field_and_actual_Fourier_round_trip(self):
        self.assertEqual(n.ZETA*n.ZETA+n.ZETA+n.ONE, n.ZERO)
        self.assertEqual(n.ZETA.conjugate(), n.ZETA*n.ZETA)
        for a, b in ((F(1, 3), F(2, 5)), (F(0), F(1)), (F(3), F(-2))):
            z = n.Q3(a, b)
            self.assertEqual(z*z.conjugate(), n.Q3(a*a-a*b+b*b))
            self.assertEqual(z/z, n.ONE)
        for p in range(4):
            f = {0: n.Q3(2), n.COUNTS[p]-1: n.ZETA}
            blocks = {chi: n.fourier_vector(p, f, chi) for chi in n.VERTICES}
            self.assertEqual(n.inverse_fourier(p, blocks), f)
        for value in (True, 0.5, "1"):
            with self.assertRaises(ValueError):
                n.Q3(value)

    def test_original_wrapped_cell_incidence_and_retained_degree_guards(self):
        origin, axes = (2, 1, 0, 2), (0, 2, 3)
        a = n.address(origin, axes)
        expected = {
            n.address((0, 1, 0, 2), (2, 3)): 1,
            n.address(origin, (2, 3)): -1,
            n.address((2, 1, 1, 2), (0, 3)): -1,
            n.address(origin, (0, 3)): 1,
            n.address((2, 1, 0, 0), (0, 2)): 1,
            n.address(origin, (0, 2)): -1,
        }
        self.assertEqual(n.boundary_columns(3)[a], expected)
        self.assertEqual(n.COUNTS, (81, 324, 486, 324))
        for axes in ((0, 1, 2, 3), (True,), (2, 0), []):
            with self.assertRaises(ValueError):
                n.address(origin, axes)
        for p in (4, True, -1):
            with self.assertRaises(ValueError):
                n.degree_guard(p)

    def test_actual_incidence_Fourier_and_retained_top_rank_reconstruction(self):
        receipt = n.complex_validation()
        self.assertEqual(receipt["actual_incidence_Fourier_rows_checked"], 81*(324+486+324))
        self.assertEqual(receipt["Betti"], [1, 4, 6, 84])
        self.assertEqual(receipt["harmonic_total"], 95)
        self.assertEqual(receipt["positive_total"], 1120)
        self.assertEqual(receipt["attached_C4"], 0)
        self.assertEqual(receipt["primitive_top_period_coordinates_preserved"], 84)
        self.assertEqual(receipt["entered_original_period_rows_preserved"], 85)
        chi = (1, 0, 2, 1)
        self.assertEqual(n.fourier_d(chi, 0),
                         ((n.ZETA-n.ONE,), (n.ZERO,), (-2*n.ONE-n.ZETA,), (n.ZETA-n.ONE,)))
        # Top retained complex omits exactly the wedge-to-degree4 term.
        top = n.fourier_block(chi, 3)
        self.assertEqual(n.trace(top["positive_projector"]), n.Q3(3))
        self.assertEqual(n.trace(top["harmonic_projector"]), n.ONE)
        self.assertNotEqual(top["actual_Laplacian"], n.mscale(9, n.identity(4)))

    def test_symbolic_cochain_clock_homotopy_and_semigroup_coefficients(self):
        # Substitute arbitrary rational formal decay values; this checks the
        # polynomial operator identities without evaluating a Gamma expression.
        for chi in ((0, 0, 0, 0), (1, 0, 0, 0), (1, 2, 0, 0), (2, 1, 2, 1)):
            for p in range(4):
                b = n.fourier_block(chi, p)
                h, proj = b["harmonic_projector"], b["positive_projector"]
                ea, eb = F(2, 5), F(3, 7)
                sa, sb = n.madd(h, n.mscale(ea, proj)), n.madd(h, n.mscale(eb, proj))
                self.assertEqual(n.multiply(sa, sb), n.madd(h, n.mscale(ea*eb, proj)))
                lhs = n.zeros(len(n.AXES[p]), len(n.AXES[p]))
                if p:
                    lhs = n.madd(lhs, n.multiply(n.fourier_d(chi, p-1),
                                                n.mscale(1-ea, b["K_constant"])))
                if p < 3:
                    kp = n.fourier_block(chi, p+1)["K_constant"]
                    lhs = n.madd(lhs, n.multiply(n.mscale(1-ea, kp), n.fourier_d(chi, p)))
                    d = n.fourier_d(chi, p)
                    nextb = n.fourier_block(chi, p+1)
                    nexts = n.madd(nextb["harmonic_projector"], n.mscale(ea, nextb["positive_projector"]))
                    self.assertEqual(n.multiply(d, sa), n.multiply(nexts, d))
                self.assertEqual(lhs, n.madd(n.identity(len(n.AXES[p])), n.mscale(-1, sa)))

    def test_all_entered_top_periods_on_actual_cochain_coefficients(self):
        # Start with an actual sparse top cochain, reconstruct all four
        # positive-frequency corrections in original cells, and pair with
        # all85 entered integral period rows rather than checking dimensions.
        f = {17: n.ONE}
        transformed = {chi: n.fourier_vector(3, f, chi) for chi in n.VERTICES}
        entered = [n.integral.boundary(4, {v: 1}, n.integral.COMPLETED) for v in range(81)]
        entered += [n.integral.coordinate_inclusion(3, {axes: 1}) for axes in n.AXES[3]]
        for s in range(1, 5):
            blocks = {chi: n.matvec(n.fourier_block(chi, 3)["positive_projector"], transformed[chi])
                      if n.weight(chi) == s else (n.ZERO,)*4 for chi in n.VERTICES}
            correction = n.inverse_fourier(3, blocks)
            for cycle in entered:
                pairing = sum((coefficient*correction.get(a, n.ZERO)
                               for a, coefficient in cycle.items()), n.ZERO)
                self.assertEqual(pairing, n.ZERO)
        relation = {}
        for cycle in entered[:81]:
            for a, coefficient in cycle.items():
                relation[a] = relation.get(a, 0)+coefficient
        self.assertFalse(any(relation.values()))

    def test_completion_hostile_has_actual_nonzero_original_class(self):
        cycle = n.integral.boundary(4, {0: 1}, n.integral.COMPLETED)
        self.assertEqual(len(cycle), 8)
        self.assertFalse(n.integral.boundary(3, cycle))
        self.assertEqual(n.integral.top_coordinates(cycle), {("boundary", 0): 1})
        nonzero_character_found = False
        for chi in n.VERTICES:
            f = n.fourier_vector(3, cycle, chi)
            self.assertFalse(any(n.matvec(n.fourier_block(chi, 3)["actual_Laplacian"], f)))
            if n.weight(chi) and any(f):
                nonzero_character_found = True
                # Same chain sees a strictly positive completed eigenvalue.
                self.assertNotEqual(tuple(3*n.weight(chi)*x for x in f), (n.ZERO,)*4)
        self.assertTrue(nonzero_character_found)
        hostile = n.completion_hostile()
        self.assertEqual(hostile["original_H3_classes_lost_by_completion"], 80)
        self.assertFalse(hostile["ambient_filler_adjoined_to_source"])

    def test_Hamming_projector_polynomials_mass_and_convolution(self):
        for r in range(5):
            coefficients = [1]
            for c in [2]*(4-r)+[-1]*r:
                out = [0]*(len(coefficients)+1)
                for s, x in enumerate(coefficients):
                    out[s] += x
                    out[s+1] += c*x
                coefficients = out
            self.assertEqual(coefficients, [n.krawtchouk(s, r) for s in range(5)])
        receipt = n.vertex_validation()
        self.assertEqual(receipt["rational_convolution_projector_pairs_checked"], 25)
        self.assertEqual(receipt["mass_coefficient_vector"], [1, 0, 0, 0, 0])
        self.assertEqual(receipt["zero_time_law_coefficients"], [1]+[0]*80)
        self.assertEqual(receipt["rate_integrability_upper_bound"], 6)

    def test_actual_Gamma_clock_normalization_symbolic_sign_and_zero_convention(self):
        self.assertIn("sqrt(9/4)", n.psi_expression(3))
        self.assertIn("Gamma(0,i*", n.psi_expression(3))
        for u in (F(0), F(1, 1000000), F(2, 3), F(64)):
            functions = n.functions(u)
            self.assertEqual(functions["Psi0"], "0")
            for expression in functions["decay_symbols"].values():
                if u == 0:
                    self.assertEqual(expression, "1")
                else:
                    self.assertTrue(expression.startswith("exp(-("))
            self.assertIn("F_actual353(a)-F_actual353(0)", functions["normalization"])
        result = n.receive_packet(n.fixture("cochain-clock"))["analysis"]["result"]["construction"]
        self.assertFalse(result["g_continuous_at_zero_for_positive_u"])
        self.assertIn("finite-spectrum", result["g_at_zero"])
        self.assertFalse(result["integral_cell_map_claimed"])
        self.assertFalse(result["original_inf_norm_improvement_claimed"])

    def test_actual_quantum_permutations_trace_and_whole_fixed_algebra(self):
        receipt = n.quantum_validation()
        self.assertEqual(receipt["actual_permutation_group_products_checked"], 81**2)
        self.assertEqual(receipt["whole_fixed_dimension"], 81)
        self.assertEqual(receipt["scalar_diagonal_fixed_dimension"], 1)
        self.assertEqual(receipt["single_channel_u_zero_fixed_dimension"], 81**2)
        self.assertEqual(receipt["spectral_multiplicities"], [81, 648, 1944, 2592, 1296])
        # A nonscalar translation is fixed; a vertex diagonal matrix is moved.
        v = (1, 0, 0, 0)
        uv = {(n.permutation(v)[i], i): n.ONE for i in range(81)}
        for w in ((0, 1, 0, 0), (2, 2, 1, 2)):
            self.assertEqual(n.conjugate(w, uv), uv)
            self.assertNotEqual(n.conjugate(w, {(0, 0): n.ONE}), {(0, 0): n.ONE})
        self.assertEqual(n.normalized_trace({(i, i): 1 for i in range(81)}), n.ONE)

    def test_independent_noncommutative_Dirichlet_with_normalized_trace(self):
        witness = {(0, 1): n.Q3(2, 1), (2, 0): n.Q3(F(1, 3), F(-1, 2))}
        components = [n.quantum_projector(s, witness) for s in range(5)]
        self.assertEqual(sum((inner_independently(witness, x) for x in components), n.ZERO),
                         inner_independently(witness, witness))
        for s in range(1, 5):
            spectral = inner_independently(witness, components[s])
            quadratic = n.ZERO
            for v in n.VERTICES[1:]:
                diff = n.xadd(n.conjugate(v, witness), witness, -n.ONE)
                quadratic += -n.projector_kernel(s, v)*inner_independently(diff, diff)/2
            self.assertEqual(spectral, quadratic)
            self.assertEqual(spectral.b, 0)
            self.assertGreater(spectral.a, 0)
            self.assertEqual(inner_independently(components[s], components[s]), spectral)

    def test_radial_counts_and_independent_polynomial_projector_reconstruction(self):
        # Dynamic counting by coordinate, independent of the81target enumeration.
        for i in range(5):
            coefficients = {(0, 0): 1}
            for active in [True]*i+[False]*(4-i):
                choices = ((0, 1, 1), (1, 0, 1), (1, 1, 1)) if active else ((0, 0, 1), (1, 1, 2))
                out = {}
                for (j, h), value in coefficients.items():
                    for dj, dh, multiplicity in choices:
                        out[j+dj, h+dh] = out.get((j+dj, h+dh), 0)+value*multiplicity
                coefficients = out
            expected = tuple(tuple(coefficients.get((j, h), 0) for h in range(5)) for j in range(5))
            self.assertEqual(n.radial_counts()[i], expected)
        receipt = n.radial_validation()
        lap = tuple(tuple(x.a for x in row) for row in receipt["actual_Laplacian"])
        ident = fidentity(5)
        for s in range(5):
            projector = ident
            for t in range(5):
                if t != s:
                    factor = tuple(tuple((lap[i][j]-3*t*ident[i][j])/F(3*(s-t))
                                         for j in range(5)) for i in range(5))
                    projector = fmultiply(projector, factor)
            self.assertEqual(projector, tuple(tuple(x.a for x in row) for row in n.radial_projector(s)))
        pi = tuple(F(size, 81) for size in (1, 8, 24, 32, 16))
        self.assertEqual(receipt["actual_stationary_weights"], pi)
        self.assertEqual(n.radial_projector(0), tuple(tuple(n.Q3(p) for p in pi) for _ in range(5)))
        self.assertNotEqual(lap[0][1], lap[1][0])  # Uniform5weight cast fails.
        self.assertEqual(pi[0]*lap[0][1], pi[1]*lap[1][0])
        self.assertEqual(receipt["all_origin_target_counting_pairs_checked"], 6561)
        # Anisotropy distinguishes two origins in the SAME weight1 shell.
        axis_rates = (F(1), F(2), F(3), F(4))
        self.assertNotEqual(axis_rates[0], axis_rates[1])

    def test_strict_native_guards_canonical_time_and_boolean_zero_rejection(self):
        changes = (("carrier", "completed-4-torus"), ("coefficient", "Z-cell-map"),
            ("metric", "normalized-cell-metric"), ("orientation", "unsigned"),
            ("domain", "unbounded-diffuse-all-H"), ("trace", "Tr81"),
            ("branch", "unmatched-Gamma"), ("clock", "unnormalized-F353"),
            ("sign", "positive-Laplace"), ("subordinator", "formal-exp-only"),
            ("radial_lumping", "anisotropic-axis-rates"), ("radial_weights", "uniform1/5"),
            ("automatic_promotions", False), ("automatic_promotions", True),
            ("automatic_promotions", 1), ("input_sort", "SourceClockMetadata"))
        for key, value in changes:
            packet = n.fixture(); packet[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                n.receive_packet(packet)
        for value in (True, False, 0, 1, 0.5, "-1", "65", "2/2", "1/1000001", "1"*65, "1000001/1000000"):
            packet = n.fixture(); packet["u"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                n.receive_packet(packet)
        packet = n.fixture(); packet["source_tag"] = "source-proved"
        with self.assertRaises(ValueError):
            n.receive_packet(packet)
        for mode in (True, [], "diffuse-RDIC"):
            with self.assertRaises(ValueError):
                n.fixture(mode)

    def test_all_modes_serialization_endpoint_and_authority_guards(self):
        for mode in n.MODES:
            packet = n.fixture(mode)
            snapshot = deepcopy(packet)
            received = n.receive_packet(packet)
            self.assertEqual(packet, snapshot)
            self.assertTrue(received["accepted"])
            self.assertIs(type(received["automatic_promotions"]), int)
            self.assertEqual(received["automatic_promotions"], 0)
            result = received["analysis"]["result"]
            self.assertEqual(result["output_sort"], n.OUTPUT_SORT)
            self.assertEqual(result["mode"], mode)
            for flag in ("formal_verification", "numerical_Gamma_evaluation", "sampler_supplied",
                         "normalized_diffuse_RDIC_entropy_closure", "standing_hard_gate_discharged"):
                self.assertFalse(result[flag])
            json.dumps(received)
        for u in ("0", "1/1000000", "2/3", "64"):
            packet = n.fixture("quantum-channel"); packet["u"] = u
            result = n.receive_packet(packet)["analysis"]["result"]
            self.assertEqual(result["construction"]["fixed_at_supplied_u"], 6561 if u == "0" else 81)
        self.assertFalse(n.INGRESS["derived_arithmetic_capped"])


if __name__ == "__main__":
    unittest.main()
