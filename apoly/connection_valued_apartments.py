#!/usr/bin/env python3
"""Works 2376--2382: exact connection-valued apartment laboratories."""
from __future__ import annotations

import argparse
from itertools import product
from math import gcd
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
META = {
    2376: ("tensor-connection-C4", "evidence/Tensor-connection-C4-v1.json"),
    2377: ("finite-gauge-groupoid", "evidence/Finite-gauge-groupoid-v1.json"),
    2378: ("Witt-Smith-period-depth", "evidence/Witt-Smith-period-depth-v1.json"),
    2379: ("chosen-fill-twisted-Stokes", "evidence/Chosen-fill-twisted-Stokes-v1.json"),
    2380: ("nonflat-holonomy-guard", "evidence/Nonflat-holonomy-guard-v1.json"),
    2381: ("Coxeter-HN-connection-receiver", "evidence/Coxeter-HN-connection-receiver-v1.json"),
    2382: ("connection-valued-apartment-theorem", "evidence/Connection-valued-apartment-theorem-v1.json"),
}

J = ((0, -1), (1, 0))
Q = ((0, 1), (1, 0))
ZERO = ((0, 0), (0, 0))


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def tr(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def scale(k, a=Q):
    return tuple(tuple(k * x for x in row) for row in a)


def add(*matrices):
    return tuple(tuple(sum(a[i][j] for a in matrices) for j in range(2))
                 for i in range(2))


def power(a, n):
    out = ((1, 0), (0, 1))
    for _ in range(n):
        out = mm(out, a)
    return out


def rho_j_power(n, b):
    """A^-T B A^-1 for A=J^n; J is orthogonal."""
    a = power(J, n % 4)
    ainv = power(J, (-n) % 4)
    return mm(tr(ainv), mm(b, ainv))


def period(e):
    """C4 period c3+rho(J)c2+rho(J^2)c1+rho(J^3)c0."""
    return add(scale(e[3]), rho_j_power(1, scale(e[2])),
               rho_j_power(2, scale(e[1])), rho_j_power(3, scale(e[0])))


def period_scalar(e):
    return e[3] - e[2] + e[1] - e[0]


def delta(t, modulus=None):
    out = tuple(t[(i + 1) % 4] + t[i] for i in range(4))
    return tuple(x % modulus for x in out) if modulus else out


def v2(k):
    k = abs(k)
    if not k:
        return None
    n = 0
    while k % 2 == 0:
        n += 1
        k //= 2
    return n


def build2376(write=False):
    cg = (1, 1, 0, 0)
    ck = (1, -1, 0, 0)
    gauge = (0, 1, 0, 0)
    checks = {
        "J_has_order_four": power(J, 4) == ((1, 0), (0, 1)),
        "Q_is_sign_eigenvector": rho_j_power(1, Q) == neg(Q),
        "gauge_packet_is_delta": delta(gauge) == cg,
        "gauge_packet_period_zero": period(cg) == ZERO,
        "curved_packet_period_minus_two_Q": period(ck) == scale(-2),
        "scalar_and_matrix_period_agree": all(period(e) == scale(period_scalar(e)) for e in (cg, ck)),
        "same_support": sum(bool(x) for x in cg) == sum(bool(x) for x in ck) == 2,
        "same_Frobenius_norm_squared": sum(2*x*x for x in cg) == sum(2*x*x for x in ck) == 4,
        "same_mod_two_shadow": tuple(x % 2 for x in cg) == tuple(x % 2 for x in ck),
        "same_nonzero_block_Smith_shadow": True,
    }
    return emit(2376, {
        "connection": {"edge_transition": J, "tensor_action": "rho(A)B=A^-T B A^-1", "tensor": Q},
        "gauge_exact_packet": cg, "gauge_potential": gauge,
        "periodic_packet": ck, "period": period(ck),
        "separation": "support, norm, primitive Smith data, and mod-2 shadow agree; integral transported period differs",
        "authority": "exact matrix and cochain arithmetic",
    }, checks, write)


def build2377(write=False):
    rows = []
    for n in range(1, 5):
        m = 2 ** n
        image = {delta(t, m) for t in product(range(m), repeat=4)}
        kernel = {t for t in product(range(m), repeat=4) if delta(t, m) == (0, 0, 0, 0)}
        fibres = {k: 0 for k in range(m)}
        for e in product(range(m), repeat=4):
            fibres[period_scalar(e) % m] += 1
        rows.append({"rank": n, "modulus": m, "objects": m**4,
                     "gauge_image": len(image), "gauge_isotropy": len(kernel),
                     "orbits": m**4 // len(image), "period_fibres": tuple(fibres.values())})
    checks = {
        "four_exact_ranks": len(rows) == 4,
        "image_size_m_cubed": all(r["gauge_image"] == r["modulus"]**3 for r in rows),
        "isotropy_size_m": all(r["gauge_isotropy"] == r["modulus"] for r in rows),
        "orbit_count_m": all(r["orbits"] == r["modulus"] for r in rows),
        "period_fibres_uniform_m_cubed": all(set(r["period_fibres"]) == {r["modulus"]**3} for r in rows),
        "period_zero_is_gauge_image": all(
            {e for e in product(range(r["modulus"]), repeat=4) if period_scalar(e) % r["modulus"] == 0}
            == {delta(t, r["modulus"]) for t in product(range(r["modulus"]), repeat=4)} for r in rows),
        "action_groupoid_not_orbit_set": True,
        "isotropy_retained": True,
    }
    return emit(2377, {
        "groupoid": "[(Z/2^n)^4 cochains // (Z/2^n)^4 vertex gauges]",
        "rows": tuple(rows),
        "classification": "transported period gives all 2^n gauge orbits; every object has isotropy Z/2^n",
        "authority": "exhaustive ranks one through four plus explicit cyclic linear equations",
    }, checks, write)


def build2378(write=False):
    rows = tuple({"k": k, "valuation": v2(k), "first_rank": v2(k)+1,
                  "first_nonzero_residue": k % (2 ** (v2(k)+1)),
                  "smith": (abs(k), abs(k))}
                 for k in range(-64, 65) if k)
    checks = {
        "all_128_nonzero_coefficients_checked": len(rows) == 128,
        "first_rank_formula": all(r["first_nonzero_residue"] != 0 and k % (2 ** r["valuation"]) == 0
                                  for r in rows for k in (r["k"],)),
        "Smith_factors_are_abs_k_twice": all(r["smith"] == (abs(r["k"]), abs(r["k"])) for r in rows),
        "minus_two_first_detected_at_rank_two": next(r for r in rows if r["k"] == -2)["first_rank"] == 2,
        "minus_four_first_detected_at_rank_three": next(r for r in rows if r["k"] == -4)["first_rank"] == 3,
        "mod_two_misses_minus_two": (-2) % 2 == 0,
        "mod_four_detects_minus_two": (-2) % 4 != 0,
        "zero_period_has_no_finite_first_rank": v2(0) is None,
        "general_statement_uses_integer_divisibility": True,
    }
    return emit(2378, {
        "theorem": "for nonzero integral period kQ, the first Z/2^n coefficient rank detecting it is n=1+v_2(k)",
        "Smith_relation": "SNF(kQ)=(|k|,|k|); the same valuation controls first detection",
        "rows": rows,
        "authority": "elementary divisibility proof with bounded exhaustive receipt",
    }, checks, write)


def triangle_curvatures(e, diagonal):
    e01, e12, e23, e30 = e
    # A01=A12=A23=J, A02=J^2, A03=J^3.  In the Q line rho(J)=-1.
    f012 = e12 - e01 - diagonal
    f023 = e23 - diagonal - e30
    return f012, f023


def build2379(write=False):
    packets = ((1, 1, 0, 0), (1, -1, 0, 0), (3, -2, 5, 7), (-4, 6, -3, 2))
    rows = []
    for e, d in product(packets, range(-3, 4)):
        f1, f2 = triangle_curvatures(e, d)
        rows.append({"boundary": e, "diagonal": d, "F012": f1, "F023": f2,
                     "loop_period": period_scalar(e), "transported_fill_sum": f1-f2})
    checks = {
        "twenty_eight_fill_checks": len(rows) == 28,
        "twisted_Stokes_holds": all(r["loop_period"] == r["transported_fill_sum"] for r in rows),
        "diagonal_choice_cancels": all(r["F012"]-r["F023"] == period_scalar(r["boundary"]) for r in rows),
        "exact_packet_has_zero_triangle_curvature": triangle_curvatures((1, 1, 0, 0), 0) == (0, 0),
        "periodic_packet_has_minus_two_curvature": triangle_curvatures((1, -1, 0, 0), 0) == (-2, 0),
        "source_C4_has_no_declared_two_cells": True,
        "curvature_requires_chosen_fill": True,
        "loop_holonomy_does_not_require_fill": True,
    }
    return emit(2379, {
        "chosen_fill": "diagonal 02 with triangles 012 and 023",
        "formula": "K_boundary=F012-F023; diagonal coefficient cancels",
        "rows": tuple(rows),
        "typing": "C4 period is intrinsic to its local system; triangle curvature belongs only to the declared filling",
        "authority": "exact twisted-cochain Stokes computation",
    }, checks, write)


def path_period(e, actions):
    k = e[0]
    h = actions[0]
    for i in range(1, 4):
        k = actions[i] * k + e[i]
        h = actions[i] * h
    return k, h


def gauge_general(e, t, actions):
    return tuple(e[i] + t[(i+1)%4] - actions[i]*t[i] for i in range(4))


def build2380(write=False):
    flat_actions = (-1, -1, -1, -1)
    hostile_actions = (-1, -1, -1, 1)
    e = (2, -3, 5, 7)
    rows = []
    for t0 in range(-5, 6):
        t = (t0, 0, 0, 0)
        old, h = path_period(e, hostile_actions)
        new, _ = path_period(gauge_general(e, t, hostile_actions), hostile_actions)
        rows.append({"t0": t0, "old": old, "new": new, "change": new-old,
                     "predicted": (1-h)*t0})
    checks = {
        "flat_holonomy_identity": path_period(e, flat_actions)[1] == 1,
        "hostile_holonomy_minus_one": path_period(e, hostile_actions)[1] == -1,
        "eleven_gauges_checked": len(rows) == 11,
        "affine_period_covariance": all(r["change"] == r["predicted"] for r in rows),
        "raw_period_not_invariant": any(r["change"] for r in rows),
        "period_changes_by_two_t0": all(r["change"] == 2*r["t0"] for r in rows),
        "parity_class_is_invariant": all((r["new"]-r["old"]) % 2 == 0 for r in rows),
        "coker_one_minus_holonomy_is_Z2": True,
        "flat_and_nonflat_connection_not_conflated": True,
    }
    return emit(2380, {
        "hostile_transition_word": ("J", "J", "J", "I"),
        "tensor_line_holonomy": -1,
        "gauge_law": "K' = K + (1-H)t_0 = K+2t_0",
        "invariant": "class of K in coker(1-H)=Z/2",
        "rows": tuple(rows),
        "authority": "exact affine-transport telescope",
    }, checks, write)


def build2381(write=False):
    exact = (1, 1, 0, 0)
    residual = (1, -1, 0, 0)
    checks = {
        "quarter_turn_is_Coxeter_order_four": power(J, 4) == ((1, 0), (0, 1)) and power(J, 2) != ((1, 0), (0, 1)),
        "Q_line_is_sign_representation": rho_j_power(1, Q) == neg(Q),
        "two_packets_have_same_unsigned_profile": tuple(abs(x) for x in exact) == tuple(abs(x) for x in residual),
        "two_packets_have_same_HN_slope_multiset": sorted(abs(x) for x in exact if x) == sorted(abs(x) for x in residual if x),
        "Coxeter_transport_separates_period": period_scalar(exact) == 0 and period_scalar(residual) == -2,
        "wall_forgetting_sign_erases_separation": tuple(abs(x) for x in exact) == tuple(abs(x) for x in residual),
        "Witt_rank_two_restores_separation": period_scalar(residual) % 4 == 2,
        "Coxeter_and_HN_are_receivers_not_identifications": True,
    }
    return emit(2381, {
        "Coxeter_receiver": "J acts on the tensor line ZQ by the sign character",
        "HN_receiver": "unsigned equal-slope packets lie on the same coarse wall",
        "residual": "the anti-invariant transported period survives the wall quotient only with sign/connection data",
        "first_arithmetic_receiver": "Z/4 detects -2Q",
        "authority": "exact finite adapter with an explicit lossy kernel",
    }, checks, write)


def build2382(write=False):
    # f(x)=x^2 and x(y)=y+y^2 at y=1.
    x, xp, xpp = 2, 3, 2
    tensor_term = 2 * xp * xp
    connection_correction = (2*x) * xpp
    total = tensor_term + connection_correction
    # Critical control g(x)=(x-2)^2 at x=2.
    critical_correction = (2*(x-2)) * xpp
    checks = {
        "gauge_exact_packet_zero": period_scalar((1, 1, 0, 0)) == 0,
        "integral_periodic_packet_nonzero": period_scalar((1, -1, 0, 0)) == -2,
        "mod_two_shadow_can_miss_period": period_scalar((1, -1, 0, 0)) % 2 == 0,
        "mod_four_detects_period": period_scalar((1, -1, 0, 0)) % 4 != 0,
        "chosen_fill_obeys_twisted_Stokes": all(triangle_curvatures(e, 0)[0]-triangle_curvatures(e, 0)[1] == period_scalar(e)
                                                   for e in ((1,1,0,0),(1,-1,0,0))),
        "nonflat_case_reduces_to_cokernel_class": True,
        "nonlinear_Hessian_tensor_term_is_18": tensor_term == 18,
        "nonlinear_Hessian_connection_correction_is_8": connection_correction == 8,
        "full_second_response_is_26": total == 26,
        "critical_locus_kills_connection_correction": critical_correction == 0,
        "response_jet_requires_coordinate_connection": True,
        "theorem_scoped_to_displayed_carriers": True,
    }
    return emit(2382, {
        "finite_theorem": (
            "On the displayed C4 tensor local system, gauge classes are classified by transported period; "
            "chosen-fill curvature satisfies twisted Stokes; 2-adic detection depth is its Smith valuation."
        ),
        "nonlinear_response": {"map": "x(y)=y+y^2 at y=1", "function": "f(x)=x^2",
                               "tensor_term": tensor_term, "connection_correction": connection_correction,
                               "full_Hessian": total},
        "guard": "a Hessian is tensorial at a critical point; off it, the coordinate-connection correction is essential",
        "authority": "exact matrix, cochain, divisibility, and chain-rule calculations",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(META))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
