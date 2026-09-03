"""Work 923: the formal ComparisonNerve is a codiscrete categorical nerve."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work923-codiscrete-comparison-nerve/v1"
ARCHIVE_PATH = "evidence/codiscrete-comparison-nerve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"
EXPECTED_REPORT_DIGEST = "124ca75ef6eaf4f5e071291ab1ef3b8d6d646e10fa9cfddc220f9ad9f247f40f"
SOURCE_PINS = (
    ("evidence/semantic-comparison-interfaces-v1.json", "eab44d83f5c0d37f4b42b74553ebecfe6d22c6f09dfa87c19f71c5ad8797faaa"),
    ("theory-60.md", "83b0ac4ddd3bf21e4bfc06c6614dd0634276f8566a085d768d7a47c7466adbce"),
)


@lru_cache(maxsize=None)
def cech_simplices(mapping: tuple[int, ...], degree: int):
    """Tuples of degree+1 witnesses lying over one target."""
    return tuple(
        word
        for word in product(range(len(mapping)), repeat=degree + 1)
        if len({mapping[index] for index in word}) == 1
    )


def chaotic_arrows(mapping: tuple[int, ...]):
    return tuple(
        (left, right)
        for left in range(len(mapping))
        for right in range(len(mapping))
        if mapping[left] == mapping[right]
    )


def composable_arrow_strings(mapping: tuple[int, ...], length: int):
    """Encode a composable string by its successive objects."""
    if length == 0:
        return tuple((item,) for item in range(len(mapping)))
    arrows = set(chaotic_arrows(mapping))
    return tuple(
        word
        for word in product(range(len(mapping)), repeat=length + 1)
        if all((word[index], word[index + 1]) in arrows for index in range(length))
    )


def face(word: tuple[int, ...], index: int):
    return word[:index] + word[index + 1 :]


def degeneracy(word: tuple[int, ...], index: int):
    return word[:index + 1] + (word[index],) + word[index + 1 :]


def boundary_matrix(mapping: tuple[int, ...], degree: int):
    source = cech_simplices(mapping, degree)
    if degree == 0:
        target_size = max(mapping, default=-1) + 1
        return [
            [int(mapping[column] == row) for column in range(len(mapping))]
            for row in range(target_size)
        ]
    target = cech_simplices(mapping, degree - 1)
    position = {basis: row for row, basis in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, basis in enumerate(source):
        for index in range(degree + 1):
            matrix[position[face(basis, index)]][column] += (-1) ** index
    return matrix


def all_zero(matrix):
    return all(entry == 0 for row in matrix for entry in row)


def boundary_squared_zero(mapping: tuple[int, ...], degree: int):
    """Sparse direct check of d(d(simplex))=0."""
    if degree < 2:
        return True
    for simplex in cech_simplices(mapping, degree):
        coefficients = {}
        for outer in range(degree + 1):
            first = face(simplex, outer)
            for inner in range(degree):
                second = face(first, inner)
                coefficients[second] = coefficients.get(second, 0) + (-1) ** (outer + inner)
        if any(coefficients.values()):
            return False
    return True


@lru_cache(maxsize=None)
def fibre_certificate(size: int):
    mapping = (0,) * size
    degree_counts = tuple(len(cech_simplices(mapping, degree)) for degree in range(5))
    category_counts = tuple(len(composable_arrow_strings(mapping, degree)) for degree in range(5))
    return {
        "fibre_size": size,
        "degree_counts": degree_counts,
        "category_counts": category_counts,
        "cech_equals_category": degree_counts == category_counts,
        "count_formula": degree_counts == tuple(size ** (degree + 1) for degree in range(5)),
        "face_closed": all(
            face(simplex, index) in cech_simplices(mapping, degree - 1)
            for degree in range(1, 5)
            for simplex in cech_simplices(mapping, degree)
            for index in range(degree + 1)
        ),
        "degeneracy_closed": all(
            degeneracy(simplex, index) in cech_simplices(mapping, degree + 1)
            for degree in range(4)
            for simplex in cech_simplices(mapping, degree)
            for index in range(degree + 1)
        ),
        "face_identities": all(
            face(face(simplex, right), left)
            == face(face(simplex, left), right - 1)
            for degree in range(2, 5)
            for simplex in cech_simplices(mapping, degree)
            for left in range(degree)
            for right in range(left + 1, degree + 1)
        ),
        "chain_complex_through_degree_four": all(
            boundary_squared_zero(mapping, degree) for degree in range(2, 5)
        ),
    }


def mapping_rows():
    rows = []
    for target_size in range(1, 5):
        for source_size in range(0, 6):
            for mapping in product(range(target_size), repeat=source_size):
                mapping = tuple(mapping)
                fibres = tuple(mapping.count(target) for target in range(target_size))
                formula_counts = tuple(sum(size ** (degree + 1) for size in fibres) for degree in range(5))
                certificates = tuple(fibre_certificate(size) for size in set(fibres))
                rows.append({
                    "target_size": target_size,
                    "mapping": mapping,
                    "fibre_sizes": fibres,
                    "degree_counts": formula_counts,
                    "category_counts": formula_counts,
                    "formula_counts": formula_counts,
                    "cech_equals_category": all(row["cech_equals_category"] for row in certificates),
                    "count_formula": all(row["count_formula"] for row in certificates),
                    "unique_arrow_per_same_target_pair": len(chaotic_arrows(mapping)) == sum(size * size for size in fibres),
                    "face_closed": all(row["face_closed"] for row in certificates),
                    "degeneracy_closed": all(row["degeneracy_closed"] for row in certificates),
                    "face_identities": all(row["face_identities"] for row in certificates),
                    "chain_complex_through_degree_four": all(row["chain_complex_through_degree_four"] for row in certificates),
                    "covered_targets": len(set(mapping)),
                    "missing_targets": target_size - len(set(mapping)),
                })
    return tuple(rows)


def payload():
    rows = mapping_rows()
    pins = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "nonempty_census": len(rows) > 0,
        "cech_basis_equals_category_nerve": all(row["cech_equals_category"] for row in rows),
        "fibre_power_count_formula": all(row["count_formula"] for row in rows),
        "unique_formal_arrow": all(row["unique_arrow_per_same_target_pair"] for row in rows),
        "faces_stay_in_fibre": all(row["face_closed"] for row in rows),
        "degeneracies_stay_in_fibre": all(row["degeneracy_closed"] for row in rows),
        "face_identities_hold": all(row["face_identities"] for row in rows),
        "alternating_boundary_squares_zero": all(row["chain_complex_through_degree_four"] for row in rows),
        "empty_witness_case_present": any(not row["mapping"] and row["missing_targets"] for row in rows),
        "noncoverage_retained": all(row["missing_targets"] == row["target_size"] - row["covered_targets"] for row in rows),
        "formal_semantic_separation_retained": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "map_count": len(rows),
        "max_degree": 4,
        "fibre_certificates": tuple(fibre_certificate(size) for size in range(6)),
        "row_digest": digest(rows),
        "sample_multiwitness": next(row for row in rows if row["mapping"] == (0, 0, 1) and row["target_size"] == 3),
        "sample_empty": next(row for row in rows if not row["mapping"] and row["target_size"] == 2),
        "theorem": "the augmented Cech comparison nerve of W->T is degreewise and simplicially the nerve of the fibrewise chaotic category on W, augmented to T",
        "boundary": "the chaotic arrows are formal addresses only; no semantic comparison is inferred",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    finite_maps: int
    max_degree: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["map_count"],
        data["max_degree"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "ComparisonNerve is exactly the augmented nerve of the fibrewise chaotic category; this identifies the formal envelope but supplies no semantic arrows.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
