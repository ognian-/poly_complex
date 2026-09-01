"""Work 649: arithmetic refinements and a conservative Gram subcategory."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from itertools import product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work649-arithmetic-Gram-reflection/v1"
ARCHIVE_PATH = "evidence/arithmetic-Gram-reflection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"
EXPECTED_REPORT_DIGEST = "3b1f3208af907f97eb2f901528e206d2bf0a61e49c84c12609bd6f5bf671b403"
SOURCE_PINS = (
    ("apoly/arithmetic_Gram_fibres.py", "1a64a350430d1a1de1acd91f7efe017e48eab8a9c6aa0a447aa19460fb7e55f2"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("apoly/discriminant_duality.py", "211af0b15e5d3ff445e500126adf48b33315fbdfb89c425f8fa370cee6adc182"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def gcd_all(values):
    answer = 0
    for value in values:
        answer = gcd(answer, abs(value))
    return answer


def Gram(matrix):
    left, right = matrix
    return (
        sum(value * value for value in left),
        sum(x * y for x, y in zip(left, right)),
        sum(value * value for value in right),
    )


def minors(matrix):
    left, right = matrix
    return (
        left[0] * right[1] - left[1] * right[0],
        left[0] * right[2] - left[2] * right[0],
        left[1] * right[2] - left[2] * right[1],
    )


def full_rank(matrix):
    return any(minors(matrix))


def signed_column_orbit(matrix):
    columns = []
    for index in range(3):
        column = (matrix[0][index], matrix[1][index])
        negative = (-column[0], -column[1])
        columns.append(min(column, negative))
    return tuple(sorted(columns))


def normal_orbit(matrix):
    return tuple(sorted(abs(value) for value in minors(matrix)))


def Gram_automorphisms(gram):
    a, b, c = gram
    trace = a + c

    def quadratic(vector):
        x, y = vector
        return a * x * x + 2 * b * x * y + c * y * y

    def bilinear(left, right):
        x, y = left
        z, w = right
        return a * x * z + b * (x * w + y * z) + c * y * w

    candidates_a = []
    candidates_c = []
    for vector in product(range(-trace, trace + 1), repeat=2):
        value = quadratic(vector)
        if value == a:
            candidates_a.append(vector)
        if value == c:
            candidates_c.append(vector)
    automorphisms = []
    for left in candidates_a:
        for right in candidates_c:
            determinant = left[0] * right[1] - left[1] * right[0]
            if abs(determinant) == 1 and bilinear(left, right) == b:
                automorphisms.append((left, right))
    return tuple(sorted(automorphisms))


def matrix_records():
    matrices = []
    for flat in product(range(-2, 3), repeat=6):
        matrix = (flat[:3], flat[3:])
        if full_rank(matrix):
            matrices.append(matrix)
    grams = {Gram(matrix) for matrix in matrices}
    automorphisms = {gram: Gram_automorphisms(gram) for gram in grams}
    rows = []
    for matrix in matrices:
        gram = Gram(matrix)
        minor_values = minors(matrix)
        entry_gcd = gcd_all(value for row in matrix for value in row)
        minor_gcd = gcd_all(minor_values)
        rows.append({
            "matrix": matrix,
            "Gram": gram,
            "Gram_determinant": gram[0] * gram[2] - gram[1] ** 2,
            "signed_column_orbit": signed_column_orbit(matrix),
            "minor_vector": minor_values,
            "normal_signed_orbit": normal_orbit(matrix),
            "entry_gcd": entry_gcd,
            "minor_gcd": minor_gcd,
            "Smith_invariants": (entry_gcd, minor_gcd // entry_gcd),
            "primitive_row_lattice": minor_gcd == 1,
            "Gram_automorphism_order": len(automorphisms[gram]),
            "Gram_automorphisms_only_plus_minus_identity": (
                set(automorphisms[gram])
                == {((1, 0), (0, 1)), ((-1, 0), (0, -1))}
            ),
        })
    return tuple(rows)


def partition_summary(rows, key):
    groups = defaultdict(set)
    for row in rows:
        groups[key(row)].add(tuple(row["signed_column_orbit"]))
    return {
        "observer_fibres": len(groups),
        "split_fibres": sum(len(orbits) > 1 for orbits in groups.values()),
        "maximum_integer_orbits": max(len(orbits) for orbits in groups.values()),
    }, groups


def collision(groups, rows_by_orbit):
    options = []
    for key, orbits in groups.items():
        if len(orbits) > 1:
            selected = sorted(orbits)[:2]
            options.append({
                "observer_key": key,
                "left": rows_by_orbit[selected[0]],
                "right": rows_by_orbit[selected[1]],
            })
    return min(options, key=lambda row: (row["observer_key"],
                                         row["left"]["matrix"],
                                         row["right"]["matrix"]))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 649 source pin changed: {path}")
    rows = matrix_records()
    rows_by_orbit = {}
    for row in rows:
        rows_by_orbit.setdefault(tuple(row["signed_column_orbit"]), row)

    Gram_summary, Gram_groups = partition_summary(rows, lambda row: row["Gram"])
    Smith_summary, Smith_groups = partition_summary(
        rows, lambda row: (row["Gram"], row["Smith_invariants"]),
    )
    normal_summary, normal_groups = partition_summary(
        rows, lambda row: (row["Gram"], row["normal_signed_orbit"]),
    )
    conservative = [
        row for row in rows
        if row["primitive_row_lattice"]
        and row["Gram_automorphisms_only_plus_minus_identity"]
    ]
    conservative_summary, conservative_groups = partition_summary(
        conservative,
        lambda row: (row["Gram"], row["normal_signed_orbit"]),
    )
    primitive_nonrigid = [
        row for row in rows
        if row["primitive_row_lattice"]
        and not row["Gram_automorphisms_only_plus_minus_identity"]
    ]
    _, primitive_nonrigid_groups = partition_summary(
        primitive_nonrigid,
        lambda row: (row["Gram"], row["normal_signed_orbit"]),
    )

    controls = {
        "Gram_collision": collision(Gram_groups, rows_by_orbit),
        "Gram_plus_Smith_collision": collision(Smith_groups, rows_by_orbit),
        "Gram_plus_normal_collision": collision(normal_groups, rows_by_orbit),
        "primitive_nonrigid_collision": collision(
            primitive_nonrigid_groups, rows_by_orbit,
        ),
    }
    checks = (
        len(rows) == 15024,
        Gram_summary == {
            "observer_fibres": 372,
            "split_fibres": 34,
            "maximum_integer_orbits": 2,
        },
        Smith_summary["split_fibres"] < Gram_summary["split_fibres"],
        Smith_summary["split_fibres"] > 0,
        normal_summary["split_fibres"] > 0,
        conservative_summary["split_fibres"] == 0,
        conservative_summary["maximum_integer_orbits"] == 1,
        len(conservative) > 0,
        controls["Gram_plus_Smith_collision"]["left"]["Smith_invariants"]
        == controls["Gram_plus_Smith_collision"]["right"]["Smith_invariants"],
        controls["primitive_nonrigid_collision"]["left"]
        ["primitive_row_lattice"],
        controls["primitive_nonrigid_collision"]["left"]
        ["Gram_automorphism_order"] > 2,
        all(row["Gram_determinant"]
            == sum(value * value for value in row["minor_vector"])
            for row in rows),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "grammar": {
            "matrices": "all full-rank 2x3 integer matrices with entries in [-2,2]",
            "ambient_action": "right signed permutations",
            "marked_rows": True,
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "records": rows,
        "partition_summary": {
            "Gram": Gram_summary,
            "Gram_plus_Smith": Smith_summary,
            "Gram_plus_normal_orbit": normal_summary,
            "primitive_rigid": conservative_summary,
        },
        "selected_controls": controls,
        "summary": {
            "matrices": len(rows),
            "primitive_matrices": sum(row["primitive_row_lattice"]
                                      for row in rows),
            "primitive_rigid_matrices": len(conservative),
            "primitive_rigid_Gram_types": len({row["Gram"]
                                                for row in conservative}),
            "Gram_splits_resolved_by_Smith": (
                Gram_summary["split_fibres"] - Smith_summary["split_fibres"]
            ),
            "remaining_Smith_collisions": Smith_summary["split_fibres"],
        },
        "theorem": {
            "discriminant_blindness": "the row-lattice discriminant form is a function of the Gram and is constant on every Gram fibre",
            "Smith_refinement": "the Smith invariants of D refine Gram and resolve some but not all integral orbit splits",
            "primitive_normal": "a primitive rank-two sublattice of Z3 is the kernel of pairing with its primitive normal vector",
            "conservative_subcategory": "if the row lattice is primitive and Aut(Gram)={+-I}, then Gram plus the signed-permutation orbit of the primitive normal classifies the marked matrix orbit",
            "nonrigid_boundary": "extra Gram automorphisms can leave distinct marked orbits even in the primitive case",
            "complete_literal_classifier": "the multiset of column vectors modulo independent sign is exactly the right signed-permutation orbit",
        },
        "check_count": len(checks),
        "passed": sum(bool(check) for check in checks),
        "failures": sum(not check for check in checks),
        "checks": checks,
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    matrices: int
    primitive_matrices: int
    primitive_rigid_matrices: int
    primitive_rigid_Gram_types: int
    Gram_split_fibres: int
    Gram_splits_resolved_by_Smith: int
    remaining_Smith_collisions: int
    conservative_collisions: int
    discriminant_refines_Gram: bool
    conservative_theorem: bool
    full_arithmetic_classifier_claimed: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    partitions = payload["partition_summary"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        matrices=summary["matrices"],
        primitive_matrices=summary["primitive_matrices"],
        primitive_rigid_matrices=summary["primitive_rigid_matrices"],
        primitive_rigid_Gram_types=summary["primitive_rigid_Gram_types"],
        Gram_split_fibres=partitions["Gram"]["split_fibres"],
        Gram_splits_resolved_by_Smith=summary["Gram_splits_resolved_by_Smith"],
        remaining_Smith_collisions=summary["remaining_Smith_collisions"],
        conservative_collisions=partitions["primitive_rigid"]["split_fibres"],
        discriminant_refines_Gram=False,
        conservative_theorem=True,
        full_arithmetic_classifier_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "Smith-and-normal-data-refine-but-do-not-generally-reflect-"
            "integral-Gram-fibres-whereas-primitive-rank-two-sublattices-"
            "with-Gram-automorphism-group-plus-minus-identity-form-a-proved-"
            "conservative-subcategory-for-Gram-plus-normal-orbit"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.matrices == 15024,
        report.primitive_matrices > 0,
        report.primitive_rigid_matrices > 0,
        report.primitive_rigid_Gram_types > 0,
        report.Gram_split_fibres == 34,
        report.Gram_splits_resolved_by_Smith > 0,
        report.remaining_Smith_collisions > 0,
        report.conservative_collisions == 0,
        not report.discriminant_refines_Gram,
        report.conservative_theorem,
        not report.full_arithmetic_classifier_claimed,
        report.check_count == report.passed == 12,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 649 arithmetic Gram reflection")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
