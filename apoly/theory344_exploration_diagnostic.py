"""Real finite pinned343 graph diagnostic, not a native filling or proof."""
from __future__ import annotations

import json
from time import perf_counter
from theory344_exploration import ROOT, DECK, emit, file_digest, digest, load_deck, timestamp


def graph_operators(probe):
    vertices = {tuple(row["source"]): row["native_index"] for row in probe["vertex_map"]}
    if sorted(vertices.values()) != list(range(81)):
        raise ValueError("actual81-vertex native map required")
    edges = probe["embedded_edge_indices"]
    if len(edges) != 324 or len({row["native_edge_index"] for row in edges}) != 324:
        raise ValueError("actual324 distinct addressed graph edges required")
    directed = [[0] * len(edges) for _ in range(81)]
    erased = [[0] * len(edges) for _ in range(81)]
    changed, adjacency = [], [set() for _ in range(81)]
    for j, row in enumerate(edges):
        source, target = tuple(row["source"]), tuple(row["target"])
        expected = list(source)
        expected[row["direction"]] = (expected[row["direction"]] + 1) % 3
        if tuple(expected) != target:
            raise ValueError("changed coordinate graph incidence")
        a, b = vertices[source], vertices[target]
        sign = 1 if a < b else -1
        if row["orientation"] != sign:
            raise ValueError("changed native embedding orientation")
        directed[a][j], directed[b][j] = -1, 1
        erased[min(a, b)][j], erased[max(a, b)][j] = -1, 1
        adjacency[a].add(b)
        adjacency[b].add(a)
        if sign == -1:
            changed.append(j)
    reached, queue = {0}, [0]
    for vertex in queue:
        for nxt in sorted(adjacency[vertex] - reached):
            reached.add(nxt)
            queue.append(nxt)
    return directed, erased, changed, len(reached)


def diagnostic():
    deck = load_deck()
    source_path = "theory343-cross-evidence.json"
    emit("theory344-exploration-diagnostic-issuance.json", {
        "schema": "Theory344FiniteGraphDiagnosticIssuance-v1",
        "started": timestamp(), "questions_sha256": file_digest(DECK),
        "source": {"path": source_path, "sha256": deck["pins"][source_path]},
        "code_sha256": file_digest("apoly/theory344_exploration_diagnostic.py"),
        "request": "Reconstruct signed directed graph incidence and sign-erased sorted-edge control. Compute each unit-weight L0=D*transpose(D), exact characteristic polynomial and boundary ranks. Compare retained labelled boundary columns, never infer native realization.",
        "scope": "committed81-vertex324-edge graph only; zero2-cells",
        "coefficient": "Z incidence;Q exact rank/spectrum diagnostic",
        "metric": "unit graph edge weights and vertex counting inner product",
        "native_checker_calls": 0, "stub_used": False,
        "automatic_promotions": 0, "future344_visibility": False})
    start = perf_counter()
    from sage.all import ZZ, matrix
    packet = json.loads((ROOT / source_path).read_text())
    probe = packet["modes"]["congruence-embedding"]["probe"]
    d, wrong, changed, connected = graph_operators(probe)
    D, E = matrix(ZZ, d), matrix(ZZ, wrong)
    L, wrong_L = D * D.transpose(), E * E.transpose()
    polynomial = L.charpoly()
    factors = [{"factor": str(factor), "multiplicity": int(power)}
               for factor, power in polynomial.factor()]
    emit("theory344-exploration-diagnostic-results.json", {
        "schema": "Theory344FiniteGraphDiagnosticResults-v1",
        "issuance_sha256": file_digest("theory344-exploration-diagnostic-issuance.json"),
        "vertices": 81, "edges": 324, "connected_vertices": connected,
        "directed_boundary_rank_over_Q": int(D.rank()),
        "graph_cycle_rank_over_Q": 324 - int(D.rank()),
        "laplacian_rank_over_Q": int(L.rank()),
        "characteristic_polynomial_coefficients_constant_first": [int(x) for x in polynomial],
        "characteristic_polynomial_factors": factors,
        "unit_graph_degree_diagonal": [int(L[i, i]) for i in range(81)],
        "signed_incidence_digest": digest(d), "erased_sign_incidence_digest": digest(wrong),
        "full_signed_incidence": d, "full_sign_erased_control_incidence": wrong,
        "laplacian_digest": digest([list(map(int, row)) for row in L.rows()]),
        "sign_erased_same_laplacian": bool(L == wrong_L),
        "changed_labelled_boundary_columns": changed,
        "changed_labelled_boundary_column_count": len(changed),
        "collision_conclusion": "These actual finite graph operators have identical L0 and exact spectrum but differ in labelled directed boundary columns. Spectrum therefore does not certify the signed graph-to-native embedding. The108 seam-sign failure is already a committed343 hostile, not a new344 theorem discovered by this diagnostic.",
        "authority": "exact finite diagnostic computation;not native filling,analytic heat realization or geometric proof",
        "missing_native_inputs": ["actual2-cell producer", "cochain restriction/comparison map", "Abel/tracial realization if that receiver is requested"],
        "reopening": "An exact labelled boundary/action comparison or separately supplied genuine native receiver;observer equality alone is insufficient.",
        "elapsed_seconds": perf_counter() - start,
        "native_checker_calls": 0, "stub_used": False,
        "automatic_promotions": 0, "future344_visibility": False})


if __name__ == "__main__":
    diagnostic()
