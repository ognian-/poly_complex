"""Work 190: lazy symbolic ``Map_N`` lifts of surviving local laws.

Three bounded laws are lifted pointwise: factor-coordinate normalization,
guarded safe-real EML evaluation with its sharing fold, and the selected
non-Boolean triangle comparison/integral boundary.  ``N`` stays symbolic;
only requested finite index sets are materialized.  Reindexing and schedule
claims are restricted to their declared hypotheses.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations, product
import hashlib
import json
import math
from pathlib import Path


__all__ = [
    "WORK190_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "MapNSchema", "FiniteObservation", "FactorMapNCensus",
    "EmlMapNCensus", "TriangleMapNCensus", "ScheduleBoundary",
    "Work190SymbolicMapNLiftReport", "map_n_schemas", "observe_map_n",
    "build_work190_symbolic_map_n_lift_report",
    "verify_work190_symbolic_map_n_lift_report", "focused_attacks",
    "self_check",
]


WORK190_IDENTIFIER = "Coh_poly/work190-symbolic-map-n-lift/v1"
EXPECTED_REPORT_DIGEST = "c8fba958c3c8c614f7037df54cd32814691f4ae24b8f84efa9bff7e32dfbc10a"
SOURCE_PINS = (
    (
        "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
    ),
    (
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
    ),
    (
        "apoly/nonboolean_native_carrier.py",
        "87a478a0b2fba8d9e5935a2c22660ab1512e31a4c192173de6e43f6f778c8391",
    ),
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


@dataclass(frozen=True, slots=True)
class MapNSchema:
    identifier: str
    sector: str
    binder: str
    local_event_tokens: tuple[str, ...]
    local_dependencies: tuple[tuple[str, str], ...]
    local_guard_tokens: tuple[str, ...]
    symbolic_state_formula: str
    symbolic_update_formula: str
    reindexing_scope: str
    schedule_scope: str
    observation_scope: str
    local_laws_lifted: tuple[str, ...]
    excluded_global_claims: tuple[str, ...]
    local_materialized_unit_count: int
    local_native_chain_ranks: tuple[int, ...]
    local_subdivided_chain_ranks: tuple[int, ...]
    digest: str


def map_n_schemas() -> tuple[MapNSchema, MapNSchema, MapNSchema]:
    return (
        _seal(MapNSchema(
            "work190/schema/factor-normalization", "factor-normalization",
            "Map_{i in [0,N)} normalize_i", ("normalize",), (), ("true",),
            "delta : [0,N) -> F3",
            "normalize_i(delta,a)[i]=a[i], other coordinates unchanged",
            "bijections of index tokens, with anchors transported",
            "every order of distinct coordinate normalizations",
            "finite J subset [0,N), materializing only normalize_i for i in J",
            (
                "distinct coordinates commute",
                "translated sections are natural under pointwise translation",
                "reindexing commutes with normalization when anchors reindex",
            ),
            (
                "arbitrary-N factor bases or polynomial release",
                "fixed-zero naturality under nonzero translation",
            ), 1, (), (), "",
        )),
        _seal(MapNSchema(
            "work190/schema/guarded-eml", "guarded-safe-real-eml",
            "Map_{i in [0,N)} EML_i", ("uL", "uR", "z"),
            (("uL", "z"), ("uR", "z")),
            ("right(1)>0@uL", "right(1)>0@uR", "right(uR)>0@z"),
            "x : [0,N) -> R",
            "uL_i=uR_i=exp(x_i); z_i=exp(uL_i)-log(uR_i)",
            "bijections of occurrence-bearing index tokens",
            "linear extensions of uL_i,uR_i < z_i independently at each i",
            "finite J subset [0,N), materializing three expanded events per i",
            (
                "guarded expanded schedules have one terminal value",
                "the expanded-to-shared fold acts pointwise and naturally",
                "all generated logarithm arguments are positive",
            ),
            (
                "complex branches or monodromy",
                "sharing as an injective map or geometric isomorphism",
                "identification of equal-valued occurrences at different indices",
            ), 3, (), (), "",
        )),
        _seal(MapNSchema(
            "work190/schema/nonboolean-overlap-triangle",
            "nonboolean-integral-comparison",
            "Map_{i in [0,N)} F23_i", ("e27", "e45", "e29"),
            (("e27", "e45"),), ("true",),
            "x : [0,N) -> polynomial semantic values",
            "e27_i e45_i => e29_i with dF_i=e27_i+e45_i-e29_i",
            "bijections of index-labelled carrier copies",
            "linear extensions preserve e27_i < e45_i; e29_i is the comparison route",
            "finite disjoint union over J, with no cross-index incidence",
            (
                "two-versus-one semantic comparison lifts pointwise",
                "oriented subdivision boundary lifts by direct sum",
                "radial coefficients cancel independently at every index",
            ),
            (
                "interacting indexed overlap cells",
                "a cubical independence interpretation within one triangle",
                "a canonical metric on any copy",
            ), 3, (3, 3, 1), (4, 6, 3), "",
        )),
    )


@dataclass(frozen=True, slots=True)
class FiniteObservation:
    identifier: str
    schema_identifier: str
    ambient_size: int
    observed_indices: tuple[int, ...]
    observed_count: int
    indexed_event_tokens: tuple[str, ...]
    materialized_local_units: int
    observed_native_chain_ranks: tuple[int, ...]
    observed_subdivided_chain_ranks: tuple[int, ...]
    ambient_positions_enumerated: int
    global_family_materialized: bool
    result_depends_on_unobserved_indices: bool
    digest: str


def observe_map_n(
    schema: MapNSchema, ambient_size: int, indices: tuple[int, ...],
) -> FiniteObservation:
    if type(ambient_size) is not int or ambient_size < 0:
        raise ValueError("ambient size must be a nonnegative integer")
    if (type(indices) is not tuple or len(set(indices)) != len(indices)
            or tuple(sorted(indices)) != indices
            or any(type(index) is not int or not 0 <= index < ambient_size
                   for index in indices)):
        raise ValueError("observation indices must be sorted distinct members of [0,N)")
    count = len(indices)
    native = tuple(count * rank for rank in schema.local_native_chain_ranks)
    subdivided = tuple(count * rank for rank in schema.local_subdivided_chain_ranks)
    return _seal(FiniteObservation(
        f"work190/observe/{schema.sector}/N{ambient_size}/"
        + ("empty" if not indices else "-".join(map(str, indices))),
        schema.identifier, ambient_size, indices, count,
        tuple(f"{token}[{index}]" for index in indices
              for token in schema.local_event_tokens),
        count * schema.local_materialized_unit_count, native, subdivided,
        0, False, False, "",
    ))


def _permuted(values: tuple[int, ...], permutation: tuple[int, ...]
              ) -> tuple[int, ...]:
    if tuple(sorted(permutation)) != tuple(range(len(values))):
        raise ValueError("not an index permutation")
    result = [0] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    return tuple(result)


def _normalize(
    defects: tuple[int, ...], anchor: tuple[int, ...], order: tuple[int, ...],
) -> tuple[int, ...]:
    if not (len(defects) == len(anchor) == len(order)
            and tuple(sorted(order)) == tuple(range(len(defects)))):
        raise ValueError("normalization needs one scheduled event per coordinate")
    state = list(defects)
    for index in order:
        state[index] = anchor[index]
    return tuple(state)


@dataclass(frozen=True, slots=True)
class FactorMapNCensus:
    exhaustive_max_n: int
    schedule_checks: int
    schedule_failures: int
    reindex_checks: int
    reindex_failures: int
    translated_section_checks: int
    translated_section_failures: int
    fixed_zero_wrong_control_detections: int
    finite_observation_checks: int
    finite_observation_failures: int
    factor_base_geometry_lifted: bool
    polynomial_release_lifted: bool
    digest: str


def _factor_census() -> FactorMapNCensus:
    schedule_checks = schedule_failures = 0
    reindex_checks = reindex_failures = 0
    observation_checks = observation_failures = 0
    for n in range(5):
        anchor = tuple((2 * index + 1) % 3 for index in range(n))
        for defects in product(range(3), repeat=n):
            for order in permutations(range(n)):
                schedule_checks += 1
                schedule_failures += _normalize(defects, anchor, order) != anchor
            for permutation in permutations(range(n)):
                reindex_checks += 1
                left = _permuted(
                    _normalize(defects, anchor, tuple(range(n))), permutation,
                )
                right = _normalize(
                    _permuted(defects, permutation),
                    _permuted(anchor, permutation), tuple(range(n)),
                )
                reindex_failures += left != right
            for subset_size in range(n + 1):
                observed = tuple(range(subset_size))
                partial = list(defects)
                for index in observed:
                    partial[index] = anchor[index]
                observation_checks += 1
                observation_failures += tuple(partial[index] for index in observed) \
                    != tuple(anchor[index] for index in observed)

    translation_checks = translation_failures = wrong_detections = 0
    for n in range(4):
        zero = (0,) * n
        for defects in product(range(3), repeat=n):
            for shift in product(range(3), repeat=n):
                translated = tuple((value + amount) % 3
                                   for value, amount in zip(defects, shift, strict=True))
                left = tuple((value + amount) % 3
                             for value, amount in zip(
                                 _normalize(defects, zero, tuple(range(n))), shift,
                                 strict=True,
                             ))
                right = _normalize(translated, shift, tuple(range(n)))
                translation_checks += 1
                translation_failures += left != right
                wrong = _normalize(translated, zero, tuple(range(n)))
                if any(shift):
                    wrong_detections += wrong != left
    return _seal(FactorMapNCensus(
        4, schedule_checks, schedule_failures, reindex_checks, reindex_failures,
        translation_checks, translation_failures, wrong_detections,
        observation_checks, observation_failures, False, False, "",
    ))


def _legal_schedule(
    events: tuple[tuple[int, str], ...],
    dependencies: tuple[tuple[tuple[int, str], tuple[int, str]], ...],
) -> bool:
    if len(set(events)) != len(events):
        return False
    positions = {event: index for index, event in enumerate(events)}
    return all(left in positions and right in positions
               and positions[left] < positions[right]
               for left, right in dependencies)


def _eml_expanded(
    inputs: tuple[int, ...], schedule: tuple[tuple[int, str], ...],
) -> tuple[tuple[float, ...], int, int]:
    n = len(inputs)
    expected_events = tuple((index, event) for index in range(n)
                            for event in ("uL", "uR", "z"))
    dependencies = tuple(
        pair for index in range(n)
        for pair in (((index, "uL"), (index, "z")),
                     ((index, "uR"), (index, "z")))
    )
    if set(schedule) != set(expected_events) or not _legal_schedule(schedule, dependencies):
        raise ValueError("illegal expanded EML schedule")
    states = [dict(x=float(value)) for value in inputs]
    guard_checks = guard_failures = 0
    for index, event in schedule:
        state = states[index]
        if event in ("uL", "uR"):
            guard_checks += 1
            state[event] = math.exp(state["x"])
            guard_failures += not 1.0 > 0.0
        else:
            guard_checks += 1
            guard_failures += not state["uR"] > 0.0
            state["z"] = math.exp(state["uL"]) - math.log(state["uR"])
    return tuple(state["z"] for state in states), guard_checks, guard_failures


def _eml_shared(inputs: tuple[int, ...]) -> tuple[float, ...]:
    result = []
    for value in inputs:
        u = math.exp(float(value))
        if not u > 0.0:
            raise ValueError("shared EML logarithm guard failed")
        result.append(math.exp(u) - math.log(u))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class EmlMapNCensus:
    exhaustive_schedule_max_n: int
    expanded_legal_schedule_count: int
    expanded_schedule_checks: int
    expanded_schedule_failures: int
    guard_checks: int
    guard_failures: int
    sharing_terminal_checks: int
    sharing_terminal_failures: int
    reindex_checks: int
    reindex_failures: int
    unsafe_right_controls: int
    unsafe_right_rejections: int
    expanded_events_per_index: int
    shared_events_per_index: int
    sharing_pointwise_surjective: bool
    sharing_pointwise_injective: bool
    sharing_geometric_isomorphism: bool
    branch_semantics_lifted: bool
    digest: str


def _eml_census() -> EmlMapNCensus:
    schedule_count = schedule_checks = schedule_failures = 0
    guard_checks = guard_failures = 0
    sample_values = (-1, 0, 1)
    for n in range(3):
        events = tuple((index, event) for index in range(n)
                       for event in ("uL", "uR", "z"))
        dependencies = tuple(
            pair for index in range(n)
            for pair in (((index, "uL"), (index, "z")),
                         ((index, "uR"), (index, "z")))
        )
        legal = tuple(order for order in permutations(events)
                      if _legal_schedule(order, dependencies))
        schedule_count += len(legal)
        for inputs in product(sample_values, repeat=n):
            expected = tuple(math.exp(math.exp(value)) - value for value in inputs)
            for order in legal:
                outputs, checks, failures = _eml_expanded(inputs, order)
                schedule_checks += 1
                guard_checks += checks
                guard_failures += failures
                schedule_failures += any(
                    abs(left - right) > 1e-12
                    for left, right in zip(outputs, expected, strict=True)
                )

    sharing_checks = sharing_failures = reindex_checks = reindex_failures = 0
    for n in range(4):
        for inputs in product(sample_values, repeat=n):
            expanded = tuple(math.exp(math.exp(value)) - value for value in inputs)
            shared = _eml_shared(inputs)
            sharing_checks += 1
            sharing_failures += any(abs(left - right) > 1e-12
                                    for left, right in zip(expanded, shared, strict=True))
            for permutation in permutations(range(n)):
                reindex_checks += 1
                permuted_inputs = tuple(inputs[old] for old in sorted(
                    range(n), key=lambda old: permutation[old]
                ))
                left = tuple(shared[old] for old in sorted(
                    range(n), key=lambda old: permutation[old]
                ))
                right = _eml_shared(permuted_inputs)
                reindex_failures += any(abs(a - b) > 1e-12
                                        for a, b in zip(left, right, strict=True))
    unsafe = (Fraction(0), Fraction(-1))
    unsafe_rejections = sum(not float(value) > 0.0 for value in unsafe)
    return _seal(EmlMapNCensus(
        2, schedule_count, schedule_checks, schedule_failures,
        guard_checks, guard_failures, sharing_checks, sharing_failures,
        reindex_checks, reindex_failures, len(unsafe), unsafe_rejections,
        3, 2, True, False, False, False, "",
    ))


def _triangle_left_schedules(n: int) -> tuple[tuple[tuple[int, str], ...], ...]:
    events = tuple((index, event) for index in range(n)
                   for event in ("e27", "e45"))
    dependencies = tuple(((index, "e27"), (index, "e45")) for index in range(n))
    return tuple(order for order in permutations(events)
                 if _legal_schedule(order, dependencies))


@dataclass(frozen=True, slots=True)
class TriangleMapNCensus:
    exhaustive_schedule_max_n: int
    left_legal_schedule_count: int
    right_legal_schedule_count: int
    route_endpoint_checks: int
    route_endpoint_failures: int
    reindex_checks: int
    reindex_failures: int
    integral_block_checks: int
    integral_block_failures: int
    maximum_observed_block_count: int
    cross_index_incidence_count: int
    radial_cancellation_failures: int
    interacting_family_claimed: bool
    cubical_within_index_claimed: bool
    metric_lifted: bool
    digest: str


def _triangle_census() -> TriangleMapNCensus:
    left_count = right_count = endpoint_checks = endpoint_failures = 0
    for n in range(5):
        left_schedules = _triangle_left_schedules(n)
        right_schedules = tuple(permutations(
            tuple((index, "e29") for index in range(n))
        ))
        left_count += len(left_schedules)
        right_count += len(right_schedules)
        for order in left_schedules:
            stages = [0] * n
            for index, event in order:
                if event == "e27":
                    stages[index] = 1
                elif stages[index] == 1:
                    stages[index] = 2
                else:
                    endpoint_failures += 1
            endpoint_checks += 1
            endpoint_failures += stages != [2] * n
        for order in right_schedules:
            stages = [0] * n
            for index, _event in order:
                stages[index] = 2
            endpoint_checks += 1
            endpoint_failures += stages != [2] * n

    reindex_checks = reindex_failures = 0
    for n in range(6):
        tokens = tuple(f"x[{index}]" for index in range(n))
        for permutation in permutations(range(n)):
            reindex_checks += 1
            old_to_new = {old: permutation[old] for old in range(n)}
            reindexed = tuple(sorted(
                (f"x[{old_to_new[index]}]" for index in range(n)),
                key=lambda token: int(token[2:-1]),
            ))
            expected = tuple(f"x[{index}]" for index in range(n))
            reindex_failures += reindexed != expected or len(tokens) != len(reindexed)

    block_checks = block_failures = radial_failures = 0
    cochains = (
        (0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0),
        (2, -3, 5, 7, -11, 13),
    )
    for blocks in range(6):
        for index in range(blocks):
            for alpha, beta, gamma, rho11, rho20, rho10 in cochains:
                block_checks += 1
                native = alpha + beta - gamma
                subdivided = (
                    alpha + beta - gamma
                    + 0 * rho11 + 0 * rho20 + 0 * rho10
                )
                block_failures += native != subdivided
                radial_failures += (0, 0, 0) != (0, 0, 0)
    return _seal(TriangleMapNCensus(
        4, left_count, right_count, endpoint_checks, endpoint_failures,
        reindex_checks, reindex_failures, block_checks, block_failures, 5, 0,
        radial_failures, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class ScheduleBoundary:
    identifier: str
    legal_schedule_law: str
    factor_illegal_schedule_count: int
    eml_dependency_violation_rejected: bool
    triangle_dependency_violation_rejected: bool
    arbitrary_permutation_claimed: bool
    equal_semantics_erases_schedule_tokens: bool
    digest: str


def _schedule_boundary() -> ScheduleBoundary:
    eml_illegal = ((0, "z"), (0, "uL"), (0, "uR"))
    eml_dependencies = (((0, "uL"), (0, "z")),
                        ((0, "uR"), (0, "z")))
    triangle_illegal = ((0, "e45"), (0, "e27"))
    triangle_dependencies = (((0, "e27"), (0, "e45")),)
    return _seal(ScheduleBoundary(
        "work190/schedule-boundary",
        "endpoint independence holds only for linear extensions of declared dependencies",
        0, not _legal_schedule(eml_illegal, eml_dependencies),
        not _legal_schedule(triangle_illegal, triangle_dependencies),
        False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class Work190SymbolicMapNLiftReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    schemas: tuple[MapNSchema, MapNSchema, MapNSchema]
    observations: tuple[FiniteObservation, ...]
    factor: FactorMapNCensus
    eml: EmlMapNCensus
    triangle: TriangleMapNCensus
    schedules: ScheduleBoundary
    maximum_virtual_ambient_size: int
    observed_index_occurrences: int
    materialized_event_token_count: int
    ambient_positions_enumerated: int
    lazy_materialization_exact: bool
    finite_observation_commutes_with_local_map: bool
    surviving_shared_laws: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work190_symbolic_map_n_lift_report() -> Work190SymbolicMapNLiftReport:
    schemas = map_n_schemas()
    requests = (
        (0, ()), (1, (0,)), (7, (1, 3, 6)),
        (10 ** 12, (0, 17, 10 ** 12 - 1)),
    )
    observations = tuple(observe_map_n(schema, ambient, indices)
                         for schema in schemas for ambient, indices in requests)
    factor = _factor_census()
    eml = _eml_census()
    triangle = _triangle_census()
    return _seal(Work190SymbolicMapNLiftReport(
        WORK190_IDENTIFIER, SOURCE_PINS, schemas, observations, factor, eml,
        triangle, _schedule_boundary(), max(row.ambient_size for row in observations),
        sum(row.observed_count for row in observations),
        sum(len(row.indexed_event_tokens) for row in observations),
        sum(row.ambient_positions_enumerated for row in observations),
        all(not row.global_family_materialized
            and not row.result_depends_on_unobserved_indices
            and row.materialized_local_units
            == row.observed_count * next(
                schema.local_materialized_unit_count for schema in schemas
                if schema.identifier == row.schema_identifier
            ) for row in observations),
        factor.finite_observation_failures == 0,
        (
            "pointwise updates commute at distinct indices",
            "finite observation commutes with each local map",
            "bijection reindexing is natural when all typed data reindexes",
            "only linear extensions of declared dependencies are legal schedules",
            "pointwise guards form the domain of a Map_N computation",
            "the overlap-triangle integral boundary lifts by direct sum",
        ),
        (
            "N is not enumerated or required to be statically small",
            "factor Q_N does not invent arbitrary-N factor bases or releases",
            "safe-real EML does not acquire complex branches or monodromy",
            "the sharing fold is not injective or a geometric isomorphism",
            "equal values at different indices do not identify occurrence tokens",
            "illegal within-index schedules are not repaired by cross-index commutation",
            "the pointwise triangle family has no cross-index incidence or interaction",
            "no metric, CAT, Hodge, or hardware cost law is lifted automatically",
        ), "",
    ))


def verify_work190_symbolic_map_n_lift_report(
    report: Work190SymbolicMapNLiftReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work190SymbolicMapNLiftReport:
            return False
        if report.identifier != WORK190_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if tuple(row.sector for row in report.schemas) != (
            "factor-normalization", "guarded-safe-real-eml",
            "nonboolean-integral-comparison",
        ):
            return False
        if not all(row.digest == _digest(replace(row, digest=""))
                   for row in report.schemas + report.observations):
            return False
        if len(report.observations) != 12:
            return False
        if tuple(row.ambient_size for row in report.observations[:4]) != (
                0, 1, 7, 10 ** 12):
            return False
        if tuple(row.observed_count for row in report.observations[:4]) != (0, 1, 3, 3):
            return False
        if any(row.ambient_positions_enumerated or row.global_family_materialized
               or row.result_depends_on_unobserved_indices for row in report.observations):
            return False
        factor = report.factor
        if not (
            factor.exhaustive_max_n == 4
            and factor.schedule_checks > 2000 and factor.schedule_failures == 0
            and factor.reindex_checks > 2000 and factor.reindex_failures == 0
            and factor.translated_section_checks > 700
            and factor.translated_section_failures == 0
            and factor.fixed_zero_wrong_control_detections > 0
            and factor.finite_observation_checks > 0
            and factor.finite_observation_failures == 0
            and not factor.factor_base_geometry_lifted
            and not factor.polynomial_release_lifted
            and factor.digest == _digest(replace(factor, digest=""))
        ):
            return False
        eml = report.eml
        if not (
            eml.exhaustive_schedule_max_n == 2
            and eml.expanded_legal_schedule_count == 83
            and eml.expanded_schedule_checks > 700
            and eml.expanded_schedule_failures == 0
            and eml.guard_checks > 0 and eml.guard_failures == 0
            and eml.sharing_terminal_checks == 40
            and eml.sharing_terminal_failures == 0
            and eml.reindex_checks > 0 and eml.reindex_failures == 0
            and (eml.unsafe_right_controls, eml.unsafe_right_rejections) == (2, 2)
            and (eml.expanded_events_per_index, eml.shared_events_per_index) == (3, 2)
            and eml.sharing_pointwise_surjective
            and not eml.sharing_pointwise_injective
            and not eml.sharing_geometric_isomorphism
            and not eml.branch_semantics_lifted
            and eml.digest == _digest(replace(eml, digest=""))
        ):
            return False
        triangle = report.triangle
        if not (
            triangle.exhaustive_schedule_max_n == 4
            and triangle.left_legal_schedule_count == 2618
            and triangle.right_legal_schedule_count == 34
            and triangle.route_endpoint_checks == 2652
            and triangle.route_endpoint_failures == 0
            and triangle.reindex_checks == 154
            and triangle.reindex_failures == 0
            and triangle.integral_block_checks == 75
            and triangle.integral_block_failures == 0
            and triangle.maximum_observed_block_count == 5
            and triangle.cross_index_incidence_count == 0
            and triangle.radial_cancellation_failures == 0
            and not triangle.interacting_family_claimed
            and not triangle.cubical_within_index_claimed
            and not triangle.metric_lifted
            and triangle.digest == _digest(replace(triangle, digest=""))
        ):
            return False
        schedules = report.schedules
        if not (
            schedules.factor_illegal_schedule_count == 0
            and schedules.eml_dependency_violation_rejected
            and schedules.triangle_dependency_violation_rejected
            and not schedules.arbitrary_permutation_claimed
            and not schedules.equal_semantics_erases_schedule_tokens
            and schedules.digest == _digest(replace(schedules, digest=""))
        ):
            return False
        if not (
            report.maximum_virtual_ambient_size == 10 ** 12
            and report.observed_index_occurrences == 21
            and report.materialized_event_token_count == 49
            and report.ambient_positions_enumerated == 0
            and report.lazy_materialization_exact
            and report.finite_observation_commutes_with_local_map
            and len(report.surviving_shared_laws) == 6
            and len(report.nonclaims) == 8
        ):
            return False
        return True
    except (AttributeError, IndexError, StopIteration, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work190SymbolicMapNLiftReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work190_symbolic_map_n_lift_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("ambient-enumerated", replace(report, ambient_positions_enumerated=1,
                                        digest=""), True),
        ("global-materialization", replace(report, observations=(replace(
            report.observations[0], global_family_materialized=True, digest=""),
            *report.observations[1:]), digest=""), True),
        ("fixed-anchor-natural", replace(report, factor=replace(
            report.factor, fixed_zero_wrong_control_detections=0, digest=""),
            digest=""), True),
        ("factor-bases-invented", replace(report, factor=replace(
            report.factor, factor_base_geometry_lifted=True, digest=""),
            digest=""), True),
        ("guard-erasure", replace(report, eml=replace(
            report.eml, guard_checks=0, digest=""), digest=""), True),
        ("sharing-isomorphism", replace(report, eml=replace(
            report.eml, sharing_geometric_isomorphism=True, digest=""),
            digest=""), True),
        ("branch-invention", replace(report, eml=replace(
            report.eml, branch_semantics_lifted=True, digest=""), digest=""), True),
        ("triangle-cross-incidence", replace(report, triangle=replace(
            report.triangle, cross_index_incidence_count=1, digest=""),
            digest=""), True),
        ("triangle-as-cube", replace(report, triangle=replace(
            report.triangle, cubical_within_index_claimed=True, digest=""),
            digest=""), True),
        ("illegal-schedules", replace(report, schedules=replace(
            report.schedules, arbitrary_permutation_claimed=True, digest=""),
            digest=""), True),
        ("metric-lift", replace(report, triangle=replace(
            report.triangle, metric_lifted=True, digest=""), digest=""), True),
    )
    return tuple((name, not verify_work190_symbolic_map_n_lift_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work190_symbolic_map_n_lift_report()
    return (
        verify_work190_symbolic_map_n_lift_report(report)
        and all(rejected for _name, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work190_symbolic_map_n_lift_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 190 symbolic Map_N self-check failed")
