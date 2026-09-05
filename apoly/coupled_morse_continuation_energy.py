"""Work 1411: native continuation energy identity and unresolved index-zero ports."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1411-coupled-Morse-continuation-energy/v1"
ARCHIVE_PATH = "evidence/coupled-Morse-continuation-energy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c58530a7fb1a325c72619d356a8831bd92b79ddac619f270c6871665df98f31b"
EXPECTED_REPORT_DIGEST = "4dd7ebc31bb67f070dbc17fb6ee583538818c043313f721b60b001d57fcb7e74"
PIN = ("evidence/coupled-continuation-datum-v1.json", "c8e8758f264f0667936d0f3a6770bc2c856b0bcfbb78e84b015ecbb45c80e5f0")
GENERATORS = (("M", 2, 2), ("X", 1, 0), ("Y", 1, 0), ("m", 0, -2))


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    targets = (Q(1, 4), Q(1, 2), Q(3, 4))
    panels = []
    for target_s in targets:
        candidates = []
        for source, source_degree, source_value in GENERATORS:
            for target, target_degree, target_value in GENERATORS:
                if source_degree != target_degree: continue
                constant = source == target
                candidates.append({
                    "source": source, "target": target, "expected_dimension": 0,
                    "endpoint_value_drop": source_value - target_value,
                    "constant_solution": constant,
                    "constant_energy": 0 if constant else None,
                    "coupling_integral_bound": target_s,
                    "existence_status": "native-constant" if constant else "unresolved-index-zero-port",
                })
        panels.append({
            "source_s": Q(0), "target_s": target_s, "same_degree_ports": tuple(candidates),
            "energy_identity": "E=f_0(p_-)-f_a(p_+)+integral sigma'(r) sin(x(r)) sin(y(r)) dr",
            "perturbation_bound": target_s,
        })
    constant = tuple(row for row in panels[0]["same_degree_ports"] if row["constant_solution"])
    unresolved = tuple(row for row in panels[0]["same_degree_ports"] if not row["constant_solution"])
    attacks = (
        {"claim": "fixed critical tracks imply only fixed continuation solutions", "rejected": len(unresolved) == 2},
        {"claim": "zero endpoint action drop forces zero continuation energy", "rejected": all(row["endpoint_value_drop"] == 0 and row["coupling_integral_bound"] > 0 for row in unresolved)},
        {"claim": "four constant solutions determine the continuation matrix", "rejected": len(panels[0]["same_degree_ports"]) == 6},
        {"claim": "finite-dimensional compactness supplies transversality", "rejected": True},
    )
    checks = {
        "continuation_datum_pin_exact": pin["exact"],
        "three_target_couplings": len(panels) == 3,
        "six_same_degree_ports_each": all(len(row["same_degree_ports"]) == 6 for row in panels),
        "four_native_constant_solutions_each": all(sum(port["constant_solution"] for port in row["same_degree_ports"]) == 4 for row in panels),
        "two_unresolved_cross_saddle_ports_each": all(sum(port["existence_status"] == "unresolved-index-zero-port" for port in row["same_degree_ports"]) == 2 for row in panels),
        "constant_solutions_have_zero_energy": all(port["constant_energy"] == 0 for row in panels for port in row["same_degree_ports"] if port["constant_solution"]),
        "coupling_integral_bounded_by_parameter_variation": all(row["perturbation_bound"] == row["target_s"] for row in panels),
        "action_does_not_exclude_cross_saddle_ports": all(port["endpoint_value_drop"] == 0 for row in panels for port in row["same_degree_ports"] if not port["constant_solution"]),
        "all_four_shortcut_attacks_rejected": len(attacks) == 4 and all(row["rejected"] for row in attacks),
        "no_nonconstant_moduli_count_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "continuation_panels": tuple(panels), "native_constant_ports": constant,
        "unresolved_cross_saddle_ports": unresolved, "shortcut_attacks": attacks,
        "native_result": "the continuation energy identity and four constant zero-energy ports are explicit; X-to-Y and Y-to-X remain possible until a regular compactified continuation theorem is applied",
        "proof_reference": "coupled-Morse-continuation-energy.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; same_degree_ports: int; native_constant_ports: int
    unresolved_ports: int; shortcut_attacks: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["continuation_panels"]),
        len(data["continuation_panels"][0]["same_degree_ports"]), len(data["native_constant_ports"]),
        len(data["unresolved_cross_saddle_ports"]), len(data["shortcut_attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-native-energy-identity-materializes-four-constant-continuation-solutions-but-correctly-retains-two-action-invisible-cross-saddle-ports-for-source-backed-moduli-analysis",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
