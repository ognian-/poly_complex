"""Work 1791: sign hyperfield and its strict coarsening to Krasner K."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)

IDENTIFIER = "Coh_poly/work1791-sign-Krasner-hyperfield-ladder/v1"
ARCHIVE_PATH = "evidence/sign-Krasner-hyperfield-ladder-v1.json"

ZERO, POS, NEG = 0, 1, -1
CARRIER = (ZERO, POS, NEG)


def sadd(a, b):
    if a == ZERO: return frozenset({b})
    if b == ZERO: return frozenset({a})
    if a == b: return frozenset({a})
    return frozenset(CARRIER)


def sadd_sets(A, B):
    return frozenset(z for a in A for b in B for z in sadd(a, b))


def smul(a, b):
    return a * b


def sneg(a):
    return -a


def kmap(a):
    return 0 if a == 0 else 1


def kadd(a, b):
    if a == 0: return frozenset({b})
    if b == 0: return frozenset({a})
    return frozenset({0, 1})


def payload():
    axiom_checks = {
        "identity": all(sadd(0, a) == frozenset({a}) for a in CARRIER),
        "commutative": all(sadd(a, b) == sadd(b, a) for a, b in product(CARRIER, repeat=2)),
        "associative": all(sadd_sets(sadd(a, b), frozenset({c}))
                           == sadd_sets(frozenset({a}), sadd(b, c))
                           for a, b, c in product(CARRIER, repeat=3)),
        "unique_inverse": all([b for b in CARRIER if 0 in sadd(a, b)] == [sneg(a)]
                              for a in CARRIER),
        "reversibility": all((c in sadd(a, b)) == (b in sadd(c, sneg(a)))
                             for a, b, c in product(CARRIER, repeat=3)),
        "multiplication": all(smul(a, smul(b, c)) == smul(smul(a, b), c)
                              for a, b, c in product(CARRIER, repeat=3)),
        "distributive": all(frozenset(smul(a, z) for z in sadd(b, c))
                            == sadd(smul(a, b), smul(a, c))
                            for a, b, c in product(CARRIER, repeat=3)),
    }
    morphism_rows = tuple({
        "inputs": (a, b),
        "image_sum": tuple(sorted({kmap(z) for z in sadd(a, b)})),
        "target_sum": tuple(sorted(kadd(kmap(a), kmap(b)))),
        "colax": {kmap(z) for z in sadd(a, b)} <= kadd(kmap(a), kmap(b)),
        "strong": {kmap(z) for z in sadd(a, b)} == kadd(kmap(a), kmap(b)),
    } for a, b in product(CARRIER, repeat=2))
    real_samples = (-3, -1, 0, 1, 4)
    sign = lambda x: 0 if x == 0 else (1 if x > 0 else -1)
    checks = {
        "seven_sign_hyperfield_axioms": len(axiom_checks) == 7 and all(axiom_checks.values()),
        "real_sign_addition_is_colax": all(
            sign(a + b) in sadd(sign(a), sign(b)) for a, b in product(real_samples, repeat=2)),
        "real_sign_multiplication_exact": all(
            sign(a * b) == smul(sign(a), sign(b)) for a, b in product(real_samples, repeat=2)),
        "sign_to_K_is_colax": all(row["colax"] for row in morphism_rows),
        "sign_to_K_is_not_strong": any(not row["strong"] for row in morphism_rows),
        "same_sign_sum_is_strict_after_forgetting_sign": all(
            not next(row["strong"] for row in morphism_rows if row["inputs"] == pair)
            for pair in ((1, 1), (-1, -1))),
        "opposite_sign_sum_maps_exactly": next(
            row["strong"] for row in morphism_rows if row["inputs"] == (1, -1)),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sign_table": tuple(tuple(tuple(sorted(sadd(a, b))) for b in CARRIER) for a in CARRIER),
        "axiom_checks": axiom_checks, "sign_to_K_rows": morphism_rows,
        "theorem": "R/R_positive is the sign hyperfield by sign cases, and forgetting sign gives a colax non-strong map S->K",
        "information_ladder": ("real-value", "sign", "nonzero-support"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    carrier_size: int; axiom_checks: int; morphism_rows: int; strict_rows: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3, len(data["axiom_checks"]),
        len(data["sign_to_K_rows"]), sum(not r["strong"] for r in data["sign_to_K_rows"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "sign-to-Krasner-is-a-strict-information-losing-hyperfield-map", ""))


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

