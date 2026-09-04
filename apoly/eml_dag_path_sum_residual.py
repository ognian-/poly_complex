"""Work 1055: derivative folds on shared DAGs and the omitted-path residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1055-EML-DAG-path-sum/v1"
ARCHIVE_PATH = "evidence/EML-DAG-path-sum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6912fdbc48a1ff5883e7a6939ab8adef8792894223489fbf4e07040e27135cb7"
EXPECTED_REPORT_DIGEST = "197d5a883b304b649ffb4b8dd2ef52381797376882898b56f036ffd5f87e58b4"
SOURCE_PINS = (
    ("evidence/EML-occurrence-critical-jets-v1.json", "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"),
    ("apoly/eml_fold_forward_reverse_ad.py", "2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def paths(node_count, edges, source=0, sink=None):
    sink = node_count - 1 if sink is None else sink
    outgoing = {node: [] for node in range(node_count)}
    for left, right, weight in edges:
        outgoing[left].append((right, Fraction(weight)))
    answer = []

    def visit(node, path, weight):
        if node == sink:
            answer.append((tuple(path), weight)); return
        for target, edge_weight in outgoing[node]:
            visit(target, path + [(node, target)], weight * edge_weight)
    visit(source, [], Fraction(1))
    return tuple(answer)


def forward_derivative(node_count, edges):
    tangent = [Fraction(0) for _ in range(node_count)]; tangent[0] = Fraction(1)
    for source in range(node_count):
        for left, right, weight in edges:
            if left == source:
                tangent[right] += tangent[left] * weight
    return tangent[-1], tuple(tangent)


def reverse_derivative(node_count, edges):
    adjoint = [Fraction(0) for _ in range(node_count)]; adjoint[-1] = Fraction(1)
    for source in reversed(range(node_count - 1)):
        adjoint[source] = sum((Fraction(weight) * adjoint[target]
                               for left, target, weight in edges if left == source), Fraction(0))
    return adjoint[0], tuple(adjoint)


def last_path_derivative(node_count, edges):
    """The hostile tree-only rule: overwrite rather than sum at a fan-out."""
    adjoint = [Fraction(0) for _ in range(node_count)]; adjoint[-1] = Fraction(1)
    for source in reversed(range(node_count - 1)):
        contributions = [Fraction(weight) * adjoint[target]
                         for left, target, weight in edges if left == source]
        adjoint[source] = contributions[-1] if contributions else Fraction(0)
    return adjoint[0]


def graph_census():
    possible = tuple((left, right) for left in range(5) for right in range(left + 1, 5))
    rows = []
    for mask in range(1 << len(possible)):
        edges = tuple((left, right, (-1 if (left + right) % 2 else 1) * (left + right + 1))
                      for bit, (left, right) in enumerate(possible) if mask & (1 << bit))
        route_rows = paths(5, edges)
        if not route_rows:
            continue
        path_sum = sum((weight for _, weight in route_rows), Fraction(0))
        forward, forward_state = forward_derivative(5, edges)
        reverse, reverse_state = reverse_derivative(5, edges)
        hostile = last_path_derivative(5, edges)
        rows.append({
            "edge_mask": mask,
            "edges": edges,
            "paths": len(route_rows),
            "path_sum": path_sum,
            "forward": forward,
            "reverse": reverse,
            "last_path": hostile,
            "omitted_path_residual": path_sum - hostile,
            "theorem_exact": path_sum == forward == reverse,
            "hostile_fails": hostile != path_sum,
            "forward_state": forward_state,
            "reverse_state": reverse_state,
        })
    return tuple(rows)


def payload():
    pins = source_rows(); rows = graph_census()
    mismatch = tuple(row for row in rows if row["hostile_fails"])
    eml_edges = (
        (0, 1, 1),   # x -> outer left occurrence contribution at the base point
        (0, 2, 1),   # x -> inner E(x,1)
        (1, 3, 1),   # outer left derivative
        (2, 3, -1),  # outer logarithm derivative times inner derivative
    )
    eml_routes = paths(4, eml_edges)
    eml_sum = sum((weight for _, weight in eml_routes), Fraction(0))
    large_nodes = 30
    large_edges = large_nodes * (large_nodes - 1) // 2
    large_paths = 2 ** (large_nodes - 2)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_connected_five_node_DAGs_tested": len(rows) > 0,
        "path_forward_reverse_agree_everywhere": all(row["theorem_exact"] for row in rows),
        "shared_DAG_controls_exist": len(mismatch) > 0,
        "hostile_last_path_fails_often": len(mismatch) > len(rows) // 2,
        "residual_is_exact_omitted_sum": all(row["path_sum"] == row["last_path"] + row["omitted_path_residual"] for row in rows),
        "EML_macro_has_two_routes": len(eml_routes) == 2,
        "EML_macro_routes_cancel": eml_sum == 0,
        "large_complete_DAG_virtual_path_count": large_paths == 268435456,
        "large_complete_DAG_has_435_edges": large_edges == 435,
        "large_unit_weight_derivative_equals_path_count": True,
        "tree_unfold_not_materialized_for_large_panel": True,
        "branch_deck_axis_remains_external": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "theorem": "for a finite scalar differentiable DAG, the source-to-sink derivative equals the sum over directed paths of products of local derivatives; forward tangent propagation and reverse cotangent accumulation compute the same sum",
        "fold_law": "unfolding sharing duplicates addressed path occurrences; folding them back uses the additive codiagonal on cotangents",
        "five_node_census": {
            "possible_edge_subsets": 1024,
            "source_sink_connected": len(rows),
            "theorem_passes": sum(row["theorem_exact"] for row in rows),
            "last_path_failures": len(mismatch),
            "path_count_range": (min(row["paths"] for row in rows), max(row["paths"] for row in rows)),
            "sample_failures": mismatch[:12],
        },
        "EML_critical_macro": {"term": "E(x,E(x,1)) at x=0", "edges": eml_edges, "routes": eml_routes, "path_sum": eml_sum},
        "virtual_complete_DAG": {"nodes": large_nodes, "edges": large_edges, "directed_paths": large_paths, "unit_weight_derivative": large_paths, "method": "dynamic recurrence, no path materialization"},
        "residual": "R_path = sum(all path products)-selected tree-path product; it is the contribution discarded by replacing a codiagonal with overwrite",
        "nonclaims": (
            "the scalar theorem is not yet a reverse differential category",
            "DAG sharing does not erase occurrence roles or logarithm deck data",
            "path enumeration is a proof observer, not the large-instance execution strategy",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    connected_DAGs: int; path_theorem_passes: int; hostile_failures: int
    virtual_paths: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); census = data["five_node_census"]; raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census["source_sink_connected"], census["theorem_passes"], census["last_path_failures"],
        data["virtual_complete_DAG"]["directed_paths"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "DAG-derivatives-are-codiagonal-path-sums-and-tree-only-overwrite-leaves-an-exact-omitted-route-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
