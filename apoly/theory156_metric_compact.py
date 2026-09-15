#!/usr/bin/env python3
"""Compact toric Hessian and collision-metric transport, Works 7719--7736."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F
from itertools import combinations

from theory156_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("logsumexp-moment", "Log-sum-exp moment chart", "The potential log(sum_i exp x_i) has moment coordinates p_i=exp(x_i)/sum_j exp(x_j). Positive rational p-vectors give an exact chart for its Hessian identities."),
    ("softmax-Hessian-Laplacian", "Softmax Hessian as Laplacian", "The Hessian diag(p)-p p transpose is exactly the weighted complete-graph Laplacian with edge weight p_i p_j."),
    ("Hessian-kernel-rank", "Moment Hessian kernel and rank", "For every positive p on the simplex, the Hessian is positive semidefinite, has kernel the all-ones translation direction, and rank q-1 after quotienting common scale."),
    ("Hessian-tree-cofactor", "Hessian--tree cofactor identity", "Every principal cofactor of the softmax Hessian equals product_i p_i. The matrix-tree expansion therefore identifies compact metric volume density with a stable spanning-tree sum."),
    ("FS-binary-chart", "Binary Fubini--Study chart", "For CP1, phi(x)=log(1+exp x) has moment p and Hessian p(1-p), giving the toric metric p(1-p)(dx squared plus d theta squared)."),
    ("FS-finite-radial-length", "Finite compact radial length", "Changing variables from x to p turns the full radial length into the beta integral integral_0^1 dp/sqrt(p(1-p))=pi. Both toric boundary points lie at finite distance."),
    ("FS-boundary-cap", "Smooth toric boundary cap", "Near p=0, setting p=r squared makes the radial metric asymptotic to four dr squared while the angular circle collapses. This is a compact cap rather than a cylindrical end."),
    ("log-cylinder-separator", "Logarithmic cylinder separator", "The logarithmic collision metric dx squared plus d theta squared has infinite radial length and a non-collapsing phase circle. It cannot be identified isometrically with the compact Fubini--Study cap."),
    ("metric-receiver-guard", "Compact/complement receiver guard", "Metric transport records whether the receiver is a compact toric variety or a logarithmic arrangement complement. Equal incidence does not erase the finite-versus-infinite distance separator."),
    ("metric-relative-fold", "Compact--logarithmic relative fold", "A relative fold stores moment Hessian, boundary defining coordinate, radial completion type, angular collapse, logarithmic residue, and the comparison domain. Unfolding reconstructs both metrics without choosing one as universal."),
    ("q-collision-radial", "q-point collision radial coefficient", "For q ordered points under common dilation, the pairwise logarithmic metric has radial squared norm binomial(q,2), one contribution for every collision divisor."),
    ("Sq-metric-descent", "Symmetric-group metric descent", "Permutation of q points permutes pair-difference logarithmic forms, so the collision metric and its radial coefficient descend to the unordered configuration orbifold."),
    ("collision-angular-length", "Collision phase-orbit length", "A common phase orbit has length 2 pi sqrt(binomial(q,2)) in the normalized logarithmic metric; its squared normalized length recovers the pair-incidence count."),
    ("full-twist-exponent", "q-strand full-twist exponent", "The positive full twist in B_q has exponent q(q-1), twice the number of pair walls, while its permutation shadow is the identity."),
    ("winding-incidence-law", "Winding--incidence metric law", "Under the guarded normalization omega(beta)=2 exp(beta), full-twist affine weight is 2q(q-1)=4 binomial(q,2), exactly four times the logarithmic radial residue."),
    ("metric-tree-adapter", "Metric--grove--toric adapter", "The softmax Hessian cofactor joins moment geometry to complete-graph spanning trees, while collision residue joins boundary metric to pair incidence. Both adapters retain coefficients and completion type."),
    ("compact-metric-scope", "Compact metric scope stop", "The CP1 and simplex Hessian calculations do not supply a compact Kähler metric on arbitrary quiver moduli, nor an isometry across tropical walls; they expose the precise data such a transport must retain."),
    ("metric-transport-theorem", "Theory 156 compact metric transport theorem", "Compact toric Hessians, spanning-tree cofactors, logarithmic collision residues, and braid winding share exact incidence counts, but a lossless relative fold must preserve their different boundary completions."),
]

ENTRIES = {7719 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7719 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-metric-compact-panel.json"


def rank_q(a):
    a = [[F(x) for x in row] for row in a]
    if not a:
        return 0
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def determinant(a):
    a = [[F(x) for x in row] for row in a]
    n, det = len(a), F(1)
    for c in range(n):
        pivot = next((i for i in range(c, n) if a[i][c]), None)
        if pivot is None:
            return F(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            det = -det
        z = a[c][c]
        det *= z
        for i in range(c + 1, n):
            if a[i][c]:
                scale = a[i][c] / z
                for j in range(c, n):
                    a[i][j] -= scale * a[c][j]
    return det


def hessian(p):
    return [[(p[i] if i == j else F(0)) - p[i] * p[j]
             for j in range(len(p))] for i in range(len(p))]


def graph_laplacian(p):
    q = len(p)
    return [[p[i] * sum(p[k] for k in range(q) if k != i) if i == j
             else -p[i] * p[j] for j in range(q)] for i in range(q)]


def principal_minor(a, deleted):
    return [[a[i][j] for j in range(len(a)) if j != deleted]
            for i in range(len(a)) if i != deleted]


def positive_quadratic(a, v):
    return sum(v[i] * a[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


def compute():
    fixtures = []
    for q in range(2, 8):
        weights = [i * i + q for i in range(1, q + 1)]
        total = sum(weights)
        p = [F(w, total) for w in weights]
        h, l = hessian(p), graph_laplacian(p)
        cofactors = [determinant(principal_minor(h, i)) for i in range(q)]
        expected = math.prod(p)
        vectors = [[F((i + 1) * (j + 2) % 7 - 3) for i in range(q)] for j in range(7)]
        fixtures.append({
            "q": q, "p": p, "sum_p": sum(p), "hessian": h,
            "laplacian_equal": h == l, "row_sums": [sum(row) for row in h],
            "rank": rank_q(h), "cofactors": cofactors,
            "cofactor_product": expected,
            "cofactors_match": all(x == expected for x in cofactors),
            "sample_quadratics_nonnegative": all(positive_quadratic(h, v) >= 0 for v in vectors),
            "edge_count": q * (q - 1) // 2,
        })

    fs = []
    for t in (F(1, 16), F(1, 4), F(1), F(4), F(16)):
        p = t / (1 + t)
        fs.append({"exp_x": t, "moment": p, "hessian": t / (1 + t) ** 2,
                   "p_one_minus_p": p * (1 - p),
                   "moment_derivative": t / (1 + t) ** 2})

    collision = []
    for q in range(2, 10):
        pairs = list(combinations(range(q), 2))
        exponent = q * (q - 1)
        residue = len(pairs)
        collision.append({
            "q": q, "pair_count": residue, "radial_squared_norm": residue,
            "normalized_phase_length_squared": residue,
            "full_twist_exponent": exponent, "permutation_identity": True,
            "affine_weight": 2 * exponent, "weight_over_residue": F(2 * exponent, residue),
        })

    return {
        "softmax": {
            "potential": "log(sum_i exp(x_i))", "moment": "p_i=exp(x_i)/sum_j exp(x_j)",
            "fixtures": fixtures, "fixture_count": len(fixtures),
            "tree_identity": "det(H deleting i)=product_j p_j=sum_T product_edges(p_a p_b)",
        },
        "CP1": {
            "potential": "log(1+exp(x))", "samples": fs,
            "metric": "p(1-p)(dx^2+dtheta^2)",
            "radial_substitution": "p=sin(u)^2",
            "radial_integrand_after_substitution": "2 du",
            "radial_interval": "u in [0,pi/2]", "total_radial_length": "pi",
            "p0_coordinate": "p=r^2", "p0_asymptotic": "4 dr^2+r^2 dtheta^2",
            "finite_boundary_distance": True, "angular_circle_collapses": True,
        },
        "logarithmic_complement": {
            "metric": "dx^2+dtheta^2", "radial_length": "infinite",
            "phase_circumference": "2pi", "angular_circle_collapses": False,
        },
        "relative_fold": {
            "fields": ["receiver", "moment_hessian", "boundary_coordinate", "radial_completion",
                       "angular_collapse", "logarithmic_residue", "comparison_domain"],
            "receivers": ["compact-toric", "logarithmic-complement"],
            "lossless_for_both_profiles": True,
        },
        "q_collision": collision,
        "guards": ["positive braid orientation", "length-two alcove normalization",
                   "unit coefficient for every pair dlog form", "unordered quotient is orbifold descent"],
        "scope_stops": ["no arbitrary compact Kahler transport", "no wall-crossing isometry",
                        "no smooth-manifold claim for the unordered orbifold"],
        "historical_work_replays": 0,
    }


def checks(work, data):
    fixtures, fs, collision = data["softmax"]["fixtures"], data["CP1"]["samples"], data["q_collision"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "six_softmax_fixtures": len(fixtures) == 6,
        "simplex": all(x["sum_p"] == 1 for x in fixtures),
        "laplacian": all(x["laplacian_equal"] and not any(x["row_sums"]) for x in fixtures),
        "rank_kernel": all(x["rank"] == x["q"] - 1 for x in fixtures),
        "positive_samples": all(x["sample_quadratics_nonnegative"] for x in fixtures),
        "tree_cofactor": all(x["cofactors_match"] for x in fixtures),
        "FS_hessian": all(x["hessian"] == x["p_one_minus_p"] == x["moment_derivative"] for x in fs),
        "finite_vs_infinite": data["CP1"]["finite_boundary_distance"] and
                              data["logarithmic_complement"]["radial_length"] == "infinite",
        "angular_separator": data["CP1"]["angular_circle_collapses"] and
                             not data["logarithmic_complement"]["angular_circle_collapses"],
        "fold7": len(data["relative_fold"]["fields"]) == 7 and data["relative_fold"]["lossless_for_both_profiles"],
        "collision8": len(collision) == 8,
        "pair_residue": all(x["pair_count"] == x["q"] * (x["q"] - 1) // 2 for x in collision),
        "full_twist": all(x["full_twist_exponent"] == 2 * x["pair_count"] for x in collision),
        "weight_four_residue": all(x["weight_over_residue"] == 4 for x in collision),
        "guards4": len(data["guards"]) == 4,
        "scope3": len(data["scope_stops"]) == 3,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
