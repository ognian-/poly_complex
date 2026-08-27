"""Work 178: type-guarded route transfer through dependency posets.

For a finite dependency poset ``P``, execution prefixes are order ideals and
complete lineages are maximal chains in ``J(P)``.  Concurrently enabled
incomparable events span Boolean intervals.  This module tests that common
construction on HDAG-like complete lineages, EML trees/DAGs, an ETP Peiffer
fixture, Work-129's rank-skip repair, and Work-151 factor-graph plans.

The order-ideal complex is a combinatorial schedule/state object.  A semantic
route cell additionally requires pure complete ideal states, and a proof
comparison 2-cell remains separately supplied.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import eml_safe_compiler as eml127
from . import operation_fold as of


__all__ = [
    "WORK178_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "SourcePin", "PaperRead", "PosetSpec", "IdealComplexProfile",
    "GenericDependencyAtlas", "HdagLineageProbe", "EmlDagProbe",
    "EtpProofProbe", "RankSkipProbe", "FactorPlanProbe",
    "GeometricMorphism", "TransferDecision",
    "Work178CrossLineageRouteTransferReport", "build_poset_profile",
    "build_work178_cross_lineage_route_transfer_report",
    "verify_work178_cross_lineage_route_transfer_report", "focused_attacks",
    "self_check",
]


WORK178_IDENTIFIER = "Coh_poly/work178-cross-lineage-route-transfer/v1"
EXPECTED_REPORT_DIGEST = "5c231c6fe6866bc23de3933071e7d1a5592b43e6ed97b5ef63f02f04ad0e2c30"


@dataclass(frozen=True, slots=True)
class SourcePin:
    identifier: str
    scope: str
    path: str
    sha256: str
    report_identifier: str | None
    report_digest: str | None
    read_only: bool


SOURCE_PINS = (
    SourcePin(
        "work126-etp-paths", "internal", "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
        "work126/proof-relevant-selected-panel/v1",
        "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d", True,
    ),
    SourcePin(
        "work127-eml", "internal", "apoly/eml_safe_compiler.py",
        "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
        "Coh_poly/work127-safe-real-eml-compiler/v1",
        "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581", True,
    ),
    SourcePin(
        "work129-rank-skip", "internal", "apoly/group_rank_factorization.py",
        "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8",
        "Coh_poly/work129-group-rank-factorization/v1",
        "5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b", True,
    ),
    SourcePin(
        "work151-factor-graph", "internal", "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83", True,
    ),
    SourcePin(
        "work166-hdag", "internal", "apoly/hdag_typed_transfer.py",
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
        "Coh_poly/work166-hdag-typed-transfer/v1",
        "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3", True,
    ),
    SourcePin(
        "work170-route-core", "internal", "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
        "Coh_poly/work170-route-cell-core/v1",
        "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83", True,
    ),
    SourcePin(
        "work177-indexed-routes", "internal", "apoly/indexed_route_families.py",
        "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027",
        "Coh_poly/work177-indexed-route-families/v1",
        "6b66e8aead5f39e62f2b61568960013990ecd68fb146c5c5a0d58ce9013bc7b1", True,
    ),
    SourcePin(
        "hdag-paper1", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper1.tex",
        "3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5",
        None, None, True,
    ),
    SourcePin(
        "hdag-paper2", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper2.tex",
        "6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3",
        None, None, True,
    ),
    SourcePin(
        "hdag-paper3", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper3_preview.tex",
        "39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc",
        None, None, True,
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


def _pin_path(pin: SourcePin) -> Path:
    path = Path(pin.path)
    return path if path.is_absolute() else _root() / path


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        type(pin) is SourcePin and pin.read_only
        and _pin_path(pin).is_file()
        and hashlib.sha256(_pin_path(pin).read_bytes()).hexdigest() == pin.sha256
        for pin in pins
    )


@dataclass(frozen=True, slots=True)
class PaperRead:
    identifier: str
    source_pin: str
    anchors: tuple[str, ...]
    anchor_checks: int
    anchor_failures: int
    source_modified: bool
    large_enumeration_replayed: bool
    digest: str


def _paper_reads() -> tuple[PaperRead, ...]:
    specs = (
        ("hdag-paper1", (r"\label{ex:coherence}", r"\label{prop:sufficiency}")),
        ("hdag-paper2", (r"\label{defn:pathexact}",
                         "root-to-leaf route encodings rather than complete tree histories")),
        ("hdag-paper3", (
            "Complete lineage gives canonical coherence but noncanonical optimization",
            r"\label{eq:partition-forest}",
            "transaction realization fibers become contractible after Cech completion",
        )),
    )
    pins = {pin.identifier: pin for pin in SOURCE_PINS}
    result = []
    for identifier, anchors in specs:
        source = _pin_path(pins[identifier]).read_text()
        failures = sum(anchor not in source for anchor in anchors)
        result.append(of._seal(PaperRead(
            f"work178/read/{identifier}", identifier, anchors, len(anchors),
            failures, False, False, "",
        )))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class PosetSpec:
    identifier: str
    events: tuple[str, ...]
    strict_order: tuple[tuple[str, str], ...]
    source_kind: str
    pure_complete_ideal_states: bool
    proof_comparison_cells_supplied: bool
    digest: str


def _poset(identifier: str, events: tuple[str, ...],
           order: tuple[tuple[str, str], ...], source_kind: str,
           *, pure: bool, proof_cells: bool = False) -> PosetSpec:
    row = of._seal(PosetSpec(
        identifier, events, tuple(sorted(order)), source_kind, pure,
        proof_cells, "",
    ))
    if not _poset_valid(row):
        raise ValueError(f"invalid poset {identifier}")
    return row


def _poset_valid(spec: object) -> bool:
    if type(spec) is not PosetSpec or not of._seal_valid(spec, PosetSpec):
        return False
    events = set(spec.events)
    relation = set(spec.strict_order)
    if len(events) != len(spec.events) or any(
        left not in events or right not in events or left == right
        for left, right in relation
    ):
        return False
    return all((left, right) in relation
               for left, middle in relation for source, right in relation
               if middle == source)


def _ideals(spec: PosetSpec) -> tuple[frozenset[str], ...]:
    relation = set(spec.strict_order)
    return tuple(
        frozenset(subset)
        for size in range(len(spec.events) + 1)
        for subset in combinations(spec.events, size)
        if all(right not in subset or left in subset for left, right in relation)
    )


def _enabled(spec: PosetSpec, ideal: frozenset[str]) -> tuple[str, ...]:
    relation = set(spec.strict_order)
    return tuple(event for event in spec.events if event not in ideal and all(
        predecessor in ideal
        for predecessor, target in relation if target == event
    ))


def _linear_extensions(spec: PosetSpec) -> tuple[tuple[str, ...], ...]:
    relation = set(spec.strict_order)
    return tuple(order for order in permutations(spec.events) if all(
        order.index(left) < order.index(right) for left, right in relation
    ))


def _route_graph(spec: PosetSpec, routes: tuple[tuple[str, ...], ...]
                 ) -> tuple[tuple[tuple[str, ...], tuple[str, ...]], ...]:
    relation = set(spec.strict_order)
    edges = []
    for left, right in combinations(routes, 2):
        differences = tuple(i for i in range(len(left)) if left[i] != right[i])
        if len(differences) != 2 or differences[1] != differences[0] + 1:
            continue
        i = differences[0]
        if left[i] != right[i + 1] or left[i + 1] != right[i]:
            continue
        a, b = left[i], left[i + 1]
        if (a, b) not in relation and (b, a) not in relation:
            edges.append((left, right))
    return tuple(edges)


def _component_count(vertices: tuple[tuple[str, ...], ...], edges) -> int:
    neighbors = {vertex: set() for vertex in vertices}
    for left, right in edges:
        neighbors[left].add(right)
        neighbors[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        pending = [unseen.pop()]
        while pending:
            current = pending.pop()
            new = neighbors[current] & unseen
            unseen -= new
            pending.extend(new)
    return count


@dataclass(frozen=True, slots=True)
class IdealComplexProfile:
    identifier: str
    poset_identifier: str
    event_count: int
    strict_order_count: int
    ideal_count: int
    linear_extensions: tuple[tuple[str, ...], ...]
    route_count: int
    cube_counts_by_dimension: tuple[int, ...]
    maximum_concurrency: int
    route_graph_edge_count: int
    route_graph_component_count: int
    maximal_chain_checks: int
    maximal_chain_failures: int
    adjacent_swap_square_checks: int
    adjacent_swap_square_failures: int
    euler_characteristic: int
    full_boolean_cube: bool
    semantic_route_cells_admitted: bool
    proof_comparison_cells_inferred: bool
    digest: str


def build_poset_profile(spec: PosetSpec) -> IdealComplexProfile:
    if not _poset_valid(spec):
        raise TypeError("profile requires a sealed finite poset")
    ideals = _ideals(spec)
    routes = _linear_extensions(spec)
    route_edges = _route_graph(spec, routes)
    dimensions = len(spec.events)
    cube_counts = [len(ideals)] + [0] * dimensions
    max_concurrency = 0
    for ideal in ideals:
        enabled = _enabled(spec, ideal)
        max_concurrency = max(max_concurrency, len(enabled))
        for degree in range(1, len(enabled) + 1):
            cube_counts[degree] += comb(len(enabled), degree)
    while len(cube_counts) > 1 and cube_counts[-1] == 0:
        cube_counts.pop()
    maximal_failures = 0
    for route in routes:
        prefixes = tuple(frozenset(route[:length])
                         for length in range(len(route) + 1))
        maximal_failures += any(prefix not in ideals for prefix in prefixes)
        maximal_failures += any(
            route[index] not in _enabled(spec, prefixes[index])
            for index in range(len(route))
        )
    square_failures = 0
    for left, right in route_edges:
        index = next(i for i in range(len(left)) if left[i] != right[i])
        base = frozenset(left[:index])
        pair = frozenset((left[index], left[index + 1]))
        square_failures += not pair <= frozenset(_enabled(spec, base))
        square_failures += base | pair not in ideals
    euler = sum(((-1) ** degree) * count
                for degree, count in enumerate(cube_counts))
    full_boolean = not spec.strict_order and len(ideals) == 2 ** dimensions
    return of._seal(IdealComplexProfile(
        f"{spec.identifier}/ideal-complex", spec.identifier, dimensions,
        len(spec.strict_order), len(ideals), routes, len(routes),
        tuple(cube_counts), max_concurrency, len(route_edges),
        _component_count(routes, route_edges), len(routes), maximal_failures,
        len(route_edges), square_failures, euler, full_boolean,
        spec.pure_complete_ideal_states, False, "",
    ))


@dataclass(frozen=True, slots=True)
class GenericDependencyAtlas:
    dimensions: tuple[int, ...]
    naturally_labelled_poset_counts: tuple[int, ...]
    total_poset_count: int
    total_ideal_count: int
    total_linear_extension_count: int
    total_route_graph_edge_count: int
    maximal_chain_checks: int
    maximal_chain_failures: int
    adjacent_swap_square_checks: int
    adjacent_swap_square_failures: int
    route_connectivity_failures: int
    euler_contractibility_screen_failures: int
    boolean_iff_antichain_checks: int
    boolean_iff_antichain_failures: int
    maximum_concurrency: int
    exhaustive_through_dimension: int
    arbitrary_dag_semantic_commutation_claimed: bool
    digest: str


def _transitive_orders(q: int) -> tuple[tuple[tuple[str, str], ...], ...]:
    events = tuple(str(index) for index in range(q))
    pairs = tuple((events[i], events[j]) for i in range(q) for j in range(i + 1, q))
    result = []
    for mask in range(1 << len(pairs)):
        relation = {pair for index, pair in enumerate(pairs) if mask & (1 << index)}
        if all((left, right) in relation
               for left, middle in relation for source, right in relation
               if middle == source):
            result.append(tuple(sorted(relation)))
    return tuple(result)


def _generic_atlas() -> GenericDependencyAtlas:
    profiles = []
    counts = []
    boolean_failures = 0
    for q in range(5):
        orders = _transitive_orders(q)
        counts.append(len(orders))
        for index, order in enumerate(orders):
            spec = _poset(
                f"work178/generic-poset/{q}/{index}",
                tuple(str(i) for i in range(q)), order, "generic dependency",
                pure=False,
            )
            profile = build_poset_profile(spec)
            profiles.append(profile)
            boolean_failures += profile.full_boolean_cube != (len(order) == 0)
    return of._seal(GenericDependencyAtlas(
        tuple(range(5)), tuple(counts), len(profiles),
        sum(row.ideal_count for row in profiles),
        sum(row.route_count for row in profiles),
        sum(row.route_graph_edge_count for row in profiles),
        sum(row.maximal_chain_checks for row in profiles),
        sum(row.maximal_chain_failures for row in profiles),
        sum(row.adjacent_swap_square_checks for row in profiles),
        sum(row.adjacent_swap_square_failures for row in profiles),
        sum(row.route_graph_component_count != 1 for row in profiles),
        sum(row.euler_characteristic != 1 for row in profiles),
        len(profiles), boolean_failures,
        max(row.maximum_concurrency for row in profiles), 4, False, "",
    ))


def _antichain(identifier: str, q: int, source: str, *, pure: bool) -> PosetSpec:
    return _poset(identifier, tuple(chr(ord("a") + i) for i in range(q)), (),
                  source, pure=pure)


@dataclass(frozen=True, slots=True)
class HdagLineageProbe:
    poset: PosetSpec
    profile: IdealComplexProfile
    ideal_state_checks: int
    ideal_state_failures: int
    complete_lineage_count: int
    observed_complete_lineage_count: int
    incomplete_control_lineage_count: int
    incomplete_control_complete: bool
    route_dual_edge_count: int
    route_dual_hexagon_count: int
    endpoint_cech_vertex_count: int
    endpoint_cech_edge_count: int
    endpoint_cech_dimension: int
    state_corner_count: int
    state_edge_count: int
    state_square_count: int
    state_cube_count: int
    lineage_routes_identified_with_state_corners: bool
    cech_identified_with_route_dual: bool
    complete_lineage_needed_without_poset_metadata: bool
    digest: str


def _hdag_probe() -> HdagLineageProbe:
    spec = _antichain("work178/hdag/three-independent-events", 3,
                      "bounded complete-lineage fixture", pure=True)
    profile = build_poset_profile(spec)
    ideals = _ideals(spec)
    failures = 0
    for ideal in ideals:
        bits = tuple(int(event in ideal) for event in spec.events)
        failures += sum(bits) != len(ideal)
        failures += frozenset(event for event, bit in zip(spec.events, bits, strict=True)
                              if bit) != ideal
    return of._seal(HdagLineageProbe(
        spec, profile, 2 * len(ideals), failures, factorial(3),
        profile.route_count, profile.route_count - 1, False,
        profile.route_graph_edge_count, 1, profile.route_count,
        comb(profile.route_count, 2), profile.route_count - 1,
        profile.cube_counts_by_dimension[0],
        profile.cube_counts_by_dimension[1],
        profile.cube_counts_by_dimension[2],
        profile.cube_counts_by_dimension[3], False, False, True, "",
    ))


def _unique_eml_nodes(term: eml127.EmlTerm) -> int:
    seen: set[int] = set()
    pending = [term]
    count = 0
    while pending:
        node = pending.pop()
        if id(node) in seen:
            continue
        seen.add(id(node))
        if type(node) is eml127.EmlNode:
            count += 1
            pending.extend((node.left, node.right))
    return count


@dataclass(frozen=True, slots=True)
class EmlDagProbe:
    expanded_poset: PosetSpec
    expanded_profile: IdealComplexProfile
    shared_poset: PosetSpec
    shared_profile: IdealComplexProfile
    expanded_unique_eml_nodes: int
    shared_unique_eml_nodes: int
    expanded_tree_gate_cost: int
    shared_tree_gate_cost: int
    expanded_hash_consed_roots: int
    shared_hash_consed_roots: int
    safe_real_evaluation_checks: int
    safe_real_evaluation_failures: int
    undefined_domain_control_rejected: bool
    ideal_fold_checks: int
    ideal_fold_failures: int
    ideal_fold_surjective: bool
    ideal_fold_fiber_sizes: tuple[int, ...]
    lineage_fold_source_count: int
    lineage_fold_target_count: int
    expanded_square_cells_collapsed: int
    semantic_values_equal: bool
    branch_aware_complex_semantics_transferred: bool
    digest: str


def _eml_probe() -> EmlDagProbe:
    expanded_spec = _poset(
        "work178/eml/expanded-occurrence-tree", ("uL", "uR", "z"),
        (("uL", "z"), ("uR", "z")), "EML occurrence tree", pure=True,
    )
    shared_spec = _poset(
        "work178/eml/shared-dag", ("u", "z"), (("u", "z"),),
        "hash-consed EML DAG", pure=True,
    )
    expanded_profile = build_poset_profile(expanded_spec)
    shared_profile = build_poset_profile(shared_spec)
    x = eml127.eml_variable("x")
    one = eml127.eml_one()
    u_left = eml127.eml(x, one)
    u_right = eml127.eml(x, one)
    expanded = eml127.eml(u_left, u_right)
    u_shared = eml127.eml(x, one)
    shared = eml127.eml(u_shared, u_shared)
    expanded_cost = eml127.compute_eml_cost(expanded)
    shared_cost = eml127.compute_eml_cost(shared)
    checks = failures = 0
    for value in (-2, -1, 0, 1, 2):
        left = eml127.evaluate_eml(expanded, {"x": value})
        right = eml127.evaluate_eml(shared, {"x": value})
        checks += 1
        failures += (
            left.status is not eml127.RealEvaluationStatus.DEFINED
            or right.status is not eml127.RealEvaluationStatus.DEFINED
            or left.value is None or right.value is None
            or abs(left.value - right.value) > 1e-12
        )
    raw_bad = eml127.eml(eml127.eml_variable("x"), eml127.eml_variable("y"))
    rejected = eml127.evaluate_eml(raw_bad, {"x": 0, "y": -1}).status \
        is eml127.RealEvaluationStatus.DOMAIN_UNDEFINED
    event_map = {"uL": "u", "uR": "u", "z": "z"}
    source_ideals = _ideals(expanded_spec)
    target_ideals = _ideals(shared_spec)
    images = tuple(frozenset(event_map[event] for event in ideal)
                   for ideal in source_ideals)
    fold_failures = sum(image not in target_ideals for image in images)
    fibers = tuple(sorted(images.count(ideal) for ideal in target_ideals))
    return of._seal(EmlDagProbe(
        expanded_spec, expanded_profile, shared_spec, shared_profile,
        _unique_eml_nodes(expanded), _unique_eml_nodes(shared),
        expanded_cost.eml_gates, shared_cost.eml_gates,
        expanded_cost.hash_consed_eml_roots,
        shared_cost.hash_consed_eml_roots, checks, failures, rejected,
        len(source_ideals), fold_failures, set(images) == set(target_ideals),
        fibers, expanded_profile.route_count, shared_profile.route_count,
        expanded_profile.cube_counts_by_dimension[2], failures == 0,
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class EtpProofProbe:
    poset: PosetSpec
    profile: IdealComplexProfile
    ideal_term_states: tuple[tuple[tuple[str, ...], str], ...]
    state_assignment_checks: int
    state_assignment_failures: int
    peiffer_lineage_count: int
    peiffer_routes_distinct: bool
    independent_middle_square_supplied_as_state_cell: bool
    work126_proof_comparison_cell_supplied: bool
    direct_path_present: bool
    direct_path_compared_to_peiffer_paths: bool
    selected_implication_graph_identified_with_state_complex: bool
    digest: str


def _etp_probe() -> EtpProofProbe:
    spec = _poset(
        "work178/etp/E46-peiffer-fork-join", ("prefix", "left", "right", "suffix"),
        (("prefix", "left"), ("prefix", "right"),
         ("prefix", "suffix"), ("left", "suffix"), ("right", "suffix")),
        "proof-relevant contextual rewrites", pure=True, proof_cells=False,
    )
    profile = build_poset_profile(spec)
    state_by_ideal = {
        frozenset(): "x*(y*z)",
        frozenset(("prefix",)): "(x*y)*(y*z)",
        frozenset(("prefix", "left")): "(y*x)*(y*z)",
        frozenset(("prefix", "right")): "(x*y)*(z*y)",
        frozenset(("prefix", "left", "right")): "(y*x)*(z*y)",
        frozenset(spec.events): "(x*y)*z",
    }
    ideals = _ideals(spec)
    failures = sum(ideal not in state_by_ideal for ideal in ideals)
    rows = tuple((tuple(sorted(ideal)), state_by_ideal[ideal]) for ideal in ideals)
    return of._seal(EtpProofProbe(
        spec, profile, rows, len(ideals), failures, profile.route_count,
        len(set(profile.linear_extensions)) == profile.route_count,
        profile.cube_counts_by_dimension[2] == 1, False, True, False,
        False, "",
    ))


def _matmul_mod3(left: tuple[tuple[int, ...], ...],
                 right: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % 3
                       for j in range(len(right[0])))
                 for i in range(len(left)))


@dataclass(frozen=True, slots=True)
class RankSkipProbe:
    direct_skip_matrix: tuple[tuple[int, ...], ...]
    direct_skip_nonzero: bool
    consecutive_differential_composite: tuple[tuple[int, ...], ...]
    consecutive_differential_composite_zero: bool
    direct_skip_is_consecutive_differential_composite: bool
    one_phantom_composite: tuple[tuple[int, ...], ...]
    one_phantom_rejected: bool
    inserted_coordinates: tuple[str, ...]
    inserted_coordinate_count: int
    staged_poset: PosetSpec
    staged_profile: IdealComplexProfile
    semantic_triangle_checks: int
    semantic_triangle_failures: int
    semantic_readout_is_differential: bool
    repaired_chain_route_q2_count: int
    geometric_rank_supplied: bool
    digest: str


def _rank_skip_probe() -> RankSkipProbe:
    direct = ((1,),)
    d2 = ((1, 1), (1, 1))
    d1 = ((1, 2), (2, 1))
    square = _matmul_mod3(d1, d2)
    ell = ((1,), (0,))
    rho = ((1, 0),)
    triangle = _matmul_mod3(rho, _matmul_mod3(d2, ell))
    one = _matmul_mod3(((1,),), ((1,),))
    spec = _poset(
        "work178/rank-skip/staged-semantic-triangle",
        ("lift", "d2", "readout"),
        (("lift", "d2"), ("lift", "readout"), ("d2", "readout")),
        "representation-level split repair", pure=True,
    )
    profile = build_poset_profile(spec)
    return of._seal(RankSkipProbe(
        direct, direct != ((0,),), square,
        square == ((0, 0), (0, 0)), False, one,
        one != ((0,),), ("W", "p+", "p-", "Ybar"), 4, spec, profile,
        1, int(triangle != direct), False,
        profile.cube_counts_by_dimension[2]
        if len(profile.cube_counts_by_dimension) > 2 else 0, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FactorPlanProbe:
    factored_poset: PosetSpec
    factored_profile: IdealComplexProfile
    shared_poset: PosetSpec
    shared_profile: IdealComplexProfile
    fresh_poset: PosetSpec
    fresh_profile: IdealComplexProfile
    copy_poset: PosetSpec
    copy_profile: IdealComplexProfile
    exact_boundary_checks: int
    exact_boundary_failures: int
    two_schedule_checks: int
    two_schedule_failures: int
    raw_fresh_checks: int
    diagonal_checks: int
    left_projection_failures: int
    right_projection_failures: int
    raw_factor_graph_supplies_schedule: bool
    contraction_plan_required: bool
    same_dependency_geometry_implies_same_boundary_semantics: bool
    digest: str


def _factor_probe() -> FactorPlanProbe:
    factored = _poset(
        "work178/factor/factored-plan", ("add", "mul"), (("add", "mul"),),
        "chosen factor contraction plan", pure=True,
    )
    shared = _poset(
        "work178/factor/shared-plan", ("mulL", "mulR", "add"),
        (("mulL", "add"), ("mulR", "add")),
        "chosen shared-DAG plan", pure=True,
    )
    fresh = _poset(
        "work178/factor/fresh-plan", ("mulL", "mulR", "add"),
        (("mulL", "add"), ("mulR", "add")),
        "chosen fresh-port plan", pure=True,
    )
    copy = _poset(
        "work178/factor/copy-plan", ("copy", "mulL", "mulR", "add"),
        (("copy", "mulL"), ("copy", "mulR"), ("copy", "add"),
         ("mulL", "add"), ("mulR", "add")),
        "chosen explicit-COPY plan", pure=True,
    )
    exact_checks = exact_failures = schedule_checks = schedule_failures = 0
    for x, y, z in product(range(3), repeat=3):
        factored_value = x * ((y + z) % 3) % 3
        left, right = x * y % 3, x * z % 3
        shared_value = (left + right) % 3
        exact_checks += 1
        exact_failures += factored_value != shared_value
        for order in (("left", "right"), ("right", "left")):
            values = {}
            for side in order:
                values[side] = left if side == "left" else right
            schedule_checks += 1
            schedule_failures += (values["left"] + values["right"]) % 3 \
                != shared_value
    raw_checks = diagonal_checks = left_failures = right_failures = 0
    for x_left, y, x_right, z in product(range(3), repeat=4):
        output = (x_left * y + x_right * z) % 3
        raw_checks += 1
        left_output = x_left * ((y + z) % 3) % 3
        right_output = x_right * ((y + z) % 3) % 3
        left_failures += left_output != output
        right_failures += right_output != output
        if x_left == x_right:
            diagonal_checks += 1
    return of._seal(FactorPlanProbe(
        factored, build_poset_profile(factored),
        shared, build_poset_profile(shared),
        fresh, build_poset_profile(fresh),
        copy, build_poset_profile(copy), exact_checks, exact_failures,
        schedule_checks, schedule_failures, raw_checks, diagonal_checks,
        left_failures, right_failures, False, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class GeometricMorphism:
    identifier: str
    source_poset: str
    target_poset: str
    event_map: tuple[tuple[str, str], ...]
    bijective_on_events: bool
    order_reflected_and_preserved: bool
    ideal_bijection: bool
    cube_profile_preserved: bool
    route_count_preserved: bool
    geometric_isomorphism: bool
    semantic_adapter_supplied: bool
    proof_cell_adapter_supplied: bool
    digest: str


def _geometric_morphism(identifier: str, source: PosetSpec, target: PosetSpec,
                        event_map: tuple[tuple[str, str], ...], *,
                        semantic: bool, proof_cells: bool) -> GeometricMorphism:
    mapping = dict(event_map)
    bijective = (set(mapping) == set(source.events)
                 and set(mapping.values()) == set(target.events)
                 and len(set(mapping.values())) == len(target.events))
    source_relation = set(source.strict_order)
    target_relation = set(target.strict_order)
    order_exact = bijective and {
        (mapping[left], mapping[right]) for left, right in source_relation
    } == target_relation
    source_ideals = _ideals(source)
    target_ideals = _ideals(target)
    images = tuple(frozenset(mapping[event] for event in ideal)
                   for ideal in source_ideals) if bijective else ()
    ideal_bijection = order_exact and set(images) == set(target_ideals) \
        and len(images) == len(target_ideals)
    source_profile = build_poset_profile(source)
    target_profile = build_poset_profile(target)
    cube = source_profile.cube_counts_by_dimension \
        == target_profile.cube_counts_by_dimension
    routes = source_profile.route_count == target_profile.route_count
    return of._seal(GeometricMorphism(
        identifier, source.identifier, target.identifier, event_map, bijective,
        order_exact, ideal_bijection, cube, routes,
        bijective and order_exact and ideal_bijection and cube and routes,
        semantic, proof_cells, "",
    ))


@dataclass(frozen=True, slots=True)
class TransferDecision:
    identifier: str
    source: str
    target: str
    adapter: str
    hypotheses_match: bool
    status: str
    consequence: str
    retained_boundary: str
    digest: str


def _transfers() -> tuple[TransferDecision, ...]:
    rows = (
        ("order-ideal-core", "finite dependency poset", "cubical prefix complex",
         "P |-> J(P) with enabled antichain cubes", True, "instantiated",
         "linear extensions are maximal routes and adjacent incomparable swaps have squares",
         "semantic commutation still requires pure complete ideal states"),
        ("hdag-complete-lineage", "complete independent lineage fixture", "Q3 route cell",
         "subset/bit-state isomorphism", True, "instantiated",
         "six complete lineages recover the six Q3 routes and dual hexagon",
         "an incomplete observed lineage set does not recover the missing route"),
        ("hdag-cech", "six same-endpoint lineages", "kernel-pair Cech simplex",
         "endpoint realization", True, "instantiated",
         "the bounded Cech component is Delta5",
         "Delta5 is neither Q3 nor its route-dual hexagon"),
        ("eml-dag", "pure strict-real EML DAG", "order-ideal state complex",
         "operation dependency extraction", True, "instantiated",
         "expanded occurrence tree has one scheduling square; shared DAG has a chain",
         "complex branches are not transferred by the safe-real fixture"),
        ("eml-sharing-fold", "expanded EML occurrences", "shared EML DAG",
         "uL,uR |-> u", True, "instantiated",
         "a semantic-preserving fold collapses the scheduling square and both routes",
         "tree and DAG route geometries are not isomorphic"),
        ("etp-peiffer", "two disjoint contextual rewrites", "dependency state square",
         "literal six-state fork/join fixture", True, "instantiated",
         "the two Peiffer schedules are the maximal routes of one Q2 interval",
         "Work126 supplied no proof comparison 2-cell for them"),
        ("etp-implication", "selected implication graph", "dependency state complex",
         "none", False, "guarded", "syntax edges remain proof paths",
         "an implication edge is not an ideal state or higher cell"),
        ("rank-skip", "nonzero direct skip J", "two consecutive differentials",
         "attempted factorization", False, "obstructed",
         "d1*d2 is zero while J is nonzero",
         "the four-coordinate repair uses an external semantic readout"),
        ("rank-repair-schedule", "split repair triangle", "chain dependency complex",
         "lift < d2 < readout", True, "instantiated",
         "the staged calculation has one lineage and no concurrency cell",
         "its readout is not a differential and has no geometric rank"),
        ("factor-plan", "chosen pure factor contraction plan", "order-ideal complex",
         "operation dependency poset", True, "instantiated",
         "shared and COPY plans expose one scheduling square",
         "the raw factor graph does not choose a contraction plan"),
        ("factor-freshness", "shared/fresh equal dependency shapes", "common boundary tensor",
         "diagonal xL=xR", True, "instantiated",
         "semantic agreement lands exactly on the diagonal fiber",
         "same schedule geometry alone does not supply the diagonal"),
        ("cross-geometry", "EML/ETP/HDAG dependency shapes", "factor/Boolean shapes",
         "three explicit event-poset maps", True, "instantiated",
         "three geometric isomorphisms preserve ideals, cubes, and routes",
         "two have no semantic adapter and none creates a proof cell"),
        ("raw-dag-effects", "arbitrary dependency DAG", "semantic route cells",
         "none", False, "guarded", "J(P) remains a combinatorial schedule object",
         "side effects or incomplete states can break semantic squares"),
    )
    return tuple(of._seal(TransferDecision(
        f"work178/transfer/{identifier}", source, target, adapter, match,
        status, consequence, boundary, "",
    )) for identifier, source, target, adapter, match, status, consequence,
       boundary in rows)


@dataclass(frozen=True, slots=True)
class Work178CrossLineageRouteTransferReport:
    identifier: str
    source_pins: tuple[SourcePin, ...]
    paper_reads: tuple[PaperRead, ...]
    generic_atlas: GenericDependencyAtlas
    hdag: HdagLineageProbe
    eml: EmlDagProbe
    etp: EtpProofProbe
    rank_skip: RankSkipProbe
    factor: FactorPlanProbe
    geometric_morphisms: tuple[GeometricMorphism, ...]
    transfers: tuple[TransferDecision, ...]
    paper_count: int
    paper_anchor_check_count: int
    paper_anchor_failure_count: int
    instantiated_transfer_count: int
    guarded_transfer_count: int
    obstructed_transfer_count: int
    geometric_isomorphism_count: int
    semantic_geometric_isomorphism_count: int
    predecessor_experiment_replay_count: int
    total_new_check_count: int
    total_new_failure_count: int
    universal_dependency_ontology_claimed: bool
    proof_cells_inferred_from_commuting_schedules: bool
    semantic_equivalence_inferred_from_geometry: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


@lru_cache(maxsize=1)
def _assemble() -> Work178CrossLineageRouteTransferReport:
    papers = _paper_reads()
    atlas = _generic_atlas()
    hdag = _hdag_probe()
    eml = _eml_probe()
    etp = _etp_probe()
    rank_skip = _rank_skip_probe()
    factor = _factor_probe()
    # HDAG Q3 is identified with the generic Work-170 Boolean route shape by
    # an explicit subset/axis map; the other two maps preserve only geometry.
    generic_q3 = _antichain("work178/generic/Q3", 3, "Work170 Boolean Q3", pure=True)
    morphisms = (
        _geometric_morphism(
            "work178/morphism/hdag-to-Q3", hdag.poset, generic_q3,
            (("a", "a"), ("b", "b"), ("c", "c")), semantic=True,
            proof_cells=False,
        ),
        _geometric_morphism(
            "work178/morphism/eml-expanded-to-factor-shared",
            eml.expanded_poset, factor.shared_poset,
            (("uL", "mulL"), ("uR", "mulR"), ("z", "add")),
            semantic=False, proof_cells=False,
        ),
        _geometric_morphism(
            "work178/morphism/etp-peiffer-to-factor-copy",
            etp.poset, factor.copy_poset,
            (("prefix", "copy"), ("left", "mulL"),
             ("right", "mulR"), ("suffix", "add")),
            semantic=False, proof_cells=False,
        ),
    )
    transfers = _transfers()
    check_count = (
        sum(row.anchor_checks for row in papers)
        + atlas.maximal_chain_checks + atlas.adjacent_swap_square_checks
        + atlas.boolean_iff_antichain_checks + atlas.total_poset_count * 2
        + hdag.ideal_state_checks + eml.safe_real_evaluation_checks
        + eml.ideal_fold_checks + etp.state_assignment_checks
        + rank_skip.semantic_triangle_checks + factor.exact_boundary_checks
        + factor.two_schedule_checks + factor.raw_fresh_checks
        + factor.diagonal_checks + len(morphisms) * 5 + len(transfers)
    )
    failure_count = (
        sum(row.anchor_failures for row in papers)
        + atlas.maximal_chain_failures + atlas.adjacent_swap_square_failures
        + atlas.boolean_iff_antichain_failures
        + atlas.route_connectivity_failures
        + atlas.euler_contractibility_screen_failures
        + hdag.ideal_state_failures + eml.safe_real_evaluation_failures
        + eml.ideal_fold_failures + etp.state_assignment_failures
        + rank_skip.semantic_triangle_failures + factor.exact_boundary_failures
        + factor.two_schedule_failures
        + sum(not row.geometric_isomorphism for row in morphisms)
        + sum(row.status == "instantiated" and not row.hypotheses_match
              for row in transfers)
    )
    return of._seal(Work178CrossLineageRouteTransferReport(
        WORK178_IDENTIFIER, SOURCE_PINS, papers, atlas, hdag, eml, etp,
        rank_skip, factor, morphisms, transfers, len(papers),
        sum(row.anchor_checks for row in papers),
        sum(row.anchor_failures for row in papers),
        sum(row.status == "instantiated" for row in transfers),
        sum(row.status == "guarded" for row in transfers),
        sum(row.status == "obstructed" for row in transfers),
        sum(row.geometric_isomorphism for row in morphisms),
        sum(row.geometric_isomorphism and row.semantic_adapter_supplied
            for row in morphisms), 0, check_count, failure_count,
        False, False, False,
        (
            "maximal chains of a finite dependency-poset ideal lattice are exactly its complete execution lineages",
            "concurrently enabled incomparable events span Boolean intervals whose adjacent route swaps have literal state squares",
            "the antichain case recovers the full Boolean route cell and its permutohedral route dual",
            "pure EML DAGs and chosen pure factor-contraction plans instantiate the ideal-state construction",
            "sharing is a semantic-preserving but geometry-collapsing fold from an EML occurrence tree to its DAG",
            "the ETP Peiffer siblings form a dependency square while remaining without a supplied proof comparison cell",
            "explicit event-poset isomorphisms give geometry-preserving maps across HDAG, EML, ETP, and factor sectors without forcing semantic maps",
        ),
        (
            "a dependency poset alone does not certify pure path-independent semantic states",
            "complete observed lineages are not inferred from an incomplete route sample without poset metadata",
            "the endpoint Cech simplex, route-dual graph, and order-ideal state complex are not identified",
            "a commuting schedule square is not automatically a proof comparison 2-cell",
            "an ETP implication edge is not a dependency or state-complex incidence",
            "a nonzero rank skip is not the composite of consecutive chain differentials",
            "the repaired semantic readout is not promoted to a differential or geometric rank",
            "a raw factor graph does not select its own contraction schedule",
            "isomorphic dependency geometry does not imply equal elementary, equational, or tensor semantics",
            "safe-real EML evidence does not transfer complex branch or monodromy data",
            "the bounded naturally labelled poset screen is not a classification of arbitrary DAG programs",
        ), "",
    ))


def build_work178_cross_lineage_route_transfer_report(
) -> Work178CrossLineageRouteTransferReport:
    report = _assemble()
    if not verify_work178_cross_lineage_route_transfer_report(report):
        raise AssertionError("invalid Work-178 cross-lineage route report")
    return report


def verify_work178_cross_lineage_route_transfer_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work178CrossLineageRouteTransferReport)
        assert report == _assemble()
        assert report.identifier == WORK178_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert report.paper_count == 3
        assert report.paper_anchor_check_count == 7
        assert report.paper_anchor_failure_count == 0
        assert all(not row.source_modified and not row.large_enumeration_replayed
                   for row in report.paper_reads)
        atlas = report.generic_atlas
        assert atlas.dimensions == (0, 1, 2, 3, 4)
        assert atlas.naturally_labelled_poset_counts == (1, 1, 2, 7, 40)
        assert atlas.total_poset_count == 51
        assert atlas.maximal_chain_failures == 0
        assert atlas.adjacent_swap_square_failures == 0
        assert atlas.route_connectivity_failures == 0
        assert atlas.euler_contractibility_screen_failures == 0
        assert atlas.boolean_iff_antichain_failures == 0
        assert atlas.maximum_concurrency == 4
        assert not atlas.arbitrary_dag_semantic_commutation_claimed
        hdag = report.hdag
        assert hdag.profile.cube_counts_by_dimension == (8, 12, 6, 1)
        assert hdag.profile.route_count == hdag.complete_lineage_count == 6
        assert hdag.profile.route_graph_edge_count == 6
        assert hdag.route_dual_hexagon_count == 1
        assert (hdag.endpoint_cech_vertex_count, hdag.endpoint_cech_edge_count,
                hdag.endpoint_cech_dimension) == (6, 15, 5)
        assert (hdag.state_corner_count, hdag.state_edge_count,
                hdag.state_square_count, hdag.state_cube_count) == (8, 12, 6, 1)
        assert hdag.incomplete_control_lineage_count == 5
        assert not hdag.incomplete_control_complete
        assert not hdag.lineage_routes_identified_with_state_corners
        assert not hdag.cech_identified_with_route_dual
        eml = report.eml
        assert eml.expanded_profile.cube_counts_by_dimension == (5, 5, 1)
        assert eml.shared_profile.cube_counts_by_dimension == (3, 2)
        assert (eml.expanded_profile.route_count,
                eml.shared_profile.route_count) == (2, 1)
        assert (eml.expanded_unique_eml_nodes, eml.shared_unique_eml_nodes) == (3, 2)
        assert eml.safe_real_evaluation_failures == 0
        assert eml.undefined_domain_control_rejected
        assert eml.ideal_fold_surjective and eml.ideal_fold_failures == 0
        assert eml.ideal_fold_fiber_sizes == (1, 1, 3)
        assert eml.expanded_square_cells_collapsed == 1
        assert eml.semantic_values_equal
        assert not eml.branch_aware_complex_semantics_transferred
        etp = report.etp
        assert etp.profile.cube_counts_by_dimension == (6, 6, 1)
        assert etp.peiffer_lineage_count == 2
        assert etp.independent_middle_square_supplied_as_state_cell
        assert not etp.work126_proof_comparison_cell_supplied
        assert etp.direct_path_present
        assert not etp.direct_path_compared_to_peiffer_paths
        assert not etp.selected_implication_graph_identified_with_state_complex
        rank = report.rank_skip
        assert rank.direct_skip_nonzero
        assert rank.consecutive_differential_composite_zero
        assert not rank.direct_skip_is_consecutive_differential_composite
        assert rank.one_phantom_rejected
        assert rank.inserted_coordinate_count == 4
        assert rank.staged_profile.cube_counts_by_dimension == (4, 3)
        assert rank.semantic_triangle_failures == 0
        assert not rank.semantic_readout_is_differential
        assert rank.repaired_chain_route_q2_count == 0
        assert not rank.geometric_rank_supplied
        factor = report.factor
        assert factor.factored_profile.cube_counts_by_dimension == (3, 2)
        assert factor.shared_profile.cube_counts_by_dimension == (5, 5, 1)
        assert factor.fresh_profile.cube_counts_by_dimension == (5, 5, 1)
        assert factor.copy_profile.cube_counts_by_dimension == (6, 6, 1)
        assert (factor.exact_boundary_checks, factor.exact_boundary_failures) == (27, 0)
        assert (factor.two_schedule_checks, factor.two_schedule_failures) == (54, 0)
        assert (factor.raw_fresh_checks, factor.diagonal_checks) == (81, 27)
        assert (factor.left_projection_failures,
                factor.right_projection_failures) == (36, 36)
        assert not factor.raw_factor_graph_supplies_schedule
        assert factor.contraction_plan_required
        assert not factor.same_dependency_geometry_implies_same_boundary_semantics
        assert report.geometric_isomorphism_count == 3
        assert report.semantic_geometric_isomorphism_count == 1
        assert all(row.geometric_isomorphism for row in report.geometric_morphisms)
        assert tuple(row.semantic_adapter_supplied for row in report.geometric_morphisms) \
            == (True, False, False)
        assert report.instantiated_transfer_count == 10
        assert report.guarded_transfer_count == 2
        assert report.obstructed_transfer_count == 1
        assert report.total_new_failure_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert not report.universal_dependency_ontology_claimed
        assert not report.proof_cells_inferred_from_commuting_schedules
        assert not report.semantic_equivalence_inferred_from_geometry
        assert len(report.promoted_claims) == 7
        assert len(report.retained_nonclaims) == 11
        return True
    return _fails_closed(check)


def focused_attacks(report: Work178CrossLineageRouteTransferReport
                    ) -> tuple[bool, ...]:
    mutations = (
        replace(report, paper_reads=report.paper_reads[:-1]),
        replace(report, generic_atlas=replace(
            report.generic_atlas, adjacent_swap_square_failures=1)),
        replace(report, hdag=replace(report.hdag,
                                    cech_identified_with_route_dual=True)),
        replace(report, eml=replace(report.eml,
                                   branch_aware_complex_semantics_transferred=True)),
        replace(report, etp=replace(report.etp,
                                   work126_proof_comparison_cell_supplied=True)),
        replace(report, rank_skip=replace(
            report.rank_skip, semantic_readout_is_differential=True)),
        replace(report, factor=replace(
            report.factor, raw_factor_graph_supplies_schedule=True)),
        replace(report, geometric_morphisms=report.geometric_morphisms[:-1]),
        replace(report, transfers=report.transfers[:-1]),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, universal_dependency_ontology_claimed=True),
        replace(report, proof_cells_inferred_from_commuting_schedules=True),
        replace(report, semantic_equivalence_inferred_from_geometry=True),
        replace(report, total_new_failure_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work178_cross_lineage_route_transfer_report(
        of._seal(row),
    ) for row in mutations)


def self_check() -> Work178CrossLineageRouteTransferReport:
    report = build_work178_cross_lineage_route_transfer_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-178 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("new-checks", frozen.total_new_check_count)
    print("focused-attacks", len(focused_attacks(frozen)))
