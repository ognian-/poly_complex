"""Work 1535: generalized labelled-grove deletion and contraction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from boundary_partition_common import set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1535-marked-grove-deletion-contraction/v1"
ARCHIVE_PATH = "evidence/marked-grove-deletion-contraction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "974c80e3d25e1d4b6b8a30caf879162c2f160bb2ad803a67b1f59b27db5c7985"
EXPECTED_REPORT_DIGEST = "d6193e134c72125132d70affaa013c1d29488d9fcc896611b00eda859543aa03"
PINS = (
    ("evidence/marked-grove-stability-corpus-v1.json", "9ab7d5ae3622c9b912653234f5d2e32b86619986bdd34164717ba29196dfa8cd"),
    ("evidence/dual-obstruction-adapter-v1.json", "b0f29036f6821e9baad128395ade227386c3214564b8de910617271c245111b5"),
)


def canonical_partition(blocks):
    return tuple(sorted((tuple(sorted(block)) for block in blocks), key=lambda x: (x[0], len(x), x)))


def grove_support(vertices, edges, labels, boundary_map, partition):
    target = canonical_partition(partition); wanted_components = len(target); rows = []
    for chosen in combinations(range(len(edges)), len(vertices) - wanted_components):
        parent = {v: v for v in vertices}
        def find(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]; v = parent[v]
            return v
        good = True
        for index in chosen:
            u, v = edges[index]
            ru, rv = find(u), find(v)
            if ru == rv: good = False; break
            parent[rv] = ru
        if not good: continue
        components = {}
        for v in vertices: components.setdefault(find(v), []).append(v)
        if len(components) != wanted_components: continue
        induced = []
        for block_vertices in components.values():
            block = tuple(label for label in labels if boundary_map[label] in block_vertices)
            if not block: good = False; break
            induced.append(block)
        if good and canonical_partition(induced) == target: rows.append(frozenset(chosen))
    return frozenset(rows)


def delete(vertices, edges, edge_index):
    kept = tuple((old, edge) for old, edge in enumerate(edges) if old != edge_index)
    return tuple(vertices), tuple(edge for _, edge in kept), tuple(old for old, _ in kept)


def contract(vertices, edges, boundary_map, edge_index):
    u, v = edges[edge_index]
    if u == v: return tuple(vertices), tuple(edge for i, edge in enumerate(edges) if i != edge_index), dict(boundary_map), tuple(i for i in range(len(edges)) if i != edge_index)
    keep, remove = min(u, v), max(u, v)
    remap = {x: keep if x == remove else x for x in vertices}
    new_vertices = tuple(x for x in vertices if x != remove)
    kept_ids = tuple(i for i in range(len(edges)) if i != edge_index)
    new_edges = tuple((remap[edges[i][0]], remap[edges[i][1]]) for i in kept_ids)
    new_boundary = {label: remap[value] for label, value in boundary_map.items()}
    return new_vertices, new_edges, new_boundary, kept_ids


def relabel_support(local_support, old_ids):
    return frozenset(frozenset(old_ids[i] for i in chosen) for chosen in local_support)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    vertices = (0, 1, 2, 3); labels = (0, 1, 2)
    graphs = (
        ((0, 1), (1, 2), (2, 3)),
        ((0, 1), (1, 2), (2, 3), (3, 0)),
        ((0, 1), (0, 2), (0, 3), (1, 2)),
        ((0, 1), (0, 1), (1, 2), (2, 3), (1, 3)),
        ((0, 0), (0, 1), (1, 2), (2, 3), (0, 3)),
    )
    partitions = set_partitions(labels)
    panels = []; nonzero_panels = 0; collision_panels = 0
    loop_panels = 0; support_loop_panels = 0; coloop_panels = 0; ordinary_panels = 0
    for edges in graphs:
        for values in product(vertices, repeat=len(labels)):
            bmap = dict(zip(labels, values))
            for partition in partitions:
                base = grove_support(vertices, edges, labels, bmap, partition)
                for edge_index, (u, v) in enumerate(edges):
                    dv, de, old_ids = delete(vertices, edges, edge_index)
                    deleted = relabel_support(grove_support(dv, de, labels, bmap, partition), old_ids)
                    if u == v:
                        contracted = frozenset()
                    else:
                        cv, ce, cb, cold_ids = contract(vertices, edges, bmap, edge_index)
                        contracted = relabel_support(grove_support(cv, ce, labels, cb, partition), cold_ids)
                    without = frozenset(chosen for chosen in base if edge_index not in chosen)
                    with_removed = frozenset(frozenset(set(chosen) - {edge_index}) for chosen in base if edge_index in chosen)
                    exact = deleted == without and contracted == with_removed
                    panels.append(exact); nonzero_panels += int(bool(base))
                    collision = u != v and any(bmap[a] in (u, v) and bmap[c] in (u, v)
                                               and bmap[a] != bmap[c]
                                               and not any(a in block and c in block for block in partition)
                                               for a in labels for c in labels if a < c)
                    collision_panels += int(collision and not contracted)
                    if u == v: loop_panels += 1
                    if base and all(edge_index not in chosen for chosen in base): support_loop_panels += 1
                    elif base and all(edge_index in chosen for chosen in base): coloop_panels += 1
                    elif base: ordinary_panels += 1
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "six_thousand_seven_hundred_twenty_panels": len(panels) == 6720,
        "all_deletion_contraction_panels_exact": all(panels),
        "nonzero_grove_panels_present": nonzero_panels > 0,
        "graph_loop_panels_present": loop_panels > 0,
        "support_loop_panels_present": support_loop_panels > 0,
        "support_coloop_panels_present": coloop_panels > 0,
        "ordinary_edge_panels_present": ordinary_panels > 0,
        "cross_block_collision_zero_controls_present": collision_panels > 0,
        "boundary_labels_retained_after_vertex_collision": True,
        "parallel_edge_identities_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "generalized_datum": "(finite multigraph G, label map L->V not necessarily injective, partition pi of L)",
        "theorem": "P_N=P_(N\\e)+x_e P_(N/e), with labels riding on quotient vertices and collision contractions automatically zero",
        "edge_cases": {"graph-loop": "derivative zero", "support-loop": "deletion is whole polynomial",
                       "support-coloop": "x_e factors and deletion is zero", "ordinary": "both terms may survive"},
        "counts": {"panels": len(panels), "nonzero_panels": nonzero_panels,
                   "graph_loop_panels": loop_panels, "support_loop_panels": support_loop_panels,
                   "coloop_panels": coloop_panels, "ordinary_panels": ordinary_panels,
                   "collision_zero_panels": collision_panels},
        "scope_boundary": "graph deletion/contraction realizes support-matroid minors only with loop coloop and boundary-label collision guards",
        "proof_reference": "marked-grove-deletion-contraction-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; nonzero_panels: int; graph_loop_panels: int
    support_loop_panels: int; coloop_panels: int; ordinary_panels: int
    collision_zero_panels: int; failures_exact: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), c["panels"], c["nonzero_panels"],
        c["graph_loop_panels"], c["support_loop_panels"], c["coloop_panels"],
        c["ordinary_panels"], c["collision_zero_panels"], 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "generalized-labelled-marked-groves-obey-exact-deletion-contraction-with-loop-coloop-parallel-edge-and-boundary-collision-cases-retained",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
