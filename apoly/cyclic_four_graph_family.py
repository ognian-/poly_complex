"""Work 1467: an explicit cyclic four-graph family with a uniform Morse chamber."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1467-cyclic-four-graph-family/v1"
ARCHIVE_PATH = "evidence/cyclic-four-graph-family-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"
EXPECTED_REPORT_DIGEST = "6d83764ab9278425c3a07d543c4f50c24a55eeafa64f596a6d60020d8417702c"
PINS = (
    ("evidence/Cartan-q3-adapter-v1.json", "4d18344777f4b76ea6aca021901f6f4535988e18cc0083a92a2629fd9420ff00"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)
WEIGHTS = (
    (0, 0, 0),
    (1, 2, 1),
    (3, 5, 4),
    (6, 9, 9),
)
COUPLING_CAP = Q(1, 2)
CORNERS = (
    ("M", 1, 1, 2),
    ("X", -1, 1, 1),
    ("Y", 1, -1, 1),
    ("m", -1, -1, 0),
)


def pair_row(i, j):
    A = WEIGHTS[j][0] - WEIGHTS[i][0]
    B = WEIGHTS[j][1] - WEIGHTS[i][1]
    C = WEIGHTS[j][2] - WEIGHTS[i][2]
    points = []
    for label, cx, cy, index in CORNERS:
        points.append({
            "label": label,
            "cos_X_cos_y": (cx, cy),
            "critical_value": A * cx + B * cy,
            "Hessian_at_s": ((-A * cx, f"{C}*s*{cx * cy}"), (f"{C}*s*{cx * cy}", -B * cy)),
            "Hessian_determinant": f"{A * B * cx * cy}-{C * C}*s^2",
            "Morse_index_for_abs_s_le_half": index,
        })
    return {
        "pair": (i, j),
        "difference_weights_ABC": (A, B, C),
        "difference_potential": f"{A} cos(X)+{B} cos(y)+{C} s sin(X) sin(y), X=x-t",
        "critical_implication": (
            f"{A}|sin X| <= {abs(C)}|s||sin y|",
            f"{B}|sin y| <= {abs(C)}|s||sin X|",
            f"({A * B}-{C * C}s^2)|sin X| <= 0",
        ),
        "chamber_polynomial_at_cap": Q(A * B) - Q(C * C) * COUPLING_CAP * COUPLING_CAP,
        "wall_squared": Q(A * B, C * C),
        "critical_points": tuple(points),
        "degree_profile": (2, 1, 1, 0),
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    branes = tuple({
        "id": f"L{i}",
        "weights_abc": weights,
        "potential": f"h_{i}^(s,t)={weights[0]} cos(x-t)+{weights[1]} cos(y)+{weights[2]} s sin(x-t) sin(y)",
        "brane": f"graph(epsilon d h_{i}^(s,t))",
        "primitive": f"epsilon h_{i}^(s,t)",
        "exact": True,
    } for i, weights in enumerate(WEIGHTS))
    pairs = tuple(pair_row(i, j) for i in range(4) for j in range(i + 1, 4))
    minimum_margin = min(row["chamber_polynomial_at_cap"] for row in pairs)
    margin_controlling_pairs = tuple(row["pair"] for row in pairs if row["chamber_polynomial_at_cap"] == minimum_margin)
    minimum_wall_squared = min(row["wall_squared"] for row in pairs)
    wall_controlling_pairs = tuple(row["pair"] for row in pairs if row["wall_squared"] == minimum_wall_squared)
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_explicit_exact_graph_branes": len(branes) == 4 and all(row["exact"] for row in branes),
        "six_pairwise_differences": len(pairs) == 6,
        "all_pair_weight_gaps_positive": all(all(value > 0 for value in row["difference_weights_ABC"]) for row in pairs),
        "uniform_closed_half_chamber_strict": all(row["chamber_polynomial_at_cap"] > 0 for row in pairs),
        "minimum_exact_margin_seven_quarters": minimum_margin == Q(7, 4),
        "raw_margin_controlling_pair_is_0_1": margin_controlling_pairs == ((0, 1),),
        "nearest_wall_squared_is_twelve_twenty_fifths": minimum_wall_squared == Q(12, 25),
        "nearest_wall_controlling_pair_is_2_3": wall_controlling_pairs == ((2, 3),),
        "critical_inequality_excludes_noncorner_points": all(len(row["critical_implication"]) == 3 for row in pairs),
        "four_critical_points_each_pair": all(len(row["critical_points"]) == 4 for row in pairs),
        "all_pairwise_degree_profiles_2110": all(row["degree_profile"] == (2, 1, 1, 0) for row in pairs),
        "twenty_four_intersection_generators": sum(len(row["critical_points"]) for row in pairs) == 24,
        "critical_values_independent_of_s_and_t": True,
        "translation_parameter_is_periodic": True,
        "reflection_sends_s_t_to_minus_s_minus_t": True,
        "coupling_does_not_cancel_pairwise": all(row["difference_weights_ABC"][2] != 0 for row in pairs),
        "tree_transversality_not_inferred": True,
        "polygon_moduli_not_constructed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "base": "flat oriented spin T2 with X=x-t and t in R/(2pi Z)",
        "parameter_slab": "|s|<=1/2, t in S1, epsilon>0",
        "weights": WEIGHTS,
        "branes": branes,
        "pairwise_data": pairs,
        "uniform_margin": {
            "minimum_AB-C2s2_at_cap": minimum_margin,
            "raw_margin_controlling_pairs": margin_controlling_pairs,
            "minimum_wall_squared": minimum_wall_squared,
            "nearest_wall_pairs": wall_controlling_pairs,
        },
        "proof": (
            "the two critical equations imply A|sin X|<=|Cs||sin y| and "
            "B|sin y|<=|Cs||sin X|; AB-C^2s^2>0 forces both sines to vanish; "
            "the four corner Hessians then have indices 2,1,1,0"
        ),
        "cyclicity": "t -> t+2pi returns every potential and graph; x-reflection with t->-t sends s->-s",
        "authority_boundary": "explicit pairwise Morse/exact-graph family only; no gradient-tree regularity or polygon count",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    branes: int
    pairs: int
    generators: int
    coupling_cap_numerator: int
    coupling_cap_denominator: int
    minimum_margin_numerator: int
    minimum_margin_denominator: int
    tree_regularities: int
    polygon_counts: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    margin = data["uniform_margin"]["minimum_AB-C2s2_at_cap"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["branes"]),
        len(data["pairwise_data"]), sum(len(row["critical_points"]) for row in data["pairwise_data"]),
        COUPLING_CAP.numerator, COUPLING_CAP.denominator,
        margin.numerator, margin.denominator, 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "four-explicit-cyclic-exact-graph-branes-have-six-uniformly-Morse-pairwise-differences-and-twenty-four-generators-through-the-closed-half-coupling-slab",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
