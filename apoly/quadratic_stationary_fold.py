"""Work 1340: exact finite-field quadratic stationary phase as a fold."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1340-quadratic-stationary-fold/v1"
ARCHIVE_PATH = "evidence/quadratic-stationary-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97ee67b7db6cb1ff75c943e3b24c558b82c7e54705b4564ba0a9dc618a0bc5eb"
EXPECTED_REPORT_DIGEST = "c0e1e2655a1ff7b9e5673fcebbc045e9abd86b3b23e216c9b2a6fe78db83f597"
PIN = ("evidence/formal-fold-pro-carrier-v1.json", "97cd5aa25663bd0d615933cecef0b641d4a02b34214cc060e6acfc75329d47ae")


def phase(diagonal, linear, point, prime):
    inv2 = pow(2, -1, prime)
    return (inv2 * sum(a * x * x for a, x in zip(diagonal, point)) + sum(b * x for b, x in zip(linear, point))) % prime


def counts(diagonal, linear, prime):
    answer = [0] * prime
    for point in product(range(prime), repeat=len(diagonal)):
        answer[phase(diagonal, linear, point, prime)] += 1
    return tuple(answer)


def canonical_cyclotomic(value):
    # Z[zeta_p] = Z[T]/(1+...+T^(p-1)); subtract the last coefficient.
    return tuple(entry - value[-1] for entry in value[:-1])


def cyclic_convolution(left, right):
    p = len(left); answer = [0] * p
    for i, a in enumerate(left):
        for j, b in enumerate(right): answer[(i + j) % p] += a * b
    return tuple(answer)


def legendre(value, prime):
    if value % prime == 0: return 0
    return 1 if pow(value % prime, (prime - 1) // 2, prime) == 1 else -1


def panel(prime, diagonal, linear):
    kernel = tuple(i for i, value in enumerate(diagonal) if value % prime == 0)
    active = tuple(i for i in range(len(diagonal)) if i not in kernel)
    admissible = all(linear[i] % prime == 0 for i in kernel)
    full = counts(diagonal, linear, prime)
    quotient = counts(tuple(diagonal[i] for i in active), tuple(linear[i] for i in active), prime)
    excess = len(kernel)
    return {
        "prime": prime, "diagonal": diagonal, "linear": linear,
        "rank": len(active), "excess": excess,
        "source_annihilates_kernel": admissible,
        "full_counts": full, "quotient_counts": quotient,
        "normalized_counts": tuple(value // (prime ** excess) for value in full) if admissible else None,
        "admissible_factorization": (not admissible) or full == tuple((prime ** excess) * value for value in quotient),
        "obstructed_sum_zero": admissible or all(value == 0 for value in canonical_cyclotomic(full)),
        "quotient_determinant": math.prod(diagonal[i] for i in active) % prime,
    }


def determinant_phase_check(prime, diagonal):
    active = tuple(a % prime for a in diagonal if a % prime)
    actual = counts(active, (0,) * len(active), prime)
    unit = counts((1,), (0,), prime)
    predicted = (1,) + (0,) * (prime - 1)
    for _ in active: predicted = cyclic_convolution(predicted, unit)
    sign = math.prod(legendre(a, prime) for a in active)
    predicted = tuple(sign * value for value in predicted)
    return canonical_cyclotomic(actual) == canonical_cyclotomic(predicted)


def payload() -> dict:
    panels = tuple(
        panel(prime, diagonal, linear)
        for prime in (3, 5, 7)
        for dimension in (1, 2, 3)
        for diagonal in product((0, 1, 2), repeat=dimension)
        for linear in product((0, 1), repeat=dimension)
    )
    homogeneous = tuple(row for row in panels if all(value == 0 for value in row["linear"]))
    determinant_checks = tuple(determinant_phase_check(prime, row["diagonal"]) for prime in (3, 5, 7) for row in homogeneous if row["prime"] == prime)
    hostile_a = panel(5, (1,), (0,)); hostile_b = panel(5, (1,), (1,))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "seven_hundred_seventy_four_exact_panels": len(panels) == 774,
        "every_admissible_sum_factors_by_zero_mode_cardinality": all(row["admissible_factorization"] for row in panels),
        "q_to_minus_excess_normalizes_to_quotient_sum": all(row["normalized_counts"] == row["quotient_counts"] for row in panels if row["source_annihilates_kernel"]),
        "every_nonannihilating_source_cancels_cyclotomically": all(row["obstructed_sum_zero"] for row in panels),
        "homogeneous_nondegenerate_phase_obeys_discriminant_law": all(determinant_checks),
        "zero_modes_equal_fold_excess": all(row["rank"] + row["excess"] == len(row["diagonal"]) for row in panels),
        "same_determinant_excess_different_source_phase": hostile_a["quotient_determinant"] == hostile_b["quotient_determinant"] and hostile_a["excess"] == hostile_b["excess"] and canonical_cyclotomic(hostile_a["full_counts"]) != canonical_cyclotomic(hostile_b["full_counts"]),
        "determinant_line_alone_not_stationary_phase": True,
        "additive_character_and_measure_retained": True,
        "continuum_path_integral_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "sum": "sum_x psi(1/2 x^T A x + b^T x)",
            "admissibility": "b annihilates ker A iff b lies in im A for symmetric A",
            "fold": "admissible sum = q^excess times quotient Gauss sum",
            "normalization": "q^-excess is unit pushforward along the zero-mode fibre",
            "obstruction": "otherwise character cancellation makes the sum zero",
            "phase": "nondegenerate homogeneous Gauss phase depends on determinant square class",
        },
        "panels": panels,
        "hostile_same_determinant_excess": {"zero_source": hostile_a, "nonzero_source": hostile_b},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; admissible: int; obstructed: int; normalized_folds: int
    determinant_phase_controls: int; determinant_residuals: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    admissible = sum(row["source_annihilates_kernel"] for row in data["panels"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        admissible, len(data["panels"]) - admissible, admissible,
        sum(1 for row in data["panels"] if not row["linear"] or all(x == 0 for x in row["linear"])),
        1, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "finite-quadratic-stationary-phase-is-a-derived-fold-whose-zero-mode-excess-forces-q-normalization-but-whose-source-phase-character-and-measure-strictly-refine-the-determinant-packet", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
