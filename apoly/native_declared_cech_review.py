"""Clean-room review of Work 139's native/declared/Čech separation.

The independent phase in this module imports :mod:`apoly.polygraph` only as
the frozen Work-44 source fixture.  It reconstructs the integer complexes,
the two group presentations, normalized Čech chains, the path-fan matrices,
the formal fillers, and all negative controls without importing either
``semantic_cech`` or ``native_declared_cech``.  The deliberately separate
:func:`review_public_artifacts` function imports those released modules only
after the clean-room report has been built and compares their public records
field-for-field.

The distinction under review is structural: native cells, declared path
relations in a free groupoid, and formal semantic Čech fillers are three
different inventories.  In particular, the formal contraction must not be
read backwards as a constructor for native higher cells.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path
import re
from typing import Callable, Iterable, TypeVar

from . import polygraph as pg


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "HomologyReview",
    "NativeComplexReview", "PresentationReview", "DeclaredQuotientReview",
    "SemanticCechReview", "TypedMapReview", "H2ImageReview",
    "PathFanReview", "CellularShadowReview", "FormalHornReview",
    "MissingFillerReview", "DeletedCellReview", "ControlReview",
    "LeanSurfaceReview", "CleanRoomNativeCechReview",
    "PublicArtifactComparison", "NativeDeclaredCechReview",
    "build_clean_room_review", "review_public_artifacts",
    "build_native_declared_cech_review", "verify_native_declared_cech_review",
    "focused_attack_check", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work139-native-declared-cech-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = (
    "7e33eb9e5c0d4ebee3344d383253fade2726b46c93d4805453b8236512c957ce"
)

Simplex = tuple[int, ...]
SparseEntries = tuple[tuple[Simplex, int], ...]
SparseColumn = tuple[tuple[int, int], ...]
T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    provisional = replace(row, digest="")
    return replace(
        provisional,
        digest=_digest((type(row).__name__, asdict(provisional))),
    )


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _hash_path(relative: str) -> str:
    return hashlib.sha256(
        (Path(__file__).resolve().parents[1] / relative).read_bytes()
    ).hexdigest()


@dataclass(frozen=True, slots=True)
class HomologyReview:
    degree: int
    chain_rank: int
    kernel_rank: int
    image_rank: int
    free_rank: int
    torsion: tuple[int, ...]
    smith_diagonal: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class NativeComplexReview:
    identifier: str
    polygraph_source_sha256: str
    vertex_count: int
    vertex_labels: tuple[str, ...]
    edges: tuple[tuple[int, int, int, str], ...]
    cells: tuple[
        tuple[int, int, int, tuple[int, ...], tuple[int, ...],
              tuple[int, ...], str], ...
    ]
    chain_ranks: tuple[int, ...]
    boundary_shapes: tuple[tuple[int, int], ...]
    boundary_ranks: tuple[int, ...]
    boundary_nonzeros: tuple[int, ...]
    boundary_square_zero: bool
    homology: tuple[HomologyReview, ...]
    all_cell_boundaries_distinct: bool
    native_three_cell_count: int
    semantic_value: str
    semantic_map_constant: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PresentationReview:
    reverse_tree: bool
    tree_edges: tuple[int, ...]
    generator_edges: tuple[int, ...]
    relators: tuple[tuple[int, ...], ...]
    relator_length_census: tuple[tuple[int, int], ...]
    simplified_generator_count: int
    simplified_relator_count: int
    abelian_invariants: tuple[int, ...]
    naturality_words: tuple[tuple[int, ...], ...]
    naturality_words_all_trivial: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DeclaredQuotientReview:
    identifier: str
    source_category: str
    positive_generator_count: int
    formal_inverse_letters_are_native_rewrites: bool
    declared_relations: tuple[
        tuple[int, int, int, tuple[int, ...], tuple[int, ...]], ...
    ]
    endpoint_equality_adds_primitive_relations: bool
    presentations: tuple[PresentationReview, ...]
    connected: bool
    normal_vertex: int
    normal_sections: tuple[tuple[int, tuple[int, ...]], ...]
    normal_section_count: int
    maximum_normal_section_length: int
    thinness_inferred_from_connected_trivial_pi1: bool
    object_count: int
    hom_class_count: int
    directed_path_reachable_pair_count: int
    groupoid_completion_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticCechReview:
    identifier: str
    point_count: int
    semantic_value: str
    root: int
    kernel_pair_arrow_count: int
    unnormalized_chain_ranks: tuple[int, ...]
    normalized_chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    two_skeleton_h2_free_rank: int
    degree_three_is_required_to_kill_two_skeleton_h2: bool
    finite_contraction_controls: tuple[tuple[int, int, int], ...]
    finite_contraction_replays: bool
    selected_formal_three_simplex: Simplex
    selected_boundary_faces: tuple[Simplex, ...]
    full_contractibility_formally_deferred: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TypedMapReview:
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
class H2ImageReview:
    basis_index: int
    source_cycle_entries: tuple[tuple[int, int], ...]
    target_cycle_entries: SparseEntries
    target_cycle_closed: bool
    formal_filler_entries: SparseEntries
    formal_filler_boundary_replays: bool
    target_image_is_zero_chain: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PathFanReview:
    identifier: str
    policy: str
    source_chain_ranks: tuple[int, ...]
    target_full_chain_ranks: tuple[int, ...]
    matrix_shapes: tuple[tuple[int, int], ...]
    matrix_ranks: tuple[int, ...]
    matrix_nonzeros: tuple[int, ...]
    edge_images: tuple[tuple[int, Simplex], ...]
    cell_images: tuple[tuple[int, SparseEntries], ...]
    cell_support_histogram: tuple[tuple[int, int], ...]
    chain_map_edge_checks: int
    chain_map_cell_checks: int
    chain_map_checks_pass: bool
    used_two_simplices: tuple[Simplex, ...]
    native_h2_basis_rank: int
    native_h2_basis_policy: str
    h2_chain_image_rank: int
    h2_chain_kernel_rank: int
    h2_chain_image_smith: tuple[int, ...]
    h2_zero_image_count: int
    h2_nonzero_image_count: int
    h2_images: tuple[H2ImageReview, ...]
    induced_h2_map_is_zero: bool
    filler_policy_is_native: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CellularShadowReview:
    identifier: str
    endpoint_pairs: tuple[tuple[int, int], ...]
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[HomologyReview, ...]
    boundary_columns: tuple[SparseColumn, ...]
    zero_cell_columns: int
    is_work120_quotient: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FormalHornReview:
    simplex: Simplex
    missing_face_index: int
    supplied_faces: tuple[Simplex, ...]
    normalized_boundary: SparseEntries
    root_vertex: int
    root_native_outdegree: int
    native_rewrite_inverse_present: bool
    formal_groupoid_inverse_present: bool
    formal_filler_present: bool
    native_filler_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MissingFillerReview:
    simplex: Simplex
    first_edge: int
    second_edge: int
    direct_edge: int
    missing_signed_boundary: tuple[int, ...]
    edge_endpoints: tuple[tuple[int, int, int], ...]
    all_three_native_edges_present: bool
    same_boundary_native_filler_ids: tuple[int, ...]
    formal_cech_filler_present: bool
    comparison_native_cells: tuple[int, int]
    comparison_boundaries: tuple[tuple[int, ...], tuple[int, ...]]
    comparison_boundaries_distinct: bool
    comparison_fans: tuple[SparseEntries, SparseEntries]
    comparison_endpoint_images_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DeletedCellReview:
    deleted_cell: int
    deleted_boundary: tuple[int, ...]
    remaining_cell_count: int
    boundary_rank: int
    h1_free_rank: int
    h2_free_rank: int
    semantic_cech_h1_free_rank: int
    semantic_equality_restores_missing_declaration: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ControlReview:
    formal_inverse_horn: FormalHornReview
    missing_native_filler: MissingFillerReview
    deleted_cell: DeletedCellReview
    all_controls_sharp: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LeanSurfaceReview:
    relative_path: str
    source_sha256: str
    line_count: int
    imports: tuple[str, ...]
    required_declarations: tuple[str, ...]
    required_declarations_present: bool
    proof_placeholders: tuple[str, ...]
    proof_placeholders_absent: bool
    axiom_print_targets: tuple[str, ...]
    semantic_descent_present: bool
    root_contraction_present: bool
    nonreflection_countermodel_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomNativeCechReview:
    identifier: str
    implementation_boundary: str
    forbidden_modules_imported: tuple[str, ...]
    native: NativeComplexReview
    declared: DeclaredQuotientReview
    semantic: SemanticCechReview
    native_to_declared: TypedMapReview
    declared_to_cech: TypedMapReview
    path_fan: PathFanReview
    endpoint_all_cells_shadow: CellularShadowReview
    endpoint_boundary_dedup_shadow: CellularShadowReview
    controls: ControlReview
    lean_surface: LeanSurfaceReview
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    module_boundary: tuple[str, ...]
    production_identifier: str
    production_report_digest: str
    production_expected_digest: str
    semantic_certificate_digest: str
    production_source_sha256: str
    semantic_source_sha256: str
    production_verifier_passes: bool
    semantic_certificate_verifier_passes: bool
    semantic_input_attacks_rejected: bool
    native_inventory_exact: bool
    native_integer_data_exact: bool
    declared_relations_exact: bool
    declared_quotient_evidence_exact: bool
    semantic_layer_exact: bool
    typed_layer_maps_exact: bool
    path_fan_equations_exact: bool
    path_fan_census_exact: bool
    h2_basis_and_image_exact: bool
    h2_formal_fillers_exact: bool
    endpoint_shadows_exact: bool
    horn_and_deletion_controls_exact: bool
    lean_surface_complete: bool
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NativeDeclaredCechReview:
    identifier: str
    clean_room: CleanRoomNativeCechReview
    public_comparison: PublicArtifactComparison
    digest: str


@dataclass(slots=True)
class _FixtureData:
    fiber: object
    cells: tuple[object, ...]
    d1: object
    d2: object


def _chain(
    degree: int, point_count: int,
    terms: Iterable[tuple[Simplex, int]],
) -> SparseEntries:
    if type(degree) is not int or degree < 0 or point_count < 1:
        raise ValueError("invalid clean-room Čech chain type")
    coefficients: Counter[Simplex] = Counter()
    for simplex, coefficient in terms:
        simplex = tuple(simplex)
        if (
            type(coefficient) is not int
            or len(simplex) != degree + 1
            or any(type(point) is not int or not 0 <= point < point_count
                   for point in simplex)
        ):
            raise ValueError("invalid clean-room Čech term")
        if any(left == right for left, right in zip(simplex, simplex[1:])):
            continue
        coefficients[simplex] += coefficient
    return tuple(sorted(
        (simplex, int(coefficient))
        for simplex, coefficient in coefficients.items() if coefficient
    ))


def _add_chains(
    degree: int, point_count: int, *chains: SparseEntries,
) -> SparseEntries:
    return _chain(
        degree, point_count,
        (term for entries in chains for term in entries),
    )


def _scale_chain(
    degree: int, point_count: int, coefficient: int, entries: SparseEntries,
) -> SparseEntries:
    return _chain(
        degree, point_count,
        ((simplex, coefficient * value) for simplex, value in entries),
    )


def _boundary(
    degree: int, point_count: int, entries: SparseEntries,
) -> SparseEntries:
    if degree < 1:
        raise ValueError("the unaugmented zero boundary is not represented")
    return _chain(
        degree - 1, point_count,
        (
            (simplex[:index] + simplex[index + 1:],
             coefficient * (-1 if index % 2 else 1))
            for simplex, coefficient in entries
            for index in range(degree + 1)
        ),
    )


def _root_cone(
    degree: int, point_count: int, entries: SparseEntries, root: int,
) -> SparseEntries:
    return _chain(
        degree + 1, point_count,
        (((root,) + simplex, coefficient) for simplex, coefficient in entries),
    )


def _sparse_column(column: object) -> SparseColumn:
    return tuple(
        (index, int(value)) for index, value in enumerate(column) if value
    )


def _smith_diagonal(matrix_: object) -> tuple[int, ...]:
    diagonal, _left, _right = matrix_.smith_form()
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )


def _homology_reviews(
    chain_ranks: tuple[int, ...], boundaries: tuple[object, ...],
) -> tuple[HomologyReview, ...]:
    from sage.all import ZZ, identity_matrix, matrix

    rows = []
    for degree, chain_rank in enumerate(chain_ranks):
        kernel = (
            identity_matrix(ZZ, chain_rank)
            if degree == 0 else boundaries[degree - 1].right_kernel_matrix()
        )
        if degree < len(boundaries):
            image = boundaries[degree]
            coordinates = matrix(ZZ, kernel.transpose().solve_right(image))
        else:
            coordinates = matrix(ZZ, kernel.nrows(), 0)
        smith = _smith_diagonal(coordinates)
        image_rank = int(coordinates.rank())
        rows.append(_seal(HomologyReview(
            degree, chain_rank, kernel.nrows(), image_rank,
            kernel.nrows() - image_rank,
            tuple(value for value in smith if value > 1), smith, "",
        )))
    return tuple(rows)


@lru_cache(maxsize=1)
def _fixture() -> _FixtureData:
    from sage.all import ZZ, matrix

    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("the frozen Work-44 source fixture is unresolved")
    d1 = matrix(ZZ, len(fiber.vertices), len(fiber.edges))
    for edge in fiber.edges:
        d1[edge.source, edge.id] -= 1
        d1[edge.target, edge.id] += 1
    d2 = matrix(ZZ, len(fiber.edges), len(cells))
    for column, cell in enumerate(cells):
        signed_boundary = tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        )
        for signed in signed_boundary:
            d2[abs(signed) - 1, column] += 1 if signed > 0 else -1
    return _FixtureData(fiber, tuple(cells), d1, d2)


def _native_review(data: _FixtureData) -> NativeComplexReview:
    fiber, cells, d1, d2 = data.fiber, data.cells, data.d1, data.d2
    edges = tuple(
        (edge.id, edge.source, edge.target, edge.label) for edge in fiber.edges
    )
    cell_rows = []
    for cell in cells:
        boundary = tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        )
        cell_rows.append((
            cell.id, cell.branching.source, cell.common_target,
            tuple(cell.left), tuple(cell.right), boundary, cell.kind,
        ))
    homology = _homology_reviews((50, 111, 83), (d1, d2))
    columns = tuple(_sparse_column(d2.column(index)) for index in range(d2.ncols()))
    return _seal(NativeComplexReview(
        "native/work44-X_x", _hash_path("apoly/polygraph.py"),
        len(fiber.vertices), tuple(pg.pretty(term) for term in fiber.vertices),
        edges, tuple(cell_rows), (50, 111, 83),
        ((d1.nrows(), d1.ncols()), (d2.nrows(), d2.ncols())),
        (int(d1.rank()), int(d2.rank())),
        (sum(bool(value) for value in d1.list()),
         sum(bool(value) for value in d2.list())),
        bool(d1 * d2 == 0), homology, len(columns) == len(set(columns)),
        0, "x", True, "",
    ))


def _maximal_tree(fiber: object, reverse: bool) -> tuple[int, ...]:
    parent = list(range(len(fiber.vertices)))

    def root(vertex: int) -> int:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    chosen = []
    ordering = list(range(len(fiber.edges)))
    if reverse:
        ordering.reverse()
    for edge_id in ordering:
        edge = fiber.edges[edge_id]
        left, right = root(edge.source), root(edge.target)
        if left != right:
            parent[left] = right
            chosen.append(edge_id)
    return tuple(sorted(chosen))


def _freely_reduce(word: Iterable[int]) -> tuple[int, ...]:
    stack: list[int] = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def _presentation_data(
    fiber: object, cells: tuple[object, ...], reverse: bool,
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[tuple[int, ...], ...]]:
    tree = _maximal_tree(fiber, reverse)
    tree_set = set(tree)
    generators = tuple(
        edge.id for edge in fiber.edges if edge.id not in tree_set
    )
    generator_index = {edge: index + 1 for index, edge in enumerate(generators)}
    relators = []
    for cell in cells:
        boundary = tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        )
        word = []
        for signed in boundary:
            edge_id = abs(signed) - 1
            if edge_id in generator_index:
                letter = generator_index[edge_id]
                word.append(letter if signed > 0 else -letter)
        relators.append(_freely_reduce(word))
    return tree, generators, tuple(relators)


def _directed_section(fiber: object, normal: int) -> dict[int, tuple[int, ...]]:
    result = {}
    for start in range(len(fiber.vertices)):
        paths: dict[int, tuple[int, ...]] = {start: ()}
        queue = deque((start,))
        while queue and normal not in paths:
            source = queue.popleft()
            for edge_id in fiber.outgoing[source]:
                target = fiber.edges[edge_id].target
                if target not in paths:
                    paths[target] = paths[source] + (edge_id,)
                    queue.append(target)
        if normal not in paths:
            raise AssertionError("the claimed directed normal section is absent")
        result[start] = paths[normal]
    return result


def _naturality_words(
    fiber: object, generator_edges: tuple[int, ...],
    section: dict[int, tuple[int, ...]],
) -> tuple[tuple[int, ...], ...]:
    generator_index = {
        edge_id: index + 1 for index, edge_id in enumerate(generator_edges)
    }
    words = []
    for edge in fiber.edges:
        left = (edge.id,) + section[edge.target]
        right = section[edge.source]
        signed_boundary = tuple(item + 1 for item in left) + tuple(
            -(item + 1) for item in reversed(right)
        )
        word = []
        for signed in signed_boundary:
            edge_id = abs(signed) - 1
            if edge_id in generator_index:
                letter = generator_index[edge_id]
                word.append(letter if signed > 0 else -letter)
        words.append(_freely_reduce(word))
    return tuple(words)


def _group_evidence(
    generator_count: int, relators: tuple[tuple[int, ...], ...],
    words: tuple[tuple[int, ...], ...],
) -> tuple[int, int, tuple[int, ...], bool]:
    from sage.all import FreeGroup

    free = FreeGroup(generator_count, names=tuple(
        f"g{index}" for index in range(generator_count)
    ))
    generators = free.gens()

    def evaluate(word: tuple[int, ...]):
        value = free.one()
        for letter in word:
            generator = generators[abs(letter) - 1]
            value *= generator if letter > 0 else generator ** -1
        return value

    quotient = free / [evaluate(word) for word in relators]
    simplified = quotient.simplified()
    trivial = all(bool(quotient(evaluate(word)).is_one()) for word in words)
    return (
        int(simplified.ngens()), len(simplified.relations()),
        tuple(int(value) for value in quotient.abelian_invariants()), trivial,
    )


def _connected(fiber: object) -> bool:
    adjacency = {vertex: set() for vertex in range(len(fiber.vertices))}
    for edge in fiber.edges:
        adjacency[edge.source].add(edge.target)
        adjacency[edge.target].add(edge.source)
    reached = {0}
    queue = deque((0,))
    while queue:
        vertex = queue.popleft()
        for neighbor in adjacency[vertex]:
            if neighbor not in reached:
                reached.add(neighbor)
                queue.append(neighbor)
    return len(reached) == len(fiber.vertices)


def _directed_reachable_pair_count(fiber: object) -> int:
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


def _declared_review(data: _FixtureData) -> DeclaredQuotientReview:
    fiber, cells = data.fiber, data.cells
    normal = fiber.vertex_index[pg.X]
    section = _directed_section(fiber, normal)
    presentation_rows = []
    for reverse in (False, True):
        tree, generators, relators = _presentation_data(fiber, cells, reverse)
        words = _naturality_words(fiber, generators, section)
        simplified_generators, simplified_relators, abelian, trivial = (
            _group_evidence(len(generators), relators, words)
        )
        presentation_rows.append(_seal(PresentationReview(
            reverse, tree, generators, relators,
            tuple(sorted(Counter(map(len, relators)).items())),
            simplified_generators, simplified_relators, abelian, words,
            trivial, "",
        )))
    connected = _connected(fiber)
    trivial_pi1 = all(
        row.simplified_generator_count == 0
        and row.simplified_relator_count == 0
        and row.naturality_words_all_trivial
        for row in presentation_rows
    )
    relations = tuple(
        (cell.id, cell.branching.source, cell.common_target,
         tuple(cell.left), tuple(cell.right)) for cell in cells
    )
    return _seal(DeclaredQuotientReview(
        "declared/FreeG(Work44-1-skeleton)/83-path-pairs",
        "free-groupoid-on-directed-native-generators", len(fiber.edges), False,
        relations, False, tuple(presentation_rows), connected, normal,
        tuple(sorted(section.items())), len(section),
        max(map(len, section.values())), connected and trivial_pi1,
        len(fiber.vertices), len(fiber.vertices) ** 2,
        _directed_reachable_pair_count(fiber), True, "",
    ))


def _finite_contraction_control(
    point_count: int, maximum_degree: int,
) -> tuple[tuple[int, int, int], bool]:
    root = 0
    checked = 0
    replays = True
    for degree in range(1, maximum_degree + 1):
        for simplex in product(range(point_count), repeat=degree + 1):
            basis = _chain(degree, point_count, ((simplex, 1),))
            if not basis:
                continue
            cone = _root_cone(degree, point_count, basis, root)
            left = _boundary(degree + 1, point_count, cone)
            right = _root_cone(
                degree - 1, point_count,
                _boundary(degree, point_count, basis), root,
            )
            replays = replays and _add_chains(
                degree, point_count, left, right,
            ) == basis
            checked += 1
    return (point_count, maximum_degree, checked), replays


def _semantic_review(point_count: int, root: int) -> SemanticCechReview:
    controls = tuple(_finite_contraction_control(size, 3) for size in range(1, 5))
    selected = (0, 1, 2, 3)
    faces = tuple(
        selected[:index] + selected[index + 1:] for index in range(4)
    )
    normalized = tuple(
        point_count * (point_count - 1) ** degree for degree in range(4)
    )
    boundary_ranks = tuple((point_count - 1) ** degree for degree in range(1, 4))
    return _seal(SemanticCechReview(
        "semantic/Cech(constant-x)", point_count, "x", root,
        point_count ** 2,
        tuple(point_count ** (degree + 1) for degree in range(4)),
        normalized, boundary_ranks,
        ((1, ()), (0, ()), (0, ()), (0, ())),
        normalized[2] - boundary_ranks[1],
        boundary_ranks[2] == normalized[2] - boundary_ranks[1],
        tuple(control for control, _passes in controls),
        all(passes for _control, passes in controls), selected, faces, True, "",
    ))


def _typed_map_reviews(
    native: NativeComplexReview, declared: DeclaredQuotientReview,
) -> tuple[TypedMapReview, TypedMapReview]:
    first = _seal(TypedMapReview(
        "q/native-paths-to-declared-quotient",
        "free-groupoid-on-native-1-skeleton", "Work120-two-quotient-groupoid",
        "canonical-quotient-functor", "identity-on-50-objects",
        native.chain_ranks[1], native.chain_ranks[2], True, False,
        "exactly the frozen Work44 path pairs", False, "", False, "",
    ))
    second = _seal(TypedMapReview(
        "Zbar/declared-quotient-to-semantic-kernel-pair",
        "Work120-two-quotient-groupoid", "constant-map-kernel-pair-groupoid",
        "bounded-groupoid-isomorphism", "identity-on-50-objects",
        declared.hom_class_count,
        len(declared.presentations[0].naturality_words), True, True,
        "frozen Work44: connected + exact trivial pi1 + normal sections", True,
        "(u,v) maps to eta_u followed by the formal inverse of eta_v",
        False, "",
    ))
    return first, second


def _path_vertices(
    fiber: object, start: int, path: tuple[int, ...],
) -> tuple[int, ...]:
    vertices = [start]
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise AssertionError("a native fixture path is not composable")
        current = edge.target
        vertices.append(current)
    return tuple(vertices)


def _path_fan(
    fiber: object, start: int, path: tuple[int, ...],
) -> SparseEntries:
    vertices = _path_vertices(fiber, start, path)
    return _chain(
        2, len(fiber.vertices),
        (((vertices[0], vertices[index - 1], vertices[index]), 1)
         for index in range(1, len(vertices))),
    )


def _mapped_path(fiber: object, path: tuple[int, ...]) -> SparseEntries:
    return _chain(
        1, len(fiber.vertices),
        (((fiber.edges[edge_id].source, fiber.edges[edge_id].target), 1)
         for edge_id in path),
    )


def _path_fan_review(data: _FixtureData, root: int) -> PathFanReview:
    from sage.all import ZZ, matrix

    fiber, cells, d2 = data.fiber, data.cells, data.d2
    point_count = len(fiber.vertices)
    cell_chains: list[SparseEntries] = []
    cell_checks = []
    for cell in cells:
        left = _path_fan(fiber, cell.branching.source, tuple(cell.left))
        right = _path_fan(fiber, cell.branching.source, tuple(cell.right))
        image = _add_chains(
            2, point_count, left,
            _scale_chain(2, point_count, -1, right),
        )
        mapped_boundary = _add_chains(
            1, point_count, _mapped_path(fiber, tuple(cell.left)),
            _scale_chain(
                1, point_count, -1, _mapped_path(fiber, tuple(cell.right)),
            ),
        )
        cell_checks.append(_boundary(2, point_count, image) == mapped_boundary)
        cell_chains.append(image)

    used = tuple(sorted({
        simplex for chain in cell_chains for simplex, _coefficient in chain
    }))
    used_index = {simplex: index for index, simplex in enumerate(used)}
    f2 = matrix(ZZ, len(used), len(cells))
    for column, entries in enumerate(cell_chains):
        for simplex, coefficient in entries:
            f2[used_index[simplex], column] += coefficient

    endpoint_pairs = tuple(sorted({
        (edge.source, edge.target) for edge in fiber.edges
    }))
    endpoint_index = {pair: index for index, pair in enumerate(endpoint_pairs)}
    f1 = matrix(ZZ, len(endpoint_pairs), len(fiber.edges))
    for edge in fiber.edges:
        f1[endpoint_index[(edge.source, edge.target)], edge.id] = 1

    native_h2 = d2.right_kernel_matrix()
    witnesses = []
    image_columns = []
    for basis_index, row in enumerate(native_h2.rows()):
        target = _chain(
            2, point_count,
            (
                (simplex, int(row[cell_id]) * coefficient)
                for cell_id, entries in enumerate(cell_chains)
                for simplex, coefficient in entries
            ),
        )
        closed = not _boundary(2, point_count, target)
        filler = _root_cone(2, point_count, target, root)
        replays = closed and _boundary(3, point_count, filler) == target
        witnesses.append(_seal(H2ImageReview(
            basis_index,
            tuple((index, int(value)) for index, value in enumerate(row) if value),
            target, closed, filler, replays, not target, "",
        )))
        target_dict = dict(target)
        image_columns.append(tuple(target_dict.get(simplex, 0) for simplex in used))
    h2_image = (
        matrix(ZZ, image_columns).transpose()
        if image_columns else matrix(ZZ, len(used), 0)
    )
    smith = _smith_diagonal(h2_image)

    edge_checks = 0
    for edge in fiber.edges:
        edge_chain = _chain(
            1, point_count, (((edge.source, edge.target), 1),),
        )
        expected = _chain(
            0, point_count, (((edge.target,), 1), ((edge.source,), -1)),
        )
        edge_checks += _boundary(1, point_count, edge_chain) == expected
    histogram = tuple(sorted(Counter(map(len, cell_chains)).items()))
    image_rank = int(h2_image.rank())
    return _seal(PathFanReview(
        "native-to-cech/path-fan/v1",
        "F0(v)=[v], F1(e)=[s(e),t(e)], F2(c)=fan(left)-fan(right)",
        (50, 111, 83),
        tuple(point_count * (point_count - 1) ** degree for degree in range(3)),
        ((50, 50), (point_count * (point_count - 1), 111),
         (point_count * (point_count - 1) ** 2, 83)),
        (50, int(f1.rank()), int(f2.rank())),
        (50, sum(bool(value) for value in f1.list()),
         sum(bool(value) for value in f2.list())),
        tuple((edge.id, (edge.source, edge.target)) for edge in fiber.edges),
        tuple((cell.id, entries) for cell, entries in zip(
            cells, cell_chains, strict=True,
        )),
        histogram, edge_checks, sum(cell_checks),
        edge_checks == len(fiber.edges) and all(cell_checks), used,
        native_h2.nrows(),
        "Sage integral right-kernel basis in frozen column order",
        image_rank, native_h2.nrows() - image_rank, smith,
        sum(not witness.target_cycle_entries for witness in witnesses),
        sum(bool(witness.target_cycle_entries) for witness in witnesses),
        tuple(witnesses),
        all(witness.target_cycle_closed
            and witness.formal_filler_boundary_replays for witness in witnesses),
        False, "",
    ))


def _shadow_review(
    identifier: str, endpoint_pairs: tuple[tuple[int, int], ...],
    d1: object, d2: object,
) -> CellularShadowReview:
    chain_ranks = (d1.nrows(), d1.ncols(), d2.ncols())
    homology = _homology_reviews(chain_ranks, (d1, d2))
    columns = tuple(_sparse_column(d2.column(index)) for index in range(d2.ncols()))
    return _seal(CellularShadowReview(
        identifier, endpoint_pairs, chain_ranks,
        (int(d1.rank()), int(d2.rank())), homology, columns,
        sum(not column for column in columns), False, "",
    ))


def _cellular_shadow_reviews(
    data: _FixtureData,
) -> tuple[CellularShadowReview, CellularShadowReview]:
    from sage.all import ZZ, matrix

    fiber, cells = data.fiber, data.cells
    endpoint_pairs = tuple(sorted({
        (edge.source, edge.target) for edge in fiber.edges
    }))
    endpoint_index = {pair: index for index, pair in enumerate(endpoint_pairs)}
    d1 = matrix(ZZ, len(fiber.vertices), len(endpoint_pairs))
    for column, (source, target) in enumerate(endpoint_pairs):
        d1[source, column] -= 1
        d1[target, column] += 1
    d2 = matrix(ZZ, len(endpoint_pairs), len(cells))
    for column, cell in enumerate(cells):
        boundary = tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        )
        for signed in boundary:
            edge = fiber.edges[abs(signed) - 1]
            d2[endpoint_index[(edge.source, edge.target)], column] += (
                1 if signed > 0 else -1
            )
    all_cells = _shadow_review(
        "shadow/endpoint-all-cells", endpoint_pairs, d1, d2,
    )
    dense_columns = []
    for column in range(d2.ncols()):
        vector = tuple(int(value) for value in d2.column(column))
        negative = tuple(-value for value in vector)
        dense_columns.append(min(vector, negative))
    unique = tuple(dict.fromkeys(dense_columns))
    dedup_d2 = matrix(ZZ, unique).transpose()
    dedup = _shadow_review(
        "shadow/endpoint-signed-boundary-dedup", endpoint_pairs, d1, dedup_d2,
    )
    return all_cells, dedup


def _controls_review(
    data: _FixtureData, semantic: SemanticCechReview,
) -> ControlReview:
    from sage.all import ZZ, matrix

    fiber, cells = data.fiber, data.cells
    point_count = len(fiber.vertices)
    root = fiber.vertex_index[pg.X]
    horn_simplex = (root, 0, root)
    horn_boundary = _boundary(
        2, point_count, _chain(2, point_count, ((horn_simplex, 1),)),
    )
    supplied_faces = ((0, root), (root, 0))
    horn = _seal(FormalHornReview(
        horn_simplex, 1, supplied_faces, horn_boundary, root,
        len(fiber.outgoing[root]), False, True,
        horn_boundary == _chain(
            1, point_count, ((face, 1) for face in supplied_faces),
        ),
        False, "",
    ))

    first_edge, second_edge, direct_edge = 27, 46, 29
    missing_boundary = (
        first_edge + 1, second_edge + 1, -(direct_edge + 1),
    )
    edge_endpoints = tuple(
        (edge_id, fiber.edges[edge_id].source, fiber.edges[edge_id].target)
        for edge_id in (first_edge, second_edge, direct_edge)
    )
    matching = tuple(
        cell.id for cell in cells
        if tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        ) == missing_boundary
    )
    c23, c24 = cells[23], cells[24]
    boundaries = tuple(
        tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        ) for cell in (c23, c24)
    )
    fans = tuple(
        _path_fan(fiber, cell.branching.source, tuple(cell.left))
        for cell in (c23, c24)
    )
    missing = _seal(MissingFillerReview(
        (11, 20, 10), first_edge, second_edge, direct_edge,
        missing_boundary, edge_endpoints,
        edge_endpoints == ((27, 11, 20), (46, 20, 10), (29, 11, 10)),
        matching, True, (23, 24), (boundaries[0], boundaries[1]),
        boundaries[0] != boundaries[1], (fans[0], fans[1]),
        fans[0] == fans[1], "",
    ))

    kept = tuple(cell for cell in cells if cell.id != 6)
    deleted_d2 = matrix(ZZ, len(fiber.edges), len(kept))
    for column, cell in enumerate(kept):
        boundary = tuple(edge + 1 for edge in cell.left) + tuple(
            -(edge + 1) for edge in reversed(cell.right)
        )
        for signed in boundary:
            deleted_d2[abs(signed) - 1, column] += 1 if signed > 0 else -1
    homology = _homology_reviews(
        (len(fiber.vertices), len(fiber.edges), len(kept)),
        (data.d1, deleted_d2),
    )
    deleted_cell = cells[6]
    deleted_boundary = tuple(edge + 1 for edge in deleted_cell.left) + tuple(
        -(edge + 1) for edge in reversed(deleted_cell.right)
    )
    deleted = _seal(DeletedCellReview(
        6, deleted_boundary, len(kept), int(deleted_d2.rank()),
        homology[1].free_rank, homology[2].free_rank,
        semantic.homology[1][0], False, "",
    ))
    return _seal(ControlReview(
        horn, missing, deleted,
        bool(
            horn.formal_groupoid_inverse_present
            and horn.formal_filler_present
            and not horn.native_rewrite_inverse_present
            and not horn.native_filler_present
            and not missing.same_boundary_native_filler_ids
            and missing.formal_cech_filler_present
            and missing.comparison_boundaries_distinct
            and missing.comparison_endpoint_images_equal
            and deleted.h1_free_rank == 1
            and not deleted.semantic_equality_restores_missing_declaration
        ), "",
    ))


def _strip_lean_comments(source: str) -> str:
    previous = None
    while previous != source:
        previous = source
        source = re.sub(r"/-.*?-/", "", source, flags=re.DOTALL)
    return re.sub(r"--[^\n]*", "", source)


def _lean_surface_review() -> LeanSurfaceReview:
    relative = "env-lean/EnvLean/NativeCechSeparation.lean"
    path = Path(__file__).resolve().parents[1] / relative
    source = path.read_text(encoding="utf-8")
    code = _strip_lean_comments(source)
    required = (
        "SemanticKernel", "semanticKernelFunctor", "semanticKernel_isThin",
        "semanticKernelRespectsCells", "pathQuotientToSemanticKernel",
        "pathQuotientToSemanticKernel_spec", "GeneratedParallelComplete",
        "quotient_maps_equal_of_generatedParallelComplete", "CechSimplex",
        "SparseCechChain", "prependRoot", "cechSimplexBoundary",
        "cechBoundary", "cechBoundary_prependRoot",
        "cechSimplexBoundary_squared", "cechBoundary_squared",
        "cech_cycle_has_formal_filler", "NativeCellBetween", "FormalTwoHorn",
        "NativeCellBetween.toFormalTwoHorn", "formalTwoHorn_without_nativeCell",
    )
    present = all(re.search(
        rf"\b(?:abbrev|def|instance|structure|theorem)\s+{re.escape(name)}\b",
        code,
    ) for name in required)
    placeholders = tuple(sorted(set(re.findall(
        r"\b(?:sorry|admit|axiom)\b", code,
    ))))
    imports = tuple(re.findall(r"^import\s+([^\s]+)", code, flags=re.MULTILINE))
    print_targets = tuple(re.findall(
        r"^#print\s+axioms\s+([^\s]+)", code, flags=re.MULTILINE,
    ))
    return _seal(LeanSurfaceReview(
        relative, hashlib.sha256(path.read_bytes()).hexdigest(),
        len(source.splitlines()), imports, required, bool(present),
        placeholders, not placeholders, print_targets,
        bool(
            "descend presentation" in code
            and "semanticKernelRespectsCells" in code
            and "GeneratedParallelComplete" in code
        ),
        bool(
            "cechBoundary (prependRoot root chain)" in code
            and "cech_cycle_has_formal_filler" in code
            and "cechBoundary_squared" in code
        ),
        bool(
            "emptyTypedTwoPresentation" in code
            and "formalTwoHorn_without_nativeCell" in code
            and "native.cell.elim" in code
        ), "",
    ))


@lru_cache(maxsize=1)
def _assemble_clean_room() -> CleanRoomNativeCechReview:
    data = _fixture()
    native = _native_review(data)
    declared = _declared_review(data)
    semantic = _semantic_review(len(data.fiber.vertices), declared.normal_vertex)
    first_map, second_map = _typed_map_reviews(native, declared)
    path_fan = _path_fan_review(data, declared.normal_vertex)
    shadow_all, shadow_dedup = _cellular_shadow_reviews(data)
    controls = _controls_review(data, semantic)
    return _seal(CleanRoomNativeCechReview(
        REVIEW_IDENTIFIER + "/independent",
        "polygraph as frozen Work-44 inventory; independent stdlib traversal, "
        "normalization, group-presentation construction, and Sage exact "
        "integer linear algebra",
        (), native, declared, semantic, first_map, second_map, path_fan,
        shadow_all, shadow_dedup, controls, _lean_surface_review(),
        (
            "formal groupoid inverses are not native directed rewrites",
            "semantic endpoint equality adds no primitive native relation",
            "the path-fan comparison policy is not the categorical quotient map",
            "formal Čech three-chain fillers are not native three-cells",
            "neither endpoint cellular shadow is the Work-120 quotient",
            "no unrestricted semantic completeness or native contractibility is claimed",
        ), "",
    ))


def _homology_signature(
    rows: tuple[HomologyReview, ...],
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in rows)


def _clean_room_valid(review: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(review, CleanRoomNativeCechReview)
        and review == _assemble_clean_room()
        and review.identifier == REVIEW_IDENTIFIER + "/independent"
        and review.forbidden_modules_imported == ()
        and _sealed(review.native, NativeComplexReview)
        and all(_sealed(row, HomologyReview) for row in review.native.homology)
        and review.native.polygraph_source_sha256
            == _hash_path("apoly/polygraph.py")
        and review.native.chain_ranks == (50, 111, 83)
        and review.native.boundary_shapes == ((50, 111), (111, 83))
        and review.native.boundary_ranks == (49, 62)
        and review.native.boundary_square_zero
        and _homology_signature(review.native.homology)
            == ((1, ()), (0, ()), (21, ()))
        and review.native.all_cell_boundaries_distinct
        and review.native.native_three_cell_count == 0
        and _sealed(review.declared, DeclaredQuotientReview)
        and all(_sealed(row, PresentationReview)
                for row in review.declared.presentations)
        and len(review.declared.declared_relations) == 83
        and tuple(len(row.tree_edges) for row in review.declared.presentations)
            == (49, 49)
        and tuple(len(row.generator_edges) for row in review.declared.presentations)
            == (62, 62)
        and tuple(len(row.relators) for row in review.declared.presentations)
            == (83, 83)
        and review.declared.presentations[0].relator_length_census
            == ((1, 27), (2, 31), (3, 24), (4, 1))
        and all(row.simplified_generator_count == 0
                and row.simplified_relator_count == 0
                and row.abelian_invariants == ()
                and len(row.naturality_words) == 111
                and row.naturality_words_all_trivial
                for row in review.declared.presentations)
        and review.declared.connected
        and review.declared.normal_vertex == 49
        and review.declared.normal_section_count == 50
        and review.declared.maximum_normal_section_length == 3
        and review.declared.thinness_inferred_from_connected_trivial_pi1
        and review.declared.hom_class_count == 2500
        and review.declared.directed_path_reachable_pair_count == 273
        and review.declared.groupoid_completion_required
        and not review.declared.formal_inverse_letters_are_native_rewrites
        and not review.declared.endpoint_equality_adds_primitive_relations
        and _sealed(review.semantic, SemanticCechReview)
        and review.semantic.normalized_chain_ranks
            == (50, 2450, 120050, 5882450)
        and review.semantic.boundary_ranks == (49, 2401, 117649)
        and review.semantic.homology
            == ((1, ()), (0, ()), (0, ()), (0, ()))
        and review.semantic.two_skeleton_h2_free_rank == 117649
        and review.semantic.degree_three_is_required_to_kill_two_skeleton_h2
        and review.semantic.finite_contraction_controls
            == ((1, 3, 0), (2, 3, 6), (3, 3, 42), (4, 3, 156))
        and review.semantic.finite_contraction_replays
        and _sealed(review.native_to_declared, TypedMapReview)
        and _sealed(review.declared_to_cech, TypedMapReview)
        and not review.native_to_declared.cellular_chain_map_claimed
        and review.declared_to_cech.is_isomorphism
        and not review.declared_to_cech.cellular_chain_map_claimed
        and _sealed(review.path_fan, PathFanReview)
        and all(_sealed(row, H2ImageReview) for row in review.path_fan.h2_images)
        and review.path_fan.matrix_shapes
            == ((50, 50), (2450, 111), (120050, 83))
        and review.path_fan.matrix_ranks == (50, 81, 34)
        and review.path_fan.matrix_nonzeros == (50, 111, 91)
        and review.path_fan.cell_support_histogram == ((0, 33), (1, 9), (2, 41))
        and review.path_fan.chain_map_edge_checks == 111
        and review.path_fan.chain_map_cell_checks == 83
        and review.path_fan.chain_map_checks_pass
        and len(review.path_fan.used_two_simplices) == 59
        and review.path_fan.native_h2_basis_rank == 21
        and review.path_fan.native_h2_basis_policy
            == "Sage integral right-kernel basis in frozen column order"
        and review.path_fan.h2_chain_image_rank == 2
        and review.path_fan.h2_chain_kernel_rank == 19
        and review.path_fan.h2_chain_image_smith == (1, 1)
        and (review.path_fan.h2_zero_image_count,
             review.path_fan.h2_nonzero_image_count) == (19, 2)
        and sum(not row.target_image_is_zero_chain
                and len(row.target_cycle_entries) == 6
                and len(row.formal_filler_entries) == 6
                for row in review.path_fan.h2_images) == 2
        and all(row.target_cycle_closed
                and row.formal_filler_boundary_replays
                and row.target_image_is_zero_chain == (not row.target_cycle_entries)
                for row in review.path_fan.h2_images)
        and review.path_fan.induced_h2_map_is_zero
        and not review.path_fan.filler_policy_is_native
        and _sealed(review.endpoint_all_cells_shadow, CellularShadowReview)
        and all(_sealed(row, HomologyReview)
                for row in review.endpoint_all_cells_shadow.homology)
        and review.endpoint_all_cells_shadow.chain_ranks == (50, 81, 83)
        and review.endpoint_all_cells_shadow.boundary_ranks == (49, 32)
        and _homology_signature(review.endpoint_all_cells_shadow.homology)
            == ((1, ()), (0, ()), (51, ()))
        and review.endpoint_all_cells_shadow.zero_cell_columns == 33
        and not review.endpoint_all_cells_shadow.is_work120_quotient
        and _sealed(
            review.endpoint_boundary_dedup_shadow, CellularShadowReview,
        )
        and all(_sealed(row, HomologyReview)
                for row in review.endpoint_boundary_dedup_shadow.homology)
        and review.endpoint_boundary_dedup_shadow.chain_ranks == (50, 81, 36)
        and review.endpoint_boundary_dedup_shadow.boundary_ranks == (49, 32)
        and _homology_signature(review.endpoint_boundary_dedup_shadow.homology)
            == ((1, ()), (0, ()), (4, ()))
        and review.endpoint_boundary_dedup_shadow.zero_cell_columns == 1
        and not review.endpoint_boundary_dedup_shadow.is_work120_quotient
        and _sealed(review.controls, ControlReview)
        and _sealed(review.controls.formal_inverse_horn, FormalHornReview)
        and _sealed(review.controls.missing_native_filler, MissingFillerReview)
        and _sealed(review.controls.deleted_cell, DeletedCellReview)
        and review.controls.formal_inverse_horn.simplex == (49, 0, 49)
        and review.controls.formal_inverse_horn.root_native_outdegree == 0
        and review.controls.missing_native_filler.missing_signed_boundary
            == (28, 47, -30)
        and review.controls.missing_native_filler.same_boundary_native_filler_ids
            == ()
        and review.controls.missing_native_filler.comparison_boundaries
            == ((28, 46, -30), (29, 46, -30))
        and review.controls.deleted_cell.deleted_cell == 6
        and review.controls.deleted_cell.remaining_cell_count == 82
        and review.controls.deleted_cell.boundary_rank == 61
        and review.controls.deleted_cell.h1_free_rank == 1
        and review.controls.deleted_cell.h2_free_rank == 21
        and review.controls.all_controls_sharp
        and _sealed(review.lean_surface, LeanSurfaceReview)
        and review.lean_surface.source_sha256
            == _hash_path(review.lean_surface.relative_path)
        and review.lean_surface.required_declarations_present
        and review.lean_surface.proof_placeholders_absent
        and review.lean_surface.semantic_descent_present
        and review.lean_surface.root_contraction_present
        and review.lean_surface.nonreflection_countermodel_present
        and len(review.retained_nonclaims) == 6
    ))


def build_clean_room_review() -> CleanRoomNativeCechReview:
    """Build the independent report before either production module is imported."""

    result = _assemble_clean_room()
    if not _clean_room_valid(result):
        raise AssertionError("invalid clean-room Work-139 reconstruction")
    return result


def _public_homology(rows: Iterable[object]) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in rows)


def _public_map_payload(row: object) -> tuple[object, ...]:
    return (
        row.identifier, row.source_kind, row.target_kind, row.map_kind,
        row.object_map, row.generator_or_hom_count,
        row.relation_or_inverse_check_count, row.respects_declared_cells,
        row.is_isomorphism, row.completeness_scope, row.reverse_map_present,
        row.reverse_map_policy, row.cellular_chain_map_claimed,
    )


def _clean_map_payload(row: TypedMapReview) -> tuple[object, ...]:
    return (
        row.identifier, row.source_kind, row.target_kind, row.map_kind,
        row.object_map, row.generator_or_hom_count,
        row.relation_or_inverse_check_count, row.respects_declared_cells,
        row.is_isomorphism, row.completeness_scope, row.reverse_map_present,
        row.reverse_map_policy, row.cellular_chain_map_claimed,
    )


def _exception_raised(callback: Callable[[], object]) -> bool:
    try:
        callback()
    except (ArithmeticError, AttributeError, TypeError, ValueError):
        return True
    return False


@lru_cache(maxsize=1)
def review_public_artifacts() -> NativeDeclaredCechReview:
    """Compare the finished clean reconstruction with public release records."""

    # These imports are intentionally confined to the comparison phase.
    from . import native_declared_cech as production
    from . import semantic_cech as semantic

    clean = build_clean_room_review()
    report = production.build_work139_native_cech_report()
    certificate = semantic.semantic_cech_certificate(
        "work139/constant-x-kernel-pair", clean.semantic.point_count,
        clean.semantic.semantic_value, clean.semantic.root,
    )

    public_edges = tuple(
        (row.identifier, row.source, row.target, row.occurrence_label)
        for row in report.native.edges
    )
    public_cells = tuple(
        (row.identifier, row.source, row.target, row.left_path, row.right_path,
         row.signed_boundary, row.branching_kind)
        for row in report.native.cells
    )
    native_inventory_exact = (
        report.native.identifier == clean.native.identifier
        and report.native.vertex_count == clean.native.vertex_count
        and report.native.vertex_labels == clean.native.vertex_labels
        and public_edges == clean.native.edges
        and public_cells == clean.native.cells
        and report.native.native_three_cell_count
            == clean.native.native_three_cell_count
        and report.native.semantic_value == clean.native.semantic_value
        and report.native.semantic_map_constant == clean.native.semantic_map_constant
    )
    native_integer_exact = (
        report.native.chain_ranks == clean.native.chain_ranks
        and report.native.boundary_ranks == clean.native.boundary_ranks
        and report.native.homology == _homology_signature(clean.native.homology)
        and report.native.all_cell_boundaries_distinct
            == clean.native.all_cell_boundaries_distinct
    )

    declared = clean.declared
    public_declared = report.declared
    declared_relations_exact = (
        public_declared.declared_relation_count == len(declared.declared_relations)
        and public_declared.declared_relations == declared.declared_relations
        and public_declared.positive_generator_count
            == declared.positive_generator_count
        and public_declared.formal_inverse_letters_are_native_rewrites
            == declared.formal_inverse_letters_are_native_rewrites
        and public_declared.endpoint_equality_adds_primitive_relations
            == declared.endpoint_equality_adds_primitive_relations
    )
    presentations = declared.presentations
    declared_quotient_exact = (
        public_declared.identifier == declared.identifier
        and public_declared.source_category == declared.source_category
        and public_declared.spanning_tree_edge_counts
            == tuple(len(row.tree_edges) for row in presentations)
        and public_declared.presentation_generator_counts
            == tuple(len(row.generator_edges) for row in presentations)
        and public_declared.presentation_relator_counts
            == tuple(len(row.relators) for row in presentations)
        and public_declared.relator_length_census
            == presentations[0].relator_length_census
        and public_declared.simplified_generator_counts
            == tuple(row.simplified_generator_count for row in presentations)
        and public_declared.simplified_relator_counts
            == tuple(row.simplified_relator_count for row in presentations)
        and public_declared.abelian_invariants
            == tuple(row.abelian_invariants for row in presentations)
        and public_declared.connected == declared.connected
        and public_declared.normal_vertex == declared.normal_vertex
        and public_declared.normal_sections == declared.normal_sections
        and public_declared.normal_section_count == declared.normal_section_count
        and public_declared.maximum_normal_section_length
            == declared.maximum_normal_section_length
        and public_declared.naturality_words
            == tuple(row.naturality_words for row in presentations)
        and public_declared.naturality_word_counts
            == tuple(len(row.naturality_words) for row in presentations)
        and public_declared.naturality_words_all_trivial
            == tuple(row.naturality_words_all_trivial for row in presentations)
        and public_declared.thinness_inferred_from_connected_trivial_pi1
            == declared.thinness_inferred_from_connected_trivial_pi1
        and public_declared.object_count == declared.object_count
        and public_declared.hom_class_count == declared.hom_class_count
        and public_declared.directed_path_reachable_pair_count
            == declared.directed_path_reachable_pair_count
        and public_declared.groupoid_completion_required
            == declared.groupoid_completion_required
    )

    degree_rows = certificate.degrees
    semantic_layer_exact = (
        report.semantic.identifier == clean.semantic.identifier
        and report.semantic.point_count == clean.semantic.point_count
        and report.semantic.semantic_value == clean.semantic.semantic_value
        and report.semantic.kernel_pair_arrow_count
            == clean.semantic.kernel_pair_arrow_count
        and report.semantic.normalized_chain_ranks
            == clean.semantic.normalized_chain_ranks
        and report.semantic.boundary_ranks == clean.semantic.boundary_ranks
        and report.semantic.homology == clean.semantic.homology
        and report.semantic.two_skeleton_h2_free_rank
            == clean.semantic.two_skeleton_h2_free_rank
        and report.semantic.degree_three_is_required_to_kill_two_skeleton_h2
            == clean.semantic.degree_three_is_required_to_kill_two_skeleton_h2
        and tuple(row.unnormalized_simplex_count for row in degree_rows)
            == clean.semantic.unnormalized_chain_ranks
        and tuple(row.normalized_simplex_count for row in degree_rows)
            == clean.semantic.normalized_chain_ranks
        and tuple(row.boundary_rank for row in degree_rows[1:])
            == clean.semantic.boundary_ranks
        and tuple((row.homology_free_rank, row.homology_torsion)
                  for row in degree_rows) == clean.semantic.homology
        and certificate.root == clean.semantic.root
        and certificate.finite_contraction_controls
            == clean.semantic.finite_contraction_controls
        and certificate.selected_formal_three_simplex
            == clean.semantic.selected_formal_three_simplex
        and certificate.selected_boundary_faces
            == clean.semantic.selected_boundary_faces
        and certificate.full_contractibility_formally_deferred
            == clean.semantic.full_contractibility_formally_deferred
        and report.semantic.cech_certificate_digest == certificate.digest
    )
    typed_maps_exact = (
        _public_map_payload(report.native_to_declared)
            == _clean_map_payload(clean.native_to_declared)
        and _public_map_payload(report.declared_to_cech)
            == _clean_map_payload(clean.declared_to_cech)
    )

    public_fan = report.path_fan_map
    independent_fan = clean.path_fan
    path_fan_equations_exact = (
        public_fan.identifier == independent_fan.identifier
        and public_fan.policy == independent_fan.policy
        and public_fan.source_chain_ranks == independent_fan.source_chain_ranks
        and public_fan.target_full_chain_ranks
            == independent_fan.target_full_chain_ranks
        and public_fan.matrix_shapes == independent_fan.matrix_shapes
        and public_fan.edge_images == independent_fan.edge_images
        and public_fan.cell_images == independent_fan.cell_images
        and public_fan.chain_map_edge_checks
            == independent_fan.chain_map_edge_checks
        and public_fan.chain_map_cell_checks
            == independent_fan.chain_map_cell_checks
        and public_fan.chain_map_checks_pass
            == independent_fan.chain_map_checks_pass
    )
    path_fan_census_exact = (
        public_fan.matrix_ranks == independent_fan.matrix_ranks
        and public_fan.matrix_nonzeros == independent_fan.matrix_nonzeros
        and public_fan.cell_support_histogram
            == independent_fan.cell_support_histogram
        and public_fan.used_two_simplex_count
            == len(independent_fan.used_two_simplices)
    )
    public_h2_rows = tuple((
        row.basis_index, row.source_cycle_entries, row.target_cycle_entries,
        row.target_cycle_closed, row.formal_filler_entries,
        row.formal_filler_boundary_replays, row.target_image_is_zero_chain,
    ) for row in public_fan.h2_images)
    clean_h2_rows = tuple((
        row.basis_index, row.source_cycle_entries, row.target_cycle_entries,
        row.target_cycle_closed, row.formal_filler_entries,
        row.formal_filler_boundary_replays, row.target_image_is_zero_chain,
    ) for row in independent_fan.h2_images)
    h2_basis_exact = (
        public_fan.native_h2_basis_rank == independent_fan.native_h2_basis_rank
        and public_fan.native_h2_basis_policy
            == independent_fan.native_h2_basis_policy
        and public_fan.h2_chain_image_rank
            == independent_fan.h2_chain_image_rank
        and public_fan.h2_chain_kernel_rank
            == independent_fan.h2_chain_kernel_rank
        and public_fan.h2_chain_image_smith
            == independent_fan.h2_chain_image_smith
        and public_fan.h2_zero_image_count
            == independent_fan.h2_zero_image_count
        and public_fan.h2_nonzero_image_count
            == independent_fan.h2_nonzero_image_count
        and public_h2_rows == clean_h2_rows
    )
    h2_fillers_exact = (
        public_fan.induced_h2_map_is_zero
            == independent_fan.induced_h2_map_is_zero
        and public_fan.filler_policy_is_native
            == independent_fan.filler_policy_is_native
        and all(row.target_cycle_closed
                and row.formal_filler_boundary_replays
                for row in public_fan.h2_images)
        and all(row.formal_filler_boundary_replays
                for row in independent_fan.h2_images)
    )

    def shadow_exact(public: object, independent: CellularShadowReview) -> bool:
        return bool(
            public.identifier == independent.identifier
            and public.chain_ranks == independent.chain_ranks
            and public.boundary_ranks == independent.boundary_ranks
            and public.homology == _homology_signature(independent.homology)
            and public.zero_cell_columns == independent.zero_cell_columns
            and public.is_work120_quotient == independent.is_work120_quotient
        )

    shadows_exact = (
        shadow_exact(
            report.endpoint_all_cells_shadow,
            clean.endpoint_all_cells_shadow,
        )
        and shadow_exact(
            report.endpoint_boundary_dedup_shadow,
            clean.endpoint_boundary_dedup_shadow,
        )
    )

    public_horn = report.formal_inverse_horn
    clean_horn = clean.controls.formal_inverse_horn
    horn_exact = (
        (public_horn.simplex, public_horn.missing_face_index,
         public_horn.supplied_faces, public_horn.root_vertex,
         public_horn.root_native_outdegree,
         public_horn.native_rewrite_inverse_present,
         public_horn.formal_groupoid_inverse_present,
         public_horn.formal_filler_present, public_horn.native_filler_present)
        ==
        (clean_horn.simplex, clean_horn.missing_face_index,
         clean_horn.supplied_faces, clean_horn.root_vertex,
         clean_horn.root_native_outdegree,
         clean_horn.native_rewrite_inverse_present,
         clean_horn.formal_groupoid_inverse_present,
         clean_horn.formal_filler_present, clean_horn.native_filler_present)
    )
    public_missing = report.missing_native_filler
    clean_missing = clean.controls.missing_native_filler
    missing_exact = (
        (public_missing.simplex, public_missing.first_edge,
         public_missing.second_edge, public_missing.direct_edge,
         public_missing.missing_signed_boundary,
         public_missing.all_three_native_edges_present,
         public_missing.same_boundary_native_filler_count,
         public_missing.formal_cech_filler_present,
         public_missing.comparison_native_cells,
         public_missing.comparison_boundaries_distinct,
         public_missing.comparison_endpoint_images_equal)
        ==
        (clean_missing.simplex, clean_missing.first_edge,
         clean_missing.second_edge, clean_missing.direct_edge,
         clean_missing.missing_signed_boundary,
         clean_missing.all_three_native_edges_present,
         len(clean_missing.same_boundary_native_filler_ids),
         clean_missing.formal_cech_filler_present,
         clean_missing.comparison_native_cells,
         clean_missing.comparison_boundaries_distinct,
         clean_missing.comparison_endpoint_images_equal)
    )
    public_deleted = report.deleted_cell_control
    clean_deleted = clean.controls.deleted_cell
    deletion_exact = (
        (public_deleted.deleted_cell, public_deleted.remaining_cell_count,
         public_deleted.boundary_rank, public_deleted.h1_free_rank,
         public_deleted.h2_free_rank,
         public_deleted.semantic_cech_h1_free_rank,
         public_deleted.semantic_equality_restores_missing_declaration)
        ==
        (clean_deleted.deleted_cell, clean_deleted.remaining_cell_count,
         clean_deleted.boundary_rank, clean_deleted.h1_free_rank,
         clean_deleted.h2_free_rank,
         clean_deleted.semantic_cech_h1_free_rank,
         clean_deleted.semantic_equality_restores_missing_declaration)
    )
    controls_exact = horn_exact and missing_exact and deletion_exact

    valid_chain = semantic.sparse_chain(1, 2, (((0, 1), 1),))
    semantic_attacks = all((
        _exception_raised(lambda: semantic.normalize_simplex((0, 1), True)),
        _exception_raised(lambda: semantic.sparse_chain(True, 2, ())),
        _exception_raised(
            lambda: semantic.sparse_chain(1, 2, (((0, 1), True),)),
        ),
        _exception_raised(lambda: semantic.add_chains(object())),
        _exception_raised(lambda: semantic.scale_chain(True, valid_chain)),
        _exception_raised(lambda: semantic.chain_boundary(object())),
        _exception_raised(lambda: semantic.root_cone(valid_chain, True)),
        _exception_raised(
            lambda: semantic.semantic_cech_certificate(1, 50, "x", 49),
        ),
        _exception_raised(
            lambda: semantic.semantic_cech_certificate(
                "review-attack", 50, object(), 49,
            ),
        ),
    ))
    production_valid = production.verify_work139_native_cech_report(
        report, replay_sources=True,
    )
    semantic_valid = semantic.semantic_cech_certificate_valid(certificate)
    lean_complete = bool(
        clean.lean_surface.required_declarations_present
        and clean.lean_surface.proof_placeholders_absent
        and clean.lean_surface.semantic_descent_present
        and clean.lean_surface.root_contraction_present
        and clean.lean_surface.nonreflection_countermodel_present
    )
    all_match = all((
        production_valid, semantic_valid, semantic_attacks,
        native_inventory_exact, native_integer_exact, declared_relations_exact,
        declared_quotient_exact, semantic_layer_exact, typed_maps_exact,
        path_fan_equations_exact, path_fan_census_exact, h2_basis_exact,
        h2_fillers_exact, shadows_exact, controls_exact, lean_complete,
        report.digest == production.EXPECTED_REPORT_DIGEST,
    ))
    comparison = _seal(PublicArtifactComparison(
        ("apoly.semantic_cech", "apoly.native_declared_cech",
         "EnvLean.NativeCechSeparation"),
        report.identifier, report.digest, production.EXPECTED_REPORT_DIGEST,
        certificate.digest, _hash_path("apoly/native_declared_cech.py"),
        _hash_path("apoly/semantic_cech.py"),
        bool(production_valid), bool(semantic_valid),
        bool(semantic_attacks), bool(native_inventory_exact),
        bool(native_integer_exact), bool(declared_relations_exact),
        bool(declared_quotient_exact), bool(semantic_layer_exact),
        bool(typed_maps_exact), bool(path_fan_equations_exact),
        bool(path_fan_census_exact), bool(h2_basis_exact),
        bool(h2_fillers_exact), bool(shadows_exact), bool(controls_exact),
        lean_complete, bool(all_match), "",
    ))
    return _seal(NativeDeclaredCechReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def build_native_declared_cech_review() -> NativeDeclaredCechReview:
    return review_public_artifacts()


def verify_native_declared_cech_review(
    review: object, *, enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        expected = review_public_artifacts()
        comparison = review.public_comparison
        return (
            _sealed(review, NativeDeclaredCechReview)
            and review == expected
            and review.identifier == REVIEW_IDENTIFIER
            and _clean_room_valid(review.clean_room)
            and _sealed(comparison, PublicArtifactComparison)
            and comparison.production_report_digest
                == comparison.production_expected_digest
            and comparison.production_source_sha256
                == _hash_path("apoly/native_declared_cech.py")
            and comparison.semantic_source_sha256
                == _hash_path("apoly/semantic_cech.py")
            and comparison.production_verifier_passes
            and comparison.semantic_certificate_verifier_passes
            and comparison.semantic_input_attacks_rejected
            and comparison.native_inventory_exact
            and comparison.native_integer_data_exact
            and comparison.declared_relations_exact
            and comparison.declared_quotient_evidence_exact
            and comparison.semantic_layer_exact
            and comparison.typed_layer_maps_exact
            and comparison.path_fan_equations_exact
            and comparison.path_fan_census_exact
            and comparison.h2_basis_and_image_exact
            and comparison.h2_formal_fillers_exact
            and comparison.endpoint_shadows_exact
            and comparison.horn_and_deletion_controls_exact
            and comparison.lean_surface_complete
            and comparison.all_public_artifacts_match
            and (not enforce_release_digest or (
                bool(EXPECTED_REVIEW_DIGEST)
                and review.digest == EXPECTED_REVIEW_DIGEST
            ))
        )

    return _fails_closed(check)


def _report_with_clean(
    report: NativeDeclaredCechReview, clean: CleanRoomNativeCechReview,
) -> NativeDeclaredCechReview:
    return _seal(replace(report, clean_room=clean, digest=""))


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    report = review_public_artifacts()
    clean = report.clean_room
    fan = clean.path_fan

    short_used_fan = _seal(replace(
        fan, used_two_simplices=fan.used_two_simplices[:-1], digest="",
    ))
    short_used = _report_with_clean(report, _seal(replace(
        clean, path_fan=short_used_fan, digest="",
    )))

    bad_nonzeros_fan = _seal(replace(
        fan, matrix_nonzeros=(50, 111, 90), digest="",
    ))
    bad_nonzeros = _report_with_clean(report, _seal(replace(
        clean, path_fan=bad_nonzeros_fan, digest="",
    )))

    bad_image_fan = _seal(replace(
        fan, h2_chain_image_rank=1, h2_chain_kernel_rank=20, digest="",
    ))
    bad_image = _report_with_clean(report, _seal(replace(
        clean, path_fan=bad_image_fan, digest="",
    )))

    witness_index = next(
        index for index, row in enumerate(fan.h2_images)
        if row.target_cycle_entries
    )
    bad_witness = _seal(replace(
        fan.h2_images[witness_index], formal_filler_boundary_replays=False,
        digest="",
    ))
    witness_rows = list(fan.h2_images)
    witness_rows[witness_index] = bad_witness
    bad_filler_fan = _seal(replace(
        fan, h2_images=tuple(witness_rows), induced_h2_map_is_zero=False,
        digest="",
    ))
    bad_filler = _report_with_clean(report, _seal(replace(
        clean, path_fan=bad_filler_fan, digest="",
    )))

    shadow = clean.endpoint_all_cells_shadow
    shadow_h2 = _seal(replace(
        shadow.homology[2], free_rank=50, digest="",
    ))
    bad_shadow = _seal(replace(
        shadow, homology=shadow.homology[:2] + (shadow_h2,), digest="",
    ))
    shadow_report = _report_with_clean(report, _seal(replace(
        clean, endpoint_all_cells_shadow=bad_shadow, digest="",
    )))

    horn = _seal(replace(
        clean.controls.formal_inverse_horn, native_filler_present=True,
        digest="",
    ))
    horn_controls = _seal(replace(
        clean.controls, formal_inverse_horn=horn, digest="",
    ))
    horn_report = _report_with_clean(report, _seal(replace(
        clean, controls=horn_controls, digest="",
    )))

    deleted = _seal(replace(
        clean.controls.deleted_cell, h1_free_rank=0, digest="",
    ))
    deletion_controls = _seal(replace(
        clean.controls, deleted_cell=deleted, digest="",
    ))
    deletion_report = _report_with_clean(report, _seal(replace(
        clean, controls=deletion_controls, digest="",
    )))

    public = _seal(replace(
        report.public_comparison, all_public_artifacts_match=False, digest="",
    ))
    public_report = _seal(replace(
        report, public_comparison=public, digest="",
    ))

    candidates = (
        ("59-simplex census mutation rejected", short_used),
        ("91-nonzero path-fan mutation rejected", bad_nonzeros),
        ("rank-two H2 image mutation rejected", bad_image),
        ("formal filler replay mutation rejected", bad_filler),
        ("endpoint-shadow homology mutation rejected", shadow_report),
        ("formal horn promoted to native mutation rejected", horn_report),
        ("deleted-cell H1 mutation rejected", deletion_report),
        ("public-comparison mutation rejected", public_report),
    )
    return tuple((label, not verify_native_declared_cech_review(
        candidate, enforce_release_digest=False,
    )) for label, candidate in candidates)


def self_check() -> bool:
    report = review_public_artifacts()
    return (
        verify_native_declared_cech_review(
            report, enforce_release_digest=bool(EXPECTED_REVIEW_DIGEST),
        )
        and all(passed for _label, passed in focused_attack_check())
    )


if __name__ == "__main__":
    result = review_public_artifacts()
    print("work139-clean-review", result.digest, self_check())
    print("path-fan", result.clean_room.path_fan.matrix_ranks,
          len(result.clean_room.path_fan.used_two_simplices))
    print("H2", result.clean_room.path_fan.h2_chain_image_rank,
          result.clean_room.path_fan.h2_chain_kernel_rank)
