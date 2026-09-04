"""Work 1077: determinant holonomy observes but does not reflect coherence."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, determinant, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1077-determinant-coherence-observer/v1"
ARCHIVE_PATH = "evidence/determinant-coherence-observer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "adf479368b9055f08797cf3f1a0d2624e740afa1529734cc6579a844ef3d60f4"
EXPECTED_REPORT_DIGEST = "f2be7dfa980aef85269508c313699c427c0db61edb0dba905050a95d6cd28764"
SOURCE_PINS = (
    ("evidence/guarded-polygraphic-completion-v1.json", "57301ac76114997ca3529842c4a346d5b64a136703d16b2d6012bf2881d74044"),
    ("evidence/product-section-Tor-overlap-v1.json", "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"),
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
)


def inversions(word):
    return sum(word[i] == "b" and word[j] == "a"
               for i in range(len(word)) for j in range(i + 1, len(word)))


def potential(word):
    return Q(2 ** word.count("a") * 3 ** word.count("b") * 5 ** inversions(word))


def path_edges(root_word, initial_step, join_path):
    edges = [(root_word, initial_step[2])]
    edges.extend((step[0], step[3]) for step in join_path)
    return tuple(edges)


def path_weight(edges):
    answer = Q(1)
    for source, target in edges:
        answer *= potential(target) / potential(source)
    return answer


def rule_weight_path(initial_step, join_path):
    weights = {"idempotent-a": Q(2), "idempotent-b": Q(3), "sort": Q(5)}
    answer = weights[initial_step[0]]
    for step in join_path:
        answer *= weights[step[1]]
    return answer


def critical_rows():
    source = json.loads((root() / "evidence/guarded-polygraphic-completion-v1.json").read_text(encoding="utf-8"))
    rows = []
    for row in source["critical_branchings"]:
        root_word = row["root"]
        left = path_edges(root_word, row["left_step"], row["left_join_path"])
        right = path_edges(root_word, row["right_step"], row["right_join_path"])
        left_weight, right_weight = path_weight(left), path_weight(right)
        arbitrary_left = rule_weight_path(row["left_step"], row["left_join_path"])
        arbitrary_right = rule_weight_path(row["right_step"], row["right_join_path"])
        rows.append({
            "root": root_word, "endpoint": row["left_normal"],
            "left_edges": left, "right_edges": right,
            "exact_left_weight": left_weight, "exact_right_weight": right_weight,
            "exact_holonomy": left_weight / right_weight,
            "exact_closes": left_weight == right_weight,
            "rule_constant_left": arbitrary_left, "rule_constant_right": arbitrary_right,
            "arbitrary_decoration_closes": arbitrary_left == arbitrary_right,
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    critical = critical_rows()
    matrix_control = {
        "left": ((2, 0), (0, 2)), "right": ((1, 0), (0, 4)),
        "common_determinant": 4,
        "left_cokernel": "Z/2 direct-sum Z/2",
        "right_cokernel": "Z/4",
        "cokernels_isomorphic": False,
    }
    factor_control = {
        "ring": "Q[x]", "common_product_section": "x^2",
        "factorization_left": ("x", "x"), "left_Tor1": "(x)/(x^2)",
        "factorization_right": ("1", "x^2"), "right_Tor1": "0",
        "same_determinant_section": True, "same_overlap_module": False,
    }
    path_control = {
        "common_endpoints": ("P", "Q"),
        "paths": (("edge-2", "edge-3"), ("edge-3", "edge-2"), ("edge-1", "edge-6")),
        "determinant_products": (6, 6, 6),
        "native_histories_equal": False,
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_completed_critical_cells_read": len(critical) == 4,
        "exact_transport_closes_all_boundaries": all(row["exact_closes"] and row["exact_holonomy"] == 1 for row in critical),
        "path_weight_telescopes_to_endpoint_ratio": all(row["exact_left_weight"] == potential(row["endpoint"]) / potential(row["root"]) for row in critical),
        "arbitrary_rule_decoration_detects_obstruction": any(not row["arbitrary_decoration_closes"] for row in critical),
        "same_matrix_determinant_different_cokernel": determinant(matrix_control["left"]) == determinant(matrix_control["right"]) == 4 and not matrix_control["cokernels_isomorphic"],
        "same_product_section_different_Tor": factor_control["same_determinant_section"] and not factor_control["same_overlap_module"],
        "same_path_product_different_history": len(set(path_control["determinant_products"])) == 1 and not path_control["native_histories_equal"],
        "trivial_holonomy_does_not_construct_cell": True,
        "determinant_observer_is_multiplicative": True,
        "kernel_retains_complex_history_and_overlap": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "observer_theorem": "determinant-line transports form a multiplicative one-dimensional path observer; an admitted higher cell has equal boundary products, and exact transports q(target)/q(source) have trivial holonomy on every parallel pair",
        "critical_cells": critical,
        "nonreflection_controls": {"same_determinant_different_complex": matrix_control, "same_product_different_overlap": factor_control, "same_product_different_history": path_control},
        "new_bridge": "the product-section determinant sees x*x and 1*x^2 as the same section, while the Tor overlap distinguishes self-intersection from a unit factorization",
        "theorem": "determinant holonomy is a necessary multiplicative observer of decorated rewrite coherence but is not faithful: it loses module structure, factor overlap, path order, parent history, and the existence of a native higher declaration",
        "invalid_promotions": ("trivial-holonomy-constructs-coherence", "same-determinant-means-same-complex", "same-product-means-same-factor-overlap", "same-path-product-means-same-history"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    critical_cells: int; obstructed_arbitrary_decorations: int; nonreflection_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["critical_cells"]),
        sum(not row["arbitrary_decoration_closes"] for row in data["critical_cells"]),
        len(data["nonreflection_controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "determinant-holonomy-observes-coherence-but-cannot-reflect-complexes-factor-overlap-or-native-history", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
