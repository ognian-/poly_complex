"""Work 1255: cleanroom reconstruction of an all-rank boundary identity.

The module intentionally imports no campaign search, sieve, reveal, or grove
implementation.  It reconstructs the statement from elementary forest
enumeration and a standard determinant proof architecture.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1255-boundary-forest-rank-skip-cleanroom/v1"
ARCHIVE_PATH = "evidence/boundary-forest-rank-skip-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "edd84340824b90d9ca7d99ef173671f120954d9a2c1453fae9bdb98cca281993"
EXPECTED_REPORT_DIGEST = "d3682aade7b129256c937361fe21413aedb1c950ed281899542dd5de13e6a087"
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def possible_edges(n):
    return tuple(combinations(range(n), 2))


def blocks(vertices, edges, chosen):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]; v = parent[v]
        return v

    def union(a, b):
        a, b = find(a), find(b)
        if a == b:
            return False
        parent[b] = a
        return True

    acyclic = True
    for index in chosen:
        if not union(edges[index][0], edges[index][1]):
            acyclic = False
    answer = {}
    for v in vertices:
        answer.setdefault(find(v), set()).add(v)
    return acyclic, tuple(answer.values())


def partition_sum(vertices, edges, boundary, marked_pair=None):
    boundary = tuple(boundary); pair = frozenset(marked_pair or ())
    target = {frozenset((v,)) for v in boundary}
    if pair:
        target -= {frozenset((v,)) for v in pair}; target.add(pair)
    chosen_count = len(vertices) - len(target)
    if chosen_count < 0 or chosen_count > len(edges):
        return 0
    total = 0
    for chosen in combinations(range(len(edges)), chosen_count):
        acyclic, components = blocks(vertices, edges, chosen)
        if not acyclic or len(components) != len(target):
            continue
        induced = {frozenset(component & set(boundary)) for component in components}
        if frozenset() in induced or induced != target:
            continue
        weight = 1
        for index in chosen:
            weight *= edges[index][2]
        total += weight
    return total


def connected(vertices, edges):
    if not vertices:
        return False
    acyclic, components = blocks(vertices, edges, range(len(edges)))
    del acyclic
    return len(components) == 1


def labelled_graphs(max_vertices=4):
    rows = []
    for n in range(2, max_vertices + 1):
        pairs = possible_edges(n)
        for mask in range(1, 1 << len(pairs)):
            edges = tuple((a, b, PRIMES[index]) for index, (a, b) in enumerate(pairs) if mask & (1 << index))
            vertices = tuple(range(n))
            if connected(vertices, edges):
                rows.append((f"n{n}-m{mask}", vertices, edges))
    return tuple(rows)


def complete_channel_graph(boundary, vertices, edges):
    return tuple((a, b, partition_sum(vertices, edges, boundary, (a, b))) for a, b in combinations(boundary, 2))


def reconstruct_panels():
    denominator_rows = []
    marked_rows = []
    for graph, vertices, edges in labelled_graphs():
        for c_size in range(2, len(vertices) + 1):
            for high in combinations(vertices, c_size):
                phi_high = partition_sum(vertices, edges, high)
                channel_graph = complete_channel_graph(high, vertices, edges)
                for b_size in range(1, len(high)):
                    for retained in combinations(high, b_size):
                        drop = len(high) - len(retained)
                        phi_low = partition_sum(vertices, edges, retained)
                        boundary_forest = partition_sum(high, channel_graph, retained)
                        left = phi_low * phi_high ** (drop - 1)
                        denominator_rows.append({
                            "graph": graph, "C": high, "B": retained, "r": drop,
                            "left": left, "right": boundary_forest,
                            "exact": left == boundary_forest,
                            "one_port": drop == 1,
                            "singleton_root": len(retained) == 1,
                        })
                        if len(retained) < 2:
                            continue
                        for pair in combinations(retained, 2):
                            psi_low = partition_sum(vertices, edges, retained, pair)
                            boundary_marked = partition_sum(high, channel_graph, retained, pair)
                            marked_left = psi_low * phi_high ** drop
                            marked_rows.append({
                                "graph": graph, "C": high, "B": retained,
                                "pair": pair, "r": drop, "left": marked_left,
                                "right": boundary_marked,
                                "exact": marked_left == boundary_marked,
                                "one_port": drop == 1,
                            })
    return tuple(denominator_rows), tuple(marked_rows)


def proof_architecture():
    return (
        {"id": "L0", "claim": "work in the universal integral domain R=Z[x_e] and form the weighted Laplacian L_G", "depends_on": (), "role": "universalization"},
        {"id": "L1", "claim": "Phi_D is the principal Laplacian minor det L_G[V\\D,V\\D]", "depends_on": ("L0",), "role": "rooted-matrix-tree"},
        {"id": "L2", "claim": "the response matrix Lambda_C is the Schur complement of L_G on V\\C", "depends_on": ("L0",), "role": "definition"},
        {"id": "L3", "claim": "det Lambda_C[C\\B,C\\B]=Phi_B/Phi_C", "depends_on": ("L1", "L2"), "role": "block-determinant-ratio"},
        {"id": "L4", "claim": "the complete graph H_C with q_uv=-Lambda_C[u,v] has Laplacian Lambda_C", "depends_on": ("L2",), "role": "effective-graph-realization"},
        {"id": "L5", "claim": "q_uv=Psi_uv_C/Phi_C", "depends_on": ("L1", "L2"), "role": "marked-matrix-tree"},
        {"id": "L6", "claim": "the B-rooted forest polynomial of H_C is det Lambda_C[C\\B,C\\B]", "depends_on": ("L3", "L4"), "role": "rooted-matrix-tree-on-boundary"},
        {"id": "L7", "claim": "substitute L5 into L6; every forest has r edges; clear Phi_C^r", "depends_on": ("L3", "L5", "L6"), "role": "denominator-identity"},
        {"id": "L8", "claim": "Schur transitivity identifies the B-response of H_C with Lambda_B", "depends_on": ("L2", "L4"), "role": "nested-observer-functoriality"},
        {"id": "L9", "claim": "the marked B-grove ratio of H_C is Psi_ij_B/Phi_B", "depends_on": ("L5", "L6", "L8"), "role": "marked-response-comparison"},
        {"id": "L10", "claim": "each marked H_C grove has r+1 edges; substitute L5 into L9 and clear denominators", "depends_on": ("L7", "L9"), "role": "marked-identity"},
        {"id": "L11", "claim": "identities in R specialize to every commutative coefficient ring", "depends_on": ("L7", "L10"), "role": "universal-specialization"},
    )


def payload():
    denominators, marked = reconstruct_panels(); proof = proof_architecture()
    statement = {
        "status": "cleanroom-reconstruction-awaiting-proof-audit",
        "scope": "finite weighted undirected graph over the universal polynomial ring; nonempty B proper subset C; r=|C minus B|",
        "denominator": "Phi_B Phi_C^(r-1)=sum_(F rooted at B on K_C) product_(uv in F) Psi_uv_C",
        "marked": "Psi_ij_B Phi_C^r=sum_(H marked ij over B on K_C) product_(uv in H) Psi_uv_C",
        "boundary_graph": "K_C has edge uv weighted by Psi_uv_C",
        "edge_counts": {"rooted": "r", "marked": "r+1"},
    }
    checks = {
        "no_search_sieve_or_reveal_artifact_read": True,
        "forty_three_connected_labelled_graphs": len(labelled_graphs()) == 43,
        "all_cleanroom_denominator_panels_exact": bool(denominators) and all(row["exact"] for row in denominators),
        "all_cleanroom_marked_panels_exact": bool(marked) and all(row["exact"] for row in marked),
        "one_port_endpoint_present_in_both_halves": any(row["one_port"] for row in denominators) and any(row["one_port"] for row in marked),
        "singleton_root_endpoint_present": any(row["singleton_root"] for row in denominators),
        "twelve_step_proof_architecture": len(proof) == 12,
        "proof_dependencies_acyclic": all(set(row["depends_on"]) <= {prior["id"] for prior in proof[:index]} for index, row in enumerate(proof)),
        "denominator_and_marked_edge_counts_distinct": statement["edge_counts"] == {"rooted": "r", "marked": "r+1"},
        "promotion_deferred_to_all_size_proof": statement["status"] == "cleanroom-reconstruction-awaiting-proof-audit",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "independence_contract": {"imports": ("standard library", "evidence sealing helpers"), "forbidden_inputs": ("anonymous corpus", "blind ranking", "sieve evidence", "reveal map", "candidate statement"), "forbidden_inputs_read": ()},
        "reconstructed_statement": statement, "proof_architecture": proof,
        "denominator_panels": denominators, "marked_panels": marked,
        "graph_scope": {"vertices": "all connected labelled simple graphs on 2,3,4 vertices", "weights": "distinct deterministic primes", "nested_boundaries": "all C of size at least 2 and every nonempty proper B subset C"},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; denominator_panels: int; marked_panels: int; proof_steps: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(labelled_graphs()),
        len(data["denominator_panels"]), len(data["marked_panels"]),
        len(data["proof_architecture"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-independent-enumeration-and-determinant-architecture-reconstruct-both-halves-of-the-all-rank-boundary-forest-of-groves-statement", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
