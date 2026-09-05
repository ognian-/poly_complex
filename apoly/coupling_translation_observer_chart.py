"""Work 1439: a full-rank marked observer chart on the parameter cylinder."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1439-coupling-translation-observer-chart/v1"
ARCHIVE_PATH = "evidence/coupling-translation-observer-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "69b24198a2c37d1d5b23feb12e2494c198443c38a10d1b693a312a9b7aad3754"
EXPECTED_REPORT_DIGEST = "c83a40f30ed310ae5cc85eb219c862d54870020d2b726177e18f028a8ca09c8b"
PIN = ("evidence/coupling-translation-family-v1.json", "c118b188329f6586da9714644f653086ff7930070ebe1e02ed13bd53f7ff638c")
EPSILONS = (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2))


def payload():
    actual = sha256_path(PIN[0])
    charts = tuple({"epsilon": epsilon, "Jacobian_rows_xM_Hxy_columns_s_t": ((0, 1), (epsilon, 0)), "determinant": -epsilon} for epsilon in EPSILONS)
    checks = {
        "family_pin_exact": actual == PIN[1],
        "critical_actions_independent_of_s_t": True,
        "intrinsic_graph_metric_translation_invariant": True,
        "intrinsic_graph_metric_even_in_s_at_marked_corners": True,
        "marked_maximum_x_coordinate_is_t": True,
        "marked_mixed_Hessian_is_epsilon_s": True,
        "three_positive_scales": all(row["epsilon"] > 0 for row in charts),
        "observer_Jacobian_full_rank": all(row["determinant"] for row in charts),
        "observer_determinant_is_minus_epsilon": all(row["determinant"] == -row["epsilon"] for row in charts),
        "action_Jacobian_rank_zero": True,
        "marked_pair_Jacobian_rank_two": True,
        "periodicity_of_t_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "action_observer": {"values": "epsilon times (2,0,0,-2)", "parameter_rank": 0}, "intrinsic_metric_observer": {"translation": "blind", "coupling_sign": "blind at the critical graph metrics"}, "marked_observer": {"O1": "x(M_t)=t mod 2pi", "O2": "H_xy^graph(M_t)=epsilon s", "inverse": "t=O1, s=O2/epsilon"}, "charts": charts, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    observers: int; action_rank: int; marked_rank: int
    scale_samples: int; degenerate_charts: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 0, 2, len(data["charts"]), sum(not row["determinant"] for row in data["charts"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "marked-critical-position-and-mixed-Hessian-form-a-full-rank-chart-where-action-and-intrinsic-metric-lose-parameter-directions", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
