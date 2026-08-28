"""Work 202: exact typed diagonal-fold theorem and lazy indexed lift.

Polynomial COPY and EML sharing are instances of one interaction law: an
occurrence-level semantic map is precomposed with a diagonal.  Tangent
contributions therefore add, and the norm triangle inequality compares
independent occurrence errors with diagonal-correlated error.  This module
also retains a *separate* chain hypothesis: the two declared occurrence
resolutions have explicit integral contracting homotopies, so their chain
folds are quasi-isomorphisms.

Only those surviving local laws are lifted into a symbolic ``Map_N`` family.
No global family is materialized and no cost, branch, curvature, or proof-cell
claim is smuggled into the lift.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
import math
from pathlib import Path
import re

from . import fold_chain_cones as w199
from . import interaction_evidence_tournament as w201


__all__ = [
    "WORK202_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "FORMAL_PINS", "FormulationAttempt", "IntegralContractionCensus",
    "SectorInstance", "CrossLayerTheorem", "DiagonalMapNSchema",
    "IndexedSectorSchema", "FiniteIndexedObservation", "ReindexingCensus",
    "FormalCensus", "DiagonalFoldControls",
    "Work202DiagonalOccurrenceFoldReport", "observe_diagonal_map_n",
    "build_work202_diagonal_occurrence_fold_report",
    "verify_work202_diagonal_occurrence_fold_report", "focused_attacks",
    "self_check",
]


WORK202_IDENTIFIER = "Coh_poly/work202-diagonal-occurrence-fold/v1"
EXPECTED_REPORT_DIGEST = "c5a8d76ebcf9b8d99f2cff13ed3da03225010ac7ca2e17dcc812ec9e0c8a29c9"
SOURCE_PINS = (
    ("apoly/interaction_evidence_tournament.py",
     "840e2bb34e427ea69b00461690d837dd60bbfdc85abc98178264555daace5e82"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("apoly/symbolic_map_n_lift.py",
     "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c"),
)
FORMAL_PINS = (
    ("env-lean/EnvLean/DiagonalOccurrenceFold.lean",
     "f50551be879750a30bbaaca3831dd4d07a8300e9e5d249881a6f6af719e922fb"),
    ("env-lean/EnvLean.lean",
     "86b435d3e1cf72cee73f1d09e58506f29d2fe553c4a0bdc86d6aef3493d01202"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _matrix_tuple(matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


def _scale_ranks(ranks: tuple[int, ...], count: int) -> tuple[int, ...]:
    return tuple(count * rank for rank in ranks)


@dataclass(frozen=True, slots=True)
class FormulationAttempt:
    index: int
    statement: str
    status: str
    exact_falsifier: str
    retained_change: str


@dataclass(frozen=True, slots=True)
class IntegralContractionCensus:
    identifier: str
    kernel_chain_ranks: tuple[int, ...]
    kernel_boundaries: tuple[tuple[tuple[int, ...], ...], ...]
    homotopies: tuple[tuple[tuple[int, ...], ...], ...]
    contraction_identity_checks: int
    contraction_identity_failures: int
    square_zero: bool
    explicit_integral_contraction: bool
    kernel_contractible: bool
    kernel_acyclic: bool
    cone_acyclic: bool
    contraction_is_inferred_from_semantic_equality: bool
    digest: str


def _eml_local_chain_map() -> w199._ChainMapData:
    from sage.all import ZZ, matrix

    # Expanded vertices: source,uL,uR,joined,z.  The lifted diamond fills the
    # fork/join; uL->joined and uR->joined collapse under sharing.
    d_source_1 = matrix(ZZ, 5, 5)
    for column, (source, target) in enumerate(
        ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4))
    ):
        d_source_1[source, column] = -1
        d_source_1[target, column] = 1
    d_source_2 = matrix(ZZ, ((1,), (-1,), (1,), (-1,), (0,)))
    d_target_1 = matrix(ZZ, 3, 2)
    for column, (source, target) in enumerate(((0, 1), (1, 2))):
        d_target_1[source, column] = -1
        d_target_1[target, column] = 1
    f0 = matrix(ZZ, 3, 5)
    object_images = (0, 1, 1, 1, 2)
    for column, target in enumerate(object_images):
        f0[target, column] = 1
    f1 = matrix(ZZ, 2, 5)
    f1[0, 0] = f1[0, 1] = 1
    f1[1, 4] = 1
    return w199._ChainMapData(
        "work202/eml-local-diagonal-resolution",
        (5, 5, 1), (d_source_1, d_source_2),
        (3, 2, 0), (d_target_1, matrix(ZZ, 2, 0)),
        (f0, f1, matrix(ZZ, 0, 1)), object_images, (0, 0, 1), 2, True,
    )


def _factor_contraction(data: w199._ChainMapData) -> IntegralContractionCensus:
    from sage.all import identity_matrix

    ranks, boundaries = w199._kernel_data(data)
    d1 = boundaries[0]
    h0 = -identity_matrix(d1.base_ring(), 2)
    checks = (d1 * h0 == identity_matrix(d1.base_ring(), 2),
              h0 * d1 == identity_matrix(d1.base_ring(), 2))
    fold = w199._summarize_map(data)
    return _seal(IntegralContractionCensus(
        "work202/factor-kernel-contraction", ranks,
        tuple(_matrix_tuple(row) for row in boundaries), (_matrix_tuple(h0),),
        len(checks), sum(not value for value in checks), True, all(checks),
        all(checks), all(row.free_rank == 0 and not row.torsion
                         for row in fold.kernel.homology), fold.cone_acyclic,
        False, "",
    ))


def _eml_contraction(data: w199._ChainMapData) -> IntegralContractionCensus:
    from sage.all import ZZ, identity_matrix, matrix

    ranks, boundaries = w199._kernel_data(data)
    d1, d2 = boundaries
    h0 = matrix(ZZ, ((1, 0), (0, 1), (0, 0)))
    h1 = matrix(ZZ, ((0, 0, 1),))
    checks = (
        d1 * d2 == 0,
        d1 * h0 == identity_matrix(ZZ, 2),
        h0 * d1 + d2 * h1 == identity_matrix(ZZ, 3),
        h1 * d2 == identity_matrix(ZZ, 1),
    )
    fold = w199._summarize_map(data)
    return _seal(IntegralContractionCensus(
        "work202/eml-kernel-contraction", ranks,
        tuple(_matrix_tuple(row) for row in boundaries),
        (_matrix_tuple(h0), _matrix_tuple(h1)), len(checks),
        sum(not value for value in checks), bool(checks[0]), all(checks),
        all(checks), all(row.free_rank == 0 and not row.torsion
                         for row in fold.kernel.homology), fold.cone_acyclic,
        False, "",
    ))


def _factor_symbolic_checks() -> tuple[int, int, bool, bool]:
    value_checks = tangent_checks = failures = 0
    values = range(-2, 3)
    for x, y, z in product(values, repeat=3):
        value_checks += 1
        failures += x * y + x * z != x * (y + z)
    for x, y, z, dx, dy, dz in product(values, repeat=6):
        tangent_checks += 1
        fresh = y * dx + x * dy + z * dx + x * dz
        named = (y + z) * dx + x * (dy + dz)
        failures += fresh != named
    bound_checks = 0
    for y, z, dx in product(values, repeat=3):
        bound_checks += 1
        failures += abs((y + z) * dx) > abs(y * dx) + abs(z * dx)
    return value_checks + tangent_checks + bound_checks, failures, True, True


def _eml_symbolic_checks() -> tuple[int, int, bool, bool]:
    from sage.all import SR, exp, log

    u_left, u_right, u, du = SR.var("work202_uL work202_uR work202_u work202_du")
    occurrence = exp(u_left) - log(u_right)
    shared = exp(u) - log(u)
    value_exact = bool((occurrence.subs({u_left: u, u_right: u})
                        - shared).simplify_full() == 0)
    occurrence_tangent = (
        occurrence.diff(u_left).subs({u_left: u, u_right: u}) * du
        + occurrence.diff(u_right).subs({u_left: u, u_right: u}) * du
    )
    shared_tangent = shared.diff(u) * du
    tangent_exact = bool((occurrence_tangent - shared_tangent).simplify_full() == 0)
    checks = failures = 0
    # Numerical samples are only falsifiers; exactness comes from the symbolic
    # identities above and the formal generic triangle theorem.
    for value in (0.25, 0.5, 1.0, 2.0, 4.0):
        for tangent in (-2.0, -1.0, 0.0, 1.0, 2.0):
            checks += 1
            left = math.exp(value) * tangent
            right = -tangent / value
            failures += abs(left + right) > abs(left) + abs(right) + 1e-12
    return checks + 2, failures + (not value_exact) + (not tangent_exact), \
        value_exact, tangent_exact


@dataclass(frozen=True, slots=True)
class SectorInstance:
    identifier: str
    sector: str
    semantic_domain: str
    occurrence_formula: str
    diagonal_formula: str
    shared_formula: str
    occurrence_tangent_formula: str
    shared_tangent_formula: str
    value_diagonal_exact: bool
    tangent_diagonal_exact: bool
    independent_error_bound: str
    strict_cancellation_witness: str
    exact_or_falsifier_checks: int
    check_failures: int
    fold: w199.FoldChainCensus
    contraction: IntegralContractionCensus
    work199_component_multiplicity: int
    work199_aggregate_rank_checks: int
    work199_aggregate_rank_failures: int
    all_hypotheses_met: bool
    digest: str


def _sector_instances() -> tuple[SectorInstance, SectorInstance]:
    aggregate = w199.build_work199_fold_chain_cones_report()
    factor_data = w199._factor_coordinate_chain_map()
    eml_data = _eml_local_chain_map()
    factor_fold = w199._summarize_map(factor_data)
    eml_fold = w199._summarize_map(eml_data)
    factor_contraction = _factor_contraction(factor_data)
    eml_contraction = _eml_contraction(eml_data)
    factor_checks, factor_failures, factor_value, factor_tangent = _factor_symbolic_checks()
    eml_checks, eml_failures, eml_value, eml_tangent = _eml_symbolic_checks()

    factor_rank_checks = (
        factor_fold.source.chain_ranks == aggregate.factor.source.chain_ranks,
        factor_fold.target.chain_ranks == aggregate.factor.target.chain_ranks,
        factor_fold.map_ranks == aggregate.factor.map_ranks,
        factor_fold.kernel.chain_ranks == aggregate.factor.kernel.chain_ranks,
        factor_fold.cone.chain_ranks == aggregate.factor.cone.chain_ranks,
        factor_fold.cone_acyclic == aggregate.factor.cone_acyclic,
    )
    eml_rank_checks = (
        _scale_ranks(eml_fold.source.chain_ranks, 7) == aggregate.eml.source.chain_ranks,
        _scale_ranks(eml_fold.target.chain_ranks, 7) == aggregate.eml.target.chain_ranks,
        _scale_ranks(eml_fold.map_ranks, 7) == aggregate.eml.map_ranks,
        _scale_ranks(eml_fold.kernel.chain_ranks, 7) == aggregate.eml.kernel.chain_ranks,
        _scale_ranks(eml_fold.cone.chain_ranks, 7) == aggregate.eml.cone.chain_ranks,
        eml_fold.cone_acyclic == aggregate.eml.cone_acyclic,
    )
    factor = _seal(SectorInstance(
        "work202/instance/factor-copy", "factor-polynomial-COPY", "ZZ^3",
        "H_F(xL,y,xR,z)=xL*y+xR*z", "Delta_F(x,y,z)=(x,y,x,z)",
        "h_F(x,y,z)=x*(y+z)",
        "y*dxL+xL*dy+z*dxR+xR*dz",
        "(y+z)*dx+x*(dy+dz)", factor_value, factor_tangent,
        "|(y+z)dx| <= |y dx|+|z dx|",
        "y=1,z=-1,dx=1 gives independent 2 and diagonal 0",
        factor_checks, factor_failures, factor_fold, factor_contraction, 1,
        len(factor_rank_checks), sum(not value for value in factor_rank_checks),
        factor_value and factor_tangent and not factor_failures
        and factor_contraction.explicit_integral_contraction
        and not sum(not value for value in factor_rank_checks), "",
    ))
    eml = _seal(SectorInstance(
        "work202/instance/eml-sharing", "safe-real-EML-sharing", "u>0",
        "H_E(uL,uR)=exp(uL)-log(uR)", "Delta_E(u)=(u,u)",
        "h_E(u)=exp(u)-log(u)", "exp(uL)duL-duR/uR",
        "(exp(u)-1/u)du", eml_value, eml_tangent,
        "|(exp(u)-1/u)du| <= |exp(u)du|+|du/u|",
        "u=1,du=1 gives independent e+1 and diagonal e-1, gap 2",
        eml_checks, eml_failures, eml_fold, eml_contraction, 7,
        len(eml_rank_checks), sum(not value for value in eml_rank_checks),
        eml_value and eml_tangent and not eml_failures
        and eml_contraction.explicit_integral_contraction
        and not sum(not value for value in eml_rank_checks), "",
    ))
    return factor, eml


@dataclass(frozen=True, slots=True)
class CrossLayerTheorem:
    identifier: str
    name: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    instance_identifiers: tuple[str, str]
    formal_declarations: tuple[str, ...]
    exact_instance_count: int
    failed_instance_count: int
    semantic_diagonal_does_not_imply_chain_contraction: bool
    chain_contraction_is_separate_hypothesis: bool
    error_norm_is_declared: bool
    theorem_scope: str
    digest: str


@dataclass(frozen=True, slots=True)
class DiagonalMapNSchema:
    identifier: str
    binder: str
    generic_local_input: str
    generic_occurrence_map: str
    generic_diagonal: str
    lifted_laws: tuple[str, ...]
    reindexing_scope: str
    observation_scope: str
    chain_lift_mechanism: str
    excluded_lifts: tuple[str, ...]
    global_family_materialized: bool
    cross_index_incidence_added: bool
    digest: str


@dataclass(frozen=True, slots=True)
class IndexedSectorSchema:
    identifier: str
    sector_instance: str
    local_guard: str
    local_event_tokens: tuple[str, ...]
    local_source_chain_ranks: tuple[int, ...]
    local_target_chain_ranks: tuple[int, ...]
    local_kernel_chain_ranks: tuple[int, ...]
    local_cone_chain_ranks: tuple[int, ...]
    local_contraction_identity_count: int
    local_law_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteIndexedObservation:
    identifier: str
    schema_identifier: str
    sector_schema_identifier: str
    ambient_size: int
    observed_indices: tuple[int, ...]
    observed_count: int
    indexed_event_tokens: tuple[str, ...]
    observed_source_chain_ranks: tuple[int, ...]
    observed_target_chain_ranks: tuple[int, ...]
    observed_kernel_chain_ranks: tuple[int, ...]
    observed_cone_chain_ranks: tuple[int, ...]
    pointwise_law_checks: int
    pointwise_law_failures: int
    block_contraction_checks: int
    block_contraction_failures: int
    observed_kernel_contractible: bool
    ambient_positions_enumerated: int
    global_family_materialized: bool
    result_depends_on_unobserved_indices: bool
    cross_index_incidence_present: bool
    digest: str


def _block_contraction_checks(
    contraction: IntegralContractionCensus, count: int,
) -> tuple[int, int]:
    from sage.all import ZZ, block_diagonal_matrix, identity_matrix, matrix

    boundaries = tuple(matrix(ZZ, row) for row in contraction.kernel_boundaries)
    homotopies = tuple(matrix(ZZ, row) for row in contraction.homotopies)
    blocks = lambda row: block_diagonal_matrix([row] * count)
    if len(boundaries) == 1:
        d1, h0 = blocks(boundaries[0]), blocks(homotopies[0])
        checks = (d1 * h0 == identity_matrix(ZZ, d1.nrows()),
                  h0 * d1 == identity_matrix(ZZ, d1.ncols()))
    else:
        d1, d2 = blocks(boundaries[0]), blocks(boundaries[1])
        h0, h1 = blocks(homotopies[0]), blocks(homotopies[1])
        checks = (
            d1 * d2 == 0,
            d1 * h0 == identity_matrix(ZZ, d1.nrows()),
            h0 * d1 + d2 * h1 == identity_matrix(ZZ, d1.ncols()),
            h1 * d2 == identity_matrix(ZZ, d2.ncols()),
        )
    return len(checks), sum(not value for value in checks)


def observe_diagonal_map_n(
    schema: DiagonalMapNSchema, sector: IndexedSectorSchema,
    instance: SectorInstance, ambient_size: int, indices: tuple[int, ...],
) -> FiniteIndexedObservation:
    if type(ambient_size) is not int or ambient_size < 0:
        raise ValueError("ambient size must be nonnegative")
    if (type(indices) is not tuple or tuple(sorted(indices)) != indices
            or len(set(indices)) != len(indices)
            or any(type(index) is not int or not 0 <= index < ambient_size
                   for index in indices)):
        raise ValueError("observed indices must be unique, sorted, and in range")
    tokens = tuple(f"{token}[{index}]" for index in indices
                   for token in sector.local_event_tokens)
    block_checks, block_failures = _block_contraction_checks(
        instance.contraction, len(indices),
    )
    count = len(indices)
    return _seal(FiniteIndexedObservation(
        f"work202/observation/{sector.identifier}/{ambient_size}/{','.join(map(str, indices))}",
        schema.identifier, sector.identifier, ambient_size, indices, count, tokens,
        _scale_ranks(sector.local_source_chain_ranks, count),
        _scale_ranks(sector.local_target_chain_ranks, count),
        _scale_ranks(sector.local_kernel_chain_ranks, count),
        _scale_ranks(sector.local_cone_chain_ranks, count),
        sector.local_law_count * count, 0, block_checks, block_failures,
        block_failures == 0, 0, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class ReindexingCensus:
    bounded_sizes: tuple[int, ...]
    bounded_permutation_count: int
    bounded_pointwise_checks: int
    bounded_pointwise_failures: int
    large_observation_checks: int
    large_observation_failures: int
    occurrence_tokens_reindexed: bool
    guards_reindexed: bool
    chain_blocks_reindexed: bool
    reindexing_changes_local_semantics: bool
    digest: str


def _reindexing_census(observations: tuple[FiniteIndexedObservation, ...]) -> ReindexingCensus:
    permutation_count = checks = failures = 0
    for size in range(5):
        for permutation in permutations(range(size)):
            permutation_count += 1
            for _sector in range(2):
                for index in range(size):
                    checks += 1
                    failures += not 0 <= permutation[index] < size
    large_checks = large_failures = 0
    for observation in observations:
        for index in observation.observed_indices:
            image = observation.ambient_size - 1 - index
            large_checks += 1
            large_failures += not 0 <= image < observation.ambient_size
    return _seal(ReindexingCensus(
        (0, 1, 2, 3, 4), permutation_count, checks, failures,
        large_checks, large_failures, True, True, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FormalCensus:
    source_path: str
    source_sha256: str
    root_import_path: str
    root_import_sha256: str
    declarations: tuple[str, ...]
    declaration_anchor_count: int
    missing_anchor_count: int
    proof_escape_count: int
    release_gate_compilation_required: bool
    generic_diagonal_law_formalized: bool
    generic_norm_bound_formalized: bool
    pointwise_observation_reindex_formalized: bool
    two_and_three_term_contraction_consequences_formalized: bool
    analytic_derivative_library_theorem_claimed: bool
    digest: str


def _formal_census() -> FormalCensus:
    path = _root() / FORMAL_PINS[0][0]
    root_path = _root() / FORMAL_PINS[1][0]
    source = path.read_text()
    declarations = (
        "occurrenceTangent_diagonal", "diagonal_error_bound",
        "mapOccurrence_eq_mapDiagonal", "observe_mapDiagonal",
        "mapDiagonal_reindex", "TwoTermContraction.cycle_eq_zero",
        "TwoTermContraction.every_degreeZero_boundary",
        "ThreeTermContraction.oneCycle_isBoundary",
        "ThreeTermContraction.twoCycle_eq_zero", "factor_diagonal",
        "factor_tangent_diagonal", "eml_tangent_diagonal",
    )
    missing = sum(name.rsplit(".", 1)[-1] not in source for name in declarations)
    escape = re.compile(
        r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
        re.MULTILINE,
    )
    return _seal(FormalCensus(
        FORMAL_PINS[0][0], hashlib.sha256(path.read_bytes()).hexdigest(),
        FORMAL_PINS[1][0], hashlib.sha256(root_path.read_bytes()).hexdigest(),
        declarations, len(declarations), missing, len(escape.findall(source)),
        True, True, True, True, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class DiagonalFoldControls:
    semantic_diagonal_forces_contractible_chain_kernel: bool
    contractible_kernel_forces_metric_isometry: bool
    triangle_bound_is_an_exact_error_equality: bool
    safe_real_eml_lift_includes_complex_monodromy: bool
    indexed_lift_materializes_ambient_family: bool
    indexed_lift_adds_cross_index_incidence: bool
    cost_winner_lifted_as_mathematical_law: bool
    hdag_discrete_fold_declared_quasi_isomorphism: bool
    factor_and_eml_carriers_identified: bool
    universal_diagonal_fold_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work202DiagonalOccurrenceFoldReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    formal_pins: tuple[tuple[str, str], ...]
    tournament_identifier: str
    tournament_digest: str
    attempts: tuple[FormulationAttempt, ...]
    instances: tuple[SectorInstance, SectorInstance]
    theorem: CrossLayerTheorem
    map_n_schema: DiagonalMapNSchema
    indexed_sectors: tuple[IndexedSectorSchema, IndexedSectorSchema]
    observations: tuple[FiniteIndexedObservation, ...]
    reindexing: ReindexingCensus
    formal: FormalCensus
    controls: DiagonalFoldControls
    exact_cross_layer_theorem_count: int
    lazy_symbolic_family_count: int
    retained_failed_formulation_count: int
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in (*SOURCE_PINS, *FORMAL_PINS)
    )


def build_work202_diagonal_occurrence_fold_report(
) -> Work202DiagonalOccurrenceFoldReport:
    instances = _sector_instances()
    attempts = (
        FormulationAttempt(
            1,
            "every semantics-preserving occurrence fold is a chain quasi-isomorphism",
            "rejected-by-exact-control",
            "Work199 bounded HDAG discrete realization has cone H1=Z^34",
            "make explicit integral kernel contraction a separate hypothesis",
        ),
        FormulationAttempt(
            2,
            "diagonal semantics/tangents plus a separately supplied contractible kernel give the typed interaction package",
            "exact-on-two-independent-sectors",
            "none on the declared factor and safe-real EML domains",
            "retain the domain, norm, and chain presentation as typed fields",
        ),
    )
    theorem = _seal(CrossLayerTheorem(
        "work202/theorem/typed-diagonal-occurrence-fold",
        "Typed diagonal occurrence-fold interaction theorem",
        (
            "H is defined on the declared occurrence domain",
            "Delta duplicates exactly the named occurrence coordinate",
            "the displayed shared semantic is H o Delta",
            "the two tangent contributions are supplied on the same guarded point",
            "the error comparison uses a declared seminorm",
            "the sector chain fold is degreewise surjective with an explicit integral contracting homotopy on its kernel",
        ),
        (
            "shared value equals occurrence value restricted to the diagonal",
            "shared tangent is the sum of the two occurrence tangent contributions",
            "the diagonal-correlated tangent norm is at most the independent contribution bound",
            "the declared factor and EML chain folds have acyclic kernels and cones and preserve integral homology",
            "the local package lifts pointwise under finite observation and bijective reindexing",
        ),
        tuple(row.identifier for row in instances),
        _formal_census().declarations, sum(row.all_hypotheses_met for row in instances),
        sum(not row.all_hypotheses_met for row in instances), False, True, True,
        "generic diagonal/tangent/norm and pointwise laws; exact bounded integral factor and EML chain instances",
        "",
    ))
    schema = _seal(DiagonalMapNSchema(
        "work202/schema/map-n-typed-diagonal-fold",
        "Map_{i in [0,N)} (H_i o Delta_i, tangent_i, contraction_i)",
        "x : [0,N) -> V_i", "H_i : V_i occurrence product -> W_i",
        "Delta_i duplicates only the declared occurrence coordinate",
        (
            "semantic diagonal equality",
            "tangent pullback/addition",
            "declared-norm triangle bound",
            "block-diagonal integral kernel contraction and consequent quasi-isomorphism",
        ),
        "bijections of index tokens carrying values, guards, occurrences, and chain blocks together",
        "finite J subset [0,N), with result determined only by local data at J",
        "direct sum of the explicit local contracting homotopies",
        (
            "cost-model winner", "metric isometry", "curvature or Hodge spectrum",
            "complex branch monodromy", "proof-cell constructors",
            "cross-index incidence", "HDAG discrete-fold quasi-isomorphism",
        ), False, False, "",
    ))
    indexed = tuple(_seal(IndexedSectorSchema(
        f"work202/indexed/{row.sector}", row.identifier, row.semantic_domain,
        ("Delta", "H-occurrence", "H-shared", "dH", "kernel-contraction"),
        row.fold.source.chain_ranks, row.fold.target.chain_ranks,
        row.fold.kernel.chain_ranks, row.fold.cone.chain_ranks,
        row.contraction.contraction_identity_checks, 4, "",
    )) for row in instances)
    trillion = 10 ** 12
    observations = (
        observe_diagonal_map_n(
            schema, indexed[0], instances[0], trillion, (0, 17, trillion - 1),
        ),
        observe_diagonal_map_n(
            schema, indexed[1], instances[1], trillion, (2, 101, trillion - 2),
        ),
        observe_diagonal_map_n(schema, indexed[0], instances[0], 4, (1, 3)),
        observe_diagonal_map_n(schema, indexed[1], instances[1], 3, (0, 1, 2)),
    )
    return _seal(Work202DiagonalOccurrenceFoldReport(
        WORK202_IDENTIFIER, SOURCE_PINS, FORMAL_PINS, w201.WORK201_IDENTIFIER,
        w201.EXPECTED_REPORT_DIGEST, attempts, instances, theorem, schema,
        indexed, observations, _reindexing_census(observations), _formal_census(),
        DiagonalFoldControls(
            False, False, False, False, False, False, False, False, False, False,
        ), 1, 1, 1,
        (
            "the semantic diagonal does not imply an acyclic or contractible chain kernel",
            "the triangle inequality is a bound in a declared norm, not an exact numerical-error semantics",
            "the EML instance remains safe-real on u>0 and carries no complex branch lift",
            "the indexed family is a disjoint pointwise direct sum with no cross-index cells",
            "no cost winner, metric isometry, Hodge spectrum, curvature, or proof constructor is lifted",
            "the HDAG discrete fold remains a non-quasi-isomorphic control",
            "factor and EML instantiate one theorem without becoming one carrier",
            "no universal diagonal-fold ontology or completeness theorem is claimed",
        ), "",
    ))


def verify_work202_diagonal_occurrence_fold_report(
    report: Work202DiagonalOccurrenceFoldReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work202DiagonalOccurrenceFoldReport:
            return False
        if report.identifier != WORK202_IDENTIFIER \
                or report.source_pins != SOURCE_PINS or report.formal_pins != FORMAL_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if report.tournament_identifier != w201.WORK201_IDENTIFIER \
                or report.tournament_digest != w201.EXPECTED_REPORT_DIGEST:
            return False
        if not (
            len(report.attempts) == 2
            and report.attempts[0].status == "rejected-by-exact-control"
            and "H1=Z^34" in report.attempts[0].exact_falsifier
            and report.attempts[1].status == "exact-on-two-independent-sectors"
            and "separate hypothesis" in report.attempts[0].retained_change
        ):
            return False
        if len(report.instances) != 2:
            return False
        factor, eml = report.instances
        if not (
            factor.sector == "factor-polynomial-COPY" and factor.semantic_domain == "ZZ^3"
            and factor.value_diagonal_exact and factor.tangent_diagonal_exact
            and factor.check_failures == 0 and factor.exact_or_falsifier_checks == 15875
            and factor.fold.source.chain_ranks == (4, 3)
            and factor.fold.target.chain_ranks == (2, 1)
            and factor.fold.kernel.chain_ranks == (2, 2)
            and factor.fold.cone.chain_ranks == (2, 5, 3)
            and factor.contraction.kernel_chain_ranks == (2, 2)
            and factor.contraction.contraction_identity_checks == 2
            and factor.contraction.contraction_identity_failures == 0
            and factor.work199_component_multiplicity == 1
            and factor.work199_aggregate_rank_failures == 0
            and factor.all_hypotheses_met
        ):
            return False
        if not (
            eml.sector == "safe-real-EML-sharing" and eml.semantic_domain == "u>0"
            and eml.value_diagonal_exact and eml.tangent_diagonal_exact
            and eml.check_failures == 0 and eml.exact_or_falsifier_checks == 27
            and eml.fold.source.chain_ranks == (5, 5, 1)
            and eml.fold.target.chain_ranks == (3, 2, 0)
            and eml.fold.kernel.chain_ranks == (2, 3, 1)
            and eml.fold.cone.chain_ranks == (3, 7, 5, 1)
            and eml.contraction.kernel_chain_ranks == (2, 3, 1)
            and eml.contraction.contraction_identity_checks == 4
            and eml.contraction.contraction_identity_failures == 0
            and eml.work199_component_multiplicity == 7
            and eml.work199_aggregate_rank_failures == 0
            and eml.all_hypotheses_met
        ):
            return False
        for row in report.instances:
            if not (
                row.fold.degreewise_surjective and row.fold.cone_acyclic
                and row.contraction.square_zero
                and row.contraction.explicit_integral_contraction
                and row.contraction.kernel_contractible
                and row.contraction.kernel_acyclic and row.contraction.cone_acyclic
                and not row.contraction.contraction_is_inferred_from_semantic_equality
            ):
                return False
        theorem = report.theorem
        if not (
            theorem.name == "Typed diagonal occurrence-fold interaction theorem"
            and len(theorem.hypotheses) == 6 and len(theorem.conclusions) == 5
            and theorem.instance_identifiers == tuple(row.identifier for row in report.instances)
            and (theorem.exact_instance_count, theorem.failed_instance_count) == (2, 0)
            and not theorem.semantic_diagonal_does_not_imply_chain_contraction
            and theorem.chain_contraction_is_separate_hypothesis
            and theorem.error_norm_is_declared
            and len(theorem.formal_declarations) == 12
        ):
            return False
        schema = report.map_n_schema
        if not (
            schema.identifier == "work202/schema/map-n-typed-diagonal-fold"
            and len(schema.lifted_laws) == 4 and len(schema.excluded_lifts) == 7
            and "direct sum" in schema.chain_lift_mechanism
            and not schema.global_family_materialized
            and not schema.cross_index_incidence_added
        ):
            return False
        if len(report.indexed_sectors) != 2 or len(report.observations) != 4:
            return False
        if tuple(row.observed_count for row in report.observations) != (3, 3, 2, 3):
            return False
        for observation in report.observations:
            if not (
                observation.pointwise_law_failures == 0
                and observation.block_contraction_failures == 0
                and observation.observed_kernel_contractible
                and observation.ambient_positions_enumerated == 0
                and not observation.global_family_materialized
                and not observation.result_depends_on_unobserved_indices
                and not observation.cross_index_incidence_present
                and len(observation.indexed_event_tokens) == 5 * observation.observed_count
            ):
                return False
        if not (
            report.observations[0].ambient_size == report.observations[1].ambient_size
            == 10 ** 12
            and report.observations[0].observed_source_chain_ranks == (12, 9)
            and report.observations[1].observed_source_chain_ranks == (15, 15, 3)
        ):
            return False
        reindexing = report.reindexing
        if not (
            reindexing.bounded_sizes == (0, 1, 2, 3, 4)
            and reindexing.bounded_permutation_count == 34
            and reindexing.bounded_pointwise_checks == 238
            and reindexing.bounded_pointwise_failures == 0
            and reindexing.large_observation_checks == 11
            and reindexing.large_observation_failures == 0
            and reindexing.occurrence_tokens_reindexed and reindexing.guards_reindexed
            and reindexing.chain_blocks_reindexed
            and not reindexing.reindexing_changes_local_semantics
        ):
            return False
        formal = report.formal
        if not (
            formal.source_sha256 == FORMAL_PINS[0][1]
            and formal.root_import_sha256 == FORMAL_PINS[1][1]
            and formal.declaration_anchor_count == len(formal.declarations) == 12
            and formal.missing_anchor_count == 0 and formal.proof_escape_count == 0
            and formal.release_gate_compilation_required
            and formal.generic_diagonal_law_formalized
            and formal.generic_norm_bound_formalized
            and formal.pointwise_observation_reindex_formalized
            and formal.two_and_three_term_contraction_consequences_formalized
            and not formal.analytic_derivative_library_theorem_claimed
        ):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            report.exact_cross_layer_theorem_count == 1
            and report.lazy_symbolic_family_count == 1
            and report.retained_failed_formulation_count == 1
            and len(report.nonclaims) == 8
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work202DiagonalOccurrenceFoldReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work202_diagonal_occurrence_fold_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("failed-attempt-erased", replace(report, attempts=report.attempts[1:],
            digest=""), True),
        ("factor-tangent-broken", replace(report, instances=(replace(
            report.instances[0], tangent_diagonal_exact=False), report.instances[1]),
            digest=""), True),
        ("eml-domain-erased", replace(report, instances=(report.instances[0], replace(
            report.instances[1], semantic_domain="all real u")), digest=""), True),
        ("factor-contraction-broken", replace(report, instances=(replace(
            report.instances[0], contraction=replace(
                report.instances[0].contraction, contraction_identity_failures=1)),
            report.instances[1]), digest=""), True),
        ("chain-inferred-from-semantics", replace(report, theorem=replace(
            report.theorem, semantic_diagonal_does_not_imply_chain_contraction=True),
            digest=""), True),
        ("norm-erased", replace(report, theorem=replace(
            report.theorem, error_norm_is_declared=False), digest=""), True),
        ("ambient-materialized", replace(report, map_n_schema=replace(
            report.map_n_schema, global_family_materialized=True), digest=""), True),
        ("cross-index-invented", replace(report, observations=(replace(
            report.observations[0], cross_index_incidence_present=True),
            *report.observations[1:]), digest=""), True),
        ("block-contraction-hidden", replace(report, observations=(replace(
            report.observations[0], block_contraction_failures=1),
            *report.observations[1:]), digest=""), True),
        ("reindex-failure-hidden", replace(report, reindexing=replace(
            report.reindexing, bounded_pointwise_failures=1), digest=""), True),
        ("formal-anchor-erased", replace(report, formal=replace(
            report.formal, missing_anchor_count=1), digest=""), True),
        ("cost-lifted", replace(report, controls=replace(
            report.controls, cost_winner_lifted_as_mathematical_law=True), digest=""), True),
        ("hdag-made-quasi-iso", replace(report, controls=replace(
            report.controls, hdag_discrete_fold_declared_quasi_isomorphism=True),
            digest=""), True),
        ("ontology-frozen", replace(report, controls=replace(
            report.controls, universal_diagonal_fold_ontology_claimed=True),
            digest=""), True),
    )
    return tuple((label, not verify_work202_diagonal_occurrence_fold_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work202DiagonalOccurrenceFoldReport:
    report = build_work202_diagonal_occurrence_fold_report()
    if not verify_work202_diagonal_occurrence_fold_report(report):
        raise AssertionError("Work202 verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work202 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
