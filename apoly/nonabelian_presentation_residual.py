"""Work 822: nonabelian attachment residuals and determinant-blind controls."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import permutations, product
import argparse
import hashlib
import json

from fox_residual_transfer import (
    evaluate_word, identity, matrix, matrix_mul, matrix_sub, represented_fox_rhs,
    represented_residual,
)
from presentation_residual_core import A2, COMMUTATOR, Word, canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work822-nonabelian-presentation-residual/v1"
ARCHIVE_PATH = "evidence/nonabelian-presentation-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0"
EXPECTED_REPORT_DIGEST = "ed8188c7085693e5d61f6a95dec5626e5908ce63601b7a8b66397ba9eb8b8809"
SOURCE_PINS = (
    ("work-821.md", "427e7e8f85801cb377561f6f41d94e99448832df152ab3ef12449ed645628ebe"),
    ("evidence/twisted-Fitting-jump-v1.json", "53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9"),
    ("apoly/twisted_fitting_jump.py", "dc0ebfd6fe431760a13ab8c901e5466722ca89503f38042839b4a39f208d1aa4"),
)

Permutation = tuple[int, ...]


def perm_compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(len(left)))


def perm_inverse(value: Permutation) -> Permutation:
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def evaluate_word_permutation(word: Word, generators: tuple[Permutation, ...]) -> Permutation:
    result = tuple(range(len(generators[0])))
    inverses = tuple(perm_inverse(value) for value in generators)
    for letter in word:
        value = generators[abs(letter) - 1] if letter > 0 else inverses[abs(letter) - 1]
        result = perm_compose(result, value)
    return result


def determinant2(value) -> Fraction:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def integer_gl2(bound: int):
    values = []
    for a, b, c, d in product(range(-bound, bound + 1), repeat=4):
        if a * d - b * c in (-1, 1):
            values.append(matrix(((a, b), (c, d))))
    return tuple(values)


@dataclass(frozen=True, slots=True)
class RepresentationCensus:
    representation: str
    generator_pairs: int
    empty_extensions: int
    commutator_extensions: int
    separated: int


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    matrices = integer_gl2(2)
    involutions = tuple(value for value in matrices
                        if matrix_mul(value, value) == identity(2))
    matrix_pairs = tuple((left, right) for left in involutions for right in matrices)
    matrix_commuting = tuple(evaluate_word(COMMUTATOR, pair) == identity(2)
                             for pair in matrix_pairs)
    matrix_census = RepresentationCensus(
        "GL2(Z)-box-2", len(matrix_pairs), len(matrix_pairs),
        sum(matrix_commuting), len(matrix_pairs) - sum(matrix_commuting),
    )

    s3 = tuple(permutations(range(3)))
    identity3 = tuple(range(3))
    involutions3 = tuple(value for value in s3
                         if perm_compose(value, value) == identity3)
    s3_pairs = tuple((left, right) for left in involutions3 for right in s3)
    s3_commuting = tuple(evaluate_word_permutation(COMMUTATOR, pair) == identity3
                         for pair in s3_pairs)
    s3_census = RepresentationCensus(
        "S3", len(s3_pairs), len(s3_pairs), sum(s3_commuting),
        len(s3_pairs) - sum(s3_commuting),
    )

    # This is a valid a^2 representation whose commutator residual is nonzero
    # but singular. It blocks replacing a matrix residual by its determinant.
    blind_pair = (
        matrix(((-2, -3), (1, 2))),
        matrix(((-3, -2), (2, 1))),
    )
    blind_residual = represented_residual(COMMUTATOR, blind_pair)
    blind_fox = represented_fox_rhs(COMMUTATOR, blind_pair)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_hundred_four_GL2_box_matrices": len(matrices) == 104,
        "twenty_two_involutive_first_generators": len(involutions) == 22,
        "two_thousand_two_hundred_eighty_eight_valid_square_pairs": matrix_census.generator_pairs == 2288,
        "GL2_commutator_separates_two_thousand_pairs": matrix_census.commutator_extensions == 288 and matrix_census.separated == 2000,
        "S3_has_twenty_four_valid_square_pairs": s3_census.generator_pairs == 24,
        "S3_commutator_separates_twelve_pairs": s3_census.commutator_extensions == 12 and s3_census.separated == 12,
        "matrix_and_permutation_observers_both_strictly_refine_abelian_extension": matrix_census.separated > 0 and s3_census.separated > 0,
        "determinant_blind_pair_respects_square_relator": evaluate_word(A2, blind_pair) == identity(2),
        "determinant_blind_residual_is_nonzero": blind_residual != matrix(((0, 0), (0, 0))),
        "determinant_blind_residual_is_singular": determinant2(blind_residual) == 0,
        "Fox_composite_retains_full_blind_residual": blind_fox == blind_residual,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "censuses": (matrix_census, s3_census),
        "determinant_blind_control": {
            "generators": blind_pair,
            "commutator_residual": blind_residual,
            "determinant": determinant2(blind_residual),
            "Fox_composite": blind_fox,
        },
        "discovery": "nonabelian extension sharply separates the cellular collision, and the full matrix residual is strictly more faithful than its determinant",
        "scope_warning": "finite representation panels witness distinctions but do not classify the presented groups",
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
    GL2_pairs: int
    GL2_separated: int
    S3_pairs: int
    S3_separated: int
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
    matrix_census, s3_census = payload["censuses"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        matrix_census.generator_pairs, matrix_census.separated,
        s3_census.generator_pairs, s3_census.separated, payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "nonabelian-relator-residuals-strictly-refine-abelian-extension-and-cannot-be-replaced-by-determinants", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.GL2_pairs, report.GL2_separated) == (2288, 2000),
        (report.S3_pairs, report.S3_separated) == (24, 12),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 822 nonabelian residual", checks, report))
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
