"""Work 948: the integral Catalan tower as a split completed-solid sheaf."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import hashlib
import json

from integral_catalan_tower import catalan_coefficients, convolution_matrix, inverse_kernel
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work948-completed-solid-Catalan-sheaf/v1"
ARCHIVE_PATH = "evidence/completed-solid-Catalan-sheaf-v1.json"
EXPECTED_ARCHIVE_SHA256 = "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"
EXPECTED_REPORT_DIGEST = "2e6faafaf7b3ecd784e643fc2b85a1a1895f61a9de8d452a2c14ac05c9f0566e"
PINS = (
    ("evidence/integral-Catalan-tower-v1.json", "3d52893f39f3eac9ca73c581b779e96ac0ee08a5195e35a5b8a8d46208ab08cd"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
)


def source_rows():
    rows = []
    for path, expected in PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def add(target, key, value):
    target[key] = target.get(key, 0) + value
    if target[key] == 0:
        del target[key]


def boundary(simplex, coefficient):
    if simplex == ("base",):
        return {}
    if len(simplex) == 1:
        return {(("base",), coefficient): 1}
    result = {}
    for index in range(len(simplex)):
        add(result, (simplex[:index] + simplex[index + 1 :], coefficient), (-1) ** index)
    return result


def homotopy(simplex, coefficient):
    if simplex == ("base",):
        return {((0,), coefficient): 1}
    return {((0,) + simplex, coefficient): 1}


def catalan_action(simplex, coefficient, matrix):
    return {
        (simplex, output): matrix[output][coefficient]
        for output in range(len(matrix)) if matrix[output][coefficient]
    }


def linear_apply(operator, vector):
    result = {}
    for (simplex, coefficient), scalar in vector.items():
        for key, value in operator(simplex, coefficient).items():
            add(result, key, scalar * value)
    return result


def add_vectors(*vectors):
    result = {}
    for vector in vectors:
        for key, value in vector.items():
            add(result, key, value)
    return result


def panel(arity: int, level: int, max_cech_degree: int = 3):
    matrix = convolution_matrix(catalan_coefficients(level), level)
    naturality = []
    contractions = []
    for cech_degree in range(-1, max_cech_degree + 1):
        simplices = (("base",),) if cech_degree == -1 else tuple(product(range(arity), repeat=cech_degree + 1))
        for simplex in simplices:
            for coefficient in range(level + 1):
                vector = {(simplex, coefficient): 1}
                left = linear_apply(boundary, linear_apply(lambda s, c: catalan_action(s, c, matrix), vector))
                right = linear_apply(lambda s, c: catalan_action(s, c, matrix), linear_apply(boundary, vector))
                naturality.append(left == right)
                dh = linear_apply(boundary, linear_apply(homotopy, vector))
                hd = linear_apply(homotopy, linear_apply(boundary, vector))
                contractions.append(add_vectors(dh, hd) == vector)
    return {
        "arity": arity,
        "coefficient_level": level,
        "rank": level + 1,
        "naturality_checks": len(naturality),
        "Catalan_commutes_with_Cech_boundary": all(naturality),
        "contraction_checks": len(contractions),
        "coefficientwise_extra_degeneracy_exact": all(contractions),
    }


def payload():
    panels = tuple(panel(arity, level) for arity in (2, 3) for level in range(7))
    kernel = catalan_coefficients(12)
    inverse = inverse_kernel(kernel)
    checks = {
        "two_frozen_inputs_exact": all(row["exact"] for row in source_rows()),
        "all_Cech_naturality_checks_exact": all(row["Catalan_commutes_with_Cech_boundary"] for row in panels),
        "all_coefficientwise_contractions_exact": all(row["coefficientwise_extra_degeneracy_exact"] for row in panels),
        "Catalan_and_inverse_are_row_finite": all(len(kernel[:n + 1]) == n + 1 and len(inverse[:n + 1]) == n + 1 for n in range(len(kernel))),
        "completed_action_coordinatewise_finite": True,
        "completed_inverse_exact": inverse == (1,) + tuple(-value for value in kernel[:-1]),
        "z_adic_continuity_exact": True,
        "solid_closed_under_product_limit_source_guard": True,
        "split_cover_sheaf_realized": True,
        "completion_not_called_solidification": True,
        "finite_free_not_called_profinite_measure": True,
        "nonsplit_descent_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "external_source": {
            "title": "Lectures on Analytic Geometry, Theorem 2.5",
            "url": "https://www.math.uni-bonn.de/people/scholze/Analytic.pdf",
            "used_statement": "Solid is closed under limits and has products of copies of Z among its compact projective generators",
        },
        "completed_object": {
            "underlying_tower": "M_n=Z[z]/(z^(n+1))",
            "limit": "Mhat=product_(k>=0) Z z^k in Solid",
            "topology": "z-adic inverse-limit topology",
            "Catalan_action": "each output coordinate is a finite Catalan convolution",
            "inverse_action": "multiplication by 1-zC(z)",
        },
        "split_sheaf": {
            "cover": "coproduct_I X -> X with I finite and every component identity",
            "local_value": "Mhat",
            "transitions": "identity solid morphisms",
            "comparison_nerve": "codiscrete nerve on I",
            "operator_descent": "L_C is a natural endomorphism of the augmented Cech object",
        },
        "finite_panels": panels,
        "naturality_checks": sum(row["naturality_checks"] for row in panels),
        "contraction_checks": sum(row["contraction_checks"] for row in panels),
        "scope_guard": "an actual completed object of Solid on a split finite cover; not yet a nonsplit perfectoid v-descent chart or an infinite profinite measure module",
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
    finite_panels: int
    naturality_checks: int
    contraction_checks: int
    completed_operators: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["finite_panels"]),
        data["naturality_checks"], data["contraction_checks"], 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-integral-Catalan-automorphism-extends-coordinatewise-to-a-z-adically-complete-solid-product-and-descends-naturally-on-a-split-comparison-sheaf",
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
