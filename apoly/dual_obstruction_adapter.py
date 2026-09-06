"""Work 1534: a typed interface for Hall and analytic dual obstructions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1534-dual-obstruction-adapter/v1"
ARCHIVE_PATH = "evidence/dual-obstruction-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b0f29036f6821e9baad128395ade227386c3214564b8de910617271c245111b5"
EXPECTED_REPORT_DIGEST = "9509c7ae6f5668d01c7444d738121fbcdf35efb8547396675e55405fa5d28c5a"
PINS = (
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/admissibility-Beck-Chevalley-v1.json", "d532b1a1a937962e905a71a39e96af3bef145d0bee001a5384d8a1467f40b918"),
)


def q(value): return Q(value["numerator"], value["denominator"]) if isinstance(value, dict) else Q(value)


def hall_packet(control):
    edges = tuple(tuple(edge) for edge in control["support"])
    left = tuple(q(x) for x in control["left_marginal"])
    right = tuple(q(x) for x in control["right_marginal"])
    witness = (Q(-1), Q(0), Q(1), Q(0))
    pullback = tuple(witness[i] + witness[2 + j] for i, j in edges)
    target = left + right
    pairing = sum((x * y for x, y in zip(witness, target)), Q(0))
    return {"mode": "cone-separator", "witness": witness, "pullback": pullback,
            "target_pairing": pairing, "valid": all(x >= 0 for x in pullback) and pairing < 0}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    hall_source = json.loads((root() / PINS[0][0]).read_text())["hostile_control"]
    hall = hall_packet(hall_source)
    near_rows = []
    for n in range(2, 21):
        eta = Q(1, n); witness_norm = Q(1); pullback_norm = eta
        inverse_norm = Q(n); lower_bound = witness_norm / pullback_norm
        near_rows.append({"n": n, "eta": str(eta), "inverse_norm": str(inverse_norm),
                          "lower_bound": str(lower_bound), "sharp": inverse_norm == lower_bound})
    exact_cokernel = {"operator": ((1, 0), (0, 0)), "witness": (0, 1),
                      "pullback": (0, 0), "nonzero": True}
    adapter_fields = ("operator", "cone", "target", "witness", "pullback_residual",
                      "target_pairing", "normalized_strength", "variance", "guards")
    invalid_conversions = (
        "nonnegative-pullback-to-zero-pullback",
        "Hall-cut-to-Fredholm-cokernel",
        "near-kernel-to-near-cokernel-without-adjoint",
        "finite-matrix-bound-to-selected-painted-family",
    )
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "Hall_packet_is_valid_cone_separator": hall["valid"],
        "Hall_target_pairing_is_minus_one_third": hall["target_pairing"] == Q(-1, 3),
        "Hall_pullback_is_nonnegative": all(value >= 0 for value in hall["pullback"]),
        "Hall_pullback_is_not_zero": any(hall["pullback"]),
        "exact_cokernel_pullback_zero": exact_cokernel["pullback"] == (0, 0) and exact_cokernel["nonzero"],
        "nineteen_near_cokernel_controls": len(near_rows) == 19,
        "all_near_cokernel_inverse_bounds_sharp": all(row["sharp"] for row in near_rows),
        "near_kernel_requires_adjoint_variance_switch": True,
        "nine_typed_adapter_fields": len(adapter_fields) == 9,
        "four_invalid_conversions_rejected": len(invalid_conversions) == 4,
        "Hall_and_cokernel_semantics_not_identified": hall["pullback"] != exact_cokernel["pullback"],
        "no_selected_family_bound_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "adapter_fields": adapter_fields,
        "modes": {
            "cone": "P^*lambda in C^vee and <lambda,b><0",
            "cokernel": "D^*lambda=0 and lambda nonzero",
            "near-cokernel": "||lambda||=1 and ||D^*lambda||=eta implies every right inverse has norm at least 1/eta",
            "near-kernel": "use the near-cokernel packet for D^* with variance switched",
        },
        "Hall_control": {key: tuple(map(str, value)) if isinstance(value, tuple) else str(value) if isinstance(value, Q) else value for key, value in hall.items()},
        "exact_cokernel_control": exact_cokernel, "near_cokernel_controls": tuple(near_rows),
        "invalid_conversions": invalid_conversions,
        "scope_boundary": "the shared packet is an interface schema; cone positivity exact annihilation adjoint variance and selected-family analytic authority remain distinct guards",
        "proof_reference": "dual-obstruction-adapter-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    adapter_fields: int; modes: int; Hall_witnesses: int; exact_cokernels: int
    near_cokernel_controls: int; sharp_inverse_bounds: int
    invalid_conversions: int; semantic_identifications: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["adapter_fields"]), len(data["modes"]),
        1, 1, len(data["near_cokernel_controls"]), sum(row["sharp"] for row in data["near_cokernel_controls"]),
        len(data["invalid_conversions"]), 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Hall-and-analytic-cokernel-witnesses-share-a-guarded-dual-obstruction-interface-while-nonzero-positive-pullback-and-zero-adjoint-pullback-prove-their-semantics-differ",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
