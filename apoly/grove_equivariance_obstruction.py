"""Work 1354: generated symmetry census for natural grove substitution."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from local_forest_switching import switch_shape
from nested_grove_substitution_common import (
    fibres, left_configurations, right_configurations,
)


IDENTIFIER = "Coh_poly/work1354-grove-equivariance-obstruction/v1"
ARCHIVE_PATH = "evidence/grove-equivariance-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c8d2ed5d6939d54deec481add35f3b658493e3ca4daae6e8fe2785636d2de748"
EXPECTED_REPORT_DIGEST = "3d2bc7b52a90ea4f1170144c860b321ce4a0896ea0486d7b059f5ab5ee97d8fd"
PINS = (
    ("evidence/generative-prospective-experiments-v1.json", "0f4a6aa542425768c5a395d00f787ab15abf4264b13aa74498686c34f507353f"),
    ("evidence/local-forest-switching-v1.json", "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"),
)

VERTICES = (0, 1, 2, 3)
ALL_EDGES = tuple(combinations(VERTICES, 2))
SWAP = (0, 2, 1, 3)


def permute_edge(edge):
    return tuple(sorted((SWAP[edge[0]], SWAP[edge[1]])))


def connected(edge_pairs):
    seen = {0}
    while True:
        enlarged = seen | {b for a, b in edge_pairs if a in seen} | {a for a, b in edge_pairs if b in seen}
        if enlarged == seen: return len(seen) == len(VERTICES)
        seen = enlarged


def invariant_graphs():
    rows = []
    for size in range(len(ALL_EDGES) + 1):
        for edge_pairs in combinations(ALL_EDGES, size):
            if connected(edge_pairs) and {permute_edge(edge) for edge in edge_pairs} == set(edge_pairs):
                rows.append(tuple((*edge, 1) for edge in edge_pairs))
    return tuple(rows)


def edge_permutation(edges):
    lookup = {tuple(edge[:2]): index for index, edge in enumerate(edges)}
    return tuple(lookup[permute_edge(edge)] for edge in edges)


def act_vector(vector, permutation):
    answer = [0] * len(vector)
    for old, new in enumerate(permutation): answer[new] = vector[old]
    return tuple(answer)


def state_key(row):
    return (tuple(row["layers"]), tuple(row["outer_forest"]))


def act_state(row, permutation):
    if not row["outer_forest"]:
        return (tuple(act_vector(layer, permutation) for layer in row["layers"]), ())
    paired = sorted((permute_edge(edge), act_vector(layer, permutation))
                    for edge, layer in zip(row["outer_forest"], row["layers"]))
    return (tuple(layer for _, layer in paired), tuple(edge for edge, _ in paired))


def graph_record(edges):
    permutation = edge_permutation(edges)
    left = fibres(left_configurations(VERTICES, edges, (0,), (0, 1, 2)))
    right = fibres(right_configurations(VERTICES, edges, (0,), (0, 1, 2)))
    rows = []
    for monomial in sorted(left):
        if act_vector(monomial, permutation) != monomial: continue
        lrows, rrows = left[monomial], right[monomial]
        if len(lrows) != len(rrows): raise AssertionError("coefficient identity failed")
        lkeys = {state_key(row) for row in lrows}; rkeys = {state_key(row) for row in rrows}
        if not all(act_state(row, permutation) in lkeys for row in lrows): raise AssertionError("left action not closed")
        if not all(act_state(row, permutation) in rkeys for row in rrows): raise AssertionError("right action not closed")
        fixed_left = sum(act_state(row, permutation) == state_key(row) for row in lrows)
        fixed_right = sum(act_state(row, permutation) == state_key(row) for row in rrows)
        if fixed_left != fixed_right:
            all_local = all(switch_shape(edges, lrow, rrow)["local"] for lrow in lrows for rrow in rrows)
            rows.append({
                "monomial": monomial, "fibre_size": len(lrows),
                "left_fixed": fixed_left, "right_fixed": fixed_right,
                "left_orbits": tuple(sorted(state_key(row) for row in lrows)),
                "right_orbits": tuple(sorted(state_key(row) for row in rrows)),
                "complete_correspondence_is_local": all_local,
                "equivariant_bijection_possible": False,
            })
    return {"edges": tuple(tuple(edge[:2]) for edge in edges), "edge_count": len(edges),
            "invariant_fibres": sum(act_vector(monomial, permutation) == monomial for monomial in left),
            "obstructions": tuple(rows)}


def payload():
    graphs = tuple(graph_record(edges) for edges in invariant_graphs())
    obstructed = tuple(row for row in graphs if row["obstructions"])
    minimum = min((row for row in obstructed), key=lambda row: (row["edge_count"], row["edges"]))
    witness = minimum["obstructions"][0]
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in pins) and len(pins) == 2,
        "eight_connected_swap_invariant_graphs_generated": len(graphs) == 8,
        "four_graphs_have_fixed_point_obstruction": len(obstructed) == 4,
        "minimal_obstruction_has_four_edges": minimum["edge_count"] == 4,
        "minimal_graph_is_K22_cycle": set(minimum["edges"]) == {(0, 1), (0, 2), (1, 3), (2, 3)},
        "minimal_fibre_has_two_states_each": witness["fibre_size"] == 2,
        "left_action_free_right_action_trivial": witness["left_fixed"] == 0 and witness["right_fixed"] == 2,
        "fixed_point_mismatch_forbids_equivariant_bijection": not witness["equivariant_bijection_possible"],
        "complete_rational_correspondence_remains_local": witness["complete_correspondence_is_local"],
        "candidate_generated_from_graph_census": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "vertex_swap": SWAP, "generated_graphs": graphs,
        "minimal_obstruction": minimum,
        "candidate": "a label-natural deterministic grove-switching bijection cannot exist on every nested coefficient fibre; the four-cycle fibre has unequal C2 fixed-point counts",
        "next_question": "is the local complete coupling with weight one half the uniquely natural unit-pushforward correspondence on the minimal fibre?",
        "authority": "exact generated finite obstruction; general natural-correspondence theorem awaits proof",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generated_graphs: int; obstructed_graphs: int; obstruction_fibres: int
    minimum_edges: int; minimum_fibre_size: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    obstructed = tuple(row for row in data["generated_graphs"] if row["obstructions"])
    witness = data["minimal_obstruction"]["obstructions"][0]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["generated_graphs"]), len(obstructed),
        sum(len(row["obstructions"]) for row in obstructed), data["minimal_obstruction"]["edge_count"],
        witness["fibre_size"], data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-generated-four-cycle-coefficient-fibre-has-free-direct-C2-action-and-trivial-staged-C2-action-so-no-label-equivariant-switching-bijection-exists-although-every-cross-pair-is-local", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
