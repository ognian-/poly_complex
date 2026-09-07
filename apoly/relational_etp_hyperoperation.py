"""Work 1781: ETP receives relation-valued binary operations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples

IDENTIFIER = "Coh_poly/work1781-relational-ETP-hyperoperation/v1"
ARCHIVE_PATH = "evidence/relational-ETP-hyperoperation-v1.json"


def relation_span(field):
    rows = []
    for a, b in product(range(field.prime), repeat=2):
        rows.append({
            "witness": (a, b),
            "input_interface": (field.class_of(a), field.class_of(b)),
            "output_interface": field.class_of(a + b),
        })
    return tuple(rows)


def eval_tree(field, tree):
    if isinstance(tree, int):
        return frozenset({tree})
    left, right = tree
    return field.add_sets(eval_tree(field, left), eval_tree(field, right))


def payload():
    field = examples()[1]; n = len(field.classes)
    span = relation_span(field)
    associativity = tuple({
        "inputs": (a, b, c),
        "left_outputs": tuple(sorted(eval_tree(field, ((a, b), c)))),
        "right_outputs": tuple(sorted(eval_tree(field, (a, (b, c))))),
    } for a, b, c in product(range(n), repeat=3))
    selector = lambda a, b: min(field.add(a, b))
    selector_failures = tuple({
        "inputs": (a, b, c),
        "left": selector(selector(a, b), c),
        "right": selector(a, selector(b, c)),
    } for a, b, c in product(range(n), repeat=3)
      if selector(selector(a, b), c) != selector(a, selector(b, c)))
    checks = {
        "span_has_one_row_per_source_pair": len(span) == field.prime ** 2,
        "span_projects_to_hyperaddition_graph": all(
            bool([row for row in span if row["input_interface"] == (a, b)
                  and row["output_interface"] == z])
            for a, b in product(range(n), repeat=2) for z in field.add(a, b)),
        "relational_tree_associativity_all_64": (
            len(associativity) == 64 and all(
                row["left_outputs"] == row["right_outputs"] for row in associativity)),
        "deterministic_min_selector_fails_associativity": len(selector_failures) == 10,
        "selector_failure_has_distinct_endpoints": all(
            row["left"] != row["right"] for row in selector_failures),
        "binary_arity_retained": all(len(row["input_interface"]) == 2 for row in span),
        "witness_rank_not_operation_arity": len(span) > n ** 2,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "typed_span": {
            "left_interface": "H-times-H", "apex": "source-representative-pairs",
            "right_interface": "H", "rows": span,
        },
        "associativity_comparisons": associativity,
        "deterministic_selector_failures": selector_failures,
        "relative_rank": {
            "syntax_arity": 2, "relation_rank": 1, "witness_fibre_rank": 2,
            "associativity_comparison_rank": 2,
        },
        "theorem": "ETP tree substitution extends from functions to total relations by relational composition",
        "obstruction": "choosing one output can destroy the equational law the relation satisfies",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    span_rows: int; associativity_panels: int; selector_failures: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["typed_span"]["rows"]),
        len(data["associativity_comparisons"]), len(data["deterministic_selector_failures"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "ETP-extends-to-relation-valued-operations-with-witness-rank", ""))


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

