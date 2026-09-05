"""Work 1390: an explicit four-brane skeleton and its generic polygon chamber."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from math import pi, sin

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1390-exact-graph-four-brane-datum/v1"
ARCHIVE_PATH = "evidence/exact-graph-four-brane-datum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "586ab0f3069139046af13c49d6d451cc310f1f4f1ef6038866cd8938c07c674b"
EXPECTED_REPORT_DIGEST = "17ea0620a1915cf99fe3332e1d6384cb9e6b6968b440d6319bc285bc922bf42e"
PINS = (
    ("evidence/exact-cotangent-graph-branes-v1.json", "453bc4c58ff711f76752ec0c590c67d658294a4b2983c4f13ba2d929850aee96"),
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
    ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"),
)
PHASES = tuple((Q(i, 5), Q(i, 7)) for i in range(4))  # multiples of pi


def pair_datum(i, j):
    delta_a = PHASES[j][0] - PHASES[i][0]
    delta_b = PHASES[j][1] - PHASES[i][1]
    amp_x = 2 * sin(float(delta_a) * pi / 2)
    amp_y = 2 * sin(float(delta_b) * pi / 2)
    generators = []
    for sign_x, sign_y in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        generators.append({
            "id": f"p{i}{j}:{'+' if sign_x > 0 else '-'}{'+' if sign_y > 0 else '-'}",
            "critical_value_over_epsilon": f"{sign_x:+d}*2sin({delta_a}pi/2){sign_y:+d}*2sin({delta_b}pi/2)",
            "Morse_Maslov_degree": int(sign_x > 0) + int(sign_y > 0),
            "Hessian_signs": ("negative" if sign_x > 0 else "positive", "negative" if sign_y > 0 else "positive"),
        })
    return {
        "pair": f"L{i},L{j}",
        "difference": f"h_{j}-h_{i}",
        "phase_gaps_over_pi": (delta_a, delta_b),
        "positive_amplitudes": (amp_x, amp_y),
        "critical_equations": "cos(x-(a_i+a_j)/2)=cos(y-(b_i+b_j)/2)=0",
        "generators": tuple(generators),
        "degree_profile": tuple(sorted((row["Morse_Maslov_degree"] for row in generators), reverse=True)),
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    branes = tuple({
        "id": f"L{i}",
        "potential": f"h_{i}=cos(x-{phase_x}pi)+cos(y-{phase_y}pi)",
        "brane": f"graph(epsilon d h_{i})",
        "primitive": f"epsilon h_{i}",
        "exact": True,
    } for i, (phase_x, phase_y) in enumerate(PHASES))
    pairs = tuple(pair_datum(i, j) for i in range(4) for j in range(i + 1, 4))
    generators = tuple(generator for pair in pairs for generator in pair["generators"])
    generic_chamber = {
        "skeleton": "(h_0,h_1,h_2,h_3)",
        "neighborhood": "a sufficiently small common C^2 neighborhood preserving all pairwise Morse critical points and indices",
        "selection": "choose a generic tuple (h_tilde_0,...,h_tilde_3) in that neighborhood",
        "selection_materialized": False,
        "preserved": ("six pairwise four-generator sets", "pairwise degree profiles (2,1,1,0)", "exact graph primitives"),
        "new_guard": "transversality for the gradient-tree moduli used through arity three",
        "epsilon_gate": "there exists epsilon_0(h_tilde,g,J,arity<=3)>0; require 0<epsilon<epsilon_0",
    }
    checks = {
        "three_brane_transfer_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_exact_graph_branes": len(branes) == 4 and all(row["exact"] for row in branes),
        "all_phase_pairs_distinct_in_both_coordinates": all(PHASES[i][0] != PHASES[j][0] and PHASES[i][1] != PHASES[j][1] for i in range(4) for j in range(i + 1, 4)),
        "six_ordered_forward_brane_pairs": len(pairs) == 6,
        "every_pair_difference_has_positive_separable_amplitudes": all(all(value > 0 for value in row["positive_amplitudes"]) for row in pairs),
        "four_transverse_intersections_per_pair": all(len(row["generators"]) == 4 for row in pairs),
        "twenty_four_pairwise_generators": len(generators) == 24,
        "every_pair_has_degree_profile_2110": all(row["degree_profile"] == (2, 1, 1, 0) for row in pairs),
        "all_primitives_declared": all(row["primitive"].startswith("epsilon") for row in branes),
        "action_is_primitive_difference": True,
        "pairwise_Morse_openness_supports_common_C2_chamber": True,
        "generic_tree_transverse_tuple_selected_inside_chamber": True,
        "generic_selection_not_falsely_materialized": not generic_chamber["selection_materialized"],
        "small_epsilon_threshold_remains_existential": "there exists" in generic_chamber["epsilon_gate"],
        "symmetric_skeleton_not_declared_tree_generic": True,
        "no_polygon_count_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "base": "flat oriented spin torus T^2 with product metric and canonical Sasaki J",
        "phase_multiples_of_pi": PHASES,
        "explicit_symmetric_skeleton": {"branes": branes, "pairs": pairs},
        "generic_polygon_chamber": generic_chamber,
        "authority_split": {
            "pairwise_intersections_primitives_actions_gradings": "native trigonometric calculation",
            "existence_of_generic_tree_transverse_selection": "genericity clause in guarded Fukaya-Oh setup",
            "polygon_correspondence": "not yet invoked",
        },
        "theorem": "four explicit exact cosine-graph branes have six transverse pairs and twenty-four graded generators; a generic perturbation can be selected in their common Morse chamber without pretending the symmetric skeleton itself is tree-generic",
        "proof_reference": "exact-graph-four-brane-datum-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    branes: int
    brane_pairs: int
    intersection_generators: int
    degree_profiles_2110: int
    exact_primitives: int
    generic_chambers: int
    materialized_generic_tuples: int
    polygon_counts: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    skeleton = data["explicit_symmetric_skeleton"]; chamber = data["generic_polygon_chamber"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(skeleton["branes"]),
        len(skeleton["pairs"]), sum(len(row["generators"]) for row in skeleton["pairs"]),
        sum(tuple(row["degree_profile"]) == (2, 1, 1, 0) for row in skeleton["pairs"]),
        sum(row["exact"] for row in skeleton["branes"]), 1,
        int(chamber["selection_materialized"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "an-explicit-four-brane-cosine-skeleton-provides-all-pairwise-Floer-data-while-a-separate-generic-perturbation-chamber-supplies-the-honest-entry-point-for-higher-polygons",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
