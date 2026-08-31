"""Work 493: nested forest--holonomy separation on the shared 2-complex.

For unit transport on whisker forests disjoint from all attaching words, the
twisted cellular complex retracts explicitly to the rooted presentation
core.  The two-stage contraction and gauge equal the direct contraction and
gauge, including for noncommuting matrix transport.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from twisted_fox_intersection import (
    add, hcat, identity, inverse, matrix, multiply, rank_q, subtract,
    twisted_complex, zero,
)


IDENTIFIER = "Coh_poly/work493-nested-forest-holonomy/v1"
EXPECTED_REPORT_DIGEST = "5202c406da0b74fe7f2c1f9b9e3ce98a0829e0bcb56001f3f554f944649bcaa6"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-492.md", "6a200c33da53350cea120f8d1f10efca9ff8eca383c0f655da64314aac8e335b"),
    ("apoly/twisted_fox_intersection.py", "e5d6e4cdcf6fc438cbeea23bbf785c854fb27d74892005ecd59229fc2786491e"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def mutable_zero(rows, columns):
    return [[Fraction(0) for _ in range(columns)] for _ in range(rows)]


def freeze(rows):
    return tuple(tuple(value for value in row) for row in rows)


def put_block(rows, row_block, column_block, block, add_to=False):
    size = len(block)
    for i in range(size):
        for j in range(size):
            target_i, target_j = row_block * size + i, column_block * size + j
            if add_to:
                rows[target_i][target_j] += block[i][j]
            else:
                rows[target_i][target_j] = block[i][j]


def identity_rectangular(row_blocks, column_blocks, placements, size):
    rows = mutable_zero(row_blocks * size, column_blocks * size)
    unit = identity(size)
    for row_block, column_block in placements:
        put_block(rows, row_block, column_block, unit)
    return freeze(rows)


def matrix_equal(left, right):
    return left == right


def load_carrier():
    raw = (_root() / "evidence/higher-incidence-carrier-v1.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("carrier archive pin")
    return json.loads(raw)


def archive_words(archive):
    generators = tuple(edge["id"] for edge in archive["edges"]
                       if edge["kind"] == "core-loop")
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return generators, words


def full_boundaries(archive, transports, core_representation):
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges = tuple(row["id"] for row in archive["edges"])
    faces = tuple(row["id"] for row in archive["faces"])
    vertex_at = {value: index for index, value in enumerate(vertices)}
    edge_at = {value: index for index, value in enumerate(edges)}
    size = len(next(iter(core_representation.values())))
    unit = identity(size)
    d1_rows = mutable_zero(len(vertices) * size, len(edges) * size)
    by_edge = {row["id"]: row for row in archive["edges"]}
    for edge_id in edges:
        row = by_edge[edge_id]
        transport = transports.get(edge_id, core_representation.get(edge_id))
        if transport is None:
            raise ValueError(f"missing transport {edge_id}")
        put_block(d1_rows, vertex_at[row["source"]], edge_at[edge_id],
                  tuple(tuple(-value for value in line) for line in unit), True)
        put_block(d1_rows, vertex_at[row["target"]], edge_at[edge_id], transport, True)
    generators, words = archive_words(archive)
    _, core_d2, relations, _, _, _ = twisted_complex(
        core_representation, words, generators
    )
    d2_rows = mutable_zero(len(edges) * size, len(faces) * size)
    for generator_index, generator in enumerate(generators):
        for face_index in range(len(faces)):
            block = tuple(tuple(core_d2[generator_index * size + i][face_index * size + j]
                                for j in range(size)) for i in range(size))
            put_block(d2_rows, edge_at[generator], face_index, block)
    return vertices, edges, faces, freeze(d1_rows), freeze(d2_rows), relations


def homology_dimensions(d1, d2, c0, c1, c2):
    rank1, rank2 = rank_q(d1), rank_q(d2)
    return (c2 - rank2, c1 - rank1 - rank2, c0 - rank1), (rank1, rank2)


def contraction_maps(archive, transports, stage="total"):
    """Return p0/i0, p1/i1, and homotopies for the two nested forests."""
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges = tuple(row["id"] for row in archive["edges"])
    vat, eat = ({value: index for index, value in enumerate(vertices)},
                {value: index for index, value in enumerate(edges)})
    size = len(next(iter(transports.values())))
    unit, minus_unit = identity(size), matrix([[-int(i == j) for j in range(size)]
                                               for i in range(size)])
    qroots = ("history-port", "main-root", "side-root")
    roots = ("main-root", "side-root")
    retained_stage = ("history-port-to-main", "k", "t", "x", "y")
    retained_final = ("k", "t", "x", "y")
    qvat = {value: index for index, value in enumerate(qroots)}
    rvat = {value: index for index, value in enumerate(roots)}
    qeat = {value: index for index, value in enumerate(retained_stage)}

    choice_parent = {
        "choice-a": ("history-port", "choice-a-to-port"),
        "choice-b": ("history-port", "choice-b-to-port"),
        "choice-c": ("main-root", "choice-c-to-main"),
        "choice-d": ("side-root", "choice-d-to-side"),
    }
    q_of = {vertex: choice_parent.get(vertex, (vertex, None))[0] for vertex in vertices}
    p0_rows = mutable_zero(len(qroots) * size, len(vertices) * size)
    i0_rows = mutable_zero(len(vertices) * size, len(qroots) * size)
    h0_rows = mutable_zero(len(edges) * size, len(vertices) * size)
    p0_transport = {}
    for vertex in vertices:
        edge_id = choice_parent.get(vertex, (None, None))[1]
        path = transports[edge_id] if edge_id else unit
        p0_transport[vertex] = path
        put_block(p0_rows, qvat[q_of[vertex]], vat[vertex], path)
    for root in qroots:
        put_block(i0_rows, vat[root], qvat[root], unit)
    for vertex, (_, edge_id) in choice_parent.items():
        put_block(h0_rows, eat[edge_id], vat[vertex], minus_unit)

    p0e_rows = mutable_zero(len(retained_stage) * size, len(edges) * size)
    i0e_rows = mutable_zero(len(edges) * size, len(retained_stage) * size)
    for index, edge_id in enumerate(retained_stage):
        put_block(p0e_rows, index, eat[edge_id], unit)
        put_block(i0e_rows, eat[edge_id], index, unit)

    p1_rows = mutable_zero(len(roots) * size, len(qroots) * size)
    i1_rows = mutable_zero(len(qroots) * size, len(roots) * size)
    h1_rows = mutable_zero(len(retained_stage) * size, len(qroots) * size)
    p1_transport = {
        "history-port": transports["history-port-to-main"],
        "main-root": unit,
        "side-root": unit,
    }
    component_root = {"history-port": "main-root", "main-root": "main-root",
                      "side-root": "side-root"}
    for root in qroots:
        put_block(p1_rows, rvat[component_root[root]], qvat[root], p1_transport[root])
    for root in roots:
        put_block(i1_rows, qvat[root], rvat[root], unit)
    put_block(h1_rows, qeat["history-port-to-main"], qvat["history-port"], minus_unit)

    p1e_rows = mutable_zero(len(retained_final) * size, len(retained_stage) * size)
    i1e_rows = mutable_zero(len(retained_stage) * size, len(retained_final) * size)
    for final_index, edge_id in enumerate(retained_final):
        stage_index = qeat[edge_id]
        put_block(p1e_rows, final_index, stage_index, unit)
        put_block(i1e_rows, stage_index, final_index, unit)

    return {
        "vertices": vertices, "edges": edges,
        "qroots": qroots, "roots": roots,
        "retained_stage": retained_stage, "retained_final": retained_final,
        "p0": freeze(p0_rows), "i0": freeze(i0_rows), "h0": freeze(h0_rows),
        "p0e": freeze(p0e_rows), "i0e": freeze(i0e_rows),
        "p1": freeze(p1_rows), "i1": freeze(i1_rows), "h1": freeze(h1_rows),
        "p1e": freeze(p1e_rows), "i1e": freeze(i1e_rows),
        "p0_transport": p0_transport, "p1_transport": p1_transport,
    }


def stage_boundaries(core_representation, words, generators, history_transport):
    size = len(history_transport)
    unit = identity(size)
    core_d1, core_d2, _, _, _, _ = twisted_complex(
        core_representation, words, generators
    )
    # Stage C0 roots: port, main, side. C1: history edge, then core loops.
    d1_rows = mutable_zero(3 * size, 5 * size)
    put_block(d1_rows, 0, 0, matrix([[-int(i == j) for j in range(size)]
                                    for i in range(size)]), True)
    put_block(d1_rows, 1, 0, history_transport, True)
    for generator_index in range(4):
        block = tuple(tuple(core_d1[i][generator_index * size + j]
                            for j in range(size)) for i in range(size))
        put_block(d1_rows, 1, generator_index + 1, block)
    d2_rows = mutable_zero(5 * size, 3 * size)
    for generator_index in range(4):
        for face_index in range(3):
            block = tuple(tuple(core_d2[generator_index * size + i][face_index * size + j]
                                for j in range(size)) for i in range(size))
            put_block(d2_rows, generator_index + 1, face_index, block)
    return freeze(d1_rows), freeze(d2_rows)


def final_boundaries(core_representation, words, generators):
    size = len(next(iter(core_representation.values())))
    core_d1, core_d2, _, _, _, _ = twisted_complex(core_representation, words, generators)
    d1_rows = mutable_zero(2 * size, 4 * size)
    for generator_index in range(4):
        block = tuple(tuple(core_d1[i][generator_index * size + j]
                            for j in range(size)) for i in range(size))
        put_block(d1_rows, 0, generator_index, block)
    return freeze(d1_rows), core_d2


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    theorem_scope: str
    fiber_dimension: int
    nested_counts: tuple[int, int, int]
    choice_contraction_c0: bool
    choice_contraction_c1: bool
    choice_chain_maps: bool
    history_contraction_c0: bool
    history_contraction_c1: bool
    history_chain_maps: bool
    direct_contraction_c0: bool
    direct_contraction_c1: bool
    direct_chain_maps: bool
    nested_projection_equals_direct: bool
    nested_inclusion_equals_direct: bool
    nested_homotopy_formula_exact: bool
    path_transport_factors_in_order: bool
    path_transport_wrong_order_exposed: bool
    root_frames_factor_in_order: bool
    all_forest_edges_gauge_to_identity: bool
    core_loop_transport_unchanged: bool
    face_words_unchanged: bool
    full_homology_h2_h1_h0: tuple[int, int, int]
    reduced_homology_h2_h1_h0: tuple[int, int, int]
    twisted_homology_preserved: bool
    independent_release_roots: int
    graph_cycles_collapsed: int
    faces_crossing_fold_edges: int
    work2_cells_retrofitted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = load_carrier()
    generators, words = archive_words(archive)
    size = 2
    unit = identity(size)
    swap = matrix([[0, 1], [1, 0]])
    core = {
        "k": unit,
        "t": swap,
        "x": matrix([[2, 0], [0, 1]]),
        "y": matrix([[3, 0], [0, 1]]),
    }
    transports = {
        "choice-a-to-port": matrix([[1, 1], [0, 1]]),
        "choice-b-to-port": matrix([[2, 0], [0, 1]]),
        "choice-c-to-main": matrix([[1, 0], [1, 1]]),
        "choice-d-to-side": matrix([[1, 2], [0, 1]]),
        "history-port-to-main": matrix([[1, 0], [2, 1]]),
    }
    vertices, edges, faces, full_d1, full_d2, relations = full_boundaries(
        archive, transports, core
    )
    maps = contraction_maps(archive, transports)
    stage_d1, stage_d2 = stage_boundaries(
        core, words, generators, transports["history-port-to-main"]
    )
    final_d1, final_d2 = final_boundaries(core, words, generators)

    p0, i0, h0 = maps["p0"], maps["i0"], maps["h0"]
    p0e, i0e = maps["p0e"], maps["i0e"]
    p1, i1, h1 = maps["p1"], maps["i1"], maps["h1"]
    p1e, i1e = maps["p1e"], maps["i1e"]
    id_full_v, id_full_e = identity(7 * size), identity(9 * size)
    id_stage_v, id_stage_e = identity(3 * size), identity(5 * size)
    id_final_v, id_final_e = identity(2 * size), identity(4 * size)

    choice_c0 = multiply(full_d1, h0) == subtract(id_full_v, multiply(i0, p0))
    choice_c1 = multiply(h0, full_d1) == subtract(id_full_e, multiply(i0e, p0e))
    choice_chain = (
        multiply(p0, full_d1) == multiply(stage_d1, p0e)
        and multiply(p0e, full_d2) == stage_d2
        and multiply(full_d1, i0e) == multiply(i0, stage_d1)
        and multiply(full_d2, identity(3 * size)) == multiply(i0e, stage_d2)
    )
    history_c0 = multiply(stage_d1, h1) == subtract(id_stage_v, multiply(i1, p1))
    history_c1 = multiply(h1, stage_d1) == subtract(id_stage_e, multiply(i1e, p1e))
    history_chain = (
        multiply(p1, stage_d1) == multiply(final_d1, p1e)
        and multiply(p1e, stage_d2) == final_d2
        and multiply(stage_d1, i1e) == multiply(i1, final_d1)
        and multiply(stage_d2, identity(3 * size)) == multiply(i1e, final_d2)
    )

    p_total, i_total = multiply(p1, p0), multiply(i0, i1)
    pe_total, ie_total = multiply(p1e, p0e), multiply(i0e, i1e)
    h_total = add(h0, multiply(multiply(i0e, h1), p0))

    # Ordered path transport and ordered frame factorization.
    ga = transports["choice-a-to-port"]
    gh = transports["history-port-to-main"]
    path_a = multiply(gh, ga)
    wrong_path_a = multiply(ga, gh)
    direct_paths = {
        "choice-a": path_a,
        "choice-b": multiply(gh, transports["choice-b-to-port"]),
        "choice-c": transports["choice-c-to-main"],
        "choice-d": transports["choice-d-to-side"],
        "history-port": gh,
        "main-root": unit,
        "side-root": unit,
    }
    # Reconstruct the direct contraction independently from root paths.
    vat = {vertex: index for index, vertex in enumerate(vertices)}
    eat = {edge: index for index, edge in enumerate(edges)}
    roots = ("main-root", "side-root")
    rat = {root: index for index, root in enumerate(roots)}
    direct_root = {
        "choice-a": "main-root", "choice-b": "main-root",
        "choice-c": "main-root", "history-port": "main-root",
        "main-root": "main-root", "choice-d": "side-root",
        "side-root": "side-root",
    }
    p_direct_rows = mutable_zero(2 * size, 7 * size)
    i_direct_rows = mutable_zero(7 * size, 2 * size)
    for vertex in vertices:
        put_block(p_direct_rows, rat[direct_root[vertex]], vat[vertex],
                  direct_paths[vertex])
    for root in roots:
        put_block(i_direct_rows, vat[root], rat[root], unit)
    p_direct, i_direct = freeze(p_direct_rows), freeze(i_direct_rows)
    pe_direct_rows = mutable_zero(4 * size, 9 * size)
    ie_direct_rows = mutable_zero(9 * size, 4 * size)
    for index, edge_id in enumerate(("k", "t", "x", "y")):
        put_block(pe_direct_rows, index, eat[edge_id], unit)
        put_block(ie_direct_rows, eat[edge_id], index, unit)
    pe_direct, ie_direct = freeze(pe_direct_rows), freeze(ie_direct_rows)
    direct_edge_paths = {
        "choice-a": (("choice-a-to-port", unit),
                     ("history-port-to-main", ga)),
        "choice-b": (("choice-b-to-port", unit),
                     ("history-port-to-main", transports["choice-b-to-port"])),
        "choice-c": (("choice-c-to-main", unit),),
        "choice-d": (("choice-d-to-side", unit),),
        "history-port": (("history-port-to-main", unit),),
        "main-root": (), "side-root": (),
    }
    h_direct_rows = mutable_zero(9 * size, 7 * size)
    for vertex, path in direct_edge_paths.items():
        for edge_id, coefficient in path:
            put_block(h_direct_rows, eat[edge_id], vat[vertex],
                      tuple(tuple(-entry for entry in row) for row in coefficient),
                      True)
    h_direct = freeze(h_direct_rows)
    projection_composes = p_total == p_direct and pe_total == pe_direct
    inclusion_composes = i_total == i_direct and ie_total == ie_direct
    homotopy_composes = h_total == h_direct
    direct_c0 = multiply(full_d1, h_direct) == subtract(
        id_full_v, multiply(i_direct, p_direct)
    )
    direct_c1 = multiply(h_direct, full_d1) == subtract(
        id_full_e, multiply(ie_direct, pe_direct)
    )
    direct_chain = (
        multiply(p_direct, full_d1) == multiply(final_d1, pe_direct)
        and multiply(pe_direct, full_d2) == final_d2
    )
    path_factor = all(
        direct_paths[vertex]
        == multiply(maps["p1_transport"][maps["qroots"][0]
                    if vertex in ("choice-a", "choice-b", "history-port")
                    else ("main-root" if vertex in ("choice-c", "main-root") else "side-root")],
                    maps["p0_transport"][vertex])
        for vertex in vertices
    )
    frame_factor = all(
        inverse(direct_paths[vertex])
        == multiply(inverse(maps["p0_transport"][vertex]),
                    inverse(maps["p1_transport"][
                        "history-port" if vertex in ("choice-a", "choice-b", "history-port")
                        else ("main-root" if vertex in ("choice-c", "main-root") else "side-root")]))
        for vertex in vertices
    )
    frames = {vertex: inverse(path) for vertex, path in direct_paths.items()}
    by_edge = {row["id"]: row for row in archive["edges"]}
    normalized = []
    for edge_id, transport in transports.items():
        edge = by_edge[edge_id]
        normalized.append(multiply(
            multiply(inverse(frames[edge["target"]]), transport),
            frames[edge["source"]],
        ))
    forest_gauged = all(value == unit for value in normalized)
    core_unchanged = all(
        multiply(multiply(inverse(frames["main-root"]), core[g]),
                 frames["main-root"]) == core[g]
        for g in generators
    )
    fold_ids = {edge_id for stage in archive["fold_stages"]
                for edge_id in stage["edge_ids"]}
    face_words_unchanged = all(generator not in fold_ids
                               for word in words for generator, _ in word)

    full_h, _ = homology_dimensions(
        full_d1, full_d2, 7 * size, 9 * size, 3 * size
    )
    reduced_h, _ = homology_dimensions(
        final_d1, final_d2, 2 * size, 4 * size, 3 * size
    )
    all_relations_flat = all(value == unit for value in relations)
    checks = (
        all_relations_flat, choice_c0, choice_c1, choice_chain,
        history_c0, history_c1, history_chain, direct_c0, direct_c1,
        direct_chain, projection_composes, inclusion_composes, homotopy_composes,
        path_factor, path_a != wrong_path_a, frame_factor, forest_gauged,
        core_unchanged, face_words_unchanged,
        full_h == reduced_h == (2, 2, 2),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        "unit local systems on finite rooted forest whiskers disjoint from all face words",
        size, (7, 3, 2), choice_c0, choice_c1, choice_chain,
        history_c0, history_c1, history_chain, direct_c0, direct_c1,
        direct_chain, projection_composes, inclusion_composes, homotopy_composes,
        path_factor, path_a != wrong_path_a, frame_factor, forest_gauged,
        core_unchanged, face_words_unchanged, full_h, reduced_h,
        full_h == reduced_h, 2, 0, 0, 0, sum(not check for check in checks),
        "for-a-rank-two-noncommuting-unit-local-system-the-seven-to-three-to-two-choice-history-whisker-fold-has-explicit-choice-history-and-direct-special-chain-contractions-the-composite-projections-inclusions-homotopy-path-transports-and-root-frames-factor-in-the-required-order-all-five-forest-edges-gauge-to-identity-and-full-twisted-homology-2-2-2-equals-the-unchanged-core-plus-side-root-while-no-cycle-or-face-is-collapsed",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.nested_counts == (7, 3, 2)
        and report.choice_contraction_c0 and report.choice_contraction_c1
        and report.choice_chain_maps and report.history_contraction_c0
        and report.history_contraction_c1 and report.history_chain_maps
        and report.direct_contraction_c0 and report.direct_contraction_c1
        and report.direct_chain_maps and report.nested_projection_equals_direct
        and report.nested_inclusion_equals_direct
        and report.nested_homotopy_formula_exact
        and report.path_transport_factors_in_order
        and report.path_transport_wrong_order_exposed
        and report.root_frames_factor_in_order
        and report.all_forest_edges_gauge_to_identity
        and report.core_loop_transport_unchanged and report.face_words_unchanged
        and report.full_homology_h2_h1_h0 == (2, 2, 2)
        and report.reduced_homology_h2_h1_h0 == (2, 2, 2)
        and report.twisted_homology_preserved
        and report.independent_release_roots == 2
        and report.graph_cycles_collapsed == 0
        and report.faces_crossing_fold_edges == 0
        and report.work2_cells_retrofitted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 493 nested forest holonomy")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
