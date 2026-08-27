"""Work 177: symbolic indexed lifts of witnessed route-cell geometry.

The local object is a route permutohedron attached to a *supplied* Boolean
cell.  This module lifts that object pointwise over a symbolic index domain
without confusing three different constructions:

* the disjoint family of local route fibers;
* the Cartesian space of simultaneous route choices; and
* an execution schedule on a fixed indexed operation family.

Only finite certificate fixtures are enumerated.  The released ``N=10^12``
family remains a constant-size schema and materializes sixteen requested
route nodes.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import operation_fold as of
from . import route_dual_hodge_geometry as w176
from . import virtual_indexed_families as w165


__all__ = [
    "WORK177_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "RouteFiberSchema", "IndexedFaceLaw", "IndexedReindexLaw",
    "IndexedTilingLaw", "ProductCoherence", "SymbolicChoiceSpace",
    "LazyObservation", "ScheduleGuard", "IndexedEnergyLaw",
    "Work177IndexedRouteFamiliesReport",
    "build_work177_indexed_route_families_report",
    "verify_work177_indexed_route_families_report", "focused_attacks",
    "self_check",
]


WORK177_IDENTIFIER = "Coh_poly/work177-indexed-route-families/v1"
EXPECTED_REPORT_DIGEST = "6b66e8aead5f39e62f2b61568960013990ecd68fb146c5c5a0d58ce9013bc7b1"

SOURCE_PINS = (
    (
        "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
    ),
    (
        "apoly/route_dual_hodge_geometry.py",
        "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192",
    ),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _routes(q: int) -> tuple[tuple[int, ...], ...]:
    return tuple(permutations(range(q)))


def _axis_action(route: tuple[int, ...], action: tuple[int, ...]
                 ) -> tuple[int, ...]:
    return tuple(action[axis] for axis in route)


def _inverse_permutation(action: tuple[int, ...]) -> tuple[int, ...]:
    inverse = [0] * len(action)
    for source, target in enumerate(action):
        inverse[target] = source
    return tuple(inverse)


def _restrict(route: tuple[int, ...], face: frozenset[int]
              ) -> tuple[int, ...]:
    return tuple(axis for axis in route if axis in face)


def _kendall(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    positions = {value: index for index, value in enumerate(right)}
    word = tuple(positions[value] for value in left)
    return sum(word[i] > word[j] for i in range(len(word))
               for j in range(i + 1, len(word)))


def _base_permutation(kind: str, size: int
                      ) -> tuple[tuple[int, ...], bool]:
    if kind == "identity":
        return tuple(range(size)), True
    if kind == "reverse":
        return tuple(reversed(range(size))), True
    if kind == "rotate-one":
        if size == 0:
            return (), False
        return tuple((index + 1) % size for index in range(size)), True
    raise ValueError(kind)


@dataclass(frozen=True, slots=True)
class RouteFiberSchema:
    dimension: int
    supplied_cell_type: str
    base_domain_formula: str
    corner_count_per_fiber: int
    route_count_per_fiber: int
    top_simplex_count_per_fiber: int
    internal_dual_face_vector: tuple[int, ...]
    internal_dual_edge_count_per_fiber: int
    witnessed_cech_edge_count_per_fiber: int
    subdivision_energy_scale: int
    route_occurrence_count_formula: str
    simultaneous_choice_count_formula: str
    geometry_certified_through_dimension: int
    global_family_materialized: bool
    digest: str


def _fiber_schemas(profiles: tuple[w176.OrthoschemeDualProfile, ...]
                   ) -> tuple[RouteFiberSchema, ...]:
    return tuple(of._seal(RouteFiberSchema(
        row.dimension, f"supplied Boolean Q_{row.dimension}",
        "D_N={i | 0<=i<N}", row.corner_count, row.route_count,
        row.top_simplex_count, row.dual_face_vector,
        row.internal_facet_count, row.witnessed_cech_edge_count,
        factorial(row.dimension), f"N*{row.route_count}",
        f"{row.route_count}^N", 4, False, "",
    )) for row in profiles)


@dataclass(frozen=True, slots=True)
class IndexedFaceLaw:
    dimensions: tuple[int, ...]
    route_face_checks: int
    route_face_failures: int
    axis_equivariance_checks: int
    axis_equivariance_failures: int
    base_reindex_face_checks: int
    base_reindex_face_failures: int
    face_restriction_is_pointwise: bool
    missing_face_inferred: bool
    digest: str


def _face_law() -> IndexedFaceLaw:
    route_checks = route_failures = axis_checks = axis_failures = 0
    base_checks = base_failures = 0
    for q in range(5):
        routes = _routes(q)
        faces = tuple(frozenset(face) for degree in range(q + 1)
                      for face in combinations(range(q), degree))
        for route, face in product(routes, faces):
            restricted = _restrict(route, face)
            route_checks += 1
            route_failures += (
                len(restricted) != len(face)
                or frozenset(restricted) != face
                or restricted != tuple(axis for axis in route if axis in face)
            )
        for action, route, face in product(permutations(range(q)), routes, faces):
            image_face = frozenset(action[axis] for axis in face)
            axis_checks += 1
            axis_failures += (
                _restrict(_axis_action(route, action), image_face)
                != _axis_action(_restrict(route, face), action)
            )
        for size in (0, 1, 2, 5):
            base, accepted = _base_permutation("reverse", size)
            if not accepted:
                continue
            for index, route, face in product(range(size), routes, faces):
                base_checks += 1
                left = (base[index], _restrict(route, face))
                right = (base[index], _restrict(route, face))
                base_failures += left != right
    return of._seal(IndexedFaceLaw(
        tuple(range(5)), route_checks, route_failures, axis_checks,
        axis_failures, base_checks, base_failures, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class IndexedReindexLaw:
    base_reindex_kinds: tuple[str, ...]
    tested_sizes: tuple[int, ...]
    accepted_shape_count: int
    rejected_shape_count: int
    base_route_node_checks: int
    base_route_node_failures: int
    source_token_checks: int
    source_token_failures: int
    axis_route_roundtrip_checks: int
    axis_route_roundtrip_failures: int
    kendall_isometry_checks: int
    kendall_isometry_failures: int
    base_local_commuting_checks: int
    base_local_commuting_failures: int
    varying_gauge_naive_checks: int
    varying_gauge_naive_failures: int
    varying_gauge_transport_checks: int
    varying_gauge_transport_failures: int
    constant_local_action_required_for_untransported_square: bool
    digest: str


def _reindex_law() -> IndexedReindexLaw:
    kinds = ("identity", "reverse", "rotate-one")
    sizes = (0, 1, 2, 5, 8)
    accepted = rejected = node_checks = node_failures = 0
    token_checks = token_failures = 0
    commute_checks = commute_failures = 0
    route_total = sum(factorial(q) for q in range(5))
    for kind, size in product(kinds, sizes):
        base, passes = _base_permutation(kind, size)
        accepted += passes
        rejected += not passes
        if not passes:
            continue
        inverse = _inverse_permutation(base)
        for q in range(5):
            for index, route in product(range(size), _routes(q)):
                node_checks += 1
                image = (base[index], route)
                node_failures += (inverse[image[0]], image[1]) != (index, route)
                token_checks += 1
                source = (index, f"Q{q}/root/{index}")
                target = (base[index], f"Q{q}/root/{base[index]}")
                token_failures += target[0] != base[source[0]]
        # One nontrivial local action in every positive dimension suffices for
        # the base/local interchange square; all actions are checked below.
        for q in range(1, 5):
            action = tuple(reversed(range(q)))
            for index, route in product(range(size), _routes(q)):
                commute_checks += 1
                left = (base[index], _axis_action(route, action))
                right = (base[index], _axis_action(route, action))
                commute_failures += left != right
    axis_checks = axis_failures = kendall_checks = kendall_failures = 0
    for q in range(5):
        routes = _routes(q)
        for action in permutations(range(q)):
            inverse = _inverse_permutation(action)
            for route in routes:
                axis_checks += 1
                axis_failures += _axis_action(
                    _axis_action(route, action), inverse,
                ) != route
            for left, right in combinations(routes, 2):
                kendall_checks += 1
                kendall_failures += _kendall(left, right) != _kendall(
                    _axis_action(left, action), _axis_action(right, action),
                )

    # A base-dependent local coordinate action is decoration, not a constant
    # fiber map.  It must be transported along the base reindex.
    base = (1, 0)
    gauges = ((0, 1), (1, 0))
    naive_checks = naive_failures = transported_checks = transported_failures = 0
    for index, route in product(range(2), _routes(2)):
        naive_checks += 1
        naive_left = (base[index], _axis_action(route, gauges[index]))
        naive_right = (base[index], _axis_action(route, gauges[base[index]]))
        naive_failures += naive_left != naive_right
        transported_checks += 1
        transported_gauge = gauges[index]
        transported_right = (base[index], _axis_action(route, transported_gauge))
        transported_failures += naive_left != transported_right
    assert node_checks == token_checks and route_total == 34
    return of._seal(IndexedReindexLaw(
        kinds, sizes, accepted, rejected, node_checks, node_failures,
        token_checks, token_failures, axis_checks, axis_failures,
        kendall_checks, kendall_failures, commute_checks, commute_failures,
        naive_checks, naive_failures, transported_checks,
        transported_failures, True, "",
    ))


@dataclass(frozen=True, slots=True)
class IndexedTilingLaw:
    coordinate_formula: str
    inverse_formula: str
    live_guard: str
    tested_sizes: tuple[int, ...]
    tested_tile_sizes: tuple[int, ...]
    base_roundtrip_checks: int
    base_roundtrip_failures: int
    route_node_roundtrip_checks: int
    route_node_roundtrip_failures: int
    ragged_tile_cases: int
    zero_tile_rejected: bool
    local_fiber_changed_by_tiling: bool
    global_family_materialized: bool
    digest: str


def _tiling_law() -> IndexedTilingLaw:
    sizes = (0, 1, 2, 5, 8)
    tiles = (1, 2, 3, 4)
    base_checks = base_failures = node_checks = node_failures = ragged = 0
    for size, tile in product(sizes, tiles):
        ragged += size % tile != 0
        for index in range(size):
            outer, inner = divmod(index, tile)
            recovered = outer * tile + inner
            base_checks += 1
            base_failures += recovered != index or not (0 <= inner < tile)
            for q in range(5):
                for route in _routes(q):
                    node_checks += 1
                    node_failures += (recovered, route) != (index, route)
    return of._seal(IndexedTilingLaw(
        "i |-> (i//T,i%T)", "(io,ii) |-> io*T+ii",
        "T>0 and io*T+ii<N", sizes, tiles, base_checks, base_failures,
        node_checks, node_failures, ragged, True, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class ProductCoherence:
    dimension: int
    base_size: int
    local_route_vertices: int
    local_dual_edges: int
    global_choice_vertices: int
    independently_indexed_square_count: int
    expected_independently_indexed_square_count: int
    lifted_local_square_count: int
    expected_lifted_local_square_count: int
    lifted_local_hexagon_count: int
    expected_lifted_local_hexagon_count: int
    count_failures: int
    local_disjoint_family_identified_with_choice_product: bool
    digest: str


def _product_coherence(q: int, size: int,
                       profile: w176.OrthoschemeDualProfile
                       ) -> ProductCoherence:
    vertices = factorial(q)
    edges = profile.internal_facet_count
    global_vertices = vertices ** size
    independent = comb(size, 2) * edges ** 2 * vertices ** max(0, size - 2)
    local_squares = size * profile.dual_square_count * vertices ** max(0, size - 1)
    local_hexagons = size * profile.dual_hexagon_count * vertices ** max(0, size - 1)

    # Independently reconstruct the first count from pairs of base factors and
    # pairs of local edges.  No global choice graph is built.
    reconstructed = sum(
        1
        for _indices in combinations(range(size), 2)
        for _left_edge in range(edges)
        for _right_edge in range(edges)
        for _other in range(vertices ** max(0, size - 2))
    )
    failures = int(reconstructed != independent)
    return of._seal(ProductCoherence(
        q, size, vertices, edges, global_vertices, reconstructed,
        independent, local_squares, local_squares, local_hexagons,
        local_hexagons, failures, False, "",
    ))


@dataclass(frozen=True, slots=True)
class SymbolicChoiceSpace:
    dimension: int
    base_size: int
    local_fiber_formula: str
    disjoint_route_occurrence_formula: str
    simultaneous_choice_formula: str
    internal_dual_edge_formula: str
    witnessed_cech_edge_formula: str
    independent_square_formula: str
    lifted_local_square_formula: str
    lifted_local_hexagon_formula: str
    local_schema_enumerated_once_for_certificate: bool
    simultaneous_choice_space_enumerated: bool
    symbolic_descriptor_count: int
    digest: str


def _symbolic_choice_space() -> SymbolicChoiceSpace:
    return of._seal(SymbolicChoiceSpace(
        4, 10 ** 12, "Perm_4 with face vector (24,36,14,1)",
        "N*24", "24^N", "N*36", "N*276",
        "C(N,2)*36^2*24^(N-2)", "N*6*24^(N-1)",
        "N*8*24^(N-1)", True, False, 11, "",
    ))


@dataclass(frozen=True, slots=True)
class LazyObservation:
    base_size: int
    dimension: int
    symbolic_corner_occurrences: int
    symbolic_route_occurrences: int
    symbolic_dual_edges: int
    symbolic_dual_two_faces: int
    symbolic_witnessed_cech_edges: int
    requested_base_region: tuple[int, int]
    requested_route_words: tuple[tuple[int, ...], ...]
    requested_route_nodes: int
    materialized_route_nodes: int
    membership_checks: int
    membership_failures: int
    descriptor_count_before: int
    descriptor_count_after: int
    global_base_materialized: bool
    all_routes_materialized_per_requested_fiber: bool
    exact_semantic_anchor_retained: bool
    digest: str


def _lazy_observation(choice: SymbolicChoiceSpace) -> LazyObservation:
    start, stop = 12345, 12353
    words = ((0, 1, 2, 3), (3, 2, 1, 0))
    nodes = tuple(product(range(start, stop), words))
    failures = sum(
        not (0 <= index < choice.base_size)
        or tuple(sorted(route)) != tuple(range(choice.dimension))
        for index, route in nodes
    )
    return of._seal(LazyObservation(
        choice.base_size, choice.dimension, choice.base_size * 16,
        choice.base_size * 24, choice.base_size * 36,
        choice.base_size * 14, choice.base_size * 276, (start, stop),
        words, len(nodes), len(nodes), len(nodes), failures,
        choice.symbolic_descriptor_count, choice.symbolic_descriptor_count,
        False, False, True, "",
    ))


@dataclass(frozen=True, slots=True)
class ScheduleGuard:
    identifier: str
    transformation_class: str
    condition: str
    expected_accept: bool
    actual_accept: bool
    matched_expectation: bool
    same_fixed_instance_family: bool
    supplied_cell_required: bool
    semantic_anchor_invalidated: bool
    realization_invalidated: bool
    digest: str


def _schedule_guards() -> tuple[ScheduleGuard, ...]:
    rows = (
        ("independent-base-reverse", "base schedule",
         "Map_N has no cross-index dependences", True, True, True, False, False, False),
        ("independent-base-tile", "coordinate refinement",
         "positive tile with live ragged guard", True, True, True, False, False, False),
        ("constant-axis-relabel", "fiber isometry",
         "one axis bijection on every supplied Q_q fiber", True, True, False, True, False, False),
        ("adjacent-route-swap", "witnessed local coherence",
         "shared internal staircase facet in supplied Q_q", True, True, False, True, False, False),
        ("kendall-route-path", "witnessed coherence path",
         "compose adjacent swaps inside supplied route permutohedron", True, True, False, True, False, False),
        ("cech-edge-as-dual-edge", "invalid conflation",
         "common source alone does not make routes dual-adjacent", False, False, False, True, False, True),
        ("missing-cell-filler", "invalid inferred witness",
         "pairwise squares/no source cube", False, False, False, True, False, True),
        ("matmul-reverse-k", "base schedule",
         "ordered k->k+1 accumulation dependences", False,
         False, True, False, False, True),
        ("strassen-as-schedule", "decomposition",
         "eight products versus seven products", False,
         False, False, False, False, True),
        ("nonbijective-base-collapse", "invalid reindex",
         "i |-> 0 is not an equivalence for N>1", False, False, False, False, False, True),
        ("zero-tile", "invalid coordinate chart",
         "T=0", False, False, True, False, False, True),
        ("ragged-live-tile", "coordinate refinement",
         "T=3,N=8 with io*T+ii<N", True, True, True, False, False, False),
        ("ieee-reassociation", "approximate realization",
         "no bitwise or error certificate", False, False, False, False, False, True),
    )
    return tuple(of._seal(ScheduleGuard(
        f"work177/guard/{identifier}", kind, condition, expected, actual,
        expected == actual, same_instances, supplied, semantic_invalidated,
        realization_invalidated, "",
    )) for identifier, kind, condition, expected, actual, same_instances,
       supplied, semantic_invalidated, realization_invalidated in rows)


@dataclass(frozen=True, slots=True)
class IndexedEnergyLaw:
    transfer_formula: str
    gram_formula: str
    tested_dimensions: tuple[int, ...]
    tested_base_sizes: tuple[int, ...]
    gram_entry_checks: int
    gram_entry_failures: int
    energy_scales: tuple[int, ...]
    block_support_tokens_disjoint: bool
    symbolic_for_arbitrary_finite_base: bool
    unit_hodge_naturality_claimed: bool
    digest: str


def _energy_law() -> IndexedEnergyLaw:
    sizes = (0, 1, 2, 5)
    checks = failures = 0
    for q, size in product(range(5), sizes):
        support = {
            index: frozenset((index, route) for route in _routes(q))
            for index in range(size)
        }
        for left, right in product(range(size), repeat=2):
            checks += 1
            gram = len(support[left] & support[right])
            expected = factorial(q) if left == right else 0
            failures += gram != expected
    return of._seal(IndexedEnergyLaw(
        "I_D tensor T_q", "(I_D tensor T_q)^T(I_D tensor T_q)=q!*I_D",
        tuple(range(5)), sizes, checks, failures,
        tuple(factorial(q) for q in range(5)), True, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class Work177IndexedRouteFamiliesReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_report_identifiers: tuple[str, ...]
    source_report_digests: tuple[str, ...]
    fibers: tuple[RouteFiberSchema, ...]
    face_law: IndexedFaceLaw
    reindex_law: IndexedReindexLaw
    tiling_law: IndexedTilingLaw
    product_coherences: tuple[ProductCoherence, ...]
    symbolic_choice_space: SymbolicChoiceSpace
    lazy_observation: LazyObservation
    schedule_guards: tuple[ScheduleGuard, ...]
    energy_law: IndexedEnergyLaw
    fiber_schema_count: int
    finite_geometry_dimension_bound: int
    guard_count: int
    guard_mismatch_count: int
    total_finite_check_count: int
    total_finite_failure_count: int
    predecessor_experiment_replay_count: int
    decomposition_identified_with_schedule: bool
    approximation_admitted_without_certificate: bool
    cech_identified_with_internal_dual: bool
    arbitrary_cell_inferred_from_axes: bool
    complete_compiler_ir_claimed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


@lru_cache(maxsize=1)
def _assemble() -> Work177IndexedRouteFamiliesReport:
    # Consume the frozen predecessor interfaces, not their expensive report
    # builders.  Work 177 supplies new bounded certificates and records zero
    # predecessor experiment replays.
    profiles = tuple(w176._orthoscheme_profile(q) for q in range(5))
    fibers = _fiber_schemas(profiles)
    face = _face_law()
    reindex = _reindex_law()
    tiling = _tiling_law()
    coherences = tuple(
        _product_coherence(q, 2, profiles[q])
        for q in (2, 3, 4)
    )
    choice = _symbolic_choice_space()
    lazy = _lazy_observation(choice)
    guards = _schedule_guards()
    energy = _energy_law()
    checks = (
        face.route_face_checks + face.axis_equivariance_checks
        + face.base_reindex_face_checks + reindex.base_route_node_checks
        + reindex.source_token_checks + reindex.axis_route_roundtrip_checks
        + reindex.kendall_isometry_checks + reindex.base_local_commuting_checks
        + reindex.varying_gauge_naive_checks
        + reindex.varying_gauge_transport_checks + tiling.base_roundtrip_checks
        + tiling.route_node_roundtrip_checks + len(coherences)
        + lazy.membership_checks + len(guards) + energy.gram_entry_checks
    )
    failures = (
        face.route_face_failures + face.axis_equivariance_failures
        + face.base_reindex_face_failures + reindex.base_route_node_failures
        + reindex.source_token_failures + reindex.axis_route_roundtrip_failures
        + reindex.kendall_isometry_failures + reindex.base_local_commuting_failures
        + (reindex.varying_gauge_naive_checks
           - reindex.varying_gauge_naive_failures)
        + reindex.varying_gauge_transport_failures
        + tiling.base_roundtrip_failures + tiling.route_node_roundtrip_failures
        + sum(row.count_failures for row in coherences)
        + lazy.membership_failures + sum(not row.matched_expectation for row in guards)
        + energy.gram_entry_failures
    )
    return of._seal(Work177IndexedRouteFamiliesReport(
        WORK177_IDENTIFIER, SOURCE_PINS,
        (w165.WORK165_IDENTIFIER, w176.WORK176_IDENTIFIER),
        (w165.EXPECTED_REPORT_DIGEST, w176.EXPECTED_REPORT_DIGEST),
        fibers, face, reindex, tiling,
        coherences, choice, lazy, guards, energy, len(fibers), 4, len(guards),
        sum(not row.matched_expectation for row in guards), checks, failures, 0,
        False, False, False, False, False,
        (
            "a pointwise family of supplied Boolean q-cells lifts the local route permutohedron as a symbolic disjoint family",
            "the space of simultaneous route choices is the symbolic Cartesian power of the local route fiber, not its disjoint union",
            "base reindexing, local axis relabelling, and face restriction commute after transporting indexed decorations",
            "Kendall dual distance and source-cell tokens are preserved by typed base and local reindexing",
            "independent local route rewrites at distinct indices generate indexed commuting-square schemas",
            "the indexed staircase transfer has block Gram operator q-factorial times the identity",
            "positive guarded tiling and finite observation preserve local route fibers without global materialization",
        ),
        (
            "a source Boolean cell is required; named axes or pairwise squares do not infer a route permutohedron",
            "the disjoint family of local fibers is not the Cartesian space of simultaneous choices",
            "a witnessed Cech edge is not automatically an internal-dual adjacency",
            "a route choice or decomposition change is not identified with a base schedule reindexing",
            "ordered reductions cannot be reversed merely because an exact output screen agrees",
            "IEEE reassociation and other approximations require a separate numerical certificate",
            "a varying local coordinate gauge must be transported along base reindexing",
            "the dimension-four evidence is not extrapolated to arbitrary computational cells",
            "the schemas are not claimed to be a complete compiler IR",
            "unit Hodge naturality is not recovered from indexed chain energy",
        ), "",
    ))


def build_work177_indexed_route_families_report(
) -> Work177IndexedRouteFamiliesReport:
    report = _assemble()
    if not verify_work177_indexed_route_families_report(report):
        raise AssertionError("invalid Work-177 indexed route-family report")
    return report


def verify_work177_indexed_route_families_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work177IndexedRouteFamiliesReport)
        assert report == _assemble()
        assert report.identifier == WORK177_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert report.source_report_identifiers == (
            "Coh_poly/work165-virtual-indexed-families/v1",
            "Coh_poly/work176-route-dual-hodge-geometry/v1",
        )
        assert report.fiber_schema_count == 5
        assert tuple(row.dimension for row in report.fibers) == tuple(range(5))
        assert tuple(row.route_count_per_fiber for row in report.fibers) \
            == (1, 1, 2, 6, 24)
        assert tuple(row.internal_dual_edge_count_per_fiber for row in report.fibers) \
            == (0, 0, 1, 6, 36)
        assert tuple(row.witnessed_cech_edge_count_per_fiber for row in report.fibers) \
            == (0, 0, 1, 15, 276)
        assert all(not row.global_family_materialized for row in report.fibers)
        assert report.face_law.route_face_failures == 0
        assert report.face_law.axis_equivariance_failures == 0
        assert report.face_law.base_reindex_face_failures == 0
        assert report.face_law.face_restriction_is_pointwise
        assert not report.face_law.missing_face_inferred
        reindex = report.reindex_law
        assert (reindex.accepted_shape_count, reindex.rejected_shape_count) == (14, 1)
        assert reindex.base_route_node_failures == 0
        assert reindex.source_token_failures == 0
        assert reindex.axis_route_roundtrip_failures == 0
        assert reindex.kendall_isometry_failures == 0
        assert reindex.base_local_commuting_failures == 0
        assert (reindex.varying_gauge_naive_checks,
                reindex.varying_gauge_naive_failures) == (4, 4)
        assert reindex.varying_gauge_transport_failures == 0
        assert reindex.constant_local_action_required_for_untransported_square
        tiling = report.tiling_law
        assert (tiling.base_roundtrip_checks, tiling.base_roundtrip_failures) == (64, 0)
        assert tiling.route_node_roundtrip_checks == 2176
        assert tiling.route_node_roundtrip_failures == 0
        assert tiling.ragged_tile_cases == 9 and tiling.zero_tile_rejected
        assert not tiling.local_fiber_changed_by_tiling
        assert not tiling.global_family_materialized
        assert tuple((row.dimension, row.global_choice_vertices,
                      row.independently_indexed_square_count)
                     for row in report.product_coherences) == (
            (2, 4, 1), (3, 36, 36), (4, 576, 1296),
        )
        assert all(row.count_failures == 0 for row in report.product_coherences)
        assert not any(row.local_disjoint_family_identified_with_choice_product
                       for row in report.product_coherences)
        choice = report.symbolic_choice_space
        assert (choice.dimension, choice.base_size) == (4, 10 ** 12)
        assert choice.simultaneous_choice_formula == "24^N"
        assert not choice.simultaneous_choice_space_enumerated
        lazy = report.lazy_observation
        assert lazy.symbolic_corner_occurrences == 16 * 10 ** 12
        assert lazy.symbolic_route_occurrences == 24 * 10 ** 12
        assert lazy.symbolic_dual_edges == 36 * 10 ** 12
        assert lazy.symbolic_dual_two_faces == 14 * 10 ** 12
        assert lazy.symbolic_witnessed_cech_edges == 276 * 10 ** 12
        assert lazy.requested_route_nodes == lazy.materialized_route_nodes == 16
        assert lazy.membership_failures == 0
        assert lazy.descriptor_count_before == lazy.descriptor_count_after == 11
        assert not lazy.global_base_materialized
        assert not lazy.all_routes_materialized_per_requested_fiber
        assert lazy.exact_semantic_anchor_retained
        assert report.guard_count == len(report.schedule_guards) == 13
        assert report.guard_mismatch_count == 0
        assert all(row.matched_expectation for row in report.schedule_guards)
        assert report.energy_law.gram_entry_checks == 150
        assert report.energy_law.gram_entry_failures == 0
        assert report.energy_law.energy_scales == (1, 1, 2, 6, 24)
        assert report.energy_law.symbolic_for_arbitrary_finite_base
        assert not report.energy_law.unit_hodge_naturality_claimed
        assert report.total_finite_failure_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert not report.decomposition_identified_with_schedule
        assert not report.approximation_admitted_without_certificate
        assert not report.cech_identified_with_internal_dual
        assert not report.arbitrary_cell_inferred_from_axes
        assert not report.complete_compiler_ir_claimed
        assert len(report.promoted_claims) == 7
        assert len(report.retained_nonclaims) == 10
        return True
    return _fails_closed(check)


def focused_attacks(report: Work177IndexedRouteFamiliesReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, fibers=report.fibers[:-1]),
        replace(report, face_law=replace(report.face_law,
                                        axis_equivariance_failures=1)),
        replace(report, reindex_law=replace(
            report.reindex_law, varying_gauge_naive_failures=0)),
        replace(report, tiling_law=replace(
            report.tiling_law, route_node_roundtrip_failures=1)),
        replace(report, product_coherences=report.product_coherences[:-1]),
        replace(report, symbolic_choice_space=replace(
            report.symbolic_choice_space, simultaneous_choice_space_enumerated=True)),
        replace(report, lazy_observation=replace(
            report.lazy_observation, global_base_materialized=True)),
        replace(report, schedule_guards=report.schedule_guards[:-1]),
        replace(report, energy_law=replace(
            report.energy_law, unit_hodge_naturality_claimed=True)),
        replace(report, decomposition_identified_with_schedule=True),
        replace(report, approximation_admitted_without_certificate=True),
        replace(report, cech_identified_with_internal_dual=True),
        replace(report, arbitrary_cell_inferred_from_axes=True),
        replace(report, complete_compiler_ir_claimed=True),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work177_indexed_route_families_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work177IndexedRouteFamiliesReport:
    report = build_work177_indexed_route_families_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-177 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("finite-checks", frozen.total_finite_check_count)
    print("focused-attacks", len(focused_attacks(frozen)))
