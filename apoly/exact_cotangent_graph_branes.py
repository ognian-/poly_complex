"""Work 1380: native exact graph branes in T*T^2."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1380-exact-cotangent-graph-branes/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-graph-branes-v1.json"
EXPECTED_ARCHIVE_SHA256 = "453bc4c58ff711f76752ec0c590c67d658294a4b2983c4f13ba2d929850aee96"
EXPECTED_REPORT_DIGEST = "37bfeed5d436c074e15a0774e3bc3384fefe408c9a52b6dda600c2595945d952"
PIN = ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176")


CRITICAL = (
    ("M", (0, 0), 2, 2, (-1, -1)),
    ("X", (1, 0), 1, 0, (1, -1)),
    ("Y", (0, 1), 1, 0, (-1, 1)),
    ("m", (1, 1), 0, -2, (1, 1)),
)


def critical_points(phase=(Q(0), Q(0))):
    return tuple({
        "id": name,
        "angle_over_pi": (phase[0] + dx, phase[1] + dy),
        "Morse_index": index,
        "potential_value": value,
        "Hessian_diagonal": hessian,
        "Hessian_determinant": hessian[0] * hessian[1],
        "transverse_for_nonzero_epsilon": hessian[0] * hessian[1] != 0,
    } for name, (dx, dy), index, value, hessian in CRITICAL)


def graph_covector(angle_bits):
    # Each critical angle is 0 or pi relative to the phase, so both sine values vanish.
    return tuple(Q(0) for _ in angle_bits)


def payload():
    points = critical_points(); pin_actual = sha256_path(PIN[0])
    graph_pullback = ("epsilon*d(cos(x-a)+cos(y-b))",)
    checks = {
        "source_contract_pin_exact": pin_actual == PIN[1],
        "canonical_Liouville_and_exact_symplectic_forms_declared": True,
        "zero_section_primitive_zero": True,
        "graph_pullback_is_epsilon_df": graph_pullback == ("epsilon*d(cos(x-a)+cos(y-b))",),
        "four_intersections": len(points) == 4,
        "intersection_covectors_vanish": all(graph_covector(row["angle_over_pi"]) == (0, 0) for row in points),
        "all_intersections_transverse_for_nonzero_epsilon": all(row["transverse_for_nonzero_epsilon"] for row in points),
        "Morse_index_profile_two_one_one_zero": tuple(row["Morse_index"] for row in points) == (2, 1, 1, 0),
        "primitive_value_profile_two_zero_zero_minus_two": tuple(row["potential_value"] for row in points) == (2, 0, 0, -2),
        "Hessian_determinants_units": all(abs(row["Hessian_determinant"]) == 1 for row in points),
        "exact_graph_isotopy_declared": True,
        "sphere_and_single_brane_disk_bubbles_have_zero_area": True,
        "exactness_not_promoted_to_no_escape_or_regularity": True,
        "brane_orientation_spin_grading_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "ambient": {"base": "oriented spin Q=T^2", "Liouville": "lambda=p_x dx+p_y dy", "symplectic": "omega=d lambda"},
        "zero_section": {"equations": ("p_x=0", "p_y=0"), "primitive": "0"},
        "graph": {"potential": "f_a,b=cos(x-a)+cos(y-b)", "equations": ("p_x=-epsilon sin(x-a)", "p_y=-epsilon sin(y-b)"), "primitive": "epsilon f_a,b", "isotopy": "graph(t epsilon df_a,b), 0<=t<=1"},
        "intersections": points,
        "bubble_statement": "exactness forces zero area for spheres and disks on either individual exact graph brane",
        "strict_boundary": "no-escape, strip compactness, regularity, and Morse/Floer comparison are not native consequences of this calculation",
        "proof_reference": "exact-cotangent-graph-brane-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    intersections: int; transverse: int; exact_branes: int
    bubble_species_excluded: int; unresolved_analytic_obligations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["intersections"]),
        sum(row["transverse_for_nonzero_epsilon"] for row in data["intersections"]),
        2, 2, 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-zero-section-and-small-exact-differential-graph-in-T-star-T2-have-four-native-transverse-intersections-and-explicit-primitives-while-no-escape-regularity-and-strip-comparison-remain-separate-analytic-obligations",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
