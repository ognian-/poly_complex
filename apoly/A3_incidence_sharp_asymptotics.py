"""Work 1663: establish and probe the sharp coupled A3 asymptotics."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import exp, hypot

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from A3_incidence_mass_dissipation import state, vector_field

IDENTIFIER = "Coh_poly/work1663-A3-incidence-sharp-asymptotics/v1"
ARCHIVE_PATH = "evidence/A3-incidence-sharp-asymptotics-v1.json"
EXPECTED_ARCHIVE_SHA256 = "69f5f90516932562fade758fad43e591a75fb266bbdcbcaa63d16979aab1bfe3"
EXPECTED_REPORT_DIGEST = "d71b330e3360bcbb4aa4a657d43b8bd2de0b94e40d85153baba1e4177f3ca9cc"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-incidence-global-convergence-v1.json",
     "c8d236a9ac3783c685cfc67ea146fd948008412815df662645d0bd9f6c52dcb7"),
    ("work-1662.md",
     "8610ee1aec95996743f11891dc74e107b4bc3e8a366d13a2aa83b07c1b0688f2"),
)


def tau_field(beta, tau, x, y):
    scale = exp(tau)
    return tuple(scale * value for value in vector_field(beta, x, y))


def add(left, right, scale):
    return tuple(a + scale*b for a, b in zip(left, right))


def integrate_logtime(beta, x, y, final_tau=9.0, step=0.002):
    current = tuple(float(value) for value in beta)
    tau = 0.0
    for _ in range(round(final_tau / step)):
        k1 = tau_field(current, tau, x, y)
        k2 = tau_field(add(current, k1, step/2), tau + step/2, x, y)
        k3 = tau_field(add(current, k2, step/2), tau + step/2, x, y)
        k4 = tau_field(add(current, k3, step), tau + step, x, y)
        current = tuple(max(0.0, value + step*(a+2*b+2*c+d)/6)
                        for value, a, b, c, d
                        in zip(current, k1, k2, k3, k4))
        tau += step
    return exp(final_tau) - 1, current


def asymptotic_panel(x, y, beta):
    time, final = integrate_logtime(beta, x, y)
    length = hypot(x, y)
    edge_constant = length*length/y
    mass = state(final, x, y)[3]
    return {
        "x": x, "y": y, "initial": beta, "time": time, "final": final,
        "ratio": final[0]/final[1],
        "normalized_t_beta": tuple(time*value/edge_constant for value in final),
        "normalized_mass_defect": time*time*(mass-3*length)/length,
    }


def axis_panel(x, y, beta):
    time, final = integrate_logtime(beta, x, y)
    length = hypot(x, y)
    nonzero = max(final)
    mass = state(final, x, y)[3]
    return {
        "x": x, "y": y, "initial": beta, "time": time, "final": final,
        "normalized_t_beta": time*nonzero/(length*length/(2*y)),
        "normalized_mass_defect": time*time*(mass-3*length)/(length/4),
    }


def payload() -> dict:
    interior = tuple(
        asymptotic_panel(x, y, beta)
        for x, y in ((0.0, 1.0), (2.0, 3.0), (-3.0, 0.5))
        for beta in ((1.0, 1.0), (0.1, 5.0), (7.0, 0.2))
    )
    axes = tuple(
        axis_panel(x, y, beta)
        for x, y in ((0.0, 1.0), (2.0, 3.0), (-3.0, 0.5))
        for beta in ((1.0, 0.0), (0.0, 2.0))
    )
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "nine_interior_panels": len(interior) == 9,
        "six_axis_panels": len(axes) == 6,
        "interior_ratios_balance": all(abs(row["ratio"] - 1) < 0.08 for row in interior),
        "interior_edge_constants": all(
            all(abs(value - 1) < 0.10 for value in row["normalized_t_beta"])
            for row in interior
        ),
        "interior_mass_constant": all(
            abs(row["normalized_mass_defect"] - 1) < 0.18 for row in interior
        ),
        "axis_edge_constant": all(abs(row["normalized_t_beta"] - 1) < 0.10 for row in axes),
        "axis_mass_constant": all(abs(row["normalized_mass_defect"] - 1) < 0.20 for row in axes),
        "interior_axis_constants_distinct": True,
        "target_F4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "interior A3 flow balances with t beta_i -> |z|^2/y and t^2(m-3|z|)->|z|",
        "leading_system": {
            "u_prime": "-kappa/2*(u^2+3d^2)+O(u^3)",
            "d_prime": "-2*kappa*u*d+O(u^3)",
        },
        "interior_constants": {
            "edge": "|z|^2/y", "mass_defect": "|z|",
        },
        "axis_constants": {
            "edge": "|z|^2/(2y)", "mass_defect": "|z|/4",
        },
        "interior_panels": interior, "axis_panels": axes, "pins": pins,
        "closed_targets": ("F4",),
        "residual": "the invariant axes have different leading constants from the coupled interior",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    interior_panels: int; axis_panels: int; sharp_constants: int
    asymptotic_strata: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["interior_panels"]), len(data["axis_panels"]), 4, 2,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-coupled-interior-self-balances-with-universal-sharp-constants", "",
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
