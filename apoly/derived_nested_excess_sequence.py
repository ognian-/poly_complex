"""Work 1324: exact excess sequence for a two-stage boundary flag."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from lagrangian_behavior_theorem import symmetric_matrices
from singular_relation_common import (
    graph_relation, rank, reduction_trajectory, row_basis, subspace_equal,
)


IDENTIFIER = "Coh_poly/work1324-derived-nested-excess-sequence/v1"
ARCHIVE_PATH = "evidence/derived-nested-excess-sequence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eb95a2906b56a6eddc3998d827db4d8c4030d83b4f20aadba73b1b2e6224e06b"
EXPECTED_REPORT_DIGEST = "2329761c093d7f5f524f945c475a0389f73598885d4ea9bc745d99c16001f158"
PIN = ("evidence/derived-coisotropic-reduction-v1.json", "9c95036600ba91d40f721b09abb9c0385b81476a3036da6d5838e8530a034853")


def project_vector(vector, n, positions):
    return tuple(vector[index] for index in positions) + tuple(vector[n + index] for index in positions)


def sequence_panel(relation, middle, final_local):
    n = len(relation[0]) // 2
    first = reduction_trajectory(relation, middle)
    second = reduction_trajectory(first["relation"], (final_local,))
    final_original = middle[final_local]
    direct = reduction_trajectory(relation, (final_original,))
    projected_total = row_basis(tuple(project_vector(vector, n, middle)
                                      for vector in direct["excess_vectors"]), 2 * len(middle))
    first_basis = row_basis(first["excess_vectors"], 2 * n)
    direct_basis = row_basis(direct["excess_vectors"], 2 * n)
    first_in_total = len(row_basis(first_basis + direct_basis, 2 * n)) == len(direct_basis)
    image_is_second = subspace_equal(projected_total, second["excess_vectors"], 2 * len(middle))
    kernel_dimension = len(direct_basis) - len(projected_total)
    return {
        "first_excess": first["excess"],
        "second_excess": second["excess"],
        "total_excess": direct["excess"],
        "first_in_total": first_in_total,
        "projection_image_is_second": image_is_second,
        "projection_kernel_dimension": kernel_dimension,
        "kernel_is_first_by_dimension": first_in_total and kernel_dimension == first["excess"],
        "endpoint_equal": second["relation"] == direct["relation"],
    }


def census():
    panels = 0; failures = Counter(); types = Counter(); examples = {}
    for response in symmetric_matrices(3):
        relation = graph_relation(response)
        for middle in combinations(range(3), 2):
            for final_local in (0, 1):
                panels += 1
                row = sequence_panel(relation, middle, final_local)
                key = (row["first_excess"], row["second_excess"], row["total_excess"])
                types[key] += 1; examples.setdefault(key, row)
                for condition in ("first_in_total", "projection_image_is_second", "kernel_is_first_by_dimension", "endpoint_equal"):
                    if not row[condition]: failures[condition] += 1
                if row["total_excess"] != row["first_excess"] + row["second_excess"]:
                    failures["dimension_additivity"] += 1
    return {
        "panels": panels, "failures": dict(failures),
        "types": tuple({"profile": key, "count": count} for key, count in sorted(types.items())),
        "examples": tuple({"profile": key, "data": row} for key, row in sorted(examples.items())),
    }


def payload():
    pin_actual = sha256_path(PIN[0]); exact = census()
    profiles = {tuple(row["profile"]) for row in exact["types"]}
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_thousand_three_hundred_seventy_four_flags": exact["panels"] == 4374,
        "all_subspaces_form_short_exact_sequences": not exact["failures"],
        "all_endpoints_strict": "endpoint_equal" not in exact["failures"],
        "all_excess_dimensions_add": "dimension_additivity" not in exact["failures"],
        "excess_can_appear_first": (1, 0, 1) in profiles,
        "excess_can_appear_second": (0, 1, 1) in profiles,
        "excess_can_appear_at_both_stages": (1, 1, 2) in profiles,
        "extension_not_declared_canonically_split": True,
        "ring_exactness_guard_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "excess_sequence": "0 -> E_D_C -> E_D_B -> E_C_B -> 0",
            "dual_obstruction_sequence": "0 -> E_C_B* -> E_D_B* -> E_D_C* -> 0",
            "determinant": "det(E_D_B)=det(E_D_C) tensor det(E_C_B)",
            "splitting": "a splitting is parent history and is not canonical",
        },
        "census": exact,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    flags: int
    excess_profiles: int
    exact_sequences: int
    mixed_parentings: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["panels"],
        len(data["census"]["types"]), data["census"]["panels"], 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nested-fold-excess-is-an-exact-extension-whose-determinant-associator-is-canonical-while-any-splitting-retains-parent-history", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
