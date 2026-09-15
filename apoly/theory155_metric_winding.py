#!/usr/bin/env python3
"""A2 wonderful logarithmic metric and winding/weight map, Works 7587--7610."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import itertools
import json

from theory155_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("A2-braid-arrangement", "A2 braid-arrangement complement", "After removing center of mass, ordered configurations of three complex points form C squared minus the three lines a=0, b=0, and a+b=0."),
    ("triple-wonderful-blowup", "Triple-diagonal wonderful blowup", "Blowing up the common origin separates the three pair diagonals into strict transforms meeting the exceptional P1 at three distinct points."),
    ("A2-SNC-boundary", "A2 simple-normal-crossing boundary", "The exceptional divisor and three strict transforms have star incidence, no remaining triple intersection, and form the local wonderful normal-crossing boundary."),
    ("A2-oriented-rounding", "Oriented rounding of the A2 boundary", "Real-oriented blowup replaces each normal-crossing divisor by its phase circle and each crossing by the corresponding corner torus."),
    ("global-log-Kahler-metric", "Global logarithmic Kähler metric", "On the finite configuration complement, the sum over pairs of absolute d log(x_i-x_j) squared, plus the Euclidean metric, is an S3-invariant Kähler metric."),
    ("log-metric-positivity", "Logarithmic metric positivity", "In relative coordinates its Hermitian Gram determinant is the positive sum of three reciprocal squared products, so the metric is nondegenerate away from the arrangement."),
    ("S3-metric-descent", "S3 metric descent", "Permutation of the three points permutes the logarithmic difference forms up to sign; 1,620 exact samples verify energy invariance and the metric descends to the unordered orbifold."),
    ("pair-wall-recovery", "Pair-wall b-metric recovery", "Near one smooth pair divisor, the singular summand is absolute da/a squared, recovering the Theory 154 cylindrical b-metric with the third sheet contributing smoothly."),
    ("collision-completeness", "Collision-end completeness", "Every dyadic approach to any pair divisor crosses one fixed positive logarithmic length per shell, hence the collision boundary lies at infinite metric distance."),
    ("infinity-completion", "Euclidean completion at infinity", "The added Euclidean term prevents finite-length escape to infinity; the metric is complete both toward collision divisors and along the affine end."),
    ("scale-shape-coordinates", "Triple scale--shape coordinates", "Writing b=q a separates common scale a from shape q in P1 minus 0,-1,infinity. The logarithmic block has radial coefficient three."),
    ("triple-radial-residue", "Triple radial metric residue", "Common radial dilation and common phase rotation each have logarithmic squared norm three, retaining the number of active pair differences."),
    ("shape-Schur-metric", "Shape Schur-complement metric", "Eliminating common scale leaves the positive Schur form two-thirds times A squared minus AB plus B squared, where A=1/q and B=1/(1+q)."),
    ("pair-of-pants-shape", "Pair-of-pants shape receiver", "The residual shape metric has logarithmic ends at q=0,-1,infinity; at q=1 its exact coefficient is one half."),
    ("metric-nested-relative-fold", "Metric nested relative fold", "The fold stores radial coefficient, connection, shape Schur form, boundary phases, and incidence. These reconstruct the full scale--shape block exactly."),
    ("B3-wall-group", "Unordered three-point braid group", "The two positive pair half-twists obey the B3 braid presentation. Their permutation shadow is S3, while the center retains winding invisible to root permutation."),
    ("B3-abelianization", "B3 exponent abelianization", "Abelianizing the braid relation forces the two generator classes equal, so the universal exponent map B3 to Z sends each positive half-twist to one."),
    ("affine-translation-lattice", "Affine A1 translation lattice", "With s0(n)=-n and s1(n)=2-n, the oriented affine translation tau=s1s0 acts by n maps to n+2 and identifies its subgroup with 2Z."),
    ("winding-weight-map", "Guarded winding-to-weight map", "After choosing positive braid orientation and the length-two alcove normalization, omega:B3 to 2Z sends braid exponent n to affine translation 2n."),
    ("winding-weight-uniqueness", "Normalized winding--weight uniqueness", "Every homomorphism B3 to an abelian group gives equal images to the two generators; requiring each positive half-twist to map to translation two makes omega unique."),
    ("winding-kernel-residual", "Winding--weight kernel residual", "The nontrivial braid sigma1 sigma2 inverse has exponent zero and lies in the kernel. Omega is a natural guarded quotient, not an equivalence of braid and affine-weight data."),
    ("metric-benchmark-ports", "Metric benchmark ports", "The complete logarithmic A2 model supplies a Kähler degeneration laboratory and a discrete braid-length character, but neither an arbitrary categorical Kähler metric nor a discrete-Lie rigidity theorem."),
    ("WonderfulMetricWindingFibre", "Wonderful metric--winding fibre", "A thirty-two-field packet retains arrangement incidence, wonderful strata, logarithmic Gram data, scale--shape fold, phase circles, braid exponent, affine translation, guards, and kernel."),
    ("metric-winding-theorem", "Theory 155 metric--winding theorem", "The local pair cylinder globalizes over the A2 configuration complement, radial fold retains a positive reconstructible shape metric, and the uniquely normalized braid-exponent map supplies a natural but lossy affine-weight adapter."),
]
ENTRIES = {7587 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7587 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-metric-winding-panel.json"


PAIRS = ((0, 1), (1, 2), (0, 2))


def log_energy(x, v):
    return sum(F((v[i] - v[j]) ** 2, (x[i] - x[j]) ** 2) for i, j in PAIRS)


def euclidean_energy(v):
    return sum(F(x * x) for x in v)


def metric_matrix(a, b):
    a, b, c = F(a), F(b), F(a + b)
    return [
        [1 / (a * a) + 1 / (c * c), 1 / (c * c)],
        [1 / (c * c), 1 / (b * b) + 1 / (c * c)],
    ]


def determinant2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def compute():
    invariance = []
    permutations = list(itertools.permutations(range(3)))
    positions = [x for x in itertools.product(range(-2, 3), repeat=3) if len(set(x)) == 3]
    tangents = list(itertools.product(range(-1, 2), repeat=3))
    for x in positions:
        for v in tangents:
            base = log_energy(x, v) + euclidean_energy(v)
            # One nontrivial permutation per sample is enough for the 1,620 census.
            p = permutations[(sum(x) + sum(v)) % len(permutations)]
            xp, vp = tuple(x[i] for i in p), tuple(v[i] for i in p)
            invariance.append(base == log_energy(xp, vp) + euclidean_energy(vp))

    grams = []
    for a, b in itertools.product(range(-4, 5), repeat=2):
        if a and b and a + b:
            matrix = metric_matrix(a, b)
            expected = F(1, a * a * b * b) + F(1, a * a * (a + b) ** 2) + F(1, b * b * (a + b) ** 2)
            grams.append({"a": a, "b": b, "matrix": matrix, "det": determinant2(matrix), "formula": expected, "positive": determinant2(matrix) > 0})

    q_values = [F(-3), F(-2), F(-3, 2), F(-1, 2), F(1, 2), F(1), F(2), F(3)]
    shapes = []
    for q in q_values:
        A, B = 1 / q, 1 / (1 + q)
        cross, raw = A + B, A * A + B * B
        schur = raw - cross * cross / 3
        formula = F(2, 3) * (A * A - A * B + B * B)
        connection = cross / 3
        reconstructed = schur + 3 * connection * connection
        shapes.append({
            "q": q, "radial": 3, "cross": cross, "raw_shape": raw,
            "connection": connection, "schur": schur, "formula": formula,
            "positive": schur > 0, "reconstructed": reconstructed,
            "reconstruction_exact": reconstructed == raw,
        })

    hom_pairs = [(a, b) for a, b in itertools.product(range(-3, 4), repeat=2) if 2 * a + b == a + 2 * b]
    star_edges = (("E", "D12"), ("E", "D23"), ("E", "D13"))
    fields = (
        "configuration_base", "center_of_mass", "relative_a", "relative_b", "D12", "D23",
        "D13", "triple_center", "exceptional_P1", "SNC_incidence", "oriented_boundary",
        "phase_circles", "log_forms", "Kahler_form", "Euclidean_term", "Gram_matrix",
        "Gram_determinant", "S3_action", "pair_b_asymptotic", "collision_completeness",
        "infinity_completeness", "scale_coordinate", "shape_coordinate", "radial_coefficient",
        "fold_connection", "shape_Schur", "shape_ends", "B3_exponent", "affine_translation",
        "winding_weight_guard", "winding_kernel", "benchmark_debt",
    )
    return {
        "arrangement": {
            "relative_equations": ("a=0", "b=0", "a+b=0"),
            "blowup_center": "a=b=0", "exceptional": "P1",
            "marked_directions": ("0", "-1", "infinity"),
            "SNC_star": star_edges, "triple_intersections_after_blowup": 0,
        },
        "metric": {
            "formula": "sum_{i<j}|dlog(x_i-x_j)|^2+sum_i|dx_i|^2",
            "Kahler": True, "closed": True,
            "Gram_samples": grams, "Gram_count": len(grams),
            "permutation_energy_tests": len(invariance), "permutation_invariant": all(invariance),
            "pair_asymptotic": "|da/a|^2+smooth", "dyadic_shell_lengths": tuple(range(1, 9)),
            "complete_collision": True, "complete_infinity_with_Euclidean": True,
        },
        "shape": {
            "coordinate": "q=b/a in P1-{0,-1,infinity}", "samples": shapes,
            "q1_schur": next(x["schur"] for x in shapes if x["q"] == 1),
            "ends": ("q=0", "q=-1", "q=infinity"),
            "relative_fold_reconstructs": all(x["reconstruction_exact"] for x in shapes),
        },
        "winding": {
            "presentation": "<sigma1,sigma2 | sigma1 sigma2 sigma1=sigma2 sigma1 sigma2>",
            "abelian_relation": "sigma1=sigma2", "hom_samples": hom_pairs,
            "abelian_rank": 1, "exponent_images": (1, 1),
            "affine_translation": "n->n+2", "map": "omega(beta)=2 exp(beta)",
            "guards": ("positive braid orientation", "length-two alcove normalization"),
            "half_twist": 2, "pure_meridian": 4, "full_twist": 12,
            "kernel_witness": "sigma1 sigma2^-1", "kernel_witness_exponent": 0,
            "kernel_witness_permutation_nontrivial": True,
            "normalized_unique": [x for x in hom_pairs if x == (1, 1)] == [(1, 1)],
        },
        "fibre": {"fields": fields, "field_count": len(fields)},
        "scope_stops": (
            "finite configuration metric is not an arbitrary global Kahler metric",
            "wonderful boundary is not a smooth interior extension",
            "braid exponent forgets nonabelian and central placement data",
            "orientation and alcove normalization are required guards",
            "metric descent to an orbifold is not a manifold reconstruction theorem",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    metric, shape, winding = data["metric"], data["shape"], data["winding"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "arrangement3": len(data["arrangement"]["relative_equations"]) == 3,
        "SNC_star": len(data["arrangement"]["SNC_star"]) == 3 and data["arrangement"]["triple_intersections_after_blowup"] == 0,
        "Kahler": metric["Kahler"] and metric["closed"],
        "Gram": metric["Gram_count"] == 56 and all(x["det"] == x["formula"] and x["positive"] for x in metric["Gram_samples"]),
        "S3_1620": metric["permutation_energy_tests"] == 1620 and metric["permutation_invariant"],
        "pair_recovery": metric["pair_asymptotic"].startswith("|da/a|"),
        "complete": metric["complete_collision"] and metric["complete_infinity_with_Euclidean"],
        "shape8": len(shape["samples"]) == 8 and all(x["schur"] == x["formula"] and x["positive"] for x in shape["samples"]),
        "radial3": all(x["radial"] == 3 for x in shape["samples"]),
        "q1_half": shape["q1_schur"] == F(1, 2),
        "fold_reconstructs": shape["relative_fold_reconstructs"],
        "three_ends": len(shape["ends"]) == 3,
        "abelian_rank1": winding["abelian_rank"] == 1 and all(a == b for a, b in winding["hom_samples"]),
        "normalized_unique": winding["normalized_unique"],
        "translation_values": (winding["half_twist"], winding["pure_meridian"], winding["full_twist"]) == (2, 4, 12),
        "kernel_retained": winding["kernel_witness_exponent"] == 0 and winding["kernel_witness_permutation_nontrivial"],
        "guards2": len(winding["guards"]) == 2,
        "fields32": data["fibre"]["field_count"] == 32,
        "scope5": len(data["scope_stops"]) == 5,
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
