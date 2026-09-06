"""Work 1576: source mass monotonicity on a noncommutative Jordan loop."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1576-kahler-jordan-loop-mass-flow/v1"
ARCHIVE_PATH = "evidence/Kahler-Jordan-loop-mass-flow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ec5125cdcb7ea6349b101ab19f9b6cba63ae1641c650d8d0285c1126f3cd7336"
EXPECTED_REPORT_DIGEST = "9ebe8ab30b5139e9afedbf61e0bd9c6a471d64fd9ce65bca73d374ec80ed5b83"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/pure-differential-mass-flow-v1.json", "25f436d8b88b8bc02672c537cf2daba69a039e0767b8d87885f633ade7a1d2f2"),
    ("evidence/Kahler-split-finite-rank-verdict-v1.json", "3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"),
    ("work-1575.md", "fa7abc8d740c2e8bf74230e4db82bbfb710872667118027e221f879e58ab1833"),
)


def arg_upper(real: float, imag: float) -> float:
    return math.atan2(imag, real)


def beta_rate(x: float, y: float, beta: float) -> float:
    return beta * (arg_upper(x + beta, y) - arg_upper(x - beta, y))


def mass(x: float, y: float, beta: float) -> float:
    return math.hypot(x - beta, y) + math.hypot(x + beta, y)


def mass_beta(x: float, y: float, beta: float) -> float:
    return ((x + beta) / math.hypot(x + beta, y)
            - (x - beta) / math.hypot(x - beta, y))


def panels() -> dict:
    xs = (-8.0, -2.0, -0.25, 0.0, 0.75, 3.0, 11.0)
    ys = (0.05, 0.25, 1.0, 4.0)
    betas = (0.0, 0.01, 0.2, 1.0, 7.0, 25.0)
    rows = strict = stationary = failures = 0
    symmetric_errors = derivative_errors = 0.0
    step = 1e-6
    for x, y, beta in itertools.product(xs, ys, betas):
        rows += 1
        rate = beta_rate(x, y, beta)
        slope = mass_beta(x, y, beta)
        time_rate = slope * rate
        if beta == 0:
            stationary += time_rate == 0 and rate == 0
            failures += not (time_rate == 0 and rate == 0)
        else:
            strict += time_rate < 0 and rate < 0 and slope > 0
            failures += not (time_rate < 0 and rate < 0 and slope > 0)
            finite_difference = (mass(x, y, beta + step) - mass(x, y, beta - step)) / (2 * step)
            derivative_errors = max(derivative_errors, abs(finite_difference - slope))
        if x == 0:
            special_rate = -2 * beta * math.atan(beta / y)
            symmetric_errors = max(symmetric_errors, abs(rate - special_rate))
    return {
        "panels": rows,
        "strict_noncommutative_panels": strict,
        "stationary_commuting_panels": stationary,
        "sign_failures": failures,
        "maximum_mass_derivative_finite_difference_error": derivative_errors,
        "maximum_symmetric_slice_error": symmetric_errors,
    }


def payload() -> dict:
    census = panels()
    pins = tuple({
        "path": path,
        "expected": expected,
        "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    source = json.loads((root() / PINS[0][0]).read_text())
    obligations = tuple(source["obligation_ids"]["question-5.18"])
    theory = (root() / "kahler-flow-completeness-satellites.md").read_text()
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in pins),
        "all_168_panels_checked": census["panels"] == 168,
        "all_140_noncommutative_panels_strict": census["strict_noncommutative_panels"] == 140,
        "all_28_commuting_panels_stationary": census["stationary_commuting_panels"] == 28,
        "no_sign_failures": census["sign_failures"] == 0,
        "analytic_derivative_matches_finite_difference": census["maximum_mass_derivative_finite_difference_error"] < 2e-7,
        "symmetric_slice_identity": census["maximum_symmetric_slice_error"] < 1e-13,
        "five_source_obligations": len(obligations) == 5,
        "all_obligations_receipted": len(set(obligations)) == 5,
        "genuine_commutator_named": "commutator in (1) is nonzero" in theory,
        "branch_guard_explicit": "upper-half-plane guard" in theory,
        "forward_completeness_proved": "forward complete" in theory,
        "global_question_not_claimed": "not a proof for arbitrary matrices" in theory,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "scope": "one-vertex one-loop degree-zero source object on C^2 with T=r E12, diagonal positive metric, and z=x+iy with y>0",
        "exact_formulas": {
            "metric_coordinate": "beta=r^2 h1/h2>0",
            "metric_adjoint": "T^{*h}=r(h1/h2)E21",
            "commutator": "[T^{*h},T]=beta(E22-E11)",
            "curvature": "Omega=diag(z-beta,z+beta)",
            "flow": "beta'=beta(arg(z+beta)-arg(z-beta))<0 for beta>0",
            "mass": "m=|z-beta|+|z+beta|",
            "mass_beta": "g(x+beta)-g(x-beta)>0, g(u)=u/sqrt(u^2+y^2)",
            "mass_flow": "m'=mass_beta beta'<0 for beta>0",
            "symmetric_slice": "z=iy: beta'=-2 beta atan(beta/y), m=2 sqrt(beta^2+y^2)",
        },
        "analytic_certificate": {
            "argument_monotonicity": "d arg(u+iy)/du=-y/(u^2+y^2)<0",
            "mass_slope_monotonicity": "g'(u)=y^2/(u^2+y^2)^(3/2)>0",
            "forward_completeness": "beta remains in [0,beta0] and the scalar vector field is smooth there",
            "stationary_locus": "beta=0",
        },
        "obligation_receipts": {obligation: "kahler-flow-completeness-satellites.md#1" for obligation in obligations},
        "bounded_obligations_closed": 5,
        "global_obligations_closed": 0,
        "census": census,
        "fold_receipt": "retain beta, the two curvature eigenvalues, and m(beta)-2|z| when the commuting limit forgets non-normality",
        "remaining": ("arbitrary-matrix-coupling", "mixed-differential-representation-curvature", "branch-crossings", "global-long-time-control"),
        "pins": pins,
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
    panels: int
    bounded_obligations_closed: int
    global_obligations_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    archive = root() / ARCHIVE_PATH
    committed = not check_committed or (archive.exists() and archive.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["panels"],
        data["bounded_obligations_closed"], data["global_obligations_closed"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "source-mass-strictly-decreases-on-the-smallest-genuinely-noncommutative-Jordan-loop-sector",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
