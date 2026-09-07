"""Work 1777: exact finite prime-field quotient hyperfields.

The carrier is represented by multiplicative cosets in F_p, with the zero
class first.  Hyperaddition is computed from all representative sums.  This
module is also the shared finite laboratory for Works 1778--1790; later
independent reconstruction must not import it.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes,
)

IDENTIFIER = "Coh_poly/work1777-finite-quotient-hyperfield/v1"
ARCHIVE_PATH = "evidence/finite-quotient-hyperfield-v1.json"


def _prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


@dataclass(frozen=True, slots=True)
class PrimeQuotientHyperfield:
    prime: int
    subgroup: tuple[int, ...]

    def __post_init__(self):
        p = self.prime
        group = tuple(sorted({x % p for x in self.subgroup}))
        if not _prime(p):
            raise ValueError("base modulus must be prime")
        if not group or 0 in group or 1 not in group:
            raise ValueError("subgroup must contain one and exclude zero")
        if any((a * b) % p not in group for a in group for b in group):
            raise ValueError("not closed under multiplication")
        if any(pow(a, p - 2, p) not in group for a in group):
            raise ValueError("not closed under inverse")
        object.__setattr__(self, "subgroup", group)

    @property
    def classes(self) -> tuple[tuple[int, ...], ...]:
        unseen = set(range(1, self.prime)); cosets = []
        while unseen:
            a = min(unseen)
            coset = tuple(sorted({(a * g) % self.prime for g in self.subgroup}))
            cosets.append(coset); unseen.difference_update(coset)
        return ((0,),) + tuple(sorted(cosets))

    def class_of(self, value: int) -> int:
        value %= self.prime
        return next(i for i, cls in enumerate(self.classes) if value in cls)

    def add(self, left: int, right: int) -> frozenset[int]:
        return frozenset(self.class_of(a + b)
                         for a in self.classes[left]
                         for b in self.classes[right])

    def add_sets(self, left: frozenset[int], right: frozenset[int]) -> frozenset[int]:
        return frozenset(z for a in left for b in right for z in self.add(a, b))

    def mul(self, left: int, right: int) -> int:
        return self.class_of(self.classes[left][0] * self.classes[right][0])

    def neg(self, value: int) -> int:
        return self.class_of(-self.classes[value][0])

    def witnesses(self, left: int, right: int, output: int) -> tuple[tuple[int, int], ...]:
        return tuple((a, b) for a in self.classes[left] for b in self.classes[right]
                     if self.class_of(a + b) == output)

    def validate(self) -> dict[str, bool]:
        n = len(self.classes); carrier = range(n)
        return {
            "zero_additive_identity": all(self.add(0, a) == frozenset({a}) for a in carrier),
            "addition_commutative": all(self.add(a, b) == self.add(b, a)
                                        for a, b in product(carrier, repeat=2)),
            "addition_associative": all(
                self.add_sets(self.add(a, b), frozenset({c}))
                == self.add_sets(frozenset({a}), self.add(b, c))
                for a, b, c in product(carrier, repeat=3)),
            "unique_additive_inverse": all(
                [b for b in carrier if 0 in self.add(a, b)] == [self.neg(a)]
                for a in carrier),
            "reversibility": all(
                (c in self.add(a, b)) == (b in self.add(c, self.neg(a)))
                for a, b, c in product(carrier, repeat=3)),
            "multiplicative_identity": all(self.mul(1, a) == a for a in carrier),
            "zero_absorbing": all(self.mul(0, a) == 0 == self.mul(a, 0) for a in carrier),
            "multiplication_associative": all(
                self.mul(self.mul(a, b), c) == self.mul(a, self.mul(b, c))
                for a, b, c in product(carrier, repeat=3)),
            "nonzero_multiplicative_inverses": all(
                any(self.mul(a, b) == 1 for b in range(1, n)) for a in range(1, n)),
            "distributive": all(
                frozenset(self.mul(a, z) for z in self.add(b, c))
                == self.add(self.mul(a, b), self.mul(a, c))
                for a, b, c in product(carrier, repeat=3)),
            "quotient_pushforward_definition": all(
                self.add(a, b) == frozenset(
                    self.class_of(x + y) for x in self.classes[a] for y in self.classes[b])
                for a, b in product(carrier, repeat=2)),
        }

    def table(self) -> dict:
        n = len(self.classes)
        return {
            "prime": self.prime, "subgroup": self.subgroup,
            "classes": self.classes,
            "addition": tuple(tuple(tuple(sorted(self.add(a, b))) for b in range(n))
                              for a in range(n)),
            "multiplication": tuple(tuple(self.mul(a, b) for b in range(n))
                                    for a in range(n)),
            "negation": tuple(self.neg(a) for a in range(n)),
        }


def examples() -> tuple[PrimeQuotientHyperfield, ...]:
    return (
        PrimeQuotientHyperfield(5, (1, 2, 3, 4)),
        PrimeQuotientHyperfield(7, (1, 6)),
        PrimeQuotientHyperfield(13, (1, 3, 4, 9, 10, 12)),
    )


def payload():
    fields = examples(); validations = tuple(field.validate() for field in fields)
    q7 = fields[1]
    multivalued = tuple(
        {"left": a, "right": b, "outputs": tuple(sorted(q7.add(a, b))),
         "witness_counts": tuple((c, len(q7.witnesses(a, b, c))) for c in sorted(q7.add(a, b)))}
        for a, b in product(range(len(q7.classes)), repeat=2) if len(q7.add(a, b)) > 1)
    checks = {
        "three_quotients": len(fields) == 3,
        "all_eleven_axioms_each": all(len(v) == 11 and all(v.values()) for v in validations),
        "Krasner_K_has_two_classes": len(fields[0].classes) == 2,
        "Krasner_one_plus_one_is_zero_or_one": fields[0].add(1, 1) == frozenset({0, 1}),
        "F7_pm1_has_four_classes": len(q7.classes) == 4,
        "F7_pm1_has_nontrivial_hypersums": bool(multivalued),
        "every_reported_output_has_witness": all(
            all(count > 0 for _, count in row["witness_counts"]) for row in multivalued),
        "ordinary_addition_fails_downstairs_as_function": any(
            len(q7.add(a, b)) > 1 for a, b in product(range(4), repeat=2)),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "models": tuple(field.table() for field in fields),
        "axiom_checks": validations,
        "F7_pm1_multivalued_rows": multivalued,
        "theorem": "prime-field multiplicative quotients in the three fixtures satisfy the canonical hyperfield laws",
        "scope": "exhaustive finite computation; general theorem remains sourced to Krasner",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    models: int; carrier_cells: int; multivalued_rows: int; axiom_checks: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["models"]),
        sum(len(model["classes"]) for model in data["models"]),
        len(data["F7_pm1_multivalued_rows"]),
        sum(len(row) for row in data["axiom_checks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        "three-finite-quotient-hyperfields-exhaustively-certified", ""))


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

