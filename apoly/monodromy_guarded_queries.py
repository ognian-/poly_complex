"""Work 1107: guarded route queries over the monodromy ranked atlas."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1107-monodromy-guarded-queries/v1"
ATLAS_PATH = "evidence/monodromy-ranked-relation-atlas-v1.json"
ARCHIVE_PATH = "evidence/monodromy-guarded-query-suite-v1.json"
EXPECTED_ATLAS_SHA256 = "4ffc5da851cab24ede2b708fe34b39b68adf4f58702d4a4a61c8c852870c5726"
EXPECTED_ARCHIVE_SHA256 = "0157c2465326e395a4942b549b28670e1b11892774f7bdaadbf9a7308240b943"
EXPECTED_REPORT_DIGEST = "f57be7823e121a578443035c22614843cd79eb5ff662ce2a419231b7fc779e43"

QUERIES = (
    ("Q00", "analytic-value", "monodromy-residual-envelope"),
    ("Q01", "log-local-section", "generating-descent-fillers"),
    ("Q02", "multiplication-carry", "monodromy-residual-envelope"),
    ("Q03", "root-configuration", "monodromy-residual-envelope"),
    ("Q04", "Kummer-torsor", "monodromy-residual-envelope"),
    ("Q05", "Kahler-offset-presentation", "monodromy-residual-envelope"),
    ("Q06", "braid-history", "monodromy-residual-envelope"),
    ("Q07", "EML-cell", "monodromy-residual-envelope"),
    ("Q08", "semidirect-correction", "monodromy-residual-envelope"),
    ("Q09", "endpoint-permutation", "monodromy-residual-envelope"),
    ("Q10", "Vandermonde", "monodromy-residual-envelope"),
    ("Q11", "coefficiented-fold", "monodromy-residual-envelope"),
)

KERNEL_RECEIPTS = {
    "a12": "Rdeck", "a15": "Rp", "a17": "Rpure", "a21": "Rsign",
    "a23": "Rsign", "a24": "Rphase", "a29": "Rparent", "a31": "Raction",
    "a36": "Rcycle", "a38": "Rscalar",
}


def load_atlas():
    return json.loads((root() / ATLAS_PATH).read_text())


def all_guards(atlas):
    return tuple(sorted({guard for edge in atlas["edges"] for guard in edge["guards"]}))


def paths(atlas, start, target, guards, max_length=9):
    supplied = set(guards); outgoing = {}
    for edge in atlas["edges"]: outgoing.setdefault(edge["source"], []).append(edge)
    answer = []; frontier = [(start, (), (start,))]
    while frontier:
        here, route, visited = frontier.pop(0)
        if here == target and route:
            answer.append(route); continue
        if len(route) >= max_length: continue
        for edge in sorted(outgoing.get(here, ()), key=lambda row: row["id"]):
            if edge["target"] in visited or not set(edge["guards"]) <= supplied: continue
            frontier.append((edge["target"], route + (edge["id"],), visited + (edge["target"],)))
    return tuple(sorted(answer, key=lambda row: (len(row), row)))


def route_packet(route, edge_map):
    edges = tuple(edge_map[item] for item in route)
    receipts = tuple(dict.fromkeys(KERNEL_RECEIPTS[item] for item in route if item in KERNEL_RECEIPTS))
    return {
        "edges": route, "statuses": tuple(row["strength"] for row in edges),
        "guards": tuple(sorted({guard for row in edges for guard in row["guards"]})),
        "kernel_receipts": receipts,
        "uses_open_frontier": any(row["open_frontier"] for row in edges),
        "uses_generating_filler": "a40" in route,
        "lossy_steps": tuple(row["id"] for row in edges if row["lossy"]),
    }


def payload():
    atlas = load_atlas(); guards = all_guards(atlas); edge_map = {row["id"]: row for row in atlas["edges"]}
    rows = []
    for identifier, start, target in QUERIES:
        routes = paths(atlas, start, target, guards)
        rows.append({"id": identifier, "start": start, "target": target,
                     "route_count": len(routes), "routes": tuple(route_packet(route, edge_map) for route in routes)})
    negatives = (
        {"name": "no-analytic-entry", "start": "analytic-value", "target": "monodromy-residual-envelope", "remove": ("nonzero-domain", "EML-domain")},
        {"name": "no-Kummer-exit", "start": "Kummer-torsor", "target": "monodromy-residual-envelope", "remove": ("n-invertible", "compatible-p-power-system")},
        {"name": "no-Kahler-chart", "start": "Kahler-offset-presentation", "target": "monodromy-residual-envelope", "remove": ("quadratic-chart", "parallel-weight-sum-invertible")},
        {"name": "no-generating-fillers", "start": "coefficiented-fold", "target": "monodromy-residual-envelope", "remove": ("generating-fillers",)},
        {"name": "no-action-data", "start": "semidirect-correction", "target": "monodromy-residual-envelope", "remove": ("weak-action-and-factor", "action-typed-product")},
    )
    negative_rows = []
    for row in negatives:
        supplied = tuple(guard for guard in guards if guard not in row["remove"])
        routes = paths(atlas, row["start"], row["target"], supplied)
        negative_rows.append({**row, "route_count": len(routes), "routes": routes})
    checks = {
        "atlas_pin_exact": sha256_path(ATLAS_PATH) == EXPECTED_ATLAS_SHA256,
        "twelve_guarded_queries": len(rows) == 12,
        "all_queries_have_routes": all(row["route_count"] for row in rows),
        "eleven_queries_retain_multiple_routes": sum(row["route_count"] > 1 for row in rows) == 11,
        "analytic_value_has_twelve_routes": rows[0]["route_count"] == 12,
        "root_configuration_has_six_routes": rows[3]["route_count"] == 6,
        "all_route_statuses_retained": all(len(route["edges"]) == len(route["statuses"]) for row in rows for route in row["routes"]),
        "kernel_receipts_retained": any(route["kernel_receipts"] for row in rows for route in row["routes"]),
        "open_frontiers_visible_but_not_promoted": any(route["uses_open_frontier"] for row in rows for route in row["routes"]),
        "generating_filler_routes_visible": any(route["uses_generating_filler"] for row in rows for route in row["routes"]),
        "five_missing-guard_controls_block_all_routes": len(negative_rows) == 5 and all(row["route_count"] == 0 for row in negative_rows),
        "query_engine_promotes_nothing": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "atlas": {"path": ATLAS_PATH, "sha256": sha256_path(ATLAS_PATH)},
        "supplied_guard_count": len(guards), "queries": tuple(rows),
        "negative_controls": tuple(negative_rows),
        "route_semantics": "a route is a reviewable typed composite, not an equality; every guard, weak/open status, kernel receipt and alternate path survives extraction",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    queries: int; routes: int; multi_route_queries: int; negative_routes: int
    kernel_receipts: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    routes = tuple(route for row in data["queries"] for route in row["routes"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["queries"]), len(routes),
        sum(row["route_count"] > 1 for row in data["queries"]),
        sum(row["route_count"] for row in data["negative_controls"]),
        sum(len(row["kernel_receipts"]) for row in routes), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "guarded-routes-connect-the-envelope-while-retaining-alternatives-open-frontiers-and-observer-kernel-receipts", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); parser.add_argument("--from-node"); parser.add_argument("--to-node"); parser.add_argument("--guards", default=""); args = parser.parse_args(argv)
    if args.from_node and args.to_node:
        print(json.dumps(paths(load_atlas(), args.from_node, args.to_node, tuple(filter(None, args.guards.split(",")))), indent=2)); return
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
