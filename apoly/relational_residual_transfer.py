"""Work 1778: quotient operations descend exactly in Rel."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import PrimeQuotientHyperfield, examples

IDENTIFIER = "Coh_poly/work1778-relational-residual-transfer/v1"
ARCHIVE_PATH = "evidence/relational-residual-transfer-v1.json"


def source_addition_graph(field: PrimeQuotientHyperfield):
    p = field.prime
    return frozenset((a, b, (a + b) % p) for a, b in product(range(p), repeat=2))


def quotient_pushforward_graph(field: PrimeQuotientHyperfield):
    return frozenset((field.class_of(a), field.class_of(b), field.class_of(c))
                     for a, b, c in source_addition_graph(field))


def hyperaddition_graph(field: PrimeQuotientHyperfield):
    n = len(field.classes)
    return frozenset((x, y, z) for x, y in product(range(n), repeat=2)
                     for z in field.add(x, y))


def fibre_packet(field: PrimeQuotientHyperfield, x: int, y: int):
    outputs = tuple(sorted(field.add(x, y)))
    fibres = tuple({
        "output": z,
        "witnesses": field.witnesses(x, y, z),
        "witness_count": len(field.witnesses(x, y, z)),
    } for z in outputs)
    source_pairs = tuple(product(field.classes[x], field.classes[y]))
    return {
        "inputs": (x, y), "outputs": outputs, "fibres": fibres,
        "source_pair_count": len(source_pairs),
        "fibre_partition_count": sum(row["witness_count"] for row in fibres),
    }


def payload():
    fields = examples()
    rows = []
    for field in fields:
        push = quotient_pushforward_graph(field)
        hyper = hyperaddition_graph(field)
        packets = tuple(fibre_packet(field, x, y)
                        for x, y in product(range(len(field.classes)), repeat=2))
        rows.append({
            "prime": field.prime, "subgroup": field.subgroup,
            "source_graph_size": len(source_addition_graph(field)),
            "quotient_graph_size": len(push),
            "pushforward_equals_hyperaddition": push == hyper,
            "all_fibres_partition_source_pairs": all(
                row["source_pair_count"] == row["fibre_partition_count"] for row in packets),
            "functional_downstairs": all(len(row["outputs"]) == 1 for row in packets),
            "packets": packets,
        })
    q7 = rows[1]
    checks = {
        "three_exact_relational_squares": all(r["pushforward_equals_hyperaddition"] for r in rows),
        "all_witness_fibres_partition_source_pairs": all(
            r["all_fibres_partition_source_pairs"] for r in rows),
        "Krasner_K_is_genuinely_relational": not rows[0]["functional_downstairs"],
        "F7_pm1_is_genuinely_relational": not q7["functional_downstairs"],
        "pushforward_reduces_graph_size": all(
            r["quotient_graph_size"] <= r["source_graph_size"] for r in rows),
        "every_relation_output_has_source_witness": all(
            all(all(f["witness_count"] > 0 for f in p["fibres"]) for p in r["packets"])
            for r in rows),
        "relation_is_total": all(
            all(bool(p["outputs"]) for p in r["packets"]) for r in rows),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "models": tuple(rows),
        "theorem": "the quotient hyperaddition graph is exactly the relational direct image of the source addition graph",
        "general_proof": "unfold both relations: membership is existence of source representatives with the declared quotient classes",
        "residual_law": "witness fibres partition every source representative-pair fibre",
        "nonclaim": "relational exactness neither selects representatives nor proves topological shrinkability",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    relational_squares: int; source_triples: int; quotient_triples: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["models"]),
        sum(r["source_graph_size"] for r in data["models"]),
        sum(r["quotient_graph_size"] for r in data["models"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "failed-functional-descent-becomes-exact-relational-descent", ""))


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

