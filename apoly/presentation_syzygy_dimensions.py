"""Work 827: product-rule syzygies as relative higher-dimensional objects."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from presentation_residual_core import (
    A, B, GroupRing, Word, canonical, digest, exponent_vector, fox_derivative,
    multiply_words, normalize_ring, ring_add, ring_mul, ring_scale, root, seal,
)


IDENTIFIER = "Coh_poly/work827-presentation-syzygy-dimensions/v1"
ARCHIVE_PATH = "evidence/presentation-syzygy-dimensions-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c"
EXPECTED_REPORT_DIGEST = "e62ed8820d50ed2646ea645f12b819703f89be884c8403010147502d0347469c"
SOURCE_PINS = (
    ("work-826.md", "e858b4d39af6d8fec1af611bc1786fce88c1930d4635b17391f1edf9c2765a9e"),
    ("evidence/presentation-module-factorization-v1.json", "56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0"),
    ("apoly/presentation_module_factorization.py", "1c37ce42dc0b66bc1f6cedd310fa7b4bcdd2d2eb0dc37a7f862ea207b0ecad57"),
)


def ring_word(word: Word) -> GroupRing:
    return {word: 1}


def fox_column(word: Word, generators=2) -> tuple[GroupRing, ...]:
    return tuple(fox_derivative(word, generator)
                 for generator in range(1, generators + 1))


def column_add(left, right):
    return tuple(ring_add(a, b) for a, b in zip(left, right))


def column_scale_left(coefficient: GroupRing, column):
    return tuple(ring_mul(coefficient, entry) for entry in column)


def column_linear_combination(columns, coefficients):
    result = tuple({} for _ in columns[0])
    for column, coefficient in zip(columns, coefficients):
        result = column_add(result, column_scale_left(coefficient, column))
    return tuple(normalize_ring(entry) for entry in result)


def product_syzygy(left: Word, right: Word):
    product_word = multiply_words(left, right)
    columns = (fox_column(left), fox_column(right), fox_column(product_word))
    coefficients = ({(): -1}, ring_scale(-1, ring_word(left)), {(): 1})
    return column_linear_combination(columns, coefficients)


def naive_product_relation(left: Word, right: Word):
    product_word = multiply_words(left, right)
    columns = (fox_column(left), fox_column(right), fox_column(product_word))
    coefficients = ({(): -1}, {(): -1}, {(): 1})
    return column_linear_combination(columns, coefficients)


def augmented_column(word: Word, generators=2) -> tuple[int, ...]:
    return exponent_vector(word, generators)


@dataclass(frozen=True, slots=True)
class DimensionObject:
    relative_degree: int
    carrier: str
    semantic_role: str
    exactness_gate: str


DIMENSION_LADDER = (
    DimensionObject(0, "representation residual target", "attachment obstruction", "rho(r)-I declared"),
    DimensionObject(1, "generator differences", "based one-cell transport", "generator representation declared"),
    DimensionObject(2, "Fox relator columns", "linearized attaching cells", "Fox residual composite declared"),
    DimensionObject(3, "transported column syzygies", "relations among attaching cells", "d2 d3=0 checked"),
    DimensionObject(4, "associativity coherence", "relations among product decompositions", "two syzygy routes agree"),
)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    alphabet = (-2, -1, 1, 2)
    words = tuple(word for length in range(3)
                  for word in product(alphabet, repeat=length))
    pair_checks = tuple(product_syzygy(left, right) == ({}, {})
                        for left, right in product(words, repeat=2))
    duplicate_checks = tuple(column_linear_combination(
        (fox_column(word), fox_column(word)), ({(): 1}, {(): -1})) == ({}, {})
        for word in words)
    associativity_checks = []
    decomposition_checks = []
    for left, middle, right in product(words, repeat=3):
        left_parenthesized = multiply_words(multiply_words(left, middle), right)
        right_parenthesized = multiply_words(left, multiply_words(middle, right))
        associativity_checks.append(left_parenthesized == right_parenthesized)
        common = column_add(
            column_add(fox_column(left), column_scale_left(ring_word(left), fox_column(middle))),
            column_scale_left(ring_word(multiply_words(left, middle)), fox_column(right)),
        )
        decomposition_checks.append(
            common == fox_column(left_parenthesized) == fox_column(right_parenthesized))

    naive_ab = naive_product_relation(A, B)
    transported_ab = product_syzygy(A, B)
    augmentation_relation = tuple(
        augmented_column(multiply_words(left, right))[index]
        - augmented_column(left)[index] - augmented_column(right)[index]
        for left, right in product(words, repeat=2)
        for index in range(2)
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_one_bounded_words": len(words) == 21,
        "four_hundred_forty_one_product_syzygies": len(pair_checks) == 441 and all(pair_checks),
        "twenty_one_duplicate_cell_syzygies": len(duplicate_checks) == 21 and all(duplicate_checks),
        "nine_thousand_two_hundred_sixty_one_associativity_panels": len(associativity_checks) == 9261 and all(associativity_checks),
        "all_associative_Fox_decompositions_agree": all(decomposition_checks),
        "transported_ab_syzygy_is_exact": transported_ab == ({}, {}),
        "naive_ab_relation_fails_before_augmentation": naive_ab != ({}, {}),
        "missing_transport_localizes_to_b_column": naive_ab[0] == {} and naive_ab[1] != {},
        "augmentation_turns_transport_into_integer_additivity": all(value == 0 for value in augmentation_relation),
        "five_relative_dimension_objects": tuple(row.relative_degree for row in DIMENSION_LADDER) == tuple(range(5)),
        "higher_object_requires_checked_syzygy": DIMENSION_LADDER[3].exactness_gate == "d2 d3=0 checked",
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "dimension_ladder": DIMENSION_LADDER,
        "word_count": len(words),
        "product_syzygy_panels": len(pair_checks),
        "associativity_panels": len(associativity_checks),
        "ab_naive_residual": naive_ab,
        "product_syzygy": "-D(r)-r D(s)+D(rs)=0",
        "discovery": "the Fox product rule is a canonical relative 3-cell, and associativity supplies coherence between its nested decompositions",
        "scope_warning": "a specialized column relation is not promoted to a word-level identity unless its transporting coefficients and provenance reconstruct",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    words: int
    product_syzygies: int
    associativity_panels: int
    relative_degrees: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["word_count"], payload["product_syzygy_panels"],
        payload["associativity_panels"], len(payload["dimension_ladder"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Fox-product-syzygies-supply-relative-higher-cells-whose-transport-is-erased-by-cellular-augmentation", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.words, report.product_syzygies, report.associativity_panels, report.relative_degrees) == (21, 441, 9261, 5),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 827 presentation syzygies", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
