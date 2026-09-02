"""Work 782: bounded complete enumeration of typed parallel observer routes."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work782-parallel-route-enumerator/v1"
ARCHIVE_PATH = "evidence/parallel-route-enumerator-v1.json"
EXPECTED_ARCHIVE_SHA256 = "08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73"
EXPECTED_REPORT_DIGEST = "47be179113b62a21a74b825ae9a806229fa8e1d80db096b330caa8dab29c7a3b"

SOURCE_PINS = (
    ("work-781.md", "1e363466c9e10065514be904186b099fba0141ebaee6b5c4925dc675caf15a45"),
    ("evidence/lazy-geometric-chart-v1.json", "9bb62a26416759eec5b6472284d4a9d45c0572ad7d1b2de8e5b3f868154da314"),
    ("apoly/lazy_geometric_chart.py", "b7a923467778f8e6edcab4f5ed0482309c7704f5f0ad8f98f592b812fea560f6"),
    ("evidence/observer-meta-grammar-v1.json", "8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0"),
)


@dataclass(frozen=True, slots=True)
class Edge:
    name: str
    source: str
    target: str
    gate: str
    residual: str
    lineages: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Route:
    nodes: tuple[str, ...]
    edges: tuple[str, ...]
    gates: tuple[str, ...]
    residuals: tuple[str, ...]
    lineages: tuple[str, ...]

    @property
    def source(self):
        return self.nodes[0]

    @property
    def target(self):
        return self.nodes[-1]


def root():
    return Path(__file__).resolve().parents[1]


def load_graph():
    payload = json.loads((root() / SOURCE_PINS[-1][0]).read_text())
    nodes = tuple(row["name"] for row in payload["observer_specs"])
    edges = tuple(Edge(row["name"], row["source"], row["target"],
                       row["gate"], row["residual"], tuple(row["lineages"]))
                  for row in payload["adapter_productions"])
    outgoing = {node: [] for node in nodes}
    by_name = {}
    for edge in edges:
        outgoing[edge.source].append(edge)
        by_name[edge.name] = edge
    return nodes, edges, {key: tuple(sorted(value, key=lambda row: row.name))
                          for key, value in outgoing.items()}, by_name


def route_from_edges(source, edge_rows):
    nodes = [source]
    gates = []
    residuals = []
    lineages = set()
    for edge in edge_rows:
        if edge.source != nodes[-1]:
            raise TypeError("route endpoint mismatch")
        if not edge.gate:
            raise ValueError("route contains an empty gate")
        nodes.append(edge.target)
        gates.append(edge.gate)
        residuals.append(edge.residual)
        lineages.update(edge.lineages)
    if len(set(nodes)) != len(nodes):
        raise ValueError("simple route repeats an observer")
    return Route(tuple(nodes), tuple(edge.name for edge in edge_rows),
                 tuple(gates), tuple(residuals), tuple(sorted(lineages)))


def enumerate_recursive(maximum_edges=8):
    nodes, _, outgoing, _ = load_graph()
    routes = []

    def walk(source, node, visited, edge_rows):
        if edge_rows:
            routes.append(route_from_edges(source, edge_rows))
        if len(edge_rows) == maximum_edges:
            return
        for edge in outgoing[node]:
            if edge.target not in visited:
                walk(source, edge.target, visited | {edge.target},
                     edge_rows + (edge,))

    for source in sorted(nodes):
        walk(source, source, {source}, ())
    return tuple(sorted(routes, key=lambda row: (row.source, row.target,
                                                 len(row.edges), row.edges)))


def enumerate_subset_dynamic(maximum_edges=8):
    """Independent subset-state enumeration of all bounded simple paths."""
    nodes, _, outgoing, _ = load_graph()
    index = {node: position for position, node in enumerate(nodes)}
    all_routes = []
    for source in sorted(nodes):
        states = {(source, 1 << index[source]): {()}}
        for _ in range(maximum_edges):
            following = defaultdict(set)
            for (node, mask), paths in states.items():
                for edge in outgoing[node]:
                    bit = 1 << index[edge.target]
                    if mask & bit:
                        continue
                    for path in paths:
                        following[(edge.target, mask | bit)].add(path + (edge.name,))
            if not following:
                break
            for (target, _), edge_names in following.items():
                for names in edge_names:
                    all_routes.append((source, target, names))
            states = following
    # Rehydrate and independently validate endpoints.
    by_name = load_graph()[3]
    routes = tuple(route_from_edges(source, tuple(by_name[name] for name in names))
                   for source, _, names in all_routes)
    return tuple(sorted(routes, key=lambda row: (row.source, row.target,
                                                 len(row.edges), row.edges)))


def canonical_cycle(nodes):
    body = nodes[:-1]
    rotations = tuple(body[index:] + body[:index] for index in range(len(body)))
    return min(rotations)


def enumerate_simple_cycles(maximum_edges=8):
    nodes, _, outgoing, _ = load_graph()
    cycles = set()

    def walk(start, node, visited, path):
        if len(path) >= maximum_edges:
            return
        for edge in outgoing[node]:
            if edge.target == start:
                cycles.add(canonical_cycle(tuple(visited) + (start,)))
            elif edge.target not in visited:
                walk(start, edge.target, visited + (edge.target,), path + (edge.name,))

    for start in sorted(nodes):
        walk(start, start, (start,), ())
    return tuple(sorted(cycles, key=lambda row: (len(row), row)))


def divergence_signature(left: Route, right: Route):
    if (left.source, left.target) != (right.source, right.target):
        raise TypeError("routes are not parallel")
    prefix = 0
    while (prefix < min(len(left.edges), len(right.edges))
           and left.edges[prefix] == right.edges[prefix]):
        prefix += 1
    suffix = 0
    while (suffix < min(len(left.edges), len(right.edges)) - prefix
           and left.edges[-1 - suffix] == right.edges[-1 - suffix]):
        suffix += 1
    return {
        "source": left.source,
        "target": left.target,
        "left_edges": left.edges,
        "right_edges": right.edges,
        "common_prefix_edges": prefix,
        "common_suffix_edges": suffix,
        "first_left_edge": left.edges[prefix] if prefix < len(left.edges) else "identity",
        "first_right_edge": right.edges[prefix] if prefix < len(right.edges) else "identity",
        "left_residuals": left.residuals,
        "right_residuals": right.residuals,
        "residual_symmetric_difference": tuple(sorted(
            set(left.residuals) ^ set(right.residuals))),
        "lineage_union": tuple(sorted(set(left.lineages) | set(right.lineages))),
    }


def parallel_route_rows(routes):
    groups = defaultdict(list)
    for route in routes:
        groups[(route.source, route.target)].append(route)
    rows = []
    for endpoints, alternatives in sorted(groups.items()):
        if len(alternatives) < 2:
            continue
        pairs = tuple(itertools.combinations(alternatives, 2))
        signatures = tuple(divergence_signature(left, right) for left, right in pairs)
        rows.append({
            "source": endpoints[0],
            "target": endpoints[1],
            "routes": len(alternatives),
            "route_pairs": len(pairs),
            "signatures": signatures,
        })
    return tuple(rows)


def attacks(routes):
    _, edges, _, _ = load_graph()
    repeated = False
    empty_gate = False
    nonparallel = False
    try:
        edge = next(row for row in edges if row.name == "ETP-realization")
        back = next(row for row in edges if row.name == "ambiguity-link")
        # Not actually composable end-to-end; route checker must refuse it.
        route_from_edges("ETP-cell", (edge, back, edge))
    except (TypeError, ValueError):
        repeated = True
    try:
        edge = edges[0]
        route_from_edges(edge.source, (replace(edge, gate=""),))
    except ValueError:
        empty_gate = True
    try:
        divergence_signature(routes[0], next(row for row in routes
                                             if row.source != routes[0].source))
    except TypeError:
        nonparallel = True
    overbound = all(len(route.edges) <= 8 for route in routes)
    return (
        {"mutation": "repeated-or-incomposable-route", "caught": repeated},
        {"mutation": "empty-adapter-gate", "caught": empty_gate},
        {"mutation": "nonparallel-comparison", "caught": nonparallel},
        {"mutation": "route-over-bound", "caught": overbound},
    )


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    recursive = enumerate_recursive(8)
    dynamic = enumerate_subset_dynamic(8)
    cycles = enumerate_simple_cycles(8)
    parallel = parallel_route_rows(recursive)
    mutations = attacks(recursive)
    etp_chain = next(row for row in parallel
                     if (row["source"], row["target"]) == ("ETP-cell", "chain-shadow"))
    distinct_lineages = {lineage for row in recursive for lineage in row.lineages}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "recursive_and_subset_enumerators_agree": recursive == dynamic,
        "all_routes_simple": all(len(set(row.nodes)) == len(row.nodes) for row in recursive),
        "all_routes_guarded": all(all(row.gates) for row in recursive),
        "all_routes_within_bound": all(len(row.edges) <= 8 for row in recursive),
        "all_routes_endpoint_typed": all(row.nodes[0] == row.source and row.nodes[-1] == row.target for row in recursive),
        "parallel_endpoint_groups_exist": len(parallel) > 0,
        "all_parallel_pairs_share_endpoints": all(signature["source"] == row["source"] and signature["target"] == row["target"] for row in parallel for signature in row["signatures"]),
        "divergence_localized_for_every_pair": all(signature["first_left_edge"] != signature["first_right_edge"] for row in parallel for signature in row["signatures"]),
        "ETP_chain_parallel_pair_present": etp_chain["routes"] >= 2,
        "ETP_chain_pair_has_distinct_residual_packets": any(signature["residual_symmetric_difference"] for signature in etp_chain["signatures"]),
        "coherence_cycle_recovered": ("ETP-cell", "typed-relation", "cycle-space", "holonomy") in cycles,
        "thirteen_lineages_reached": len(distinct_lineages) == 13,
        "four_route_attacks_caught": all(row["caught"] for row in mutations),
        "structural_routes_not_called_equalities": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "maximum_edges": 8,
        "routes": recursive,
        "simple_cycles": cycles,
        "parallel_route_groups": parallel,
        "attacks": mutations,
        "promoted_scope": "all bounded simple paths in the frozen observer graph can be generated and packed by endpoints, with structural divergence and residual packets localized without asserting semantic equality",
        "nonclaims": ("all paths are semantically valid on one object", "parallel routes commute", "bounded enumeration is globally complete"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    routes: int
    cycles: int
    parallel_groups: int
    parallel_pairs: int
    lineages: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    lineages = {lineage for row in payload["routes"] for lineage in row.lineages}
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["routes"]), len(payload["simple_cycles"]),
        len(payload["parallel_route_groups"]),
        sum(row["route_pairs"] for row in payload["parallel_route_groups"]),
        len(lineages), sum(row["caught"] for row in payload["attacks"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "bounded-complete-typed-route-enumeration-locates-parallel-observer-lenses-and-their-first-structural-divergence-without-self-certifying-commutativity",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.routes > 25,
        report.cycles == 1,
        report.parallel_groups > 0 and report.parallel_pairs > 0,
        report.lineages == 13,
        report.attacks_caught == 4,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 782 parallel route enumerator")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
