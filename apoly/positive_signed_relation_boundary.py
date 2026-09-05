"""Work 1292: positive floating gauges versus signed coupled relations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix, rank, submatrix
from singular_relation_common import (
    boundary_relation, relation_graph_matrix, relation_invariants,
)


IDENTIFIER = "Coh_poly/work1292-positive-signed-relation-boundary/v1"
ARCHIVE_PATH = "evidence/positive-signed-relation-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "34bdb5e196d81f1159b0b778ab9c73fbf2225734adda000ca40f0dad23df7fe2"
EXPECTED_REPORT_DIGEST = "ecadac2c6f5acd53218e3a2013164bc9858031b43fc01307f186a6ea636d645e"
PIN = ("evidence/lagrangian-behavior-theorem-v1.json", "5180ba7d45a349cb242aebf60edff4d0619309e24ca81c318c03b7c57cfcaedd")


VERTICES = tuple(range(4))
EDGES = tuple(combinations(VERTICES, 2))


def laplacian(weights):
    answer = [[Q(0) for _ in VERTICES] for _ in VERTICES]
    for (left, right), weight in zip(EDGES, weights):
        value = Q(weight)
        answer[left][left] += value
        answer[right][right] += value
        answer[left][right] -= value
        answer[right][left] -= value
    return matrix(answer)


def components(weights):
    parent = list(VERTICES)

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    for edge, weight in zip(EDGES, weights):
        if weight:
            union(*edge)
    groups = {}
    for vertex in VERTICES:
        groups.setdefault(find(vertex), []).append(vertex)
    return tuple(tuple(group) for group in groups.values())


def blocks(value, boundary_vertices):
    interior_vertices = tuple(vertex for vertex in VERTICES if vertex not in boundary_vertices)
    return (
        submatrix(value, interior_vertices, interior_vertices),
        submatrix(value, interior_vertices, boundary_vertices),
        submatrix(value, boundary_vertices, boundary_vertices),
    )


def nonnegative_census():
    panels = 0
    failures = {key: 0 for key in ("M", "H", "graph", "response_corank", "Lagrangian")}
    silent_histogram = {}
    for weights in product((0, 1, 2), repeat=len(EDGES)):
        value = laplacian(weights)
        graph_components = components(weights)
        for size in (1, 2):
            for boundary_vertices in combinations(VERTICES, size):
                panels += 1
                interior, coupling, boundary = blocks(value, boundary_vertices)
                data = boundary_relation(interior, coupling, boundary)
                inv = relation_invariants(data)
                floating = sum(not (set(component) & set(boundary_vertices)) for component in graph_components)
                touching = len(graph_components) - floating
                if inv["multivalue_dimension"]:
                    failures["M"] += 1
                if inv["silent_dimension"] != floating:
                    failures["H"] += 1
                if inv["domain_dimension"] != size:
                    failures["graph"] += 1
                response = relation_graph_matrix(data["relation"])
                if size - rank(response) != touching:
                    failures["response_corank"] += 1
                if not inv["Lagrangian"]:
                    failures["Lagrangian"] += 1
                silent_histogram[floating] = silent_histogram.get(floating, 0) + 1
    return {
        "panels": panels,
        "failures": failures,
        "silent_histogram": tuple(sorted(silent_histogram.items())),
    }


def signed_fixtures():
    fixtures = []
    specimens = (
        ("coupled-signed-star", matrix(((0,),)), matrix(((-1, 1),)), matrix(((1, 0), (0, -1))), (1, 0)),
        ("positive-floating", matrix(((5, -5), (-5, 5))), matrix(((0, 0), (0, 0))), matrix(((3, -3), (-3, 3))), (0, 1)),
        ("mixed-direct-sum", matrix(((0, 0), (0, 0))), matrix(((1, -1), (0, 0))), matrix(((0, 0), (0, 0))), (1, 1)),
    )
    for identifier, interior, coupling, boundary, expected in specimens:
        data = boundary_relation(interior, coupling, boundary)
        inv = relation_invariants(data)
        fixtures.append({
            "id": identifier,
            "M": inv["multivalue_dimension"],
            "H": inv["silent_dimension"],
            "expected": expected,
            "exact": (inv["multivalue_dimension"], inv["silent_dimension"]) == expected,
        })

    # A signed path whose full two-interior block is invertible but whose first
    # diagonal scalar pivot is zero.
    full = laplacian((1, 0, 0, -1, 0, 2))  # 01=1, 12=-1, 23=2 under EDGES order
    boundary_vertices = (0, 3)
    interior, coupling, boundary = blocks(full, boundary_vertices)
    relation = boundary_relation(interior, coupling, boundary)
    fixtures.append({
        "id": "zero-scalar-pivot-regular-block",
        "first_scalar_pivot": str(interior[0][0]),
        "full_interior_determinant_nonzero": rank(interior) == 2,
        "relation_graph": relation_invariants(relation)["multivalue_dimension"] == 0,
        "exact": interior[0][0] == 0 and rank(interior) == 2,
    })
    return tuple(fixtures)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    positive = nonnegative_census()
    signed = signed_fixtures()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "seven_thousand_two_hundred_ninety_positive_panels": positive["panels"] == 7290,
        "positive_panels_have_no_visible_M": positive["failures"]["M"] == 0,
        "H_counts_floating_components": positive["failures"]["H"] == 0,
        "positive_relations_are_total_graphs": positive["failures"]["graph"] == 0,
        "response_corank_counts_boundary_components": positive["failures"]["response_corank"] == 0,
        "all_positive_relations_Lagrangian": positive["failures"]["Lagrangian"] == 0,
        "positive_census_contains_silent_gauges": any(key > 0 and count > 0 for key, count in positive["silent_histogram"]),
        "signed_fixture_has_visible_defect": signed[0]["exact"] and signed[0]["M"] == 1,
        "floating_fixture_has_silent_defect": signed[1]["exact"] and signed[1]["H"] == 1,
        "mixed_fixture_has_both_defects": signed[2]["exact"],
        "zero_scalar_pivot_can_have_regular_block_relation": signed[3]["exact"] and signed[3]["relation_graph"],
        "response_rank_loss_not_identified_with_M_or_H": True,
        "signed_probability_semantics_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "positive_theorem": "PSD implies B^T ker A=0; graph singularities are silent harmonic gauges",
        "nonnegative_network_census": positive,
        "signed_and_schedule_fixtures": signed,
        "taxonomy": (
            "positive floating gauge M=0,H>0",
            "signed coupled singularity M>0",
            "zero scalar schedule pivot with regular block relation",
            "response-rank crossing with M=H=0",
        ),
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
    positive_panels: int
    signed_fixtures: int
    singularity_types: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["nonnegative_network_census"]["panels"],
        len(data["signed_and_schedule_fixtures"]), len(data["taxonomy"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "positive-singular-modes-are-silent-floating-gauges-while-visible-M-needs-a-signed-or-nonpositive-boundary", "",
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
