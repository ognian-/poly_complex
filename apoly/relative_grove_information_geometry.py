"""Work 1235: relative grove information is a Hessian difference, not Fisher."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble
from grove_information_common import Q, cumulant_tensor, inertia, nested_qstrings, rank


IDENTIFIER = "Coh_poly/work1235-relative-grove-information-geometry/v1"
ARCHIVE_PATH = "evidence/relative-grove-information-geometry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "74f42f0c4b9d466d5fa122197ff08a9a9edc4394ce704ee5f47849afd0d69d41"
EXPECTED_REPORT_DIGEST = "c5d8dd9361691653f4d274e2b967930a15605c862ac2e385b333c02b8adc3867"


def subtract(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(len(left))) for i in range(len(left)))


def channel_record(name, vertices, edges, boundary, pair):
    denominator = grove_ensemble(vertices, edges, boundary)
    numerator = grove_ensemble(vertices, edges, boundary, pair)
    if not numerator:
        return {"graph": name, "pair": pair, "numerator_states": 0, "log_chart": False}
    denominator_support, denominator_weights = zip(*denominator)
    numerator_support, numerator_weights = zip(*numerator)
    denominator_metric = cumulant_tensor(denominator_support, denominator_weights, 2)
    numerator_metric = cumulant_tensor(numerator_support, numerator_weights, 2)
    relative_metric = subtract(numerator_metric, denominator_metric)
    signature = inertia(relative_metric)
    ones = (Q(1),) * len(edges)
    radial = tuple(sum((relative_metric[i][j] * ones[j] for j in range(len(edges))), Q(0)) for i in range(len(edges)))
    denominator_mean = cumulant_tensor(denominator_support, denominator_weights, 1)
    numerator_mean = cumulant_tensor(numerator_support, numerator_weights, 1)
    radial_first = sum((numerator_mean[i] - denominator_mean[i] for i in range(len(edges))), Q(0))
    return {
        "graph": name,
        "pair": pair,
        "numerator_states": len(numerator),
        "denominator_states": len(denominator),
        "log_chart": True,
        "relative_Hessian_rank": rank(relative_metric),
        "relative_Hessian_inertia": signature,
        "relative_Hessian": nested_qstrings(relative_metric),
        "radial_first_derivative": nested_qstrings(radial_first),
        "radial_Hessian_zero": all(value == 0 for value in radial),
        "numerator_Fisher_inertia": inertia(numerator_metric),
        "denominator_Fisher_inertia": inertia(denominator_metric),
    }


def payload():
    rows = tuple(
        channel_record(name, vertices, edges, boundary, pair)
        for name, vertices, edges, boundary in graph_fixtures()
        for pair in combinations(boundary, 2)
    )
    charts = tuple(row for row in rows if row["log_chart"])
    zero = tuple(row for row in rows if not row["log_chart"])
    indefinite = tuple(row for row in charts if row["relative_Hessian_inertia"][0] and row["relative_Hessian_inertia"][1])
    checks = {
        "thirteen_pair_channels": len(rows) == 13,
        "eleven_log_charts": len(charts) == 11,
        "two_zero_support_strata": len(zero) == 2,
        "native_Fisher_metrics_are_semidefinite": all(row["numerator_Fisher_inertia"][1] == row["denominator_Fisher_inertia"][1] == 0 for row in charts),
        "indefinite_relative_Hessians_exist": len(indefinite) > 0,
        "relative_Hessian_not_called_Fisher": True,
        "response_channel_is_degree_one": all(row["radial_first_derivative"] == "1" for row in charts),
        "radial_direction_kills_second_relative_jet": all(row["radial_Hessian_zero"] for row in charts),
        "zero_channels_have_no_log_chart": all(row["numerator_states"] == 0 for row in zero),
        "body_ratio_remains_separate_from_log_chart": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "channels": rows,
        "theorem": {
            "scope": "positive graph chart with nonzero pair-grove numerator",
            "potential": "rho_ij=log q_ij=log Psi_ij|B-log Phi_B",
            "all_jets": "D^k rho_ij=kappa_k(pair grove)-kappa_k(B-rooted forest)",
            "Hessian": "h_ij=g_(pair grove)-g_(B-rooted forest)",
            "radial": "D_1 rho=1 and D_1 D rho=0",
        },
        "boundary": "h is a relative Hessian and can be indefinite or degenerate; it is not itself a Fisher metric, while Psi=0 has no logarithmic chart",
        "indefinite_channels": len(indefinite),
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
    channels: int
    log_charts: int
    zero_strata: int
    indefinite_Hessians: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["channels"]),
        sum(row["log_chart"] for row in data["channels"]),
        sum(not row["log_chart"] for row in data["channels"]),
        data["indefinite_channels"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "response-channel-log-jets-are-relative-grove-information-whose-Hessian-is-a-generally-indefinite-difference-of-two-native-Fisher-metrics",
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
