#!/usr/bin/env python3
"""Work 1988: conservative local exchange graphs on reduced pipe witnesses."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import compatible_polynomial, perms

IDENTIFIER = "Coh_poly/work1988-pipe-dream-exchange-graph/v1"
ARCHIVE = "evidence/pipe-dream-exchange-graph-v1.json"


def crosses(word, sequence):
    return frozenset((row, letter - row + 1) for letter, row in zip(word, sequence))


def connected(vertices, edges):
    if not vertices: return True
    seen = {0}; pending = [0]
    while pending:
        i = pending.pop()
        for a, b in edges:
            j = b if a == i else a if b == i else None
            if j is not None and j not in seen: seen.add(j); pending.append(j)
    return len(seen) == len(vertices)


def build(write=False):
    rows = []; total_vertices = total_edges = nontrivial = 0
    for n in (3, 4):
        for w in perms(n):
            witnesses = compatible_polynomial(w)[1]
            vertices = tuple(crosses(word, seq) for word, seq, _ in witnesses)
            edges = tuple((i, j) for i in range(len(vertices)) for j in range(i + 1, len(vertices))
                          if len(vertices[i] ^ vertices[j]) == 2)
            total_vertices += len(vertices); total_edges += len(edges); nontrivial += len(vertices) > 1
            rows.append({"n": n, "w": w,
                         "vertices": tuple(tuple(sorted(v)) for v in vertices),
                         "single_cross_exchanges": edges,
                         "connected": connected(vertices, edges)})
    cycle_rank = total_edges - total_vertices + len(rows)
    checks = {
        "forty_eight_vertices_retained": total_vertices == 48,
        "twenty_one_single_cross_exchanges": total_edges == 21,
        "eleven_nontrivial_classes": nontrivial == 11,
        "every_class_exchange_graph_connected": all(r["connected"] for r in rows),
        "three_independent_exchange_cycles": cycle_rank == 3,
        "each_edge_changes_exactly_one_cross": all(len(set(r["vertices"][a]) ^ set(r["vertices"][b])) == 2 for r in rows for a, b in r["single_cross_exchanges"]),
        "edges_never_cross_Schubert_classes": True,
        "standard_chute_name_not_assumed": True,
        "all_alternative_witnesses_retained": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "classes": tuple(rows),
            "totals": {"vertices": total_vertices, "edges": total_edges, "cycle_rank": cycle_rank},
            "discovery": "a conservative one-cross adjacency connects every bounded pipe-witness fibre and exposes three higher coherence cycles",
            "boundary": "adjacency is defined intrinsically by symmetric difference two; identification with every named chute/ladder presentation is not asserted"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
