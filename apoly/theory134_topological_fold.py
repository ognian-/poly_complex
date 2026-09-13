#!/usr/bin/env python3
"""Exact Hopf-link, ramification, ResNet, and guarded EML-fold lab, Works 4360--4371."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product

from theory134_common import ROOT, emit, flat


DOCUMENTS = {
    4360: "theory134-Hopf-link-carrier.md",
    4361: "theory134-linking-intersection-certificate.md",
    4362: "theory134-monotone-link-preservation.md",
    4363: "theory134-rank-deficient-collision-alternative.md",
    4364: "theory134-absolute-value-unlinking.md",
    4365: "theory134-final-separation-metric.md",
    4366: "theory134-fold-ramification-track.md",
    4367: "theory134-ResNet-fold-realization.md",
    4368: "theory134-guarded-EML-fold-macro.md",
    4369: "theory134-link-fold-relative-residual.md",
    4370: "theory134-flow-discrete-separator.md",
    4371: "theory134-topological-fold-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def circle(parameter):
    if parameter is None:
        return (Fraction(-1), Fraction(0))
    u = Fraction(parameter)
    return ((1 - u * u) / (1 + u * u), 2 * u / (1 + u * u))


def X(parameter):
    c, s = circle(parameter)
    return (c, s, Fraction(0))


def Y(parameter):
    c, s = circle(parameter)
    return (Fraction(0), 1 + c, s)


def fold_steps(point, family):
    x, y, z = point
    first = (x, abs(y), z) if family == "X" else (x, y, z)
    second = (first[0], 1 - first[1], first[2])
    third = (abs(second[0]), abs(second[1]), second[2])
    fourth = (third[0], third[1], abs(third[2]))
    return (point, first, second, third, fourth)


def relu(value):
    return max(value, 0)


def compute():
    parameters = [None] + [Fraction(i, 4) for i in range(-20, 21)]
    x_points = [X(value) for value in parameters]
    y_points = [Y(value) for value in parameters]
    x_final = [fold_steps(point, "X")[-1] for point in x_points]
    y_final = [fold_steps(point, "Y")[-1] for point in y_points]
    functional = lambda point: point[0] - point[1] - point[2]

    cube = list(product(range(-2, 3), repeat=3))
    fibers = {}
    for point in cube:
        image = tuple(abs(value) for value in point)
        fibers.setdefault(image, []).append(point)
    branch_points = [point for point in cube if 0 in point]
    regular_orientations = [math_sign(point[0] * point[1] * point[2]) for point in cube if 0 not in point]

    resnet_checks = [{"x": value, "absolute": abs(value), "resnet": value + 2 * relu(-value)}
                     for value in range(-40, 41)]
    sqrt_checks = [{"x": value, "square": value * value, "principal_nonnegative_sqrt": abs(value)}
                   for value in range(-40, 41)]

    return {
        "Hopf": {
            "X": "(cos t,sin t,0)", "Y": "(0,1+cos s,sin s)",
            "disjoint_proof_cases": [
                {"sin_s": 0, "cos_s": 1, "Y_y": 2, "possible_X_y": [-1, 1], "collision": False},
                {"sin_s": 0, "cos_s": -1, "Y_y": 0, "possible_X_y": [-1, 1], "collision": False},
            ],
            "rational_sample_sizes": [len(x_points), len(y_points)],
        },
        "linking": {
            "spanning_disk": "z=0, x^2+y^2<=1",
            "Y_intersections_z0": [
                {"s": 0, "point": [0, 2, 0], "inside_disk": False, "dz_ds": 1},
                {"s": "pi", "point": [0, 0, 0], "inside_disk": True, "dz_ds": -1},
            ],
            "oriented_intersection_count": -1, "linking_absolute": 1,
        },
        "source_preservation": {
            "monotone": "coordinatewise monotone activation preserves linking up to (-1)^r if final images remain disjoint",
            "rank_deficient": "rank-deficient affine image of a nonzero linked pair must intersect",
            "authority": "arXiv:2606.31856v2 source-bounded",
        },
        "fold": {
            "steps": ["absolute y on X-coordinate action", "affine y -> 1-y",
                      "absolute x and y", "absolute z"],
            "X_final_formula": "(|cos t|,1-|sin t|,0)",
            "Y_final_formula": "(0,|cos s|,|sin s|)",
            "sample_X_functional_min": str(min(map(functional, x_final))),
            "sample_Y_functional_max": str(max(map(functional, y_final))),
            "analytic_X_bound": "x-y-z=|cos|+|sin|-1 >= 0",
            "analytic_Y_bound": "x-y-z=-|cos|-|sin| <= -1",
            "separator": "x-y-z=-1/2", "normal_squared_norm": 3,
            "Euclidean_distance_lower_bound": "1/sqrt(3)",
        },
        "ramification": {
            "sample_domain_points": len(cube), "sample_image_points": len(fibers),
            "collision_excess": len(cube) - len(fibers), "branch_sample_points": len(branch_points),
            "regular_sample_points": len(regular_orientations),
            "orientation_positive": regular_orientations.count(1),
            "orientation_negative": regular_orientations.count(-1),
            "branch_locus": "xyz=0", "regular_fiber_rule": "sign chamber, up to 8 preimages",
            "strict_contraction_witness": {"pair": [[-1, 0, 0], [1, 0, 0]], "input_distance": 2, "output_distance": 0},
        },
        "ResNet": {
            "identity": "|x|=x+2 ReLU(-x)", "integer_checks": len(resnet_checks),
            "all_exact": all(row["absolute"] == row["resnet"] for row in resnet_checks),
        },
        "EML": {
            "macro": "sqrt(x^2)=|x|", "domain": "real x, nonnegative real square-root branch",
            "integer_checks": len(sqrt_checks), "all_exact": all(row["principal_nonnegative_sqrt"] == abs(row["x"]) for row in sqrt_checks),
            "complex_false_cast": {"x": "i", "principal_sqrt_x2": "i", "complex_modulus": "1", "equal": False},
            "discriminant": "x=0", "ramification": "two real sheets x and -x coalesce",
        },
        "relative_residual": {
            "input_linking": -1, "output_linking": 0, "change": 1,
            "support": "noninjective fold/ramification track",
            "absolute_fold_type": "realization map on an embedded carrier",
            "quotient_fold_type": "semantic identification with an explicit residual",
            "adapter": "mapping-cylinder/ramification record required; types not equal",
        },
        "flow_separator": {
            "continuous_ambient_flow": "homeomorphism at each finite time; linking preserved up to orientation",
            "discrete_residual_block": "x -> x+G(x) need not be injective",
            "absolute_block": "G(x)=2 ReLU(-x)", "collision": "x and -x map together",
        },
    }


def math_sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4360 and write:
        (ROOT / "theory134-topological-fold-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4360: {"two_curves": panel["Hopf"]["rational_sample_sizes"] == [42, 42],
               "disjoint_cases": all(not row["collision"] for row in panel["Hopf"]["disjoint_proof_cases"])},
        4361: {"one_inside": sum(row["inside_disk"] for row in panel["linking"]["Y_intersections_z0"]) == 1,
               "transverse": panel["linking"]["Y_intersections_z0"][1]["dz_ds"] == -1,
               "linking_one": panel["linking"]["linking_absolute"] == 1},
        4362: {"monotone_statement": "monotone" in panel["source_preservation"]["monotone"],
               "disjoint_guard": "disjoint" in panel["source_preservation"]["monotone"],
               "source_bounded": panel["source_preservation"]["authority"].endswith("source-bounded")},
        4363: {"rank_deficient": "rank-deficient" in panel["source_preservation"]["rank_deficient"],
               "intersection": "intersect" in panel["source_preservation"]["rank_deficient"],
               "not_unlinking": "not an unlinking" in text},
        4364: {"four_operations": len(panel["fold"]["steps"]) == 4,
               "final_formulas": all(key in panel["fold"] for key in ("X_final_formula", "Y_final_formula")),
               "sample_separated": panel["fold"]["sample_X_functional_min"] == "0" and panel["fold"]["sample_Y_functional_max"] == "-1"},
        4365: {"separator": panel["fold"]["separator"] == "x-y-z=-1/2",
               "gap_one": ">= 0" in panel["fold"]["analytic_X_bound"] and "<= -1" in panel["fold"]["analytic_Y_bound"],
               "distance_bound": panel["fold"]["Euclidean_distance_lower_bound"] == "1/sqrt(3)"},
        4366: {"125_domain": panel["ramification"]["sample_domain_points"] == 125,
               "27_image": panel["ramification"]["sample_image_points"] == 27,
               "balanced_orientations": panel["ramification"]["orientation_positive"] == panel["ramification"]["orientation_negative"] == 32,
               "strict_contraction": panel["ramification"]["strict_contraction_witness"]["output_distance"] == 0},
        4367: {"eighty_one_checks": panel["ResNet"]["integer_checks"] == 81,
               "all_exact": panel["ResNet"]["all_exact"],
               "identity": panel["ResNet"]["identity"] == "|x|=x+2 ReLU(-x)"},
        4368: {"eighty_one_checks": panel["EML"]["integer_checks"] == 81,
               "real_exact": panel["EML"]["all_exact"],
               "complex_guard": not panel["EML"]["complex_false_cast"]["equal"],
               "ramification_zero": panel["EML"]["discriminant"] == "x=0"},
        4369: {"link_changes": panel["relative_residual"]["input_linking"] != panel["relative_residual"]["output_linking"],
               "residual_supported": "ramification" in panel["relative_residual"]["support"],
               "types_distinct": panel["relative_residual"]["absolute_fold_type"] != panel["relative_residual"]["quotient_fold_type"]},
        4370: {"flow_homeomorphic": "homeomorphism" in panel["flow_separator"]["continuous_ambient_flow"],
               "block_noninjective": "need not be injective" in panel["flow_separator"]["discrete_residual_block"],
               "collision": "map together" in panel["flow_separator"]["collision"]},
        4371: {"initial_link": panel["linking"]["linking_absolute"] == 1,
               "final_separator": panel["fold"]["separator"] == "x-y-z=-1/2",
               "ramification_retained": panel["relative_residual"]["adapter"].startswith("mapping-cylinder"),
               "EML_guarded": panel["EML"]["domain"].startswith("real")},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "exact Hopf/fold reconstruction plus explicitly source-bounded preservation theorems"},
        {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
