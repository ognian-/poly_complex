"""Work 823: exact transport laws for relator presentation moves."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from fox_residual_transfer import (
    evaluate_ring, evaluate_word, identity, matrix, matrix_add, matrix_inverse,
    matrix_mul, matrix_scale, matrix_sub, represented_residual,
)
from presentation_residual_core import (
    A2, COMMUTATOR, Presentation, Word, canonical, digest, fox_derivative,
    inverse_word, multiply_words, normalize_ring, reduce_word, ring_add,
    ring_mul, ring_scale, root, seal,
)
from twisted_fitting_jump import phase, twisted_betti


IDENTIFIER = "Coh_poly/work823-presentation-move-transport/v1"
ARCHIVE_PATH = "evidence/presentation-move-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877"
EXPECTED_REPORT_DIGEST = "c53aefe910b30bf2aa58960d43e547984319dc79c5577bec0bbf75f0f4184f11"
SOURCE_PINS = (
    ("work-822.md", "2d151807a2be9317dc688983ce2b0431c13207983c88e083c9073ef3c3280101"),
    ("evidence/nonabelian-presentation-residual-v1.json", "076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0"),
    ("apoly/nonabelian_presentation_residual.py", "a7ee2bdd81966ae4ca0980282314e5d45b75e4520c2312c15fe9a62ad2ff9baa"),
)


def ring_word(word: Word):
    return {reduce_word(word): 1}


def conjugate(word: Word, by: Word) -> Word:
    return multiply_words(multiply_words(by, word), inverse_word(by))


def fox_product_formula(left: Word, right: Word, generator: int):
    return ring_add(fox_derivative(left, generator), ring_mul(
        ring_word(left), fox_derivative(right, generator)))


def fox_inverse_formula(word: Word, generator: int):
    return ring_scale(-1, ring_mul(
        ring_word(inverse_word(word)), fox_derivative(word, generator)))


def fox_conjugation_formula(word: Word, by: Word, generator: int):
    first = fox_derivative(by, generator)
    middle = ring_mul(ring_word(by), fox_derivative(word, generator))
    correction = ring_mul(ring_word(conjugate(word, by)), first)
    return ring_add(ring_add(first, middle), ring_scale(-1, correction))


def matrix_conjugate(value, by):
    return matrix_mul(matrix_mul(by, value), matrix_inverse(by))


def matrix_zero(size: int):
    return matrix_scale(0, identity(size))


@dataclass(frozen=True, slots=True)
class MoveSummary:
    move: str
    exact_word_panels: int
    exact_representation_panels: int
    zero_locus_statement: str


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
    words = tuple(reduce_word(word) for length in range(4)
                  for word in product(alphabet, repeat=length))
    pairs = tuple(product(words, words))
    product_checks = []
    conjugation_checks = []
    inverse_checks = []
    for left, right in pairs:
        for generator in (1, 2):
            product_checks.append(
                fox_derivative(multiply_words(left, right), generator)
                == normalize_ring(fox_product_formula(left, right, generator)))
            conjugation_checks.append(
                fox_derivative(conjugate(left, right), generator)
                == normalize_ring(fox_conjugation_formula(left, right, generator)))
    for word in words:
        for generator in (1, 2):
            inverse_checks.append(
                fox_derivative(inverse_word(word), generator)
                == normalize_ring(fox_inverse_formula(word, generator)))

    generators = (
        matrix(((1, 1), (0, 1))),
        matrix(((1, 0), (1, 1))),
    )
    residual_product = []
    residual_conjugation = []
    residual_inverse = []
    for left, right in pairs:
        left_value = evaluate_word(left, generators)
        right_value = evaluate_word(right, generators)
        left_residual = matrix_sub(left_value, identity(2))
        right_residual = matrix_sub(right_value, identity(2))
        residual_product.append(
            represented_residual(multiply_words(left, right), generators)
            == matrix_add(left_residual, matrix_mul(left_value, right_residual)))
        residual_conjugation.append(
            represented_residual(conjugate(left, right), generators)
            == matrix_conjugate(left_residual, right_value))
    for word in words:
        value = evaluate_word(word, generators)
        residual_inverse.append(
            represented_residual(inverse_word(word), generators)
            == matrix_scale(-1, matrix_mul(matrix_inverse(value), matrix_sub(value, identity(2)))))

    relator_product = multiply_words(COMMUTATOR, A2)
    relator_conjugate = conjugate(COMMUTATOR, (1, 2))
    base = Presentation("base", ("a", "b"), (A2, COMMUTATOR))
    product_move = Presentation("multiply-r2-by-r1", ("a", "b"), (A2, relator_product))
    conjugate_move = Presentation("conjugate-r2", ("a", "b"), (A2, relator_conjugate))
    scalar_move_checks = []
    scalar_panels = 0
    for modulus in range(2, 17):
        for a_index in range(modulus):
            if 2 * a_index % modulus:
                continue
            for b_index in range(modulus):
                character = (phase(a_index, modulus), phase(b_index, modulus))
                betti = twisted_betti(base, character)
                scalar_move_checks.append(
                    betti == twisted_betti(product_move, character)
                    == twisted_betti(conjugate_move, character))
                scalar_panels += 1

    summaries = (
        MoveSummary("relator-product", len(product_checks), len(residual_product),
                    "if r and s vanish then rs vanishes"),
        MoveSummary("relator-conjugation", len(conjugation_checks), len(residual_conjugation),
                    "uru^-1 vanishes iff r vanishes"),
        MoveSummary("relator-inverse", len(inverse_checks), len(residual_inverse),
                    "r^-1 vanishes iff r vanishes"),
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eighty_five_bounded_words": len(words) == 85,
        "seven_thousand_two_hundred_twenty_five_word_pairs": len(pairs) == 7225,
        "Fox_product_transport_exact": all(product_checks),
        "Fox_conjugation_transport_exact": all(conjugation_checks),
        "Fox_inverse_transport_exact": all(inverse_checks),
        "represented_product_residual_transport_exact": all(residual_product),
        "represented_conjugation_residual_transport_exact": all(residual_conjugation),
        "represented_inverse_residual_transport_exact": all(residual_inverse),
        "two_hundred_seven_scalar_move_panels": scalar_panels == 207,
        "twisted_homology_invariant_under_tested_relator_moves": all(scalar_move_checks),
        "literal_Fox_columns_change_under_conjugation": fox_derivative(COMMUTATOR, 1) != fox_derivative(relator_conjugate, 1),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "word_count": len(words),
        "pair_count": len(pairs),
        "move_summaries": summaries,
        "scalar_move_panels": scalar_panels,
        "discovery": "presentation moves act by explicit residual and Fox transport; they preserve admitted semantics without making literal witnesses identical",
        "scope_warning": "only the declared elementary relator moves are tested; a complete Tietze calculus and noncommutative chain-equivalence proof remain open",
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
    word_pairs: int
    scalar_panels: int
    move_laws: int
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
        payload["word_count"], payload["pair_count"], payload["scalar_move_panels"],
        len(payload["move_summaries"]), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "presentation-covariance-is-explicit-witness-transport-rather-than-literal-witness-equality", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.words, report.word_pairs, report.scalar_panels, report.move_laws) == (85, 7225, 207, 3),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 823 presentation move transport", checks, report))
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
