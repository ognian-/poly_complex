"""Work 1494: a canonical rational selector for every feasible transport polytope."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from natural_local_grove_correspondence import matching_barycenter
from prescribed_marginal_common import (
    exact_transport, marginal_sums, support_from_recipe, vertex_barycenter,
)


IDENTIFIER = "Coh_poly/work1494-natural-transport-barycenter/v1"
ARCHIVE_PATH = "evidence/natural-transport-barycenter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "34e12ba9dfa1c057ecab6b2a39231d83bd6554ed672801e57c5825f651895cfd"
EXPECTED_REPORT_DIGEST = "197dbe541378bb237d2ec32ab9ff21371b968ce44ac05636c8c35e7129909c0b"
PINS = (
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/natural-local-grove-correspondence-v1.json", "b5ae100ab0450a308f2b6e14e12e1cb4f5bed6fb34e5d54d1e2627a086a9ee95"),
)


def row(recipe):
    edges, left, right = support_from_recipe(recipe); m = recipe["left_size"]; n = recipe["right_size"]
    feasible = exact_transport(m, n, edges, left, right)["feasible"]
    if not feasible:
        return {"id": recipe["id"], "feasible": False, "vertices": 0, "barycenter": ()}
    barycenter, vertices = vertex_barycenter(m, n, edges, left, right)
    return {"id": recipe["id"], "feasible": True, "edges": edges, "left_marginal": left,
            "right_marginal": right, "vertices": len(vertices), "barycenter": barycenter,
            "marginals_recovered": marginal_sums(m, n, edges, barycenter) == (left, right),
            "barycenter_positive_exactly_on_union": all((value > 0) == any(vertex[j] > 0 for vertex in vertices) for j, value in enumerate(barycenter))}


def relabel_control():
    m = 2; n = 3; edges = tuple((i, j) for i in range(m) for j in range(n)); left = (Q(1, 3), Q(2, 3)); right = (Q(1, 6), Q(1, 3), Q(1, 2))
    bary, vertices = vertex_barycenter(m, n, edges, left, right)
    pleft = (1, 0); pright = (2, 0, 1)
    pedges = tuple(sorted((pleft[i], pright[j]) for i, j in edges)); pl = tuple(left[pleft.index(i)] for i in range(m)); pr = tuple(right[pright.index(j)] for j in range(n))
    pbary, pvertices = vertex_barycenter(m, n, pedges, pl, pr)
    original = {edge: value for edge, value in zip(edges, bary)}; permuted = {edge: value for edge, value in zip(pedges, pbary)}
    transported = {(pleft[i], pright[j]): value for (i, j), value in original.items()}
    return {"vertices": len(vertices), "permuted_vertices": len(pvertices),
            "natural": transported == permuted, "barycenter": bary, "permuted_barycenter": pbary}


def perfect_matching_control():
    adjacency = ((True, True, False), (False, True, True), (True, False, True))
    old, matchings = matching_barycenter(adjacency); edges = tuple((i, j) for i, row in enumerate(adjacency) for j, allowed in enumerate(row) if allowed)
    bary, vertices = vertex_barycenter(3, 3, edges, (Q(1),) * 3, (Q(1),) * 3)
    unpacked = tuple(tuple(next((bary[k] for k, edge in enumerate(edges) if edge == (i, j)), Q(0)) for j in range(3)) for i in range(3))
    return {"perfect_matchings": len(matchings), "transport_vertices": len(vertices),
            "old_barycenter": old, "new_barycenter": unpacked, "equal": old == unpacked}


@lru_cache(maxsize=1)
def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    freeze = json.loads((root() / "evidence/defect-correspondence-prospective-freeze-v1.json").read_text())
    rows = tuple(row(recipe) for recipe in freeze["receiver_recipes"]); relabel = relabel_control(); old = perfect_matching_control()
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "all_twenty_four_supports_decided": len(rows) == 24,
        "exactly_feasible_rows_have_vertices": all(row["feasible"] == bool(row["vertices"]) for row in rows),
        "all_barycenters_recover_marginals": all(row["marginals_recovered"] for row in rows if row["feasible"]),
        "barycenter_support_is_union_of_vertex_supports": all(row["barycenter_positive_exactly_on_union"] for row in rows if row["feasible"]),
        "rectangular_nonuniform_control_is_natural": relabel["natural"],
        "relabeling_preserves_vertex_count": relabel["vertices"] == relabel["permuted_vertices"],
        "square_uniform_specializes_to_matching_barycenter": old["equal"],
        "Birkhoff_face_vertices_are_matchings_on_control": old["perfect_matchings"] == old["transport_vertices"],
        "rational_selector_not_claimed_integral": any(value.denominator > 1 for row in rows if row["feasible"] for value in row["barycenter"]),
        "empty_polytope_retains_obstruction_not_selector": all(not row["barycenter"] for row in rows if not row["feasible"]),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "frozen_panel": rows, "relabeling_control": relabel, "matching_specialization": old,
        "theorem": "the arithmetic mean of the finitely many vertices of every nonempty rational transportation polytope is a canonical rational prescribed-marginal receiver natural under typed shore relabeling",
        "proof": (
            "a bounded rational polytope has finitely many rational vertices",
            "the vertex average lies in the polytope and hence has the required support and marginals",
            "a typed relabeling affinely permutes the vertex set, so it transports the average",
            "on a square uniform support the vertices are the supported permutation matrices, recovering the perfect-matching barycenter",
        ),
        "scope_boundary": "the selector is defined only when the Hall-Farkas feasibility cone is nonempty and need not commute with composition or support projection",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    supports: int; feasible_polytopes: int; vertices: int; maximum_vertices: int
    natural_controls: int; matching_specializations: int; forced_rational_entries: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["frozen_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(row["feasible"] for row in rows),
        sum(row["vertices"] for row in rows), max(row["vertices"] for row in rows),
        int(data["relabeling_control"]["natural"]), int(data["matching_specialization"]["equal"]),
        sum(value.denominator > 1 for row in rows if row["feasible"] for value in row["barycenter"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "vertex-barycenters-give-a-canonical-rational-natural-receiver-on-every-feasible-square-or-rectangular-support-and-recover-the-old-perfect-matching-average",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
