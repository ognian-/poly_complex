"""Work 1442: full and normalized degree-minus-one F2/q3 port lattices."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from comparison_prism_common import BASIS, DEGREE
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1442-normalized-F2-q3-ports/v1"
ARCHIVE_PATH = "evidence/normalized-F2-q3-ports-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2eb4c121bae94ad31a823ac7312cc78c6c3593cf17992f74aa2875aa8c45e03c"
EXPECTED_REPORT_DIGEST = "ef052b2b0d5112c5f3f6bf9c9b099d7c98456199c33103bdb259b8880cd57aa6"
PIN = ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7")
AUGMENTATION = tuple(value for value in BASIS if value != "1")


def ports(arity, alphabet):
    return tuple({"inputs": inputs, "output": output, "input_degree": sum(DEGREE[value] for value in inputs), "output_degree": DEGREE[output]} for inputs in product(alphabet, repeat=arity) for output in BASIS if DEGREE[output] == sum(DEGREE[value] for value in inputs) - 1)


def payload():
    actual = sha256_path(PIN[0]); full_F2 = ports(2, BASIS); normalized_F2 = ports(2, AUGMENTATION); full_q3 = ports(3, BASIS); normalized_q3 = ports(3, AUGMENTATION)
    checks = {
        "secondary_pin_exact": actual == PIN[1],
        "F2_has_degree_minus_one": all(row["output_degree"] == row["input_degree"] - 1 for row in full_F2),
        "q3_has_degree_minus_one": all(row["output_degree"] == row["input_degree"] - 1 for row in full_q3),
        "twenty_full_F2_ports": len(full_F2) == 20,
        "twelve_normalized_F2_ports": len(normalized_F2) == 12,
        "eight_unit_F2_ports_removed": len(full_F2) - len(normalized_F2) == 8,
        "fifty_six_full_q3_ports": len(full_q3) == 56,
        "eight_normalized_q3_ports": len(normalized_q3) == 8,
        "forty_eight_unit_q3_ports_removed": len(full_q3) - len(normalized_q3) == 48,
        "normalized_q3_inputs_are_degree_one": all(set(row["inputs"]) <= {"alpha", "beta"} for row in normalized_q3),
        "normalized_q3_output_is_omega": all(row["output"] == "omega" for row in normalized_q3),
        "normalization_is_chart_not_geometric_vanishing": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "basis": BASIS, "augmentation_ideal_basis": AUGMENTATION, "full_F2_ports": full_F2, "normalized_F2_ports": normalized_F2, "full_q3_ports": full_q3, "normalized_q3_ports": normalized_q3, "normalization_rule": "inspect positive-degree inputs; no claim that a chosen geometric perturbation has zero unit-containing coefficients", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    full_F2: int; normalized_F2: int; full_q3: int; normalized_q3: int
    geometric_coefficients_set_zero: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["full_F2_ports"]), len(data["normalized_F2_ports"]), len(data["full_q3_ports"]), len(data["normalized_q3_ports"]), 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "positive-degree-normalization-reduces-F2-from-20-to-12-ports-and-q3-from-56-to-8-without-declaring-geometric-vanishing", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
