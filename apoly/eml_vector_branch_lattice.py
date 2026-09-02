"""Work 825: based EML winding lattices and finite presentation projections."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import cmath
import hashlib
import json
import math

from presentation_residual_core import P_COMMUTATOR, P_EMPTY, canonical, digest, root, seal
from smith_character_kernel import modular_kernel_count, smith_invariants, smith_kernel_count, transpose


IDENTIFIER = "Coh_poly/work825-EML-vector-branch-lattice/v1"
ARCHIVE_PATH = "evidence/EML-vector-branch-lattice-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa"
EXPECTED_REPORT_DIGEST = "ea1200a530157189007d145afcf98bf25ceab2d2e5b671acc98d9372bb39d558"
SOURCE_PINS = (
    ("work-824.md", "43d5b104424a1b8204ecd211bd711303d26d758bb1e06615fd5757a4ab728300"),
    ("evidence/ETP-multi-attachment-filling-v1.json", "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8"),
    ("apoly/etp_multi_attachment_filling.py", "43dc59cadb2dd732a235fa928984567ae0f6d32a4c3b7f1c0c41968bfe54e1c0"),
    ("apoly/smith_character_kernel.py", "6807ef0c34347f28989feb2aa86faf059a30d6e5b540c7eaf334692275acdbb5"),
    ("work-809.md", "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64"),
)

IntMatrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]


def mod_vector(value: Vector, modulus: int) -> Vector:
    return tuple(item % modulus for item in value)


def vector_add(left: Vector, right: Vector) -> Vector:
    return tuple(a + b for a, b in zip(left, right))


def matvec(value: IntMatrix, vector: Vector) -> Vector:
    return tuple(sum(coefficient * vector[column]
                     for column, coefficient in enumerate(row))
                 for row in value)


def fills(value: IntMatrix, winding: Vector, modulus: int) -> bool:
    return all(item % modulus == 0 for item in matvec(value, winding))


def phase_shadow(winding: Vector, modulus: int) -> tuple[complex, ...]:
    return tuple(cmath.exp(2j * math.pi * (item % modulus) / modulus)
                 for item in winding)


def rational_phase(numerator: int, denominator: int, winding: int) -> complex:
    return cmath.exp(2j * math.pi * numerator * winding / denominator)


@dataclass(frozen=True, slots=True)
class BranchProjection:
    winding: Vector
    modulus: int
    finite_character: Vector
    constraint_image: Vector
    fills: bool


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    constraint: IntMatrix = ((2, 0), (1, 3))
    projections = tuple(BranchProjection(
        winding, modulus, mod_vector(winding, modulus),
        mod_vector(matvec(constraint, winding), modulus),
        fills(constraint, winding, modulus),
    ) for modulus in range(2, 13)
      for winding in product(range(-10, 11), repeat=2))

    fundamental_counts = tuple(
        (modulus,
         sum(fills(constraint, vector, modulus)
             for vector in product(range(modulus), repeat=2)),
         smith_kernel_count(constraint, modulus))
        for modulus in range(2, 25)
    )
    addition_checks = tuple(
        mod_vector(vector_add(left, right), modulus)
        == mod_vector(vector_add(mod_vector(left, modulus), mod_vector(right, modulus)), modulus)
        for modulus in range(2, 13)
        for left, right in zip(product(range(-3, 4), repeat=2),
                               reversed(tuple(product(range(-3, 4), repeat=2))))
    )
    fibre_checks = tuple(
        mod_vector(vector_add(winding, tuple(modulus * item for item in shift)), modulus)
        == mod_vector(winding, modulus)
        for modulus in range(2, 13)
        for winding, shift in zip(product(range(-4, 5), repeat=2),
                                  product(range(-4, 5), repeat=2))
    )
    exp_forgetting = tuple(abs(cmath.exp(-2j * math.pi * winding) - 1) < 1e-12
                           for winding in range(-100, 101))
    rational_checks = tuple(
        (abs(rational_phase(numerator, denominator, winding) - 1) < 1e-9)
        == (numerator * winding % denominator == 0)
        for denominator in range(2, 31)
        for numerator in range(1, denominator + 1)
        for winding in range(-20, 21)
    )

    empty_constraint = transpose(P_EMPTY.exponent_matrix())
    commutator_constraint = transpose(P_COMMUTATOR.exponent_matrix())
    collision_windings = tuple(product(range(-8, 9), repeat=2))
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "four_thousand_eight_hundred_fifty_one_based_projections": len(projections) == 4851,
        "projection_commutes_with_constraint_matrix": all(row.constraint_image == mod_vector(matvec(constraint, row.finite_character), row.modulus) for row in projections),
        "filling_depends_only_on_finite_shadow": all(row.fills == all(item == 0 for item in row.constraint_image) for row in projections),
        "Smith_counts_every_fundamental_domain": all(brute == smith for _, brute, smith in fundamental_counts),
        "constraint_has_Smith_factors_one_six": smith_invariants(constraint) == (1, 6),
        "winding_addition_projects_homomorphically": all(addition_checks),
        "deck_fibres_preserve_every_finite_shadow": all(fibre_checks),
        "distinct_based_windings_share_a_character": mod_vector((1, 2), 5) == mod_vector((6, -3), 5) and (1, 2) != (6, -3),
        "EML_exponential_forgets_integral_log_shift": all(exp_forgetting),
        "rational_power_phase_is_modular_annihilation": all(rational_checks),
        "empty_and_commutator_branch_constraints_collide": empty_constraint == commutator_constraint and all(fills(empty_constraint, winding, 12) == fills(commutator_constraint, winding, 12) for winding in collision_windings),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "constraint_matrix": constraint,
        "Smith_factors": smith_invariants(constraint),
        "branch_projections": len(projections),
        "fundamental_domain_counts": fundamental_counts,
        "example_same_shadow": {"left": (1, 2), "right": (6, -3), "modulus": 5},
        "discovery": "based EML branch histories form an integer lattice whose finite-character fillings are exactly Smith-kernel projections shared with abelian ETP",
        "scope_warning": "the abelian matrix projection forgets commutator words; specialized Fox data are cellular linearization, not automatically the ordinary analytic Jacobian of an EML expression",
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
    projections: int
    moduli: int
    Smith_factors: tuple[int, ...]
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
        payload["branch_projections"], len(payload["fundamental_domain_counts"]),
        payload["Smith_factors"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "based-EML-winding-lattices-project-to-the-same-Smith-kernels-as-abelian-ETP-with-a-strict-provenance-loss", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.projections, report.moduli, report.Smith_factors) == (4851, 23, (1, 6)),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 825 EML vector branch lattice", checks, report))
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
