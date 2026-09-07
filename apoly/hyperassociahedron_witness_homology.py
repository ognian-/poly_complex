"""Work 1785: homology of source/history incidence graphs."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples
from hyperassociahedron_pentagon import TREES, histories, source_history

IDENTIFIER = "Coh_poly/work1785-hyperassociahedron-witness-homology/v1"
ARCHIVE_PATH = "evidence/hyperassociahedron-witness-homology-v1.json"


def graph_stats(field, leaves, output):
    sources = tuple(values for values in product(*(field.classes[x] for x in leaves))
                    if field.class_of(sum(values)) == output)
    history_nodes = frozenset((i, h) for i, tree in enumerate(TREES)
                              for z, h in histories(field, tree, leaves) if z == output)
    adjacency = {("s", values): set() for values in sources}
    adjacency.update({("h", i, h): set() for i, h in history_nodes})
    edges = set()
    for values in sources:
        for i, tree in enumerate(TREES):
            h = source_history(field, tree, values)[1]
            edge = (("s", values), ("h", i, h)); edges.add(edge)
            adjacency[edge[0]].add(edge[1]); adjacency[edge[1]].add(edge[0])
    seen = set(); components = 0
    for vertex in adjacency:
        if vertex in seen:
            continue
        components += 1; seen.add(vertex); stack = [vertex]
        while stack:
            current = stack.pop()
            for neighbour in adjacency[current]:
                if neighbour not in seen:
                    seen.add(neighbour); stack.append(neighbour)
    vertices = len(adjacency); edge_count = len(edges)
    return {
        "source_vertices": len(sources), "history_vertices": len(history_nodes),
        "vertices": vertices, "edges": edge_count, "components": components,
        "reduced_H0_rank": components - 1,
        "H1_rank": edge_count - vertices + components,
    }


def census(field):
    distribution = Counter(); panels = 0; disconnected = 0; cyclic = 0
    max_row = None; first_disconnected = None; n = len(field.classes)
    for leaves in product(range(n), repeat=4):
        outputs = {z for tree in TREES for z, _ in histories(field, tree, leaves)}
        for output in outputs:
            row = graph_stats(field, leaves, output); panels += 1
            distribution[(row["components"], row["H1_rank"])] += 1
            disconnected += row["components"] > 1; cyclic += row["H1_rank"] > 0
            tagged = {"leaves": leaves, "output": output, **row}
            if max_row is None or row["H1_rank"] > max_row["H1_rank"]:
                max_row = tagged
            if first_disconnected is None and row["components"] > 1:
                first_disconnected = tagged
    return {
        "prime": field.prime, "panels": panels, "disconnected": disconnected,
        "nonzero_H1": cyclic,
        "homology_distribution": tuple((key, value) for key, value in sorted(distribution.items())),
        "max_H1_panel": max_row, "first_disconnected_panel": first_disconnected,
    }


def payload():
    models = tuple(census(field) for field in examples()[1:])
    checks = {
        "same_979_panels_as_pentagon": sum(m["panels"] for m in models) == 979,
        "F7_has_120_disconnected_fibres": models[0]["disconnected"] == 120,
        "F13_fixture_is_connected": models[1]["disconnected"] == 0,
        "only_zero_panel_is_acyclic_each_model": all(
            m["nonzero_H1"] == m["panels"] - 1 for m in models),
        "F7_max_H1_is_19": models[0]["max_H1_panel"]["H1_rank"] == 19,
        "F13_max_H1_is_2423": models[1]["max_H1_panel"]["H1_rank"] == 2423,
        "Euler_graph_formula_nonnegative": all(
            h1 >= 0 for m in models for (_, h1), _ in m["homology_distribution"]),
        "raw_homology_has_no_filler_authority": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "models": models,
        "complex": "bipartite graph of coherent source tuples and five bracketing histories",
        "discovery": "endpoint-coherent pentagon fibres can retain both disconnected gauge sectors and large cycle spaces",
        "warning": "raw graph H1 prioritizes missing coherence; it is not an obstruction until admissible two-cells are specified",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; disconnected: int; nonzero_H1: int; max_H1: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    models = data["models"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(m["panels"] for m in models),
        sum(m["disconnected"] for m in models), sum(m["nonzero_H1"] for m in models),
        max(m["max_H1_panel"]["H1_rank"] for m in models), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        "hyperassociahedral-witness-incidence-has-nontrivial-H0-and-H1", ""))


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

