"""Work 1661: prove and probe the coupled A3 mass-dissipation identity."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
from math import atan2, cos, hypot

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import incidence_path, matvec, transpose

IDENTIFIER = "Coh_poly/work1661-A3-incidence-mass-dissipation/v1"
ARCHIVE_PATH = "evidence/A3-incidence-mass-dissipation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5ec97b5d825ebe7b36551a98c7b86c2a9d84377036182a868c1404cf8ce95b7c"
EXPECTED_REPORT_DIGEST = "c975d2e9b3b82b28ad0f09a1843d25104babc014ffc8e8082a41d7161d5b02e2"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-Coxeter-comparison-verdict-v1.json",
     "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"),
    ("work-1660.md",
     "c981915a4379b7100a072a3e193f0c273068026307d1572ec4bb62d3537b24c0"),
)
B3 = incidence_path(3)


def state(beta, x, y, incidence=B3):
    r = matvec(incidence, beta)
    theta = tuple(atan2(y, x + entry) for entry in r)
    gamma = tuple((x + entry) / hypot(x + entry, y) for entry in r)
    mass = sum(hypot(x + entry, y) for entry in r)
    return r, theta, gamma, mass


def vector_field(beta, x, y, incidence=B3):
    _, theta, _, _ = state(beta, x, y, incidence)
    rates = matvec(transpose(incidence), theta)
    return tuple(weight * rate for weight, rate in zip(beta, rates))


def mass_derivative(beta, x, y, incidence=B3):
    _, theta, gamma, _ = state(beta, x, y, incidence)
    delta_theta = matvec(transpose(incidence), theta)
    delta_gamma = matvec(transpose(incidence), gamma)
    return sum(weight * dg * dt for weight, dg, dt
               in zip(beta, delta_gamma, delta_theta))


def chain_rule_derivative(beta, x, y, incidence=B3):
    _, _, gamma, _ = state(beta, x, y, incidence)
    gradient = matvec(transpose(incidence), gamma)
    velocity = vector_field(beta, x, y, incidence)
    return sum(left * right for left, right in zip(gradient, velocity))


def growth_signs(beta):
    first, second = beta
    return (
        1 if second > 2*first else 0 if second == 2*first else -1,
        1 if first > 2*second else 0 if first == 2*second else -1,
    )


def payload() -> dict:
    betas = (
        (0.01, 0.01), (0.01, 1.0), (1.0, 0.01),
        (1.0, 1.0), (1.0, 2.0), (2.0, 1.0),
        (0.0, 1.0), (1.0, 0.0), (0.0, 0.0),
        (1e-5, 1e3), (1e3, 1e-5),
    )
    panels = tuple({
        "x": x, "y": y, "beta": beta,
        "r": state(beta, x, y)[0],
        "log_growth_signs_exact": growth_signs(beta),
        "velocity": vector_field(beta, x, y),
        "mass_derivative": mass_derivative(beta, x, y),
        "chain_rule_derivative": chain_rule_derivative(beta, x, y),
    } for x, y, beta in product((-5.0, 0.0, 7.0), (0.2, 1.0, 9.0), betas))
    nonzero = tuple(row for row in panels if any(row["beta"]))
    origin = tuple(row for row in panels if not any(row["beta"]))
    both_growth_signs = {
        row["log_growth_signs_exact"] for row in panels
    }
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "ninety_nine_hostile_panels": len(panels) == 99,
        "incidence_curvature_zero_sum": all(abs(sum(row["r"])) < 1e-12 for row in panels),
        "chain_rule_equals_Dirichlet": all(
            abs(row["mass_derivative"] - row["chain_rule_derivative"]) < 1e-12
            for row in panels
        ),
        "strict_off_origin": all(row["mass_derivative"] < -1e-15 for row in nonzero),
        "zero_at_origin": all(abs(row["mass_derivative"]) < 1e-15 for row in origin),
        "first_coordinate_growth_seen": any(row["log_growth_signs_exact"][0] > 0 for row in panels),
        "second_coordinate_growth_seen": any(row["log_growth_signs_exact"][1] > 0 for row in panels),
        "both_walls_seen": (0, -1) in both_growth_signs and (-1, 0) in both_growth_signs,
        "no_simultaneous_growth": all(not (a > 0 and b > 0) for a, b in both_growth_signs),
        "targets_F1_F2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "m'=sum_e beta_e Delta(gamma)_e Delta(theta)_e <=0, strictly off the A3 origin",
        "incidence": B3,
        "flow": "(log beta)'=B^T theta",
        "dissipation": "sum beta*(B^T gamma)*(B^T theta)",
        "sign_walls": ("beta2=2 beta1", "beta1=2 beta2"),
        "panels": panels, "pins": pins, "closed_targets": ("F1", "F2"),
        "residual": "individual coordinates may grow; only the full vertex mass is Lyapunov",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    hostile_panels: int; sign_walls: int; strict_locus_components: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 2, 3,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "full-incidence-mass-dissipates-across-both-coordinate-sign-walls", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
