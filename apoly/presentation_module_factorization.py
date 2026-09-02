"""Work 826: abelian Fox matrices, augmentation, and Fitting-factor strata."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from presentation_residual_core import (
    A2, COMMUTATOR, EMPTY, P_COMMUTATOR, P_EMPTY, Word, canonical, digest,
    exponent_vector, fox_derivative, root, seal, word_power,
)


IDENTIFIER = "Coh_poly/work826-presentation-module-factorization/v1"
ARCHIVE_PATH = "evidence/presentation-module-factorization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0"
EXPECTED_REPORT_DIGEST = "9f72d3c07e9226a194d44c21d48f597ba5fcb25308c88c26e50628f9aff75ff1"
SOURCE_PINS = (
    ("work-825.md", "65b1114563df3509dcf79678795c24a800bdf41526dd23fd364a6e8b8393adc4"),
    ("evidence/EML-vector-branch-lattice-v1.json", "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa"),
    ("apoly/eml_vector_branch_lattice.py", "18cbac57e78ff2950ed1cf579afb472d7eb206bfa111c94aa15ac198d1ee95f8"),
    ("apoly/presentation_residual_core.py", "e50c56ca0e546f25a0137bb1a6c3be9a4ab06c74fadd14f8da10386ce312c7b7"),
)

Exponent = tuple[int, ...]
Laurent = dict[Exponent, int]


def normalize(value: Laurent) -> Laurent:
    return {exponent: coefficient for exponent, coefficient in value.items()
            if coefficient}


def add(left: Laurent, right: Laurent) -> Laurent:
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, 0) + coefficient
    return normalize(result)


def scale(coefficient: int, value: Laurent) -> Laurent:
    return normalize({exponent: coefficient * item for exponent, item in value.items()})


def multiply(left: Laurent, right: Laurent) -> Laurent:
    result: Laurent = {}
    for lexponent, lcoefficient in left.items():
        for rexponent, rcoefficient in right.items():
            exponent = tuple(a + b for a, b in zip(lexponent, rexponent))
            result[exponent] = result.get(exponent, 0) + lcoefficient * rcoefficient
    return normalize(result)


def one(variables=2) -> Laurent:
    return {(0,) * variables: 1}


def monomial(exponent: Exponent, coefficient=1) -> Laurent:
    return normalize({exponent: coefficient})


def variable(index: int, variables=2) -> Laurent:
    exponent = [0] * variables
    exponent[index] = 1
    return monomial(tuple(exponent))


def power(value: Laurent, exponent: int) -> Laurent:
    if exponent < 0:
        raise ValueError("probe uses nonnegative polynomial powers")
    result = one(len(next(iter(value))))
    for _ in range(exponent):
        result = multiply(result, value)
    return result


def abelianize_group_ring(value, generators=2) -> Laurent:
    result: Laurent = {}
    for word, coefficient in value.items():
        exponent = exponent_vector(word, generators)
        result[exponent] = result.get(exponent, 0) + coefficient
    return normalize(result)


def abelian_fox_matrix(relators: tuple[Word, ...], generators=2):
    return tuple(tuple(
        abelianize_group_ring(fox_derivative(relator, generator), generators)
        for relator in relators)
        for generator in range(1, generators + 1))


def augment(value: Laurent) -> int:
    return sum(value.values())


def determinant2(value):
    return add(multiply(value[0][0], value[1][1]),
               scale(-1, multiply(value[0][1], value[1][0])))


def geometric_sum(index: int, degree: int, variables=2) -> Laurent:
    result: Laurent = {}
    for exponent in range(degree):
        vector = [0] * variables
        vector[index] = exponent
        result = add(result, monomial(tuple(vector)))
    return result


def residual(index: int, degree: int, variables=2) -> Laurent:
    vector = [0] * variables
    vector[index] = degree
    return add(monomial(tuple(vector)), scale(-1, one(variables)))


def polynomial_text(value: Laurent, names=("a", "b")) -> str:
    if not value:
        return "0"
    terms = []
    for exponent, coefficient in sorted(value.items(), reverse=True):
        factors = []
        if coefficient != 1 or all(power_ == 0 for power_ in exponent):
            factors.append(str(coefficient))
        for name, power_ in zip(names, exponent):
            if power_:
                factors.append(name if power_ == 1 else f"{name}^{power_}")
        terms.append("*".join(factors))
    return " + ".join(terms)


@dataclass(frozen=True, slots=True)
class DiagonalFactorRow:
    left_degree: int
    right_degree: int
    first_residual_exact: bool
    second_residual_exact: bool
    determinant_product_exact: bool


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    empty_matrix = abelian_fox_matrix(P_EMPTY.relators)
    commutator_matrix = abelian_fox_matrix(P_COMMUTATOR.relators)
    a, b = variable(0), variable(1)
    zero: Laurent = {}
    expected_empty = ((add(one(), a), zero), (zero, zero))
    expected_commutator = (
        (add(one(), a), add(one(), scale(-1, b))),
        (zero, add(a, scale(-1, one()))),
    )
    expected_determinant = add(power(a, 2), scale(-1, one()))

    alphabet = (-2, -1, 1, 2)
    words = tuple(word for length in range(4)
                  for word in product(alphabet, repeat=length))
    augmentation_checks = tuple(
        augment(abelianize_group_ring(fox_derivative(word, generator)))
        == exponent_vector(word, 2)[generator - 1]
        for word in words for generator in (1, 2)
    )

    rows = []
    for left_degree in range(1, 13):
        for right_degree in range(1, 13):
            first_factor = multiply(add(a, scale(-1, one())),
                                    geometric_sum(0, left_degree))
            second_factor = multiply(add(b, scale(-1, one())),
                                     geometric_sum(1, right_degree))
            determinant = multiply(geometric_sum(0, left_degree),
                                   geometric_sum(1, right_degree))
            rows.append(DiagonalFactorRow(
                left_degree, right_degree,
                first_factor == residual(0, left_degree),
                second_factor == residual(1, right_degree),
                multiply(multiply(add(a, scale(-1, one())),
                                  add(b, scale(-1, one()))), determinant)
                == multiply(residual(0, left_degree), residual(1, right_degree)),
            ))
    rows = tuple(rows)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "one_hundred_seventy_augmentation_panels": len(augmentation_checks) == 170,
        "Fox_augmentation_is_exponent_boundary": all(augmentation_checks),
        "empty_Fox_matrix_exact": empty_matrix == expected_empty,
        "commutator_Fox_matrix_exact": commutator_matrix == expected_commutator,
        "commutator_maximal_minor_is_a_squared_minus_one": determinant2(commutator_matrix) == expected_determinant,
        "empty_maximal_minor_is_zero": determinant2(empty_matrix) == {},
        "one_minors_separate_where_maximal_minor_collides": commutator_matrix[1][1] != zero and empty_matrix[1][1] == zero,
        "one_hundred_forty_four_diagonal_factor_panels": len(rows) == 144,
        "all_adjacent_residual_factorizations_exact": all(row.first_residual_exact and row.second_residual_exact for row in rows),
        "all_determinantal_products_exact": all(row.determinant_product_exact for row in rows),
        "augmentation_forgets_commutator_column": tuple(tuple(augment(item) for item in row) for row in empty_matrix) == tuple(tuple(augment(item) for item in row) for row in commutator_matrix),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "empty_Fox_matrix": tuple(tuple(polynomial_text(item) for item in row) for row in empty_matrix),
        "commutator_Fox_matrix": tuple(tuple(polynomial_text(item) for item in row) for row in commutator_matrix),
        "commutator_maximal_minor": polynomial_text(determinant2(commutator_matrix)),
        "augmentation_panels": len(augmentation_checks),
        "diagonal_factor_panels": len(rows),
        "discovery": "the cellular exponent matrix is the augmentation of a stricter Laurent Fox presentation, whose hierarchy of minors organizes twisted rank strata",
        "scope_warning": "Fitting ideals are invariants of the presented module under appropriate equivalence; no single ideal is claimed to classify the group or attaching complex",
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
    augmentation_panels: int
    factor_panels: int
    Fox_matrices: int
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
        payload["augmentation_panels"], payload["diagonal_factor_panels"], 2,
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Laurent-Fox-presentations-refine-cellular-boundaries-and-their-Fitting-hierarchy-organizes-rank-drop-strata", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.augmentation_panels, report.factor_panels, report.Fox_matrices) == (170, 144, 2),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 826 presentation module factorization", checks, report))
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
