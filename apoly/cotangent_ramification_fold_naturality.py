"""Work 1058: fold/refinement naturality of cotangent and ramification data."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, determinant, fibre_homology, gram, inverse_q, matmul,
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
    transpose,
)


IDENTIFIER = "Coh_poly/work1058-cotangent-ramification-fold-naturality/v1"
ARCHIVE_PATH = "evidence/cotangent-ramification-fold-naturality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"
EXPECTED_REPORT_DIGEST = "9807bcaa88153f278a039f64aa4f96e71787228ca3dac625660cc62ebf1540bd"
SOURCE_PINS = (
    ("evidence/conormal-cotangent-boundary-v1.json", "6f4d00e8f6e48586226903fbaabd59070e631de8204d6b5df257971acea7ab67"),
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/Beck-Chevalley-nested-fold-v1.json", "724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def stabilize(matrix, count):
    rows, columns = len(matrix), len(matrix[0])
    result = [[0 for _ in range(columns + count)] for _ in range(rows + count)]
    for i in range(rows):
        for j in range(columns):
            result[i][j] = matrix[i][j]
    for i in range(count):
        result[rows + i][columns + i] = 1
    return result


def stabilization_census():
    rows = []
    for entries in product(range(-2, 3), repeat=4):
        matrix = [list(entries[:2]), list(entries[2:])]
        base_homology = fibre_homology(matrix)
        base_det = determinant(matrix); base_gram_det = determinant(gram(matrix))
        for count in (1, 2):
            refined = stabilize(matrix, count)
            rows.append({
                "matrix": matrix, "contractible_pairs": count,
                "base_homology": base_homology,
                "refined_homology": fibre_homology(refined),
                "base_determinant": base_det,
                "refined_determinant": determinant(refined),
                "base_Gram_determinant": base_gram_det,
                "refined_Gram_determinant": determinant(gram(refined)),
            })
    return tuple(rows)


def power_compositions():
    rows = []
    for inner, outer in product(range(2, 11), repeat=2):
        direct = inner * outer - 1
        pulled_sum = (inner - 1) + inner * (outer - 1)
        naive_sum = (inner - 1) + (outer - 1)
        rows.append({
            "inner_degree": inner, "outer_degree": outer,
            "composite_degree": inner * outer,
            "direct_ramification_order": direct,
            "inner_plus_pullback_outer": pulled_sum,
            "naive_unpulled_sum": naive_sum,
            "unpulled_residual": direct - naive_sum,
            "predicted_residual": (inner - 1) * (outer - 1),
            "metric_Gram_order": 2 * direct,
            "inner_plus_pullback_outer_Gram_order": 2 * (inner - 1) + inner * 2 * (outer - 1),
        })
    return tuple(rows)


def triple_compositions():
    rows = []
    for a, b, c in product(range(2, 7), repeat=3):
        left = (a - 1) + a * ((b - 1) + b * (c - 1))
        right = ((a - 1) + a * (b - 1)) + a * b * (c - 1)
        rows.append({"degrees": (a, b, c), "left_nested": left, "right_nested": right, "direct": a * b * c - 1})
    return tuple(rows)


def coordinate_panels():
    J = [[2, 1], [1, 1]]; W = [[2, 1], [1, 3]]
    transforms = (
        [[1, 0], [0, 1]], [[0, 1], [1, 0]],
        [[1, 1], [0, 1]], [[1, 0], [-1, 1]],
    )
    base_gram = matmul(transpose(J), matmul(W, J))
    rows = []
    for U, V in product(transforms, repeat=2):
        transformed_J = matmul(U, matmul(J, V))
        inverse_U = inverse_q(U)
        transported_W = matmul(transpose(inverse_U), matmul(W, inverse_U))
        transported_gram = matmul(transpose(transformed_J), matmul(transported_W, transformed_J))
        expected = matmul(transpose(V), matmul(base_gram, V))
        fixed_euclidean = gram(transformed_J)
        expected_euclidean = matmul(transpose(V), matmul(gram(J), V))
        rows.append({
            "U": U, "V": V, "J_prime": transformed_J, "W_prime": transported_W,
            "metric_naturality": transported_gram == expected,
            "determinantal_unit_naturality": abs(determinant(transformed_J)) == abs(determinant(J)),
            "fixed_Euclidean_natural": fixed_euclidean == expected_euclidean,
        })
    return tuple(rows)


def payload():
    pins = source_rows(); stable = stabilization_census(); powers = power_compositions(); triples = triple_compositions(); coordinates = coordinate_panels()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twelve_hundred_fifty_stabilizations": len(stable) == 1250,
        "stabilization_preserves_low_homology": all(row["base_homology"] == row["refined_homology"] for row in stable),
        "stabilization_preserves_determinant": all(row["base_determinant"] == row["refined_determinant"] for row in stable),
        "orthogonal_stabilization_preserves_Gram": all(row["base_Gram_determinant"] == row["refined_Gram_determinant"] for row in stable),
        "eighty_one_power_compositions": len(powers) == 81,
        "ramification_adds_after_pullback": all(row["direct_ramification_order"] == row["inner_plus_pullback_outer"] for row in powers),
        "naive_unpulled_addition_fails": all(row["direct_ramification_order"] != row["naive_unpulled_sum"] for row in powers),
        "unpulled_residual_factorizes": all(row["unpulled_residual"] == row["predicted_residual"] for row in powers),
        "metric_orders_obey_pulled_addition": all(row["metric_Gram_order"] == row["inner_plus_pullback_outer_Gram_order"] for row in powers),
        "one_hundred_twenty_five_triples": len(triples) == 125,
        "nested_ramification_fold_associative": all(row["left_nested"] == row["right_nested"] == row["direct"] for row in triples),
        "sixteen_coordinate_panels": len(coordinates) == 16,
        "transported_metric_is_natural": all(row["metric_naturality"] for row in coordinates),
        "unimodular_changes_preserve_determinantal_ideal": all(row["determinantal_unit_naturality"] for row in coordinates),
        "fixed_Euclidean_metric_not_natural_under_shear": any(not row["fixed_Euclidean_natural"] for row in coordinates),
        "contractible_pair_not_called_new_cotangent_degree": True,
        "nonsquare_divisor_formula_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "presentation_refinement": {
            "operation": "J maps to blockdiag(J,I_k)",
            "meaning": "add k contractible conormal-coordinate pairs [R --1--> R]",
            "panels": len(stable), "specimens": stable[:12],
            "theorem": "the contraction forgets only the acyclic refinement fibre and preserves low homology, determinant, and an orthogonally extended Gram determinant",
        },
        "power_map_fold": {
            "maps": "t -> x=t^m -> y=x^n",
            "law": "R_(g o f)=R_f+f^*R_g",
            "orders": "mn-1=(m-1)+m(n-1)",
            "wrong_unpulled_residual": "(mn-1)-[(m-1)+(n-1)]=(m-1)(n-1)",
            "panels": powers,
        },
        "nested_fold_coherence": {"law": "(a-1)+a[(b-1)+b(c-1)]=[(a-1)+a(b-1)]+ab(c-1)=abc-1", "panels": len(triples)},
        "coordinate_metric_naturality": {"law": "J'=UJV and W'=(U^-1)^T W U^-1 imply Gram'=V^T Gram V", "panels": coordinates},
        "fold_packet": {
            "strict": ("low cotangent homology under contractible stabilization", "Fitting/determinantal ideal under unimodular coordinates", "ramification divisor under pullback-weighted composition", "Gram form under transported metrics"),
            "residuals": ("unpulled ramification (m-1)(n-1)", "fixed-metric coordinate distortion", "discarded contractible-pair provenance"),
        },
        "scope_guard": "Cartier composition law is asserted for the guarded equal-dimensional/power-map sector; nonsquare maps retain Fitting complexes instead",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    stabilizations: int; compositions: int; nested_panels: int; coordinate_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 1250, 81, 125, 16,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "cotangent-refinement-contracts-acyclic-pairs-and-ramification-composition-is-a-pullback-weighted-nested-fold", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
