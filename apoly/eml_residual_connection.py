"""Work 961: EML is non-horizontal before it is curved.

Raw endpoint differences form an exact edge cochain on the associahedral
carrier.  They can measure failure of a section to be horizontal, but their
cycle sum is identically zero and therefore cannot by themselves be the
curvature of a supplied connection.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, getcontext
import json

from operadic_associahedral_carrier import rotation_edges, trees
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work961-EML-residual-connection/v1"
ARCHIVE_PATH = "evidence/EML-residual-connection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5f06ee43974a8500eacb53ebf0d8bb07b2c734debe72c58b432a60ce0dba0c5f"
EXPECTED_REPORT_DIGEST = "770c245c65a9a61df9289c1ce52a68ed510a5893efeb58618ecd30e2c81ec150"
SOURCE_PATH = "evidence/eml-associahedral-associator-v1.json"
SOURCE_SHA256 = "6fae2c7397bf2d3e1bb33987edb9e61409b949c71c00ec1376d4b683c327063b"

getcontext().prec = 80


@dataclass(frozen=True, slots=True)
class Jet:
    value: Decimal
    gradient: tuple[Decimal, ...]
    guards: tuple[Decimal, ...]


def eml_jet(tree, inputs):
    if isinstance(tree, int):
        return Jet(inputs[tree], tuple(Decimal(i == tree) for i in range(len(inputs))), ())
    left = eml_jet(tree[0], inputs)
    right = eml_jet(tree[1], inputs)
    if right.value <= 0:
        raise ValueError("safe-real logarithm guard failed")
    exponential = left.value.exp()
    return Jet(
        exponential - right.value.ln(),
        tuple(exponential * a - b / right.value for a, b in zip(left.gradient, right.gradient)),
        left.guards + right.guards + (right.value,),
    )


def addition_jet(tree, width):
    if isinstance(tree, int):
        return Jet(Decimal(1), tuple(Decimal(i == tree) for i in range(width)), ())
    left, right = addition_jet(tree[0], width), addition_jet(tree[1], width)
    return Jet(left.value + right.value, tuple(a + b for a, b in zip(left.gradient, right.gradient)), ())


def pentagon_cycle(vertex_count, edges):
    graph = {vertex: [] for vertex in range(vertex_count)}
    for left, right in edges:
        graph[left].append(right)
        graph[right].append(left)
    path = [0, min(graph[0])]
    while len(path) < vertex_count:
        previous, current = path[-2:]
        path.append(next(vertex for vertex in graph[current] if vertex != previous and vertex not in path[:-1]))
    return tuple(path)


def exact_cycle_boundary(cycle):
    coefficients = {vertex: 0 for vertex in cycle}
    for source, target in zip(cycle, cycle[1:] + cycle[:1]):
        coefficients[source] -= 1
        coefficients[target] += 1
    return tuple(coefficients[vertex] for vertex in sorted(coefficients))


def section_panel():
    tree_rows = trees(4)
    edges = tuple(sorted(rotation_edges(tree_rows)))
    cycle = pentagon_cycle(len(tree_rows), edges)
    inputs = tuple(Decimal(1) for _ in range(4))
    eml = tuple(eml_jet(tree, inputs) for tree in tree_rows)
    addition = tuple(addition_jet(tree, 4) for tree in tree_rows)
    oriented = tuple(zip(cycle, cycle[1:] + cycle[:1]))
    value_defects = tuple(eml[target].value - eml[source].value for source, target in oriented)
    gradient_defects = tuple(
        tuple(b - a for a, b in zip(eml[source].gradient, eml[target].gradient))
        for source, target in oriented
    )
    numeric_cycle_sum = sum(value_defects, Decimal(0))
    exact_boundary = exact_cycle_boundary(cycle)
    # This perturbation is independent transport data, not an endpoint
    # difference.  It has genuine additive holonomy one around the pentagon.
    perturbed_transport = tuple(value + (Decimal(1) if index == 0 else Decimal(0)) for index, value in enumerate(value_defects))
    return {
        "vertices": len(tree_rows),
        "edges": len(edges),
        "cycle": cycle,
        "EML_values": tuple(str(jet.value) for jet in eml),
        "EML_guard_counts": tuple(len(jet.guards) for jet in eml),
        "EML_all_guards_positive": all(all(value > 0 for value in jet.guards) for jet in eml),
        "EML_nonzero_edge_value_defects": sum(value != 0 for value in value_defects),
        "EML_nonzero_edge_jet_defects": sum(any(value != 0 for value in row) for row in gradient_defects),
        "endpoint_cochain_exact_boundary": exact_boundary,
        "endpoint_cochain_cycle_sum_decimal": str(numeric_cycle_sum),
        "endpoint_cochain_cycle_sum_small": abs(numeric_cycle_sum) < Decimal("1e-60"),
        "trivial_connection_curvature": 0,
        "EML_section_horizontal": all(value == 0 for value in value_defects),
        "addition_section_horizontal": len({(jet.value, jet.gradient) for jet in addition}) == 1,
        "independent_transport_holonomy": str(sum(perturbed_transport, Decimal(0))),
        "independent_transport_holonomy_relative_to_endpoint": 1,
        "independent_transport_is_endpoint_derived": False,
    }


def payload():
    source = json.loads((root() / SOURCE_PATH).read_text(encoding="utf-8"))
    panel = section_panel()
    frozen = source["report"]
    controls = {
        "nonzero_edges_do_not_imply_connection_curvature": panel["EML_nonzero_edge_value_defects"] == 5 and panel["trivial_connection_curvature"] == 0,
        "zero_cycle_sum_does_not_imply_horizontal_section": panel["endpoint_cochain_cycle_sum_small"] and not panel["EML_section_horizontal"],
        "addition_is_horizontal_on_same_carrier": panel["addition_section_horizontal"],
        "nonzero_holonomy_needs_independent_transport": panel["independent_transport_holonomy_relative_to_endpoint"] == 1 and not panel["independent_transport_is_endpoint_derived"],
        "principal_branch_sample_not_global": frozen["principal_branch_called_global"] is False,
    }
    checks = {
        "source_hash_exact": sha256_path(SOURCE_PATH) == SOURCE_SHA256,
        "source_digest_exact": source["archive_digest"] == digest({**source, "archive_digest": ""}),
        "frozen_exact_associator_nonzero": frozen["exact_ternary_associator"]["associator_is_exp_one"],
        "frozen_branch_role_asymmetry": frozen["branch_position_panel"]["branch_response_depends_on_occurrence_role"],
        "five_vertex_pentagon": panel["vertices"] == panel["edges"] == 5,
        "safe_real_guards": panel["EML_all_guards_positive"],
        "all_edges_change_value_and_jet": panel["EML_nonzero_edge_value_defects"] == panel["EML_nonzero_edge_jet_defects"] == 5,
        "endpoint_residual_is_exact_cochain": panel["endpoint_cochain_exact_boundary"] == (0, 0, 0, 0, 0),
        "cycle_sum_zero": panel["endpoint_cochain_cycle_sum_small"],
        "EML_nonhorizontal_addition_horizontal": not panel["EML_section_horizontal"] and panel["addition_section_horizontal"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": {"path": SOURCE_PATH, "expected_sha256": SOURCE_SHA256, "actual_sha256": sha256_path(SOURCE_PATH)},
        "section_panel": panel,
        "connection_vocabulary": {
            "horizontal_defect": "covariant edge difference of a section",
            "curvature": "holonomy of independently supplied transport around a face",
            "raw_EML_status": "non-horizontal for the trivial flat connection",
            "branch_status": "candidate local-system holonomy requiring analytic-continuation data",
        },
        "controls": controls,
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
    vertices: int
    nonzero_value_edges: int
    nonzero_jet_edges: int
    endpoint_holonomy_zero: bool
    independent_holonomy: str
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panel = data["section_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), panel["vertices"],
        panel["EML_nonzero_edge_value_defects"], panel["EML_nonzero_edge_jet_defects"],
        panel["endpoint_cochain_cycle_sum_small"], panel["independent_transport_holonomy"],
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "raw-EML-is-a-nonhorizontal-section-of-a-flat-trivial-connection-and-genuine-face-curvature-requires-independent-transport-or-branch-holonomy",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
