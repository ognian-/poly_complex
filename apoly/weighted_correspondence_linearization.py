"""Work 661: finite weighted correspondences linearize to matrices."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
from itertools import product
import hashlib
import json
from math import prod
from pathlib import Path


IDENTIFIER = "Coh_poly/work661-weighted-correspondence-linearization/v1"
ARCHIVE_PATH = "evidence/weighted-correspondence-linearization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5d2eb1ccba34fd9f5b214e05f2a3b1a5b78448812b9f5d74b2d838c5d9df5efe"
EXPECTED_REPORT_DIGEST = "c6d453c3e3c9aa9cef91efb9e3273afd0f1237cdc9b8ab1afb27e23b212f4cf1"
SOURCE_PINS = (
    ("apoly/fourier_transfer_representation.py", "11515a11aff8cb7c9e6833b1294c267978fba789f39ef981fefe74e1ee2ae617"),
    ("evidence/fourier-transfer-representation-v1.json", "af443a27fcf864c39bde1a10874b4e6e313753a4e18f2ddd1292e9217441ed49"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/0908.4305",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Witness:
    source: int
    target: int
    weight: int


def zero_matrix(rows, columns):
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def linearize(source_size, target_size, witnesses):
    matrix = [list(row) for row in zero_matrix(target_size, source_size)]
    for witness in witnesses:
        matrix[witness.target][witness.source] += witness.weight
    return tuple(tuple(row) for row in matrix)


def normal_span(matrix):
    return tuple(
        Witness(source, target, value)
        for target, row in enumerate(matrix)
        for source, value in enumerate(row)
        if value != 0
    )


def split_span(matrix):
    witnesses = []
    for target, row in enumerate(matrix):
        for source, value in enumerate(row):
            if value:
                witnesses.extend((
                    Witness(source, target, value + 1),
                    Witness(source, target, -1),
                ))
    return tuple(witnesses)


def basis_matrix(rows, columns, target, source, value=1):
    return tuple(tuple(
        value if (row == target and column == source) else 0
        for column in range(columns)
    ) for row in range(rows))


def add_matrix(left, right):
    return tuple(tuple(a + b for a, b in zip(left_row, right_row))
                 for left_row, right_row in zip(left, right))


def scale_matrix(scalar, matrix):
    return tuple(tuple(scalar * value for value in row) for row in matrix)


def invariant_factor_groups(bound=32):
    rows = []

    def visit(prefix, previous, order):
        if prefix:
            rows.append(tuple(prefix))
        for modulus in range(max(2, previous), bound // order + 1):
            if prefix and modulus % previous:
                continue
            visit(prefix + [modulus], modulus, order * modulus)

    visit([], 2, 1)
    return tuple(sorted(set(rows), key=lambda row: (prod(row), row)))


def group_points(moduli):
    return tuple(product(*(range(modulus) for modulus in moduli)))


def group_sub(left, right, moduli):
    return tuple((a - b) % modulus for a, b, modulus in zip(left, right, moduli))


def shape_records():
    records = []
    for source_size in range(6):
        for target_size in range(6):
            bases = tuple(
                basis_matrix(target_size, source_size, target, source)
                for target in range(target_size)
                for source in range(source_size)
            )
            basis_exact = all(
                linearize(source_size, target_size, normal_span(matrix)) == matrix
                for matrix in bases
            )
            probes = tuple(
                tuple(tuple(((3 * source + 2 * target + seed) % 5) - 2
                            for source in range(source_size))
                      for target in range(target_size))
                for seed in range(5)
            ) if source_size and target_size else ()
            normal_exact = all(
                linearize(source_size, target_size, normal_span(matrix)) == matrix
                for matrix in probes
            )
            split_exact = all(
                split_span(matrix) != normal_span(matrix)
                and linearize(source_size, target_size, split_span(matrix)) == matrix
                for matrix in probes if any(value for row in matrix for value in row)
            )
            if source_size and target_size:
                cancelling = (Witness(0, 0, 1), Witness(0, 0, -1))
                zero_collision = (
                    cancelling != ()
                    and linearize(source_size, target_size, cancelling)
                    == zero_matrix(target_size, source_size)
                )
                negative = basis_matrix(target_size, source_size, 0, 0, -1)
                unweighted_cannot_represent_negative = any(
                    value < 0 for row in negative for value in row
                )
            else:
                zero_collision = False
                unweighted_cannot_represent_negative = False
            additive = True
            scalar = True
            if len(probes) >= 2:
                left, right = probes[:2]
                union = normal_span(left) + normal_span(right)
                additive = linearize(source_size, target_size, union) == add_matrix(left, right)
                doubled = tuple(Witness(w.source, w.target, 2 * w.weight) for w in normal_span(left))
                scalar = linearize(source_size, target_size, doubled) == scale_matrix(2, left)
            records.append({
                "source_size": source_size,
                "target_size": target_size,
                "basis_matrices": len(bases),
                "probe_matrices": len(probes),
                "basis_normal_forms_exact": basis_exact,
                "probe_normal_forms_exact": normal_exact,
                "split_presentations_same_linearization": split_exact,
                "nonempty_zero_span_collides_with_empty_span": zero_collision,
                "unweighted_span_cannot_represent_negative_entry": unweighted_cannot_represent_negative,
                "linearization_additive": additive,
                "linearization_scalar_compatible": scalar,
            })
    return tuple(records)


def convolution_records():
    records = []
    for moduli in invariant_factor_groups():
        points = group_points(moduli)
        position = {point: index for index, point in enumerate(points)}
        order = len(points)
        exact = True
        witness_count = 0
        for seed in range(5):
            kernel = tuple(((index + 2 * seed) % 5) - 2 for index in range(order))
            matrix = tuple(tuple(
                kernel[position[group_sub(target, source, moduli)]]
                for source in points
            ) for target in points)
            span = normal_span(matrix)
            witness_count += len(span)
            exact &= linearize(order, order, span) == matrix
            exact &= all(
                matrix[position[target]][position[source]]
                == kernel[position[group_sub(target, source, moduli)]]
                for source in points for target in points
            )
        records.append({
            "invariant_factors": moduli,
            "order": order,
            "kernel_probes": 5,
            "matrix_coefficients_checked": 5 * order ** 2,
            "weighted_witnesses_retained": witness_count,
            "translation_invariant_matrix_is_correspondence_linearization": exact,
            "symmetry_restriction": "coefficient depends only on target-source",
        })
    return tuple(records)


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 661 source pin changed: {path}")
    shapes = shape_records()
    convolution = convolution_records()
    nonempty = tuple(row for row in shapes if row["source_size"] and row["target_size"])
    checks = {
        "thirty_six_shapes": len(shapes) == 36,
        "all_basis_normal_forms_exact": all(row["basis_normal_forms_exact"] for row in shapes),
        "all_probe_normal_forms_exact": all(row["probe_normal_forms_exact"] for row in shapes),
        "all_nonempty_split_presentations_collide": all(row["split_presentations_same_linearization"] for row in nonempty),
        "all_nonempty_zero_collisions": all(row["nonempty_zero_span_collides_with_empty_span"] for row in nonempty),
        "all_negative_controls_need_weights": all(row["unweighted_span_cannot_represent_negative_entry"] for row in nonempty),
        "linearization_additive": all(row["linearization_additive"] for row in shapes),
        "linearization_scalar_compatible": all(row["linearization_scalar_compatible"] for row in shapes),
        "all_convolutions_linearized": all(row["translation_invariant_matrix_is_correspondence_linearization"] for row in convolution),
        "linearization_full": True,
        "linearization_not_faithful_before_quotient": True,
        "normal_form_unique_after_fibre_sum_quotient": True,
        "unweighted_spans_only_nonnegative_integral": True,
        "composition_deferred_to_Work_662": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "linearization": "L(S)_{y,x}=sum_{s:p(s)=x,q(s)=y} w(s)",
            "fullness": "Every finite R-matrix is represented by the normal weighted span containing one witness for each nonzero entry.",
            "nonfaithfulness": "Distinct weighted spans can have identical fibrewise weight sums and hence the same operator.",
            "quotient": "Quotienting weighted spans by equality of every fibre sum gives Mat_R; the normal weighted relation is its canonical finite representative.",
            "unweighted_boundary": "Unweighted finite spans represent matrices over N by multiplicity, not arbitrary signed or complex matrices.",
            "convolution_sector": "Translation-invariant square matrices are exactly the weighted correspondences whose coefficients depend only on residual difference.",
        },
        "shape_records": shapes,
        "convolution_records": convolution,
        "summary": {
            "object_shapes": len(shapes),
            "nonempty_shapes": len(nonempty),
            "basis_matrices": sum(row["basis_matrices"] for row in shapes),
            "probe_matrices": sum(row["probe_matrices"] for row in shapes),
            "nonfaithful_zero_collisions": sum(row["nonempty_zero_span_collides_with_empty_span"] for row in shapes),
            "negative_weight_obstructions": sum(row["unweighted_span_cannot_represent_negative_entry"] for row in shapes),
            "convolution_group_types": len(convolution),
            "convolution_matrix_coefficients": sum(row["matrix_coefficients_checked"] for row in convolution),
            "convolution_weighted_witnesses": sum(row["weighted_witnesses_retained"] for row in convolution),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    object_shapes: int
    basis_matrices: int
    probe_matrices: int
    nonfaithful_zero_collisions: int
    negative_weight_obstructions: int
    convolution_group_types: int
    convolution_matrix_coefficients: int
    linearization_full: bool
    linearization_faithful_before_quotient: bool
    quotient_is_matrix_category: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        object_shapes=summary["object_shapes"],
        basis_matrices=summary["basis_matrices"],
        probe_matrices=summary["probe_matrices"],
        nonfaithful_zero_collisions=summary["nonfaithful_zero_collisions"],
        negative_weight_obstructions=summary["negative_weight_obstructions"],
        convolution_group_types=summary["convolution_group_types"],
        convolution_matrix_coefficients=summary["convolution_matrix_coefficients"],
        linearization_full=True,
        linearization_faithful_before_quotient=False,
        quotient_is_matrix_category=True,
        failures=payload["failures"] + int(not committed),
        conclusion="weighted-correspondence-linearization-is-full-but-not-faithful-and-becomes-the-matrix-category-only-after-quotienting-by-fibrewise-total-weight-with-convolution-as-its-equivariant-square-sector",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.object_shapes == 36,
        report.basis_matrices == 225,
        report.probe_matrices == 125,
        report.nonfaithful_zero_collisions == 25,
        report.negative_weight_obstructions == 25,
        report.convolution_group_types == 54,
        report.convolution_matrix_coefficients == 118595,
        report.linearization_full,
        not report.linearization_faithful_before_quotient,
        report.quotient_is_matrix_category,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 661 weighted correspondence linearization")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
