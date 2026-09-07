"""Work 1782: EML does not descend to the complex modulus hyperfield."""
from __future__ import annotations

import argparse
import cmath
from dataclasses import dataclass
from math import e, isclose, pi, sqrt

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)

IDENTIFIER = "Coh_poly/work1782-EML-hyperfield-descent-obstruction/v1"
ARCHIVE_PATH = "evidence/EML-hyperfield-descent-obstruction-v1.json"


def eml(x: complex, y: complex) -> complex:
    return cmath.exp(x) - cmath.log(y)


def q(z: complex) -> float:
    return abs(z)


def row(x, y):
    value = eml(complex(x), complex(y))
    return {"x": (complex(x).real, complex(x).imag),
            "y": (complex(y).real, complex(y).imag),
            "q_x": q(complex(x)), "q_y": q(complex(y)),
            "output": (value.real, value.imag), "q_output": q(value)}


def payload():
    x_positive = row(1, 1); x_negative = row(-1, 1)
    y_positive = row(0, 1); y_negative = row(0, -1)
    exp_interval = (1 / e, e)
    final_hyperaddition_bounds = (
        abs(q(cmath.exp(0)) - q(cmath.log(-1))),
        q(cmath.exp(0)) + q(cmath.log(-1)),
    )
    checks = {
        "x_pair_same_modulus_inputs": (
            x_positive["q_x"] == x_negative["q_x"]
            and x_positive["q_y"] == x_negative["q_y"]),
        "x_pair_different_quotient_outputs": not isclose(
            x_positive["q_output"], x_negative["q_output"]),
        "x_outputs_are_e_and_inverse_e": (
            isclose(x_positive["q_output"], e)
            and isclose(x_negative["q_output"], 1 / e)),
        "y_pair_same_modulus_inputs": (
            y_positive["q_x"] == y_negative["q_x"]
            and y_positive["q_y"] == y_negative["q_y"]),
        "y_pair_different_principal_log_outputs": not isclose(
            y_positive["q_output"], y_negative["q_output"]),
        "negative_y_output_is_sqrt_one_plus_pi_squared": isclose(
            y_negative["q_output"], sqrt(1 + pi * pi)),
        "exp_modulus_requires_phase_residual": all(
            exp_interval[0] <= q(cmath.exp(cmath.exp(1j * theta))) <= exp_interval[1]
            for theta in (0, pi / 2, pi, 3 * pi / 2)),
        "final_difference_obeys_triangle_hyperaddition": (
            final_hyperaddition_bounds[0] <= y_negative["q_output"]
            <= final_hyperaddition_bounds[1]),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "quotient": "C modulo U(1), represented by complex modulus",
        "x_phase_counterexample": (x_positive, x_negative),
        "y_phase_counterexample": (y_positive, y_negative),
        "exp_output_modulus_interval_on_qx_one": exp_interval,
        "final_triangle_hyperaddition_bounds": final_hyperaddition_bounds,
        "obstruction": "EML does not descend as a function of input moduli; exp needs real-part/phase and log needs phase plus branch",
        "positive_adapter": "after exp and log are evaluated with their residuals, the final subtraction descends through the modulus hyperfield relation",
        "foundation_gate": {
            "closed_works": tuple(range(1775, 1783)),
            "positive_results": ("finite-hyperfields", "relational-transfer", "ETP-relation"),
            "sharp_obstructions": ("strong-morphism", "EML-unary-descent"),
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    counterexample_pairs: int; closed_foundation_works: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2,
        len(data["foundation_gate"]["closed_works"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        "EML-needs-phase-and-branch-residual-before-hyperfield-readout", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

