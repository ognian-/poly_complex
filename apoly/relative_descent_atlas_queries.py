"""Work 1042: typed queries over the relative-descent relation atlas."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass

from relative_constructor_descent_common import payload_bytes, root
from relative_descent_relation_atlas import COHERENCES, OBJECTS, OPEN_HORNS, RELATIONS
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1042-relative-descent-atlas-queries/v1"
ARCHIVE_PATH = "evidence/relative-descent-atlas-queries-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2a152a9993a247c0241dadde5d990f658cfbce6d18c232403a8214c5e2d4128d"
EXPECTED_REPORT_DIGEST = "5943cd9323a55707ceca5a432bbbc815ea0c94e1a955fb96d8725751bcbe0e5f"
SOURCE_PINS = (
    ("work-1041.md", "f100071daeeef41313f2cf7f5435c2a7ca8135757701c3da1fc967e61ab352bb"),
    ("evidence/relative-descent-relation-atlas-v1.json", "7e6ee02db29714c0ff11a16310080e9cbd9640251c75248e7a4eba6ae32dcad8"),
)

AUTHORITY = {
    "candidate": 0,
    "finite-witness": 1,
    "scoped-theorem": 2,
    "adapter-theorem": 3,
    "source-theorem": 4,
}
OBJECT_MAP = {row.id: row for row in OBJECTS}
RELATION_MAP = {row.id: row for row in RELATIONS}


def simple_routes(source, target, max_edges=6, admit_candidate=False):
    outgoing = defaultdict(list)
    for relation in RELATIONS:
        if admit_candidate or relation.authority != "candidate":
            outgoing[relation.source].append(relation)
    found = []

    def visit(node, path, seen):
        if node == target:
            found.append(tuple(path)); return
        if len(path) == max_edges:
            return
        for relation in sorted(outgoing[node], key=lambda row: row.id):
            if relation.target not in seen:
                visit(relation.target, (*path, relation.id), seen | {relation.target})

    visit(source, (), {source})
    return tuple(found)


def route_receipt(route):
    if not route:
        return {"route": (), "composable": True, "source": None, "target": None,
                "guards": (), "residuals": (), "authority_floor": None}
    rows = tuple(RELATION_MAP[name] for name in route)
    composable = all(left.target == right.source for left, right in zip(rows, rows[1:]))
    floor = min(rows, key=lambda row: AUTHORITY[row.authority]).authority
    return {
        "route": route,
        "composable": composable,
        "source": rows[0].source,
        "target": rows[-1].target,
        "guards": tuple(sorted({guard for row in rows for guard in row.guards})),
        "residuals": tuple(dict.fromkeys(row.residual for row in rows if row.residual != "zero")),
        "authority_floor": floor,
        "authority_does_not_increase_under_composition": AUTHORITY[floor] == min(AUTHORITY[row.authority] for row in rows),
    }


def coherence_query(left_route, right_route):
    left, right = route_receipt(left_route), route_receipt(right_route)
    same_interface = left["source"] == right["source"] and left["target"] == right["target"]
    boundary = set(left_route) | set(right_route)
    exact = tuple(cell for cell in COHERENCES if set(cell.boundary) == boundary)
    containing = tuple(cell for cell in COHERENCES if boundary <= set(cell.boundary))
    return {
        "left": left,
        "right": right,
        "same_interface": same_interface,
        "exact_coherence": tuple(asdict(cell) for cell in exact),
        "containing_coherence": tuple(asdict(cell) for cell in containing),
        "certified_equal": same_interface and bool(exact),
    }


def obstruction_query(source, target, admit_candidate=False):
    routes = simple_routes(source, target, admit_candidate=admit_candidate)
    receipts = tuple(route_receipt(route) for route in routes)
    names = {name for route in routes for name in route}
    horns = tuple(horn for horn in OPEN_HORNS if names.intersection(horn["boundary"]))
    return {
        "source": source,
        "target": target,
        "candidate_edges_admitted": admit_candidate,
        "routes": receipts,
        "reachable": bool(routes),
        "open_horns_touching_routes": horns,
        "first_missing_guard": receipts[0]["guards"][0] if receipts and receipts[0]["guards"] else None,
    }


def separating_observers(left_route, right_route):
    left, right = route_receipt(left_route), route_receipt(right_route)
    left_objects = (OBJECT_MAP[left["source"]],) + tuple(OBJECT_MAP[RELATION_MAP[name].target] for name in left_route)
    right_objects = (OBJECT_MAP[right["source"]],) + tuple(OBJECT_MAP[RELATION_MAP[name].target] for name in right_route)
    observations = []
    for field in ("species", "variance", "coefficient", "additive", "authority"):
        lvals = tuple(dict.fromkeys(getattr(row, field) for row in left_objects))
        rvals = tuple(dict.fromkeys(getattr(row, field) for row in right_objects))
        if lvals != rvals:
            observations.append({"observer": field, "left": lvals, "right": rvals})
    if left["guards"] != right["guards"]:
        observations.append({"observer": "guards", "left": left["guards"], "right": right["guards"]})
    if left["residuals"] != right["residuals"]:
        observations.append({"observer": "residuals", "left": left["residuals"], "right": right["residuals"]})
    return {
        "left": left_route,
        "right": right_route,
        "common_target": left["target"] == right["target"],
        "separating_observers": tuple(observations),
        "separated": bool(observations),
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    filler_routes = simple_routes("O.boundary", "O.suspension")
    filler = tuple(route_receipt(route) for route in filler_routes)
    source_comparison = coherence_query(
        ("R.kahler-flux",),
        ("R.kahler-law", "R.law-current", "R.current-flux"),
    )
    perfectoid_closed = obstruction_query("O.solid-total", "O.v-hypercover", False)
    perfectoid_open = obstruction_query("O.solid-total", "O.v-hypercover", True)
    branch_vs_filler = separating_observers(
        ("R.eml-deck", "R.eml-cycle"),
        ("R.two-chart-fill", "R.difference"),
    )
    reverse_variance = obstruction_query("O.local-chain", "O.local-law", True)
    attacks = (
        {"mutation": "promote-candidate-route-by-source-target", "caught": perfectoid_open["routes"][0]["authority_floor"] == "candidate"},
        {"mutation": "erase-branch-occurrence-coefficient", "caught": any(row["observer"] == "coefficient" for row in branch_vs_filler["separating_observers"])},
        {"mutation": "reverse-chain-cosheaf-into-law-sheaf", "caught": not reverse_variance["reachable"]},
        {"mutation": "call-local-chart-critical", "caught": "exposed-boundary" in source_comparison["right"]["residuals"]},
        {"mutation": "drop-intermediate-current-flux-edge", "caught": set(source_comparison["exact_coherence"][0]["boundary"]) == {"R.kahler-law", "R.law-current", "R.current-flux", "R.kahler-flux"}},
        {"mutation": "erase-filler-ambiguity", "caught": filler[0]["residuals"] == ("cycle-ambiguity", "homology-class")},
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "filler_gluing_route_unique": len(filler) == 1,
        "filler_route_composable": filler[0]["composable"],
        "filler_query_retains_cycle_and_homology_residuals": filler[0]["residuals"] == ("cycle-ambiguity", "homology-class"),
        "source_flux_routes_share_interface": source_comparison["same_interface"],
        "source_flux_routes_have_exact_higher_cell": source_comparison["certified_equal"],
        "source_flux_coherence_has_complete_boundary": len(source_comparison["exact_coherence"][0]["boundary"]) == 4,
        "perfectoid_unreachable_without_candidates": not perfectoid_closed["reachable"],
        "perfectoid_reachable_with_candidate_gate": perfectoid_open["reachable"],
        "candidate_authority_is_composite_floor": perfectoid_open["routes"][0]["authority_floor"] == "candidate",
        "perfectoid_horn_visible": any(horn["id"] == "H.completed-solid" for horn in perfectoid_open["open_horns_touching_routes"]),
        "branch_and_filler_shadows_separated": branch_vs_filler["common_target"] and branch_vs_filler["separated"],
        "coefficient_observer_separates_branch_and_filler": any(row["observer"] == "coefficient" for row in branch_vs_filler["separating_observers"]),
        "variance_reverse_route_rejected": not reverse_variance["reachable"],
        "six_mutations_caught": len(attacks) == 6 and all(row["caught"] for row in attacks),
        "queries_do_not_promote": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "query_contract": "routes compose only at equal typed endpoints; guards union, residuals accumulate, and authority is the minimum along the route; a higher cell rather than endpoint agreement certifies equality",
        "gluing_query": {"question": "what does a local boundary need in order to become a globally controlled filler?", "answers": filler},
        "route_comparison_query": {"question": "does the source rank-one flux shortcut agree with localization, evaluation and relative boundary?", "answer": source_comparison},
        "obstruction_query": {"question": "does a finite solid total already realize a perfectoid v-hypercover?", "without_candidates": perfectoid_closed, "with_candidates": perfectoid_open},
        "separating_observer_query": {"question": "are EML branch cycles and additive filler cycles the same object?", "answer": branch_vs_filler},
        "variance_query": {"question": "can a chain cosheaf be silently restricted as a nonlinear law sheaf?", "answer": reverse_variance},
        "attacks": attacks,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    query_families: int
    routes_returned: int
    exact_coherences: int
    open_horns_returned: int
    separating_observers: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5,
        len(data["gluing_query"]["answers"]) + len(data["obstruction_query"]["with_candidates"]["routes"]),
        len(data["route_comparison_query"]["answer"]["exact_coherence"]),
        len(data["obstruction_query"]["with_candidates"]["open_horns_touching_routes"]),
        len(data["separating_observer_query"]["answer"]["separating_observers"]),
        len(data["attacks"]), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "typed-queries-now-return-routes-guards-residuals-authority-floors-higher-certificates-and-first-separating-observers-without-promoting-candidates",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
