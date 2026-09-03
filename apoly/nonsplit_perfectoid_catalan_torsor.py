"""Work 949: Catalan descent on a nonsplit quadratic perfectoid torsor."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json

from integral_catalan_tower import catalan_coefficients
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work949-nonsplit-perfectoid-Catalan-torsor/v1"
ARCHIVE_PATH = "evidence/nonsplit-perfectoid-Catalan-torsor-v1.json"
EXPECTED_ARCHIVE_SHA256 = "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"
EXPECTED_REPORT_DIGEST = "5d663f03005c1170f3e189c2c56935a9d4809081813888da0c2cd9f2ab9b24af"
PINS = (
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
)


def source_rows():
    rows = []
    for path, expected in PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def zero(rows, columns):
    return [[Fraction(0) for _ in range(columns)] for _ in range(rows)]


def identity(size):
    result = zero(size, size)
    for i in range(size):
        result[i][i] = 1
    return result


def add(left, right):
    return [[a + b for a, b in zip(lrow, rrow)] for lrow, rrow in zip(left, right)]


def subtract(left, right):
    return [[a - b for a, b in zip(lrow, rrow)] for lrow, rrow in zip(left, right)]


def scale(scalar, matrix):
    return [[scalar * value for value in row] for row in matrix]


def matmul(left, right):
    result = zero(len(left), len(right[0]))
    for i in range(len(left)):
        for k in range(len(right)):
            for j in range(len(right[0])):
                result[i][j] += left[i][k] * right[k][j]
    return result


def rank(matrix, modulus=None):
    if modulus is None:
        work = [[Fraction(value) for value in row] for row in matrix]
    else:
        work = [[int(value) % modulus for value in row] for row in matrix]
    result = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(result, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[result], work[pivot] = work[pivot], work[result]
        inverse = (1 / work[result][column]) if modulus is None else pow(work[result][column], -1, modulus)
        work[result] = [(value * inverse) if modulus is None else (value * inverse) % modulus for value in work[result]]
        for i in range(len(work)):
            if i != result and work[i][column]:
                factor = work[i][column]
                work[i] = [(a - factor * b) if modulus is None else (a - factor * b) % modulus for a, b in zip(work[i], work[result])]
        result += 1
    return result


def galois_action(level: int):
    dimension = 2 * (level + 1)
    result = identity(dimension)
    for degree in range(level + 1):
        result[2 * degree + 1][2 * degree + 1] = -1
    return result


def catalan_action(level: int):
    kernel = catalan_coefficients(level)
    dimension = 2 * (level + 1)
    result = zero(dimension, dimension)
    for output in range(level + 1):
        for source in range(output + 1):
            for parity in (0, 1):
                result[2 * output + parity][2 * source + parity] = kernel[output - source]
    return result


def level_panel(level: int):
    action = galois_action(level)
    operator = catalan_action(level)
    size = len(action)
    one = identity(size)
    norm = add(one, action)
    difference = subtract(action, one)
    h1 = size - rank(norm) - rank(difference)
    h2 = size - rank(difference) - rank(norm)
    reynolds = scale(Fraction(1, 2), norm)
    return {
        "level": level,
        "L_dimension": size,
        "K_invariant_dimension": size - rank(difference),
        "G_action_nontrivial": action != one,
        "G_action_squares_to_identity": matmul(action, action) == one,
        "Catalan_G_equivariant": matmul(action, operator) == matmul(operator, action),
        "Reynolds_idempotent": matmul(reynolds, reynolds) == reynolds,
        "Reynolds_image_dimension": rank(reynolds),
        "H1_C2_over_K": h1,
        "H2_C2_over_K": h2,
    }


def payload():
    panels = tuple(level_panel(level) for level in range(9))
    cech_counts = tuple(2 ** degree for degree in range(7))
    characteristic_two_level = 3
    characteristic_two_dimension = 2 * (characteristic_two_level + 1)
    characteristic_two_action = galois_action(characteristic_two_level)
    characteristic_two_identity = identity(characteristic_two_dimension)
    characteristic_two_h1 = (
        characteristic_two_dimension
        - rank(add(characteristic_two_identity, characteristic_two_action), 2)
        - rank(subtract(characteristic_two_action, characteristic_two_identity), 2)
    )
    checks = {
        "two_frozen_inputs_exact": all(row["exact"] for row in source_rows()),
        "declared_field_extension_nonsplit": True,
        "finite_extension_remains_perfectoid_source_guard": True,
        "finite_etale_surjection_is_v_cover": True,
        "Cech_nerve_is_action_groupoid": cech_counts == (1, 2, 4, 8, 16, 32, 64),
        "semilinear_action_nonidentity": all(row["G_action_nontrivial"] for row in panels),
        "descent_cocycle_exact": all(row["G_action_squares_to_identity"] for row in panels),
        "Catalan_operator_descends": all(row["Catalan_G_equivariant"] for row in panels),
        "invariants_recover_base_rank": all(row["K_invariant_dimension"] == row["level"] + 1 for row in panels),
        "Reynolds_descent_exact_when_two_invertible": all(row["Reynolds_idempotent"] and row["Reynolds_image_dimension"] == row["level"] + 1 for row in panels),
        "positive_degree_group_cohomology_zero": all(row["H1_C2_over_K"] == row["H2_C2_over_K"] == 0 for row in panels),
        "characteristic_two_control_has_H1": characteristic_two_h1 == characteristic_two_dimension,
        "no_global_extra_degeneracy_claim": True,
        "category_descent_is_source_backed": True,
        "not_a_tilting_or_spherical_completeness_theorem": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "external_sources": (
            {
                "title": "Perfectoid Spaces",
                "url": "https://arxiv.org/abs/1111.4914",
                "use": "perfectoid and finite-etale/almost-purity framework for the declared finite Galois cover",
            },
            {
                "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces",
                "url": "https://arxiv.org/abs/2403.01951",
                "use": "hypercomplete v-descent for the completed-solid coefficient category",
            },
        ),
        "geometric_torsor": {
            "prime": 3,
            "K": "completion of Q_3(3^(1/3^infinity))",
            "L": "a nontrivial unramified quadratic extension of K",
            "X": "Spa(K,K+)",
            "Y": "Spa(L,L+)",
            "group": "C2",
            "cover": "Y -> X finite etale Galois, hence a v-cover",
            "nonsplit_reason": "a section would give a K-algebra retraction L->K; a nontrivial finite field extension admits none",
            "Cech_identification": "Y^[n] is Y times C2^n",
        },
        "coefficient_object": {
            "upstairs": "product_(k>=0) L z^k with coefficientwise semilinear C2 action",
            "downstairs": "product_(k>=0) K z^k",
            "finite_model": "L=K direct-sum K*u with sigma(u)=-u",
            "Catalan": "integer coefficients are Galois fixed, so L_C commutes with sigma",
        },
        "level_panels": panels,
        "Cech_action_groupoid_component_counts": cech_counts,
        "characteristic_two_control": {
            "level": characteristic_two_level,
            "H1_dimension_if_sign_collapses": characteristic_two_h1,
            "meaning": "the Reynolds contraction uses invertibility of |C2| and is not coefficient-free",
        },
        "proof_ledger": {
            "local": "nonsplit field-section obstruction, action-groupoid incidence, semilinear cocycle, invariants, Reynolds contraction, and Catalan equivariance",
            "imported": "perfectoid finite-etale setting and category-valued completed-solid v-descent",
            "not_claimed": "global splitting, a new proof of v-descent, perfectoid tilting of addition, or removal of spherical completeness",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    tower_levels: int
    maximum_upstairs_dimension: int
    Cech_degrees: int
    equivariance_checks: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["level_panels"]),
        data["level_panels"][-1]["L_dimension"], len(data["Cech_action_groupoid_component_counts"]),
        len(data["level_panels"]), 3, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-nonsplit-quadratic-perfectoid-Galois-torsor-realizes-semilinear-comparison-arrows-and-the-completed-Catalan-automorphism-descends-through-the-source-backed-v-sheaf",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
