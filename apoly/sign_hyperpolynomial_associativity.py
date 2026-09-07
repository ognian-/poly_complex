"""Work 1793: explicit nonassociativity of sign-hyperfield polynomials."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from sign_krasner_hyperfield_ladder import CARRIER, sadd, sadd_sets, smul

IDENTIFIER = "Coh_poly/work1793-sign-hyperpolynomial-associativity/v1"
ARCHIVE_PATH = "evidence/sign-hyperpolynomial-associativity-v1.json"


def trim(coefficients):
    row = list(coefficients)
    while len(row) > 1 and row[-1] == 0:
        row.pop()
    return tuple(row)


def hyper_sum(values):
    result = frozenset({0})
    for value in values:
        result = sadd_sets(result, frozenset({value}))
    return result


def hyper_product(left, right):
    choices = []
    for degree in range(len(left) + len(right) - 1):
        terms = tuple(smul(left[i], right[degree - i]) for i in range(len(left))
                      if 0 <= degree - i < len(right))
        choices.append(tuple(sorted(hyper_sum(terms))))
    return frozenset(trim(row) for row in product(*choices))


def iterated_left(p, q, r):
    return frozenset(answer for middle in hyper_product(p, q)
                     for answer in hyper_product(middle, r))


def iterated_right(p, q, r):
    return frozenset(answer for middle in hyper_product(q, r)
                     for answer in hyper_product(p, middle))


def payload():
    p = (1, 1); q = (1, 1); r = (1, -1)
    left = iterated_left(p, q, r); right = iterated_right(p, q, r)
    left_only = tuple(sorted(left - right)); right_only = tuple(sorted(right - left))
    degree_two_polynomials = tuple(trim(row) for size in range(1, 4)
                                   for row in product(CARRIER, repeat=size) if row[-1] != 0)
    first_counterexample = None
    for a in degree_two_polynomials:
        for b in degree_two_polynomials:
            for c in degree_two_polynomials:
                if iterated_left(a, b, c) != iterated_right(a, b, c):
                    first_counterexample = (a, b, c); break
            if first_counterexample: break
        if first_counterexample: break
    checks = {
        "named_polynomials": (p, q, r) == ((1, 1), (1, 1), (1, -1)),
        "left_parenthesization_has_nine_outputs": len(left) == 9,
        "right_parenthesization_has_five_outputs": len(right) == 5,
        "right_is_strict_subset_of_left": right < left,
        "four_explicit_left_only_outputs": len(left_only) == 4,
        "no_right_only_outputs": not right_only,
        "exhaustive_search_finds_same_first_counterexample": first_counterexample == (p, q, r),
        "ordinary_monic_linear_inputs": all(poly[-1] in (1, -1) for poly in (p, q, r)),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "polynomials_low_to_high": {"p": p, "q": q, "r": r},
        "left_outputs": tuple(sorted(left)), "right_outputs": tuple(sorted(right)),
        "left_only": left_only, "right_only": right_only,
        "theorem": "coefficientwise sign-hyperfield convolution is not associative",
        "scope": "the displayed degree-one counterexample and exhaustive first hit among degree at most two",
        "consequence": "hyperpolynomials require relation/system semantics; they are not an ordinary polynomial-ring coefficient substitution",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    left_outputs: int; right_outputs: int; separating_outputs: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["left_outputs"]),
        len(data["right_outputs"]), len(data["left_only"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        "sign-hyperpolynomial-convolution-is-explicitly-nonassociative", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

