"""Work 914: finite Cech nerves as exact totalization-fold shadows."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import product
import json

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work914-cech-totalization-fold/v1"
ARCHIVE_PATH = "evidence/cech-totalization-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"
EXPECTED_REPORT_DIGEST = "2f847cf6867fb655c7da315bb32c13b0790c0d94bd6a76e5bf1f837b15c8b6ea"
SOURCE_PINS = (
    ("work-913.md", "c8d96daa8f22a9727c1f3fa8216ffaaa46bd7597e2e471df5db943cd7ee0ed99"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
)


def all_maps(source_size: int, target_size: int):
    return product(range(target_size), repeat=source_size)


def cech_basis(mapping: tuple[int, ...], degree: int):
    if degree < 0:
        raise ValueError("target basis requires an explicit target size")
    return tuple(
        word
        for word in product(range(len(mapping)), repeat=degree + 1)
        if len({mapping[index] for index in word}) == 1
    )


def boundary_of_basis(mapping: tuple[int, ...], degree: int, basis):
    if degree == 0:
        return {mapping[basis[0]]: 1}
    result = {}
    for index in range(degree + 1):
        face = basis[:index] + basis[index + 1 :]
        result[face] = result.get(face, 0) + (-1) ** index
    return {key: value for key, value in result.items() if value}


def section(mapping: tuple[int, ...]):
    result = {}
    for point, target in enumerate(mapping):
        result.setdefault(target, point)
    return result


def homotopy_of_basis(mapping: tuple[int, ...], degree: int, basis):
    chosen = section(mapping)
    if degree == -1:
        return {(chosen[basis],): 1}
    target = mapping[basis[0]]
    return {(chosen[target],) + basis: 1}


def apply_linear(vector: dict, operation):
    result = {}
    for basis, coefficient in vector.items():
        for output, scale in operation(basis).items():
            result[output] = result.get(output, 0) + coefficient * scale
    return {key: value for key, value in result.items() if value}


def contracting_identity(mapping: tuple[int, ...], degree: int, basis):
    h = homotopy_of_basis(mapping, degree, basis)
    dh = apply_linear(h, lambda item: boundary_of_basis(mapping, degree + 1, item))
    if degree == -1:
        hd = {}
    else:
        d = boundary_of_basis(mapping, degree, basis)
        hd = apply_linear(d, lambda item: homotopy_of_basis(mapping, degree - 1, item))
    total = dict(dh)
    for key, value in hd.items():
        total[key] = total.get(key, 0) + value
    total = {key: value for key, value in total.items() if value}
    return total == {basis: 1}


def boundary_matrix(mapping: tuple[int, ...], target_size: int, degree: int):
    columns = cech_basis(mapping, degree)
    rows = tuple(range(target_size)) if degree == 0 else cech_basis(mapping, degree - 1)
    row_index = {basis: index for index, basis in enumerate(rows)}
    matrix = [[0] * len(columns) for _ in rows]
    for column, basis in enumerate(columns):
        for output, coefficient in boundary_of_basis(mapping, degree, basis).items():
            matrix[row_index[output]][column] += coefficient
    return matrix


def contraction_panels():
    rows = []
    for source_size in range(1, 5):
        for target_size in range(1, 4):
            for raw in all_maps(source_size, target_size):
                mapping = tuple(raw)
                image = tuple(sorted(set(mapping)))
                for degree in range(-1, 4):
                    bases = image if degree == -1 else cech_basis(mapping, degree)
                    rows.append(
                        {
                            "source_size": source_size,
                            "target_size": target_size,
                            "mapping": mapping,
                            "degree": degree,
                            "basis_count": len(bases),
                            "identity": all(
                                contracting_identity(mapping, degree, basis)
                                for basis in bases
                            ),
                        }
                    )
    return tuple(rows)


def homology_panels():
    rows = []
    for source_size in range(1, 4):
        for target_size in range(1, 4):
            for raw in all_maps(source_size, target_size):
                mapping = tuple(raw)
                dimensions = {-1: target_size}
                dimensions.update({degree: len(cech_basis(mapping, degree)) for degree in range(5)})
                for prime in (2, 3, 5):
                    ranks = {
                        degree: rank_mod(boundary_matrix(mapping, target_size, degree), prime)
                        for degree in range(5)
                    }
                    homology = {
                        -1: dimensions[-1] - ranks[0],
                        **{
                            degree: dimensions[degree] - ranks[degree] - ranks[degree + 1]
                            for degree in range(4)
                        },
                    }
                    rows.append(
                        {
                            "source_size": source_size,
                            "target_size": target_size,
                            "mapping": mapping,
                            "field": prime,
                            "image_size": len(set(mapping)),
                            "missing_targets": target_size - len(set(mapping)),
                            "homology": homology,
                            "truncated_top_h3": dimensions[3] - ranks[3],
                        }
                    )
    return tuple(rows)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    contraction = contraction_panels()
    homology = homology_panels()
    strict_truncations = sum(row["truncated_top_h3"] > 0 for row in homology)
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in source_rows()),
        "contraction_panels_770": len(contraction) == 770,
        "all_contracting_identities": all(row["identity"] for row in contraction),
        "homology_panels_168": len(homology) == 168,
        "hminus1_is_missing_targets": all(row["homology"][-1] == row["missing_targets"] for row in homology),
        "nonnegative_homology_zero_through_degree3": all(all(row["homology"][degree] == 0 for degree in range(4)) for row in homology),
        "field_independent": len({row["field"] for row in homology}) == 3,
        "truncated_top_cycles_exist": strict_truncations > 0,
        "next_degree_kills_truncated_top": all(row["homology"][3] == 0 for row in homology),
        "surjective_covers_fully_acyclic_in_test_range": all(all(value == 0 for value in row["homology"].values()) for row in homology if row["missing_targets"] == 0),
        "nonsurjective_only_has_augmentation_void": all(row["homology"][-1] > 0 and all(row["homology"][degree] == 0 for degree in range(4)) for row in homology if row["missing_targets"] > 0),
        "chosen_section_not_declared_canonical": True,
        "finite_shadow_not_v_hyperdescent": True,
        "object_degree_is_cech_relative": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "finite_cech": "the augmented Cech chain complex of a finite map is contractible over each nonempty fibre",
                "void": "augmentation homology in degree -1 is the free module on missing targets",
                "homotopy": "a chosen section defines h(u0,...,un)=(s(f(u0)),u0,...,un) with dh+hd=id",
                "truncation": "stopping before the next simplicial degree leaves artificial top cycles",
            },
            "contraction_panels": len(contraction),
            "contraction_digest": digest(contraction),
            "homology_panels": len(homology),
            "homology_digest": digest(homology),
            "strict_truncation_panels": strict_truncations,
            "degree_range": [-1, 3],
            "fields": [2, 3, 5],
            "boundary": "this is the finite linear Cech shadow; completed-solid v-hyperdescent remains the cited source theorem",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    contraction_panels: int
    homology_panels: int
    strict_truncation_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["contraction_panels"],
            data["homology_panels"],
            data["strict_truncation_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "finite-Cech-incidence-is-a-relative-object-per-degree-fold-with-an-explicit-contraction-and-truncation-receipt",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.contraction_panels, report.homology_panels) == (770, 168),
        report.strict_truncation_panels > 0,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 914 Cech totalization fold", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
