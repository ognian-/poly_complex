"""Work 184: guarded safe-real EML semantic-state functors.

The expanded occurrence tree and shared DAG for

    u = E(x, 1),  z = E(u, u),  E(a,b) = exp(a) - log(b)

are realized as typed diagrams of partial valuations.  Rational input tokens,
occurrence-sensitive symbolic values, strict real-domain guards, and numeric
checks are retained.  Sharing is classified as a natural semantic fold over a
surjective noninjective monotone base map, not as a geometric isomorphism.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

from . import eml_safe_compiler as eml
from . import semantic_state_core as core


__all__ = [
    "WORK184_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "RATIONAL_INPUTS", "PartialValuation", "EmlSemanticFixture",
    "EmlFunctorCensus", "GuardCensus", "SharingFoldCensus",
    "EmlControlCensus", "Work184EmlSemanticStateReport",
    "expanded_dependency", "shared_dependency", "build_eml_fixture",
    "fold_ideal", "build_work184_eml_semantic_state_report",
    "verify_work184_eml_semantic_state_report", "focused_attacks",
    "self_check",
]


WORK184_IDENTIFIER = "Coh_poly/work184-eml-semantic-state/v1"
EXPECTED_REPORT_DIGEST = "44490f83fc9fb52004b69dfa9be4f54e7681ee9e299d0c4dc75f30b97f3b0353"
SOURCE_PINS = (
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
    (
        "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
    ),
    (
        "apoly/eml_safe_compiler.py",
        "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
    ),
)


RATIONAL_INPUTS = (
    Fraction(-2), Fraction(-1), Fraction(-1, 2), Fraction(0),
    Fraction(1, 2), Fraction(1), Fraction(2),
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


def expanded_dependency() -> core.FiniteDependency:
    return core.FiniteDependency(
        "work184/eml/expanded", ("uL", "uR", "z"), ((0, 2), (1, 2)),
    )


def shared_dependency() -> core.FiniteDependency:
    return core.FiniteDependency(
        "work184/eml/shared", ("u", "z"), ((0, 1),),
    )


def _fraction_token(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 \
        else f"{value.numerator}/{value.denominator}"


def _symbolic_u(value: Fraction) -> str:
    return f"exp({_fraction_token(value)})"


def _symbolic_z(value: Fraction) -> str:
    # The equality log(exp(x)) = x is guarded by x real and exp(x)>0.
    return f"exp(exp({_fraction_token(value)}))-({_fraction_token(value)})"


@dataclass(frozen=True, slots=True)
class PartialValuation:
    presentation: str
    ideal: core.Ideal
    code: int
    input_value: Fraction
    known_symbolic: tuple[tuple[str, str], ...]
    known_numeric: tuple[tuple[str, float], ...]
    proved_guards: tuple[str, ...]
    occurrence_tokens_retained: bool


@dataclass(frozen=True, slots=True)
class EmlSemanticFixture:
    presentation: str
    diagram: core.SemanticStateDiagram
    valuations: tuple[PartialValuation, ...]


def _valuation(
    presentation: str, ideal: core.Ideal, code: int, value: Fraction,
) -> PartialValuation:
    numeric_x = float(value)
    symbolic: list[tuple[str, str]] = [("x", _fraction_token(value))]
    numeric: list[tuple[str, float]] = [("x", numeric_x)]
    guards: list[str] = []
    u_value = math.exp(numeric_x)
    if presentation == "expanded":
        if 0 in ideal:
            symbolic.append(("uL", _symbolic_u(value)))
            numeric.append(("uL", u_value))
            guards.append("right(1)>0@uL")
        if 1 in ideal:
            symbolic.append(("uR", _symbolic_u(value)))
            numeric.append(("uR", u_value))
            guards.append("right(1)>0@uR")
        if 2 in ideal:
            symbolic.append(("z", _symbolic_z(value)))
            numeric.append(("z", math.exp(u_value) - math.log(u_value)))
            guards.append("right(uR)=exp(x)>0@z")
    elif presentation == "shared":
        if 0 in ideal:
            symbolic.append(("u", _symbolic_u(value)))
            numeric.append(("u", u_value))
            guards.append("right(1)>0@u")
        if 1 in ideal:
            symbolic.append(("z", _symbolic_z(value)))
            numeric.append(("z", math.exp(u_value) - math.log(u_value)))
            guards.append("right(u)=exp(x)>0@z")
    else:
        raise ValueError("unknown EML presentation")
    return PartialValuation(
        presentation, ideal, code, value, tuple(symbolic), tuple(numeric),
        tuple(guards), True,
    )


def _state_type(presentation: str, ideal: core.Ideal) -> str:
    suffix = "empty" if not ideal else "-".join(map(str, ideal))
    return f"work184/eml/{presentation}/valuation/{suffix}"


def build_eml_fixture(presentation: str) -> EmlSemanticFixture:
    if presentation == "expanded":
        dependency = expanded_dependency()
    elif presentation == "shared":
        dependency = shared_dependency()
    else:
        raise ValueError("presentation must be expanded or shared")
    ideals = core.order_ideals(dependency)
    objects = []
    valuations = []
    codes: dict[tuple[core.Ideal, int], int] = {}
    next_code = 0
    for ideal in ideals:
        values = []
        for input_index, value in enumerate(RATIONAL_INPUTS):
            code = next_code
            next_code += 1
            codes[(ideal, input_index)] = code
            values.append(code)
            valuations.append(_valuation(presentation, ideal, code, value))
        objects.append(core.StateObject(ideal, _state_type(presentation, ideal), tuple(values)))
    object_map = {row.ideal: row for row in objects}
    updates = []
    for ideal in ideals:
        for event in core.enabled_events(dependency, ideal):
            target = tuple(sorted((*ideal, event)))
            table = tuple(
                (codes[(ideal, input_index)], codes[(target, input_index)])
                for input_index in range(len(RATIONAL_INPUTS))
            )
            updates.append((ideal, event, core.GuardedMap(
                object_map[ideal].type_token, object_map[target].type_token,
                table, (dependency.events[event],),
            )))
    diagram = core.SemanticStateDiagram(
        f"work184/eml/{presentation}/semantic-state", dependency,
        tuple(objects), tuple(updates),
    )
    if not core.diagram_valid(diagram):
        raise AssertionError("constructed invalid EML semantic-state diagram")
    return EmlSemanticFixture(presentation, diagram, tuple(valuations))


def _valuation_map(fixture: EmlSemanticFixture) -> dict[int, PartialValuation]:
    return {row.code: row for row in fixture.valuations}


def _terminal_symbol(valuation: PartialValuation) -> str:
    return dict(valuation.known_symbolic)["z"]


def _terminal_numeric(valuation: PartialValuation) -> float:
    return dict(valuation.known_numeric)["z"]


def fold_ideal(source: core.Ideal) -> core.Ideal:
    if source not in core.order_ideals(expanded_dependency()):
        raise ValueError("source is not an expanded EML ideal")
    image = set()
    if 0 in source or 1 in source:
        image.add(0)
    if 2 in source:
        image.add(1)
    return tuple(sorted(image))


def _interval_map(
    diagram: core.SemanticStateDiagram, source: core.Ideal, target: core.Ideal,
) -> core.GuardedMap:
    route = min(core.interval_routes(diagram.dependency, source, target))
    return core.path_composite(diagram, source, route)


def _map_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


@dataclass(frozen=True, slots=True)
class EmlFunctorCensus:
    presentation: str
    object_count: int
    valuation_count: int
    cover_count: int
    local_diamond_count: int
    local_failure_count: int
    interval_count: int
    extension_failure_count: int
    composition_triple_count: int
    functor_failure_count: int
    route_count: int


@dataclass(frozen=True, slots=True)
class GuardCensus:
    rational_input_count: int
    input_tokens_exact: tuple[tuple[int, int], ...]
    partial_update_checks: int
    partial_update_failures: int
    positive_guard_checks: int
    positive_guard_failures: int
    symbolic_terminal_checks: int
    symbolic_terminal_failures: int
    numeric_terminal_checks: int
    numeric_terminal_failures: int
    maximum_numeric_difference: str
    compiler_evaluation_checks: int
    compiler_evaluation_failures: int
    undefined_right_controls: int
    undefined_right_rejections: int
    overflow_control_rejected: bool


@dataclass(frozen=True, slots=True)
class SharingFoldCensus:
    source_ideal_count: int
    target_ideal_count: int
    base_map_checks: int
    base_map_failures: int
    base_surjective: bool
    base_injective: bool
    base_fiber_sizes: tuple[int, ...]
    order_checks: int
    order_failures: int
    full_as_thin_functor: bool
    component_count: int
    component_value_checks: int
    component_value_failures: int
    component_bijection_failures: int
    naturality_squares: int
    naturality_failures: int
    source_route_count: int
    target_route_count: int
    folded_route_count: int
    collapsed_square_count: int
    total_state_source_count: int
    total_state_target_count: int
    total_state_image_count: int
    classification: str


@dataclass(frozen=True, slots=True)
class EmlControlCensus:
    sharing_is_geometric_isomorphism: bool
    sharing_preserves_boolean_cells: bool
    branch_aware_semantics_transferred: bool
    monodromy_transferred: bool
    unsafe_domain_totalized: bool
    event_occurrences_quotiented: bool


@dataclass(frozen=True, slots=True)
class Work184EmlSemanticStateReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    expanded: EmlFunctorCensus
    shared: EmlFunctorCensus
    guards: GuardCensus
    sharing: SharingFoldCensus
    controls: EmlControlCensus
    theorem_instances: tuple[str, ...]
    universal_target_claimed: bool
    global_elementary_equivalence_claimed: bool
    nonclaims: tuple[str, ...]
    digest: str


def _functor_census(fixture: EmlSemanticFixture) -> EmlFunctorCensus:
    diagram = fixture.diagram
    ideals = core.order_ideals(diagram.dependency)
    diamonds = sum(
        len(core.enabled_events(diagram.dependency, ideal))
        * (len(core.enabled_events(diagram.dependency, ideal)) - 1) // 2
        for ideal in ideals
    )
    intervals = sum(set(source) <= set(target) for source in ideals for target in ideals)
    triples = sum(
        set(source) <= set(middle) <= set(target)
        for source in ideals for middle in ideals for target in ideals
    )
    routes = core.interval_routes(diagram.dependency, (), ideals[-1])
    return EmlFunctorCensus(
        fixture.presentation, len(ideals), len(fixture.valuations),
        len(diagram.updates), diamonds, len(core.local_diamond_failures(diagram)),
        intervals, len(core.extension_failures(diagram)), triples,
        len(core.functor_law_failures(diagram)), len(routes),
    )


def _guard_census(
    expanded: EmlSemanticFixture, shared: EmlSemanticFixture,
) -> GuardCensus:
    partial_checks = partial_failures = guard_checks = guard_failures = 0
    for fixture in (expanded, shared):
        values = _valuation_map(fixture)
        for ideal, _event, arrow in fixture.diagram.updates:
            for source_code, target_code in arrow.table:
                source = values[source_code]
                target = values[target_code]
                partial_checks += 1
                partial_failures += not (
                    source.input_value == target.input_value
                    and set(source.known_symbolic) <= set(target.known_symbolic)
                    and len(target.known_symbolic) == len(source.known_symbolic) + 1
                )
                newly_proved = set(target.proved_guards) - set(source.proved_guards)
                guard_checks += 1
                guard_failures += len(newly_proved) != 1

    expanded_values = _valuation_map(expanded)
    shared_values = _valuation_map(shared)
    expanded_terminal = max(core.order_ideals(expanded.diagram.dependency), key=len)
    shared_terminal = max(core.order_ideals(shared.diagram.dependency), key=len)
    expanded_codes = next(row.values for row in expanded.diagram.objects
                          if row.ideal == expanded_terminal)
    shared_codes = next(row.values for row in shared.diagram.objects
                        if row.ideal == shared_terminal)
    symbolic_failures = numeric_failures = compiler_failures = 0
    differences = []

    x = eml.eml_variable("x")
    one = eml.eml_one()
    u_left = eml.eml(x, one)
    u_right = eml.eml(x, one)
    expanded_term = eml.eml(u_left, u_right)
    u_shared = eml.eml(x, one)
    shared_term = eml.eml(u_shared, u_shared)
    for index, value in enumerate(RATIONAL_INPUTS):
        left = expanded_values[expanded_codes[index]]
        right = shared_values[shared_codes[index]]
        symbolic_failures += _terminal_symbol(left) != _terminal_symbol(right)
        difference = abs(_terminal_numeric(left) - _terminal_numeric(right))
        differences.append(difference)
        numeric_failures += difference > 1.0e-12
        left_eval = eml.evaluate_eml(expanded_term, {"x": float(value)})
        right_eval = eml.evaluate_eml(shared_term, {"x": float(value)})
        compiler_failures += (
            left_eval.status is not eml.RealEvaluationStatus.DEFINED
            or right_eval.status is not eml.RealEvaluationStatus.DEFINED
            or left_eval.value is None or right_eval.value is None
            or abs(left_eval.value - _terminal_numeric(left)) > 1.0e-12
            or abs(right_eval.value - _terminal_numeric(right)) > 1.0e-12
        )
    raw = eml.eml(eml.eml_variable("x"), eml.eml_variable("y"))
    unsafe = (-1.0, 0.0)
    rejected = sum(
        eml.evaluate_eml(raw, {"x": 0.0, "y": value}).status
        is eml.RealEvaluationStatus.DOMAIN_UNDEFINED
        for value in unsafe
    )
    overflow = eml.evaluate_eml(eml.eml(x, one), {"x": 1000.0}).status \
        is eml.RealEvaluationStatus.NUMERIC_OVERFLOW
    return GuardCensus(
        len(RATIONAL_INPUTS), tuple((value.numerator, value.denominator)
                                    for value in RATIONAL_INPUTS),
        partial_checks, partial_failures, guard_checks, guard_failures,
        len(RATIONAL_INPUTS), symbolic_failures, len(RATIONAL_INPUTS),
        numeric_failures, f"{max(differences):.3e}",
        2 * len(RATIONAL_INPUTS), compiler_failures, len(unsafe), rejected,
        overflow,
    )


def _sharing_census(
    expanded: EmlSemanticFixture, shared: EmlSemanticFixture,
) -> SharingFoldCensus:
    source_ideals = core.order_ideals(expanded.diagram.dependency)
    target_ideals = core.order_ideals(shared.diagram.dependency)
    images = tuple(fold_ideal(ideal) for ideal in source_ideals)
    base_failures = sum(image not in target_ideals for image in images)
    fibers = tuple(sorted(images.count(ideal) for ideal in target_ideals))
    order_checks = order_failures = 0
    for source in source_ideals:
        for target in source_ideals:
            if set(source) <= set(target):
                order_checks += 1
                order_failures += not set(fold_ideal(source)) <= set(fold_ideal(target))

    # A thin functor is full only if every target comparison between two
    # images lifts for that exact source pair.  uL and uR provide a failure.
    full = all(
        not set(fold_ideal(left)) <= set(fold_ideal(right))
        or set(left) <= set(right)
        for left in source_ideals for right in source_ideals
    )

    source_values = _valuation_map(expanded)
    target_values = _valuation_map(shared)
    source_objects = {row.ideal: row for row in expanded.diagram.objects}
    target_objects = {row.ideal: row for row in shared.diagram.objects}
    components: dict[core.Ideal, core.GuardedMap] = {}
    value_checks = value_failures = bijection_failures = 0
    total_pairs = []
    image_pairs = set()
    for source_ideal in source_ideals:
        target_ideal = fold_ideal(source_ideal)
        source_codes = source_objects[source_ideal].values
        target_codes = target_objects[target_ideal].values
        table = tuple(zip(source_codes, target_codes, strict=True))
        component = core.GuardedMap(
            source_objects[source_ideal].type_token,
            target_objects[target_ideal].type_token, table,
            (f"share-{source_ideal}-to-{target_ideal}",),
        )
        components[source_ideal] = component
        bijection_failures += len(table) != len(set(dict(table).values()))
        for source_code, target_code in table:
            source_value = source_values[source_code]
            target_value = target_values[target_code]
            value_checks += 1
            source_symbolic = dict(source_value.known_symbolic)
            expected = {"x": source_symbolic["x"]}
            if "uL" in source_symbolic or "uR" in source_symbolic:
                expected["u"] = source_symbolic.get("uL", source_symbolic.get("uR"))
            if "z" in source_symbolic:
                expected["z"] = source_symbolic["z"]
            value_failures += expected != dict(target_value.known_symbolic)
            total_pairs.append((source_ideal, source_code))
            image_pairs.add((target_ideal, target_code))

    source_updates = {(ideal, event): arrow
                      for ideal, event, arrow in expanded.diagram.updates}
    squares = failures = 0
    for source_ideal in source_ideals:
        for event in core.enabled_events(expanded.diagram.dependency, source_ideal):
            after = tuple(sorted((*source_ideal, event)))
            target_source = fold_ideal(source_ideal)
            target_after = fold_ideal(after)
            target_arrow = _interval_map(shared.diagram, target_source, target_after)
            left = core.compose_guarded(components[after], source_updates[(source_ideal, event)])
            right = core.compose_guarded(target_arrow, components[source_ideal])
            squares += 1
            failures += _map_key(left) != _map_key(right)

    source_routes = core.interval_routes(
        expanded.diagram.dependency, (), max(source_ideals, key=len),
    )
    target_routes = core.interval_routes(
        shared.diagram.dependency, (), max(target_ideals, key=len),
    )
    event_map = {0: 0, 1: 0, 2: 1}
    folded_routes = set()
    for route in source_routes:
        active = set()
        folded = []
        for event in route:
            image = event_map[event]
            if image not in active:
                active.add(image)
                folded.append(image)
        folded_routes.add(tuple(folded))
    return SharingFoldCensus(
        len(source_ideals), len(target_ideals), len(images), base_failures,
        set(images) == set(target_ideals), len(set(images)) == len(images),
        fibers, order_checks, order_failures, full, len(components),
        value_checks, value_failures, bijection_failures, squares, failures,
        len(source_routes), len(target_routes), len(folded_routes), 1,
        len(total_pairs), sum(len(row.values) for row in shared.diagram.objects),
        len(image_pairs),
        "natural semantic fold over a surjective noninjective monotone base functor; not full and not an isomorphism",
    )


def build_work184_eml_semantic_state_report(
) -> Work184EmlSemanticStateReport:
    expanded = build_eml_fixture("expanded")
    shared = build_eml_fixture("shared")
    return _seal(Work184EmlSemanticStateReport(
        WORK184_IDENTIFIER, SOURCE_PINS, _functor_census(expanded),
        _functor_census(shared), _guard_census(expanded, shared),
        _sharing_census(expanded, shared), EmlControlCensus(
            False, False, False, False, False, False,
        ),
        (
            "guarded EML cover updates extend to semantic state functors",
            "expanded occurrence routes have equal guarded composites",
            "sharing is a natural semantic fold over a noninjective base functor",
            "terminal symbolic and safe-real evaluations descend through sharing",
        ), False, False,
        (
            "the seven rational inputs are a bounded exact-token screen",
            "safe-real guards do not encode complex branches or monodromy",
            "numeric overflow remains separate from log-domain validity",
            "sharing is not a geometric isomorphism or Boolean-cell map",
            "the non-full base functor is not asserted to be a categorical quotient",
            "occurrence tokens remain distinct even when symbolic values agree",
            "no complete equational theory of EML terms is claimed",
            "the EML target is not identified with the factor target",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work184_eml_semantic_state_report(
    report: Work184EmlSemanticStateReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work184EmlSemanticStateReport:
            return False
        if report.identifier != WORK184_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        expanded, shared = report.expanded, report.shared
        if (expanded.object_count, expanded.valuation_count, expanded.cover_count,
                expanded.local_diamond_count, expanded.interval_count,
                expanded.composition_triple_count, expanded.route_count) != (
                    5, 35, 5, 1, 14, 30, 2):
            return False
        if (shared.object_count, shared.valuation_count, shared.cover_count,
                shared.local_diamond_count, shared.interval_count,
                shared.composition_triple_count, shared.route_count) != (
                    3, 21, 2, 0, 6, 10, 1):
            return False
        if any((expanded.local_failure_count, expanded.extension_failure_count,
                expanded.functor_failure_count, shared.local_failure_count,
                shared.extension_failure_count, shared.functor_failure_count)):
            return False
        guards = report.guards
        if (guards.rational_input_count, guards.partial_update_checks,
                guards.partial_update_failures, guards.positive_guard_checks,
                guards.positive_guard_failures, guards.symbolic_terminal_checks,
                guards.symbolic_terminal_failures, guards.numeric_terminal_checks,
                guards.numeric_terminal_failures, guards.maximum_numeric_difference,
                guards.compiler_evaluation_checks, guards.compiler_evaluation_failures,
                guards.undefined_right_controls, guards.undefined_right_rejections,
                guards.overflow_control_rejected) != (
                    7, 49, 0, 49, 0, 7, 0, 7, 0, "0.000e+00",
                    14, 0, 2, 2, True):
            return False
        sharing = report.sharing
        if (sharing.source_ideal_count, sharing.target_ideal_count,
                sharing.base_map_checks, sharing.base_map_failures,
                sharing.base_surjective, sharing.base_injective,
                sharing.base_fiber_sizes, sharing.order_checks,
                sharing.order_failures, sharing.full_as_thin_functor) != (
                    5, 3, 5, 0, True, False, (1, 1, 3), 14, 0, False):
            return False
        if (sharing.component_count, sharing.component_value_checks,
                sharing.component_value_failures,
                sharing.component_bijection_failures, sharing.naturality_squares,
                sharing.naturality_failures, sharing.source_route_count,
                sharing.target_route_count, sharing.folded_route_count,
                sharing.collapsed_square_count,
                sharing.total_state_source_count, sharing.total_state_target_count,
                sharing.total_state_image_count) != (
                    5, 35, 0, 0, 5, 0, 2, 1, 1, 1, 35, 21, 21):
            return False
        if not sharing.classification.startswith("natural semantic fold"):
            return False
        if any(asdict(report.controls).values()):
            return False
        if report.universal_target_claimed or report.global_elementary_equivalence_claimed:
            return False
        if len(report.theorem_instances) != 4 or len(report.nonclaims) != 8:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work184EmlSemanticStateReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work184_eml_semantic_state_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("erased-guard", replace(report, guards=replace(
            report.guards, positive_guard_checks=0), digest=""), True),
        ("hidden-undefined-input", replace(report, guards=replace(
            report.guards, undefined_right_rejections=1), digest=""), True),
        ("route-collapse", replace(report, expanded=replace(
            report.expanded, route_count=1), digest=""), True),
        ("sharing-injective", replace(report, sharing=replace(
            report.sharing, base_injective=True), digest=""), True),
        ("sharing-isomorphism", replace(report, controls=replace(
            report.controls, sharing_is_geometric_isomorphism=True), digest=""), True),
        ("sharing-cell-preserving", replace(report, controls=replace(
            report.controls, sharing_preserves_boolean_cells=True), digest=""), True),
        ("branch-overclaim", replace(report, controls=replace(
            report.controls, branch_aware_semantics_transferred=True), digest=""), True),
        ("occurrence-erasure", replace(report, controls=replace(
            report.controls, event_occurrences_quotiented=True), digest=""), True),
        ("global-equational-overclaim", replace(
            report, global_elementary_equivalence_claimed=True, digest=""), True),
        ("universal-target", replace(report, universal_target_claimed=True, digest=""), True),
    )
    return tuple((name, not verify_work184_eml_semantic_state_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work184_eml_semantic_state_report()
    return (
        verify_work184_eml_semantic_state_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work184_eml_semantic_state_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 184 EML semantic-state self-check failed")
