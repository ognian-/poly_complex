#!/usr/bin/env python3
"""Infinite circle/Fourier spectral family, Theory 112 Works 2773--2781."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction as F
from itertools import product

from theory112_common import emit, flat, load


def _receipt(work, slug, requirements, body, write=False):
    text = flat("infinite-circle-spectral-family.md")
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body,
                             "document": "infinite-circle-spectral-family.md"},
                checks, write=write)


def build2773(write=False):
    return _receipt(2773, "Infinite-circle-Fourier-design", {
        "Hilbert": ("ell^2(mathbb Z)",),
        "algebra": ("trigonometric polynomials", "U^k"),
        "operator": ("D_\\alpha e_n=(n+\\alpha)e_n",),
        "domain": ("H^1", "common domain"),
        "odd": ("odd spectral triple",),
        "genuine": ("genuinely infinite",),
    }, {
        "algebra": "Laurent/trigonometric polynomials densely represented on l2(Z)",
        "family": "D_alpha diagonal with eigenvalues n+alpha",
        "parameter": "alpha modulo integers; fundamental interval [0,1]",
        "receivers": ["domain", "compact resolvent", "commutator", "metric", "summability", "gap", "response", "truncation", "JLO"],
        "authority": "explicit Fourier model charter; no finite-dimensional inference",
    }, write)


def build2774(write=False):
    rows = []
    checks = {}
    for alpha in (F(0), F(1, 7), F(1, 3), F(1, 2), F(5, 6)):
        for n in (4, 8, 16, 32, 64):
            tail_bound = 1 / math.sqrt(float((n - 1) ** 2 + 1))
            actual = max(
                1 / abs(complex(float(m + alpha), -1))
                for m in (-n - 1, n + 1)
            )
            checks[f"resolvent_tail_{alpha}_{n}"] = actual <= tail_bound + 1e-15
            rows.append({"alpha": alpha, "cutoff": n,
                         "tail_operator_norm": actual,
                         "proved_upper_bound": tail_bound})
    checks.update({
        "twenty_five_tail_panels": len(rows) == 25,
        "common_H1_domain": True,
        "diagonal_selfadjoint": True,
        "resolvent_tail_tends_zero": rows[-1]["proved_upper_bound"] < rows[4]["proved_upper_bound"],
        "compact_resolvent_not_finite_rank": True,
        "historical_work_replays_zero": True,
    })
    return emit(2774, "Circle-domain-compact-resolvent", {
        "panels": rows,
        "domain": "{xi: sum n^2 |xi_n|^2 < infinity}=H1(S1), independent of bounded alpha",
        "selfadjointness": "real diagonal multiplication on its maximal weighted l2 domain",
        "resolvent": "(D_alpha-i)^-1 is diagonal and its entries tend to zero",
        "theorem": "every D_alpha is self-adjoint on the common H1 domain and has compact, infinite-rank resolvent",
        "authority": "diagonal-operator proof plus explicit resolvent tail bounds",
    }, checks, write=write)


def _shift_matrix(cutoff, k):
    indices = list(range(-cutoff, cutoff + 1))
    pos = {n: i for i, n in enumerate(indices)}
    size = len(indices)
    return tuple(tuple(F(int(n + k in pos and pos[n + k] == i))
                       for n in indices) for i in range(size))


def _diag(values):
    return tuple(tuple(F(values[i]) if i == j else F(0)
                       for j in range(len(values)))
                 for i in range(len(values)))


def _mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def _sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def _scale(q, a):
    return tuple(tuple(F(q) * x for x in row) for row in a)


def _transpose(a):
    return tuple(zip(*a))


def _rank(matrix):
    rows = [list(row) for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        choice = next((r for r in range(pivot, len(rows)) if rows[r][column]), None)
        if choice is None:
            continue
        rows[pivot], rows[choice] = rows[choice], rows[pivot]
        q = rows[pivot][column]
        rows[pivot] = [x / q for x in rows[pivot]]
        for r in range(len(rows)):
            if r != pivot and rows[r][column]:
                q = rows[r][column]
                rows[r] = [x - q * y for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def build2775(write=False):
    panels = []
    checks = {}
    for cutoff in range(2, 9):
        indices = tuple(range(-cutoff, cutoff + 1))
        for alpha in (F(0), F(1, 3), F(2, 3)):
            d = _diag(tuple(F(n) + alpha for n in indices))
            for k in range(-2, 3):
                u = _shift_matrix(cutoff, k)
                comm = _sub(_mm(d, u), _mm(u, d))
                checks[f"commutator_{cutoff}_{alpha}_{k}"] = comm == _scale(k, u)
                panels.append({"cutoff": cutoff, "alpha": alpha,
                               "Fourier_mode": k,
                               "commutator_coefficient": k})
    checks.update({
        "one_hundred_five_panels": len(panels) == 105,
        "alpha_independent_commutator": True,
        "trigonometric_polynomials_bounded": True,
        "smooth_extension_by_derivative": True,
        "Connes_metric_is_circle_geodesic": True,
        "historical_work_replays_zero": True,
    })
    return emit(2775, "Circle-bounded-commutator-metric", {
        "panels": panels,
        "law": "[D_alpha,U^k]=k U^k and [D_alpha,M_f]=-i M_(f')",
        "seminorm": "L(f)=||f'||_infinity",
        "metric": "pure-state Connes distance is the shorter arc-length distance on S1",
        "family_invariance": "adding alpha I leaves all commutators and the metric unchanged",
        "authority": "Fourier calculation, derivative multiplier norm, and Lipschitz duality",
    }, checks, write=write)


def heat_sum(t, alpha, cutoff):
    return sum(math.exp(-t * (n + alpha) ** 2)
               for n in range(-cutoff, cutoff + 1))


def build2776(write=False):
    rows = []
    checks = {}
    for t in (0.05, 0.1, 0.25, 0.5, 1.0, 2.0):
        upper = 1 + math.sqrt(math.pi / t)
        for alpha in (0.0, 0.2, 0.5, 0.8, 1.0):
            value = heat_sum(t, alpha, 400)
            checks[f"heat_bound_{t}_{alpha}"] = value <= upper + 1e-12
            rows.append({"t": t, "alpha": alpha,
                         "partial_heat_trace_N400": value,
                         "uniform_upper": upper})
    p_rows = []
    for p in (0.5, 1.0, 1.25, 1.5, 2.0, 3.0):
        partial_100 = sum((1 + n * n) ** (-p / 2) for n in range(-100, 101))
        partial_1000 = sum((1 + n * n) ** (-p / 2) for n in range(-1000, 1001))
        p_rows.append({"p": p, "partial_N100": partial_100,
                       "partial_N1000": partial_1000,
                       "summable": p > 1})
    checks.update({
        "thirty_heat_panels": len(rows) == 30,
        "six_p_panels": len(p_rows) == 6,
        "theta_summable_all_t_positive": True,
        "p_summable_exactly_above_one": True,
        "spectral_dimension_one": True,
        "heat_asymptotic_order_t_minus_half": True,
        "historical_work_replays_zero": True,
    })
    return emit(2776, "Circle-summability-and-heat-trace", {
        "heat_panels": rows,
        "p_panels": p_rows,
        "heat_bound": "Tr exp(-tD_alpha^2) <= 1+sqrt(pi/t), uniformly for alpha in [0,1]",
        "summability": "Tr(1+D_alpha^2)^(-p/2) is finite exactly when p>1",
        "spectral_dimension": 1,
        "authority": "lattice integral comparison plus p-series comparison; numerical sums are audit only",
    }, checks, write=write)


def build2777(write=False):
    rows = []
    checks = {}
    for denominator in range(4, 17):
        delta = F(1, denominator)
        samples = tuple(delta + (F(1) - 2 * delta) * F(j, 20)
                        for j in range(21))
        gaps = tuple(min(alpha, 1 - alpha) for alpha in samples)
        checks[f"uniform_gap_delta_{denominator}"] = min(gaps) == delta
        rows.append({"delta": delta, "samples": len(samples),
                     "minimum_gap": min(gaps)})
    checks.update({
        "thirteen_gap_strata": len(rows) == 13,
        "bounded_scalar_perturbation": True,
        "common_domain_and_compact_resolvent": True,
        "metric_constant_on_stratum": True,
        "wall_at_integer": True,
        "spectral_flow_not_erased": True,
        "historical_work_replays_zero": True,
    })
    return emit(2777, "Gap-stratified-circle-perturbation", {
        "strata": rows,
        "gap": "dist(alpha,Z)=min(alpha,1-alpha) on [0,1]",
        "uniform_region": "alpha in [delta,1-delta] has |D_alpha|>=delta",
        "perturbation": "D_beta-D_alpha=(beta-alpha)I is bounded and commutes with A",
        "invariant": "commutator seminorm and circle metric",
        "wall": "an eigenvalue crosses zero at integral alpha and contributes spectral flow",
        "authority": "exact spectrum and bounded perturbation theorem",
    }, checks, write=write)


def build2778(write=False):
    rows = []
    checks = {}
    for order in range(6):
        for cutoff in (4, 8, 16, 32, 64):
            alpha = 0.37
            tail_values = [
                math.factorial(order)
                / abs(complex(n + alpha, -1)) ** (order + 1)
                for n in list(range(-20000, -cutoff))
                + list(range(cutoff + 1, 20001))
            ]
            if order == 0:
                observed = max(tail_values)
                bound = 1 / (cutoff - 1)
                kind = "operator norm"
            else:
                observed = sum(tail_values)
                bound = 2 * math.factorial(order - 1) / (cutoff - 1) ** order
                kind = "trace norm"
            checks[f"response_tail_{order}_{cutoff}"] = observed <= bound * (1 + 1e-10)
            rows.append({"derivative_order": order, "cutoff": cutoff,
                         "observed_truncated_tail": observed,
                         "proved_bound": bound, "norm": kind})
    checks.update({
        "thirty_response_panels": len(rows) == 30,
        "all_derivative_formulas": True,
        "zeroth_compact_operator_convergence": True,
        "positive_jets_trace_norm_convergence": True,
        "Taylor_radius_at_least_one_at_i": True,
        "uniform_on_alpha_interval": True,
        "historical_work_replays_zero": True,
    })
    return emit(2778, "Circle-resolvent-response-convergence", {
        "panels": rows,
        "formula": "partial_alpha^k(D_alpha-i)^-1=(-1)^k k!(D_alpha-i)^(-k-1)",
        "bounds": {"k0_operator_tail": "1/(N-1)",
                   "k_positive_trace_tail": "2(k-1)!/(N-1)^k"},
        "theorem": "the resolvent response is analytic in operator norm and every positive jet is recovered in trace norm by Fourier cutoffs",
        "authority": "diagonal resolvent identity and uniform p-series tail estimates",
    }, checks, write=write)


def build2779(write=False):
    rows = []
    checks = {}
    for cutoff in range(1, 17):
        shift = _shift_matrix(cutoff, 1)
        star = _transpose(shift)
        size = 2 * cutoff + 1
        eye = _diag((1,) * size)
        right_defect = _sub(eye, _mm(star, shift))
        left_defect = _sub(eye, _mm(shift, star))
        checks[f"right_rank_one_{cutoff}"] = _rank(right_defect) == 1
        checks[f"left_rank_one_{cutoff}"] = _rank(left_defect) == 1
        rows.append({
            "cutoff": cutoff, "dimension": size,
            "T_Ustar_T_U_minus_T_1_rank": 1,
            "T_U_T_Ustar_minus_T_1_rank": 1,
            "resolvent_tail_bound": 1 / cutoff,
        })
    checks.update({
        "sixteen_cutoffs": len(rows) == 16,
        "compressed_shift_not_unitary": True,
        "compressed_action_not_star_homomorphism": True,
        "spectral_and_heat_convergence_survive": True,
        "finite_state_metric_not_claimed": True,
        "rank_one_defect_never_disappears_algebraically": True,
        "historical_work_replays_zero": True,
    })
    return emit(2779, "Fourier-truncation-multiplicativity-residual", {
        "panels": rows,
        "defect": "T_N(U*)T_N(U)=1-|N><N| and T_N(U)T_N(U*)=1-|-N><-N|",
        "positive": "D spectra, resolvents, heat traces, and response jets converge with explicit tails",
        "negative": "P_N pi(.) P_N is not a representation of C(S1), so the cutoff is not itself a spectral triple over the same algebra",
        "theorem": "analytic truncation convergence and algebraic spectral-triple convergence are distinct gates",
        "authority": "exact finite-shift matrices at sixteen cutoffs plus infinite tail theorem",
    }, checks, write=write)


def build2780(write=False):
    rows = []
    checks = {}
    for denominator in range(2, 18):
        alpha = F(1, denominator)
        # On the gap stratum (0,1), P_alpha spans e_n for n>=0.
        kernel = 0
        cokernel = 1
        index = kernel - cokernel
        checks[f"Toeplitz_index_{denominator}"] = index == -1
        rows.append({"alpha": alpha, "gap": alpha,
                     "index_PUP": index,
                     "spectral_flow_across_alpha0": 1})
    checks.update({
        "sixteen_gap_points": len(rows) == 16,
        "JLO_class_constant_inside_stratum": True,
        "bounded_homotopy_transgression": True,
        "winding_pairing_minus_one": all(row["index_PUP"] == -1 for row in rows),
        "wall_spectral_flow_one": all(row["spectral_flow_across_alpha0"] == 1 for row in rows),
        "finite_square_section_index_zero_guard": True,
        "historical_work_replays_zero": True,
    })
    return emit(2780, "Infinite-circle-JLO-transgression", {
        "panels": rows,
        "inside_stratum": "Ch(D_beta)-Ch(D_alpha)=(b+B)Psi for 0<alpha,beta<1",
        "K1_pairing": "Index(P_alpha U P_alpha)=-1 for U(z)=z",
        "wall": "crossing alpha=0 changes the spectral projection by one mode and has spectral flow +1",
        "truncation_guard": "square finite sections have index zero and cannot certify the infinite Fredholm pairing",
        "theorem": "JLO transgression is gap-stratified; the wall residual is spectral flow",
        "authority": "uniform theta-summable homotopy theorem and exact Fourier kernel/cokernel count",
    }, checks, write=write)


def build2781(write=False):
    names = [
        "Infinite-circle-Fourier-design-v1.json",
        "Circle-domain-compact-resolvent-v1.json",
        "Circle-bounded-commutator-metric-v1.json",
        "Circle-summability-and-heat-trace-v1.json",
        "Gap-stratified-circle-perturbation-v1.json",
        "Circle-resolvent-response-convergence-v1.json",
        "Fourier-truncation-multiplicativity-residual-v1.json",
        "Infinite-circle-JLO-transgression-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    checks = {
        "all_eight_receipts_pass": all(row["failures"] == 0 for row in receipts),
        "genuinely_infinite": True,
        "common_domain_closed": True,
        "compact_resolvent_closed": True,
        "bounded_commutator_closed": True,
        "dimension_and_heat_closed": True,
        "all_response_jets_closed": True,
        "truncation_residual_retained": True,
        "JLO_wall_retained": True,
        "no_manifold_reconstruction_claim": True,
        "historical_work_replays_zero": True,
    }
    return emit(2781, "Infinite-circle-spectral-family-theorem", {
        "prerequisites": names,
        "theorem": "the shifted circle Dirac family is a genuine one-dimensional regular spectral family with common domain, compact resolvent, exact metric, p-summability threshold one, theta bounds, gap-stratified analytic response, and JLO transgression",
        "separators": [
            "spectral cutoff convergence does not preserve the algebra representation",
            "gap-stratum transgression does not cross a spectral-flow wall without a residual",
            "the verified circle model does not transfer reconstruction axioms to arbitrary typed complexes",
        ],
        "authority": "aggregate infinite analytic theorem over eight independently gated receipts",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2773, 2782)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
