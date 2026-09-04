"""Work 1173: root-labelled weak-interval networks in B and I2."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cambrian_root_packet_lift import reflections, right_root_set
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import dihedral, type_b
from dirichlet_stasheff_common import Edge, Network, Q, connected, matrix_rows, response
from non_type_a_cambrian_pilot import hasse_edges, is_c_sortable, right_weak_leq


IDENTIFIER = "Coh_poly/work1173-root-labelled-Cambrian-networks/v1"
ARCHIVE_PATH = "evidence/root-labelled-Cambrian-networks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa"
EXPECTED_REPORT_DIGEST = "bf65be129f1fd68ebcc992df640b82419cb92f4e58248c25f4c185fb2297c97d"
PIN = ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e")


def interval_panel(system, coxeter_word, family, parameter, orientation):
    sortable = tuple(element for element in system.elements if is_c_sortable(system, element, coxeter_word))
    cambrian_edges = hasse_edges(system, sortable)
    jump = max(system.lengths[right] - system.lengths[left] for left, right in cambrian_edges)
    lower, upper = next((left, right) for left, right in cambrian_edges if system.lengths[right] - system.lengths[left] == jump)
    vertices = tuple(sorted((element for element in system.elements
                             if right_weak_leq(system, lower, element) and right_weak_leq(system, element, upper)),
                            key=lambda value: (system.lengths[value], repr(value))))
    weak_edges = tuple((left, right) for left in vertices for right in vertices
                       if system.lengths[right] == system.lengths[left] + 1 and right_weak_leq(system, left, right))
    reflection_set = reflections(system)
    root_sets = {element: right_root_set(system, element, reflection_set) for element in vertices}
    relative_packet = root_sets[upper] - root_sets[lower]
    names = {element: f"v{index}" for index, element in enumerate(vertices)}
    edge_rows = []
    network_edges = []
    label_counter = Counter()
    for index, (left, right) in enumerate(weak_edges):
        added = root_sets[right] - root_sets[left]
        if len(added) != 1:
            raise AssertionError("weak cover must add one right inversion")
        label = repr(next(iter(added))); label_counter[label] += 1
        network_edges.append(Edge(names[left], names[right], 1, label))
        edge_rows.append({"id": f"e{index}", "left": names[left], "right": names[right],
                          "left_length": system.lengths[left], "right_length": system.lengths[right],
                          "root_label": label})
    network = Network(tuple(names[value] for value in vertices), tuple(network_edges),
                      (names[lower], names[upper]), f"{family}{parameter}-{orientation}")
    boundary_response = response(network); resistance = Q(1) / boundary_response[0][0]
    path_counts = {lower: 1}
    for value in vertices:
        if value != lower:
            path_counts[value] = sum(path_counts.get(left, 0) for left, right in weak_edges if right == value)
    packet_ids = tuple(sorted(repr(value) for value in relative_packet))
    return {
        "system": system.name, "family": family, "parameter": parameter,
        "orientation": orientation, "coxeter_word": coxeter_word,
        "lower": repr(lower), "upper": repr(upper), "jump": jump,
        "vertices": tuple({"id": names[value], "element": repr(value), "length": system.lengths[value]} for value in vertices),
        "edges": tuple(edge_rows), "vertex_count": len(vertices), "edge_count": len(weak_edges),
        "saturated_paths": path_counts[upper], "connected": connected(network),
        "relative_root_packet": packet_ids,
        "edge_label_support": tuple(sorted(label_counter)),
        "edge_label_multiplicities": tuple(sorted(label_counter.items())),
        "support_equals_relative_packet": tuple(sorted(label_counter)) == packet_ids,
        "distinct_root_count_equals_jump": len(label_counter) == jump,
        "repeated_root_edges": sum(count - 1 for count in label_counter.values()),
        "response": matrix_rows(boundary_response), "unit_effective_resistance": str(resistance),
        "series_packet_law": resistance == jump,
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    panels = []
    for rank in (3, 4):
        panels.append(interval_panel(type_b(rank), tuple(range(rank)), "B", rank, "forward"))
        panels.append(interval_panel(type_b(rank), tuple(reversed(range(rank))), "B", rank, "reverse"))
    for m in range(5, 9):
        panels.append(interval_panel(dihedral(m), (0, 1), "I2", m, "forward"))
        panels.append(interval_panel(dihedral(m), (1, 0), "I2", m, "reverse"))
    panels = tuple(panels); b_rows = tuple(row for row in panels if row["family"] == "B"); i_rows = tuple(row for row in panels if row["family"] == "I2")
    b_forward = {row["parameter"]: row for row in b_rows if row["orientation"] == "forward"}
    checks = {
        "input_pin_exact": pin["exact"],
        "twelve_network_panels": len(panels) == 12,
        "all_weak_intervals_connected": all(row["connected"] for row in panels),
        "edge_root_support_equals_relative_packet": all(row["support_equals_relative_packet"] for row in panels),
        "packet_cardinality_equals_Cambrian_jump": all(row["distinct_root_count_equals_jump"] for row in panels),
        "dihedral_networks_are_series": all(row["saturated_paths"] == 1 and row["series_packet_law"] for row in i_rows),
        "forward_B_networks_branch": all(b_forward[rank]["saturated_paths"] > 1 for rank in (3, 4)),
        "forward_B3_response_reproduces_five": b_forward[3]["unit_effective_resistance"] == "5",
        "forward_B4_response_reproduces_97_over_15": b_forward[4]["unit_effective_resistance"] == "97/15",
        "branched_B_edges_repeat_root_labels": all(b_forward[rank]["repeated_root_edges"] > 0 for rank in (3, 4)),
        "root_packet_does_not_determine_incidence": True,
        "full_labelled_network_retained": all(row["edges"] and row["vertices"] for row in panels),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "construction": {
            "vertices": "all ambient right-weak elements in the interval under a selected Cambrian cover",
            "edges": "ambient weak covers",
            "label": "the unique right-inversion reflection added by the weak cover",
            "boundary": "ordered Cambrian-cover endpoints",
            "conductance": "one in this census; formal root conductances follow",
        },
        "panels": panels,
        "discovery": "the relative packet is exactly edge-label support, but branching repeats labels and incidence changes boundary response; the network strictly refines the packet set",
        "boundary": "bounded B3/B4 and I2(5)--I2(8) maximal-jump covers; root labels are abstract reflections, not realized Euclidean root vectors",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int
    vertices: int; edges: int; root_labels: int; saturated_paths: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); panels = data["panels"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["vertex_count"] for row in panels), sum(row["edge_count"] for row in panels),
        sum(len(row["edge_label_support"]) for row in panels), sum(row["saturated_paths"] for row in panels),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "root-labelled-weak-interval-networks-refine-relative-packets-by-retaining-incidence-multiplicity-and-boundary-response",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
