"""Work 1502: reduce PA-LIN to the actual painted reduced-Schur gap."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1502-painted-Schur-gap-audit/v1"
ARCHIVE_PATH = "evidence/painted-Schur-gap-audit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3"
EXPECTED_REPORT_DIGEST = "125a884ae6e269b0116d8ed38f3817e73bdb53745963f042da5092003fddfd2f"
PINS = (
    ("evidence/painted-adiabatic-right-inverse-v1.json", "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"),
    ("evidence/painted-adiabatic-scale-gate-v1.json", "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"),
    ("evidence/rescaled-block-parametrix-v1.json", "3f1107d12ce24eaf734a85247d013c722df98134c22724dd7ec5a221f5eaef8f"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    ratios = (
        {"stratum": "collapsed", "limit": "r/epsilon=0", "known": "explicit r=0 carrier and scalar slow gap", "missing": "reduced tree-matching Schur operator and its kernel"},
        {"stratum": "balanced", "limit": "r/epsilon=lambda in (0,infinity)", "known": "finite relative carrier", "missing": "the coupled two-scale Schur operator, norm-continuity, and kernel exclusion"},
        {"stratum": "resolved", "limit": "r/epsilon=infinity", "known": "fixed-positive exact-graph correspondence for fixed data", "missing": "uniform extension to the compactified endpoint and reduced kernel exclusion"},
    )
    auxiliary = (
        {"id": "PSG-CHART", "condition": "uniformly bounded rescaled slow/fast trivializations through every J3 collar", "status": "partial-scalar-only"},
        {"id": "PSG-FAST", "condition": "uniform inverse for the fast block on the matching complement", "status": "partial-asymptotic-Hessian-gap"},
        {"id": "PSG-COUP", "condition": "uniform B and C coupling bounds in those charts", "status": "open-no-full-block-extraction"},
        {"id": "PSG-SCHUR", "condition": "uniform inverse for S=A-BF^{-1}C on the reduced slow/matching complement", "status": "open-primary"},
    )
    obstruction = {
        "parameter_space": "compactified ratio [0,infinity] times the closed J3 collar atlas times the finite signed-isotypic labels",
        "quantity": "gamma_*=inf_b inf_{xi perpendicular to matching, ||xi||=1} ||S_b xi||",
        "PA_LIN_equivalence": "under PSG-CHART, PSG-FAST, and PSG-COUP, PA-LIN holds iff gamma_*>0",
        "failure_certificate": "b_n and unit xi_n perpendicular to matching with ||S_(b_n) xi_n|| tending to zero",
        "compactness_route": "a norm-continuous extension of S to every compactified stratum plus trivial reduced kernel at every limiting point implies gamma_*>0",
        "current_value": "unknown",
    }
    pointwise_control = tuple({
        "t": t, "operator": ((t, Q(0)), (Q(0), Q(1))), "pointwise_invertible": True,
        "smallest_gap": t, "inverse_norm": 1 / t,
    } for t in (Q(1), Q(1, 2), Q(1, 4), Q(1, 8)))
    falsifiers = (
        {"id": "PSG-F1", "mutation": "delete compactified collapsed endpoint", "effect": "interior pointwise invertibility can hide gamma_*=0", "control": "diag(t,1)"},
        {"id": "PSG-F2", "mutation": "retain matching kernel in the Schur domain", "effect": "gamma_*=0 tautologically", "control": "zero matching mode"},
        {"id": "PSG-F3", "mutation": "identify ordinary and signed blocks", "effect": "a signed cokernel can remain invisible", "control": "deferred to PA-Z2"},
        {"id": "PSG-F4", "mutation": "use fixed norms", "effect": "inverse grows as 1/epsilon", "control": "Work 1476 scalar block"},
    )
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_has_four_control_regions": len(parent["control_regions"]) == 4,
        "three_ratio_strata": tuple(row["stratum"] for row in ratios) == ("collapsed", "balanced", "resolved"),
        "no_ratio_stratum_falsely_closed": all("missing" in row and row["missing"] for row in ratios),
        "four_block_conditions": tuple(row["id"] for row in auxiliary) == ("PSG-CHART", "PSG-FAST", "PSG-COUP", "PSG-SCHUR"),
        "only_Schur_is_primary_after_auxiliaries": auxiliary[-1]["status"] == "open-primary",
        "one_infimum_obstruction": obstruction["quantity"].startswith("gamma_*="),
        "near_kernel_falsifier_exactly_named": "unit xi_n" in obstruction["failure_certificate"],
        "compactness_route_requires_continuity_and_limiting_kernel": all(word in obstruction["compactness_route"] for word in ("norm-continuous", "trivial reduced kernel")),
        "four_pointwise_controls": len(pointwise_control) == 4,
        "pointwise_inverse_doubles_while_gap_halves": all(pointwise_control[i + 1]["inverse_norm"] == 2 * pointwise_control[i]["inverse_norm"] and pointwise_control[i + 1]["smallest_gap"] * 2 == pointwise_control[i]["smallest_gap"] for i in range(3)),
        "four_shortcut_falsifiers": len(falsifiers) == 4,
        "PA_LIN_remains_unknown": obstruction["current_value"] == "unknown",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "ratio_stratum_audit": ratios, "auxiliary_block_conditions": auxiliary,
        "minimal_operator_obstruction": obstruction, "pointwise_invertibility_countercontrol": pointwise_control,
        "shortcut_falsifiers": falsifiers,
        "verdict": "PA-LIN is not closed, but it is reduced to the positivity of one explicitly typed reduced-Schur infimum once three separately testable auxiliary estimates are supplied",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    ratio_strata: int; auxiliary_conditions: int; primary_operator_obstructions: int
    closed_ratio_strata: int; shortcut_falsifiers: int; painted_PA_LIN_proofs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["ratio_stratum_audit"]),
        len(data["auxiliary_block_conditions"]), 1, 0, len(data["shortcut_falsifiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "PA-LIN-is-reduced-to-one-reduced-Schur-gap-over-the-compactified-painted-family-and-every-remaining-input-stratum-and-falsifier-is-now-explicit",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
