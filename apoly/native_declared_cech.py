"""Work 139 native, declared-groupoid, and semantic Cech comparison.

The three layers in this file are deliberately different mathematical
objects.

``NativeWork44Complex`` is Work 44's proof-relevant cellular 2-complex.
``DeclaredPathQuotient`` starts instead with the free *groupoid* on its
1-skeleton and imposes exactly the stored path-pair relations, following the
Work 120 schema.  ``SemanticCechLayer`` is the nerve of the kernel-pair
groupoid of the constant evaluation map.  No endpoint equality manufactures
a native edge, 2-cell, or 3-cell.

For comparison with chains, a separate path-fan policy is stated explicitly.
It is not extracted from the categorical quotient: it maps an edge ``u->v``
to the normalized Cech edge ``[u,v]`` and a path-pair cell to the difference
of the two composition fans.  This remembers a rank-two chain-level shadow
of Work 44's rank-21 native H2 before the Cech 3-simplices fill it.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
from functools import lru_cache
import hashlib
from pathlib import Path
from typing import Callable, Iterable

from . import integral_chain as ic
from . import operation_fold as of
from . import polygraph as pg
from . import semantic_cech as cech


__all__ = [
    "WORK139_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "NativeEdgeRecord",
    "NativeCellRecord", "NativeWork44Complex", "DeclaredPathQuotient",
    "SemanticCechLayer", "TypedLayerMap", "H2ImageWitness",
    "PathFanChainMap", "CellularShadow", "FormalHornControl",
    "MissingFillerControl", "DeletedCellControl", "Work139NativeCechReport",
    "path_fan", "build_work139_native_cech_report",
    "verify_work139_native_cech_report", "focused_attacks", "self_check",
]


WORK139_IDENTIFIER = "Coh_poly/work139-native-declared-cech/v1"
EXPECTED_REPORT_DIGEST = "c7c5cb141cd0680b2a9b2c9f31bdba4bfe31e4a38fc3793997678a3a08a3c015"

SOURCE_PINS = (
    ("operation-fold-geometry.md", "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34"),
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
    ("apoly/semantic_cech.py", "9ff9063e6a9a1485abba4633d984d55f4c48134b32ac4c60fd988ca902eaae23"),
    ("apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("work-44.md", "e96153d44cbf38f7c5510af125d0a28ab7f3ec13511c7ebe6c5dbb9433585cfe"),
    ("apoly/typed_two_quotient.py", "c0abbc8a5a2fcd0a21f739c86c2785cd0fc329dac1c129e4a8c94381bc704134"),
    ("env-lean/EnvLean/TypedTwoQuotient.lean", "17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60"),
    ("work-120.md", "03f9856b41a7deda139fff46d17d5bb95ec98c12bf8f59256afae0e2ec1ebc7f"),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _hash_path(relative: str) -> str:
    return hashlib.sha256(
        (Path(__file__).resolve().parents[1] / relative).read_bytes()
    ).hexdigest()


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(_hash_path(relative) == expected for relative, expected in pins)
    )


@dataclass(frozen=True, slots=True)
class NativeEdgeRecord:
    identifier: int
    source: int
    target: int
    occurrence_label: str
    digest: str


@dataclass(frozen=True, slots=True)
class NativeCellRecord:
    identifier: int
    source: int
    target: int
    left_path: tuple[int, ...]
    right_path: tuple[int, ...]
    signed_boundary: tuple[int, ...]
    branching_kind: str
    digest: str


@dataclass(frozen=True, slots=True)
class NativeWork44Complex:
    identifier: str
    vertex_count: int
    vertex_labels: tuple[str, ...]
    edges: tuple[NativeEdgeRecord, ...]
    cells: tuple[NativeCellRecord, ...]
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    integral_chain_digest: str
    all_cell_boundaries_distinct: bool
    native_three_cell_count: int
    semantic_value: str
    semantic_map_constant: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DeclaredPathQuotient:
    identifier: str
    source_category: str
    positive_generator_count: int
    formal_inverse_letters_are_native_rewrites: bool
    declared_relation_count: int
    declared_relations: tuple[
        tuple[int, int, int, tuple[int, ...], tuple[int, ...]], ...
    ]
    endpoint_equality_adds_primitive_relations: bool
    spanning_tree_edge_counts: tuple[int, int]
    presentation_generator_counts: tuple[int, int]
    presentation_relator_counts: tuple[int, int]
    relator_length_census: tuple[tuple[int, int], ...]
    simplified_generator_counts: tuple[int, int]
    simplified_relator_counts: tuple[int, int]
    abelian_invariants: tuple[tuple[int, ...], tuple[int, ...]]
    connected: bool
    normal_vertex: int
    normal_sections: tuple[tuple[int, tuple[int, ...]], ...]
    normal_section_count: int
    maximum_normal_section_length: int
    naturality_words: tuple[tuple[tuple[int, ...], ...], ...]
    naturality_word_counts: tuple[int, int]
    naturality_words_all_trivial: tuple[bool, bool]
    thinness_inferred_from_connected_trivial_pi1: bool
    object_count: int
    hom_class_count: int
    directed_path_reachable_pair_count: int
    groupoid_completion_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticCechLayer:
    identifier: str
    point_count: int
    semantic_value: str
    kernel_pair_arrow_count: int
    normalized_chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    symbolic_extra_degeneracy: str
    two_skeleton_h2_free_rank: int
    degree_three_is_required_to_kill_two_skeleton_h2: bool
    cech_certificate_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class TypedLayerMap:
    identifier: str
    source_kind: str
    target_kind: str
    map_kind: str
    object_map: str
    generator_or_hom_count: int
    relation_or_inverse_check_count: int
    respects_declared_cells: bool
    is_isomorphism: bool
    completeness_scope: str
    reverse_map_present: bool
    reverse_map_policy: str
    cellular_chain_map_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class H2ImageWitness:
    basis_index: int
    source_cycle_entries: tuple[tuple[int, int], ...]
    target_cycle_entries: tuple[tuple[cech.Simplex, int], ...]
    target_cycle_closed: bool
    formal_filler_entries: tuple[tuple[cech.Simplex, int], ...]
    formal_filler_boundary_replays: bool
    target_image_is_zero_chain: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PathFanChainMap:
    identifier: str
    policy: str
    source_chain_ranks: tuple[int, ...]
    target_full_chain_ranks: tuple[int, ...]
    matrix_shapes: tuple[tuple[int, int], ...]
    matrix_ranks: tuple[int, ...]
    matrix_nonzeros: tuple[int, ...]
    edge_images: tuple[tuple[int, cech.Simplex], ...]
    cell_images: tuple[tuple[int, tuple[tuple[cech.Simplex, int], ...]], ...]
    cell_support_histogram: tuple[tuple[int, int], ...]
    chain_map_edge_checks: int
    chain_map_cell_checks: int
    chain_map_checks_pass: bool
    used_two_simplex_count: int
    native_h2_basis_rank: int
    native_h2_basis_policy: str
    h2_chain_image_rank: int
    h2_chain_kernel_rank: int
    h2_chain_image_smith: tuple[int, ...]
    h2_zero_image_count: int
    h2_nonzero_image_count: int
    h2_images: tuple[H2ImageWitness, ...]
    induced_h2_map_is_zero: bool
    filler_policy_is_native: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CellularShadow:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    zero_cell_columns: int
    is_work120_quotient: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FormalHornControl:
    simplex: cech.Simplex
    missing_face_index: int
    supplied_faces: tuple[cech.Simplex, ...]
    root_vertex: int
    root_native_outdegree: int
    native_rewrite_inverse_present: bool
    formal_groupoid_inverse_present: bool
    formal_filler_present: bool
    native_filler_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MissingFillerControl:
    simplex: cech.Simplex
    first_edge: int
    second_edge: int
    direct_edge: int
    missing_signed_boundary: tuple[int, ...]
    all_three_native_edges_present: bool
    same_boundary_native_filler_count: int
    formal_cech_filler_present: bool
    comparison_native_cells: tuple[int, int]
    comparison_boundaries_distinct: bool
    comparison_endpoint_images_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DeletedCellControl:
    deleted_cell: int
    remaining_cell_count: int
    boundary_rank: int
    h1_free_rank: int
    h2_free_rank: int
    semantic_cech_h1_free_rank: int
    semantic_equality_restores_missing_declaration: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work139NativeCechReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    native: NativeWork44Complex
    declared: DeclaredPathQuotient
    semantic: SemanticCechLayer
    native_to_declared: TypedLayerMap
    declared_to_cech: TypedLayerMap
    path_fan_map: PathFanChainMap
    endpoint_all_cells_shadow: CellularShadow
    endpoint_boundary_dedup_shadow: CellularShadow
    formal_inverse_horn: FormalHornControl
    missing_native_filler: MissingFillerControl
    deleted_cell_control: DeletedCellControl
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _tuple_matrix(matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _chain_from_entries(
    degree: int, point_count: int,
    entries: Iterable[tuple[cech.Simplex, int]],
) -> cech.SparseCechChain:
    return cech.sparse_chain(degree, point_count, entries)


def _path_vertices(
    fiber: pg.EvaluationFiber, start: int, path: tuple[int, ...],
) -> tuple[int, ...]:
    vertices = [start]
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise AssertionError("native path is not composable")
        current = edge.target
        vertices.append(current)
    return tuple(vertices)


def path_fan(
    fiber: pg.EvaluationFiber, start: int, path: tuple[int, ...],
) -> cech.SparseCechChain:
    """Return the normalized composition fan of one directed native path."""

    vertices = _path_vertices(fiber, start, path)
    return _chain_from_entries(
        2, len(fiber.vertices),
        (((vertices[0], vertices[index - 1], vertices[index]), 1)
         for index in range(1, len(vertices))),
    )


def _mapped_path_chain(
    fiber: pg.EvaluationFiber, path: tuple[int, ...],
) -> cech.SparseCechChain:
    return _chain_from_entries(
        1, len(fiber.vertices),
        (((fiber.edges[edge_id].source, fiber.edges[edge_id].target), 1)
         for edge_id in path),
    )


def _word_trivialities(presentation: pg.Presentation, words, summary) -> tuple[bool, ...]:
    free = summary["free_group"]
    quotient = summary["quotient"]
    generators = free.gens()
    answers = []
    for word in words:
        value = free.one()
        for letter in word:
            generator = generators[abs(letter) - 1]
            value *= generator if letter > 0 else generator ** -1
        answers.append(bool(quotient(value).is_one()))
    return tuple(answers)


def _directed_reachable_pair_count(fiber: pg.EvaluationFiber) -> int:
    total = 0
    for start in range(len(fiber.vertices)):
        reached = {start}
        queue = deque((start,))
        while queue:
            source = queue.popleft()
            for edge_id in fiber.outgoing[source]:
                target = fiber.edges[edge_id].target
                if target not in reached:
                    reached.add(target)
                    queue.append(target)
        total += len(reached)
    return total


def _native_layer(fiber, cells, d1, d2) -> NativeWork44Complex:
    boundaries = (_tuple_matrix(d1), _tuple_matrix(d2))
    certificate = ic.build_integral_chain_certificate(
        "work139/native-work44", (50, 111, 83), boundaries,
    )
    edge_rows = tuple(of._seal(NativeEdgeRecord(
        edge.id, edge.source, edge.target, edge.label, "",
    )) for edge in fiber.edges)
    cell_rows = tuple(of._seal(NativeCellRecord(
        cell.id, cell.branching.source, cell.common_target,
        cell.left, cell.right, cell.boundary, cell.kind, "",
    )) for cell in cells)
    columns = tuple(tuple(int(value) for value in d2.column(index))
                    for index in range(d2.ncols()))
    return of._seal(NativeWork44Complex(
        "native/work44-X_x", len(fiber.vertices),
        tuple(pg.pretty(term) for term in fiber.vertices), edge_rows, cell_rows,
        certificate.chain_ranks, certificate.boundary_ranks,
        tuple((row.free_rank, row.torsion) for row in certificate.homology),
        certificate.digest, len(columns) == len(set(columns)), 0, "x", True, "",
    ))


def _declared_layer(fiber, cells) -> DeclaredPathQuotient:
    presentations = tuple(
        pg.fundamental_presentation(fiber, cells, reverse_tree=reverse)
        for reverse in (False, True)
    )
    summaries = tuple(pg.sage_group_summary(row) for row in presentations)
    normal = fiber.vertex_index[pg.X]
    section = pg.directed_normal_section(fiber, normal)
    word_rows = tuple(pg.section_naturality_words(fiber, row, section)
                      for row in presentations)
    triviality_rows = tuple(
        _word_trivialities(presentation, words, summary)
        for presentation, words, summary in zip(
            presentations, word_rows, summaries, strict=True,
        )
    )
    length_census: dict[int, int] = {}
    for relator in presentations[0].relators:
        length_census[len(relator)] = length_census.get(len(relator), 0) + 1
    relations = tuple(
        (cell.id, cell.branching.source, cell.common_target,
         cell.left, cell.right) for cell in cells
    )
    connected = len(pg.graph_components(fiber)) == 1
    trivial_pi1 = all(
        summary["simplified_generators"] == 0
        and summary["simplified_relators"] == 0
        for summary in summaries
    )
    return of._seal(DeclaredPathQuotient(
        "declared/FreeG(Work44-1-skeleton)/83-path-pairs",
        "free-groupoid-on-directed-native-generators", len(fiber.edges), False,
        len(cells), relations, False,
        tuple(len(row.tree_edges) for row in presentations),
        tuple(row.n_generators for row in presentations),
        tuple(len(row.relators) for row in presentations),
        tuple(sorted(length_census.items())),
        tuple(int(summary["simplified_generators"]) for summary in summaries),
        tuple(int(summary["simplified_relators"]) for summary in summaries),
        tuple(tuple(int(value) for value in summary["abelian_invariants"])
              for summary in summaries),
        connected, normal, tuple(sorted(section.items())),
        len(section), max(map(len, section.values())), word_rows,
        tuple(len(words) for words in word_rows),
        tuple(all(row) for row in triviality_rows),
        connected and trivial_pi1 and all(all(row) for row in triviality_rows),
        len(fiber.vertices), len(fiber.vertices) ** 2,
        _directed_reachable_pair_count(fiber), True, "",
    ))


def _semantic_layer(point_count: int, root: int) -> SemanticCechLayer:
    certificate = cech.semantic_cech_certificate(
        "work139/constant-x-kernel-pair", point_count, "x", root,
    )
    return of._seal(SemanticCechLayer(
        "semantic/Cech(constant-x)", point_count, "x", point_count ** 2,
        tuple(row.normalized_simplex_count for row in certificate.degrees),
        tuple(row.boundary_rank for row in certificate.degrees[1:]),
        tuple((row.homology_free_rank, row.homology_torsion)
              for row in certificate.degrees),
        certificate.augmented_contraction_formula,
        certificate.degrees[2].normalized_simplex_count
            - certificate.degrees[2].boundary_rank,
        certificate.degrees[3].boundary_rank
            == certificate.degrees[2].normalized_simplex_count
                - certificate.degrees[2].boundary_rank,
        certificate.digest, "",
    ))


def _typed_maps(native, declared, semantic) -> tuple[TypedLayerMap, TypedLayerMap]:
    first = of._seal(TypedLayerMap(
        "q/native-paths-to-declared-quotient",
        "free-groupoid-on-native-1-skeleton", "Work120-two-quotient-groupoid",
        "canonical-quotient-functor", "identity-on-50-objects",
        native.chain_ranks[1], native.chain_ranks[2], True, False,
        "exactly the frozen Work44 path pairs", False, "", False, "",
    ))
    second = of._seal(TypedLayerMap(
        "Zbar/declared-quotient-to-semantic-kernel-pair",
        "Work120-two-quotient-groupoid", "constant-map-kernel-pair-groupoid",
        "bounded-groupoid-isomorphism", "identity-on-50-objects",
        declared.hom_class_count, declared.naturality_word_counts[0], True, True,
        "frozen Work44: connected + exact trivial pi1 + normal sections", True,
        "(u,v) maps to eta_u followed by the formal inverse of eta_v", False, "",
    ))
    return first, second


def _path_fan_map(fiber, cells, d1, d2, root: int) -> PathFanChainMap:
    from sage.all import ZZ, matrix

    point_count = len(fiber.vertices)
    edge_images = tuple(
        (edge.id, (edge.source, edge.target)) for edge in fiber.edges
    )
    cell_chains = []
    cell_checks = []
    for cell in cells:
        left = path_fan(fiber, cell.branching.source, cell.left)
        right = path_fan(fiber, cell.branching.source, cell.right)
        image = cech.add_chains(left, cech.scale_chain(-1, right))
        mapped_boundary = cech.add_chains(
            _mapped_path_chain(fiber, cell.left),
            cech.scale_chain(-1, _mapped_path_chain(fiber, cell.right)),
        )
        cell_checks.append(cech.chain_boundary(image) == mapped_boundary)
        cell_chains.append(image)

    used = tuple(sorted({simplex for chain in cell_chains
                         for simplex, _coefficient in chain.entries}))
    used_index = {simplex: index for index, simplex in enumerate(used)}
    f2 = matrix(ZZ, len(used), len(cells))
    for column, chain in enumerate(cell_chains):
        for simplex, coefficient in chain.entries:
            f2[used_index[simplex], column] += coefficient

    native_h2 = d2.right_kernel_matrix()
    witnesses = []
    image_columns = []
    for basis_index, row in enumerate(native_h2.rows()):
        target = _chain_from_entries(
            2, point_count,
            ((simplex, int(row[cell_id]) * coefficient)
             for cell_id, chain in enumerate(cell_chains)
             for simplex, coefficient in chain.entries),
        )
        closed = not cech.chain_boundary(target).entries
        filler = cech.root_cone(target, root)
        replays = cech.chain_boundary(filler) == target if closed else False
        witnesses.append(of._seal(H2ImageWitness(
            basis_index,
            tuple((index, int(value)) for index, value in enumerate(row) if value),
            target.entries, closed, filler.entries, replays,
            not target.entries, "",
        )))
        image_columns.append(tuple(
            dict(target.entries).get(simplex, 0) for simplex in used
        ))
    h2_image = (matrix(ZZ, image_columns).transpose()
                if image_columns else matrix(ZZ, len(used), 0))
    diagonal, _left, _right = h2_image.smith_form()
    smith = tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )
    histogram: dict[int, int] = {}
    for chain in cell_chains:
        histogram[len(chain.entries)] = histogram.get(len(chain.entries), 0) + 1
    edge_checks = sum(
        cech.chain_boundary(_chain_from_entries(
            1, point_count, (((edge.source, edge.target), 1),),
        )).entries
        == _chain_from_entries(
            0, point_count, (((edge.target,), 1), ((edge.source,), -1)),
        ).entries
        for edge in fiber.edges
    )
    return of._seal(PathFanChainMap(
        "native-to-cech/path-fan/v1",
        "F0(v)=[v], F1(e)=[s(e),t(e)], F2(c)=fan(left)-fan(right)",
        (50, 111, 83),
        tuple(point_count * (point_count - 1) ** degree for degree in range(3)),
        ((50, 50), (point_count * (point_count - 1), 111),
         (point_count * (point_count - 1) ** 2, 83)),
        (50, len({(edge.source, edge.target) for edge in fiber.edges}), int(f2.rank())),
        (50, 111, sum(len(chain.entries) for chain in cell_chains)),
        edge_images,
        tuple((cell.id, chain.entries) for cell, chain in zip(cells, cell_chains, strict=True)),
        tuple(sorted(histogram.items())), edge_checks, sum(cell_checks),
        edge_checks == len(fiber.edges) and all(cell_checks), len(used),
        native_h2.nrows(), "Sage integral right-kernel basis in frozen column order",
        int(h2_image.rank()), native_h2.nrows() - int(h2_image.rank()), smith,
        sum(not witness.target_cycle_entries for witness in witnesses),
        sum(bool(witness.target_cycle_entries) for witness in witnesses),
        tuple(witnesses), all(witness.formal_filler_boundary_replays
                              for witness in witnesses), False, "",
    ))


def _shadow(identifier: str, d1, d2, zero_columns: int) -> CellularShadow:
    from sage.all import ZZ, matrix

    chain_ranks = (d1.nrows(), d1.ncols(), d2.ncols())
    certificate = ic.build_integral_chain_certificate(
        identifier, chain_ranks, (_tuple_matrix(d1), _tuple_matrix(d2)),
    )
    return of._seal(CellularShadow(
        identifier, chain_ranks, certificate.boundary_ranks,
        tuple((row.free_rank, row.torsion) for row in certificate.homology),
        zero_columns, False, "",
    ))


def _cellular_shadows(fiber, cells):
    from sage.all import ZZ, matrix

    endpoint_pairs = tuple(sorted({(edge.source, edge.target) for edge in fiber.edges}))
    endpoint_index = {pair: index for index, pair in enumerate(endpoint_pairs)}
    d1 = matrix(ZZ, len(fiber.vertices), len(endpoint_pairs))
    for column, (source, target) in enumerate(endpoint_pairs):
        d1[source, column] -= 1
        d1[target, column] += 1
    d2 = matrix(ZZ, len(endpoint_pairs), len(cells))
    for column, cell in enumerate(cells):
        for signed in cell.boundary:
            edge = fiber.edges[abs(signed) - 1]
            d2[endpoint_index[(edge.source, edge.target)], column] += (
                1 if signed > 0 else -1
            )
    zero_columns = sum(not any(d2.column(column)) for column in range(d2.ncols()))
    all_cells = _shadow("shadow/endpoint-all-cells", d1, d2, zero_columns)

    normalized_columns = []
    for column in range(d2.ncols()):
        vector = tuple(int(value) for value in d2.column(column))
        negative = tuple(-value for value in vector)
        normalized_columns.append(min(vector, negative))
    unique = tuple(dict.fromkeys(normalized_columns))
    dedup_d2 = matrix(ZZ, unique).transpose()
    dedup = _shadow(
        "shadow/endpoint-signed-boundary-dedup", d1, dedup_d2,
        sum(not any(column) for column in unique),
    )
    return all_cells, dedup


def _controls(fiber, cells, semantic):
    root = fiber.vertex_index[pg.X]
    formal_horn = of._seal(FormalHornControl(
        (root, 0, root), 1, ((0, root), (root, 0)), root,
        len(fiber.outgoing[root]), False, True, True, False, "",
    ))

    missing_boundary = (28, 47, -30)
    matching = tuple(cell.id for cell in cells if cell.boundary == missing_boundary)
    c23, c24 = cells[23], cells[24]
    image23 = path_fan(fiber, c23.branching.source, c23.left)
    image24 = path_fan(fiber, c24.branching.source, c24.left)
    missing = of._seal(MissingFillerControl(
        (11, 20, 10), 27, 46, 29, missing_boundary,
        all(
            fiber.edges[edge_id].source == source
            and fiber.edges[edge_id].target == target
            for edge_id, source, target in ((27, 11, 20), (46, 20, 10), (29, 11, 10))
        ),
        len(matching), True, (23, 24), c23.boundary != c24.boundary,
        image23 == image24, "",
    ))

    kept = tuple(cell for cell in cells if cell.id != 6)
    d1, d2 = pg.chain_matrices(fiber, kept)
    homology = pg.integral_homology(fiber, kept)
    deleted = of._seal(DeletedCellControl(
        6, len(kept), int(d2.rank()), int(homology["H1_free_rank"]),
        int(homology["H2_free_rank"]), semantic.homology[1][0], False, "",
    ))
    return formal_horn, missing, deleted


@lru_cache(maxsize=1)
def _assemble() -> Work139NativeCechReport:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("the frozen Work44 fixture has an unresolved branching")
    d1, d2 = pg.chain_matrices(fiber, cells)
    native = _native_layer(fiber, cells, d1, d2)
    declared = _declared_layer(fiber, cells)
    semantic = _semantic_layer(len(fiber.vertices), declared.normal_vertex)
    first_map, second_map = _typed_maps(native, declared, semantic)
    fan_map = _path_fan_map(fiber, cells, d1, d2, declared.normal_vertex)
    shadow_all, shadow_dedup = _cellular_shadows(fiber, cells)
    horn, missing, deleted = _controls(fiber, cells, semantic)
    return of._seal(Work139NativeCechReport(
        WORK139_IDENTIFIER, SOURCE_PINS, native, declared, semantic,
        first_map, second_map, fan_map, shadow_all, shadow_dedup,
        horn, missing, deleted,
        (
            "The frozen Work44 native complex has H2 = Z^21.",
            "Its Work120 path-groupoid quotient is thin on the fifty frozen objects.",
            "That bounded thin quotient is isomorphic to the constant-x kernel-pair groupoid.",
            "The explicit path-fan policy is an integral chain map through degree two.",
            "Every native H2 basis cycle receives an explicit formal Cech three-chain filler.",
        ),
        (
            "No native contractibility or native three-cell is claimed.",
            "Formal inverse arrows and horn fillers are not native rewrites or cells.",
            "The categorical quotient is not a cellular boundary quotient.",
            "The path-fan extension is a declared comparison policy, not canonical quotient data.",
            "No unrestricted semantic completeness or finite EML rewrite presentation is claimed.",
            "Neither endpoint shadow is identified with the Work120 quotient.",
            "No Work44, P4, or Work132 carrier equivalence is claimed.",
        ), "",
    ))


def build_work139_native_cech_report() -> Work139NativeCechReport:
    report = _assemble()
    if not verify_work139_native_cech_report(report, replay_sources=False):
        raise AssertionError("invalid Work139 native/declared/Cech report")
    return report


def verify_work139_native_cech_report(
    report: object, *, replay_sources: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(report, Work139NativeCechReport)
            and report == _assemble()
            and report.digest == EXPECTED_REPORT_DIGEST
            and (not replay_sources or _pins_valid(report.source_pins))
            and of._seal_valid(report.native, NativeWork44Complex)
            and all(of._seal_valid(row, NativeEdgeRecord) for row in report.native.edges)
            and all(of._seal_valid(row, NativeCellRecord) for row in report.native.cells)
            and of._seal_valid(report.declared, DeclaredPathQuotient)
            and of._seal_valid(report.semantic, SemanticCechLayer)
            and of._seal_valid(report.native_to_declared, TypedLayerMap)
            and of._seal_valid(report.declared_to_cech, TypedLayerMap)
            and of._seal_valid(report.path_fan_map, PathFanChainMap)
            and all(of._seal_valid(row, H2ImageWitness)
                    for row in report.path_fan_map.h2_images)
            and of._seal_valid(report.endpoint_all_cells_shadow, CellularShadow)
            and of._seal_valid(report.endpoint_boundary_dedup_shadow, CellularShadow)
            and of._seal_valid(report.formal_inverse_horn, FormalHornControl)
            and of._seal_valid(report.missing_native_filler, MissingFillerControl)
            and of._seal_valid(report.deleted_cell_control, DeletedCellControl)
        ):
            return False
        return (
            report.native.chain_ranks == (50, 111, 83)
            and report.native.boundary_ranks == (49, 62)
            and report.native.homology == ((1, ()), (0, ()), (21, ()))
            and report.native.native_three_cell_count == 0
            and report.declared.groupoid_completion_required
            and report.declared.directed_path_reachable_pair_count == 273
            and report.declared.thinness_inferred_from_connected_trivial_pi1
            and report.declared.hom_class_count == 2500
            and report.semantic.normalized_chain_ranks
                == (50, 2450, 120050, 5882450)
            and report.semantic.boundary_ranks == (49, 2401, 117649)
            and report.semantic.two_skeleton_h2_free_rank == 117649
            and report.path_fan_map.matrix_ranks == (50, 81, 34)
            and report.path_fan_map.matrix_nonzeros == (50, 111, 91)
            and report.path_fan_map.cell_support_histogram == ((0, 33), (1, 9), (2, 41))
            and report.path_fan_map.used_two_simplex_count == 59
            and report.path_fan_map.h2_chain_image_rank == 2
            and report.path_fan_map.h2_chain_kernel_rank == 19
            and report.path_fan_map.h2_chain_image_smith == (1, 1)
            and (report.path_fan_map.h2_zero_image_count,
                 report.path_fan_map.h2_nonzero_image_count) == (19, 2)
            and report.path_fan_map.induced_h2_map_is_zero
            and report.endpoint_all_cells_shadow.chain_ranks == (50, 81, 83)
            and report.endpoint_all_cells_shadow.boundary_ranks == (49, 32)
            and report.endpoint_all_cells_shadow.homology
                == ((1, ()), (0, ()), (51, ()))
            and report.endpoint_boundary_dedup_shadow.chain_ranks == (50, 81, 36)
            and report.endpoint_boundary_dedup_shadow.boundary_ranks == (49, 32)
            and report.endpoint_boundary_dedup_shadow.homology
                == ((1, ()), (0, ()), (4, ()))
            and not report.formal_inverse_horn.native_filler_present
            and report.missing_native_filler.same_boundary_native_filler_count == 0
            and report.missing_native_filler.formal_cech_filler_present
            and report.deleted_cell_control.h1_free_rank == 1
            and not report.deleted_cell_control.semantic_equality_restores_missing_declaration
        )
    return _fails_closed(check)


def focused_attacks(
    report: Work139NativeCechReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work139_native_cech_report()
    candidates = (
        ("formal inverse promoted to native", replace(
            report, formal_inverse_horn=of._seal(replace(
                report.formal_inverse_horn, native_rewrite_inverse_present=True,
                digest="",
            )), digest="",
        )),
        ("path quotient mislabeled cellular", replace(
            report, native_to_declared=of._seal(replace(
                report.native_to_declared, cellular_chain_map_claimed=True, digest="",
            )), digest="",
        )),
        ("formal filler promoted to native", replace(
            report, missing_native_filler=of._seal(replace(
                report.missing_native_filler, same_boundary_native_filler_count=1,
                digest="",
            )), digest="",
        )),
        ("groupoid completion removed", replace(
            report, declared=of._seal(replace(
                report.declared, groupoid_completion_required=False, digest="",
            )), digest="",
        )),
        ("native H2 erased", replace(
            report, native=of._seal(replace(
                report.native, homology=((1, ()), (0, ()), (0, ())), digest="",
            )), digest="",
        )),
        ("endpoint shadow promoted to Work120 quotient", replace(
            report, endpoint_all_cells_shadow=of._seal(replace(
                report.endpoint_all_cells_shadow, is_work120_quotient=True,
                digest="",
            )), digest="",
        )),
        ("formal cone policy promoted to native", replace(
            report, path_fan_map=of._seal(replace(
                report.path_fan_map, filler_policy_is_native=True, digest="",
            )), digest="",
        )),
    )
    return tuple((label, not verify_work139_native_cech_report(
        of._seal(candidate), replay_sources=False,
    )) for label, candidate in candidates)


def self_check() -> bool:
    report = build_work139_native_cech_report()
    return (
        verify_work139_native_cech_report(report)
        and all(passed for _label, passed in focused_attacks(report))
    )
