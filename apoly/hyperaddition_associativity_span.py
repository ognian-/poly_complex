"""Work 1783: associativity is a common-refinement span, not a path bijection."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples

IDENTIFIER = "Coh_poly/work1783-hyperaddition-associativity-span/v1"
ARCHIVE_PATH = "evidence/hyperaddition-associativity-span-v1.json"


def panel(field, inputs, output):
    A, B, C = inputs
    left = tuple(sorted(u for u in field.add(A, B) if output in field.add(u, C)))
    right = tuple(sorted(v for v in field.add(B, C) if output in field.add(A, v)))
    triples = tuple((a, b, c) for a in field.classes[A] for b in field.classes[B]
                    for c in field.classes[C] if field.class_of(a + b + c) == output)
    left_image = tuple(sorted({field.class_of(a + b) for a, b, c in triples}))
    right_image = tuple(sorted({field.class_of(b + c) for a, b, c in triples}))
    return {
        "inputs": inputs, "output": output, "left_intermediates": left,
        "right_intermediates": right, "coherent_source_triples": triples,
        "left_projection_image": left_image, "right_projection_image": right_image,
        "left_surjective": left_image == left, "right_surjective": right_image == right,
    }


def all_panels(field):
    rows = []; n = len(field.classes)
    for inputs in product(range(n), repeat=3):
        A, B, C = inputs
        outputs = field.add_sets(field.add(A, B), frozenset({C}))
        rows.extend(panel(field, inputs, z) for z in sorted(outputs))
    return tuple(rows)


def payload():
    fields = examples()[1:]
    models = []
    for field in fields:
        rows = all_panels(field)
        models.append({
            "prime": field.prime, "panels": rows,
            "unequal_path_cardinality_panels": tuple(
                row for row in rows
                if len(row["left_intermediates"]) != len(row["right_intermediates"])),
        })
    checks = {
        "endpoint_associativity_holds": all(
            field.add_sets(field.add(a, b), frozenset({c}))
            == field.add_sets(frozenset({a}), field.add(b, c))
            for field in fields for a, b, c in product(range(len(field.classes)), repeat=3)),
        "coherent_triples_surject_left": all(
            row["left_surjective"] for model in models for row in model["panels"]),
        "coherent_triples_surject_right": all(
            row["right_surjective"] for model in models for row in model["panels"]),
        "F7_has_twelve_cardinality_mismatches": len(models[0]["unequal_path_cardinality_panels"]) == 12,
        "F13_has_four_cardinality_mismatches": len(models[1]["unequal_path_cardinality_panels"]) == 4,
        "no_bijection_when_cardinality_differs": all(
            len(row["left_intermediates"]) != len(row["right_intermediates"])
            for model in models for row in model["unequal_path_cardinality_panels"]),
        "common_refinement_is_nonempty": all(
            row["coherent_source_triples"] for model in models for row in model["panels"]),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "models": tuple(models),
        "theorem": "coherent source triples give a span surjective onto both quotient associativity histories",
        "obstruction": "equal endpoint hyper-sums need not have equicardinal intermediate-history fibres",
        "higher_cell_type": "common-refinement-span-not-path-bijection",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    models: int; panels: int; unequal_path_fibres: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["models"]),
        sum(len(m["panels"]) for m in data["models"]),
        sum(len(m["unequal_path_cardinality_panels"]) for m in data["models"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "hyperassociativity-needs-a-surjective-span-not-a-history-bijection", ""))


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

