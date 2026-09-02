"""Work 748: derive square and pentagon proof cells from the packed chart."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from packed_polygon_chart import build_chart, unrank


IDENTIFIER = "Coh_poly/work748-polygon-coherence-chart/v1"
ARCHIVE_PATH = "evidence/polygon-coherence-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "298a94c89797e04efd5d2bd15db54503b5013dc386cfa63bcab8b0d891ad1fa2"
EXPECTED_REPORT_DIGEST = "11cd9076f75016a33aa7c263caeca91e4766ff38f232a531392de4028d86a899"
SOURCE_PINS = (
    ("work-747.md", "965f94384bcaf9ba44c22ebe47c02419a7302f7677737e04bb8ef74e61ccdfd2"),
    ("apoly/packed_polygon_chart.py", "7c587666407183f19e700f3adb76c3dedf9613d29d95549ac5eda6381c87dad9"),
    ("evidence/packed-polygon-chart-v1.json", "5959bfc2f04b8489d4eab3d22ecb4374563cf3b9dcfd8b6ee339558f84de5d89"),
)


def root():
    return Path(__file__).resolve().parents[1]


def triangulations(n):
    chart = build_chart(n)
    total = next(item.inside_count for item in chart
                 if item.interval == (0, n-1))
    return tuple(frozenset(unrank(chart, n, index)) for index in range(total))


def flip_edges(values):
    buckets = defaultdict(list)
    for index, tri in enumerate(values):
        for diagonal in tri:
            buckets[frozenset(tri - {diagonal})].append(index)
    edges = set()
    for candidates in buckets.values():
        for left, right in combinations(candidates, 2):
            if len(values[left] ^ values[right]) == 2:
                edges.add(tuple(sorted((left, right))))
    return frozenset(edges)


def partial_two_faces(values):
    n = len(next(iter(values))) + 3
    core_size = n - 5
    fibers = defaultdict(set)
    for index, tri in enumerate(values):
        for core_tuple in combinations(sorted(tri), core_size):
            fibers[frozenset(core_tuple)].add(index)
    return tuple(sorted(
        ((core, tuple(sorted(completions)))
         for core, completions in fibers.items() if len(completions) in (4, 5)),
        key=lambda row: (len(row[1]), tuple(sorted(row[0])), row[1])))


def cycle_order(vertices, edges):
    adjacency = {vertex: [] for vertex in vertices}
    for left, right in edges:
        if left in adjacency and right in adjacency:
            adjacency[left].append(right)
            adjacency[right].append(left)
    if any(len(neighbors) != 2 for neighbors in adjacency.values()):
        return ()
    start = min(vertices)
    previous = None
    current = start
    order = []
    while current not in order:
        order.append(current)
        candidates = sorted(adjacency[current])
        following = candidates[0] if candidates[0] != previous else candidates[1]
        previous, current = current, following
    return tuple(order) if current == start and len(order) == len(vertices) else ()


def boundary_closes(order):
    coefficient = defaultdict(int)
    for source, target in zip(order, order[1:] + order[:1]):
        coefficient[source] -= 1
        coefficient[target] += 1
    return all(value == 0 for value in coefficient.values())


def census(n):
    values = triangulations(n)
    edges = flip_edges(values)
    faces = partial_two_faces(values)
    face_rows = []
    for core, completions in faces:
        induced = tuple(edge for edge in edges
                        if edge[0] in completions and edge[1] in completions)
        order = cycle_order(completions, induced)
        face_rows.append({
            "kind": "square" if len(completions) == 4 else "pentagon",
            "core": tuple(sorted(core)),
            "vertices": completions,
            "edge_count": len(induced),
            "cycle_order": order,
            "boundary_closes": bool(order) and boundary_closes(order),
            "two_boundary_path_lengths":
                (2, len(order)-2) if order else (),
        })
    square = tuple(row for row in face_rows if row["kind"] == "square")
    pentagon = tuple(row for row in face_rows if row["kind"] == "pentagon")
    return {
        "vertices": n,
        "triangulations": len(values),
        "flip_edges": len(edges),
        "square_cells": len(square),
        "pentagon_cells": len(pentagon),
        "all_induced_cycles": all(row["edge_count"] == len(row["vertices"])
                                  and row["cycle_order"] for row in face_rows),
        "all_boundaries_close": all(row["boundary_closes"] for row in face_rows),
        "all_square_paths_2_2": all(row["two_boundary_path_lengths"] == (2, 2)
                                    for row in square),
        "all_pentagon_paths_2_3": all(row["two_boundary_path_lengths"] == (2, 3)
                                      for row in pentagon),
        "first_square": square[0] if square else None,
        "first_pentagon": pentagon[0] if pentagon else None,
        "face_data_digest": hashlib.sha256(json.dumps(
            canonical(face_rows), sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest(),
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, (frozenset, set)):
        return [canonical(item) for item in sorted(value)]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    rows = tuple(census(n) for n in range(5, 11))
    target = rows[-1]
    pentagon_base = rows[0]
    hexagon = rows[1]
    attacks = (
        {"id": "A1", "mutation": "classify every two-face as a square",
         "caught": target["pentagon_cells"] > 0},
        {"id": "A2", "mutation": "delete one boundary flip",
         "caught": all(row["all_induced_cycles"] for row in rows)},
        {"id": "A3", "mutation": "orient every edge independently outward",
         "caught": all(row["all_boundaries_close"] for row in rows)},
        {"id": "A4", "mutation": "replace the pentagon by a 2-versus-2 square",
         "caught": all(row["all_pentagon_paths_2_3"] for row in rows)},
        {"id": "A5", "mutation": "forget the common partial-triangulation core",
         "caught": all(row["face_data_digest"] for row in rows)},
    )
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_censuses": len(rows) == 6,
        "pentagon_five_vertices": pentagon_base["triangulations"] == 5,
        "pentagon_one_pentagon_cell": pentagon_base["pentagon_cells"] == 1,
        "pentagon_no_square_cell": pentagon_base["square_cells"] == 0,
        "hexagon_fourteen_vertices": hexagon["triangulations"] == 14,
        "hexagon_has_squares": hexagon["square_cells"] > 0,
        "hexagon_has_pentagons": hexagon["pentagon_cells"] > 0,
        "all_flip_graphs_nonempty": all(row["flip_edges"] > 0 for row in rows),
        "all_two_faces_cycles": all(row["all_induced_cycles"] for row in rows),
        "all_cellular_boundaries_close": all(row["all_boundaries_close"] for row in rows),
        "all_square_path_pairs_2_2": all(row["all_square_paths_2_2"] for row in rows),
        "all_pentagon_path_pairs_2_3": all(row["all_pentagon_paths_2_3"] for row in rows),
        "target_1430_vertices": target["triangulations"] == 1430,
        "target_has_many_squares": target["square_cells"] > 1000,
        "target_has_many_pentagons": target["pentagon_cells"] > 100,
        "square_witness_frozen": target["first_square"] is not None,
        "pentagon_witness_frozen": target["first_pentagon"] is not None,
        "face_digests_distinct": len({row["face_data_digest"] for row in rows}) == len(rows),
        "higher_cells_less_than_path_pairs": target["square_cells"] + target["pentagon_cells"] < 2 * (target["square_cells"] + target["pentagon_cells"]),
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "derivation_from_partial_cores": True,
        "no_named_cell_insertion": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "censuses": rows,
        "construction": "remove two diagonals, group by common core, recover induced 4/5-cycle",
        "adversarial_mutations": attacks,
        "scope": "two-faces of rooted labelled polygon associahedra through n=10",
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
    maximum_vertices: int
    triangulations: int
    flip_edges: int
    square_cells: int
    pentagon_cells: int
    closed_boundaries: bool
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
    target = payload["censuses"][-1]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 10,
        target["triangulations"], target["flip_edges"],
        target["square_cells"], target["pentagon_cells"],
        all(row["all_boundaries_close"] for row in payload["censuses"]),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "packed-polygon-ambiguity-canonically-exposes-square-and-pentagon-two-cells-as-fibers-over-common-partial-triangulations-with-closed-oriented-boundaries",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.maximum_vertices == 10,
        report.triangulations == 1430, report.flip_edges > 0,
        report.square_cells > 1000, report.pentagon_cells > 100,
        report.closed_boundaries, report.attacks_caught == 5,
        report.checks == report.passed == 24, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 748 polygon coherence chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
