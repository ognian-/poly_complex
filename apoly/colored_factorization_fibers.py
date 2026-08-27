"""Work 144 exact colored occurrence and factorization controls.

The release keeps six finite panels separate: a two-operation circuit
distributivity witness, a one-operation ETP AC graph, the selected Work-132
four-color sharing cube, a coupled color-lineage triangle, one Work-127
representation factorization, and an ordered quadratic relation over
``Z/3Z``.  Equal evaluation, shared endpoints, matching ranks, and common
vocabulary never create an unregistered semantic arrow or higher cell.

The generic colored engine retains original proposal colors after quotienting.
Consequently two colors that become parallel remain two one-cells, while their
joint family is rejected when its Boolean outcome table collapses.  This is
the precise distinction between the disjoint Work-132 product and the coupled
triangle control.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import combinations, permutations, product
from pathlib import Path
from typing import Callable, Iterable

from . import circuit as circuit
from . import dimensional_equational as de
from . import eml_safe_compiler as eml
from . import equational_micro_atlas as ea
from . import group_rank_factorization as w129
from . import integral_chain as ic
from . import occurrence_context_work132 as w132
from . import occurrence_fiber as occ
from . import occurrence_fiber_work138 as w138
from . import operation_fold as of
from . import operation_fold_work135 as w135
from . import proof_relevant_derivations as prd
from . import representation_atlas as w130


__all__ = [
    "WORK144_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "OccurrenceRankKind",
    "OccurrenceDegree", "RankedColorAxis", "ColoredFoldCell",
    "ColoredChainRecord", "InstrumentedCircuit", "CircuitDistributionSharingRecord",
    "ACTermVertex", "ACRewriteEdge", "ACBracketRecord", "Work132VertexAdapter",
    "DisjointColorProductRecord", "ForgetfulDegreeMap",
    "CoupledColorTriangleRecord", "RepresentationFactorizationRecord",
    "QuadraticRelationRow", "OrderedQuadraticCoverRecord", "EtpSemanticBoundary",
    "Work144ColoredFactorizationReport", "build_work144_colored_factorization_report",
    "verify_work144_colored_factorization_report", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
State = tuple[int, ...]

WORK144_IDENTIFIER = "Coh_poly/work144-colored-factorization-fibers/v1"
EXPECTED_REPORT_DIGEST = "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505"

# Direct changed-cone pins only.  No work log or broad historical tree is replayed.
SOURCE_PINS = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
    ("apoly/circuit.py", "51f3b3ece5a203490e29899f23092a4894748b9643b2048c32601925cd42b684"),
    ("apoly/dimensional_equational.py", "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/occurrence_context_work132.py", "4661c3a016bfd0a673f65b78719b9a2f81795554ab1c32fc0cdbcb3e789cf4a2"),
    ("apoly/occurrence_fiber_work138.py", "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    ("apoly/operation_fold_work135.py", "ff5e565b4a3999a0e4f4fe29adc89486df6b7fa5dfdea3341a0156d2d59a55e0"),
    ("apoly/equational_micro_atlas.py", "08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046"),
    ("apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("apoly/group_rank_factorization.py", "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8"),
    ("apoly/representation_atlas.py", "bc4a66d9403ad8084bb6833970baf309ef674ffaf9f4e67663cda9a4b3f4465f"),
    ("env-lean/EnvLean/ColoredFactorizationFibers.lean", "b3cd11573bde9c4c97acbc22a856470e580e8288fa37bf00142d3afded3d916e"),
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


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(type(path) is str and type(digest) is str and len(digest) == 64
                and _hash_path(path) == digest for path, digest in pins)
    )


def _sealed_tree(value: object) -> bool:
    if is_dataclass(value):
        if hasattr(value, "digest") and not of._seal_valid(value, type(value)):
            return False
        return all(
            field.name == "digest" or _sealed_tree(getattr(value, field.name))
            for field in fields(value)
        )
    if type(value) is tuple:
        return all(_sealed_tree(item) for item in value)
    return True


def _sparse(values: Iterable[int]) -> tuple[tuple[int, int], ...]:
    return tuple((index, int(value)) for index, value in enumerate(values) if value)


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(row[column] * vector[column] for column in range(len(vector)))
                 for row in matrix)


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(len(right)))
        for column in range(len(right[0]))
    ) for row in range(len(left)))


class OccurrenceRankKind(str, Enum):
    OCCURRENCE_FOLD = "occurrence-fold"


@dataclass(frozen=True, slots=True)
class OccurrenceDegree:
    kind: OccurrenceRankKind
    level: int
    digest: str


@dataclass(frozen=True, slots=True)
class RankedColorAxis:
    index: int
    identifier: str
    operation: of.Tag
    semantic_coordinate: tuple[str, ...]
    endpoint_positions: tuple[int, int]
    occurrence_refs: tuple[of.OccurrenceRef, of.OccurrenceRef]
    occurrence_degree: OccurrenceDegree
    source_rank: de.RankRef | None
    source_rank_absence_reason: str | None
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredFoldCell:
    identifier: str
    degree: int
    state: State
    pending_axis_indices: tuple[int, ...]
    corner_states: tuple[State, ...]
    boundary: tuple[tuple[str, int], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredChainRecord:
    identifier: str
    occurrence_count: int
    axes: tuple[RankedColorAxis, ...]
    states: tuple[State, ...]
    cells: tuple[tuple[ColoredFoldCell, ...], ...]
    candidate_family_count: int
    admitted_cell_count: int
    rejected_family_count: int
    chain_ranks: tuple[int, ...]
    boundary_nonzeros: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    boundary_smith_nonzero: tuple[tuple[int, ...], ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    chain_certificate: ic.IntegralChainCertificate
    digest: str


@dataclass(frozen=True, slots=True)
class InstrumentedCircuit:
    identifier: str
    nodes: tuple[tuple[str, object, tuple[int, ...]], ...]
    outputs: tuple[int, ...]
    reachable_node_count: int
    variable_occurrence_count: int
    operation_census: tuple[tuple[str, int], ...]
    fanout_census: tuple[tuple[int, int], ...]
    maximum_fanout: int
    operation_size: int
    multiplication_complexity: int
    depth: int
    exact_value: str
    unfolded_canonical_key: tuple[object, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CircuitDistributionSharingRecord:
    identifier: str
    factored: InstrumentedCircuit
    distributed_shared: InstrumentedCircuit
    distributed_fresh: InstrumentedCircuit
    explicit_copy: InstrumentedCircuit
    one_distributivity_step: bool
    all_values_equal: bool
    factored_presentation_distinct: bool
    shared_and_fresh_unfold_equal: bool
    shared_and_fresh_raw_graphs_distinct: bool
    pruned_before_copy_insertion: bool
    intended_zmod3_checks: int
    intended_zmod3_failures: int
    collapsed_one_operation_checks: int
    collapsed_one_operation_failures: int
    factorization_kind: str
    etp_semantic_interpretation_exists: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ACTermVertex:
    index: int
    term: ea.MagmaTerm
    leaf_word: tuple[str, ...]
    bracketing: str
    digest: str


@dataclass(frozen=True, slots=True)
class ACRewriteEdge:
    index: int
    law_identifier: str
    source_index: int
    target_index: int
    address: tuple[prd.Slot, ...]
    direction: prd.Direction
    digest: str


@dataclass(frozen=True, slots=True)
class ACBracketRecord:
    identifier: str
    vertices: tuple[ACTermVertex, ...]
    edges: tuple[ACRewriteEdge, ...]
    chain_certificate: ic.IntegralChainCertificate
    law_edge_census: tuple[tuple[str, int], ...]
    degree_census: tuple[tuple[int, int], ...]
    combined_component_sizes: tuple[int, ...]
    commutativity_component_sizes: tuple[int, ...]
    associativity_component_sizes: tuple[int, ...]
    diameter: int
    pair_distance_census: tuple[tuple[int, int], ...]
    c3_semantic_edge_checks: int
    c3_semantic_failures: int
    s3_commutativity_checks: int
    s3_commutativity_failures: int
    s3_associativity_checks: int
    s3_associativity_failures: int
    declared_comparison_cell_count: int
    rewrite_rank: de.RankRef
    work125_report_digest: str
    work126_report_digest: str
    work129_law_profile_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work132VertexAdapter:
    mask: int
    merged_coordinates: tuple[str, ...]
    state: State
    class_partition: tuple[tuple[str, ...], ...]
    quotient_class_count: int
    quotient_incidence_count: int
    rebuilt_fold_digest: str
    frozen_fold_digest: str
    source_projection_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DisjointColorProductRecord:
    identifier: str
    colored_complex: ColoredChainRecord
    axis_order: tuple[str, ...]
    source_occurrence_count: int
    source_incidence_count: int
    unpaired_occurrences: tuple[str, ...]
    vertices: tuple[Work132VertexAdapter, ...]
    class_count_census: tuple[tuple[int, int], ...]
    incidence_count_census: tuple[tuple[int, int], ...]
    all_subset_folds_valid: bool
    all_face_endpoints_match: bool
    all_execution_orders_commute: bool
    tensor_p2_rank_polynomial: tuple[int, ...]
    quotient_state_product_theorem_scope: str
    native_work135_cell_registry_claimed: bool
    work132_context_digest: str
    work138_report_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class ForgetfulDegreeMap:
    degree: int
    matrix: Matrix
    source_rank: int
    target_rank: int
    matrix_rank: int
    signed_basis_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoupledColorTriangleRecord:
    identifier: str
    colored_complex: ColoredChainRecord
    neutral_p3_digest: str
    neutral_chain_ranks: tuple[int, ...]
    forgetful_degrees: tuple[ForgetfulDegreeMap, ...]
    forgetful_chain_map_checked: bool
    triangle_subset_count: int
    triangle_outcome_count: int
    rejected_triangle_three_cell: bool
    rejected_parallel_pair_count: int
    top_combination: tuple[tuple[int, int], ...]
    colored_top_boundary: tuple[tuple[int, int], ...]
    forgotten_top_boundary: tuple[tuple[int, int], ...]
    colored_h1_generators_before_relation: tuple[tuple[tuple[int, int], ...], ...]
    colored_h1_relation: tuple[int, ...]
    color_forgetting_is_chain_equivalence: bool
    product_p2_cubed_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RepresentationFactorizationRecord:
    identifier: str
    operation: str
    compilation_digest: str
    expansion_digest: str
    source_digest: str
    guarded_digest: str
    direct_target_digest: str
    factorized_target_digest: str
    direct_equals_factorized_syntactically: bool
    layers: tuple[str, ...]
    dependency_trace: tuple[str, ...]
    cost: tuple[int, int, int, int]
    representation_rank: de.RankRef
    rank_skip_cost: None
    chain_cost: None
    geometric_cost: None
    factorization_kind: str
    target_to_target_compiler_exists: bool
    etp_semantic_interpretation_exists: bool
    work127_report_digest: str
    work130_report_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class QuadraticRelationRow:
    sum_coefficient: int
    product_coefficient: int
    discriminant: int
    ordered_roots: tuple[tuple[int, int], ...]
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class OrderedQuadraticCoverRecord:
    identifier: str
    modulus: int
    rows: tuple[QuadraticRelationRow, ...]
    base_count: int
    ordered_root_count: int
    image_count: int
    fiber_size_census: tuple[tuple[int, int], ...]
    discriminant_census: tuple[tuple[int, int], ...]
    diagonal_fiber_count: int
    simple_split_base_count: int
    nonsplit_base_count: int
    free_swap_orbits: tuple[tuple[tuple[int, int], ...], ...]
    swap_fixed_point_count: int
    factor_identity_checks: int
    factor_identity_failures: int
    incidence_degree_census: tuple[tuple[int, int], ...]
    incidence_chain: ic.IntegralChainCertificate
    factorization_kind: str
    relation_valued: bool
    selected_root_function_exists: bool
    etp_semantic_interpretation_exists: bool
    scheme_cover_claimed: bool
    etale_claimed: bool
    braid_monodromy_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EtpSemanticBoundary:
    panel: str
    interpretation_exists: bool
    etp_operation_count: int
    required_operation_count: int
    evidence: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work144ColoredFactorizationReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    distributivity: CircuitDistributionSharingRecord
    ac_bracketing: ACBracketRecord
    disjoint_product: DisjointColorProductRecord
    coupled_triangle: CoupledColorTriangleRecord
    representation_factorization: RepresentationFactorizationRecord
    quadratic_cover: OrderedQuadraticCoverRecord
    etp_boundaries: tuple[EtpSemanticBoundary, ...]
    retained_nonclaims: tuple[str, ...]
    all_arity_colored_theorem_claimed: bool
    global_factorization_ontology_claimed: bool
    digest: str


def _occurrence_degree() -> OccurrenceDegree:
    return of._seal(OccurrenceDegree(OccurrenceRankKind.OCCURRENCE_FOLD, 1, ""))


def _execute_axes(state: State, axes: tuple[RankedColorAxis, ...],
                  selected: Iterable[int]) -> State:
    parent = {index: index for index in range(len(state))}

    def root(index: int) -> int:
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    by_label: dict[int, int] = {}
    for position, label in enumerate(state):
        if label in by_label:
            left, right = root(position), root(by_label[label])
            if left != right:
                parent[max(left, right)] = min(left, right)
        else:
            by_label[label] = position
    for axis_index in selected:
        left, right = axes[axis_index].endpoint_positions
        left_root, right_root = root(left), root(right)
        if left_root != right_root:
            parent[max(left_root, right_root)] = min(left_root, right_root)
    return occ.normalize_state(root(index) for index in range(len(state)))


def _outcome_states(state: State, axes: tuple[RankedColorAxis, ...],
                    pending: tuple[int, ...]) -> tuple[State, ...]:
    return tuple(
        _execute_axes(state, axes, subset)
        for size in range(len(pending) + 1)
        for subset in combinations(pending, size)
    )


def _reachable_colored_states(occurrence_count: int,
                              axes: tuple[RankedColorAxis, ...]) -> tuple[State, ...]:
    initial = tuple(range(occurrence_count))
    seen = {initial}
    queue: deque[State] = deque((initial,))
    while queue:
        state = queue.popleft()
        for axis in axes:
            target = _execute_axes(state, axes, (axis.index,))
            if target != state and target not in seen:
                seen.add(target)
                queue.append(target)
    return tuple(sorted(seen))


def _cell_id(identifier: str, state: State, pending: tuple[int, ...]) -> str:
    state_word = "-".join(map(str, state))
    pending_word = "-".join(map(str, pending)) if pending else "vertex"
    return f"{identifier}/cell/{len(pending)}/{state_word}/{pending_word}"


def _colored_complex(identifier: str, occurrence_count: int,
                     axes: tuple[RankedColorAxis, ...]) -> ColoredChainRecord:
    if tuple(axis.index for axis in axes) != tuple(range(len(axes))):
        raise ValueError("colored axes require a dense canonical order")
    states = _reachable_colored_states(occurrence_count, axes)
    by_degree: list[list[tuple[State, tuple[int, ...], tuple[State, ...]]]] = [
        [] for _ in range(len(axes) + 1)
    ]
    candidate_count = 0
    for state in states:
        available = tuple(
            axis.index for axis in axes
            if state[axis.endpoint_positions[0]] != state[axis.endpoint_positions[1]]
        )
        for degree in range(len(available) + 1):
            for pending in combinations(available, degree):
                candidate_count += 1
                outcomes = _outcome_states(state, axes, pending)
                if len(set(outcomes)) == 2 ** degree:
                    by_degree[degree].append((state, pending, outcomes))
    while by_degree and not by_degree[-1]:
        by_degree.pop()
    raw = tuple(tuple(sorted(rows, key=lambda row: (row[0], row[1])))
                for rows in by_degree)
    raw_index = tuple({(state, pending): index for index, (state, pending, _outcomes)
                       in enumerate(rows)} for rows in raw)
    cells: list[tuple[ColoredFoldCell, ...]] = []
    boundaries: list[Matrix] = []
    for degree, rows in enumerate(raw):
        sealed_rows = []
        for state, pending, outcomes in rows:
            boundary_terms: list[tuple[str, int]] = []
            if degree:
                for position, axis_index in enumerate(pending):
                    remaining = pending[:position] + pending[position + 1:]
                    executed = _execute_axes(state, axes, (axis_index,))
                    sign = -1 if position % 2 else 1
                    boundary_terms.extend((
                        (_cell_id(identifier, executed, remaining), sign),
                        (_cell_id(identifier, state, remaining), -sign),
                    ))
            sealed_rows.append(of._seal(ColoredFoldCell(
                _cell_id(identifier, state, pending), degree, state, pending,
                outcomes, tuple(boundary_terms), "",
            )))
        cells.append(tuple(sealed_rows))
        if degree:
            lower = raw_index[degree - 1]
            matrix = [[0] * len(rows) for _ in raw[degree - 1]]
            for column, (state, pending, _outcomes) in enumerate(rows):
                for position, axis_index in enumerate(pending):
                    remaining = pending[:position] + pending[position + 1:]
                    executed = _execute_axes(state, axes, (axis_index,))
                    sign = -1 if position % 2 else 1
                    matrix[lower[(executed, remaining)]][column] += sign
                    matrix[lower[(state, remaining)]][column] -= sign
            boundaries.append(tuple(tuple(row) for row in matrix))
    chain_ranks = tuple(map(len, cells))
    certificate = ic.build_integral_chain_certificate(
        f"{identifier}/integral-chain", chain_ranks, tuple(boundaries),
    )
    return of._seal(ColoredChainRecord(
        identifier, occurrence_count, axes, states, tuple(cells), candidate_count,
        sum(chain_ranks), candidate_count - sum(chain_ranks), chain_ranks,
        tuple(sum(value != 0 for row in boundary for value in row)
              for boundary in boundaries),
        certificate.boundary_ranks,
        tuple(row.smith_diagonal for row in certificate.homology[:-1]),
        tuple((row.free_rank, row.torsion) for row in certificate.homology),
        certificate, "",
    ))


# ---------------------------------------------------------------------------
# Panel I: distributivity changes the circuit presentation and may expose
# sharing, but it does not turn the one-operation ETP signature into a
# two-operation arithmetic signature.


def _instrumented_circuit(identifier: str,
                          value: circuit.Circuit) -> InstrumentedCircuit:
    reachable = tuple(sorted(value.reachable()))
    dense = {node_id: index for index, node_id in enumerate(reachable)}
    rows: list[tuple[str, object, tuple[int, ...]]] = []
    for node_id in reachable:
        node = value.nodes[node_id]
        if isinstance(node, circuit.Var):
            rows.append(("var", node.name, ()))
        elif isinstance(node, circuit.Const):
            rows.append(("const", node.value, ()))
        else:
            rows.append((node.op, None, tuple(dense[arg] for arg in node.args)))
    readers = Counter(
        argument
        for node_id in reachable
        if isinstance(value.nodes[node_id], circuit.Op)
        for argument in value.nodes[node_id].args
        if argument in dense
    )
    fanouts = tuple(sorted(Counter(readers.get(node_id, 0)
                                   for node_id in reachable).items()))
    metrics = circuit.size_report(value)
    operation_census = tuple(sorted(Counter(
        value.nodes[node_id].op for node_id in reachable
        if value.nodes[node_id].op not in ("var", "const")
    ).items()))
    return of._seal(InstrumentedCircuit(
        identifier, tuple(rows), tuple(dense[node_id] for node_id in value.outputs),
        len(reachable), metrics["n_var"], operation_census, fanouts,
        max(readers.values(), default=0), metrics["size"],
        metrics["mult_complexity"], metrics["depth"],
        str(circuit.eval_circuit(value)), circuit.canon_key(value), "",
    ))


def _zmod3_distributivity_census(collapsed: bool) -> tuple[int, int]:
    checks = failures = 0
    for x, y, z in product(range(3), repeat=3):
        if collapsed:
            left = (x + (y + z)) % 3
            right = ((x + y) + (x + z)) % 3
        else:
            left = (x * (y + z)) % 3
            right = ((x * y) + (x * z)) % 3
        checks += 1
        failures += int(left != right)
    return checks, failures


def _build_distributivity_panel() -> CircuitDistributionSharingRecord:
    x, y, z = (circuit.var(name) for name in ("x", "y", "z"))
    factored_raw = circuit.mul(x, circuit.add(y, z)).prune()
    shared_raw = circuit.expand_once(factored_raw)
    if shared_raw is None:
        raise AssertionError("selected circuit has no distributivity redex")
    shared_raw = shared_raw.prune()
    fresh_raw = circuit.add(
        circuit.mul(circuit.var("x"), circuit.var("y")),
        circuit.mul(circuit.var("x"), circuit.var("z")),
    ).prune()
    explicit_raw = circuit.explicit_copies(shared_raw).prune()
    factored = _instrumented_circuit("work144/circuit/factored", factored_raw)
    shared = _instrumented_circuit("work144/circuit/distributed-shared", shared_raw)
    fresh = _instrumented_circuit("work144/circuit/distributed-fresh", fresh_raw)
    explicit = _instrumented_circuit("work144/circuit/explicit-copy", explicit_raw)
    intended_checks, intended_failures = _zmod3_distributivity_census(False)
    collapsed_checks, collapsed_failures = _zmod3_distributivity_census(True)
    return of._seal(CircuitDistributionSharingRecord(
        "work144/panel/circuit-distributivity-sharing",
        factored, shared, fresh, explicit,
        circuit.canon_key(shared_raw) != circuit.canon_key(factored_raw),
        len({row.exact_value for row in (factored, shared, fresh, explicit)}) == 1,
        circuit.canon_key(factored_raw) != circuit.canon_key(shared_raw),
        circuit.canon_key(shared_raw) == circuit.canon_key(fresh_raw),
        shared.nodes != fresh.nodes,
        set(shared_raw.reachable()) == set(shared_raw.nodes),
        intended_checks, intended_failures, collapsed_checks, collapsed_failures,
        "source-expression-to-target-expression/rewrite-factorization",
        False, "",
    ))


# ---------------------------------------------------------------------------
# Panel II: the complete 12-vertex, 18-edge contextual AC graph on three
# distinct letters.  Its integral incidence complex is a graph, not a
# declaration of comparison two-cells.


def _term_key(term: ea.MagmaTerm) -> str:
    if term.variable is not None:
        return term.variable
    return f"({_term_key(term.children[0])}*{_term_key(term.children[1])})"


def _leaf_word(term: ea.MagmaTerm) -> tuple[str, ...]:
    if term.variable is not None:
        return (term.variable,)
    return _leaf_word(term.children[0]) + _leaf_word(term.children[1])


def _bracketing(term: ea.MagmaTerm) -> str:
    left, right = term.children
    return "left" if left.variable is None else "right"


def _contextual_ac_rewrites(
    term: ea.MagmaTerm, address: tuple[prd.Slot, ...] = (),
) -> tuple[tuple[str, tuple[prd.Slot, ...], prd.Direction, ea.MagmaTerm], ...]:
    if term.variable is not None:
        return ()
    left, right = term.children
    rows: list[tuple[str, tuple[prd.Slot, ...], prd.Direction, ea.MagmaTerm]] = [
        ("E43", address, prd.Direction.FORWARD,
         ea.MagmaTerm.mul(right, left))
    ]
    if left.variable is None:
        first, second = left.children
        rows.append((
            "E4512", address, prd.Direction.BACKWARD,
            ea.MagmaTerm.mul(first, ea.MagmaTerm.mul(second, right)),
        ))
    if right.variable is None:
        second, third = right.children
        rows.append((
            "E4512", address, prd.Direction.FORWARD,
            ea.MagmaTerm.mul(ea.MagmaTerm.mul(left, second), third),
        ))
    rows.extend(
        (law, child_address, direction, ea.MagmaTerm.mul(target, right))
        for law, child_address, direction, target
        in _contextual_ac_rewrites(left, address + (prd.Slot.LEFT,))
    )
    rows.extend(
        (law, child_address, direction, ea.MagmaTerm.mul(left, target))
        for law, child_address, direction, target
        in _contextual_ac_rewrites(right, address + (prd.Slot.RIGHT,))
    )
    return tuple(rows)


def _graph_statistics(
    vertex_count: int, edges: Iterable[tuple[int, int]],
) -> tuple[tuple[int, ...], int, tuple[tuple[int, int], ...]]:
    adjacency = [set() for _ in range(vertex_count)]
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen: set[int] = set()
    components: list[int] = []
    distance_census: Counter[int] = Counter()
    diameter = 0
    for start in range(vertex_count):
        if start not in seen:
            component = set((start,))
            queue = deque((start,))
            while queue:
                current = queue.popleft()
                for target in adjacency[current]:
                    if target not in component:
                        component.add(target)
                        queue.append(target)
            seen.update(component)
            components.append(len(component))
        distances = {start: 0}
        queue = deque((start,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in distances:
                    distances[target] = distances[current] + 1
                    queue.append(target)
        for target in range(start + 1, vertex_count):
            if target in distances:
                distance_census[distances[target]] += 1
                diameter = max(diameter, distances[target])
    return tuple(sorted(components)), diameter, tuple(sorted(distance_census.items()))


def _eval_magma(term: ea.MagmaTerm, assignment: dict[str, object],
                operation: Callable[[object, object], object]) -> object:
    if term.variable is not None:
        return assignment[term.variable]
    return operation(
        _eval_magma(term.children[0], assignment, operation),
        _eval_magma(term.children[1], assignment, operation),
    )


def _build_ac_panel() -> ACBracketRecord:
    raw_terms: list[ea.MagmaTerm] = []
    for ordering in permutations(("x", "y", "z")):
        first, second, third = (ea.MagmaTerm.var(name) for name in ordering)
        raw_terms.extend((
            ea.MagmaTerm.mul(ea.MagmaTerm.mul(first, second), third),
            ea.MagmaTerm.mul(first, ea.MagmaTerm.mul(second, third)),
        ))
    terms = tuple(sorted(raw_terms, key=_term_key))
    term_indices = {_term_key(term): index for index, term in enumerate(terms)}
    vertices = tuple(of._seal(ACTermVertex(
        index, term, _leaf_word(term), _bracketing(term), "",
    )) for index, term in enumerate(terms))
    raw_edges: dict[
        tuple[str, int, int],
        tuple[int, int, tuple[prd.Slot, ...], prd.Direction],
    ] = {}
    for source, term in enumerate(terms):
        for law, address, direction, target_term in _contextual_ac_rewrites(term):
            target = term_indices[_term_key(target_term)]
            key = (law, min(source, target), max(source, target))
            raw_edges.setdefault(key, (source, target, address, direction))
    ordered_raw_edges = tuple(raw_edges[key] for key in sorted(raw_edges))
    ordered_keys = tuple(sorted(raw_edges))
    edges = tuple(of._seal(ACRewriteEdge(
        index, ordered_keys[index][0], source, target, address, direction, "",
    )) for index, (source, target, address, direction) in enumerate(ordered_raw_edges))
    boundary = tuple(tuple(
        (-1 if row == edge.source_index else 0)
        + (1 if row == edge.target_index else 0)
        for edge in edges
    ) for row in range(len(vertices)))
    chain = ic.build_integral_chain_certificate(
        "work144/ac-graph/integral-chain", (len(vertices), len(edges)), (boundary,),
    )
    combined_components, diameter, distances = _graph_statistics(
        len(vertices), ((edge.source_index, edge.target_index) for edge in edges),
    )
    comm_components, _unused, _unused_census = _graph_statistics(
        len(vertices), ((edge.source_index, edge.target_index) for edge in edges
                        if edge.law_identifier == "E43"),
    )
    assoc_components, _unused, _unused_census = _graph_statistics(
        len(vertices), ((edge.source_index, edge.target_index) for edge in edges
                        if edge.law_identifier == "E4512"),
    )
    c3_checks = c3_failures = 0
    for edge in edges:
        for values in product(range(3), repeat=3):
            assignment = dict(zip(("x", "y", "z"), values, strict=True))
            source_value = _eval_magma(terms[edge.source_index], assignment,
                                       lambda a, b: (int(a) + int(b)) % 3)
            target_value = _eval_magma(terms[edge.target_index], assignment,
                                       lambda a, b: (int(a) + int(b)) % 3)
            c3_checks += 1
            c3_failures += int(source_value != target_value)
    profile = w129.build_law_profile_certificate()
    s3_valuations = dict(profile.s3_group_multiplication.valuation_counts)
    s3_failures = dict(profile.s3_group_multiplication.failure_counts)
    return of._seal(ACBracketRecord(
        "work144/panel/ac-three-letter-bracketings", vertices, edges, chain,
        tuple(sorted(Counter(edge.law_identifier for edge in edges).items())),
        tuple(sorted(Counter(
            degree for vertex in range(len(vertices))
            for degree in (sum(vertex in (edge.source_index, edge.target_index)
                              for edge in edges),)
        ).items())),
        combined_components, comm_components, assoc_components, diameter, distances,
        c3_checks, c3_failures,
        s3_valuations["E43"], s3_failures["E43"],
        s3_valuations["E4512"], s3_failures["E4512"],
        0, de.RankRef(de.RankKind.REWRITE, 1), ea.EXPECTED_REPORT_DIGEST,
        prd.EXPECTED_REPORT_DIGEST, profile.digest, "",
    ))


# ---------------------------------------------------------------------------
# Panel III: the four Work-132 merge colors are disjoint as source-occurrence
# pairs.  The resulting colored state cube is certified here without importing
# any semantic P4 or native Work-135 operation-cell claim.


def _class_partition(fold: of.OperationFold) -> tuple[tuple[str, ...], ...]:
    return tuple(sorted(
        tuple(sorted(member.local_id for member in row.members))
        for row in fold.classes
    ))


def _source_projection_checked(fold: of.OperationFold,
                               history: of.OperationHistory) -> bool:
    occurrence_refs = tuple(row.ref for row in history.occurrences)
    incidence_refs = tuple(row.ref for row in history.incidences)
    lifted = tuple(member for row in fold.incidences for member in row.source_members)
    image_sources = tuple(source for source, _target
                          in fold.quotient.incidence_images)
    return (
        of.operation_fold_valid(fold)
        and fold.histories == (history,)
        and fold.unfold.occurrence_refs == occurrence_refs
        and fold.unfold.incidence_refs == incidence_refs
        and len(lifted) == len(incidence_refs)
        and set(lifted) == set(incidence_refs)
        and len(image_sources) == len(incidence_refs)
        and set(image_sources) == set(incidence_refs)
        and all(row.source_members for row in fold.incidences)
    )


def _work132_decisions(base: of.OperationFold) -> dict[str, of.MergeDecision]:
    result: dict[str, of.MergeDecision] = {}
    for name, left, right in w132.PAIR_SPECS:
        matches = tuple(
            decision for decision in base.merge_decisions
            if {member.local_id for member in decision.proposed_members}
            == {left, right}
        )
        if len(matches) != 1:
            raise AssertionError(f"missing frozen Work-132 decision {name}")
        result[name] = matches[0]
    return result


def _work132_class_members(
    history: of.OperationHistory, selected: frozenset[str],
) -> tuple[tuple[str, tuple[of.OccurrenceRef, ...]], ...]:
    pair_by_left = {
        left: (name, right) for name, left, right in w132.PAIR_SPECS
        if name in selected
    }
    skipped = {
        right for name, _left, right in w132.PAIR_SPECS if name in selected
    }
    rows: list[tuple[str, tuple[of.OccurrenceRef, ...]]] = []
    for occurrence in history.occurrences:
        local_id = occurrence.ref.local_id
        if local_id in skipped:
            continue
        if local_id in pair_by_left:
            name, right = pair_by_left[local_id]
            rows.append((
                f"context/{name}",
                (occurrence.ref, of.OccurrenceRef(history.identifier, right)),
            ))
        else:
            rows.append((f"context/{local_id}", (occurrence.ref,)))
    return tuple(rows)


def _rebuild_work132_fold(base: of.OperationFold,
                          selected: frozenset[str], mask: int) -> of.OperationFold:
    decisions = _work132_decisions(base)
    return of.build_operation_fold(
        f"work138/work132-colored-state/{mask:02x}", base.schema_version,
        w132.CONTEXT_PRESENTATION, base.histories, base.stored_key_spec,
        base.candidate_key_spec, base.stored_assignments,
        base.candidate_assignments,
        tuple(decisions[name] for name, _left, _right in w132.PAIR_SPECS
              if name in selected),
        _work132_class_members(base.histories[0], selected),
        base.quotient.merge_policy_id,
    )


def _work132_axes(history: of.OperationHistory) -> tuple[RankedColorAxis, ...]:
    occurrence_by_local = {row.ref.local_id: row for row in history.occurrences}
    position_by_local = {
        row.ref.local_id: index for index, row in enumerate(history.occurrences)
    }
    rows = []
    for index, (name, left, right) in enumerate(w132.PAIR_SPECS):
        left_occurrence = occurrence_by_local[left]
        rows.append(of._seal(RankedColorAxis(
            index, f"work144/work132-color/{name}", left_occurrence.operation,
            tuple(map(str, left_occurrence.local_state)),
            (position_by_local[left], position_by_local[right]),
            (left_occurrence.ref, occurrence_by_local[right].ref),
            _occurrence_degree(), None,
            "occurrence-fold degree is distinct from dimensional RankRef", "",
        )))
    return tuple(rows)


def _all_colored_orders_commute(complex_: ColoredChainRecord) -> bool:
    state_set = set(complex_.states)
    for degree_cells in complex_.cells:
        for cell in degree_cells:
            direct = _execute_axes(
                cell.state, complex_.axes, cell.pending_axis_indices,
            )
            for ordering in permutations(cell.pending_axis_indices):
                current = cell.state
                for axis_index in ordering:
                    current = _execute_axes(current, complex_.axes, (axis_index,))
                    if current not in state_set:
                        return False
                if current != direct:
                    return False
    return True


def _build_disjoint_product_panel() -> DisjointColorProductRecord:
    fixture = w135.build_work132_fixture()
    base = fixture.certificate.fold
    if len(base.histories) != 1:
        raise AssertionError("frozen Work-132 fixture changed history arity")
    history = base.histories[0]
    axes = _work132_axes(history)
    complex_ = _colored_complex(
        "work144/work132-disjoint-four-color-cube", len(history.occurrences), axes,
    )
    frozen_report = w132.build_work132_occurrence_context_report()
    frozen_by_mask = {row.mask: row for row in frozen_report.colored_candidate.states}
    initial = tuple(range(len(history.occurrences)))
    vertices: list[Work132VertexAdapter] = []
    for mask in range(16):
        selected = frozenset(
            name for index, (name, _left, _right) in enumerate(w132.PAIR_SPECS)
            if mask & (1 << index)
        )
        fold = _rebuild_work132_fold(base, selected, mask)
        frozen = frozen_by_mask[mask]
        vertices.append(of._seal(Work132VertexAdapter(
            mask,
            tuple(name for name, _left, _right in w132.PAIR_SPECS
                  if name in selected),
            _execute_axes(initial, axes, tuple(
                index for index in range(len(axes)) if mask & (1 << index)
            )),
            _class_partition(fold), len(fold.classes), len(fold.incidences),
            fold.digest, frozen.fold_digest,
            _source_projection_checked(fold, history), "",
        )))
    vertex_rows = tuple(vertices)
    vertex_states = {row.state for row in vertex_rows}
    endpoints_match = (
        vertex_states == set(complex_.states)
        and all(
            all(boundary_id in {
                lower.identifier for lower in complex_.cells[cell.degree - 1]
            } for boundary_id, _coefficient in cell.boundary)
            for degree_cells in complex_.cells[1:] for cell in degree_cells
        )
    )
    return of._seal(DisjointColorProductRecord(
        "work144/panel/work132-disjoint-four-color-product", complex_,
        tuple(name for name, _left, _right in w132.PAIR_SPECS),
        len(history.occurrences), len(history.incidences), ("mul-root",),
        vertex_rows,
        tuple(sorted(Counter(row.quotient_class_count for row in vertex_rows).items())),
        tuple(sorted(Counter(row.quotient_incidence_count
                             for row in vertex_rows).items())),
        all(
            row.source_projection_checked
            and row.rebuilt_fold_digest == row.frozen_fold_digest
            for row in vertex_rows
        ),
        endpoints_match, _all_colored_orders_commute(complex_),
        (16, 32, 24, 8, 1),
        "bounded statewise product of four disjoint colored occurrence pairs",
        False, frozen_report.digest, w138.EXPECTED_REPORT_DIGEST, "",
    ))


# ---------------------------------------------------------------------------
# Panel IV: three colors on the three edges of a triangle.  Pairwise colored
# squares exist, but the three-color family and the three terminal parallel
# pairs collapse Boolean outcomes.  Forgetting colors is an explicit chain
# map to neutral P3, not a chain equivalence.


def _coupled_triangle_axes() -> tuple[RankedColorAxis, ...]:
    operation = of.Tag("work144", "coupled-occurrence-identification", 1)
    endpoints = ((0, 1), (0, 2), (1, 2))
    names = ("12", "13", "23")
    return tuple(of._seal(RankedColorAxis(
        index, f"work144/coupled-color/{names[index]}", operation,
        ("coupled-lineage", names[index]), endpoints[index],
        tuple(of.OccurrenceRef("work144/coupled-triangle", str(position + 1))
              for position in endpoints[index]),  # type: ignore[arg-type]
        _occurrence_degree(), None,
        "occurrence-fold degree is distinct from dimensional RankRef", "",
    )) for index in range(3))


def _permutation_sign(sequence: tuple[tuple[int, int], ...],
                      canonical: tuple[tuple[int, int], ...]) -> int:
    positions = {value: index for index, value in enumerate(canonical)}
    if len(positions) != len(sequence) or set(sequence) != set(canonical):
        raise ValueError("basis image is not an oriented proposal permutation")
    word = tuple(positions[value] for value in sequence)
    inversions = sum(word[left] > word[right]
                     for left in range(len(word))
                     for right in range(left + 1, len(word)))
    return -1 if inversions % 2 else 1


def _exact_matrix_rank(value: Matrix) -> int:
    from sage.all import ZZ, matrix

    if not value or not value[0]:
        return 0
    return int(matrix(ZZ, value).rank())


def _forgetful_degrees(
    colored: ColoredChainRecord, neutral: occ.OccurrenceFoldComplex,
) -> tuple[ForgetfulDegreeMap, ...]:
    rows = []
    for degree, source_cells in enumerate(colored.cells):
        target_cells = neutral.cells[degree]
        target_index = {
            (cell.state, cell.proposals): index
            for index, cell in enumerate(target_cells)
        }
        entries = [[0] * len(source_cells) for _ in target_cells]
        for column, cell in enumerate(source_cells):
            proposal_sequence = tuple(
                tuple(sorted((
                    cell.state[colored.axes[axis_index].endpoint_positions[0]],
                    cell.state[colored.axes[axis_index].endpoint_positions[1]],
                )))
                for axis_index in cell.pending_axis_indices
            )
            canonical = tuple(sorted(proposal_sequence))
            sign = _permutation_sign(proposal_sequence, canonical)
            entries[target_index[(cell.state, canonical)]][column] = sign
        value = tuple(tuple(row) for row in entries)
        rows.append(of._seal(ForgetfulDegreeMap(
            degree, value, len(source_cells), len(target_cells),
            _exact_matrix_rank(value),
            all(sum(entry != 0 for entry in (
                value[row][column] for row in range(len(value))
            )) == 1 for column in range(len(source_cells))), "",
        )))
    return tuple(rows)


def _forgetful_chain_map_checked(
    colored: ColoredChainRecord, neutral: occ.OccurrenceFoldComplex,
    degrees: tuple[ForgetfulDegreeMap, ...],
) -> bool:
    return all(
        _matmul(neutral.boundaries[degree - 1], degrees[degree].matrix)
        == _matmul(degrees[degree - 1].matrix,
                   colored.chain_certificate.boundaries[degree - 1])
        for degree in range(1, len(degrees))
    )


def _basis_vector(rank: int, positive: int, negative: int) -> tuple[int, ...]:
    return tuple(1 if index == positive else -1 if index == negative else 0
                 for index in range(rank))


def _build_coupled_triangle_panel() -> CoupledColorTriangleRecord:
    axes = _coupled_triangle_axes()
    colored = _colored_complex(
        "work144/coupled-color-lineage-triangle", 3, axes,
    )
    neutral = occ.occurrence_fold_complex(3)
    degrees = _forgetful_degrees(colored, neutral)
    degree_two = colored.cells[2]
    selected_top_indices = tuple(
        index for index, cell in enumerate(degree_two)
        if cell.state == (0, 1, 2)
    )
    if len(selected_top_indices) != 3:
        raise AssertionError("coupled triangle lost a pairwise colored square")
    top_coefficients = (1, -1, 1)
    top_vector = tuple(
        sum(coefficient for index, coefficient
            in zip(selected_top_indices, top_coefficients, strict=True)
            if index == position)
        for position in range(len(degree_two))
    )
    colored_boundary = _matvec(
        colored.chain_certificate.boundaries[1], top_vector,
    )
    forgotten_boundary = _matvec(degrees[1].matrix, colored_boundary)
    degree_one_index = {
        (cell.state, cell.pending_axis_indices): index
        for index, cell in enumerate(colored.cells[1])
    }
    parallel_specs = (
        ((0, 0, 1), 1, 2),
        ((0, 1, 0), 0, 2),
        ((0, 1, 1), 0, 1),
    )
    generators = tuple(_basis_vector(
        len(colored.cells[1]),
        degree_one_index[(state, (positive_axis,))],
        degree_one_index[(state, (negative_axis,))],
    ) for state, positive_axis, negative_axis in parallel_specs)
    relation = (1, -1, 1)
    relation_vector = tuple(sum(
        coefficient * generator[index]
        for coefficient, generator in zip(relation, generators, strict=True)
    ) for index in range(len(colored.cells[1])))
    if relation_vector not in (
        colored_boundary, tuple(-value for value in colored_boundary),
    ):
        raise AssertionError("colored triangle relation orientation drift")
    return of._seal(CoupledColorTriangleRecord(
        "work144/panel/coupled-color-lineage-triangle", colored,
        neutral.digest, neutral.chain_ranks, degrees,
        _forgetful_chain_map_checked(colored, neutral, degrees),
        8, 5, True, 3,
        tuple((index, coefficient) for index, coefficient
              in zip(selected_top_indices, top_coefficients, strict=True)),
        _sparse(colored_boundary), _sparse(forgotten_boundary),
        tuple(_sparse(generator) for generator in generators), relation,
        False, False, "",
    ))


# ---------------------------------------------------------------------------
# Panel V: one frozen Work-127 source-to-target representation factorization.
# The compiler has an R0 -> R1 -> R2 cospan; equal R2 syntax does not invent a
# target-to-target compiler or any chain/geometric cost.


def _build_representation_panel() -> RepresentationFactorizationRecord:
    source = next(
        term for term in eml.build_selected_source_panel()
        if term.kind is eml.SourceKind.MUL
    )
    compilation = eml.compile_with_certificate(source)
    expansion = compilation.expansion
    cost = compilation.cost
    return of._seal(RepresentationFactorizationRecord(
        "work144/panel/frozen-work127-mul-representation-factorization",
        compilation.operation.value, compilation.digest, expansion.digest,
        expansion.r0_source_digest, expansion.r1_guarded_digest,
        expansion.direct_r2_digest, expansion.factorized_r2_digest,
        expansion.direct_equals_factorized_syntactically,
        (expansion.source_layer.value, expansion.guarded_layer.value,
         expansion.target_layer.value),
        tuple(kind.value for kind in expansion.dependency_trace),
        (cost.eml_gates, cost.rpn_tokens, cost.tree_depth,
         cost.hash_consed_eml_roots),
        compilation.representation_rank,
        compilation.rank_skip_cost, compilation.chain_cost,
        compilation.geometric_cost,
        "source-representation-to-target-representation/compiler-factorization",
        False, False, eml.EXPECTED_REPORT_DIGEST, w130.EXPECTED_REPORT_DIGEST, "",
    ))


# ---------------------------------------------------------------------------
# Panel VI: ordered factorizations of monic quadratics over Z/3Z form a finite
# relation over coefficient space.  The incidence complex records that cover
# as a graph and deliberately makes no scheme, etale, or braid claim.


def _build_quadratic_cover_panel() -> OrderedQuadraticCoverRecord:
    rows: list[QuadraticRelationRow] = []
    for sum_coefficient, product_coefficient in product(range(3), repeat=2):
        roots = tuple(
            (left, right) for left, right in product(range(3), repeat=2)
            if (left + right) % 3 == sum_coefficient
            and (left * right) % 3 == product_coefficient
        )
        disposition = (
            "nonsplit" if not roots
            else "ramified-diagonal" if len(roots) == 1
            else "simple-split"
        )
        rows.append(of._seal(QuadraticRelationRow(
            sum_coefficient, product_coefficient,
            (sum_coefficient * sum_coefficient - 4 * product_coefficient) % 3,
            roots, disposition, "",
        )))
    row_tuple = tuple(rows)
    ordered_roots = tuple(product(range(3), repeat=2))
    base_index = {
        (row.sum_coefficient, row.product_coefficient): index
        for index, row in enumerate(row_tuple)
    }
    boundary = tuple(tuple(
        -1 if vertex == base_index[((left + right) % 3, (left * right) % 3)]
        else 1 if vertex == len(row_tuple) + edge
        else 0
        for edge, (left, right) in enumerate(ordered_roots)
    ) for vertex in range(len(row_tuple) + len(ordered_roots)))
    chain = ic.build_integral_chain_certificate(
        "work144/zmod3-ordered-quadratic-cover/integral-chain",
        (len(row_tuple) + len(ordered_roots), len(ordered_roots)), (boundary,),
    )
    identity_checks = identity_failures = 0
    for left, right in ordered_roots:
        sum_coefficient = (left + right) % 3
        product_coefficient = (left * right) % 3
        for value in range(3):
            lhs = ((value - left) * (value - right)) % 3
            rhs = (value * value - sum_coefficient * value
                   + product_coefficient) % 3
            identity_checks += 1
            identity_failures += int(lhs != rhs)
    free_orbits = tuple(
        ((left, right), (right, left))
        for left in range(3) for right in range(left + 1, 3)
    )
    fiber_sizes = tuple(len(row.ordered_roots) for row in row_tuple)
    incidence_degrees = fiber_sizes + (1,) * len(ordered_roots)
    return of._seal(OrderedQuadraticCoverRecord(
        "work144/panel/ordered-zmod3-quadratic-relation-cover", 3, row_tuple,
        len(row_tuple), len(ordered_roots), sum(bool(size) for size in fiber_sizes),
        tuple(sorted(Counter(fiber_sizes).items())),
        tuple(sorted(Counter(row.discriminant for row in row_tuple).items())),
        sum(size == 1 for size in fiber_sizes),
        sum(size == 2 for size in fiber_sizes),
        sum(size == 0 for size in fiber_sizes), free_orbits,
        sum(left == right for left, right in ordered_roots),
        identity_checks, identity_failures,
        tuple(sorted(Counter(incidence_degrees).items())), chain,
        "relation-valued/coefficient-space-to-ordered-factorizations",
        True, False, False, False, False, False, "",
    ))


def _build_etp_boundaries() -> tuple[EtpSemanticBoundary, ...]:
    rows = (
        (
            "circuit-distributivity-sharing", False, 1, 2,
            "E43/E4512 expose one magma operation; circuit distributivity "
            "requires separately typed add and mul operations.",
        ),
        (
            "ac-three-letter-bracketings", True, 1, 1,
            "E43 and E4512 are interpreted literally in the selected "
            "one-operation C3 and S3 magma panels.",
        ),
        (
            "work132-disjoint-four-color-product", False, 0, 1,
            "Occurrence quotient colors are structural fold coordinates, "
            "not an interpretation of the ETP magma operation.",
        ),
        (
            "coupled-color-lineage-triangle", False, 0, 1,
            "Colored lineage edges remember proposal identity and carry no "
            "declared ETP semantic operation.",
        ),
        (
            "frozen-work127-mul-representation-factorization", False, 0, 1,
            "The R0-R1-R2 compiler factorization is representation syntax, "
            "not an ETP magma interpretation.",
        ),
        (
            "ordered-zmod3-quadratic-relation-cover", False, 1, 2,
            "The coefficient/root relation uses both field addition and "
            "multiplication; no single ETP operation is selected for it.",
        ),
    )
    return tuple(of._seal(EtpSemanticBoundary(*row, "")) for row in rows)


@lru_cache(maxsize=1)
def _assemble() -> Work144ColoredFactorizationReport:
    return of._seal(Work144ColoredFactorizationReport(
        WORK144_IDENTIFIER, SOURCE_PINS, _build_distributivity_panel(),
        _build_ac_panel(), _build_disjoint_product_panel(),
        _build_coupled_triangle_panel(), _build_representation_panel(),
        _build_quadratic_cover_panel(), _build_etp_boundaries(),
        (
            "No distributivity law is promoted into the one-operation ETP signature.",
            "The 12-vertex AC graph declares no rewrite comparison two-cells.",
            "The Work132 state cube supplies neither a common semantic P4 coordinate nor native Work135 interchange cells.",
            "OccurrenceDegree is a colored fold grading and is never identified with dimensional RankRef.",
            "The coupled triangle color-forgetting map is not a chain equivalence and does not identify the source with (P2)^3.",
            "Equal direct and factorized R2 syntax supplies no target-to-target compiler.",
            "The quadratic relation supplies no global selected-root function, scheme cover, etaleness, or braid monodromy.",
            "No all-arity colored partition theorem or global factorization ontology is claimed.",
        ),
        False, False, "",
    ))


def build_work144_colored_factorization_report(
) -> Work144ColoredFactorizationReport:
    report = _assemble()
    if not verify_work144_colored_factorization_report(
        report, replay_sources=False,
    ):
        raise AssertionError("invalid Work144 colored-factorization report")
    return report


def _ac_edges_replay(record: ACBracketRecord) -> bool:
    terms = tuple(row.term for row in record.vertices)
    keys = {_term_key(term): index for index, term in enumerate(terms)}
    return all(any(
        law == edge.law_identifier
        and address == edge.address
        and direction is edge.direction
        and keys[_term_key(target)] == edge.target_index
        for law, address, direction, target
        in _contextual_ac_rewrites(terms[edge.source_index])
    ) for edge in record.edges)


def verify_work144_colored_factorization_report(
    report: object, *, replay_sources: bool = False,
) -> bool:
    def check() -> bool:
        if not (
            type(report) is Work144ColoredFactorizationReport
            and _sealed_tree(report) and report == _assemble()
            and report.identifier == WORK144_IDENTIFIER
            and report.source_pins == SOURCE_PINS
            and (not replay_sources or _pins_valid(report.source_pins))
            and (not EXPECTED_REPORT_DIGEST
                 or report.digest == EXPECTED_REPORT_DIGEST)
            and not report.all_arity_colored_theorem_claimed
            and not report.global_factorization_ontology_claimed
            and len(report.retained_nonclaims) == 8
            and len(report.etp_boundaries) == 6
            and tuple(row.panel for row in report.etp_boundaries) == (
                "circuit-distributivity-sharing",
                "ac-three-letter-bracketings",
                "work132-disjoint-four-color-product",
                "coupled-color-lineage-triangle",
                "frozen-work127-mul-representation-factorization",
                "ordered-zmod3-quadratic-relation-cover",
            )
            and tuple(row.interpretation_exists for row in report.etp_boundaries)
                == (False, True, False, False, False, False)
        ):
            return False

        distribution = report.distributivity
        if not (
            distribution.one_distributivity_step
            and distribution.all_values_equal
            and distribution.factored_presentation_distinct
            and distribution.shared_and_fresh_unfold_equal
            and distribution.shared_and_fresh_raw_graphs_distinct
            and distribution.pruned_before_copy_insertion
            and (distribution.intended_zmod3_checks,
                 distribution.intended_zmod3_failures) == (27, 0)
            and (distribution.collapsed_one_operation_checks,
                 distribution.collapsed_one_operation_failures) == (27, 18)
            and not distribution.etp_semantic_interpretation_exists
            and tuple(
                (row.reachable_node_count, row.variable_occurrence_count,
                 row.operation_census, row.maximum_fanout,
                 row.operation_size, row.multiplication_complexity, row.depth)
                for row in (
                    distribution.factored, distribution.distributed_shared,
                    distribution.distributed_fresh, distribution.explicit_copy,
                )
            ) == (
                (5, 3, (("add", 1), ("mul", 1)), 1, 2, 1, 2),
                (6, 3, (("add", 1), ("mul", 2)), 2, 3, 2, 2),
                (7, 4, (("add", 1), ("mul", 2)), 1, 3, 2, 2),
                (7, 3, (("add", 1), ("copy", 1), ("mul", 2)), 2, 4, 2, 3),
            )
        ):
            return False

        ac = report.ac_bracketing
        if not (
            len(ac.vertices) == 12 and len(ac.edges) == 18
            and len({_term_key(row.term) for row in ac.vertices}) == 12
            and ac.law_edge_census == (("E43", 12), ("E4512", 6))
            and ac.degree_census == ((3, 12),)
            and ac.combined_component_sizes == (12,)
            and ac.commutativity_component_sizes == (4, 4, 4)
            and ac.associativity_component_sizes == (2, 2, 2, 2, 2, 2)
            and ac.diameter == 3
            and ac.pair_distance_census == ((1, 18), (2, 30), (3, 18))
            and (ac.c3_semantic_edge_checks, ac.c3_semantic_failures) == (486, 0)
            and (ac.s3_commutativity_checks, ac.s3_commutativity_failures)
                == (36, 18)
            and (ac.s3_associativity_checks, ac.s3_associativity_failures)
                == (216, 0)
            and ac.declared_comparison_cell_count == 0
            and ac.rewrite_rank == de.RankRef(de.RankKind.REWRITE, 1)
            and ac.chain_certificate.chain_ranks == (12, 18)
            and ac.chain_certificate.boundary_ranks == (11,)
            and tuple((row.free_rank, row.torsion)
                      for row in ac.chain_certificate.homology)
                == ((1, ()), (7, ()))
            and ic.integral_chain_certificate_valid(ac.chain_certificate)
            and _ac_edges_replay(ac)
        ):
            return False

        disjoint = report.disjoint_product
        disjoint_complex = disjoint.colored_complex
        if not (
            disjoint.source_occurrence_count == 9
            and disjoint.source_incidence_count == 13
            and disjoint.unpaired_occurrences == ("mul-root",)
            and len(disjoint.vertices) == len(disjoint_complex.states) == 16
            and disjoint.class_count_census
                == ((5, 1), (6, 4), (7, 6), (8, 4), (9, 1))
            and disjoint.incidence_count_census
                == ((10, 1), (11, 2), (12, 5), (13, 8))
            and disjoint.all_subset_folds_valid
            and disjoint.all_face_endpoints_match
            and disjoint.all_execution_orders_commute
            and disjoint.tensor_p2_rank_polynomial == (16, 32, 24, 8, 1)
            and not disjoint.native_work135_cell_registry_claimed
            and disjoint.work138_report_digest == w138.EXPECTED_REPORT_DIGEST
            and disjoint_complex.candidate_family_count == 81
            and disjoint_complex.admitted_cell_count == 81
            and disjoint_complex.rejected_family_count == 0
            and disjoint_complex.chain_ranks == (16, 32, 24, 8, 1)
            and disjoint_complex.boundary_nonzeros == (64, 96, 48, 8)
            and disjoint_complex.boundary_ranks == (15, 17, 7, 1)
            and disjoint_complex.homology
                == ((1, ()), (0, ()), (0, ()), (0, ()), (0, ()))
            and all(
                axis.occurrence_degree.kind is OccurrenceRankKind.OCCURRENCE_FOLD
                and axis.occurrence_degree.level == 1
                and axis.source_rank is None
                and bool(axis.source_rank_absence_reason)
                for axis in disjoint_complex.axes
            )
            and ic.integral_chain_certificate_valid(
                disjoint_complex.chain_certificate
            )
        ):
            return False

        coupled = report.coupled_triangle
        coupled_complex = coupled.colored_complex
        if not (
            coupled_complex.candidate_family_count == 21
            and coupled_complex.admitted_cell_count == 17
            and coupled_complex.rejected_family_count == 4
            and coupled_complex.chain_ranks == (5, 9, 3)
            and coupled_complex.boundary_nonzeros == (18, 12)
            and coupled_complex.boundary_ranks == (4, 3)
            and coupled_complex.homology == ((1, ()), (2, ()), (0, ()))
            and coupled.neutral_chain_ranks == (5, 6, 3)
            and tuple((row.source_rank, row.target_rank, row.matrix_rank)
                      for row in coupled.forgetful_degrees)
                == ((5, 5, 5), (9, 6, 6), (3, 3, 3))
            and all(row.signed_basis_map for row in coupled.forgetful_degrees)
            and coupled.forgetful_chain_map_checked
            and (coupled.triangle_subset_count, coupled.triangle_outcome_count)
                == (8, 5)
            and coupled.rejected_triangle_three_cell
            and coupled.rejected_parallel_pair_count == 3
            and coupled.top_combination == ((0, 1), (1, -1), (2, 1))
            and coupled.colored_top_boundary
                == ((0, 1), (1, -1), (2, -1),
                    (3, 1), (4, 1), (5, -1))
            and coupled.forgotten_top_boundary == ()
            and coupled.colored_h1_relation == (1, -1, 1)
            and not coupled.color_forgetting_is_chain_equivalence
            and not coupled.product_p2_cubed_claimed
            and ic.integral_chain_certificate_valid(
                coupled_complex.chain_certificate
            )
        ):
            return False

        representation = report.representation_factorization
        if not (
            representation.operation == "mul"
            and representation.compilation_digest
                == "c4109c7638bd763c936633b366336bff72ba440bd5aa854d676b18bbe6754134"
            and representation.expansion_digest
                == "11d37a98ddabe645efd67ef8a86d7b0b2bf3b9a38cc105c52a42226714a9260a"
            and representation.direct_target_digest
                == representation.factorized_target_digest
                == "be1d284423ca1857693ecc237f6996647ad86493b3286b4da5fe99e05e528def"
            and representation.direct_equals_factorized_syntactically
            and representation.layers == ("R0-source", "R1-guarded", "R2-eml")
            and representation.cost == (361, 723, 31, 79)
            and representation.representation_rank
                == de.RankRef(de.RankKind.REPRESENTATION, 1)
            and representation.rank_skip_cost is None
            and representation.chain_cost is None
            and representation.geometric_cost is None
            and not representation.target_to_target_compiler_exists
            and not representation.etp_semantic_interpretation_exists
            and representation.work127_report_digest == eml.EXPECTED_REPORT_DIGEST
            and representation.work130_report_digest == w130.EXPECTED_REPORT_DIGEST
        ):
            return False

        quadratic = report.quadratic_cover
        return (
            quadratic.modulus == 3 and len(quadratic.rows) == 9
            and (quadratic.base_count, quadratic.ordered_root_count,
                 quadratic.image_count) == (9, 9, 6)
            and quadratic.fiber_size_census == ((0, 3), (1, 3), (2, 3))
            and quadratic.discriminant_census == ((0, 3), (1, 3), (2, 3))
            and (quadratic.diagonal_fiber_count,
                 quadratic.simple_split_base_count,
                 quadratic.nonsplit_base_count) == (3, 3, 3)
            and len(quadratic.free_swap_orbits) == 3
            and quadratic.swap_fixed_point_count == 3
            and (quadratic.factor_identity_checks,
                 quadratic.factor_identity_failures) == (27, 0)
            and quadratic.incidence_degree_census == ((0, 3), (1, 12), (2, 3))
            and quadratic.incidence_chain.chain_ranks == (18, 9)
            and quadratic.incidence_chain.boundary_ranks == (9,)
            and tuple((row.free_rank, row.torsion)
                      for row in quadratic.incidence_chain.homology)
                == ((9, ()), (0, ()))
            and ic.integral_chain_certificate_valid(quadratic.incidence_chain)
            and quadratic.relation_valued
            and not quadratic.selected_root_function_exists
            and not quadratic.etp_semantic_interpretation_exists
            and not quadratic.scheme_cover_claimed
            and not quadratic.etale_claimed
            and not quadratic.braid_monodromy_claimed
        )
    return _fails_closed(check)


def _attack_report(
    report: Work144ColoredFactorizationReport, field: str, value: object,
) -> Work144ColoredFactorizationReport:
    return of._seal(replace(report, **{field: value, "digest": ""}))


def focused_attacks(
    report: Work144ColoredFactorizationReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work144_colored_factorization_report()
    bad_distribution_etp = of._seal(replace(
        report.distributivity, etp_semantic_interpretation_exists=True, digest="",
    ))
    bad_distribution_collapse = of._seal(replace(
        report.distributivity, collapsed_one_operation_failures=0, digest="",
    ))
    bad_ac_cells = of._seal(replace(
        report.ac_bracketing, declared_comparison_cell_count=1, digest="",
    ))
    first_axis = report.disjoint_product.colored_complex.axes[0]
    bad_axis = of._seal(replace(
        first_axis, source_rank=de.RankRef(de.RankKind.REWRITE, 1),
        source_rank_absence_reason=None, digest="",
    ))
    bad_cube_complex = of._seal(replace(
        report.disjoint_product.colored_complex,
        axes=(bad_axis,) + report.disjoint_product.colored_complex.axes[1:],
        digest="",
    ))
    bad_cube_rank = of._seal(replace(
        report.disjoint_product, colored_complex=bad_cube_complex, digest="",
    ))
    bad_cube_native = of._seal(replace(
        report.disjoint_product, native_work135_cell_registry_claimed=True,
        digest="",
    ))
    bad_triangle_cell = of._seal(replace(
        report.coupled_triangle, rejected_triangle_three_cell=False, digest="",
    ))
    bad_triangle_equivalence = of._seal(replace(
        report.coupled_triangle, color_forgetting_is_chain_equivalence=True,
        digest="",
    ))
    bad_triangle_product = of._seal(replace(
        report.coupled_triangle, product_p2_cubed_claimed=True, digest="",
    ))
    bad_representation_arrow = of._seal(replace(
        report.representation_factorization,
        target_to_target_compiler_exists=True, digest="",
    ))
    bad_representation_cost = of._seal(replace(
        report.representation_factorization, chain_cost=361, digest="",
    ))
    bad_quadratic_selection = of._seal(replace(
        report.quadratic_cover, selected_root_function_exists=True, digest="",
    ))
    bad_quadratic_scheme = of._seal(replace(
        report.quadratic_cover, scheme_cover_claimed=True, etale_claimed=True,
        digest="",
    ))
    bad_etp = of._seal(replace(
        report.etp_boundaries[0], interpretation_exists=True, digest="",
    ))
    candidates = (
        ("identifier mutation", _attack_report(report, "identifier", "forged")),
        ("changed-cone pin removal", _attack_report(
            report, "source_pins", report.source_pins[:-1],
        )),
        ("circuit promoted to ETP semantics", _attack_report(
            report, "distributivity", bad_distribution_etp,
        )),
        ("collapsed operation accepts distributivity", _attack_report(
            report, "distributivity", bad_distribution_collapse,
        )),
        ("AC comparison cell invented", _attack_report(
            report, "ac_bracketing", bad_ac_cells,
        )),
        ("occurrence degree replaced by RankRef", _attack_report(
            report, "disjoint_product", bad_cube_rank,
        )),
        ("Work135 native cube registry invented", _attack_report(
            report, "disjoint_product", bad_cube_native,
        )),
        ("coupled triangle three-cell admitted", _attack_report(
            report, "coupled_triangle", bad_triangle_cell,
        )),
        ("color forgetting promoted to equivalence", _attack_report(
            report, "coupled_triangle", bad_triangle_equivalence,
        )),
        ("coupled triangle called P2 cubed", _attack_report(
            report, "coupled_triangle", bad_triangle_product,
        )),
        ("target-to-target compiler invented", _attack_report(
            report, "representation_factorization", bad_representation_arrow,
        )),
        ("representation cost promoted to chain cost", _attack_report(
            report, "representation_factorization", bad_representation_cost,
        )),
        ("global root selection invented", _attack_report(
            report, "quadratic_cover", bad_quadratic_selection,
        )),
        ("finite relation promoted to etale scheme", _attack_report(
            report, "quadratic_cover", bad_quadratic_scheme,
        )),
        ("ETP boundary erased", _attack_report(
            report, "etp_boundaries", (bad_etp,) + report.etp_boundaries[1:],
        )),
        ("all-arity theorem invented", _attack_report(
            report, "all_arity_colored_theorem_claimed", True,
        )),
        ("global ontology invented", _attack_report(
            report, "global_factorization_ontology_claimed", True,
        )),
        ("nonclaims erased", _attack_report(report, "retained_nonclaims", ())),
    )
    return tuple((label, not verify_work144_colored_factorization_report(
        candidate, replay_sources=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work144ColoredFactorizationReport:
    report = build_work144_colored_factorization_report()
    if not verify_work144_colored_factorization_report(
        report, replay_sources=replay_sources,
    ):
        raise AssertionError("Work144 colored-factorization self-check failed")
    attacks = focused_attacks(report)
    if not all(passed for _label, passed in attacks):
        raise AssertionError("Work144 focused mutation attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("focused-attacks", len(focused_attacks(built)))
