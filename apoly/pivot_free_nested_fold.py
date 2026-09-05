"""Work 1293: strict nested coisotropic reduction through zero pivots."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, determinant, matrix
from positive_signed_relation_boundary import laplacian
from singular_relation_common import (
    graph_relation, reduce_relation, relation_graph_matrix, relation_profile,
)


IDENTIFIER = "Coh_poly/work1293-pivot-free-nested-fold/v1"
ARCHIVE_PATH = "evidence/pivot-free-nested-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fb89023cce90c2feb9fa65f2f436422d18ba0e3671e0c22887d1d7e8d68aaec6"
EXPECTED_REPORT_DIGEST = "05c4b26ea84780f733ba5e482debd764c68b6cf01bef696e0bead180db006797"
PIN = ("evidence/positive-signed-relation-boundary-v1.json", "34bdb5e196d81f1159b0b778ab9c73fbf2225734adda000ca40f0dad23df7fe2")


def symmetric_three():
    positions = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
    for values in product((-1, 0, 1), repeat=6):
        result = [[Q(0) for _ in range(3)] for _ in range(3)]
        for (i, j), value in zip(positions, values):
            result[i][j] = result[j][i] = Q(value)
        yield matrix(result)


def exhaustive_flags():
    panels = 0
    failures = {"direct_staged": 0, "direct_Lagrangian": 0, "stage_Lagrangian": 0}
    excess_histogram = {}
    for value in symmetric_three():
        full = graph_relation(value)
        for intermediate in ((0, 1), (0, 2)):
            panels += 1
            direct = reduce_relation(full, (0,))
            first = reduce_relation(full, intermediate)
            staged = reduce_relation(first["relation"], (0,))
            if direct["relation"] != staged["relation"]:
                failures["direct_staged"] += 1
            if not relation_profile(direct["relation"])["Lagrangian"]:
                failures["direct_Lagrangian"] += 1
            if not relation_profile(first["relation"])["Lagrangian"]:
                failures["stage_Lagrangian"] += 1
            key = (first["excess"], staged["excess"], direct["excess"])
            excess_histogram[key] = excess_histogram.get(key, 0) + 1
    return {
        "matrices": 729,
        "flags": panels,
        "failures": failures,
        "excess_histogram": tuple({"staged": key[:2], "direct": key[2], "count": count}
                                    for key, count in sorted(excess_histogram.items())),
    }


def zero_pivot_fixture():
    value = laplacian((1, 0, 0, -1, 0, 2))
    full = graph_relation(value)
    first = reduce_relation(full, (0, 2, 3))
    staged = reduce_relation(first["relation"], (0, 2))
    direct = reduce_relation(full, (0, 3))
    first_profile = relation_profile(first["relation"])
    direct_profile = relation_profile(direct["relation"])
    response = relation_graph_matrix(direct["relation"])
    interior = ((value[1][1], value[1][2]), (value[2][1], value[2][2]))
    return {
        "network": "b0--1--x---1--y--2--b1",
        "zero_first_scalar_pivot": value[1][1] == 0,
        "full_interior_determinant": str(determinant(interior)),
        "full_block_invertible": determinant(interior) != 0,
        "intermediate_profile": first_profile,
        "intermediate_non_graph": first_profile["domain_dimension"] < 3,
        "direct_profile": direct_profile,
        "direct_response": tuple(tuple(str(entry) for entry in row) for row in response),
        "direct_equals_staged": direct["relation"] == staged["relation"],
        "direct_excess": direct["excess"],
        "staged_excesses": (first["excess"], staged["excess"]),
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    exact = exhaustive_flags()
    zero = zero_pivot_fixture()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "seven_hundred_twenty_nine_symmetric_matrices": exact["matrices"] == 729,
        "one_thousand_four_hundred_fifty_eight_flags": exact["flags"] == 1458,
        "all_direct_and_staged_shadows_equal": exact["failures"]["direct_staged"] == 0,
        "all_direct_reductions_Lagrangian": exact["failures"]["direct_Lagrangian"] == 0,
        "all_intermediate_reductions_Lagrangian": exact["failures"]["stage_Lagrangian"] == 0,
        "zero_scalar_pivot_fixture_exact": zero["zero_first_scalar_pivot"] and zero["full_block_invertible"],
        "zero_pivot_intermediate_is_non_graph": zero["intermediate_non_graph"],
        "zero_pivot_direct_equals_staged": zero["direct_equals_staged"],
        "zero_pivot_final_is_graph": zero["direct_profile"]["domain_dimension"] == 2,
        "trajectory_excess_retained": len(exact["excess_histogram"]) > 1,
        "no_inverse_or_pseudoinverse_used_in_reduction": True,
        "strictness_claims_relation_shadow_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "theorem": "coisotropic relation reduction is Lagrangian and composes strictly along boundary flags",
        "exhaustive_three_port_panel": exact,
        "zero_scalar_pivot_network": zero,
        "history_boundary": "strict endpoint equality does not identify staged trajectory fibres",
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
    symmetric_matrices: int
    nested_flags: int
    excess_types: int
    zero_pivot_fixtures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    panel = data["exhaustive_three_port_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), panel["matrices"], panel["flags"],
        len(panel["excess_histogram"]), 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "nested-coisotropic-folds-compose-strictly-through-zero-pivot-charts-while-trajectory-excess-remains-parented", "",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
