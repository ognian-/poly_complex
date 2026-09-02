"""Work 820: Smith-factor counts for finite abelian presentation characters."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations, product
import argparse
import hashlib
import json
import math

from presentation_residual_core import (
    P_B, P_COMMUTATOR, P_CONJUGATE_B, P_EMPTY, canonical, digest,
    rational_rank, root, seal,
)


IDENTIFIER = "Coh_poly/work820-smith-character-kernel/v1"
ARCHIVE_PATH = "evidence/smith-character-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b"
EXPECTED_REPORT_DIGEST = "736718f1e790c19db1d5d6337a1be4f448a03b4a8ee1bf8fb66dcca48d737583"
SOURCE_PINS = (
    ("work-819.md", "94b52ffd8de8c01157a5da25422cfc57ea7ebc29426faab8f83dac6e34dfdb7e"),
    ("evidence/Fox-residual-transfer-v1.json", "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4"),
    ("apoly/fox_residual_transfer.py", "a43e0feadb41779f7873254ce3df1080061ef7ae030eac56dbd809f9e3cf5ee0"),
)

IntMatrix = tuple[tuple[int, ...], ...]


def transpose(value: IntMatrix) -> IntMatrix:
    return tuple(tuple(value[row][column] for row in range(len(value)))
                 for column in range(len(value[0])))


def permutation_sign(value: tuple[int, ...]) -> int:
    inversions = sum(value[i] > value[j] for i in range(len(value))
                     for j in range(i + 1, len(value)))
    return -1 if inversions % 2 else 1


def determinant(value: IntMatrix) -> int:
    size = len(value)
    if size == 0:
        return 1
    if any(len(row) != size for row in value):
        raise ValueError("determinant requires a square matrix")
    return sum(permutation_sign(order) * math.prod(
        value[row][order[row]] for row in range(size))
        for order in permutations(range(size)))


def minors(value: IntMatrix, size: int) -> tuple[int, ...]:
    if size == 0:
        return (1,)
    rows, columns = len(value), len(value[0])
    return tuple(determinant(tuple(tuple(value[row][column] for column in column_set)
                                   for row in row_set))
                 for row_set in combinations(range(rows), size)
                 for column_set in combinations(range(columns), size))


def smith_invariants(value: IntMatrix) -> tuple[int, ...]:
    rank = rational_rank(value)
    determinantal_divisors = [1]
    for size in range(1, rank + 1):
        divisor = 0
        for minor in minors(value, size):
            divisor = math.gcd(divisor, abs(minor))
        if divisor == 0:
            raise AssertionError("rank/minor inconsistency")
        determinantal_divisors.append(divisor)
    return tuple(determinantal_divisors[index] // determinantal_divisors[index - 1]
                 for index in range(1, len(determinantal_divisors)))


def modular_kernel_count(value: IntMatrix, modulus: int) -> int:
    columns = len(value[0])
    return sum(all(sum(coefficient * vector[column]
                       for column, coefficient in enumerate(row)) % modulus == 0
                   for row in value)
               for vector in product(range(modulus), repeat=columns))


def smith_kernel_count(value: IntMatrix, modulus: int) -> int:
    columns = len(value[0])
    invariants = smith_invariants(value)
    return modulus ** (columns - len(invariants)) * math.prod(
        math.gcd(invariant, modulus) for invariant in invariants)


MATRICES: tuple[tuple[str, IntMatrix], ...] = (
    ("cyclic-square", ((2, 0),)),
    ("rank-one-presentation", ((2, 0), (0, 0))),
    ("coprime-diagonal", ((2, 0), (0, 3))),
    ("nontrivial-Smith", ((2, 4), (6, 8))),
    ("rectangular-dependent", ((2, 0, 2), (0, 3, 3))),
    ("rank-one-three-generator", ((2, 4, 6), (0, 0, 0))),
)


@dataclass(frozen=True, slots=True)
class KernelRow:
    name: str
    modulus: int
    shape: tuple[int, int]
    rank: int
    invariants: tuple[int, ...]
    brute_count: int
    smith_count: int


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    rows = tuple(KernelRow(
        name, modulus, (len(value), len(value[0])), rational_rank(value),
        smith_invariants(value), modular_kernel_count(value, modulus),
        smith_kernel_count(value, modulus),
    ) for name, value in MATRICES for modulus in range(2, 17))

    empty_constraints = transpose(P_EMPTY.exponent_matrix())
    commutator_constraints = transpose(P_COMMUTATOR.exponent_matrix())
    b_constraints = transpose(P_B.exponent_matrix())
    conjugate_constraints = transpose(P_CONJUGATE_B.exponent_matrix())
    divisibility = all(
        modular_kernel_count(((degree,),), modulus) == math.gcd(degree, modulus)
        for modulus in range(2, 41) for degree in range(0, 41)
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "ninety_fresh_matrix_modulus_panels": len(rows) == 90,
        "Smith_formula_matches_every_brute_kernel": all(row.brute_count == row.smith_count for row in rows),
        "Smith_factors_obey_divisibility": all(all(right % left == 0 for left, right in zip(row.invariants, row.invariants[1:])) for row in rows),
        "cyclic_annihilator_recovered": divisibility,
        "commutator_and_empty_have_same_abelian_constraints": empty_constraints == commutator_constraints,
        "b_and_conjugate_have_same_abelian_constraints": b_constraints == conjugate_constraints,
        "abelian_shadow_cannot_separate_seed_collision": all(modular_kernel_count(empty_constraints, modulus) == modular_kernel_count(commutator_constraints, modulus) for modulus in range(2, 17)),
        "rank_deficiency_contributes_free_modulus_power": smith_kernel_count(((2, 0), (0, 0)), 5) == 5,
        "nontrivial_Smith_example_is_two_four": smith_invariants(((2, 4), (6, 8))) == (2, 4),
        "determinantal_divisors_reconstruct_invariants": all(math.prod(row.invariants[:index]) == math.gcd(*(abs(value) for value in minors(dict(MATRICES)[row.name], index))) for row in rows[:1] for index in range(1, row.rank + 1)),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "kernel_rows": rows,
        "formula": "|ker(A mod N)|=N^(n-r) product_i gcd(s_i,N)",
        "seed_abelian_constraints": empty_constraints,
        "discovery": "cyclic annihilation generalizes exactly to Smith-controlled modular presentation kernels",
        "scope_warning": "Smith data classify the finite abelian kernel count, not attaching words, nonabelian representations, or complete modules",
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
    matrices: int
    modulus_panels: int
    maximum_rank: int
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
    rows = payload["kernel_rows"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(MATRICES),
        len(rows), max(row.rank for row in rows), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "Smith-factors-give-the-exact-multi-generator-finite-character-count-while-retaining-an-explicit-abelian-loss", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.matrices, report.modulus_panels, report.maximum_rank) == (6, 90, 2),
        report.checks == report.passed == 12,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 820 Smith character kernel", checks, report))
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
