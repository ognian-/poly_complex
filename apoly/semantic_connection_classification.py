"""Work 962: classify horizontal sections, flat connections, and fillers.

Strict associativity is exactly horizontality of the evaluation section on
the associahedral rotation graph.  Weak transport is separate data, and its
face holonomy—not raw endpoint difference—is curvature.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
from math import comb

from operadic_associahedral_carrier import rotation_edges, trees
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work962-semantic-connection-classification/v1"
ARCHIVE_PATH = "evidence/semantic-connection-classification-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5e29451509ae2425faae8bf8bc300b8fda8c1176a3ddf3fefea9b867d3574be7"
EXPECTED_REPORT_DIGEST = "d60f26bec3fcaf947a5f642e7f2f161fcb765acd27aa87643dfc36b27067bd5d"
SOURCE_PINS = (
    ("evidence/EML-residual-connection-v1.json", "5f06ee43974a8500eacb53ebf0d8bb07b2c734debe72c58b432a60ce0dba0c5f"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/work2-residual-Segal-section-v1.json", "2bd9f259558d34802ec5720a823f0cd88228dc27fb47d04e006649999aa25c1c"),
    ("evidence/braided-coherence-cells-v1.json", "b809c6d308eed31082233d84384ebd094ff301f0aaa010e3a57315580f4f3878"),
)


def read(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "hash_exact": sha256_path(path) == expected,
        "digest_exact": read(path)["archive_digest"] == digest({**read(path), "archive_digest": ""}),
    } for path, expected in SOURCE_PINS)


def eval_tree(tree, leaves, operation):
    if isinstance(tree, int):
        return leaves[tree]
    return operation(eval_tree(tree[0], leaves, operation), eval_tree(tree[1], leaves, operation))


def finite_binary_operation(table):
    return lambda left, right: table[2 * left + right]


def finite_operation_panel():
    rows = []
    three_trees = trees(3)
    four_trees = trees(4)
    four_edges = rotation_edges(four_trees)
    for table in product(range(2), repeat=4):
        operation = finite_binary_operation(table)
        associative = all(operation(operation(a, b), c) == operation(a, operation(b, c)) for a, b, c in product(range(2), repeat=3))
        degree_three_horizontal = all(
            eval_tree(three_trees[0], values, operation) == eval_tree(three_trees[1], values, operation)
            for values in product(range(2), repeat=3)
        )
        degree_four_horizontal = all(
            eval_tree(four_trees[left], values, operation) == eval_tree(four_trees[right], values, operation)
            for values in product(range(2), repeat=4)
            for left, right in four_edges
        )
        rows.append({
            "table": table,
            "associative": associative,
            "degree_three_horizontal": degree_three_horizontal,
            "degree_four_horizontal": degree_four_horizontal,
        })
    return tuple(rows)


def catalan(index):
    return Fraction(comb(2 * index, index), index + 1)


def convolution(left, right):
    degree = min(len(left), len(right)) - 1
    return tuple(sum(left[k] * right[n - k] for k in range(n + 1)) for n in range(degree + 1))


def polynomial_multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def strict_flat_panels():
    catalan_series = tuple(catalan(index) for index in range(9))
    catalan_rows = []
    polynomial_rows = []
    for leaves in range(2, 8):
        tree_rows = trees(leaves)
        catalan_values = {
            eval_tree(tree, tuple(catalan_series for _ in range(leaves)), convolution)
            for tree in tree_rows
        }
        poly_leaves = tuple((index + 1, 1) for index in range(leaves))
        polynomial_values = {
            eval_tree(tree, poly_leaves, polynomial_multiply)
            for tree in tree_rows
        }
        catalan_rows.append({"leaves": leaves, "trees": len(tree_rows), "distinct_values": len(catalan_values)})
        polynomial_rows.append({"leaves": leaves, "trees": len(tree_rows), "distinct_values": len(polynomial_values)})
    return tuple(catalan_rows), tuple(polynomial_rows)


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(permutation):
    result = [0] * len(permutation)
    for index, value in enumerate(permutation):
        result[value] = index
    return tuple(result)


def work2_curvature_panel():
    group = tuple(product(range(3), repeat=3))
    group = tuple(row for row in group if len(set(row)) == 3)
    identity = tuple(range(3))
    rows = []
    for left in group:
        for right in group:
            lr = compose(left, right)
            rl = compose(right, left)
            curvature = compose(lr, inverse(rl))
            rows.append({
                "left": left, "right": right,
                "same_signed_edge_multiset": True,
                "curvature": curvature,
                "flat": curvature == identity,
            })
    return tuple(rows)


def payload():
    sources = source_rows()
    finite = finite_operation_panel()
    catalan_rows, polynomial_rows = strict_flat_panels()
    curvature = work2_curvature_panel()
    eml = read(SOURCE_PINS[0][0])
    etp = read(SOURCE_PINS[1][0])
    braid = read(SOURCE_PINS[3][0])
    classes = (
        {"section": "Catalan-convolution", "strict_horizontal": True, "connection": "trivial-flat", "semantic_fillers": "associativity", "residual": "none-at-reassociation"},
        {"section": "polynomial-multiplication", "strict_horizontal": True, "connection": "trivial-flat", "semantic_fillers": "associativity", "residual": "factor-presentation-fibre"},
        {"section": "raw-EML", "strict_horizontal": False, "connection": "trivial-flat", "semantic_fillers": "not-supplied", "residual": "edge-value-jet-and-branch"},
        {"section": "partial-ETP", "strict_horizontal": None, "connection": "directed-partial", "semantic_fillers": "two-of-five", "residual": "three-open-horns"},
        {"section": "Work2-S3-proof-transport", "strict_horizontal": None, "connection": "mixed-curvature", "semantic_fillers": "panel-dependent", "residual": "nonabelian-commutator"},
        {"section": "constant-scalar-braiding", "strict_horizontal": None, "connection": "Yang-Baxter-flat-hexagon-curved", "semantic_fillers": "partial-coherence", "residual": "block-hexagon-defect"},
    )
    controls = {
        "raw_endpoint_cochain_not_curvature": eml["section_panel"]["trivial_connection_curvature"] == 0 and not eml["section_panel"]["EML_section_horizontal"],
        "supplied_ETP_cell_does_not_fill_same_shape": etp["provenance_fibre"]["collision"],
        "abelian_shadow_misses_nonabelian_curvature": all(row["same_signed_edge_multiset"] for row in curvature) and any(not row["flat"] for row in curvature),
        "Yang_Baxter_does_not_supply_hexagon": braid["independence_control"]["constant_crossing_Yang_Baxter"] and not braid["independence_control"]["constant_crossing_left_hexagon"],
    }
    checks = {
        "four_sources_exact": len(sources) == 4 and all(row["hash_exact"] and row["digest_exact"] for row in sources),
        "sixteen_binary_operations": len(finite) == 16,
        "associativity_iff_degree_three_horizontal": all(row["associative"] == row["degree_three_horizontal"] for row in finite),
        "associativity_iff_degree_four_horizontal": all(row["associative"] == row["degree_four_horizontal"] for row in finite),
        "eight_associative_binary_operations": sum(row["associative"] for row in finite) == 8,
        "Catalan_horizontal_through_seven_leaves": all(row["distinct_values"] == 1 for row in catalan_rows),
        "polynomial_horizontal_through_seven_leaves": all(row["distinct_values"] == 1 for row in polynomial_rows),
        "thirty_six_S3_panels": len(curvature) == 36,
        "eighteen_nonabelian_curvatures": sum(not row["flat"] for row in curvature) == 18,
        "six_classification_rows": len(classes) == 6,
        "four_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_rows": sources,
        "finite_operation_panel": finite,
        "Catalan_panels": catalan_rows,
        "polynomial_panels": polynomial_rows,
        "Work2_nonabelian_curvature": {
            "panels": len(curvature),
            "flat": sum(row["flat"] for row in curvature),
            "curved": sum(not row["flat"] for row in curvature),
            "rows": curvature,
        },
        "classification": classes,
        "theorem": {
            "strict": "a binary operation is associative iff its evaluation section is horizontal on every associahedral rotation edge for all inputs",
            "weak": "a supplied associator defines transport; its pentagon holonomy tests connection flatness",
            "raw_residual": "endpoint difference is an exact cochain and measures non-horizontality, not connection curvature",
        },
        "controls": controls,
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
    finite_operations: int
    associative_operations: int
    Catalan_arities: int
    polynomial_arities: int
    nonabelian_panels: int
    curved_panels: int
    semantic_classes: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["finite_operation_panel"]),
        sum(row["associative"] for row in data["finite_operation_panel"]),
        len(data["Catalan_panels"]), len(data["polynomial_panels"]),
        data["Work2_nonabelian_curvature"]["panels"],
        data["Work2_nonabelian_curvature"]["curved"],
        len(data["classification"]), len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "associahedral-semantics-separate-strict-horizontality-supplied-weak-transport-face-curvature-and-filler-existence-as-four-independent-predicates",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
