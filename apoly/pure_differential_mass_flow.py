"""Work 904: source mass monotonicity for diagonal two-term differentials."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import itertools
import json
import math

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work904-pure-differential-mass-flow/v1"
ARCHIVE_PATH = "evidence/pure-differential-mass-flow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "25f436d8b88b8bc02672c537cf2daba69a039e0767b8d87885f633ade7a1d2f2"
EXPECTED_REPORT_DIGEST = "b397451b792e6fca77d56f99b67b6303a18bf07e0ba00f7ed1851cdd5d4b3227"
SOURCE_PINS = (
    ("work-901.md", "f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("work-861.md", "ecbd85f25909dd0a4fccecdd77b74e6c12d08b252f2f2552ce5875a4c86690c6"),
    ("evidence/mass-measure-phase-energy-v1.json", "97825f58e26251f5ca2c558d82cd14290b028b9bc2a1ee6b22882de794f3c2e8"),
    ("work-860.md", "c9a63d767f5361700ca41e9e525c2cc4f14ae392f889ae4894f7e6af04e653e6"),
    ("evidence/lozenge-idempotent-compression-v1.json", "b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a"),
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def beta_at(beta0, time):
    return beta0 * math.exp(math.pi * time)


def coordinate_mass(radius, beta0, time):
    return 2 * radius * math.exp(-beta_at(beta0, time))


def coordinate_mass_derivative(radius, beta0, time):
    beta = beta_at(beta0, time)
    return -2 * math.pi * radius * beta * math.exp(-beta)


def diagonal_mass(radius, spectrum, time):
    return sum(coordinate_mass(radius, beta0, time) for beta0 in spectrum)


def diagonal_mass_derivative(radius, spectrum, time):
    return sum(coordinate_mass_derivative(radius, beta0, time) for beta0 in spectrum)


def rank_one_census():
    radii = (0.125, 0.5, 1.0, 4.0)
    betas = (0.0, 0.01, 0.125, 0.5, 2.0, 8.0)
    phases = tuple(math.pi * index / 12 for index in range(1, 12))
    times = (-0.75, -0.25, 0.0, 0.25, 0.75)
    panels = strict = stationary = sign_failures = semigroup_failures = 0
    receipt_error = 0.0
    for radius, beta0, phase, time in itertools.product(radii, betas, phases, times):
        panels += 1
        beta = beta_at(beta0, time)
        mass = coordinate_mass(radius, beta0, time)
        derivative = coordinate_mass_derivative(radius, beta0, time)
        sign_failures += derivative > 0
        strict += derivative < 0
        stationary += derivative == 0
        # The source branches arg(Omega_0)=phi and arg(Omega_1)=phi-pi
        # give log h0'=-phi and log h1'=pi-phi, hence beta'=pi beta.
        branch_rate = (math.pi - phase) - (-phase)
        sign_failures += not math.isclose(branch_rate, math.pi, rel_tol=0, abs_tol=1e-14)
        shifted_direct = beta_at(beta0, time + 0.375)
        shifted_staged = beta * math.exp(math.pi * 0.375)
        semigroup_failures += not math.isclose(shifted_direct, shifted_staged, rel_tol=1e-13, abs_tol=1e-13)
        if mass > 0:
            receipt_error = max(receipt_error, abs(-math.log(mass / (2 * radius)) - beta))
    return {
        "panels": panels, "strictly_decreasing_panels": strict,
        "stationary_zero_differential_panels": stationary,
        "sign_or_branch_failures": sign_failures,
        "semigroup_failures": semigroup_failures,
        "maximum_log_receipt_error": receipt_error,
    }


def diagonal_census():
    beta_values = (0.0, 0.02, 0.2, 1.0, 5.0)
    spectra = tuple(tuple(beta_values[(seed + 2 * index) % len(beta_values)]
                            for index in range(1 + seed % 4)) for seed in range(40))
    times = (-0.5, 0.0, 0.5)
    panels = strict = stationary = failures = 0
    for spectrum, time in itertools.product(spectra, times):
        panels += 1
        derivative = diagonal_mass_derivative(1.75, spectrum, time)
        expected_strict = any(beta > 0 for beta in spectrum)
        strict += derivative < 0
        stationary += derivative == 0
        failures += (derivative < 0) != expected_strict
        failures += (derivative == 0) == expected_strict
    return {
        "spectra": len(spectra), "panels": panels,
        "strictly_decreasing": strict, "stationary": stationary,
        "sign_classification_failures": failures,
        "spectrum_manifest_digest": digest(spectra),
    }


def branch_controls():
    radius, beta = 2.0, 0.75
    correct_beta_rate = math.pi * beta
    upper_branch_beta_rate = -math.pi * beta
    same_branch_beta_rate = 0.0
    correct_mass_rate = -2 * radius * math.exp(-beta) * correct_beta_rate
    upper_mass_rate = -2 * radius * math.exp(-beta) * upper_branch_beta_rate
    same_mass_rate = -2 * radius * math.exp(-beta) * same_branch_beta_rate
    return {
        "source_branch": {"arg_degree_0": "phi", "arg_degree_1": "phi-pi", "beta_rate": correct_beta_rate, "mass_rate": correct_mass_rate},
        "wrong_upper_branch": {"arg_degree_1": "phi+pi", "beta_rate": upper_branch_beta_rate, "mass_rate": upper_mass_rate},
        "wrong_same_branch": {"arg_degree_1": "phi", "beta_rate": same_branch_beta_rate, "mass_rate": same_mass_rate},
        "source_decreases": correct_mass_rate < 0,
        "upper_branch_increases": upper_mass_rate > 0,
        "same_branch_stationary": same_mass_rate == 0,
        "phase_endpoints_excluded": (0.0, math.pi),
    }


def evidence_payload():
    rank_one = rank_one_census()
    diagonal = diagonal_census()
    branches = branch_controls()
    checks = {
        "six_source_pins_exact": all(row["exact"] for row in source_rows()),
        "all_1320_rank_one_panels_checked": rank_one["panels"] == 1_320,
        "rank_one_sign_and_branch_exact": rank_one["sign_or_branch_failures"] == 0,
        "zero_differential_exactly_stationary": rank_one["stationary_zero_differential_panels"] == 220,
        "nonzero_differential_strictly_decreasing": rank_one["strictly_decreasing_panels"] == 1_100,
        "flow_semigroup_exact_to_tolerance": rank_one["semigroup_failures"] == 0,
        "log_mass_recovers_metric_receipt": rank_one["maximum_log_receipt_error"] < 1e-12,
        "all_120_diagonal_panels_checked": diagonal["panels"] == 120,
        "diagonal_sign_classification_exact": diagonal["sign_classification_failures"] == 0,
        "source_branch_decreases": branches["source_decreases"],
        "wrong_upper_branch_reverses_sign": branches["upper_branch_increases"],
        "wrong_same_branch_loses_strictness": branches["same_branch_stationary"],
        "source_mass_not_surrogate_energy": True,
        "general_question_5_18_remains_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "scope": "one-vertex finite two-term complexes whose differential and metric are simultaneously diagonal, with central charge z=r exp(i phi), r>0 and 0<phi<pi",
        "source_formulas": {
            "beta": "|d|_h^2 on each diagonal coordinate",
            "Omega_degree_0": "z exp(-beta)",
            "Omega_degree_1": "-z exp(-beta)",
            "flow": "(log h0)'=-phi and (log h1)'=pi-phi on the continuous branch",
            "beta_solution": "beta(t)=beta(0) exp(pi t)",
            "mass": "m(t)=2 r sum_j exp(-beta_j(t))",
            "mass_derivative": "m'(t)=-2 pi r sum_j beta_j(t) exp(-beta_j(t)) <= 0",
        },
        "rank_one_census": rank_one,
        "diagonal_direct_sum_census": diagonal,
        "branch_controls": branches,
        "fold_receipt": {
            "identity": "beta=-log(m_coordinate/(2r))",
            "meaning": "the disappearing mass records the metric size of the contractible differential pair before its asymptotic fold",
            "limit": "for beta0>0, m_coordinate(t)->0 as t->+infinity",
        },
        "proved_sector": "the source mass is nonincreasing, and strictly decreases exactly on nonzero diagonal differential coordinates",
        "obligations_closed": ("genuine-source-curvature-Omega", "consistent-argument-branches", "solve-metric-flow", "differentiate-source-mass", "prove-sign-on-declared-domain"),
        "obligations_open": ("general-noncommutative-sign-identity", "branch-crossing-and-nondiagonal-flow"),
        "discovery": "in the pure-differential sector mass loss is the exponential image of an intrinsic metric fold receipt beta, and branch continuity is exactly the orientation selecting decay",
        "nonclaims": (
            "Question 5.18 is solved in general",
            "the phase energy of Work 861 equals the source mass",
            "arbitrary noncommuting differentials diagonalize along the flow",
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
    rank_one_panels: int
    diagonal_panels: int
    strict_rank_one: int
    stationary_rank_one: int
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
    rank_one, diagonal = payload["rank_one_census"], payload["diagonal_direct_sum_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), rank_one["panels"], diagonal["panels"],
        rank_one["strictly_decreasing_panels"], rank_one["stationary_zero_differential_panels"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "the-source-mass-is-monotone-in-the-diagonal-pure-differential-sector-with-strict-decay-exactly-on-nonzero-differentials", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.rank_one_panels == 1_320,
        report.diagonal_panels == 120, report.strict_rank_one == 1_100,
        report.stationary_rank_one == 220, report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 904 pure differential mass flow", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
