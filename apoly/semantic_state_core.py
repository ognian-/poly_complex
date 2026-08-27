"""Work 182: local diamonds and finite semantic-state functors.

The executable theorem has two layers.

* Combinatorially, every two saturated paths in an interval of the ideal
  lattice of a finite poset are connected by swaps of adjacent incomparable
  events.
* Semantically, exact equality of the corresponding guarded local squares
  therefore makes the composite partial map depend only on its endpoints.

Guards and object types are part of equality.  The implementation does not
identify the sector-specific target categories used later in the campaign.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path
from typing import Callable, Iterable


__all__ = [
    "WORK182_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "Ideal", "Route", "FiniteDependency", "StateObject", "GuardedMap",
    "SemanticStateDiagram", "PosetCensus", "PositiveDiagramCensus",
    "CounterexampleCensus", "FormalSurface",
    "Work182SemanticStateCoreReport", "transitive_closure",
    "naturally_labelled_posets", "order_ideals", "enabled_events",
    "interval_routes", "route_neighbors", "route_graph_connected",
    "compose_guarded", "identity_guarded", "diagram_valid",
    "path_composite", "local_diamond_failures", "extension_failures",
    "functor_law_failures", "commuting_trace_diagram",
    "build_work182_semantic_state_core_report",
    "verify_work182_semantic_state_core_report", "focused_attacks",
    "self_check",
]


WORK182_IDENTIFIER = "Coh_poly/work182-semantic-state-core/v1"
EXPECTED_REPORT_DIGEST = "ed239ae53c4d700635cb9e1953e89a0cbef87c001096e20cdd62b6b984a7a849"
SOURCE_PINS = (
    (
        "apoly/semantic_state_charter.py",
        "55508c5b6377b424413fa2017be1289f365a5d572d76facf36af6644262cf543",
    ),
    (
        "env-lean/EnvLean/RouteCellCore.lean",
        "2fc5ccb61d332de9cc5693de4c823ec90ee4c430085196ac7aacc93a4a99e11c",
    ),
)


Ideal = tuple[int, ...]
Route = tuple[int, ...]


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


def transitive_closure(
    size: int, relation: Iterable[tuple[int, int]],
) -> tuple[tuple[int, int], ...]:
    """Return the strict transitive closure, rejecting cycles and bad labels."""

    if type(size) is not int or size < 0:
        raise ValueError("size must be a nonnegative integer")
    reach = [[False] * size for _ in range(size)]
    for lower, upper in relation:
        if (type(lower) is not int or type(upper) is not int
                or not 0 <= lower < size or not 0 <= upper < size):
            raise ValueError("relation endpoint outside event set")
        if lower == upper:
            raise ValueError("dependency relation must be strict")
        reach[lower][upper] = True
    for pivot in range(size):
        for lower in range(size):
            if reach[lower][pivot]:
                for upper in range(size):
                    reach[lower][upper] |= reach[pivot][upper]
    if any(reach[index][index] for index in range(size)):
        raise ValueError("dependency relation contains a cycle")
    return tuple(
        (lower, upper)
        for lower in range(size)
        for upper in range(size)
        if reach[lower][upper]
    )


@dataclass(frozen=True, slots=True)
class FiniteDependency:
    identifier: str
    events: tuple[str, ...]
    before: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        if not self.identifier or any(not event for event in self.events):
            raise ValueError("dependency identifiers must be nonempty")
        if len(set(self.events)) != len(self.events):
            raise ValueError("event occurrence tokens must be unique")
        if self.before != transitive_closure(len(self.events), self.before):
            raise ValueError("dependency relation must be transitively closed")

    @property
    def size(self) -> int:
        return len(self.events)


def naturally_labelled_posets(size: int) -> tuple[FiniteDependency, ...]:
    """All distinct closures whose displayed labels give a linear extension.

    Every finite poset is isomorphic to one represented here after choosing a
    linear extension; this is a finite isomorphism-class-complete screen, not
    an enumeration of every labelling.
    """

    if type(size) is not int or not 0 <= size <= 8:
        raise ValueError("screen size must lie between zero and eight")
    pairs = tuple(combinations(range(size), 2))
    closures: set[tuple[tuple[int, int], ...]] = set()
    for mask in range(1 << len(pairs)):
        relation = tuple(pair for bit, pair in enumerate(pairs) if mask >> bit & 1)
        closures.add(transitive_closure(size, relation))
    return tuple(
        FiniteDependency(
            f"natural-poset-{size}-{ordinal}",
            tuple(f"e{index}" for index in range(size)), relation,
        )
        for ordinal, relation in enumerate(sorted(closures))
    )


def _ideal_key(ideal: Ideal) -> tuple[int, Ideal]:
    return len(ideal), ideal


def _as_ideal(values: Iterable[int]) -> Ideal:
    result = tuple(sorted(values))
    if len(set(result)) != len(result):
        raise ValueError("ideal token list contains duplicates")
    return result


def is_ideal(dependency: FiniteDependency, ideal: Ideal) -> bool:
    if type(ideal) is not tuple or any(
        type(event) is not int or not 0 <= event < dependency.size
        for event in ideal
    ):
        return False
    if ideal != tuple(sorted(set(ideal))):
        return False
    chosen = set(ideal)
    return all(upper not in chosen or lower in chosen
               for lower, upper in dependency.before)


def order_ideals(dependency: FiniteDependency) -> tuple[Ideal, ...]:
    result = []
    for mask in range(1 << dependency.size):
        ideal = tuple(index for index in range(dependency.size) if mask >> index & 1)
        if is_ideal(dependency, ideal):
            result.append(ideal)
    return tuple(sorted(result, key=_ideal_key))


def enabled_events(
    dependency: FiniteDependency, ideal: Ideal, *, target: Ideal | None = None,
) -> tuple[int, ...]:
    if not is_ideal(dependency, ideal):
        raise ValueError("source is not an ideal")
    target = tuple(range(dependency.size)) if target is None else target
    if not is_ideal(dependency, target) or not set(ideal) <= set(target):
        raise ValueError("target must be an ideal containing the source")
    chosen = set(ideal)
    allowed = set(target)
    return tuple(
        event for event in range(dependency.size)
        if event in allowed and event not in chosen
        and all(lower in chosen for lower, upper in dependency.before
                if upper == event)
    )


def interval_routes(
    dependency: FiniteDependency, source: Ideal, target: Ideal,
) -> tuple[Route, ...]:
    """All saturated ideal paths, recorded by their event-occurrence words."""

    source = _as_ideal(source)
    target = _as_ideal(target)
    if not is_ideal(dependency, source) or not is_ideal(dependency, target):
        raise ValueError("route endpoints must be ideals")
    if not set(source) <= set(target):
        raise ValueError("route source must be contained in target")

    def visit(current: Ideal) -> tuple[Route, ...]:
        if current == target:
            return ((),)
        rows: list[Route] = []
        for event in enabled_events(dependency, current, target=target):
            next_ideal = _as_ideal((*current, event))
            rows.extend((event, *suffix) for suffix in visit(next_ideal))
        return tuple(rows)

    return visit(source)


def route_neighbors(routes: tuple[Route, ...]) -> tuple[tuple[int, ...], ...]:
    """Adjacency lists from valid adjacent swaps; route tokens are retained."""

    index = {route: ordinal for ordinal, route in enumerate(routes)}
    if len(index) != len(routes):
        raise ValueError("route occurrence tokens must be unique")
    rows = []
    for route in routes:
        neighbors = []
        for position in range(len(route) - 1):
            swapped = (
                route[:position] + (route[position + 1], route[position])
                + route[position + 2:]
            )
            if swapped in index:
                neighbors.append(index[swapped])
        rows.append(tuple(sorted(neighbors)))
    return tuple(rows)


def route_graph_connected(routes: tuple[Route, ...]) -> bool:
    if not routes:
        return False
    adjacency = route_neighbors(routes)
    seen = {0}
    frontier = [0]
    while frontier:
        current = frontier.pop()
        for neighbor in adjacency[current]:
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return len(seen) == len(routes)


@dataclass(frozen=True, slots=True)
class StateObject:
    ideal: Ideal
    type_token: str
    values: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class GuardedMap:
    source_type: str
    target_type: str
    table: tuple[tuple[int, int], ...]
    word: tuple[str, ...]

    @property
    def domain(self) -> tuple[int, ...]:
        return tuple(source for source, _ in self.table)


def _map_valid(mapping: GuardedMap) -> bool:
    return (
        type(mapping) is GuardedMap and bool(mapping.source_type)
        and bool(mapping.target_type)
        and tuple(sorted(mapping.table)) == mapping.table
        and len({source for source, _ in mapping.table}) == len(mapping.table)
        and all(type(source) is int and type(target) is int
                for source, target in mapping.table)
        and all(type(token) is str and token for token in mapping.word)
    )


def identity_guarded(state: StateObject) -> GuardedMap:
    return GuardedMap(
        state.type_token, state.type_token,
        tuple((value, value) for value in state.values), (),
    )


def compose_guarded(after: GuardedMap, before: GuardedMap) -> GuardedMap:
    """Compose partial maps, retaining the exact pullback guard/domain."""

    if not _map_valid(after) or not _map_valid(before):
        raise ValueError("cannot compose invalid maps")
    if before.target_type != after.source_type:
        raise TypeError("guarded-map object types do not compose")
    after_table = dict(after.table)
    table = tuple(
        (source, after_table[middle])
        for source, middle in before.table
        if middle in after_table
    )
    return GuardedMap(
        before.source_type, after.target_type, table,
        before.word + after.word,
    )


@dataclass(frozen=True, slots=True)
class SemanticStateDiagram:
    identifier: str
    dependency: FiniteDependency
    objects: tuple[StateObject, ...]
    updates: tuple[tuple[Ideal, int, GuardedMap], ...]


def _object_map(diagram: SemanticStateDiagram) -> dict[Ideal, StateObject]:
    return {row.ideal: row for row in diagram.objects}


def _update_map(
    diagram: SemanticStateDiagram,
) -> dict[tuple[Ideal, int], GuardedMap]:
    return {(ideal, event): arrow for ideal, event, arrow in diagram.updates}


def diagram_valid(diagram: SemanticStateDiagram) -> bool:
    try:
        if type(diagram) is not SemanticStateDiagram or not diagram.identifier:
            return False
        ideals = order_ideals(diagram.dependency)
        objects = _object_map(diagram)
        updates = _update_map(diagram)
        if len(objects) != len(diagram.objects) or tuple(sorted(
            objects, key=_ideal_key,
        )) != ideals:
            return False
        if len(updates) != len(diagram.updates):
            return False
        for ideal, state in objects.items():
            if state.ideal != ideal or not state.type_token:
                return False
            if tuple(sorted(set(state.values))) != state.values:
                return False
        expected = {
            (ideal, event)
            for ideal in ideals
            for event in enabled_events(diagram.dependency, ideal)
        }
        if set(updates) != expected:
            return False
        for (ideal, event), arrow in updates.items():
            target = _as_ideal((*ideal, event))
            if not _map_valid(arrow):
                return False
            if (arrow.source_type, arrow.target_type) != (
                objects[ideal].type_token, objects[target].type_token,
            ):
                return False
            if not set(arrow.domain) <= set(objects[ideal].values):
                return False
            if not set(dict(arrow.table).values()) <= set(objects[target].values):
                return False
            if arrow.word != (diagram.dependency.events[event],):
                return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def path_composite(
    diagram: SemanticStateDiagram, source: Ideal, route: Route,
) -> GuardedMap:
    if not diagram_valid(diagram):
        raise ValueError("invalid semantic-state diagram")
    objects = _object_map(diagram)
    updates = _update_map(diagram)
    current = _as_ideal(source)
    if current not in objects:
        raise ValueError("path source is absent")
    composite = identity_guarded(objects[current])
    for event in route:
        arrow = updates.get((current, event))
        if arrow is None:
            raise ValueError("word is not a saturated ideal path")
        composite = compose_guarded(arrow, composite)
        current = _as_ideal((*current, event))
    return composite


def _semantic_key(mapping: GuardedMap) -> tuple[object, ...]:
    """Equality key excluding provenance word but retaining types and guards."""

    return mapping.source_type, mapping.target_type, mapping.table


def local_diamond_failures(
    diagram: SemanticStateDiagram,
) -> tuple[tuple[Ideal, int, int], ...]:
    if not diagram_valid(diagram):
        raise ValueError("invalid semantic-state diagram")
    failures = []
    for ideal in order_ideals(diagram.dependency):
        enabled = enabled_events(diagram.dependency, ideal)
        for left, right in combinations(enabled, 2):
            left_then_right = path_composite(diagram, ideal, (left, right))
            right_then_left = path_composite(diagram, ideal, (right, left))
            if _semantic_key(left_then_right) != _semantic_key(right_then_left):
                failures.append((ideal, left, right))
    return tuple(failures)


def extension_failures(
    diagram: SemanticStateDiagram,
) -> tuple[tuple[Ideal, Ideal], ...]:
    if not diagram_valid(diagram):
        raise ValueError("invalid semantic-state diagram")
    failures = []
    ideals = order_ideals(diagram.dependency)
    for source in ideals:
        for target in ideals:
            if not set(source) <= set(target):
                continue
            routes = interval_routes(diagram.dependency, source, target)
            keys = {_semantic_key(path_composite(diagram, source, route))
                    for route in routes}
            if len(keys) != 1:
                failures.append((source, target))
    return tuple(failures)


def _canonical_interval_map(
    diagram: SemanticStateDiagram, source: Ideal, target: Ideal,
) -> GuardedMap:
    routes = interval_routes(diagram.dependency, source, target)
    if not routes:
        raise ValueError("empty ideal interval")
    return path_composite(diagram, source, min(routes))


def functor_law_failures(
    diagram: SemanticStateDiagram,
) -> tuple[tuple[Ideal, Ideal, Ideal], ...]:
    if not diagram_valid(diagram):
        raise ValueError("invalid semantic-state diagram")
    ideals = order_ideals(diagram.dependency)
    failures = []
    for source in ideals:
        for middle in ideals:
            if not set(source) <= set(middle):
                continue
            for target in ideals:
                if not set(middle) <= set(target):
                    continue
                direct = _canonical_interval_map(diagram, source, target)
                composite = compose_guarded(
                    _canonical_interval_map(diagram, middle, target),
                    _canonical_interval_map(diagram, source, middle),
                )
                if _semantic_key(direct) != _semantic_key(composite):
                    failures.append((source, middle, target))
    return tuple(failures)


def commuting_trace_diagram(
    dependency: FiniteDependency, *, modulus: int = 7,
) -> SemanticStateDiagram:
    """A nontrivial typed model: event ``e`` translates by ``e+1`` mod m."""

    if type(modulus) is not int or modulus < 2:
        raise ValueError("modulus must be at least two")
    ideals = order_ideals(dependency)
    objects = tuple(StateObject(
        ideal, f"{dependency.identifier}/state/{'-'.join(map(str, ideal)) or 'empty'}",
        tuple(range(modulus)),
    ) for ideal in ideals)
    object_map = {row.ideal: row for row in objects}
    updates = []
    for ideal in ideals:
        for event in enabled_events(dependency, ideal):
            target = _as_ideal((*ideal, event))
            updates.append((ideal, event, GuardedMap(
                object_map[ideal].type_token, object_map[target].type_token,
                tuple((value, (value + event + 1) % modulus)
                      for value in range(modulus)),
                (dependency.events[event],),
            )))
    return SemanticStateDiagram(
        f"{dependency.identifier}/commuting-trace-z{modulus}", dependency,
        objects, tuple(updates),
    )


def _broken_diamond_diagram() -> SemanticStateDiagram:
    dependency = FiniteDependency("broken-q2", ("a", "b"), ())
    base = commuting_trace_diagram(dependency, modulus=5)
    updates = list(base.updates)
    for index, (ideal, event, arrow) in enumerate(updates):
        if ideal == () and event == 1:
            updates[index] = (ideal, event, replace(
                arrow, table=tuple((value, 2 * value % 5) for value in range(5)),
            ))
        if ideal == (0,) and event == 1:
            updates[index] = (ideal, event, replace(
                arrow, table=tuple((value, 2 * value % 5) for value in range(5)),
            ))
    return replace(base, identifier="broken-q2/noncommuting", updates=tuple(updates))


def _guard_mismatch_diagram() -> SemanticStateDiagram:
    dependency = FiniteDependency("guard-q2", ("a", "b"), ())
    base = commuting_trace_diagram(dependency, modulus=5)
    updates = list(base.updates)
    for index, (ideal, event, arrow) in enumerate(updates):
        if ideal == (0,) and event == 1:
            updates[index] = (ideal, event, replace(
                arrow, table=arrow.table[1:],
            ))
    return replace(base, identifier="guard-q2/domain-mismatch", updates=tuple(updates))


def _common_domain_agreement(left: GuardedMap, right: GuardedMap) -> bool:
    left_table = dict(left.table)
    right_table = dict(right.table)
    common = set(left_table) & set(right_table)
    return bool(common) and all(left_table[value] == right_table[value] for value in common)


@dataclass(frozen=True, slots=True)
class PosetCensus:
    size: int
    natural_relation_count: int
    ideal_count_total: int
    interval_count: int
    route_occurrence_count: int
    adjacent_swap_edge_count: int
    disconnected_interval_count: int


@dataclass(frozen=True, slots=True)
class PositiveDiagramCensus:
    dimension: int
    ideal_count: int
    route_count: int
    local_diamond_count: int
    local_failure_count: int
    extension_failure_count: int
    functor_failure_count: int


@dataclass(frozen=True, slots=True)
class CounterexampleCensus:
    broken_diagram_valid: bool
    broken_local_failures: int
    broken_extension_failures: int
    guard_diagram_valid: bool
    guard_local_failures: int
    guard_extension_failures: int
    guard_common_domain_agrees: bool
    guard_exact_domains_differ: bool
    ill_typed_diagram_rejected: bool


@dataclass(frozen=True, slots=True)
class FormalSurface:
    path: str
    theorem_names: tuple[str, ...]
    proof_escape_tokens: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Work182SemanticStateCoreReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    poset_census: tuple[PosetCensus, ...]
    positive_diagrams: tuple[PositiveDiagramCensus, ...]
    counterexamples: CounterexampleCensus
    formal: FormalSurface
    theorem_statement: str
    converse_statement: str
    finite_screen_bound: int
    isomorphism_class_complete_through_bound: bool
    universal_target_claimed: bool
    proof_cell_inferred: bool
    nonclaims: tuple[str, ...]
    digest: str


def _poset_census(size: int) -> PosetCensus:
    relations = naturally_labelled_posets(size)
    ideal_total = interval_total = route_total = edge_total = disconnected = 0
    for dependency in relations:
        ideals = order_ideals(dependency)
        ideal_total += len(ideals)
        for source in ideals:
            for target in ideals:
                if not set(source) <= set(target):
                    continue
                routes = interval_routes(dependency, source, target)
                interval_total += 1
                route_total += len(routes)
                edge_total += sum(map(len, route_neighbors(routes))) // 2
                disconnected += not route_graph_connected(routes)
    return PosetCensus(
        size, len(relations), ideal_total, interval_total, route_total,
        edge_total, disconnected,
    )


def _positive_census(dimension: int) -> PositiveDiagramCensus:
    dependency = FiniteDependency(
        f"q{dimension}", tuple(f"axis-{index}" for index in range(dimension)), (),
    )
    diagram = commuting_trace_diagram(dependency)
    diamonds = sum(
        len(tuple(combinations(enabled_events(dependency, ideal), 2)))
        for ideal in order_ideals(dependency)
    )
    routes = interval_routes(dependency, (), tuple(range(dimension)))
    return PositiveDiagramCensus(
        dimension, len(order_ideals(dependency)), len(routes), diamonds,
        len(local_diamond_failures(diagram)), len(extension_failures(diagram)),
        len(functor_law_failures(diagram)),
    )


def _counterexamples() -> CounterexampleCensus:
    broken = _broken_diamond_diagram()
    guarded = _guard_mismatch_diagram()
    left = path_composite(guarded, (), (0, 1))
    right = path_composite(guarded, (), (1, 0))
    updates = list(guarded.updates)
    ideal, event, arrow = updates[0]
    updates[0] = (ideal, event, replace(arrow, target_type="wrong/type"))
    ill_typed = replace(guarded, identifier="ill-typed-q2", updates=tuple(updates))
    return CounterexampleCensus(
        diagram_valid(broken), len(local_diamond_failures(broken)),
        len(extension_failures(broken)), diagram_valid(guarded),
        len(local_diamond_failures(guarded)), len(extension_failures(guarded)),
        _common_domain_agreement(left, right), left.domain != right.domain,
        not diagram_valid(ill_typed),
    )


FORMAL_SURFACE = FormalSurface(
    "env-lean/EnvLean/SemanticStateCore.lean",
    (
        "applyRoute_swap", "applyRoute_perm", "routeIndependent",
        "functorSuppliesDiamond", "guardErasureNotInjective",
    ),
    ("sorry", "admit", "axiom", "unsafe", "native_decide", "sorryAx"),
)


def build_work182_semantic_state_core_report(
) -> Work182SemanticStateCoreReport:
    return _seal(Work182SemanticStateCoreReport(
        WORK182_IDENTIFIER, SOURCE_PINS,
        tuple(_poset_census(size) for size in range(6)),
        tuple(_positive_census(size) for size in range(6)),
        _counterexamples(), FORMAL_SURFACE,
        "exact local diamonds on typed guarded cover maps extend uniquely to endpoint maps on J(P)",
        "a functor on J(P) restricts to every enabled-pair diamond",
        5, True, False, False,
        (
            "the finite census is evidence for, not the proof of, the generic theorem",
            "sector-specific target categories remain distinct",
            "guards are part of partial-map equality",
            "local diamonds are required only for concurrently enabled events",
            "a commuting semantic square is not thereby a proof 2-cell",
            "no higher filler follows from the route graph",
            "no non-Boolean extension is constructed in Work 182",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work182_semantic_state_core_report(
    report: Work182SemanticStateCoreReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work182SemanticStateCoreReport:
            return False
        if report.identifier != WORK182_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS:
            return False
        if check_files and not _pins_valid():
            return False
        if tuple(row.size for row in report.poset_census) != tuple(range(6)):
            return False
        if any(row.disconnected_interval_count for row in report.poset_census):
            return False
        if tuple(row.dimension for row in report.positive_diagrams) != tuple(range(6)):
            return False
        if any(
            row.local_failure_count or row.extension_failure_count
            or row.functor_failure_count
            for row in report.positive_diagrams
        ):
            return False
        if tuple(row.ideal_count for row in report.positive_diagrams) != (
            1, 2, 4, 8, 16, 32,
        ):
            return False
        if tuple(row.route_count for row in report.positive_diagrams) != (
            1, 1, 2, 6, 24, 120,
        ):
            return False
        counter = report.counterexamples
        if not (counter.broken_diagram_valid and counter.broken_local_failures
                and counter.broken_extension_failures):
            return False
        if not (counter.guard_diagram_valid and counter.guard_local_failures
                and counter.guard_extension_failures
                and counter.guard_common_domain_agrees
                and counter.guard_exact_domains_differ
                and counter.ill_typed_diagram_rejected):
            return False
        if report.formal != FORMAL_SURFACE or report.finite_screen_bound != 5:
            return False
        if not report.isomorphism_class_complete_through_bound:
            return False
        if report.universal_target_claimed or report.proof_cell_inferred:
            return False
        if len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work182SemanticStateCoreReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work182_semantic_state_core_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("disconnected-interval", replace(
            report, poset_census=report.poset_census[:-1] + (
                replace(report.poset_census[-1], disconnected_interval_count=1),
            ), digest="",
        ), True),
        ("lost-route", replace(
            report, positive_diagrams=report.positive_diagrams[:-1] + (
                replace(report.positive_diagrams[-1], route_count=119),
            ), digest="",
        ), True),
        ("hidden-local-failure", replace(
            report, positive_diagrams=(replace(
                report.positive_diagrams[2], local_failure_count=1,
            ),) + report.positive_diagrams[1:], digest="",
        ), True),
        ("erased-guard-counterexample", replace(
            report, counterexamples=replace(
                report.counterexamples, guard_exact_domains_differ=False,
            ), digest="",
        ), True),
        ("accepted-type-error", replace(
            report, counterexamples=replace(
                report.counterexamples, ill_typed_diagram_rejected=False,
            ), digest="",
        ), True),
        ("universal-target", replace(report, universal_target_claimed=True, digest=""), True),
        ("proof-inference", replace(report, proof_cell_inferred=True, digest=""), True),
        ("inflated-bound", replace(report, finite_screen_bound=6, digest=""), True),
    )
    rows = []
    for name, candidate, reseal in mutations:
        candidate = _seal(candidate) if reseal else candidate
        rows.append((name, not verify_work182_semantic_state_core_report(
            candidate, check_files=False,
        )))
    return tuple(rows)


def self_check() -> bool:
    report = build_work182_semantic_state_core_report()
    return (
        verify_work182_semantic_state_core_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work182_semantic_state_core_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 182 semantic-state core self-check failed")
