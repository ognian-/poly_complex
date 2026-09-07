"""Work 1779: strict information tower of hyperaddition witness fibres."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples

IDENTIFIER = "Coh_poly/work1779-hyperaddition-witness-fibration/v1"
ARCHIVE_PATH = "evidence/hyperaddition-witness-fibration-v1.json"


def packet(field, a, b):
    support = tuple(sorted(field.add(a, b)))
    counts = tuple((z, len(field.witnesses(a, b, z))) for z in support)
    full = tuple((z, field.witnesses(a, b, z)) for z in support)
    all_pairs = tuple((x, y, (x + y) % field.prime, field.class_of(x + y))
                      for x in field.classes[a] for y in field.classes[b])
    return {"inputs": (a, b), "support": support, "counts": counts,
            "witnesses": full, "source_addition_rows": all_pairs}


def payload():
    q7, q13 = examples()[1:]
    q13_square = packet(q13, 1, 1); q13_nonsquare = packet(q13, 2, 2)
    q7_forward = packet(q7, 1, 2); q7_reverse = packet(q7, 2, 1)
    all_rows = tuple(packet(q7, a, b)
                     for a, b in product(range(len(q7.classes)), repeat=2))
    fibre_rows = tuple({
        "inputs": row["inputs"], "output": z, "cardinality": len(witnesses),
        "reduced_H0_rank_discrete": max(0, len(witnesses) - 1),
        "cell_like_discrete": len(witnesses) == 1,
    } for row in all_rows for z, witnesses in row["witnesses"])
    checks = {
        "support_forgets_output_multiplicity": (
            q13_square["support"] == q13_nonsquare["support"]
            and q13_square["counts"] != q13_nonsquare["counts"]),
        "count_profile_forgets_ordered_witnesses": (
            q7_forward["counts"] == q7_reverse["counts"]
            and q7_forward["witnesses"] != q7_reverse["witnesses"]),
        "full_witnesses_reconstruct_source_rows": all(
            sum(len(w) for _, w in row["witnesses"]) == len(row["source_addition_rows"])
            and all((x, y) in dict(row["witnesses"])[z]
                    for x, y, _, z in row["source_addition_rows"])
            for row in all_rows),
        "some_discrete_fibres_not_cell_like": any(
            not row["cell_like_discrete"] for row in fibre_rows),
        "nontrivial_fibres_have_H0_residual": all(
            row["reduced_H0_rank_discrete"] == row["cardinality"] - 1
            for row in fibre_rows if row["cardinality"] > 1),
        "fibre_classification_is_exhaustive": len(fibre_rows) == sum(
            len(row["support"]) for row in all_rows),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "strict_support_to_count_witness": {
            "same_support_pair": (q13_square, q13_nonsquare),
            "same_count_pair": (q7_forward, q7_reverse),
        },
        "F7_pm1_fibre_homology": fibre_rows,
        "information_tower": (
            "output-support", "output-count-profile", "ordered-representative-witnesses",
            "source-addition-rows"),
        "theorem": "full witness fibres partition and reconstruct the source addition graph over each quotient input",
        "topology_scope": "finite discrete witness fibres only",
        "nonclaim": "nontrivial discrete H0 is not a theorem about arbitrary topological quotient fibres",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    information_levels: int; finite_fibres: int; non_cell_like: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    fibres = data["F7_pm1_fibre_homology"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["information_tower"]),
        len(fibres), sum(not row["cell_like_discrete"] for row in fibres),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "hyperaddition-witness-residual-tower-is-strict", ""))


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

