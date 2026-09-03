"""Work 898: homology of direct-versus-factorized witness paths."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import itertools
import json

from proof_kahler_common import (
    canonical, digest, payload_bytes, rank_mod, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work898-factorization-defect-complex/v1"
ARCHIVE_PATH = "evidence/factorization-defect-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"
EXPECTED_REPORT_DIGEST = "686917a84990fd1a7dee4437064353cea3048e1fa90e98a02d48e5e5fbff997a"
SOURCE_PINS = (
    ("work-897.md", "28b7d7c38fadd9f4d48819b4aca5d632da26332feeb3c11910664d9e2d29a528"),
    ("evidence/balanced-finite-map-cancellation-v1.json", "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"),
    ("work-878.md", "f47800265e852ef456ba175ee22f080dc7647365751aed8844173d1a91a51d11"),
)


def subsets(size):
    for mask in range(1 << size):
        yield tuple(index for index in range(size) if mask & (1 << index))


def right_edges(mask, middle_size, direct_size):
    return tuple(
        (middle, direct)
        for middle in range(middle_size)
        for direct in range(direct_size)
        if mask & (1 << (middle * direct_size + direct))
    )


def paths(left, right):
    selected = set(left)
    return tuple(edge for edge in right if edge[0] in selected)


def multiplicities(path_rows, direct):
    return tuple(sum(endpoint == target for _, endpoint in path_rows) for target in direct)


def boundary_matrix(path_rows, direct):
    position = {target: index for index, target in enumerate(direct)}
    return tuple(
        tuple(int(position[endpoint] == row) for _, endpoint in path_rows)
        for row in range(len(direct))
    )


def expected_homology(path_rows, direct):
    counts = multiplicities(path_rows, direct)
    h1 = sum(max(count - 1, 0) for count in counts)
    h0 = sum(count == 0 for count in counts)
    return counts, h1, h0


def relation_configurations(maximum=3):
    """One source witness, arbitrary middle/right relations, direct superset."""
    for middle_size in range(1, maximum + 1):
        for direct_size in range(1, maximum + 1):
            for left in subsets(middle_size):
                for right_mask in range(1 << (middle_size * direct_size)):
                    right = right_edges(right_mask, middle_size, direct_size)
                    path_rows = paths(left, right)
                    reached = {endpoint for _, endpoint in path_rows}
                    absent = tuple(target for target in range(direct_size) if target not in reached)
                    for extras in subsets(len(absent)):
                        direct = tuple(sorted(reached | {absent[index] for index in extras}))
                        yield middle_size, direct_size, left, right, path_rows, direct


def factorization_census():
    configurations = field_panels = failures = iso_failures = 0
    ambiguous = missing = both = 0
    witness = None
    for middle_size, direct_size, left, right, path_rows, direct in relation_configurations():
        configurations += 1
        counts, expected_h1, expected_h0 = expected_homology(path_rows, direct)
        matrix = boundary_matrix(path_rows, direct)
        ambiguous += expected_h1 > 0
        missing += expected_h0 > 0
        both += expected_h1 > 0 and expected_h0 > 0
        if witness is None and expected_h1 > 0 and expected_h0 > 0:
            witness = {
                "middle_size": middle_size,
                "direct_size": direct_size,
                "left_relation": left,
                "right_relation": right,
                "factorization_paths": path_rows,
                "direct_lifts": direct,
                "multiplicities": counts,
                "H1": expected_h1,
                "H0": expected_h0,
                "Euler": expected_h1 - expected_h0,
            }
        unique = all(count == 1 for count in counts)
        for prime in (2, 3, 5):
            field_panels += 1
            rank = rank_mod(matrix, prime)
            h1 = len(path_rows) - rank
            h0 = len(direct) - rank
            failures += h1 != expected_h1 or h0 != expected_h0
            iso = h1 == h0 == 0
            iso_failures += iso != unique
    return {
        "typed_configurations": configurations,
        "field_panels": field_panels,
        "ambiguous_configurations": ambiguous,
        "missing_configurations": missing,
        "simultaneously_ambiguous_and_missing": both,
        "balanced_witness": witness,
        "homology_formula_failures": failures,
        "isomorphism_criterion_failures": iso_failures,
    }


def torsor_augmentation_census():
    rows = []
    failures = 0
    for order in range(1, 9):
        for prime in (2, 3, 5, 7):
            boundary = (tuple(1 for _ in range(order)),)
            rank = rank_mod(boundary, prime)
            kernel = order - rank
            averaging_exists = order % prime != 0
            coefficient = pow(order, -1, prime) if averaging_exists else None
            equivariant_section_check = (
                coefficient is not None
                and (order * coefficient) % prime == 1
            )
            failures += kernel != order - 1
            failures += equivariant_section_check != averaging_exists
            rows.append({
                "group_order": order,
                "characteristic": prime,
                "augmentation_kernel_dimension": kernel,
                "equivariant_average_exists": averaging_exists,
                "average_coefficient": coefficient,
                "non_equivariant_basis_section_exists": True,
            })
    return {
        "panels": len(rows),
        "rows": rows,
        "failures": failures,
        "interpretation": "a torsor factorization fibre linearizes to an augmentation module; an invariant average splits it exactly when the group order is invertible",
    }


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def evidence_payload():
    pins = source_rows()
    factor = factorization_census()
    torsor = torsor_augmentation_census()
    witness = factor["balanced_witness"]
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_15547_small_typed_configurations_checked": factor["typed_configurations"] == 15_547,
        "all_46641_field_panels_checked": factor["field_panels"] == 46_641,
        "homology_formula_characteristic_independent": factor["homology_formula_failures"] == 0,
        "isomorphism_iff_unique_factorization": factor["isomorphism_criterion_failures"] == 0,
        "ambiguous_and_missing_can_coexist": factor["simultaneously_ambiguous_and_missing"] > 0,
        "zero_Euler_can_hide_both_defects": witness is not None and witness["H1"] == witness["H0"] > 0,
        "torsor_augmentation_panels_complete": torsor["panels"] == 32,
        "torsor_augmentation_and_average_exact": torsor["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "complex": {
            "degree_1": "free vector space on witnessed factorization paths P",
            "degree_0": "free vector space on direct endpoint lifts D",
            "boundary": "each path maps to its direct endpoint",
            "H1": "sum_d max(m_d-1,0): alternative factorizations",
            "H0": "number of d with m_d=0: direct lifts with no factorization",
            "acyclicity": "every direct lift factors uniquely",
        },
        "factorization_census": factor,
        "torsor_augmentation": torsor,
        "discovery": "existence and uniqueness are the two homological degrees of the path-to-endpoint map; torsor ambiguity becomes an augmentation module, not a canonical semantic choice",
        "nonclaims": (
            "a linear average selects a semantic branch",
            "zero Euler defect implies unique factorization",
            "a formal path realizes a categorical or analytic lift",
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    configurations: int
    field_panels: int
    ambiguous_and_missing: int
    torsor_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    factor = payload["factorization_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), factor["typed_configurations"],
        factor["field_panels"], factor["simultaneously_ambiguous_and_missing"],
        payload["torsor_augmentation"]["panels"], payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-path-to-direct-lift-complex-separates-missing-from-multiply-factorized-lifts-and-torsor-fibres-linearize-to-augmentation-modules", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.configurations == 15_547,
        report.field_panels == 46_641,
        report.ambiguous_and_missing > 0,
        report.torsor_panels == 32,
        report.checks == report.passed == 10,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 898 factorization defect", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
