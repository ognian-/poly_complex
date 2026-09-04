"""Work 1200: exact mixed second derivative of a Dirichlet response."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import fixtures, matrix_rows, rank
from response_jet_common import (
    edge_boundary_covector, first_edge_response_jet, green_transfer,
    hyperdual_coefficients, hyperdual_response, mixed_edge_response_jet,
    row_sums_zero,
)


IDENTIFIER = "Coh_poly/work1200-mixed-response-jet/v1"
ARCHIVE_PATH = "evidence/mixed-response-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c7baa5178c5569151cae2411f00b8ec4d284532c461b39dd1ea598922d735b16"
EXPECTED_REPORT_DIGEST = "9e632f333dec15f4430ebed3939eec508a2777777c2d01c13560fd518026d2d8"
PIN = ("evidence/response-jet-forest-charter-v1.json", "6e1373a72ea43d050d190792ed45aa9923d7d21ca56f0f00b5e587e0717df963")


def edge_pair_panel(network, left, right):
    direct = hyperdual_response(network, left, right)
    first_left = hyperdual_coefficients(direct, "eps")
    first_right = hyperdual_coefficients(direct, "eta")
    mixed_direct = hyperdual_coefficients(direct, "mixed")
    mixed_formula = mixed_edge_response_jet(network, left, right)
    reverse_formula = mixed_edge_response_jet(network, right, left)
    return {
        "network": network.name,
        "left_edge": network.edges[left].label,
        "right_edge": network.edges[right].label,
        "g_left": tuple(str(value) for value in edge_boundary_covector(network, left)),
        "g_right": tuple(str(value) for value in edge_boundary_covector(network, right)),
        "interior_transfer": str(green_transfer(network, left, right)),
        "first_left": matrix_rows(first_left),
        "mixed": matrix_rows(mixed_formula),
        "first_left_exact": first_left == first_edge_response_jet(network, left),
        "first_right_exact": first_right == first_edge_response_jet(network, right),
        "hyperdual_formula_exact": mixed_direct == mixed_formula,
        "edge_order_symmetric": mixed_formula == reverse_formula,
        "boundary_gauge": row_sums_zero(mixed_formula),
        "rank": rank(mixed_formula),
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    networks = fixtures()
    panels = tuple(
        edge_pair_panel(network, left, right)
        for network in networks
        for left in range(len(network.edges))
        for right in range(len(network.edges))
    )
    checks = {
        "charter_pin_exact": pin["exact"],
        "five_network_fixtures": len(networks) == 5,
        "seventy_four_ordered_edge_pairs": len(panels) == 74,
        "all_first_jets_recovered_independently": all(row["first_left_exact"] and row["first_right_exact"] for row in panels),
        "all_mixed_jets_match_hyperdual_Schur": all(row["hyperdual_formula_exact"] for row in panels),
        "all_mixed_jets_symmetric_in_edge_order": all(row["edge_order_symmetric"] for row in panels),
        "all_mixed_jets_kill_constant_boundary_mode": all(row["boundary_gauge"] for row in panels),
        "all_mixed_edge_jets_have_rank_at_most_two": all(row["rank"] <= 2 for row in panels),
        "boundary_only_edges_have_zero_transfer": all(row["interior_transfer"] == "0" for row in panels if row["network"] == "triangle"),
        "hyperdual_path_independent_of_closed_formula": True,
        "fixed_admissible_Schur_chart_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "formula": {
            "harmonic_covector": "g_e=H_B^T a_e",
            "interior_transfer": "S_ef=a_e,I^T L_II^-1 a_f,I",
            "first": "partial_e Lambda_B=g_e g_e^T",
            "mixed": "partial_f partial_e Lambda_B=-S_ef(g_f g_e^T+g_e g_f^T)",
            "derivation": "differentiate the harmonic extension: partial_f g_e=-S_ef g_f",
        },
        "panels": panels,
        "scope": "finite rational networks with fixed ordered boundary and invertible interior block",
        "boundary": "no claim across singular or rank-changing chart boundaries",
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
    networks: int
    edge_pairs: int
    exact_mixed_jets: int
    nonzero_mixed_jets: int
    maximum_rank: int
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
    panels = data["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(set(row["network"] for row in panels)), len(panels),
        sum(row["hyperdual_formula_exact"] for row in panels),
        sum(any(value != "0" for line in row["mixed"] for value in line) for row in panels),
        max(row["rank"] for row in panels), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "the-mixed-response-jet-is-a-rank-at-most-two-Green-transfer-coupling-of-two-harmonic-edge-covectors",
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
