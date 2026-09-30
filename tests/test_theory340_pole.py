"""Independent full-jet, wedge, mass/domain and Mellin-shift hostiles."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import json
import unittest

import theory340_pole as p


def dot(left, right):
    return sum((v*p.heat.conjugate(right.get(k, p.Gaussian())) for k, v in left.items()), p.Gaussian())


def wedge_block(boundary, frequency, vector, adjoint=False):
    out = {}
    for axes, value in vector.items():
        for j, n in enumerate(frequency):
            if not n or (j in axes) != adjoint:
                continue
            target = tuple(i for i in axes if i != j) if adjoint else tuple(sorted(axes+(j,)))
            coefficient = n*(-1)**sum(i < j for i in axes)*(1 if boundary == "relative" else -1)
            out[target] = out.get(target, p.Gaussian())+coefficient*value
    return {k: v for k, v in out.items() if v != p.Gaussian()}


class PolarizedWardTests(unittest.TestCase):
    def test_mixed_full_jet_coefficients_arbitrary_orders_and_odd_parity(self):
        for j, l, k in product(range(4), range(4), range(6)):
            rows = p.mixed_coefficient_terms(j, l, k)
            expected = []
            for a in p.prior.normal_indices(j):
                for b in p.prior.normal_indices(l):
                    g = p.prior.jet_pair_moment(a, b)
                    n = k-(j+l)//2+(sum(a)+sum(b))//2
                    if g != p.Gaussian() and n >= 0:
                        expected.append((a, b, n, g.real/factorial(n)))
            self.assertEqual([(tuple(r["left_normal_multiindex"]), tuple(r["right_normal_multiindex"]),
                               r["generator_power"], Q(r["weight_over_common_1_over_4pi"])) for r in rows], expected)
            for row in rows:
                total = sum(row["left_normal_multiindex"])+sum(row["right_normal_multiindex"])
                self.assertEqual(total % 2, 0)
                self.assertEqual(-1-total//2+row["generator_power"], k-(j+l)//2-1)
        for a in p.prior.normal_indices(3):
            for b in p.prior.normal_indices(2):
                if sum(a) == 3 and sum(b) == 2:
                    self.assertEqual(p.prior.jet_pair_moment(a, b), p.Gaussian())
        for k in range(12):
            old, new = p.prior.coefficient_terms(2, k), p.mixed_coefficient_terms(2, 2, k)
            self.assertEqual([{key: row[key] for key in ("left_normal_multiindex", "right_normal_multiindex", "generator_power", "weight_over_common_1_over_4pi")} for row in old],
                             [{key: row[key] for key in ("left_normal_multiindex", "right_normal_multiindex", "generator_power", "weight_over_common_1_over_4pi")} for row in new])

    def test_complex_polarization_linear_first_convention(self):
        U, V = {(0,): p.Gaussian(2, 1), (1,): p.Gaussian(-1, 3)}, {(0,): p.I, (1,): p.Gaussian(4, -2)}
        energy = lambda z: dot({k: U[k]+z*V[k] for k in U}, {k: U[k]+z*V[k] for k in U}).real
        recovered = p.Gaussian((energy(p.Gaussian(1))-energy(p.Gaussian(-1)))/4,
                               (energy(p.I)-energy(-p.I))/4)
        self.assertEqual(recovered, dot(U, V))
        self.assertNotEqual(recovered, p.heat.conjugate(dot(U, V)))
        for z in (p.Gaussian(1), p.I, p.Gaussian(-2, 3)):
            self.assertEqual(energy(z), dot(U, U).real+p.metric.norm(z)*dot(V, V).real+2*(p.heat.conjugate(z)*dot(U, V)).real)

    def test_same_boundary_Ward_blocks_independent_insertion_contraction(self):
        for boundary in ("relative", "absolute"):
            for frequency in product((0, 1, 2), repeat=4):
                basis1 = [axes for axes in combinations(range(4), 1) if p.de_rham.eligible(boundary, frequency, axes)]
                basis2 = [axes for axes in combinations(range(4), 2) if p.de_rham.eligible(boundary, frequency, axes)]
                r = {axes: p.Gaussian(i+1, 1-i) for i, axes in enumerate(basis1)}
                q = {axes: p.Gaussian(2-i, i) for i, axes in enumerate(basis2)}
                dr, delta = wedge_block(boundary, frequency, r), wedge_block(boundary, frequency, r, True)
                self.assertEqual(p.de_rham.scaled_differential(boundary, frequency, r), dr)
                self.assertEqual(p.de_rham.scaled_differential(boundary, frequency, r, adjoint=True), delta)
                nr, nd, nc, nq = dot(r, r).real, dot(dr, dr).real, dot(delta, delta).real, dot(q, q).real
                self.assertEqual(nd+nc, sum(n*n for n in frequency)*nr)
                block = p.ward_block(boundary, frequency, r, q)
                self.assertEqual([Q(x) for x in block["Ward_polynomial"]], [nq, 2*dot(dr, q).real, Q(0)])
                for kappa in (Q(1, 2), Q(1), Q(2)):
                    h = dict(q)
                    for axes, value in dr.items():
                        h[axes] = h.get(axes, p.Gaussian())+kappa*value
                    lhs = dot(h, h).real+kappa*kappa*nc+nr-(1+kappa*kappa*sum(n*n for n in frequency))*nr
                    self.assertEqual(lhs, 2*kappa*dot(dr, q).real+nq)

    def test_omitted_codifferential_mass_and_mixed_family_hostiles(self):
        r, q, n = {(0,): p.Gaussian(1), (1,): -p.I}, {(0, 2): p.Gaussian(1)}, (1, 2, 1, 1)
        block = p.ward_block("relative", n, r, q)
        self.assertNotEqual(block["omit_deltaR_error_polynomial"], ["0", "0", "0"])
        self.assertNotEqual(block["omit_mass1_error_polynomial"], ["0", "0", "0"])
        # Mixing absolute d with relative delta violates the same block Laplacian.
        dr = wedge_block("absolute", n, r)
        delta = wedge_block("relative", n, r, True)
        mixed_anticommutator = p.de_rham._sum(wedge_block("absolute", n, delta), wedge_block("relative", n, dr, True))
        expected = {axes: sum(v*v for v in n)*value for axes, value in r.items()}
        self.assertNotEqual(mixed_anticommutator, expected)

    def test_actual_marked_symbol_shares_and_not_arbitrary_vector(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"], ["-31/32", "1/32"]):
            result = p.leading_Ward_companion(p.metric.gaussian(parameter))
            self.assertEqual(result["each_leading_share_over_C_R0"], "3/2")
            self.assertEqual(Q(result["s4_residue_H"])+Q(result["s4_residue_deltaR"])-Q(result["s4_residue_shifted_R"]), 0)
        tangent = {((2,), alpha): c for alpha, c in p.heat.holomorphic_symbol(2).items()}
        self.assertEqual(p.symbol_differential(tangent, adjoint=True), {})
        self.assertEqual(p.gaussian_symbol_pair(p.symbol_differential(tangent), p.symbol_differential(tangent)),
                         3*p.gaussian_symbol_pair(tangent, tangent))

    def test_actual_metric_Q_nonzero_but_top_cross_zero(self):
        for parameter in (["-1", "1/16"], ["-1", "1/32"], ["-31/32", "1/32"]):
            result = p.actual_correction_top_pilot(p.metric.gaussian(parameter))
            self.assertEqual(result["exact_normal_order"], 2)
            self.assertGreater(Q(result["central_Q_symbol_square_over_pi_cubed"]), 0)
            self.assertEqual(result["central_top_dR_Q_cross"], ["0", "0"])
            self.assertFalse(result["central_slice_is_full_force_or_global_cutoff_coefficient"])

    def test_signed_cross_is_not_positive_norm(self):
        r, n = {(0,): p.Gaussian(1)}, (1, 2, 1, 1)
        dr = wedge_block("relative", n, r)
        q = {axes: -value for axes, value in dr.items()}
        result = p.ward_block("relative", n, r, q)
        self.assertLess(sum(Q(v) for v in result["Ward_polynomial"]), 0)
        self.assertGreater(Q(result["Q_norm"]), 0)

    def test_Mellin_shift_residues_and_coefficient_Ward_indices(self):
        for k in range(40):
            row = p.coefficient_identity(k)
            self.assertEqual(row["R_derivative_multiplier"], k-3)
            self.assertEqual(row["correction_index"], k-1)
            self.assertEqual(row["R_mass_index"], k-1)
        # Gamma(s)=(s-1)Gamma(s-1), hence no extra(s-1) remains.
        for s in range(5, 12):
            self.assertEqual(Q((s-1)*factorial(s-2), factorial(s-1)), 1)
        for pole in (1, 2, 3, 4):
            k = 4-pole
            derivative = Q(k-3, factorial(pole-1))
            self.assertEqual(derivative, -Q(1, factorial(pole-2)) if pole >= 2 else 0)
        for m in range(12):
            k = 4+m
            self.assertEqual((-1)**m*factorial(m)*(k-3), -(-1)**(m+1)*factorial(m+1))

    def test_literal_full_force_and_authority_guards(self):
        for field, value in (("mass", True), ("mass", 0), ("current", "top-R-H"),
                ("boundary", "relative-q1-absolute-q2"), ("boundary", "Dirichlet"),
                ("forcing_transition", "Q=0"), ("Ward_convention", "omit-deltaR"),
                ("full_jet", "principal-symbol-only"), ("pairing", "metric-star-no-density"),
                ("Mellin_convention", "trace"), ("automatic_promotions", True),
                ("extra", 1), ("expansion_order", -1), ("expansion_order", True),
                ("parameter", ["-1", "0"]), ("parameter", [True, "1/16"])):
            packet = p.fixture()
            packet[field] = value
            with self.assertRaises(ValueError, msg=field):
                p.receive_packet(packet)
        for mode in (None, True, "trace-Ward", "positive-correction"):
            with self.assertRaises(ValueError):
                p.fixture(mode)

    def test_modes_JSON_alias_guard_and_compact_receipts(self):
        for mode in p.MODES:
            packet = p.fixture(mode)
            frozen = deepcopy(packet)
            output = p.execute(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["parameter"][0] = "0"
            self.assertEqual(packet, frozen)
            result = output["analysis"]["result"]
            self.assertFalse(result["correction_s4_pole"])
            self.assertFalse(result["correction_is_positive_energy_or_norm"])
            self.assertLess(len(json.dumps(result)), 14000)
        self.assertIs(p.receive_packet, p.execute)
        self.assertIs(p.receive_packet, p.analyze)
        evidence = p.certificate()
        self.assertEqual(set(evidence["mode_summaries"]), set(p.MODES))
        self.assertLess(len(json.dumps(evidence)), 40000)


if __name__ == "__main__":
    unittest.main()
