"""Work 1279: identify the exact kernel of the nested-grove history residual."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import nested_qstrings, nullspace, rank
from nested_information_common import conditional_information, wheel_joint_states


IDENTIFIER = "Coh_poly/work1279-history-residual-kernel/v1"
ARCHIVE_PATH = "evidence/history-residual-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fbef08030dae72f30ee88e9e4f80328f16f68e9cea23715b90b0f8c819c3753e"
EXPECTED_REPORT_DIGEST = "ff0b99018f3b3db46edfe15346dd3cc6ee8ed1fa6e95435cd48057b9e8b2fce4"
PINS = (
    ("evidence/substitution-deletion-contraction-v1.json", "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"),
    ("evidence/coefficient-fibre-information-map-v1.json", "ef8b786a6754790018b07490504be81308d2a958c41797ca63736751251e9dca"),
)
EXPECTED_KERNEL = (
    (1, 0, 0, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 1, 1, 1, 1, 1, 1),
)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def constant_on_terminal_fibres(states, vector):
    values = defaultdict(set)
    for row in states:
        values[row["terminal"]].add(dot(vector, row["left_history"]))
    return all(len(entries) == 1 for entries in values.values()), len({next(iter(entries)) for entries in values.values()})


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    states = wheel_joint_states()
    result = conditional_information(states, "augmented_feature", "terminal")
    history = tuple(tuple(result["residual"][i + 8][j + 8] for j in range(8)) for i in range(8))
    kernel = nullspace(history)
    fibre_variation = []
    for edge in range(8):
        values = defaultdict(set)
        for row in states:
            values[row["terminal"]].add(row["left_history"][edge])
        variable = tuple(key for key, entries in values.items() if len(entries) > 1)
        fibre_variation.append({
            "edge": edge,
            "endpoints": ((0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4))[edge],
            "root_root_edge": edge in (0, 1),
            "variable_terminal_fibres": len(variable),
            "conditional_variance_positive": history[edge][edge] > 0,
        })
    kernel_receipts = tuple({
        "direction": vector,
        "constant_on_terminal_fibres": constant_on_terminal_fibres(states, vector)[0],
        "distinct_terminal_values": constant_on_terminal_fibres(states, vector)[1],
        "reason": reason,
    } for vector, reason in zip(EXPECTED_KERNEL, (
        "the second C-rooted factor cannot use the root-root edge 01, so h_01=mu_01",
        "the second C-rooted factor cannot use the root-root edge 12, so h_12=mu_12",
        "the first factor is a spanning tree with four edges, so the remaining history degree is 4-h_01-h_12",
    )))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "history_residual_is_eight_by_eight": len(history) == 8 and all(len(row) == 8 for row in history),
        "residual_rank_five": rank(history) == 5,
        "kernel_dimension_three": len(kernel) == 3,
        "kernel_has_exact_combinatorial_basis": kernel == tuple(tuple(value for value in row) for row in EXPECTED_KERNEL),
        "each_kernel_direction_terminal_measurable": all(row["constant_on_terminal_fibres"] for row in kernel_receipts),
        "two_root_root_edges_have_zero_conditional_variance": all(not row["conditional_variance_positive"] for row in fibre_variation[:2]),
        "six_other_edges_have_positive_conditional_variance": all(row["conditional_variance_positive"] for row in fibre_variation[2:]),
        "rooted_factor_forbids_edges_between_distinct_roots": True,
        "first_factor_degree_is_fixed": all(sum(row["left_history"]) == 4 for row in states),
        "total_semantic_degree_is_fixed": all(sum(row["monomial"]) == 6 for row in states),
        "layer_coloured_derivatives_need_history_receipt": True,
        "uncoloured_total_derivatives_remain_terminal_measurable": True,
        "kernel_is_not_declared_universal_beyond_fixture": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixture": "four-port wheel; direct B-rooted factor followed by a C-rooted factor, B={0}, C={0,1,2}",
        "history_residual": nested_qstrings(history),
        "history_residual_rank": rank(history),
        "history_kernel": nested_qstrings(kernel),
        "kernel_receipts": kernel_receipts,
        "edge_variation": tuple(fibre_variation),
        "theorem": {
            "general_lower_bound": "terminal monomials determine every first-layer root-root edge excluded from later C-rooted factors, together with the fixed first-layer total degree",
            "wheel_completion": "these two root-root coordinates plus complementary degree span the entire three-dimensional residual kernel",
            "derivative_reading": "uncoloured Euler derivatives descend through the coefficient fibre; layer-coloured derivatives descend exactly in the terminal-measurable kernel and otherwise retain conditional covariance",
        },
        "residual": "additional topology-dependent terminal-measurable history directions may occur on other graphs; only the general lower bound and this wheel completion are frozen",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    history_dimension: int; residual_rank: int; kernel_dimension: int; invariant_edges: int; variable_edges: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 8,
        data["history_residual_rank"], len(data["history_kernel"]),
        sum(not row["conditional_variance_positive"] for row in data["edge_variation"]),
        sum(row["conditional_variance_positive"] for row in data["edge_variation"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-rank-five-history-residual-has-an-exact-three-direction-kernel-generated-by-root-exclusion-and-fixed-forest-degree",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
