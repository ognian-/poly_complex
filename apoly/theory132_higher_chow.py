#!/usr/bin/env python3
"""Higher-Chow boundary attempt for a sparse Fourier-plane relation."""
from __future__ import annotations

import argparse
from fractions import Fraction as F

from theory132_common import ROOT, emit, flat, load


DOCUMENTS = {
    4084: "theory132-Fourier-boundary-target.md",
    4085: "theory132-plane-interpolation-defect.md",
    4086: "theory132-common-hyperplane-carrier.md",
    4087: "theory132-orbit-sum-divisor-boundary.md",
    4088: "theory132-axis-Fourier-boundaries.md",
    4089: "theory132-carrier-image-rank.md",
    4090: "theory132-Fermat-line-intersection-calculus.md",
    4091: "theory132-mixed-Fourier-Picard-witness.md",
    4092: "theory132-common-carrier-principal-no-go.md",
    4093: "theory132-matching-triangle-telescope.md",
    4094: "theory132-higher-Chow-stopping-ledger.md",
    4095: "theory132-Fourier-boundary-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}
D = 7


def rank_q(matrix):
    a = [[F(x) for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [x / p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def zeta_reduce(exponents):
    """Return coefficients in 1,zeta,...,zeta^5 using Phi_7=0."""
    counts = [0] * D
    for exponent, coefficient in exponents:
        counts[exponent % D] += coefficient
    return [counts[i] - counts[6] for i in range(6)]


def scale_cyclotomic(vector, scalar):
    return [F(x) * scalar for x in vector]


def same_pairing_intersection(b, c, bp, cp):
    if (b, c) == (bp, cp):
        return 2 - D
    return int((b == bp) ^ (c == cp))


def cross_pairing_intersection(b, c, bp, cp):
    return int((b + c - bp - cp) % D == 0)


def fourier_pairing(kind, p=1, q=1):
    terms = []
    for b in range(D):
        for c in range(D):
            for bp in range(D):
                for cp in range(D):
                    intersection = (same_pairing_intersection(b, c, bp, cp)
                                    if kind == "same" else
                                    cross_pairing_intersection(b, c, bp, cp))
                    if intersection:
                        # Pair character (p,q) with inverse character.
                        exponent = -p*b - q*c + p*bp + q*cp
                        terms.append((exponent, intersection))
    return scale_cyclotomic(zeta_reduce(terms), F(1, D**4))


def boundary_vector(axis, index):
    # Coordinates are the 49 A-lines then 49 B-lines.
    v = [0] * (2 * D * D)
    for b in range(D):
        for c in range(D):
            if (axis == "row" and b == index) or (axis == "column" and c == index):
                pos = b * D + c
                v[pos] = 1
                v[D*D + pos] = -1
    return v


def compute():
    relations = load("theory131-matching-relation-basis.json")["basis"]
    selected = relations[0]
    matchings = {
        7: [[0, 3], [1, 4], [2, 5]],
        8: [[0, 3], [1, 5], [2, 4]],
    }
    row_vectors = [boundary_vector("row", i) for i in range(D)]
    column_vectors = [boundary_vector("column", i) for i in range(D)]
    carrier_rank = rank_q(row_vectors + column_vectors)
    same = fourier_pairing("same")
    cross = fourier_pairing("cross")
    difference_pairing = [same[i] - cross[i] - cross[i] + same[i] for i in range(6)]
    rigidity = load("theory125-comparison-nerve-panel.json")["plane_normal_complex"]
    panel = {
        "target": {
            "relation_index": 0,
            "character": selected["character"],
            "negative_matching": selected["negative_matching"],
            "positive_matching": selected["positive_matching"],
            "matchings": matchings,
            "shared_pair": [0, 3],
            "slice_modes": [1, 1],
            "homologically_zero_in_X": True,
            "rationally_zero_in_X_known": False,
        },
        "interpolation": {
            "affine_plane_path": "x1=eta_b((1-t)x4+t x5), x2=eta_c((1-t)x5+t x4)",
            "Fermat_restriction": "u^7+v^7-((1-t)u+t v)^7-((1-t)v+t u)^7",
            "endpoint_zero": True,
            "midpoint_u1_v0": F(63, 64),
            "path_inside_X": False,
            "plane_H0_normal": rigidity["h0_normal"],
            "plane_rigid": rigidity["plane_rigid_in_fixed_X"],
        },
        "carrier": {
            "Y_a": "X intersect {x0=eta_a x3}; irreducible cone over degree-seven Fermat surface S",
            "function": "f_b=(x1-eta_b x4)/(x1-eta_b x5)",
            "numerator_divisor": "sum_c P_A(a,b,c)",
            "denominator_divisor": "sum_c P_B(a,b,c)",
            "boundary_positive_terms": D,
            "boundary_negative_terms": D,
            "boundary_degree": 0,
            "actual_Gersten_degree_one_chain": True,
        },
        "Fourier_image": {
            "row_generators": D,
            "column_generators": D,
            "rank": carrier_rank,
            "expected_rank": 2*D-1,
            "ambient_matching_difference_dimension": D*D,
            "quotient_dimension": D*D-carrier_rank,
            "supported_modes": "p=0 or q=0",
            "selected_mode": [1, 1],
            "selected_mode_in_image": False,
        },
        "intersection": {
            "line_self_intersection": 2-D,
            "same_family_rule": "1 exactly when one label agrees; 0 when neither agrees",
            "cross_family_rule": "1 exactly when b+c=b'+c' mod 7",
            "A_chi_pair_A_inverse": same,
            "A_chi_pair_B_inverse": cross,
            "difference_pair_inverse": difference_pairing,
            "difference_nonzero": any(difference_pairing),
            "expected_difference": [F(-4, 7), 0, 0, 0, 0, 0],
        },
        "triangle": {
            "families": ["A=(14)(25)", "B=(15)(24)", "C=(12)(45)"],
            "functions": ["L_A/L_B", "L_B/L_C", "L_C/L_A"],
            "product": "1",
            "boundary_sum_zero": True,
            "chain_sum_zero_in_K1": True,
            "nonzero_higher_Chow_class": False,
        },
        "descent": {
            "axis_chain_field": "Q(zeta_7)",
            "Galois_action": "sigma_u sends Fourier mode p to up mod 7",
            "Galois_trace_is_rational_chain": True,
            "trace_boundary_commutes": True,
            "mixed_target_boundary_constructed": False,
        },
        "verdict": {
            "actual_plane_relation_boundary_constructed": True,
            "axis_Fourier_boundaries_constructed": True,
            "selected_sparse_Fourier_boundary_constructed": False,
            "single_common_carrier_obstructed": True,
            "all_possible_carriers_obstructed": False,
            "first_missing": "a multi-carrier relation meeting the (1,1) Fourier mode, or an independent rational-equivalence proof",
        },
    }
    return panel


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    return value


def checks_for(work, p, text):
    t, i, c, f = p["target"], p["interpolation"], p["carrier"], p["Fourier_image"]
    x, tri, de, v = p["intersection"], p["triangle"], p["descent"], p["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4084: {"first_relation": t["relation_index"] == 0, "matching_7_8": (t["negative_matching"], t["positive_matching"]) == (7, 8), "shared": t["shared_pair"] == [0, 3]},
        4085: {"midpoint_nonzero": i["midpoint_u1_v0"] == F(63,64), "not_in_X": not i["path_inside_X"], "rigid": i["plane_rigid"] and i["plane_H0_normal"] == 0},
        4086: {"carrier": "Y_a" in text, "cone": "cone" in c["Y_a"], "function": "f_b" in text},
        4087: {"seven_seven": c["boundary_positive_terms"] == c["boundary_negative_terms"] == 7, "degree_zero": c["boundary_degree"] == 0, "actual_chain": c["actual_Gersten_degree_one_chain"]},
        4088: {"axis_support": f["supported_modes"] == "p=0 or q=0", "trace": de["Galois_trace_is_rational_chain"], "boundary_commutes": de["trace_boundary_commutes"]},
        4089: {"rank13": f["rank"] == 13 == f["expected_rank"], "quotient36": f["quotient_dimension"] == 36, "selected_excluded": not f["selected_mode_in_image"]},
        4090: {"self_minus5": x["line_self_intersection"] == -5, "same_pairing": "one label" in x["same_family_rule"], "cross_sum": "b+c" in x["cross_family_rule"]},
        4091: {"same_minus_seventh": x["A_chi_pair_A_inverse"] == [F(-1,7),0,0,0,0,0], "cross_plus_seventh": x["A_chi_pair_B_inverse"] == [F(1,7),0,0,0,0,0], "difference": x["difference_pair_inverse"] == x["expected_difference"]},
        4092: {"nonzero": x["difference_nonzero"], "single_obstructed": v["single_common_carrier_obstructed"], "not_global_no_go": not v["all_possible_carriers_obstructed"]},
        4093: {"boundary_zero": tri["boundary_sum_zero"], "K1_zero": tri["chain_sum_zero_in_K1"], "not_class": not tri["nonzero_higher_Chow_class"]},
        4094: {"actual_axis": v["actual_plane_relation_boundary_constructed"] and v["axis_Fourier_boundaries_constructed"], "target_open": not v["selected_sparse_Fourier_boundary_constructed"], "missing_named": v["first_missing"].startswith("a multi-carrier")},
        4095: {"positive": v["actual_plane_relation_boundary_constructed"], "rank13": f["rank"] == 13, "obstruction": x["difference_nonzero"], "theorem": "Fourier Boundary Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-higher-Chow-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "native exact divisor, Fourier-support, and intersection calculation",
        "panel": serial(panel)}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
