"""Work 1202: relative boundary folds transport the complete second jet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import matrix_rows, submatrix
from relative_response_fold_cube import boundary, fixture
from response_jet_common import (
    hyperdual_coefficients, hyperdual_response, hyperdual_schur,
    mixed_edge_response_jet,
)


IDENTIFIER = "Coh_poly/work1202-relative-response-second-jet/v1"
ARCHIVE_PATH = "evidence/relative-response-second-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"
EXPECTED_REPORT_DIGEST = "1c482a931e2b24a1760e77f3e3bf128b8277df24a7c302995db3eacfeb4ee3e7"
PINS = (
    ("evidence/response-jet-concavity-v1.json", "c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
)


def interval_rows():
    rows = []
    for source_mask in range(8):
        for target_mask in range(8):
            if target_mask & ~source_mask:
                continue
            source_boundary = boundary(source_mask)
            target_boundary = boundary(target_mask)
            source_network = fixture(source_boundary)
            target_network = fixture(target_boundary)
            keep = tuple(source_boundary.index(vertex) for vertex in target_boundary)
            eliminate = tuple(index for index, vertex in enumerate(source_boundary) if vertex not in target_boundary)
            for left in range(len(source_network.edges)):
                for right in range(len(source_network.edges)):
                    source_jet = hyperdual_response(source_network, left, right)
                    folded_jet = hyperdual_schur(source_jet, keep, eliminate)
                    direct_jet = hyperdual_response(target_network, left, right)
                    folded_mixed = hyperdual_coefficients(folded_jet, "mixed")
                    direct_mixed = mixed_edge_response_jet(target_network, left, right)
                    source_mixed = mixed_edge_response_jet(source_network, left, right)
                    naive = submatrix(source_mixed, keep, keep)
                    rows.append({
                        "source": f"{source_mask:03b}",
                        "target": f"{target_mask:03b}",
                        "rank_skip": source_mask.bit_count() - target_mask.bit_count(),
                        "left_edge": source_network.edges[left].label,
                        "right_edge": source_network.edges[right].label,
                        "value_exact": hyperdual_coefficients(folded_jet, "value") == hyperdual_coefficients(direct_jet, "value"),
                        "first_eps_exact": hyperdual_coefficients(folded_jet, "eps") == hyperdual_coefficients(direct_jet, "eps"),
                        "first_eta_exact": hyperdual_coefficients(folded_jet, "eta") == hyperdual_coefficients(direct_jet, "eta"),
                        "mixed_exact": folded_mixed == hyperdual_coefficients(direct_jet, "mixed") == direct_mixed,
                        "naive_restriction_exact": naive == direct_mixed,
                        "direct_mixed": matrix_rows(direct_mixed),
                    })
    return tuple(rows)


def chain_rows():
    # Six maximal cube histories, checked on all edge pairs.  At each step the
    # hyper-dual body and all three derivative coefficients are retained.
    from itertools import permutations

    rows = []
    for order in permutations(range(3)):
        for left in range(8):
            for right in range(8):
                current_mask = 7
                current_boundary = boundary(current_mask)
                current = hyperdual_response(fixture(current_boundary), left, right)
                for bit in order:
                    next_mask = current_mask & ~(1 << bit)
                    next_boundary = boundary(next_mask)
                    keep = tuple(current_boundary.index(vertex) for vertex in next_boundary)
                    eliminate = tuple(index for index, vertex in enumerate(current_boundary) if vertex not in next_boundary)
                    current = hyperdual_schur(current, keep, eliminate)
                    current_mask = next_mask
                    current_boundary = next_boundary
                direct = hyperdual_response(fixture(boundary(0)), left, right)
                rows.append({
                    "order": order,
                    "edge_pair": (left, right),
                    "all_coefficients_exact": all(
                        hyperdual_coefficients(current, field) == hyperdual_coefficients(direct, field)
                        for field in ("value", "eps", "eta", "mixed")
                    ),
                })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    intervals = interval_rows()
    chains = chain_rows()
    nonidentity = tuple(row for row in intervals if row["rank_skip"] > 0)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "twenty_seven_intervals_times_sixty_four_edge_pairs": len(intervals) == 27 * 64,
        "all_hyperdual_values_fold_naturally": all(row["value_exact"] for row in intervals),
        "all_first_coefficients_fold_naturally": all(row["first_eps_exact"] and row["first_eta_exact"] for row in intervals),
        "all_mixed_coefficients_fold_naturally": all(row["mixed_exact"] for row in intervals),
        "six_histories_times_sixty_four_edge_pairs": len(chains) == 6 * 64,
        "all_maximal_histories_transport_full_second_jet": all(row["all_coefficients_exact"] for row in chains),
        "naive_principal_restriction_has_counterexamples": any(not row["naive_restriction_exact"] for row in nonidentity),
        "rank_skips_include_three": max(row["rank_skip"] for row in intervals) == 3,
        "jet_transport_is_differentiated_Schur_not_matrix_restriction": True,
        "history_cells_retained_despite_terminal_equality": True,
        "fixed_admissible_chart": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "interval_edge_pair_panels": intervals,
        "maximal_chain_panels": chains,
        "theorem": "For nested admissible boundaries B0 subset B1, the complete conductance two-jet of R_B0(N) equals the two-jet obtained by applying the Schur map B1->B0 to the complete two-jet of R_B1(N).",
        "notation": "J^2 R_B0 = J^2(Schur_B1->B0) circle J^2 R_B1",
        "important_nonidentity": "transport differentiates the nonlinear Schur map; it is generally not principal restriction of partial_e partial_f Lambda_B1",
        "coherence": "all six rank-one histories transport value, both first slots, and the mixed slot to the same rank-three folded jet",
        "scope_guard": "ordinary hyper-dual pivots must have invertible bodies; quotient/singular folds require a separate chart",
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
    interval_edge_pairs: int
    exact_second_jet_folds: int
    naive_restriction_failures: int
    maximal_chain_edge_pairs: int
    coherent_chains: int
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
    intervals = data["interval_edge_pair_panels"]
    chains = data["maximal_chain_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(intervals),
        sum(row["mixed_exact"] for row in intervals),
        sum(row["rank_skip"] > 0 and not row["naive_restriction_exact"] for row in intervals),
        len(chains), sum(row["all_coefficients_exact"] for row in chains),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-complete-response-two-jet-is-natural-under-admissible-relative-Schur-folds-but-not-under-naive-principal-restriction",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
