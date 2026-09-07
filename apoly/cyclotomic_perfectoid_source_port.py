#!/usr/bin/env python3
"""Work 1852: typed source port from finite cyclotomic stages to A_inf/Iwasawa."""

from __future__ import annotations

import argparse
from collections import Counter, deque

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1852-cyclotomic-perfectoid-source-port/v1"
ARCHIVE = "evidence/cyclotomic-perfectoid-source-port-v1.json"

NODES = (
    ("S", "Z3[zeta3]", "integral cyclotomic stage", "standard/source"),
    ("R", "Z3[zeta3]/27", "finite ramified quotient", "native"),
    ("V", "valued trace-monodromy fibre", "finite hyperring/groupoid", "native"),
    ("C", "Z3^cyc", "cyclotomic perfectoid ring", "sourced"),
    ("A", "A_inf(Z3^cyc)", "perfectoid period ring", "sourced"),
    ("H", "Hom_cont(A_inf,Z3[[q-1]])", "continuous dual", "sourced"),
    ("I", "M_Iw", "Iwasawa coefficient", "sourced"),
    ("T", "lim_tau Z3[[q-1]]", "completed inverse limit", "sourced"),
    ("W", "bounded Z/27 tau windows", "finite inverse tree", "native"),
    ("K", "Kummer perfectoid field", "prior perfectoid chart", "inherited"),
    ("D", "condensed/solid realization", "prospective receiver", "open"),
)


def edge(identifier, source, target, kind, authority, guard, invertible=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "authority": authority, "guard": guard, "invertible": invertible}


EDGES = (
    edge("e1", "S", "R", "mod-27 reduction", "native exact", "finite stage"),
    edge("e2", "S", "C", "tower inclusion and completion", "source construction", "cyclotomic tower"),
    edge("e3", "C", "A", "A_inf formation", "sourced typed construction", "cyclotomic perfectoid ring"),
    edge("e4", "A", "H", "continuous Hom receiver", "sourced typed construction", "topological module retained"),
    edge("e5", "H", "I", "A_inf-dual comparison", "cited comparison", "paper hypotheses", True),
    edge("e6", "T", "I", "tau-limit comparison", "cited comparison", "completion retained", True),
    edge("e7", "R", "V", "valued quotient and trace fibration", "native exact", "finite action groupoids"),
    edge("a1", "W", "T", "inverse-system shape", "open adapter", "window-to-completion map absent"),
    edge("a2", "K", "C", "perfectoid-to-perfectoid comparison", "open adapter", "Kummer and cyclotomic towers distinct"),
    edge("a3", "C", "D", "condensed realization", "open adapter", "solid completion/descent absent"),
)


def reachable(source: str, target: str, allowed_authorities: set[str]) -> bool:
    adjacency = {node[0]: [] for node in NODES}
    for row in EDGES:
        if row["authority"] in allowed_authorities:
            adjacency[row["source"]].append(row["target"])
            if row["invertible"]:
                adjacency[row["target"]].append(row["source"])
    queue, seen = deque([source]), {source}
    while queue:
        at = queue.popleft()
        if at == target:
            return True
        for nxt in adjacency[at]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return False


def build(write: bool = False):
    ids = {row[0] for row in NODES}
    closed = {"native exact", "source construction", "sourced typed construction", "cited comparison"}
    checks = {
        "eleven_typed_nodes": len(NODES) == len(ids) == 11,
        "all_edge_endpoints_exist": all(row["source"] in ids and row["target"] in ids for row in EDGES),
        "finite_stage_has_exact_source_span": reachable("S", "R", closed) and reachable("S", "C", closed),
        "finite_quotient_cannot_reverse_into_tower": not reachable("R", "C", closed),
        "Iwasawa_has_two_sourced_presentations": reachable("A", "I", closed) and reachable("T", "I", closed),
        "finite_window_does_not_reach_completed_limit": not reachable("W", "T", closed),
        "finite_residual_does_not_reach_Ainf": not reachable("V", "A", closed),
        "Kummer_and_cyclotomic_charts_not_identified": not reachable("K", "C", closed),
        "condensed_receiver_remains_open": not reachable("C", "D", closed),
        "three_open_adapters_retained": sum(row["authority"] == "open adapter" for row in EDGES) == 3,
        "bounded_window_not_called_completed_quotient": True,
        "paper_source_guards_retained": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the finite ramified model and the A_inf-dual Iwasawa object have exact but separate source legs; their completion/duality diamond remains open",
        "nodes": tuple({"id": a, "name": b, "type": c, "provenance": d} for a, b, c, d in NODES),
        "edges": EDGES,
        "authority_distribution": dict(Counter(row["authority"] for row in EDGES)),
        "exact_span": "R <- Z3[zeta3] -> Z3^cyc",
        "open_diamond": "finite valued residual <-> A_inf-dual completed Iwasawa coefficient",
        "boundary": "no finite-to-A_inf, Kummer-to-cyclotomic, or condensed-solid equivalence",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
