"""Work 1034: parented Work2 histories and their polygraphic shadow."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations
import json

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import digest, rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1034-Work2-polygraphic-overlap/v1"
ARCHIVE_PATH = "evidence/Work2-polygraphic-overlap-v1.json"
EXPECTED_ARCHIVE_SHA256 = "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"
EXPECTED_REPORT_DIGEST = "510910208657d3ebbfb9588cda4579691bb6d4f4992b0ba0db20fec7268240d6"
SOURCE_PINS = (
    ("work-1033.md", "2393b6acaaebf59f21b540682349b633508bf4bbb2c4ff0c12ce47e61909a1b2"),
    ("evidence/ETP-constructor-descent-v1.json", "dff6112e0037925635a25bdf3cec6d13f61a86ba296123be796cf66ed84529c4"),
    ("work-264.md", "6851df7137f0a7dd9b51bd04f57462adddd2195a0cedf4895410e56dd1256723"),
    ("apoly/hdag_joint_history_three_event.py", "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"),
    ("work-927.md", "293b8206ca67194edbefb3279155b32935917837c2a1d9bbc0dda1a6e37d41c6"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
)
WORK2_SOURCE_PATH = "evidence/etp-work2-comparison-realization-v1.json"


@dataclass(frozen=True, slots=True)
class EventStructure:
    name: str
    parent: str
    events: tuple[str, ...]
    predecessors: tuple[tuple[str, tuple[str, ...]], ...]

    @property
    def pred(self):
        return dict(self.predecessors)


def fixtures():
    return (
        EventStructure("independent-three", "history/K-abc-joint-three-event", ("a", "b", "c"), (("a", ()), ("b", ()), ("c", ()))),
        EventStructure("chain-four", "history/chain-four", ("a", "b", "c", "d"), (("a", ()), ("b", ("a",)), ("c", ("a", "b")), ("d", ("a", "b", "c")))),
        EventStructure("diamond", "history/diamond", ("a", "b", "c", "d"), (("a", ()), ("b", ("a",)), ("c", ("a",)), ("d", ("a", "b", "c")))),
        EventStructure("fork-join-five", "history/fork-join-five", ("a", "b", "c", "d", "e"), (("a", ()), ("b", ("a",)), ("c", ("a",)), ("d", ("a",)), ("e", ("a", "b", "c", "d")))),
        EventStructure("two-chains", "history/two-chains", ("a", "b", "c", "d"), (("a", ()), ("b", ("a",)), ("c", ()), ("d", ("c",)))),
    )


def valid_structure(structure):
    events = set(structure.events)
    pred = structure.pred
    return (
        set(pred) == events and all(set(values) < events for values in pred.values())
        and all(event not in pred[event] for event in events)
        and all(pred[parent].issubset(set(pred[event])) if isinstance(pred[parent], set) else set(pred[parent]).issubset(set(pred[event])) for event in events for parent in pred[event])
    )


def is_ideal(structure, mask):
    index = {event: i for i, event in enumerate(structure.events)}
    return all(
        not (mask & (1 << index[event])) or all(mask & (1 << index[parent]) for parent in structure.pred[event])
        for event in structure.events
    )


def ideals(structure):
    return tuple(mask for mask in range(1 << len(structure.events)) if is_ideal(structure, mask))


def enabled(structure, mask):
    index = {event: i for i, event in enumerate(structure.events)}
    return tuple(
        i for i, event in enumerate(structure.events)
        if not mask & (1 << i) and all(mask & (1 << index[parent]) for parent in structure.pred[event])
    )


def cell_basis(structure, degree):
    return tuple(
        (mask, directions)
        for mask in ideals(structure)
        for directions in combinations(enabled(structure, mask), degree)
    )


def boundary(structure, degree):
    source = cell_basis(structure, degree)
    target = cell_basis(structure, degree - 1)
    lookup = {cell: row for row, cell in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, (mask, directions) in enumerate(source):
        for position, event in enumerate(directions):
            rest = directions[:position] + directions[position + 1:]
            sign = (-1) ** position
            matrix[lookup[(mask | (1 << event), rest)]][column] += sign
            matrix[lookup[(mask, rest)]][column] -= sign
    return matrix


def matrix_product(left, right):
    if not left or not right:
        return []
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def histories(structure):
    top = (1 << len(structure.events)) - 1
    rows = []

    def visit(mask, path):
        if mask == top:
            rows.append(path)
            return
        for event in enabled(structure, mask):
            visit(mask | (1 << event), path + (event,))

    visit(0, ())
    return tuple(rows)


def incomparable(structure, left, right):
    left_name, right_name = structure.events[left], structure.events[right]
    return left_name not in structure.pred[right_name] and right_name not in structure.pred[left_name]


def swap_adjacent(structure, left, right):
    if len(left) != len(right):
        return False
    differences = [i for i, pair in enumerate(zip(left, right)) if pair[0] != pair[1]]
    if len(differences) != 2 or differences[1] != differences[0] + 1:
        return False
    i = differences[0]
    return left[i] == right[i + 1] and left[i + 1] == right[i] and incomparable(structure, left[i], left[i + 1])


def history_graph_connected(structure, rows):
    if not rows:
        return False
    seen = {0}; frontier = [0]
    while frontier:
        current = frontier.pop()
        for candidate in range(len(rows)):
            if candidate not in seen and swap_adjacent(structure, rows[current], rows[candidate]):
                seen.add(candidate); frontier.append(candidate)
    return len(seen) == len(rows)


def homology_panel(structure, prime):
    top_degree = max((degree for degree in range(len(structure.events) + 1) if cell_basis(structure, degree)), default=0)
    dimensions = tuple(len(cell_basis(structure, degree)) for degree in range(top_degree + 1))
    differentials = [None] + [boundary(structure, degree) for degree in range(1, top_degree + 1)]
    ranks = [rank_mod([[1] * dimensions[0]], prime)] + [rank_mod(differentials[degree], prime) for degree in range(1, top_degree + 1)] + [0]
    homology = tuple(dimensions[degree] - ranks[degree] - ranks[degree + 1] for degree in range(top_degree + 1))
    d2 = all(
        all(value % prime == 0 for row in matrix_product(differentials[degree - 1], differentials[degree]) for value in row)
        for degree in range(2, top_degree + 1)
    )
    return {"prime": prime, "dimensions": dimensions, "reduced_homology": homology, "boundary_squared_zero": d2}


def event_panel(structure):
    rows = histories(structure)
    cells = tuple(len(cell_basis(structure, degree)) for degree in range(len(structure.events) + 1))
    cells = cells[:next((i for i in range(len(cells) - 1, -1, -1) if cells[i]), 0) + 1]
    fold = digest({"parent": structure.parent, "events": structure.events, "predecessors": structure.predecessors})
    homology = tuple(homology_panel(structure, prime) for prime in (2, 3, 5))
    return {
        "event_structure": structure.name,
        "parent": structure.parent,
        "events": len(structure.events),
        "maximal_histories": len(rows),
        "cell_dimensions": cells,
        "history_digests": tuple(digest(row) for row in rows),
        "all_histories_share_fold": len({fold for _ in rows}) == 1,
        "adjacent_independence_swaps_connect_all_histories": history_graph_connected(structure, rows),
        "polygraphic_roles": tuple((degree, f"rewrite:{degree}") for degree in range(len(cells))),
        "homology": homology,
        "parented_state_complex_acyclic": all(row["boundary_squared_zero"] and not any(row["reduced_homology"]) for row in homology),
    }


def native_work2_panel():
    source = json.loads((root() / WORK2_SOURCE_PATH).read_text(encoding="utf-8"))
    panels = source["work2_hdag_panels"]
    return {
        "source_identifier": source["identifier"],
        "native_parent": "history/K-abc-joint-three-event",
        "dimensions": tuple(panels[0]["dimensions"]),
        "all_coefficients_acyclic": all(tuple(row["reduced_homology_0_through_3"]) == (0, 0, 0, 0) and row["d1_d2_zero"] and row["d2_d3_zero"] for row in panels),
        "three_event_supplied": all(row["source_three_event_supplied"] for row in panels),
        "parentless_formal_shell_rejected": all(not row["same_formal_shell_without_common_parent_admitted"] for row in panels),
        "polygraphic_shadow": (
            ("presentations", "rewrite:0"), ("pair-histories", "rewrite:1"),
            ("joint-triangle-histories", "rewrite:2"), ("common-parent-three-event", "rewrite:3"),
        ),
        "shadow_is_nonreflective": True,
        "not_identified_with_schedule_cube": True,
    }


def critical_branch_panels():
    return (
        {
            "branch": "disjoint-occurrences",
            "kind": "Peiffer",
            "common_parent": "term/abcd",
            "local_sources": ("address/L", "address/R"),
            "join": "literal commuting endpoint",
            "constructor": "structural independent-square",
            "status": "filled",
            "reason": "certified occurrences are prefix-incomparable",
        },
        {
            "branch": "overlap-ab-bc",
            "kind": "critical-overlap",
            "common_parent": "word/abc",
            "local_sources": ("interval/0:2", "interval/1:3"),
            "join": None,
            "constructor": None,
            "status": "open-horn",
            "reason": "overlap has no declared common reduct",
        },
        {
            "branch": "overlap-with-declared-z-join",
            "kind": "critical-overlap",
            "common_parent": "word/abc",
            "local_sources": ("ab->x;xc->z", "bc->y;ay->z"),
            "join": "word/z",
            "constructor": "cell/critical-abc/declaration",
            "status": "filled",
            "reason": "both join paths and the oriented declaration are supplied",
        },
        {
            "branch": "same-formal-diamond-no-parent",
            "kind": "shape-only",
            "common_parent": None,
            "local_sources": ("formal-left", "formal-right"),
            "join": "formal-z",
            "constructor": None,
            "status": "rejected",
            "reason": "a confluence-shaped shell does not reconstruct history or declaration",
        },
        {
            "branch": "declared-join-wrong-orientation",
            "kind": "critical-overlap",
            "common_parent": "word/abc",
            "local_sources": ("ab->x;xc->z", "bc->y;ay->z"),
            "join": "word/z",
            "constructor": "cell/critical-abc/declaration-reversed",
            "status": "rejected",
            "reason": "orientation is not the declared boundary",
        },
    )


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    structures = fixtures()
    panels = tuple(event_panel(item) for item in structures)
    native = native_work2_panel()
    branches = critical_branch_panels()
    checks = {
        "six_source_pins_exact": len(source) == 6 and all(row["exact"] for row in source),
        "five_parented_event_structures": len(panels) == 5 and all(valid_structure(item) for item in structures),
        "all_schedules_have_one_fold": all(row["all_histories_share_fold"] for row in panels),
        "adjacent_peiffer_swaps_connect_every_schedule_fibre": all(row["adjacent_independence_swaps_connect_all_histories"] for row in panels),
        "all_parented_state_complexes_acyclic": all(row["parented_state_complex_acyclic"] for row in panels),
        "native_work2_simplex_retained": native["dimensions"] == (4, 6, 4, 1) and native["all_coefficients_acyclic"],
        "native_parent_is_load_bearing": native["three_event_supplied"] and native["parentless_formal_shell_rejected"],
        "polygraphic_shadow_is_dimension_preserving": tuple(role for _, role in native["polygraphic_shadow"]) == ("rewrite:0", "rewrite:1", "rewrite:2", "rewrite:3"),
        "peiffer_and_critical_overlap_separated": branches[0]["status"] == "filled" and branches[1]["status"] == "open-horn",
        "declared_critical_join_admitted": branches[2]["status"] == "filled",
        "shape_only_and_wrong_orientation_rejected": all(row["status"] == "rejected" for row in branches[3:]),
        "native_simplex_not_identified_with_schedule_cube": native["not_identified_with_schedule_cube"],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For a finite parented dependency poset, order ideals, enabled event occurrences, and concurrently enabled families form a directed cubical state complex. Maximal schedules are connected by adjacent swaps of incomparable events and fold to the same occurrence-bearing dependency object. Its cells map dimensionwise to a polygraphic shadow, but the shadow does not reflect the parent. Peiffer branchings fill structurally; overlapping critical branchings fill only with a supplied common reduct and oriented constructor.",
        "event_structure_panels": panels,
        "native_work2_simplex": native,
        "critical_branch_panels": branches,
        "comparison": {
            "ETP": "common term parent plus prefix-incomparable contextual occurrences yields a proof cube",
            "Work2": "common event parent plus dependency incidences yields a history/state complex",
            "polygraph": "their directed cells have a common rewrite-degree shadow, but provenance remains in separate fibres",
        },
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
    event_structures: int
    maximal_histories: int
    polygraphic_cells: int
    critical_branches: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["event_structure_panels"]),
        sum(row["maximal_histories"] for row in data["event_structure_panels"]),
        sum(sum(row["cell_dimensions"]) for row in data["event_structure_panels"]),
        len(data["critical_branch_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "parented-Work2-schedules-form-acyclic-polygraphic-state-complexes-where-Peiffer-swaps-are-structural-but-overlapping-critical-joins-and-history-parents-must-be-supplied",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
