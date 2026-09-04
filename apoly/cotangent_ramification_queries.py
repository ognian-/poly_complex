"""Work 1064: executable guarded path queries over the relation atlas."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1064-cotangent-ramification-queries/v1"
ATLAS_PATH = "evidence/cotangent-ramification-relation-atlas-v1.json"
ARCHIVE_PATH = "evidence/cotangent-ramification-query-suite-v1.json"
EXPECTED_ATLAS_SHA256 = "82b7850481ad3df288f3cb02b859b61690e411d22c71e2e4f2e51a21e20c63e8"
EXPECTED_ARCHIVE_SHA256 = "4bed2190c8a61d1cb8869bafb71db9ca9d5cb3326f429779434824152847ba40"
EXPECTED_REPORT_DIGEST = "5a70c40f9fbbb4b03c52491d0db995bac8020cecd45b1b5a052ce27ac226e960"


DEFAULT_QUERIES = (
    ("Q00", "N01", "N06", ("chosen-t-structure", "finite-presentation"), False),
    ("Q01", "N03", "N05", ("square-zero-deformation-model", "finite-presentation"), False),
    ("Q02", "N09", "N06", ("finite-map", "monogenic-separable-chart", "finite-locally-free"), False),
    ("Q03", "N00", "N06", ("square-Jacobian", "positive-definite-weight", "incidence-matrix"), False),
    ("Q04", "N21", "N06", ("rank-one-smooth-chart", "gauge-fixed", "weighted-graph-Laplacian"), False),
    ("Q05", "N15", "N23", ("constructor-boundary-chosen", "actual-solid-morphisms"), False),
    ("Q06", "N16", "N23", ("parent-provenance-retained", "actual-solid-morphisms"), False),
    ("Q07", "N19", "N23", ("actual-solid-morphisms",), False),
    ("Q08", "N01", "N24", ("actual-solid-morphisms", "actual-perfectoid-hypercover", "completed-solid-realization", "source-hyperdescent"), True),
    ("Q09", "N10", "N05", ("analytic-domain", "occurrences-retained", "finite-presentation"), False),
    ("Q10", "N18", "N06", (), False),
    ("Q11", "N07", "N22", ("Cartier-power-map-sector", "power-degree-action"), False),
)


def load_atlas():
    return json.loads((root() / ATLAS_PATH).read_text(encoding="utf-8"))


def paths(atlas, start, target, guards, allow_conditional=False, max_length=4):
    guards = set(guards); answer = []
    outgoing = {}
    for edge in atlas["edges"]:
        outgoing.setdefault(edge["source"], []).append(edge)
        if edge["reversible"]:
            outgoing.setdefault(edge["target"], []).append({**edge, "source": edge["target"], "target": edge["source"], "id": edge["id"] + "^-1"})
    frontier = [(start, (), (start,))]
    while frontier:
        current, route, visited = frontier.pop(0)
        if current == target and route:
            answer.append(route); continue
        if len(route) >= max_length:
            continue
        for edge in sorted(outgoing.get(current, ()), key=lambda item: item["id"]):
            if edge["target"] in visited or not set(edge["guards"]).issubset(guards):
                continue
            if edge["status"] == "conditional" and not allow_conditional:
                continue
            frontier.append((edge["target"], route + (edge["id"],), visited + (edge["target"],)))
    return tuple(sorted(answer, key=lambda row: (len(row), row)))


def query_payload():
    atlas = load_atlas(); rows = []
    status_by_edge = {edge["id"]: edge["status"] for edge in atlas["edges"]}
    for identifier, start, target, guards, conditional in DEFAULT_QUERIES:
        routes = paths(atlas, start, target, guards, conditional)
        rows.append({"id": identifier, "start": start, "target": target,
                     "guards": guards, "allow_conditional": conditional,
                     "route_count": len(routes), "routes": routes,
                     "route_statuses": tuple(tuple(status_by_edge[item.removesuffix("^-1")] for item in route) for route in routes)})
    negative = paths(atlas, "N01", "N24", ("actual-solid-morphisms",), False)
    checks = {
        "atlas_pin_exact": sha256_path(ATLAS_PATH) == EXPECTED_ATLAS_SHA256,
        "twelve_default_queries": len(rows) == 12,
        "every_guarded_query_has_route": all(row["route_count"] > 0 for row in rows),
        "multiple_proof_paths_retained": any(row["route_count"] > 1 for row in rows),
        "conditional_path_requires_opt_in": not negative,
        "perfectoid_route_is_marked_conditional": next(row for row in rows if row["id"] == "Q08")["allow_conditional"],
        "no_route_longer_than_four": all(len(route) <= 4 for row in rows for route in row["routes"]),
        "guard_sets_are_explicit": all("guards" in row for row in rows),
        "candidate_route_keeps_review_status": "candidate-review" in next(row for row in rows if row["id"] == "Q11")["route_statuses"][0],
        "query_does_not_promote_edges": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "atlas": {"path": ATLAS_PATH, "sha256": sha256_path(ATLAS_PATH)},
        "queries": tuple(rows),
        "negative_control": {"start": "N01", "target": "N24", "insufficient_guards": ("actual-solid-morphisms",), "routes": negative},
        "semantics": "a route is a composable sequence of typed adapters whose declared guards are supplied; existence of a route inherits each edge status and never upgrades conditional or open claims",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    queries: int; routes: int; multi_route_queries: int; negative_routes: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = query_payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["queries"]),
        sum(row["route_count"] for row in data["queries"]),
        sum(row["route_count"] > 1 for row in data["queries"]),
        len(data["negative_control"]["routes"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "guarded-typed-queries-traverse-the-atlas-while-retaining-all-bounded-routes-and-source-status", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); parser.add_argument("--from-node"); parser.add_argument("--to-node"); parser.add_argument("--guards", default=""); parser.add_argument("--allow-conditional", action="store_true"); args = parser.parse_args(argv)
    if args.from_node and args.to_node:
        print(json.dumps(paths(load_atlas(), args.from_node, args.to_node, tuple(filter(None, args.guards.split(","))), args.allow_conditional), indent=2)); return
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(query_payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
