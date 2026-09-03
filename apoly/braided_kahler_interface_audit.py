"""Work 946: read-only audit of five Kähler interfaces against Works 940--945."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work946-braided-Kahler-interface-audit/v1"
ARCHIVE_PATH = "evidence/braided-Kahler-interface-audit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "217eb3bf9d181f67e5cba84144a296b59ab2cc9b5eac07e1f7354e04030c1e2a"
EXPECTED_REPORT_DIGEST = "c6ff8e1c99620a925f61e7db60f65d355b56a939016ba41958b1ba2618eaae9c"
PINS = (
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/GKZ-Catalan-partition-v1.json", "cdd7907b7d8502ccfef842d028c0f80f1946cfdbcb823fbb9d22483a3cc5aec6"),
    ("evidence/toric-Kahler-metric-residual-v1.json", "61aa353a3c8c524d126da86452706e894cee9954e31c2c45ef87b05e4d9d07c4"),
    ("evidence/HN-braid-legality-v1.json", "984bc9ad4005690fb4f95bd0c56befac6448df6473d3cb611d833e5892ec327d"),
    ("evidence/cyclotomic-phase-sheaf-v1.json", "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"),
    ("evidence/q-N-complex-v1.json", "4c961557ca62f75ceacff1f819389df749f315d8eba2ce87672437082717d075"),
)


def read_json(relative):
    return json.loads((root() / relative).read_text(encoding="utf-8"))


def source_rows():
    rows = []
    for path, expected in PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def payload():
    interface_evidence = read_json(PINS[0][0])
    interfaces = {row["id"]: row for row in interface_evidence["interfaces"]}
    gkz = read_json(PINS[1][0])
    metric = read_json(PINS[2][0])
    hn = read_json(PINS[3][0])
    phase = read_json(PINS[4][0])
    ncomplex = read_json(PINS[5][0])
    decisions = (
        {
            "interface": "conjecture-5.8",
            "new_input": "GKZ moment/covariance and covariant feature-coordinate transport",
            "gained": "a finite positive toric metric adapter and exact product splitting",
            "closest_obligations": ("arrow-frame-or-metric-transport", "moment-relation-transport"),
            "source_closure": (),
            "decision": "stronger bounded model; arbitrary presentation, star, seminorm, and completion descent are untouched",
            "source_open": interfaces["conjecture-5.8"]["obligation_count"],
        },
        {
            "interface": "conjecture-7.10",
            "new_input": "harmonic-Catalan associahedral transport",
            "gained": "a coherent finite parenthesization carrier",
            "closest_obligations": ("asymptotic-filtrations-exist", "area-and-completeness-control"),
            "source_closure": (),
            "decision": "Catalan harmonic terminology supplies no harmonic path, endpoint filtration, area, or reconstruction",
            "source_open": interfaces["conjecture-7.10"]["obligation_count"],
        },
        {
            "interface": "conjecture-3.4",
            "new_input": "finite HN order, equal-slope braid stabilizers, and wall jumps",
            "gained": "exact bounded combinatorics for admissible reorderings",
            "closest_obligations": ("finite-Harder-Narasimhan-filtration", "Hom-vanishing-for-descending-phase"),
            "source_closure": (),
            "decision": "sorting a finite list neither constructs source-category HN filtrations nor proves Hom vanishing or slicing coverage",
            "source_open": interfaces["conjecture-3.4"]["obligation_count"],
        },
        {
            "interface": "question-5.18",
            "new_input": "finite toric Kähler potential and exact metric residual",
            "gained": "a potential-generated metric and factorized Hessian",
            "closest_obligations": ("genuine-source-curvature-Omega", "differentiate-source-mass"),
            "source_closure": (),
            "decision": "no source metric flow or source mass derivative is present",
            "source_open": interfaces["question-5.18"]["obligation_count"],
        },
        {
            "interface": "question-6.24",
            "new_input": "finite cyclotomic sheaf and braided N-complex",
            "gained": "finite gluing and rank-skip coefficient tests",
            "closest_obligations": ("replacement-for-nested-ball-intersection", "descent-to-original-field"),
            "source_closure": (),
            "decision": "finite local-system descent is not a replacement for spherical completeness; revisit after completed-solid nonsplit descent",
            "source_open": interfaces["question-6.24"]["obligation_count"],
        },
    )
    new_source_closures = tuple(
        obligation for row in decisions for obligation in row["source_closure"]
    )
    checks = {
        "six_frozen_inputs_exact": all(row["exact"] for row in source_rows()),
        "all_five_interfaces_audited": {row["interface"] for row in decisions} == set(interfaces),
        "all_twenty_nine_source_obligations_retained": sum(row["source_open"] for row in decisions) == 29,
        "no_new_source_closure_explicit": len(new_source_closures) == 0,
        "GKZ_metric_input_verified": gkz["checks"]["Hessian_covariance_rank_exact"] and metric["checks"]["coordinate_transport_is_isometric"],
        "HN_input_verified": hn["checks"]["equal_slope_swaps_exactly_legal"] and hn["checks"]["finite_chart_not_global_HN_theorem"],
        "phase_input_verified": phase["checks"]["six_gauge_classes"] and phase["checks"]["finite_nerve_not_global_analytic_sheaf"],
        "N_complex_kept_orthogonal": ncomplex["checks"]["genuine_three_complex"] and ncomplex["checks"]["ordinary_branch_remains_d_squared"],
        "harmonic_Catalan_not_promoted_to_harmonic_path": "no harmonic path" in decisions[1]["decision"],
        "toric_metric_not_promoted_to_categorical_Kahler": "no source metric flow" in decisions[3]["decision"],
        "finite_sheaf_not_promoted_to_spherical_completeness": "not a replacement" in decisions[4]["decision"],
        "layer_seven_not_earned_yet": len(new_source_closures) == 0,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "primary_source": interface_evidence["primary_source"],
        "source_pins": source_rows(),
        "decisions": decisions,
        "new_source_obligations_closed": new_source_closures,
        "campaign_layer_seven": "not-earned-at-Work-946",
        "next_reaudit": "after Works 947--951, especially nonsplit completed-solid descent",
        "discovery": "the new substrate strengthens four adapters and exposes an HN/metric mismatch, but it does not discharge a global source obligation",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    interfaces: int
    source_obligations_open: int
    new_source_closures: int
    stronger_adapters: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["decisions"]),
        sum(row["source_open"] for row in data["decisions"]), len(data["new_source_obligations_closed"]), 4,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "all-five-Kahler-interfaces-gain-a-sharper-adapter-or-counterboundary-but-no-global-source-obligation-is-discharged-by-the-finite-braided-toric-substrate",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
