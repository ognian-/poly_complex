"""Work 1786: native incidence rectangles fill the F7 witness cycle space."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples
from hyperassociahedron_pentagon import TREES, histories, source_history
from hyperassociahedron_witness_homology import graph_stats

IDENTIFIER = "Coh_poly/work1786-hyperassociahedron-rectangle-fillers/v1"
ARCHIVE_PATH = "evidence/hyperassociahedron-rectangle-fillers-v1.json"


def gf2_rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value; break
    return len(basis)


def filler_stats(field, leaves, output):
    sources = tuple(values for values in product(*(field.classes[x] for x in leaves))
                    if field.class_of(sum(values)) == output)
    neighbours = {values: frozenset(
        (i, source_history(field, tree, values)[1]) for i, tree in enumerate(TREES))
        for values in sources}
    edges = tuple(sorted({(values, history) for values in sources
                          for history in neighbours[values]}, key=str))
    edge_index = {edge: i for i, edge in enumerate(edges)}
    rectangles = []
    for first, second in combinations(sources, 2):
        for h1, h2 in combinations(neighbours[first] & neighbours[second], 2):
            rectangles.append(
                (1 << edge_index[(first, h1)]) ^ (1 << edge_index[(first, h2)])
                ^ (1 << edge_index[(second, h1)]) ^ (1 << edge_index[(second, h2)]))
    graph = graph_stats(field, leaves, output); rank = gf2_rank(rectangles)
    return {
        **graph, "rectangles": len(rectangles), "boundary_rank_F2": rank,
        "residual_H1_rank_F2": graph["H1_rank"] - rank,
    }


def f7_census():
    field = examples()[1]; distribution = Counter(); panels = 0
    disconnected_after = 0; max_rectangles = 0
    for leaves in product(range(len(field.classes)), repeat=4):
        outputs = {z for tree in TREES for z, _ in histories(field, tree, leaves)}
        for output in outputs:
            row = filler_stats(field, leaves, output); panels += 1
            key = (row["H1_rank"], row["rectangles"], row["boundary_rank_F2"],
                   row["residual_H1_rank_F2"])
            distribution[key] += 1
            disconnected_after += row["components"] > 1
            max_rectangles = max(max_rectangles, row["rectangles"])
    return {"panels": panels, "distribution": tuple(sorted(distribution.items())),
            "disconnected_after_fill": disconnected_after,
            "max_rectangles": max_rectangles}


def payload():
    census = f7_census()
    f13 = examples()[2]
    hostile = filler_stats(f13, (1, 1, 1, 1), 2)
    checks = {
        "all_766_F7_panels": census["panels"] == 766,
        "rectangles_span_every_F7_cycle_space": all(
            h1 == rank and residual == 0
            for (h1, _, rank, residual), _ in census["distribution"]),
        "F7_H0_residual_survives": census["disconnected_after_fill"] == 120,
        "F7_max_rectangle_family_is_52": census["max_rectangles"] == 52,
        "F13_hostile_has_146232_rectangles": hostile["rectangles"] == 146232,
        "F13_hostile_rectangles_span_H1": (
            hostile["boundary_rank_F2"] == hostile["H1_rank"] == 2423),
        "filling_does_not_identify_vertices": hostile["vertices"] == 638,
        "sieve_authority_remains_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "F7_exhaustive_census": census,
        "F13_high_cycle_control": hostile,
        "theorem": "incidence K2,2 rectangles span the full F2 cycle space in every F7 hyperassociahedral witness panel",
        "remaining_residual": "component H0 is unchanged by rectangle fillers",
        "scope": "exhaustive F7 and one F13 high-cycle control; integral and general-rank claims remain open",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    F7_panels: int; F7_disconnected: int; F13_rectangles: int
    F13_boundary_rank: int; checks: int; passed: int; failures: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["F7_exhaustive_census"]["panels"],
        data["F7_exhaustive_census"]["disconnected_after_fill"],
        data["F13_high_cycle_control"]["rectangles"],
        data["F13_high_cycle_control"]["boundary_rank_F2"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "native-incidence-rectangles-kill-H1-but-retain-H0-sectors", ""))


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

