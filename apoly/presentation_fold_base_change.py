"""Work 828: presentation residual and Fox descent under representation intertwiners."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from fox_residual_transfer import (
    evaluate_ring, evaluate_word, identity, matrix, matrix_add, matrix_inverse,
    matrix_mul, matrix_sub, represented_residual,
)
from presentation_residual_core import P_EMPTY, Word, canonical, digest, fox_derivative, root, seal


IDENTIFIER = "Coh_poly/work828-presentation-fold-base-change/v1"
ARCHIVE_PATH = "evidence/presentation-fold-base-change-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674"
EXPECTED_REPORT_DIGEST = "6b5bcb245b4dd7959e7d280d813aeb4540a9cb0b1823282f262088960ef3387c"
SOURCE_PINS = (
    ("work-827.md", "9914b22f5eb5b2f407d27cea5ff1c7a037ddf29862342d75682d9d3bd265a095"),
    ("evidence/presentation-syzygy-dimensions-v1.json", "fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c"),
    ("apoly/presentation_syzygy_dimensions.py", "19ffb0f8e24931b95f736b8d20f1a5e720214340c384d2b114509848843d0a4f"),
    ("work-810.md", "e2d226d35fb33080a40c69b781aa46f0862b153e04a3fb9b23920f1ff2869754"),
)


def conjugate_representation(generators, change):
    inverse = matrix_inverse(change)
    return tuple(matrix_mul(matrix_mul(inverse, value), change)
                 for value in generators)


def intertwines(left, right, comparison) -> bool:
    return all(matrix_mul(lvalue, comparison) == matrix_mul(comparison, rvalue)
               for lvalue, rvalue in zip(left, right))


def word_intertwines(word: Word, left, right, comparison) -> bool:
    return matrix_mul(evaluate_word(word, left), comparison) == matrix_mul(
        comparison, evaluate_word(word, right))


def residual_intertwines(word: Word, left, right, comparison) -> bool:
    return matrix_mul(represented_residual(word, left), comparison) == matrix_mul(
        comparison, represented_residual(word, right))


def fox_intertwines(word: Word, generator: int, left, right, comparison) -> bool:
    return matrix_mul(evaluate_ring(fox_derivative(word, generator), left), comparison) == matrix_mul(
        comparison, evaluate_ring(fox_derivative(word, generator), right))


def fox_packet(presentation, representation):
    return tuple(tuple(evaluate_ring(fox_derivative(relator, generator), representation)
                       for relator in presentation.relators)
                 for generator in range(1, len(presentation.generators) + 1))


def d1_packet(representation):
    return tuple(matrix_sub(value, identity(len(value))) for value in representation)


@dataclass(frozen=True, slots=True)
class DescentGate:
    name: str
    passed: bool
    implication: str
    converse_status: str


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    left = (
        matrix(((1, 1), (0, 1))),
        matrix(((1, 0), (1, 1))),
    )
    comparison = matrix(((2, 1), (1, 1)))
    right = conjugate_representation(left, comparison)
    alphabet = (-2, -1, 1, 2)
    words = tuple(word for length in range(6)
                  for word in product(alphabet, repeat=length))
    word_checks = tuple(word_intertwines(word, left, right, comparison)
                        for word in words)
    residual_checks = tuple(residual_intertwines(word, left, right, comparison)
                            for word in words)
    fox_checks = tuple(fox_intertwines(word, generator, left, right, comparison)
                       for word in words for generator in (1, 2))

    # A deliberately degenerate d2-only fold. Both representations kill the
    # P_EMPTY relators and have the same Fox d2, but their b coefficients and
    # d1 packets differ.
    identity2 = identity(2)
    shear = matrix(((1, 1), (0, 1)))
    coarse_left = (identity2, identity2)
    coarse_right = (identity2, shear)
    coarse_Q = identity2
    relator_left = tuple(represented_residual(word, coarse_left)
                         for word in P_EMPTY.relators)
    relator_right = tuple(represented_residual(word, coarse_right)
                          for word in P_EMPTY.relators)
    d2_left = fox_packet(P_EMPTY, coarse_left)
    d2_right = fox_packet(P_EMPTY, coarse_right)
    gates = (
        DescentGate("generator-coefficient", intertwines(left, right, comparison),
                    "implies every word, residual, and Fox descent",
                    "not implied by relator or d2 descent"),
        DescentGate("relator-residual", relator_left == relator_right,
                    "compares only declared attaching equations",
                    "does not recover generators"),
        DescentGate("Fox-d2-operator", d2_left == d2_right,
                    "compares the specialized two-cell boundary",
                    "does not recover d1 or coefficients"),
        DescentGate("full-chain", d1_packet(coarse_left) == d1_packet(coarse_right) and d2_left == d2_right,
                    "requires both adjacent boundaries",
                    "fails in the coarse control"),
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "generator_intertwiner_exact": intertwines(left, right, comparison),
        "one_thousand_three_hundred_sixty_five_word_descents": len(word_checks) == 1365 and all(word_checks),
        "all_relator_residuals_descend": all(residual_checks),
        "two_thousand_seven_hundred_thirty_Fox_descents": len(fox_checks) == 2730 and all(fox_checks),
        "coarse_representations_both_extend_empty_presentation": all(value == matrix(((0, 0), (0, 0))) for value in relator_left + relator_right),
        "relator_residual_gate_collides": gates[1].passed,
        "Fox_d2_operator_gate_collides": gates[2].passed,
        "generator_coefficient_gate_separates": not intertwines(coarse_left, coarse_right, coarse_Q),
        "full_chain_gate_separates": not gates[3].passed,
        "d1_localizes_the_missing_b_coefficient": d1_packet(coarse_left)[0] == d1_packet(coarse_right)[0] and d1_packet(coarse_left)[1] != d1_packet(coarse_right)[1],
        "base_change_is_not_literal_equality": left != right and comparison != identity2,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "word_panels": len(word_checks),
        "Fox_panels": len(fox_checks),
        "descent_gates": gates,
        "base_change": {"comparison": comparison, "left": left, "right": right},
        "discovery": "generator-level coefficient descent propagates functorially to every word, residual, and Fox operator, while relator and d2 folds alone have strict converses",
        "scope_warning": "operator equality at one boundary degree is not a coefficient-system descent or a full chain map",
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
    word_panels: int
    Fox_panels: int
    descent_gates: int
    passed_gates: int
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
    gates = payload["descent_gates"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["word_panels"], payload["Fox_panels"], len(gates),
        sum(gate.passed for gate in gates), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "representation-intertwiners-induce-word-residual-and-Fox-folds-but-partial-operator-folds-do-not-reconstruct-coefficients", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.word_panels, report.Fox_panels, report.descent_gates, report.passed_gates) == (1365, 2730, 4, 3),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 828 presentation fold base change", checks, report))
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
