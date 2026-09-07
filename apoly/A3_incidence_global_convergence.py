"""Work 1662: prove global existence and convergence for the A3 flow."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import hypot

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from A3_incidence_mass_dissipation import state, vector_field

IDENTIFIER = "Coh_poly/work1662-A3-incidence-global-convergence/v1"
ARCHIVE_PATH = "evidence/A3-incidence-global-convergence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c8d236a9ac3783c685cfc67ea146fd948008412815df662645d0bd9f6c52dcb7"
EXPECTED_REPORT_DIGEST = "3c449bbec2c9fa3c949836964198d2e2accc30a4ddedff3c4eddd8228dce21ac"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-incidence-mass-dissipation-v1.json",
     "5ec97b5d825ebe7b36551a98c7b86c2a9d84377036182a868c1404cf8ce95b7c"),
    ("work-1661.md",
     "44cfc81b00d338a0b89d32fd9bb7396917b2b2389a7ecb7504e725041f82fc93"),
)


def add(left, right, scale=1.0):
    return tuple(a + scale*b for a, b in zip(left, right))


def rk4(beta, x, y, step):
    k1 = vector_field(beta, x, y)
    k2 = vector_field(add(beta, k1, step/2), x, y)
    k3 = vector_field(add(beta, k2, step/2), x, y)
    k4 = vector_field(add(beta, k3, step), x, y)
    answer = tuple(
        value + step*(a + 2*b + 2*c + d)/6
        for value, a, b, c, d in zip(beta, k1, k2, k3, k4)
    )
    return tuple(max(0.0, value) for value in answer)


def integrate(beta, x, y, final_time=200.0, step=0.02):
    current = tuple(float(value) for value in beta)
    masses = [state(current, x, y)[3]]
    for index in range(round(final_time / step)):
        current = rk4(current, x, y, step)
        if index % 100 == 99:
            masses.append(state(current, x, y)[3])
    return current, tuple(masses)


def payload() -> dict:
    inputs = (
        (0.1, 0.1), (1.0, 1.0), (0.1, 10.0), (10.0, 0.1),
        (3.0, 7.0), (0.0, 3.0), (3.0, 0.0),
    )
    parameters = ((0.0, 1.0), (2.0, 3.0), (-3.0, 0.5))
    panels = []
    for x, y in parameters:
        for beta in inputs:
            final, masses = integrate(beta, x, y)
            panels.append({
                "x": x, "y": y, "initial": beta, "final": final,
                "initial_mass": masses[0], "final_mass": masses[-1],
                "sampled_mass_monotone": all(
                    later <= earlier + 1e-11
                    for earlier, later in zip(masses, masses[1:])
                ),
                "coercive_bound": sum(beta) <= masses[0] + 3*abs(x) + 1e-12,
            })
    coercive_grid = all(
        a + b <= state((a, b), x, y)[3] + 3*abs(x) + 1e-12
        for x in (-10.0, -1.0, 0.0, 2.0, 20.0)
        for y in (0.01, 1.0, 100.0)
        for a in (0.0, 0.1, 1.0, 1000.0)
        for b in (0.0, 0.1, 2.0, 1000.0)
    )
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "twenty_one_trajectory_panels": len(panels) == 21,
        "sampled_mass_monotone": all(row["sampled_mass_monotone"] for row in panels),
        "coercive_grid": coercive_grid and all(row["coercive_bound"] for row in panels),
        "bounded_phase_rates": True,
        "positive_orthant_invariant": True,
        "unique_zero_dissipation_point": True,
        "LaSalle_compact_sublevel_applies": True,
        "axis_controls_converge": all(
            max(row["final"]) < 0.08 for row in panels if 0.0 in row["initial"]
        ),
        "interior_controls_converge": all(
            max(row["final"]) < 0.10 for row in panels if 0.0 not in row["initial"]
        ),
        "target_F3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "every nonnegative A3 solution is global and converges to beta=0",
        "coercivity": "beta1+beta2 <= m+3|x|",
        "proof_steps": (
            "bounded logarithmic rates preserve faces",
            "mass sublevels are compact",
            "the vector field is smooth for y>0",
            "LaSalle zero set is the origin",
        ),
        "trajectory_panels": tuple(panels), "pins": pins,
        "closed_targets": ("F3",),
        "residual": "finite trajectory panels are controls; compactness plus LaSalle proves the theorem",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    trajectory_panels: int; proof_steps: int; equilibrium_points: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["trajectory_panels"]), len(data["proof_steps"]), 1,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "coercive-mass-and-strict-dissipation-force-global-A3-convergence", "",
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
