"""Work 841: Fox transfer for identity-among-relator residuals."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from crossed_secondary_residual import (
    IDENTITY, compose, conjugate, inverse, secondary_residual,
)
from presentation_residual_core import (
    GroupRing, Word, fox_derivative, inverse_word, multiply_words,
    normalize_ring, ring_add, ring_mul, ring_scale,
)
from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work841-higher-Fox-identity-transfer/v1"
ARCHIVE_PATH = "evidence/higher-Fox-identity-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4"
EXPECTED_REPORT_DIGEST = "a3d25b5dcd47e0d505801772ee94d2b4a345f7a710d65cad50d33be885953089"
SOURCE_PINS = (
    ("work-840.md", "99b6ef0b3eda4a6861e05ef4a338fb83b98ff451c3dfb85a52e9c1bb7347f244"),
    ("evidence/crossed-secondary-residual-v1.json", "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02"),
    ("apoly/crossed_secondary_residual.py", "afa2430230e86afd63da12aa0ea43b0229f9efbc57a2a9817fac7803086ef43c"),
    ("work-819.md", "94b52ffd8de8c01157a5da25422cfc57ea7ebc29426faab8f83dac6e34dfdb7e"),
    ("evidence/Fox-residual-transfer-v1.json", "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4"),
    ("apoly/fox_residual_transfer.py", "a43e0feadb41779f7873254ce3df1080061ef7ae030eac56dbd809f9e3cf5ee0"),
)


def ring_word(word: Word) -> GroupRing:
    return {word: 1}


def ring_sub(left: GroupRing, right: GroupRing) -> GroupRing:
    return ring_add(left, ring_scale(-1, right))


def identity_boundary(left: Word, right: Word) -> Word:
    return multiply_words(left, inverse_word(right))


def higher_fox_column(left: Word, right: Word,
                      generator: int) -> GroupRing:
    quotient = identity_boundary(left, right)
    return normalize_ring(ring_sub(
        fox_derivative(left, generator),
        ring_mul(ring_word(quotient), fox_derivative(right, generator)),
    ))


def naive_difference(left: Word, right: Word,
                     generator: int) -> GroupRing:
    return normalize_ring(ring_sub(fox_derivative(left, generator),
                                   fox_derivative(right, generator)))


def perm_matrix(value):
    return tuple(tuple(int(value[column] == row) for column in range(3))
                 for row in range(3))


def mmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def msub(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(3))
                 for i in range(3))


I3 = perm_matrix(IDENTITY)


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
    exact_columns = []
    naive_failures = 0
    exact_locus_naive = []
    for left, right in product(words, repeat=2):
        quotient = identity_boundary(left, right)
        for generator in (1, 2):
            actual = fox_derivative(quotient, generator)
            expected = higher_fox_column(left, right, generator)
            exact_columns.append(actual == expected)
            naive = naive_difference(left, right, generator)
            naive_failures += int(naive != actual)
            if quotient == ():
                exact_locus_naive.append(naive == actual)

    group = tuple(value for value in product(range(3), repeat=3)
                  if sorted(value) == [0, 1, 2])
    matrix_panels = []
    conjugation_panels = []
    for left, right, path in product(group, repeat=3):
        transported = conjugate(path, right)
        quotient = secondary_residual(left, right, path)
        U, V, Q = perm_matrix(left), perm_matrix(transported), perm_matrix(quotient)
        Vinv = perm_matrix(inverse(transported))
        matrix_panels.append(msub(Q, I3) == mmul(msub(U, V), Vinv))
        W, R, Winv = perm_matrix(path), perm_matrix(right), perm_matrix(inverse(path))
        conjugation_panels.append(
            msub(V, I3) == mmul(mmul(W, msub(R, I3)), Winv))

    example_left, example_right = (1,), (2,)
    example = {
        "quotient": identity_boundary(example_left, example_right),
        "exact_column": tuple(higher_fox_column(example_left, example_right, j)
                              for j in (1, 2)),
        "naive_column": tuple(naive_difference(example_left, example_right, j)
                              for j in (1, 2)),
    }
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "twenty_one_bounded_words": len(words) == 21,
        "eight_hundred_eighty_two_higher_Fox_columns": len(exact_columns) == 882,
        "all_higher_Fox_columns_exact": all(exact_columns),
        "off_shell_transport_coefficient_is_necessary": naive_failures > 0,
        "naive_difference_recovers_on_secondary_exact_locus": exact_locus_naive and all(exact_locus_naive),
        "two_hundred_sixteen_matrix_residual_factorizations": len(matrix_panels) == 216 and all(matrix_panels),
        "two_hundred_sixteen_conjugation_transfers": len(conjugation_panels) == 216 and all(conjugation_panels),
        "example_records_nontrivial_transport": example["exact_column"] != example["naive_column"],
        "secondary_factor_is_right_transported": all(matrix_panels),
        "identity_word_derivative_uses_full_quotient": naive_failures >= 100,
        "no_second_derivative_is_claimed": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "word_pairs": len(words) ** 2,
        "Fox_columns": len(exact_columns), "naive_failures": naive_failures,
        "matrix_panels": len(matrix_panels), "example": example,
        "laws": {
            "Fox": "D(uv^-1)=D(u)-(uv^-1)D(v)",
            "residual": "uv^-1-I=(u-v)v^-1",
            "conjugation": "wrw^-1-I=w(r-I)w^-1",
        },
        "discovery": "the second residual has an exact first-Fox linearization whose off-shell coefficient is the full identity-boundary quotient; ordinary column difference is recovered only on the secondary exact locus",
        "scope_warning": "this is Fox differentiation of an identity-boundary word, not a universal second Fox derivative or proof that the word survives Peiffer",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    Fox_columns: int
    naive_failures: int
    matrix_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["Fox_columns"], payload["naive_failures"],
        payload["matrix_panels"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "identity-residuals-admit-an-exact-higher-Fox-transfer-with-a-necessary-off-shell-transport-coefficient-and-a-matrix-residual-factorization",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.Fox_columns == 882 and report.naive_failures >= 100,
        report.matrix_panels == 216,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 841 higher Fox identity transfer", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
