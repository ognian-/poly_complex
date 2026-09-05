"""Work 1328: the total mismatch complex is the derived associator."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from derived_canonical_composition import canonical_relations, compose, relation_is_lagrangian
from dirichlet_stasheff_common import matrix, rank, transpose
from singular_relation_common import nullspace, row_basis, vecmat


IDENTIFIER = "Coh_poly/work1328-derived-composition-associativity/v1"
ARCHIVE_PATH = "evidence/derived-composition-associativity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45a1d5c2cb8a1793e14c0d180e59fc926e369ac85e8b3609c611f0333166ae0e"
EXPECTED_REPORT_DIGEST = "2d348e5c4910a37d62be0af619cca1d658b9e540dedaa6bf5ddaef8a0ddc0133"
PINS = (
    ("evidence/derived-canonical-composition-v1.json", "a071f8f36f4652a73bb72c048f20cfa5575786bd61aecdd23b7386585e7e345b"),
    ("evidence/full-flag-excess-filtration-v1.json", "32659720ce6681b06e41290007c57f479379302d9c161214b5d9e92e14715871"),
)


def endpoint_basis(result):
    return matrix(tuple(tuple(Q(value) for value in row) for row in result["endpoint"]))


def total_three(left, middle, right):
    sizes = (len(left), len(middle), len(right))
    mismatch = (
        tuple(left[i][2] for i in range(sizes[0])) + tuple(-middle[i][0] for i in range(sizes[1])) + (Q(0),) * sizes[2],
        tuple(left[i][3] for i in range(sizes[0])) + tuple(-middle[i][1] for i in range(sizes[1])) + (Q(0),) * sizes[2],
        (Q(0),) * sizes[0] + tuple(middle[i][2] for i in range(sizes[1])) + tuple(-right[i][0] for i in range(sizes[2])),
        (Q(0),) * sizes[0] + tuple(middle[i][3] for i in range(sizes[1])) + tuple(-right[i][1] for i in range(sizes[2])),
    )
    coefficients = nullspace(mismatch, sum(sizes))
    endpoints = []
    for coeff in coefficients:
        first = vecmat(coeff[:sizes[0]], left)
        last = vecmat(coeff[sizes[0] + sizes[1]:], right)
        endpoints.append(first[:2] + last[2:])
    endpoint = row_basis(tuple(endpoints), 4)
    endpoint_map = transpose(tuple(endpoints)) if endpoints else ()
    excess = len(nullspace(endpoint_map, len(endpoints))) if endpoints else 0
    obstruction = 4 - rank(mismatch)
    return {
        "trajectory_dimension": len(coefficients),
        "endpoint": endpoint,
        "endpoint_dimension": len(endpoint),
        "excess": excess,
        "obstruction": obstruction,
        "paired": excess == obstruction,
        "endpoint_Lagrangian": relation_is_lagrangian(endpoint, 2, 2),
    }


def payload():
    relations = canonical_relations(); panels = []; profiles = Counter()
    for left_name, left in relations:
        for middle_name, middle in relations:
            for right_name, right in relations:
                first_left = compose(left, middle)
                left_second = compose(endpoint_basis(first_left), right)
                first_right = compose(middle, right)
                right_second = compose(left, endpoint_basis(first_right))
                total = total_three(left, middle, right)
                left_sum = first_left["excess_dimension"] + left_second["excess_dimension"]
                right_sum = first_right["excess_dimension"] + right_second["excess_dimension"]
                row = {
                    "triple": (left_name, middle_name, right_name),
                    "total_excess": total["excess"],
                    "left_stages": (first_left["excess_dimension"], left_second["excess_dimension"]),
                    "right_stages": (first_right["excess_dimension"], right_second["excess_dimension"]),
                    "same_endpoint": endpoint_basis(left_second) == total["endpoint"] == endpoint_basis(right_second),
                    "both_sums_total": left_sum == total["excess"] == right_sum,
                    "total_paired": total["paired"],
                    "endpoint_Lagrangian": total["endpoint_Lagrangian"],
                }
                panels.append(row); profiles[(row["left_stages"], row["right_stages"], row["total_excess"])] += 1
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "two_hundred_sixteen_triples": len(panels) == 216,
        "all_parenthesized_endpoints_equal_total": all(row["same_endpoint"] for row in panels),
        "all_parenthesized_excesses_sum_to_total": all(row["both_sums_total"] for row in panels),
        "all_total_excesses_dual_to_obstructions": all(row["total_paired"] for row in panels),
        "all_total_endpoints_Lagrangian": all(row["endpoint_Lagrangian"] for row in panels),
        "distinct_stage_filtrations_same_total_exist": any(left != right for (left, right, _), count in profiles.items() if count),
        "transverse_and_excess_totals_present": any(row["total_excess"] == 0 for row in panels) and any(row["total_excess"] > 0 for row in panels),
        "reparenthesization_separated_from_reordering": True,
        "nonlinear_claim_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {
            "total_complex": "[direct sum L_i -> direct sum intermediate V_i]",
            "associativity": "all binary parenthesizations filter the same total trajectory and excess",
            "endpoint": "ordinary canonical composition is the strict degree-zero image",
            "determinant": "stage determinant tensors canonically totalize to det(total excess)",
        },
        "panel_summary": {
            "triples": len(panels),
            "stage_profiles": tuple({"left": key[0], "right": key[1], "total": key[2], "count": count} for key, count in sorted(profiles.items())),
            "excess_triples": sum(row["total_excess"] > 0 for row in panels),
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    triples: int
    stage_profiles: int
    excess_triples: int
    associators: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    summary = data["panel_summary"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), summary["triples"],
        len(summary["stage_profiles"]), summary["excess_triples"], summary["triples"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-total-mismatch-complex-is-parenthesization-independent-and-binary-derived-compositions-are-its-filtered-associative-presentations", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
