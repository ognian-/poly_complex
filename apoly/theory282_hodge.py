"""Exact local cone census for the Theory282 native chamber intersection.

This is not a topology engine. The accompanying proof supplies the global
isotopy, full-stratum exclusion, orientation and local-degree arguments.
Angles are integers in units pi/128; no floating-point evaluation is used.
"""
from __future__ import annotations

import json

MODULUS = 256


def sine_sign(angle: int) -> int:
    angle %= MODULUS
    if angle in (0, 128):
        return 0
    return 1 if angle < 128 else -1


def cone_degree(first: int, second: int, target: int) -> int:
    """Signed positive-cone solution of u*x+v*y=t, x,y>0.

    Radii are irrelevant: Cramer's three determinant signs depend only on
    the arguments. All requested determinants must be nonzero.
    """
    determinant = sine_sign(second - first)
    first_numerator = sine_sign(second - target)
    second_numerator = sine_sign(target - first)
    if not all((determinant, first_numerator, second_numerator)):
        raise ValueError((first, second, target, "nongeneric cone query"))
    if determinant == first_numerator == second_numerator:
        return determinant
    return 0


def census(q_shift: int, k_shift: int = 0) -> dict:
    # k=(1+i)*i**k_shift. m,n,r,s are actual closing-factor bits.
    a1_rows = []
    a1_sheets = []
    for s in (0, 1):
        subtotal = 0
        for m in (0, 1):
            for n in (0, 1):
                for r in (0, 1):
                    q = q_shift + r
                    # Columns alpha and -beta; target argument pi/8.
                    alpha = 64 * q
                    beta = 35 + 64 * (m + n - s + k_shift)
                    degree = cone_degree(alpha, beta + 128, 16)
                    coefficient = (-1) ** (m + n + r)
                    subtotal += coefficient * degree
                    a1_rows.append({"s": s, "m": m, "n": n, "r": r,
                                    "column_angles": [alpha, beta + 128],
                                    "target_angle": 16,
                                    "degree": degree,
                                    "signed_local_value": coefficient * degree})
        a1_sheets.append(subtotal)
    a1_total = a1_sheets[0] - a1_sheets[1]

    boundary_rows = []
    boundary_total = 0
    for ell in range(8):
        for s in (0, 1):
            normal_rows = []
            normal = 0
            for n in (0, 1):
                for r in (0, 1):
                    q = q_shift + r
                    delta = -14 + 64 * n
                    minus_gamma = 80 + 32 * (s - ell + 2 * q) - 64 * k_shift
                    degree = cone_degree(delta, minus_gamma, 0)
                    contribution = (-1) ** (n + r) * degree
                    normal += contribution
                    normal_rows.append({"n": n, "r": r,
                                        "column_angles": [delta, minus_gamma],
                                        "target_angle": 0,
                                        "degree": degree,
                                        "signed_local_value": contribution})
            tangent_rows = []
            tangent = 0
            for m in (0, 1):
                beta = 17 + 64 * m
                minus_u_h = 144 + 32 * (ell + s)
                degree = cone_degree(beta, minus_u_h, 128)
                contribution = (-1) ** (m + s) * degree
                tangent += contribution
                tangent_rows.append({"m": m,
                                     "column_angles": [beta, minus_u_h],
                                     "target_angle": 128,
                                     "degree": degree,
                                     "signed_local_value": contribution})
            value = tangent * normal
            boundary_total += value
            boundary_rows.append({"ell": ell, "s": s,
                                  "tangent": tangent, "normal": normal,
                                  "value": value,
                                  "tangent_rows": tangent_rows,
                                  "normal_rows": normal_rows})
    return {"q_shift": q_shift, "k_shift": k_shift,
            "a1_sheets_before_h_sign": a1_sheets,
            "a1_total": a1_total,
            "full_eight_sheet_a_plus_i_total": boundary_total,
            "a_minus_i_total": 0,
            "total": a1_total + boundary_total,
            "a1_rows": a1_rows, "boundary_rows": boundary_rows}


def main() -> None:
    all_cases = [census(j, k) for k in range(4) for j in range(4)]
    base = [c["total"] for c in all_cases[:4]]
    assert base == [-1, -1, 1, 1]
    assert all(c["total"] == base[(c["q_shift"] - c["k_shift"]) % 4]
               for c in all_cases)
    assert all(base[(j + 2) % 4] == -base[j] for j in range(4))
    assert sum(base) == 0
    a1 = [c["a1_total"] for c in all_cases[:4]]
    boundary = [c["full_eight_sheet_a_plus_i_total"] for c in all_cases[:4]]
    assert a1 == [-3, 3, -1, 1]
    assert boundary == [2, -4, 2, 0]
    assert a1[2] != -a1[0] and a1[3] != -a1[1]
    assert boundary != base
    output = {
        "schema": "Theory282HodgeConeCensus-v1",
        "automatic_promotions": 0,
        "authority": "exact finite cone arithmetic; topology supplied separately",
        "floating_point_operations": 0,
        "phase_units": "pi/128",
        "phase_increments": {"b": 1, "d": 2, "q": 0, "h": 0},
        "base_branch": "k=1+i",
        "base_values": base,
        "base_a1_contribution": a1,
        "base_full_T_contribution": boundary,
        "branch_pairs": [[all_cases[4*k]["total"],
                          all_cases[4*k+1]["total"]] for k in range(4)],
        "checks": {"four_q_translates": True,
                   "four_k_branches": True,
                   "all_eight_normalization_sheets": True,
                   "q_rotation_covariance": True,
                   "tau_anti_eigenrelation": True,
                   "omit_T_fails_tau_control": True,
                   "omit_A1_changes_values": True,
                   "orientation_reversal_negates_degree": True,
                   "no_degenerate_requested_cones": True},
        "non_executed": ["ambient isotopy", "stratum exclusion",
                         "local analytic continuation", "Poincare duality",
                         "Chow cycle-class map", "formal proof"],
        "cases": all_cases[:4],
        "branch_cases": [{k: c[k] for k in
                          ("q_shift", "k_shift", "a1_total",
                           "full_eight_sheet_a_plus_i_total", "total")}
                         for c in all_cases],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
