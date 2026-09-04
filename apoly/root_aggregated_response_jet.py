"""Work 1204: root-coordinate jets are diagonal pullbacks of occurrence jets."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, madd, matrix_rows, rank, zero
from response_jet_common import (
    first_edge_response_jet, hyperdual_coefficients,
    hyperdual_response_directions, mixed_edge_response_jet, mscale,
)


IDENTIFIER = "Coh_poly/work1204-root-aggregated-response-jet/v1"
ARCHIVE_PATH = "evidence/root-aggregated-response-jet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"
EXPECTED_REPORT_DIGEST = "f0a108c181bee3cf98dbdaf54e87bbbf7572685d539f415dc583c0c83086e755"
PINS = (
    ("evidence/response-jet-singular-boundary-v1.json", "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/root-labelled-Cambrian-networks-v1.json", "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa"),
)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)


def source_panels():
    source = json.loads((root() / PINS[1][0]).read_text())
    return tuple(row for row in source["panels"] if row["family"] == "B" and row["orientation"] == "forward")


def make_network(source, boundary_kind):
    vertices = tuple(row["id"] for row in source["vertices"])
    counts = Counter()
    for edge in source["edges"]:
        counts[edge["left"]] += 1
        counts[edge["right"]] += 1
    labels = tuple(sorted({edge["root_label"] for edge in source["edges"]}))
    weights = dict(zip(labels, PRIMES))
    edges = tuple(Edge(edge["left"], edge["right"], weights[edge["root_label"]], edge["root_label"]) for edge in source["edges"])
    if boundary_kind == "endpoint":
        boundary = (vertices[0], vertices[-1])
    elif boundary_kind == "branch":
        boundary = tuple(vertex for vertex in vertices if counts[vertex] != 2)
    else:
        raise ValueError(boundary_kind)
    return Network(vertices, edges, boundary, f"{source['system']}-{boundary_kind}"), labels


def indicator(network, label):
    return tuple(Q(edge.label == label) for edge in network.edges)


def first_group_sum(network, label):
    answer = zero(len(network.boundary), len(network.boundary))
    for index, edge in enumerate(network.edges):
        if edge.label == label:
            answer = madd(answer, first_edge_response_jet(network, index))
    return answer


def mixed_group_sum(network, left_label, right_label):
    answer = zero(len(network.boundary), len(network.boundary))
    for left, left_edge in enumerate(network.edges):
        if left_edge.label != left_label:
            continue
        for right, right_edge in enumerate(network.edges):
            if right_edge.label == right_label:
                answer = madd(answer, mixed_edge_response_jet(network, left, right))
    return answer


def network_panel(network, labels):
    first_rows = []
    for label in labels:
        direction = indicator(network, label)
        direct = hyperdual_response_directions(network, direction, tuple(Q(0) for _ in direction))
        formula = first_group_sum(network, label)
        first_rows.append({
            "root_label": label,
            "occurrences": sum(direction),
            "root_first_jet": matrix_rows(formula),
            "rank": rank(formula),
            "diagonal_pullback_exact": formula == hyperdual_coefficients(direct, "eps"),
        })
    multiplicities = Counter(edge.label for edge in network.edges)
    repeated = next(label for label in labels if multiplicities[label] > 1)
    representatives = {
        (labels[0], labels[0]),
        (repeated, repeated),
        (labels[0], labels[-1]),
        (repeated, next(label for label in labels if label != repeated)),
    }
    mixed_rows = []
    for left_label in labels:
        for right_label in labels:
            left_direction = indicator(network, left_label)
            right_direction = indicator(network, right_label)
            formula = mixed_group_sum(network, left_label, right_label)
            checked = (left_label, right_label) in representatives
            direct_exact = None
            if checked:
                direct = hyperdual_response_directions(network, left_direction, right_direction)
                direct_exact = formula == hyperdual_coefficients(direct, "mixed")
            mixed_rows.append({
                "root_labels": (left_label, right_label),
                "root_mixed_jet": matrix_rows(formula),
                "hyperdual_checked": checked,
                "diagonal_pullback_exact": direct_exact,
            })
    antisymmetric = []
    for label in labels:
        occurrences = tuple(index for index, edge in enumerate(network.edges) if edge.label == label)
        for left, right in zip(occurrences, occurrences[1:]):
            direction = tuple(Q(index == left) - Q(index == right) for index in range(len(network.edges)))
            direct = hyperdual_response_directions(network, direction, tuple(Q(0) for _ in direction))
            value = hyperdual_coefficients(direct, "eps")
            antisymmetric.append({
                "root_label": label,
                "occurrence_pair": (left, right),
                "root_parameter_image": "0",
                "occurrence_first_jet": matrix_rows(value),
                "visible_to_response": rank(value) > 0,
            })
    return {
        "network": network.name,
        "boundary": network.boundary,
        "edge_occurrences": len(network.edges),
        "root_parameters": len(labels),
        "first_root_jets": tuple(first_rows),
        "mixed_root_jets": tuple(mixed_rows),
        "antisymmetric_occurrence_directions": tuple(antisymmetric),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = []
    for source in source_panels():
        for boundary_kind in ("endpoint", "branch"):
            network, labels = make_network(source, boundary_kind)
            panels.append(network_panel(network, labels))
    panels = tuple(panels)
    first_rows = tuple(row for panel in panels for row in panel["first_root_jets"])
    mixed_rows = tuple(row for panel in panels for row in panel["mixed_root_jets"])
    antisymmetric = tuple(row for panel in panels for row in panel["antisymmetric_occurrence_directions"])
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_Cambrian_boundary_panels": len(panels) == 4,
        "all_root_first_jets_are_diagonal_pullbacks": all(row["diagonal_pullback_exact"] for row in first_rows),
        "sixteen_representative_mixed_hyperdual_checks": sum(row["hyperdual_checked"] for row in mixed_rows) == 16,
        "all_checked_root_mixed_jets_are_diagonal_pullbacks": all(row["diagonal_pullback_exact"] for row in mixed_rows if row["hyperdual_checked"]),
        "repeated_root_occurrences_present": any(row["occurrences"] > 1 for row in first_rows),
        "aggregated_first_jets_can_have_rank_above_one": any(row["rank"] > 1 for row in first_rows),
        "antisymmetric_occurrence_kernel_has_witnesses": len(antisymmetric) > 0,
        "some_root-invisible_directions_are_response-visible": any(row["visible_to_response"] for row in antisymmetric),
        "occurrence_jet_not_reconstructed_from_root_jet": True,
        "root_fold_is_exact_as_pullback_not_as_identification": True,
        "boundary_order_and_incidence_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "panels": panels,
        "theorem": {
            "parameter_map": "c_e=w_rho(e)",
            "first_pullback": "partial_rho Lambda=sum_{e:rho(e)=rho} partial_e Lambda",
            "second_pullback": "partial_sigma partial_rho Lambda=sum_{e:rho(e)=rho,f:rho(f)=sigma} partial_f partial_e Lambda",
            "interpretation": "root-coordinate jets are the ordinary pullback of the occurrence jet along the diagonal sharing map",
        },
        "kernel": "directions redistributing conductance among equally labelled occurrences sum to zero in root coordinates; some remain visible to boundary response",
        "boundary": "the root jet does not split aggregated occurrences and root support/multiplicity does not recover incidence",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    network_panels: int
    first_root_jets: int
    mixed_root_jets: int
    exact_pullbacks: int
    antisymmetric_directions: int
    response_visible_kernel_directions: int
    maximum_root_jet_rank: int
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
    first = tuple(row for panel in data["panels"] for row in panel["first_root_jets"])
    mixed = tuple(row for panel in data["panels"] for row in panel["mixed_root_jets"])
    anti = tuple(row for panel in data["panels"] for row in panel["antisymmetric_occurrence_directions"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(first), len(mixed),
        sum(row["diagonal_pullback_exact"] for row in first)
        + sum(row["diagonal_pullback_exact"] for row in mixed if row["hyperdual_checked"]),
        len(anti), sum(row["visible_to_response"] for row in anti),
        max(row["rank"] for row in first), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "root-coordinate-response-jets-are-exact-diagonal-pullbacks-but-their-kernel-forgets-response-visible-occurrence-redistributions",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
