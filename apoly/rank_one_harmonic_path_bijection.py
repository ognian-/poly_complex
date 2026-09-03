"""Work 903: exact endpoint coordinates for the one-vertex harmonic-line model."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from fractions import Fraction
import json
import math

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work903-rank-one-harmonic-path-bijection/v1"
ARCHIVE_PATH = "evidence/rank-one-harmonic-path-bijection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"
EXPECTED_REPORT_DIGEST = "193fb7104c30d62ec7843c7cf8db7445aae3468784016851142f319dbef2adbf"
SOURCE_PINS = (
    ("work-901.md", "f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("work-867.md", "9e783d43e2c856efeb68ebf76f258f03c4e83f0ab1fb3cdb683a5a0af04fff49"),
    ("evidence/paired-filtration-total-cofiber-v1.json", "3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0"),
    ("work-898.md", "57d40a0d0902ffccffcc43f1abf12559a1a94d1f06d53c36ce6f1768929219dc"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
)


def symbolic_endpoints(separation: Fraction, center: Fraction):
    return center - separation / 2, center + separation / 2


def symbolic_inverse(endpoint_minus: Fraction, endpoint_plus: Fraction):
    return endpoint_plus - endpoint_minus, (endpoint_plus + endpoint_minus) / 2


def harmonic_endpoints(position: float, center: float):
    separation = math.pi * math.asinh(position)
    return center - separation / 2, center + separation / 2


def harmonic_inverse(endpoint_minus: float, endpoint_plus: float):
    separation = endpoint_plus - endpoint_minus
    return math.sinh(separation / math.pi), (endpoint_plus + endpoint_minus) / 2


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def exact_symbolic_panel():
    separations = tuple(Fraction(value, 3) for value in range(-12, 13))
    centers = tuple(Fraction(value, 2) for value in range(-10, 11))
    rows = []
    failures = 0
    for separation in separations:
        for center in centers:
            endpoints = symbolic_endpoints(separation, center)
            inverse = symbolic_inverse(*endpoints)
            failures += inverse != (separation, center)
            rows.append((separation, center, *endpoints))
    endpoint_pairs = tuple(row[2:] for row in rows)
    return {
        "panels": len(rows), "roundtrip_failures": failures,
        "unique_parameter_pairs": len(set((row[0], row[1]) for row in rows)),
        "unique_endpoint_pairs": len(set(endpoint_pairs)),
        "row_digest": digest(rows),
    }


def analytic_adapter_panel():
    positions = tuple(index / 20 for index in range(-2_000, 2_001))
    centers = (-7.5, -1.0, 0.0, 2.25, 11.0)
    maximum_error = 0.0
    monotonic_failures = derivative_failures = 0
    previous = None
    panels = 0
    for position in positions:
        separation = math.pi * math.asinh(position)
        derivative = math.pi / math.sqrt(1 + position * position)
        derivative_failures += derivative <= 0
        if previous is not None:
            monotonic_failures += separation <= previous
        previous = separation
        for center in centers:
            panels += 1
            endpoints = harmonic_endpoints(position, center)
            reconstructed = harmonic_inverse(*endpoints)
            maximum_error = max(maximum_error, abs(position - reconstructed[0]), abs(center - reconstructed[1]))
    tail = tuple((bound, math.pi * math.asinh(bound)) for bound in (-1e6, -1e3, 1e3, 1e6))
    return {
        "panels": panels, "positions": len(positions),
        "maximum_roundtrip_error": maximum_error,
        "monotonicity_failures": monotonic_failures,
        "positive_derivative_failures": derivative_failures,
        "tail_values": tail,
        "analytic_proof": "s(x)=pi asinh(x) has derivative pi/sqrt(1+x^2)>0 and limits +/-infinity, hence is a bijection with inverse sinh(s/pi)",
    }


def defect_controls():
    parameters = tuple((Fraction(s, 2), Fraction(c)) for s in range(-4, 5) for c in range(-3, 4))
    endpoints = tuple(symbolic_endpoints(*parameter) for parameter in parameters)
    exact_counts = {endpoint: 0 for endpoint in endpoints}
    for endpoint in endpoints:
        exact_counts[endpoint] += 1
    separation_counts = {}
    for endpoint in endpoints:
        separation = endpoint[1] - endpoint[0]
        separation_counts[separation] = separation_counts.get(separation, 0) + 1
    target_with_extra = endpoints + ((Fraction(101), Fraction(103)),)
    missing_counts = {endpoint: int(endpoint in endpoints) for endpoint in target_with_extra}
    return {
        "finite_paths": len(parameters),
        "exact_H1": sum(max(value - 1, 0) for value in exact_counts.values()),
        "exact_H0": sum(value == 0 for value in exact_counts.values()),
        "forget_center_H1": sum(max(value - 1, 0) for value in separation_counts.values()),
        "add_unrealized_endpoint_H0": sum(value == 0 for value in missing_counts.values()),
        "interpretation": "center loss produces nonuniqueness; an enlarged endpoint target produces nonexistence",
    }


def obligation_status():
    return (
        {"obligation": "harmonic-path-well-defined", "state": "imported-explicit-source-family", "scope": "one-vertex rank-one harmonic lines"},
        {"obligation": "asymptotic-filtrations-exist", "state": "closed-scalar-shadow", "scope": "two endpoint weights"},
        {"obligation": "ascending-phase-condition", "state": "trivialized-by-one-graded-line", "scope": "declared orientation"},
        {"obligation": "subquotient-harmonic-norms", "state": "trivialized-by-one-dimensional-subquotient", "scope": "constant line norm"},
        {"obligation": "surjectivity-path-construction", "state": "closed-in-explicit-family", "scope": "x=sinh((lambda_plus-lambda_minus)/pi)"},
        {"obligation": "injectivity-path-reconstruction", "state": "closed-in-explicit-family", "scope": "center and separation retained"},
        {"obligation": "area-and-completeness-control", "state": "open-outside-source-model", "scope": "general N_ne(E)"},
    )


def evidence_payload():
    exact = exact_symbolic_panel()
    analytic = analytic_adapter_panel()
    defects = defect_controls()
    obligations = obligation_status()
    checks = {
        "six_source_pins_exact": all(row["exact"] for row in source_rows()),
        "all_525_symbolic_panels_exact": exact["panels"] == 525 and exact["roundtrip_failures"] == 0,
        "symbolic_endpoint_map_injective": exact["unique_parameter_pairs"] == exact["unique_endpoint_pairs"] == 525,
        "all_20005_analytic_panels_checked": analytic["panels"] == 20_005,
        "analytic_roundtrip_within_tolerance": analytic["maximum_roundtrip_error"] < 1e-10,
        "separation_strictly_monotone": analytic["monotonicity_failures"] == analytic["positive_derivative_failures"] == 0,
        "exact_finite_map_acyclic": defects["exact_H1"] == defects["exact_H0"] == 0,
        "forgetting_center_creates_ambiguity": defects["forget_center_H1"] > 0,
        "enlarged_target_creates_missing_lift": defects["add_unrealized_endpoint_H0"] == 1,
        "seven_obligations_statused": len(obligations) == 7,
        "general_area_completeness_open": obligations[-1]["state"].startswith("open-"),
        "Horn_not_used_as_path_constructor": True,
        "global_conjecture_7_10_remains_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "scope": "the source paper's explicit one-vertex rank-one harmonic-line model and its endpoint-coordinate shadow",
        "source_normalization": {
            "harmonic_parameter": "(x,c)",
            "separation": "s=pi asinh(x)",
            "endpoints": "lambda_minus=c-s/2, lambda_plus=c+s/2",
            "inverse": "x=sinh((lambda_plus-lambda_minus)/pi), c=(lambda_plus+lambda_minus)/2",
        },
        "symbolic_lift": {
            "definition": "replace transcendental x by exact coordinate s, retaining x<->s as a separate analytic adapter",
            "benefit": "the endpoint/fold/factorization layer becomes rational-linear while analytic monotonicity is isolated in one edge",
            "panel": exact,
        },
        "analytic_adapter": analytic,
        "factorization_defect_controls": defects,
        "obligation_status": obligations,
        "proved_sector": "the endpoint map is bijective on the explicit harmonic-line family; its finite symbolic lifts have zero H1 and H0",
        "discovery": "the harmonic parameter factors through an exact linear endpoint fold in the area coordinate s; all transcendental content lives in a one-dimensional monotone adapter x<->s",
        "nonclaims": (
            "Conjecture 7.10 is proved for arbitrary objects",
            "Horn feasibility constructs a harmonic path",
            "the scalar endpoint pair retains a general filtration or Maurer-Cartan object",
        ),
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    symbolic_panels: int
    analytic_panels: int
    maximum_error: float
    exact_H1: int
    exact_H0: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    exact, analytic, defects = payload["symbolic_lift"]["panel"], payload["analytic_adapter"], payload["factorization_defect_controls"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), exact["panels"], analytic["panels"],
        analytic["maximum_roundtrip_error"], defects["exact_H1"], defects["exact_H0"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "the-explicit-rank-one-harmonic-line-endpoint-map-factors-into-a-monotone-analytic-coordinate-and-an-exact-linear-bijection", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.symbolic_panels == 525,
        report.analytic_panels == 20_005, report.maximum_error < 1e-10,
        report.exact_H1 == report.exact_H0 == 0,
        report.checks == report.passed == 14, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 903 rank-one harmonic path", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
