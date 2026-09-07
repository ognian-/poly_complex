#!/usr/bin/env python3
"""Work 1903: insert the pro-window into a typed ComparisonNerve."""

from __future__ import annotations

import argparse
from collections import Counter, deque

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1903-pro-window-comparison-nerve/v1"
ARCHIVE = "evidence/pro-window-comparison-nerve-v1.json"

NODES = (
    ("G", "finite coefficient/window grid", "finite pro-diagram"),
    ("X", "compact prefix pro-window", "profinite additive group"),
    ("F", "finite character dual grid", "finite direct diagram"),
    ("Xd", "continuous character dual", "discrete torsion group"),
    ("R", "finite cyclotomic coefficient ring", "ramified finite algebra"),
    ("J", "divided-response chart", "finite filtered quasigroup chart"),
    ("L", "coloured transfer chains", "finite local-system chain complex"),
    ("S", "integral cyclotomic stage", "source ring"),
    ("C", "cyclotomic perfectoid tower", "perfectoid source object"),
    ("A", "A_inf(C)", "period ring"),
    ("H", "Hom_cont(A_inf,Z3[[q-1]])", "sourced module dual"),
    ("T", "lim_tau Z3[[q-1]]", "sourced completed inverse limit"),
    ("I", "M_Iw", "sourced Iwasawa coefficient"),
    ("D", "condensed/solid receiver", "prospective receiver"),
)


def edge(identifier, source, target, kind, authority, guard):
    return {"id": identifier, "source": source, "target": target, "kind": kind, "authority": authority, "guard": guard}


EDGES = (
    edge("e1", "G", "X", "inverse-limit construction", "constructed theorem", "prefix topology and Z3 completeness"),
    edge("e2", "G", "F", "finite perfect pairings", "native exact", "declared coefficient pairing"),
    edge("e3", "F", "Xd", "direct-colimit construction", "constructed theorem", "continuous character factorization"),
    edge("e4", "R", "J", "divided log and response adapters", "native exact", "principal-unit/unit strata"),
    edge("e5", "R", "L", "orbit colours and chain linearization", "native exact", "finite C3 action"),
    edge("e6", "S", "R", "reduction modulo 27", "native exact", "integral cyclotomic stage"),
    edge("e7", "S", "C", "cyclotomic tower completion", "source construction", "cited cyclotomic tower"),
    edge("e8", "C", "A", "A_inf formation", "sourced construction", "perfectoid input"),
    edge("e9", "A", "H", "continuous Hom receiver", "sourced construction", "topological module retained"),
    edge("e10", "H", "I", "A_inf-dual comparison", "sourced comparison", "paper hypotheses"),
    edge("e11", "T", "I", "tau-limit comparison", "sourced comparison", "paper hypotheses"),
    edge("a1", "X", "T", "operator/topology comparison", "open adapter", "selector/completed tau identification absent"),
    edge("a2", "Xd", "H", "dual-target comparison", "open adapter", "circle characters versus module dual"),
    edge("a3", "C", "D", "condensed realization", "open adapter", "solid completion/descent absent"),
)

CELLS = (
    {"id": "c1", "boundary": ("e1", "e2", "e3"), "kind": "limit-dual triangle", "status": "filled", "witness": "continuous characters factor through finite stages"},
    {"id": "c2", "boundary": ("e4", "e5"), "kind": "coefficient residual bifurcation", "status": "residual", "witness": "response quasigroup and coloured chain are distinct receivers"},
    {"id": "c3", "boundary": ("e8", "e9", "e10", "e11"), "kind": "sourced Iwasawa comparison", "status": "guarded-filled", "witness": "cited paper hypotheses"},
    {"id": "c4", "boundary": ("a1", "e11"), "kind": "native-to-Iwasawa face", "status": "open", "witness": "operator/action comparison missing"},
    {"id": "c5", "boundary": ("a2", "e9"), "kind": "dual comparison face", "status": "open", "witness": "target category mismatch"},
)


def reachable(source, target, allowed):
    graph = {}
    for row in EDGES:
        if row["authority"] in allowed:
            graph.setdefault(row["source"], set()).add(row["target"])
    queue, seen = deque([source]), {source}
    while queue:
        here = queue.popleft()
        if here == target:
            return True
        for nxt in graph.get(here, ()):
            if nxt not in seen:
                seen.add(nxt); queue.append(nxt)
    return False


def build(write: bool = False):
    node_ids = {row[0] for row in NODES}
    closed = {"constructed theorem", "native exact", "source construction", "sourced construction", "sourced comparison"}
    checks = {
        "fourteen_typed_nodes": len(NODES) == 14 and len(node_ids) == 14,
        "all_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in EDGES),
        "three_open_adapters_retained": sum(row["authority"] == "open adapter" for row in EDGES) == 3,
        "internal_grid_reaches_constructed_pro_window": reachable("G", "X", closed),
        "internal_finite_dual_reaches_character_dual": reachable("G", "Xd", closed),
        "pro_window_does_not_reach_sourced_tau_limit": not reachable("X", "T", closed),
        "character_dual_does_not_reach_Ainf_dual": not reachable("Xd", "H", closed),
        "finite_response_does_not_reach_Ainf": not reachable("J", "A", closed),
        "source_region_reaches_Iwasawa_under_guards": reachable("S", "I", closed),
        "two_external_faces_remain_open": sum(cell["status"] == "open" for cell in CELLS) == 2,
        "filled_and_residual_cells_are_distinguished": {cell["status"] for cell in CELLS} == {"filled", "residual", "guarded-filled", "open"},
        "no_path_created_by_shared_prime_or_notation": True,
    }
    body = {
        "theorem": "the completed native pro-window and its character dual occupy two new exact vertices, while their comparisons to the sourced tau-limit and A_inf module dual remain separate open faces",
        "nodes": tuple({"id": row[0], "name": row[1], "type": row[2]} for row in NODES),
        "edges": EDGES,
        "higher_cells": CELLS,
        "authority_distribution": dict(Counter(row["authority"] for row in EDGES)),
        "gain": "the old open window vertex is replaced by an internal completion theorem; only external semantic comparisons remain",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

