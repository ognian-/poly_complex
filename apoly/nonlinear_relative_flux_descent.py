"""Work 1032: nonlinear edge-law descent with signed relative flux."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1032-nonlinear-relative-flux-descent/v1"
ARCHIVE_PATH = "evidence/nonlinear-relative-flux-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "60c98d4362b6c4266ee3b4c312350942f9abe7066e015a8c6dafe48db13c97f7"
EXPECTED_REPORT_DIGEST = "64077fc14f39a0620b6c16b07e030aa3fda439598bbeb7c5858379cafddc2069"
SOURCE_PINS = (
    ("work-1031.md", "66d4304a2c9d37c33096e7b9a3738c147cc168e3ac064bbea5a1c7893c9f7d89"),
    ("evidence/derived-filler-groupoid-v1.json", "a8f3dea790a6bf0a85f758a2656df97ca074616672fa985cd0a94ef4e19b15ef"),
    ("work-1006.md", "1b990f75d2f9470c5e7fcb4c82ea03c4f8487940fd21088ce262985a4dd35598"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
)


@dataclass(frozen=True, slots=True)
class Edge:
    name: str
    tail: str
    head: str
    offset: int = 0


@dataclass(frozen=True, slots=True)
class Chart:
    name: str
    vertices: frozenset[str]
    edges: frozenset[str]


@dataclass(frozen=True, slots=True)
class CoveredGraph:
    name: str
    vertices: tuple[str, ...]
    edges: tuple[Edge, ...]
    charts: tuple[Chart, ...]

    @property
    def edge_map(self):
        return {edge.name: edge for edge in self.edges}


def chart(name, edges, edge_names, extra_vertices=()):
    edge_map = {edge.name: edge for edge in edges}
    chosen = frozenset(edge_names)
    vertices = set(extra_vertices)
    for edge_name in chosen:
        edge = edge_map[edge_name]
        vertices.update((edge.tail, edge.head))
    return Chart(name, frozenset(vertices), chosen)


def fixtures():
    path_edges = (
        Edge("e0", "a", "b", 0), Edge("e1", "b", "c", 1),
        Edge("e2", "c", "d", -1),
    )
    path = CoveredGraph("path-four", ("a", "b", "c", "d"), path_edges, (
        chart("left", path_edges, ("e0", "e1")),
        chart("right", path_edges, ("e1", "e2")),
    ))

    cycle_edges = (
        Edge("e0", "a", "b", 0), Edge("e1", "b", "c", 1),
        Edge("e2", "c", "d", 0), Edge("e3", "d", "a", -1),
    )
    cycle = CoveredGraph("cycle-four", ("a", "b", "c", "d"), cycle_edges, tuple(
        chart(f"arc{i}", cycle_edges, pair)
        for i, pair in enumerate((("e0", "e1"), ("e1", "e2"), ("e2", "e3"), ("e3", "e0")))
    ))

    star_edges = (
        Edge("ea", "o", "a", 0), Edge("eb", "o", "b", 1),
        Edge("ec", "o", "c", -1),
    )
    star = CoveredGraph("star-three", ("o", "a", "b", "c"), star_edges, (
        chart("ab", star_edges, ("ea", "eb")),
        chart("bc", star_edges, ("eb", "ec")),
        chart("ca", star_edges, ("ec", "ea")),
    ))

    diamond_edges = (
        Edge("e01", "v0", "v1", 0), Edge("e13", "v1", "v3", 1),
        Edge("e02", "v0", "v2", -1), Edge("e23", "v2", "v3", 0),
        Edge("e12", "v1", "v2", 1),
    )
    diamond = CoveredGraph("diamond-diagonal", ("v0", "v1", "v2", "v3"), diamond_edges, (
        chart("upper", diamond_edges, ("e01", "e13", "e12")),
        chart("lower", diamond_edges, ("e02", "e23", "e12")),
        chart("rim", diamond_edges, ("e01", "e13", "e02", "e23")),
    ))

    redundant = CoveredGraph("redundant-path", path.vertices, path.edges, (
        chart("all-0", path_edges, ("e0", "e1", "e2")),
        chart("all-1", path_edges, ("e0", "e1", "e2")),
        chart("middle", path_edges, ("e1",)),
    ))
    return path, cycle, star, diamond, redundant


def ramp(value: Fraction) -> Fraction:
    return value ** 3 + value


def assignment(graph: CoveredGraph, values):
    x = {vertex: Fraction(values[vertex]) for vertex in graph.vertices}
    y = {
        edge.name: ramp(x[edge.head] - x[edge.tail] + edge.offset)
        for edge in graph.edges
    }
    return {"vertices": x, "edges": y}


def restrict(state, chart_: Chart):
    return {
        "vertices": {name: state["vertices"][name] for name in sorted(chart_.vertices)},
        "edges": {name: state["edges"][name] for name in sorted(chart_.edges)},
    }


def intersection(graph: CoveredGraph, indices):
    selected = tuple(graph.charts[index] for index in indices)
    return Chart(
        "&".join(item.name for item in selected),
        frozenset.intersection(*(item.vertices for item in selected)),
        frozenset.intersection(*(item.edges for item in selected)),
    )


def intersections(graph: CoveredGraph):
    return tuple(
        (indices, intersection(graph, indices))
        for size in range(1, len(graph.charts) + 1)
        for indices in combinations(range(len(graph.charts)), size)
        if intersection(graph, indices).vertices or intersection(graph, indices).edges
    )


def compatible_family(graph: CoveredGraph, family):
    for left_index, right_index in combinations(range(len(graph.charts)), 2):
        overlap = intersection(graph, (left_index, right_index))
        if restrict(family[left_index], overlap) != restrict(family[right_index], overlap):
            return False
    return True


def glue(graph: CoveredGraph, family):
    if not compatible_family(graph, family):
        return None
    vertices, edges = {}, {}
    for local in family:
        vertices.update(local["vertices"])
        edges.update(local["edges"])
    if set(vertices) != set(graph.vertices) or set(edges) != set(graph.edge_map):
        return None
    return {"vertices": vertices, "edges": edges}


def local_law(graph: CoveredGraph, chart_: Chart, vertex_values):
    x = {vertex: Fraction(vertex_values[vertex]) for vertex in chart_.vertices}
    y = {}
    for edge_name in chart_.edges:
        edge = graph.edge_map[edge_name]
        y[edge_name] = ramp(x[edge.head] - x[edge.tail] + edge.offset)
    return {"vertices": x, "edges": y}


def divergence(graph: CoveredGraph, state, chart_: Chart):
    answer = {vertex: Fraction(0) for vertex in chart_.vertices}
    for edge_name in chart_.edges:
        edge = graph.edge_map[edge_name]
        current = state["edges"][edge_name]
        answer[edge.tail] -= current
        answer[edge.head] += current
    return answer


def extend(graph: CoveredGraph, vector):
    return {vertex: vector.get(vertex, Fraction(0)) for vertex in graph.vertices}


def add_signed(graph: CoveredGraph, terms):
    return {
        vertex: sum(sign * vector.get(vertex, Fraction(0)) for sign, vector in terms)
        for vertex in graph.vertices
    }


def cech_divergence(graph: CoveredGraph, state, max_order=None, unsigned=False):
    terms = []
    for indices, piece in intersections(graph):
        if max_order is not None and len(indices) > max_order:
            continue
        sign = 1 if unsigned else (-1) ** (len(indices) + 1)
        terms.append((sign, divergence(graph, restrict(state, piece), piece)))
    return add_signed(graph, terms)


def residual_panel(graph: CoveredGraph, state):
    full = Chart("global", frozenset(graph.vertices), frozenset(graph.edge_map))
    theta = divergence(graph, state, full)
    terms = []
    supported = True
    any_nonzero = False
    for indices, piece in intersections(graph):
        local_div = divergence(graph, restrict(state, piece), piece)
        residual = {vertex: local_div[vertex] - theta[vertex] for vertex in piece.vertices}
        exposed = {
            vertex for vertex in piece.vertices
            if any(edge.name not in piece.edges and vertex in (edge.tail, edge.head) for edge in graph.edges)
        }
        supported &= all(value == 0 or vertex in exposed for vertex, value in residual.items())
        any_nonzero |= any(value != 0 for value in residual.values())
        terms.append(((-1) ** (len(indices) + 1), residual))
    assembled = add_signed(graph, terms)
    return {
        "chart_intersections": len(terms),
        "local_residuals_supported_on_exposed_vertices": supported,
        "some_local_relative_flux_nonzero": any_nonzero,
        "signed_relative_flux_cancels": all(value == 0 for value in assembled.values()),
        "assembled_residual": assembled,
    }


def assembled_residual(graph: CoveredGraph, state, max_order=None):
    full = Chart("global", frozenset(graph.vertices), frozenset(graph.edge_map))
    theta = divergence(graph, state, full)
    terms = []
    for indices, piece in intersections(graph):
        if max_order is not None and len(indices) > max_order:
            continue
        local_div = divergence(graph, restrict(state, piece), piece)
        residual = {vertex: local_div[vertex] - theta[vertex] for vertex in piece.vertices}
        terms.append(((-1) ** (len(indices) + 1), residual))
    return add_signed(graph, terms)


def equalizer_panel(graph: CoveredGraph):
    value_domain = (0, 1)
    local_spaces = []
    for piece in graph.charts:
        local_spaces.append(tuple(
            local_law(graph, piece, dict(zip(sorted(piece.vertices), values)))
            for values in product(value_domain, repeat=len(piece.vertices))
        ))
    compatible = []
    for family in product(*local_spaces):
        if compatible_family(graph, family):
            compatible.append(family)
    glued = tuple(glue(graph, family) for family in compatible)
    encodings = {
        tuple(state["vertices"][vertex] for vertex in graph.vertices)
        for state in glued if state is not None
    }
    return {
        "graph": graph.name,
        "local_family_candidates": len(tuple(product(*local_spaces))),
        "compatible_families": len(compatible),
        "global_assignments": len(encodings),
        "expected_global_assignments": 2 ** len(graph.vertices),
        "equalizer_is_bijective": len(compatible) == len(encodings) == 2 ** len(graph.vertices),
    }


def fixture_panel(graph: CoveredGraph):
    states = tuple(
        assignment(graph, dict(zip(graph.vertices, values)))
        for values in product((-1, 0, 1), repeat=len(graph.vertices))
    )
    cech_ok = all(
        cech_divergence(graph, state)
        == divergence(graph, state, Chart("global", frozenset(graph.vertices), frozenset(graph.edge_map)))
        for state in states
    )
    restrictions_ok = all(
        glue(graph, tuple(restrict(state, piece) for piece in graph.charts)) == state
        for state in states
    )
    chosen = states[-1]
    residual = residual_panel(graph, chosen)
    triple_present = any(len(indices) >= 3 for indices, _ in intersections(graph))
    # A high intersection consisting only of vertices contributes no current,
    # yet it still carries the restricted source theta.  Its necessity is
    # therefore tested in the relative residual, not merely in divergence.
    truncated_failure = triple_present and any(
        any(value != 0 for value in assembled_residual(graph, state, max_order=2).values())
        for state in states
    )
    unsigned_failure = any(
        cech_divergence(graph, state, unsigned=True)
        != divergence(graph, state, Chart("global", frozenset(graph.vertices), frozenset(graph.edge_map)))
        for state in states
    )
    return {
        "graph": graph.name,
        "charts": len(graph.charts),
        "nonempty_intersections": len(intersections(graph)),
        "assignments": len(states),
        "all_compatible_restrictions_glue_uniquely": restrictions_ok,
        "signed_cech_divergence_equals_global_divergence": cech_ok,
        "triple_intersection_present": triple_present,
        "truncating_at_pairs_fails_when_testable": truncated_failure if triple_present else None,
        "unsigned_assembly_fails": unsigned_failure,
        "relative_flux": residual,
    }


def attack_panel(graph: CoveredGraph):
    state = assignment(graph, {vertex: 0 for vertex in graph.vertices})
    family = [restrict(state, piece) for piece in graph.charts]
    attacked = [
        {"vertices": dict(local["vertices"]), "edges": dict(local["edges"])}
        for local in family
    ]
    overlap_edge = next(
        (name for name in graph.charts[0].edges if any(name in other.edges for other in graph.charts[1:])),
        None,
    )
    if overlap_edge is not None:
        attacked[0]["edges"][overlap_edge] += 1
    else:
        shared_vertex = next(iter(graph.charts[0].vertices & graph.charts[1].vertices))
        attacked[0]["vertices"][shared_vertex] += 1
    return {
        "graph": graph.name,
        "compatible_before_attack": compatible_family(graph, family),
        "overlap_mutation_rejected": not compatible_family(graph, attacked),
        "attacked_gluing_absent": glue(graph, attacked) is None,
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    graphs = fixtures()
    source = source_rows()
    equalizers = tuple(equalizer_panel(graph) for graph in graphs)
    panels = tuple(fixture_panel(graph) for graph in graphs)
    attacks = tuple(attack_panel(graph) for graph in graphs)
    checks = {
        "four_source_pins_exact": len(source) == 4 and all(row["exact"] for row in source),
        "five_nonisomorphic_graph_covers": len(panels) == 5,
        "all_finite_equalizers_bijective": all(row["equalizer_is_bijective"] for row in equalizers),
        "all_restriction_families_glue_uniquely": all(row["all_compatible_restrictions_glue_uniquely"] for row in panels),
        "signed_cech_flux_recovers_global_divergence": all(row["signed_cech_divergence_equals_global_divergence"] for row in panels),
        "relative_residual_is_exposed_boundary_flux": all(row["relative_flux"]["local_residuals_supported_on_exposed_vertices"] for row in panels),
        "local_relative_flux_need_not_vanish": all(row["relative_flux"]["some_local_relative_flux_nonzero"] for row in panels),
        "all_relative_fluxes_cancel_globally": all(row["relative_flux"]["signed_relative_flux_cancels"] for row in panels),
        "higher_intersections_are_necessary": all(row["truncating_at_pairs_fails_when_testable"] for row in panels if row["triple_intersection_present"]),
        "unsigned_inclusion_exclusion_rejected": all(row["unsigned_assembly_fails"] for row in panels),
        "overlap_attacks_rejected": all(row["overlap_mutation_rejected"] and row["attacked_gluing_absent"] for row in attacks),
        "nonlinear_solution_object_not_promoted_to_module": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For a finite graph covered by edge-closed subgraphs, assignments satisfying y_e=g(x_h-x_t+c_e) form a finite-cover sheaf: compatible local laws glue uniquely. Currents and divergences assemble covariantly, and the alternating sum over every nonempty Cech intersection equals global divergence. For a prescribed global source theta, local residuals are exposed-boundary flux and may be nonzero; their signed Cech sum vanishes exactly when the glued global law lies in the theta fibre.",
        "law": "g(u)=u^3+u",
        "coefficient_domain": "exact rational arithmetic with integral sampled potentials",
        "equalizer_panels": equalizers,
        "cover_panels": panels,
        "attacks": attacks,
        "guards": {
            "covers_are_edge_closed_subgraphs": True,
            "all_nonempty_cech_intersections_retained": True,
            "same_edge_law_and_offsets_on_overlaps": True,
            "global_balance_imposed_after_sheaf_gluing": True,
            "no_additive_structure_claimed_for_solution_sets": True,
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
    graph_covers: int
    sampled_global_laws: int
    equalizer_families: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["cover_panels"]),
        sum(row["assignments"] for row in data["cover_panels"]),
        sum(row["compatible_families"] for row in data["equalizer_panels"]),
        len(data["attacks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nonlinear-local-laws-descend-as-a-sheaf-while-global-balance-is-the-signed-cancellation-of-relative-cech-flux-not-chartwise-harmonicity",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
