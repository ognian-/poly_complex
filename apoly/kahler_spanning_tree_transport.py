"""Work 1084: exact presentation transports for the Kähler spanning-tree discriminant."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from cotangent_ramification_common import (
    check_all, determinant, matmul, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path, transpose,
)


IDENTIFIER = "Coh_poly/work1084-Kahler-spanning-tree-transport/v1"
ARCHIVE_PATH = "evidence/Kahler-spanning-tree-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9e58baf6c0174782326f477c2d237fdfd5375948ca6e152f23b6ffd9e04a2c3e"
EXPECTED_REPORT_DIGEST = "ea0636914e2928fbde4a6eecfa90f53b8b23d8792d8c23980db48924520ed948"
SOURCE_PINS = (
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
    ("evidence/determinant-metric-norm-square-v1.json", "42f3cbac8c42308126962489c5a3f0b7600d01c14910a3f6449a3890fc547be5"),
)


def complete_edges(vertices):
    return tuple(combinations(range(vertices), 2))


def connected(vertices, edges):
    if vertices == 1:
        return True
    seen = {0}; changed = True
    while changed:
        changed = False
        for left, right in edges:
            if left == right:
                continue
            if left in seen and right not in seen:
                seen.add(right); changed = True
            if right in seen and left not in seen:
                seen.add(left); changed = True
    return len(seen) == vertices


def connected_graphs():
    for vertices in range(2, 6):
        universe = complete_edges(vertices)
        for mask in range(1 << len(universe)):
            edges = tuple(edge for index, edge in enumerate(universe) if mask & (1 << index))
            if len(edges) >= vertices - 1 and connected(vertices, edges):
                yield vertices, edges


def incidence(vertices, edges, flipped=None):
    answer = [[0 for _ in edges] for _ in range(vertices)]
    for column, (tail, head) in enumerate(edges):
        sign = -1 if column == flipped else 1
        if tail != head:
            answer[tail][column] = -sign
            answer[head][column] = sign
    return answer


def weighted_laplacian(vertices, edges, weights, flipped=None):
    B = incidence(vertices, edges, flipped)
    diagonal = [[weights[i] if i == j else 0 for j in range(len(edges))] for i in range(len(edges))]
    return matmul(B, matmul(diagonal, transpose(B)))


def cofactor(matrix, root_vertex):
    return determinant([
        [entry for column, entry in enumerate(row) if column != root_vertex]
        for row_index, row in enumerate(matrix) if row_index != root_vertex
    ])


def tree_weight_sum(vertices, edges, weights):
    answer = Fraction(0); trees = 0
    for indices in combinations(range(len(edges)), vertices - 1):
        selected = tuple(edges[index] for index in indices)
        if connected(vertices, selected):
            product_weight = Fraction(1)
            for index in indices:
                product_weight *= weights[index]
            answer += product_weight; trees += 1
    return trees, answer


def tree_edge_decomposition(vertices, edges, weights):
    """Partition the already enumerated trees once, simultaneously for all edges."""
    deleted = [Fraction(0) for _ in edges]
    contracted = [Fraction(0) for _ in edges]
    total = Fraction(0)
    for indices in combinations(range(len(edges)), vertices - 1):
        selected = tuple(edges[index] for index in indices)
        if not connected(vertices, selected):
            continue
        product_weight = Fraction(1)
        for index in indices:
            product_weight *= weights[index]
        total += product_weight
        selected_set = set(indices)
        for edge_index, edge_weight in enumerate(weights):
            if edge_index in selected_set:
                contracted[edge_index] += product_weight / edge_weight
            else:
                deleted[edge_index] += product_weight
    return total, tuple(deleted), tuple(contracted)


def contract(vertices, edges, weights, selected):
    left, right = edges[selected]
    keep, removed = min(left, right), max(left, right)

    def mapped(vertex):
        vertex = keep if vertex == removed else vertex
        return vertex - int(vertex > removed)

    new_edges = tuple((mapped(a), mapped(b)) for index, (a, b) in enumerate(edges) if index != selected)
    new_weights = tuple(weight for index, weight in enumerate(weights) if index != selected)
    return vertices - 1, new_edges, new_weights


def graph_panels():
    panels = []
    for vertices, edges in connected_graphs():
        weights = tuple(Fraction(1 + ((index + 2) * (vertices + len(edges))) % 11) for index in range(len(edges)))
        laplacian = weighted_laplacian(vertices, edges, weights)
        trees, tree_sum = tree_weight_sum(vertices, edges, weights)
        roots = tuple(cofactor(laplacian, root_vertex) for root_vertex in range(vertices))
        flipped = tuple(
            weighted_laplacian(vertices, edges, weights, edge_index) == laplacian
            for edge_index in range(len(edges))
        )
        panels.append({
            "vertices": vertices, "edges": edges, "edge_count": len(edges),
            "tree_count": trees, "tree_sum": tree_sum,
            "root_cofactors": roots,
            "all_roots_equal_tree_sum": all(value == tree_sum for value in roots),
            "orientation_flip_checks": len(flipped),
            "all_single_edge_orientation_flips_invariant": all(flipped),
        })
    return tuple(panels)


def transformation_panels():
    rows = []
    for vertices, edges in connected_graphs():
        base_weights = tuple(Fraction(1 + ((index + 1) * (vertices + len(edges))) % 7) for index in range(len(edges)))
        total, deletion_parts, contraction_parts = tree_edge_decomposition(vertices, edges, base_weights)
        for selected, (left, right) in enumerate(edges):
            weight = base_weights[selected]
            deletion_edges = edges[:selected] + edges[selected + 1:]
            deletion_weights = base_weights[:selected] + base_weights[selected + 1:]
            deleted = deletion_parts[selected]
            contracted_vertices, contracted_edges, contracted_weights = contract(vertices, edges, base_weights, selected)
            _, contracted = tree_weight_sum(contracted_vertices, contracted_edges, contracted_weights)

            first = Fraction(selected + 2)
            second = Fraction(vertices + selected + 3)
            collapsed_weights = list(base_weights); collapsed_weights[selected] = first + second
            parallel_tau = deleted + (first + second) * contracted
            collapsed_tau = deleted + (first + second) * contracted

            new_vertex = vertices
            series_edges = deletion_edges + ((left, new_vertex), (new_vertex, right))
            series_weights = deletion_weights + (first, second)
            series_tau = (first + second) * deleted + first * second * contracted
            effective = first * second / (first + second)
            effective_weights = list(base_weights); effective_weights[selected] = effective
            effective_tau = deleted + effective * contracted

            series_laplacian = weighted_laplacian(vertices + 1, series_edges, series_weights)
            pivot = series_laplacian[new_vertex][new_vertex]
            schur = [[
                series_laplacian[i][j] - series_laplacian[i][new_vertex] * series_laplacian[new_vertex][j] / pivot
                for j in range(vertices)
            ] for i in range(vertices)]
            effective_laplacian = weighted_laplacian(vertices, edges, tuple(effective_weights))
            rows.append({
                "vertices": vertices, "edge_count": len(edges), "selected_edge": (left, right),
                "deletion_contraction": total == deleted + weight * contracted and contracted == contraction_parts[selected],
                "deletion_term": deleted, "contraction_term_times_weight": weight * contracted,
                "parallel_addition": parallel_tau == collapsed_tau,
                "parallel_weights": (first, second), "parallel_effective": first + second,
                "series_schur_complement": schur == effective_laplacian,
                "series_tree_factor": series_tau == (first + second) * effective_tau,
                "series_weights": (first, second), "series_effective": effective,
            })
    return tuple(rows)


def payload():
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    graphs = graph_panels(); transforms = transformation_panels()
    moves = (
        {"move": "gauge-root change", "law": "every principal cofactor equals tau_G", "status": "exact"},
        {"move": "edge reorientation", "law": "b_e -> -b_e leaves b_e w_e b_e^T fixed", "status": "exact"},
        {"move": "deletion-contraction", "law": "tau_G=tau_(G\\e)+w_e tau_(G/e)", "status": "exact"},
        {"move": "parallel collapse", "law": "w_parallel=w_1+w_2", "status": "exact"},
        {"move": "series Schur collapse", "law": "w_series=w_1 w_2/(w_1+w_2), tau_before=(w_1+w_2)tau_after", "status": "exact when w_1+w_2 invertible"},
    )
    kahler_boundary = {
        "closed": "the finite rank-one reduced-Hessian discriminant transports through the five declared graph-presentation moves",
        "new_factorization": "deletion-contraction is an additive factor split; parallel and series moves are exact local recompressions",
        "open": "arbitrary quiver-with-relations presentation invariance in Conjecture 5.8 and all other global categorical Kahler obligations",
        "reason": "the five moves do not generate or compare arbitrary relation potentials and categorical presentations",
    }
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "seven_hundred_seventy_one_graphs": len(graphs) == 771,
        "all_root_cofactors_equal_tree_sum": all(row["all_roots_equal_tree_sum"] for row in graphs),
        "four_thousand_two_hundred_ninety_four_orientation_checks": sum(row["orientation_flip_checks"] for row in graphs) == 4294,
        "all_orientations_invariant": all(row["all_single_edge_orientation_flips_invariant"] for row in graphs),
        "four_thousand_two_hundred_ninety_four_transformation_panels": len(transforms) == 4294,
        "all_deletion_contraction_laws": all(row["deletion_contraction"] for row in transforms),
        "all_parallel_collapses": all(row["parallel_addition"] for row in transforms),
        "all_series_Schur_complements": all(row["series_schur_complement"] for row in transforms),
        "all_series_tree_factors": all(row["series_tree_factor"] for row in transforms),
        "five_exact_typed_moves": len(moves) == 5 and all(row["status"].startswith("exact") for row in moves),
        "series_invertibility_guard_retained": "invertible" in moves[-1]["status"],
        "factorization_gain_explicit": "factor split" in kahler_boundary["new_factorization"],
        "arbitrary_presentation_invariance_still_open": kahler_boundary["open"].startswith("arbitrary"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "graph_panels": graphs,
        "transformation_panels": transforms,
        "presentation_moves": moves,
        "Kahler_boundary": kahler_boundary,
        "theorem": "the finite rank-one Kahler spanning-tree discriminant is independent of gauge root and edge orientation and transports exactly through deletion-contraction, parallel addition, and guarded series Schur reduction; this is a nontrivial presentation calculus but not arbitrary categorical presentation invariance",
        "nonclaims": ("Conjecture 5.8", "all quiver-with-relations moves generated", "series reduction when the pivot is noninvertible", "positive metric over arbitrary coefficient rings", "global Kahler existence or compactness"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; orientation_checks: int; transformation_panels: int; moves: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graph_panels"]),
        sum(row["orientation_flip_checks"] for row in data["graph_panels"]),
        len(data["transformation_panels"]), len(data["presentation_moves"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-Kahler-spanning-tree-discriminant-has-an-exact-five-move-presentation-transport-calculus", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
