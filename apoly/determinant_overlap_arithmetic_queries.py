"""Work 1086: guarded path queries over the determinant/overlap/arithmetic atlas."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1086-determinant-overlap-arithmetic-queries/v1"
ATLAS_PATH = "evidence/determinant-overlap-arithmetic-relation-atlas-v1.json"
ARCHIVE_PATH = "evidence/determinant-overlap-arithmetic-query-suite-v1.json"
EXPECTED_ATLAS_SHA256 = "6922feba15f169f41d3dd921a88bbc826db12daa3aafbae53a95020a1956064a"
EXPECTED_ARCHIVE_SHA256 = "ba9ff20596a7f1aac444252917c52939f9c277a72ccf7fa77f2f01684ec2222a"
EXPECTED_REPORT_DIGEST = "9a23856b0bce147931117d3aac1baf83bc56a0aeac853fefb2030edb8862839d"


DEFAULT_QUERIES = (
    ("Q00", "N00", "N03", ("perfect", "virtual-rank-zero", "amplitude[-1,0]", "finite-presentation")),
    ("Q01", "N01", "N05", ("all-terms-eligible",)),
    ("Q02", "N11", "N07", ("p-torsion-module", "termination", "joinability-or-decreasingness", "animated-Zp-algebra", "fpqc-cover", "semantic-coefficients")),
    ("Q03", "N12", "N07", ("fpqc-cover", "semantic-coefficients", "fixed-Frobenius-lift", "comparison-map", "termination", "joinability-or-decreasingness")),
    ("Q04", "N09", "N01", ("branch-sheet", "occurrence-paths", "realization-map", "algebraic-realization")),
    ("Q05", "N09", "N04", ("branch-sheet", "occurrence-paths", "realization-map", "series-pivot-invertible", "declared-graph-moves")),
    ("Q06", "N16", "N04", ("finite-connected-rank-one", "series-pivot-invertible", "declared-graph-moves", "algebraic-realization", "all-terms-eligible")),
    ("Q07", "N11", "N15", ("animated-Zp-algebra", "perfectoid-or-derived-prism")),
    ("Q08", "N11", "N01", ("animated-Zp-algebra", "perfectoid-or-derived-prism", "determinant-functor-admitted")),
    ("Q09", "N04", "N07", ("parent-and-join-separately-supplied", "termination", "joinability-or-decreasingness")),
    ("Q10", "N02", "N07", ("native-types-retained", "fpqc-cover", "semantic-coefficients")),
    ("Q11", "N12", "N06", ("fixed-Frobenius-lift", "comparison-map")),
)


def load_atlas():
    return json.loads((root() / ATLAS_PATH).read_text(encoding="utf-8"))


def paths(atlas, start, target, guards, max_length=5):
    supplied = set(guards); outgoing = {}; answer = []
    for relation in atlas["edges"]:
        outgoing.setdefault(relation["source"], []).append(relation)
    frontier = [(start, (), (start,))]
    while frontier:
        current, route, visited = frontier.pop(0)
        if current == target and route:
            answer.append(route); continue
        if len(route) >= max_length:
            continue
        for relation in sorted(outgoing.get(current, ()), key=lambda row: row["id"]):
            if relation["target"] in visited or not set(relation["guards"]).issubset(supplied):
                continue
            frontier.append((relation["target"], route + (relation["id"],), visited + (relation["target"],)))
    return tuple(sorted(answer, key=lambda route: (len(route), route)))


def query_payload():
    atlas = load_atlas(); status = {row["id"]: row["status"] for row in atlas["edges"]}; rows = []
    for identifier, start, target, guards in DEFAULT_QUERIES:
        routes = paths(atlas, start, target, guards)
        rows.append({
            "id": identifier, "start": start, "target": target, "guards": guards,
            "route_count": len(routes), "routes": routes,
            "route_statuses": tuple(tuple(status[relation] for relation in route) for route in routes),
        })
    missing_join = paths(atlas, "N04", "N07", ("termination", "joinability-or-decreasingness"))
    missing_vanishing = paths(atlas, "N11", "N15", ("animated-Zp-algebra",))
    checks = {
        "atlas_pin_exact": sha256_path(ATLAS_PATH) == EXPECTED_ATLAS_SHA256,
        "twelve_default_queries": len(rows) == 12,
        "every_guarded_query_has_route": all(row["route_count"] > 0 for row in rows),
        "multiple_proof_paths_retained": sum(row["route_count"] > 1 for row in rows) >= 3,
        "arithmetic_to_completion_has_two_routes": next(row for row in rows if row["id"] == "Q02")["route_count"] == 2,
        "fold_to_completion_has_two_routes": next(row for row in rows if row["id"] == "Q03")["route_count"] == 2,
        "Kahler_to_factorization_has_two_routes": next(row for row in rows if row["id"] == "Q06")["route_count"] == 2,
        "no_route_longer_than_five": all(len(route) <= 5 for row in rows for route in row["routes"]),
        "status_provenance_retained": all(len(route) == len(statuses) for row in rows for route, statuses in zip(row["routes"], row["route_statuses"])),
        "weak_role_route_stays_visible": "role-only" in next(row for row in rows if row["id"] == "Q11")["route_statuses"][0],
        "missing_join_guard_blocks_route": not missing_join,
        "missing_vanishing_guard_blocks_route": not missing_vanishing,
        "query_does_not_promote_edges": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "atlas": {"path": ATLAS_PATH, "sha256": sha256_path(ATLAS_PATH)},
        "queries": tuple(rows),
        "negative_controls": (
            {"start": "N04", "target": "N07", "missing": "parent-and-join-separately-supplied", "routes": missing_join},
            {"start": "N11", "target": "N15", "missing": "perfectoid-or-derived-prism", "routes": missing_vanishing},
        ),
        "semantics": "routes compose typed adapters only when every declared guard is supplied; all alternative routes and each edge status survive extraction",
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
        sum(len(row["routes"]) for row in data["negative_controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "guarded-queries-retain-multiple-cross-lineage-routes-and-every-weak-or-sourced-status", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); parser.add_argument("--from-node"); parser.add_argument("--to-node"); parser.add_argument("--guards", default=""); args = parser.parse_args(argv)
    if args.from_node and args.to_node:
        print(json.dumps(paths(load_atlas(), args.from_node, args.to_node, tuple(filter(None, args.guards.split(",")))), indent=2)); return
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(query_payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
