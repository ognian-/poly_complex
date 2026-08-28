"""Work 194: finite displayed totalizations of semantic-state diagrams.

For a total finite semantic-state functor ``X : J(P) -> FinSet``, the
displayed totalization has objects ``(I, x)`` and one arrow

    (I, x) -> (J, X(I <= J)(x))

for every ideal inclusion ``I <= J``.  This module constructs that object
literally for the frozen Work-183 factor and Work-184 EML fixtures.  It also
checks three induced maps: factor translation, factor reindexing, and the
expanded-to-shared EML fold.  The construction is deliberately bounded and
does not identify arbitrary computational complexes with categories of
elements.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
from typing import Callable

from . import eml_semantic_state as w184
from . import factor_semantic_state as w183
from . import semantic_state_core as core


__all__ = [
    "WORK194_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "DisplayedPoint", "DisplayedArrow", "LiftedDiamond",
    "DisplayedTotalization", "TotalizationCensus", "TotalizationMapCensus",
    "TotalizationControlCensus", "Work194DisplayedTotalizationReport",
    "build_totalization", "build_work194_displayed_totalization_report",
    "verify_work194_displayed_totalization_report", "focused_attacks",
    "self_check",
]


WORK194_IDENTIFIER = "Coh_poly/work194-displayed-state-totalization/v1"
EXPECTED_REPORT_DIGEST = "947be04cd1d6d7e9075e028c1ca5eadbcdc4f7915ef25184ce4960f6fe324153"
SOURCE_PINS = (
    (
        "apoly/interaction_atlas_charter.py",
        "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4",
    ),
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
    (
        "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
    ),
    (
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
    ),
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


@dataclass(frozen=True, slots=True, order=True)
class DisplayedPoint:
    ideal: core.Ideal
    state: int
    state_type: str


@dataclass(frozen=True, slots=True)
class DisplayedArrow:
    source: DisplayedPoint
    target: DisplayedPoint
    source_ideal: core.Ideal
    target_ideal: core.Ideal
    chosen_route: core.Route


@dataclass(frozen=True, slots=True)
class LiftedDiamond:
    source: DisplayedPoint
    left_event: int
    right_event: int
    left_corner: DisplayedPoint
    right_corner: DisplayedPoint
    target: DisplayedPoint


@dataclass(frozen=True, slots=True)
class DisplayedTotalization:
    identifier: str
    diagram_identifier: str
    points: tuple[DisplayedPoint, ...]
    arrows: tuple[DisplayedArrow, ...]
    cover_arrows: tuple[DisplayedArrow, ...]
    diamonds: tuple[LiftedDiamond, ...]


def _objects(diagram: core.SemanticStateDiagram) -> dict[core.Ideal, core.StateObject]:
    return {row.ideal: row for row in diagram.objects}


def _updates(
    diagram: core.SemanticStateDiagram,
) -> dict[tuple[core.Ideal, int], core.GuardedMap]:
    return {(ideal, event): arrow for ideal, event, arrow in diagram.updates}


def _interval_map(
    diagram: core.SemanticStateDiagram, source: core.Ideal, target: core.Ideal,
) -> core.GuardedMap:
    if source == target:
        return core.identity_guarded(_objects(diagram)[source])
    route = min(core.interval_routes(diagram.dependency, source, target))
    return core.path_composite(diagram, source, route)


def _assert_total(diagram: core.SemanticStateDiagram) -> None:
    if not core.diagram_valid(diagram):
        raise ValueError("displayed totalization requires a valid state diagram")
    objects = _objects(diagram)
    for ideal, _event, arrow in diagram.updates:
        if tuple(sorted(arrow.domain)) != objects[ideal].values:
            raise ValueError("displayed totalization requires total cover updates")


def build_totalization(
    diagram: core.SemanticStateDiagram, *, identifier: str,
) -> DisplayedTotalization:
    """Build the finite category-of-elements presentation of ``diagram``."""

    _assert_total(diagram)
    ideals = core.order_ideals(diagram.dependency)
    objects = _objects(diagram)
    updates = _updates(diagram)
    point_map = {
        (ideal, state): DisplayedPoint(ideal, state, objects[ideal].type_token)
        for ideal in ideals for state in objects[ideal].values
    }
    arrows: list[DisplayedArrow] = []
    covers: list[DisplayedArrow] = []
    for source in ideals:
        for target in ideals:
            if not set(source) <= set(target):
                continue
            mapping = _interval_map(diagram, source, target)
            table = dict(mapping.table)
            if set(table) != set(objects[source].values):
                raise AssertionError("interval map unexpectedly became partial")
            route = () if source == target else min(
                core.interval_routes(diagram.dependency, source, target)
            )
            for state in objects[source].values:
                row = DisplayedArrow(
                    point_map[(source, state)], point_map[(target, table[state])],
                    source, target, route,
                )
                arrows.append(row)
                if len(target) == len(source) + 1:
                    covers.append(row)

    diamonds: list[LiftedDiamond] = []
    for ideal in ideals:
        enabled = core.enabled_events(diagram.dependency, ideal)
        for offset, left in enumerate(enabled):
            for right in enabled[offset + 1:]:
                left_ideal = tuple(sorted((*ideal, left)))
                right_ideal = tuple(sorted((*ideal, right)))
                target_ideal = tuple(sorted((*ideal, left, right)))
                left_first = dict(updates[(ideal, left)].table)
                right_first = dict(updates[(ideal, right)].table)
                after_left = dict(updates[(left_ideal, right)].table)
                after_right = dict(updates[(right_ideal, left)].table)
                for state in objects[ideal].values:
                    left_state = left_first[state]
                    right_state = right_first[state]
                    target_left = after_left[left_state]
                    target_right = after_right[right_state]
                    if target_left != target_right:
                        raise AssertionError("noncommuting square entered totalization")
                    diamonds.append(LiftedDiamond(
                        point_map[(ideal, state)], left, right,
                        point_map[(left_ideal, left_state)],
                        point_map[(right_ideal, right_state)],
                        point_map[(target_ideal, target_left)],
                    ))
    return DisplayedTotalization(
        identifier, diagram.identifier,
        tuple(sorted(point_map.values())), tuple(arrows), tuple(covers),
        tuple(diamonds),
    )


def _point_key(point: DisplayedPoint) -> tuple[core.Ideal, int]:
    return point.ideal, point.state


def _arrow_key(
    arrow: DisplayedArrow,
) -> tuple[tuple[core.Ideal, int], tuple[core.Ideal, int]]:
    return _point_key(arrow.source), _point_key(arrow.target)


def _components(total: DisplayedTotalization) -> tuple[int, ...]:
    adjacency = {_point_key(point): set() for point in total.points}
    for arrow in total.cover_arrows:
        source = _point_key(arrow.source)
        target = _point_key(arrow.target)
        adjacency[source].add(target)
        adjacency[target].add(source)
    sizes = []
    unseen = set(adjacency)
    while unseen:
        start = min(unseen)
        seen = {start}
        frontier = [start]
        while frontier:
            current = frontier.pop()
            for neighbor in adjacency[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    frontier.append(neighbor)
        unseen -= seen
        sizes.append(len(seen))
    return tuple(sorted(sizes))


def _complete_route_lifts(diagram: core.SemanticStateDiagram) -> tuple[tuple[int, core.Route, int], ...]:
    objects = _objects(diagram)
    ideals = core.order_ideals(diagram.dependency)
    source = ideals[0]
    target = ideals[-1]
    rows = []
    for route in core.interval_routes(diagram.dependency, source, target):
        table = dict(core.path_composite(diagram, source, route).table)
        for state in objects[source].values:
            rows.append((state, route, table[state]))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TotalizationCensus:
    presentation: str
    base_object_count: int
    base_arrow_count: int
    displayed_object_count: int
    displayed_arrow_count: int
    displayed_nonidentity_arrow_count: int
    displayed_cover_count: int
    unique_cover_lift_failures: int
    unique_interval_lift_failures: int
    complete_base_route_count: int
    complete_route_lift_count: int
    route_endpoint_disagreements: int
    base_diamond_count: int
    lifted_diamond_count: int
    lifted_diamond_failures: int
    undirected_component_sizes: tuple[int, ...]
    projection_discrete_opfibration_on_fixture: bool


def _totalization_census(
    presentation: str, diagram: core.SemanticStateDiagram,
    total: DisplayedTotalization,
) -> TotalizationCensus:
    ideals = core.order_ideals(diagram.dependency)
    objects = _objects(diagram)
    comparable = tuple(
        (source, target) for source in ideals for target in ideals
        if set(source) <= set(target)
    )
    expected_covers = sum(
        len(objects[ideal].values)
        for ideal in ideals
        for _event in core.enabled_events(diagram.dependency, ideal)
    )
    expected_intervals = sum(
        len(objects[source].values) for source, _target in comparable
    )
    cover_failures = expected_covers - len(total.cover_arrows)
    interval_failures = expected_intervals - len(total.arrows)
    route_lifts = _complete_route_lifts(diagram)
    by_state: dict[int, set[int]] = {}
    for state, _route, endpoint in route_lifts:
        by_state.setdefault(state, set()).add(endpoint)
    endpoint_disagreements = sum(len(values) != 1 for values in by_state.values())
    base_diamonds = sum(
        len(core.enabled_events(diagram.dependency, ideal))
        * (len(core.enabled_events(diagram.dependency, ideal)) - 1) // 2
        for ideal in ideals
    )
    expected_diamonds = sum(
        len(objects[ideal].values)
        * len(core.enabled_events(diagram.dependency, ideal))
        * (len(core.enabled_events(diagram.dependency, ideal)) - 1) // 2
        for ideal in ideals
    )
    diamond_failures = expected_diamonds - len(total.diamonds)
    return TotalizationCensus(
        presentation, len(ideals), len(comparable), len(total.points),
        len(total.arrows), len(total.arrows) - len(total.points),
        len(total.cover_arrows), cover_failures, interval_failures,
        len(core.interval_routes(diagram.dependency, ideals[0], ideals[-1])),
        len(route_lifts), endpoint_disagreements, base_diamonds,
        len(total.diamonds), diamond_failures, _components(total),
        not cover_failures and not interval_failures,
    )


def _permuted_tuple(values: tuple[object, ...], permutation: tuple[int, ...]) -> tuple[object, ...]:
    result: list[object | None] = [None] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    if any(value is None for value in result):
        raise ValueError("invalid permutation")
    return tuple(result)


def _eml_fold_components(
    source: core.SemanticStateDiagram, target: core.SemanticStateDiagram,
) -> dict[core.Ideal, tuple[core.Ideal, core.GuardedMap]]:
    source_objects = _objects(source)
    target_objects = _objects(target)
    result = {}
    for ideal, source_object in source_objects.items():
        image = w184.fold_ideal(ideal)
        target_object = target_objects[image]
        result[ideal] = (image, core.GuardedMap(
            source_object.type_token, target_object.type_token,
            tuple(zip(source_object.values, target_object.values, strict=True)),
            (f"share-{ideal}-to-{image}",),
        ))
    return result


@dataclass(frozen=True, slots=True)
class TotalizationMapCensus:
    identifier: str
    source_base_objects: int
    target_base_objects: int
    base_image_objects: int
    base_injective: bool
    base_surjective: bool
    component_count: int
    naturality_square_count: int
    naturality_failures: int
    source_objects: int
    target_objects: int
    object_image_count: int
    object_injective: bool
    object_surjective: bool
    maximum_object_fiber: int
    source_arrows: int
    target_arrows: int
    arrow_image_count: int
    arrow_injective: bool
    arrow_surjective: bool
    maximum_arrow_fiber: int
    faithful: bool
    full: bool
    source_route_lifts: int
    target_route_lifts: int
    route_image_count: int
    maximum_route_fiber: int
    source_lifted_diamonds: int
    nondegenerate_diamond_images: int
    collapsed_diamond_images: int
    totalization_isomorphism: bool


def _map_census(
    identifier: str,
    source_diagram: core.SemanticStateDiagram,
    target_diagram: core.SemanticStateDiagram,
    source_total: DisplayedTotalization,
    target_total: DisplayedTotalization,
    components: dict[core.Ideal, tuple[core.Ideal, core.GuardedMap]],
) -> TotalizationMapCensus:
    source_ideals = core.order_ideals(source_diagram.dependency)
    target_ideals = core.order_ideals(target_diagram.dependency)
    base_images = tuple(components[ideal][0] for ideal in source_ideals)
    source_updates = _updates(source_diagram)
    target_objects = _objects(target_diagram)

    point_image: dict[tuple[core.Ideal, int], tuple[core.Ideal, int]] = {}
    for source_ideal, (target_ideal, mapping) in components.items():
        for source_state, target_state in mapping.table:
            point_image[(source_ideal, source_state)] = (target_ideal, target_state)

    naturality_checks = naturality_failures = 0
    for source_ideal in source_ideals:
        for event in core.enabled_events(source_diagram.dependency, source_ideal):
            target_source = components[source_ideal][0]
            source_after = tuple(sorted((*source_ideal, event)))
            target_after = components[source_after][0]
            left_component = components[source_after][1]
            source_cover = source_updates[(source_ideal, event)]
            target_interval = _interval_map(target_diagram, target_source, target_after)
            left = core.compose_guarded(left_component, source_cover)
            right = core.compose_guarded(target_interval, components[source_ideal][1])
            naturality_checks += 1
            naturality_failures += (
                left.source_type != right.source_type
                or left.target_type != right.target_type
                or left.table != right.table
            )

    target_arrow_keys = {_arrow_key(row) for row in target_total.arrows}
    arrow_images = []
    arrow_failures = 0
    for arrow in source_total.arrows:
        image = (point_image[_point_key(arrow.source)], point_image[_point_key(arrow.target)])
        arrow_images.append(image)
        arrow_failures += image not in target_arrow_keys
    if arrow_failures:
        raise AssertionError("natural components did not induce a totalization functor")

    point_values = tuple(point_image.values())
    point_fibers = tuple(point_values.count(value) for value in set(point_values))
    arrow_fibers = tuple(arrow_images.count(value) for value in set(arrow_images))

    source_arrow_keys = {_arrow_key(row) for row in source_total.arrows}
    faithful = full = True
    for left in source_total.points:
        for right in source_total.points:
            source_has = (_point_key(left), _point_key(right)) in source_arrow_keys
            target_has = (point_image[_point_key(left)], point_image[_point_key(right)]) \
                in target_arrow_keys
            faithful &= not source_has or target_has
            full &= not target_has or source_has

    source_routes = _complete_route_lifts(source_diagram)
    target_routes = _complete_route_lifts(target_diagram)
    target_route_tokens = {
        (state, route, endpoint): index
        for index, (state, route, endpoint) in enumerate(target_routes)
    }
    route_images = []
    source_initial = source_ideals[0]
    for state, route, endpoint in source_routes:
        ideal = source_initial
        image_chain = [components[ideal][0]]
        for event in route:
            ideal = tuple(sorted((*ideal, event)))
            image = components[ideal][0]
            if image != image_chain[-1]:
                image_chain.append(image)
        target_route = []
        for before, after in zip(image_chain, image_chain[1:]):
            added = tuple(sorted(set(after) - set(before)))
            if len(added) != 1:
                raise AssertionError("base map does not send route to a route with contractions")
            target_route.append(added[0])
        source_point = point_image[(source_initial, state)]
        target_point = point_image[(source_ideals[-1], endpoint)]
        token = (source_point[1], tuple(target_route), target_point[1])
        if token not in target_route_tokens:
            raise AssertionError("route image is not a target route lift")
        route_images.append(token)
    route_fibers = tuple(route_images.count(value) for value in set(route_images))

    nondegenerate = collapsed = 0
    for diamond in source_total.diamonds:
        corners = {
            point_image[_point_key(diamond.source)],
            point_image[_point_key(diamond.left_corner)],
            point_image[_point_key(diamond.right_corner)],
            point_image[_point_key(diamond.target)],
        }
        if len(corners) == 4:
            nondegenerate += 1
        else:
            collapsed += 1

    isomorphism = (
        len(set(base_images)) == len(source_ideals) == len(target_ideals)
        and len(set(point_values)) == len(source_total.points) == len(target_total.points)
        and len(set(arrow_images)) == len(source_total.arrows) == len(target_total.arrows)
        and not naturality_failures
    )
    return TotalizationMapCensus(
        identifier, len(source_ideals), len(target_ideals), len(set(base_images)),
        len(set(base_images)) == len(source_ideals), set(base_images) == set(target_ideals),
        len(components), naturality_checks, naturality_failures,
        len(source_total.points), len(target_total.points), len(set(point_values)),
        len(set(point_values)) == len(source_total.points),
        set(point_values) == {_point_key(point) for point in target_total.points},
        max(point_fibers), len(source_total.arrows), len(target_total.arrows),
        len(set(arrow_images)), len(set(arrow_images)) == len(source_total.arrows),
        set(arrow_images) == target_arrow_keys, max(arrow_fibers), faithful, full,
        len(source_routes), len(target_routes), len(set(route_images)),
        max(route_fibers), len(source_total.diamonds), nondegenerate, collapsed,
        isomorphism,
    )


@dataclass(frozen=True, slots=True)
class TotalizationControlCensus:
    partial_cover_rejected: bool
    state_code_without_base_is_point: bool
    eml_fold_is_totalization_isomorphism: bool
    eml_fold_preserves_expanded_diamond: bool
    native_cells_inferred: bool
    proof_cells_inferred: bool
    branch_cells_inferred: bool
    universal_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work194DisplayedTotalizationReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    factor: TotalizationCensus
    eml_expanded: TotalizationCensus
    eml_shared: TotalizationCensus
    factor_translation: TotalizationMapCensus
    factor_reindexing: TotalizationMapCensus
    eml_sharing: TotalizationMapCensus
    controls: TotalizationControlCensus
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _partial_control(diagram: core.SemanticStateDiagram) -> bool:
    ideal, event, arrow = diagram.updates[0]
    partial = replace(arrow, table=arrow.table[:-1])
    candidate = replace(
        diagram,
        updates=((ideal, event, partial), *diagram.updates[1:]),
    )
    if not core.diagram_valid(candidate):
        raise AssertionError("partial control should remain a valid guarded diagram")
    try:
        build_totalization(candidate, identifier="work194/partial-control")
    except ValueError:
        return True
    return False


def build_work194_displayed_totalization_report(
) -> Work194DisplayedTotalizationReport:
    factor_diagram = w183.build_factor_diagram()
    factor_total = build_totalization(factor_diagram, identifier="work194/factor/total")

    expanded_fixture = w184.build_eml_fixture("expanded")
    shared_fixture = w184.build_eml_fixture("shared")
    expanded_total = build_totalization(
        expanded_fixture.diagram, identifier="work194/eml/expanded/total",
    )
    shared_total = build_totalization(
        shared_fixture.diagram, identifier="work194/eml/shared/total",
    )

    translation_vector = (1, 2, 0, 1)
    translated = w183.build_factor_diagram(
        anchor=translation_vector, identifier="work194/factor/translated",
    )
    translated_total = build_totalization(translated, identifier="work194/factor/translated/total")
    translation_components = {
        ideal: (ideal, mapping)
        for ideal, mapping in w183.translation_components(
            translation_vector, factor_diagram, translated,
        )
    }

    permutation = (3, 2, 1, 0)
    target_bases = _permuted_tuple(w183.BASES, permutation)
    reindexed = w183.build_factor_diagram(
        identifier="work194/factor/reindexed", bases=target_bases,
    )
    reindexed_total = build_totalization(reindexed, identifier="work194/factor/reindexed/total")
    reindex_components = {
        source_ideal: (target_ideal, mapping)
        for source_ideal, target_ideal, mapping in w183.reindex_components(
            permutation, factor_diagram, reindexed,
        )
    }

    return _seal(Work194DisplayedTotalizationReport(
        WORK194_IDENTIFIER, SOURCE_PINS,
        _totalization_census("factor-zero-section", factor_diagram, factor_total),
        _totalization_census("eml-expanded", expanded_fixture.diagram, expanded_total),
        _totalization_census("eml-shared", shared_fixture.diagram, shared_total),
        _map_census(
            "factor-translation-(1,2,0,1)", factor_diagram, translated,
            factor_total, translated_total, translation_components,
        ),
        _map_census(
            "factor-reindex-(3,2,1,0)", factor_diagram, reindexed,
            factor_total, reindexed_total, reindex_components,
        ),
        _map_census(
            "eml-expanded-to-shared", expanded_fixture.diagram,
            shared_fixture.diagram, expanded_total, shared_total,
            _eml_fold_components(expanded_fixture.diagram, shared_fixture.diagram),
        ),
        TotalizationControlCensus(
            _partial_control(expanded_fixture.diagram), False, False, False,
            False, False, False, False,
        ),
        (
            "the three bounded total semantic-state functors have literal displayed totalizations",
            "each displayed projection has a unique lift of every represented base arrow from each state",
            "factor translation and reindexing induce totalization isomorphisms",
            "EML sharing induces a surjective non-full fold that contracts lifted routes and diamonds",
        ),
        (
            "the category-of-elements construction is a tested candidate, not a universal ontology",
            "guarded partial diagrams require a different partial totalization theory",
            "a state code without its base ideal is not a displayed point",
            "lifted semantic diamonds are not native, proof, or branch cells",
            "the EML sharing fold is not an isomorphism",
            "connected components do not classify the represented semantics",
            "no arbitrary computational complex is reconstructed from these projections",
        ),
        "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work194_displayed_totalization_report(
    report: Work194DisplayedTotalizationReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work194DisplayedTotalizationReport:
            return False
        if report.identifier != WORK194_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        expected = {
            "factor-zero-section": (16, 81, 256, 2401, 2145, 768, 24, 1944, 24, 864, (256,)),
            "eml-expanded": (5, 14, 35, 98, 63, 35, 2, 14, 1, 7, (5, 5, 5, 5, 5, 5, 5)),
            "eml-shared": (3, 6, 21, 42, 21, 14, 1, 7, 0, 0, (3, 3, 3, 3, 3, 3, 3)),
        }
        for row in (report.factor, report.eml_expanded, report.eml_shared):
            target = expected[row.presentation]
            actual = (
                row.base_object_count, row.base_arrow_count,
                row.displayed_object_count, row.displayed_arrow_count,
                row.displayed_nonidentity_arrow_count, row.displayed_cover_count,
                row.complete_base_route_count, row.complete_route_lift_count,
                row.base_diamond_count, row.lifted_diamond_count,
                row.undirected_component_sizes,
            )
            if actual != target:
                return False
            if (row.unique_cover_lift_failures or row.unique_interval_lift_failures
                    or row.route_endpoint_disagreements or row.lifted_diamond_failures
                    or not row.projection_discrete_opfibration_on_fixture):
                return False
        for row in (report.factor_translation, report.factor_reindexing):
            if not (
                row.base_injective and row.base_surjective
                and row.object_injective and row.object_surjective
                and row.arrow_injective and row.arrow_surjective
                and row.faithful and row.full and row.totalization_isomorphism
                and row.naturality_failures == 0
                and row.collapsed_diamond_images == 0
                and row.nondegenerate_diamond_images == 864
                and row.maximum_object_fiber == row.maximum_arrow_fiber
                == row.maximum_route_fiber == 1
            ):
                return False
        sharing = report.eml_sharing
        if (
            (sharing.source_base_objects, sharing.target_base_objects,
             sharing.base_image_objects) != (5, 3, 3)
            or sharing.base_injective or not sharing.base_surjective
            or sharing.naturality_failures
            or (sharing.source_objects, sharing.target_objects,
                sharing.object_image_count, sharing.maximum_object_fiber)
            != (35, 21, 21, 3)
            or sharing.object_injective or not sharing.object_surjective
            or (sharing.source_arrows, sharing.target_arrows,
                sharing.arrow_image_count) != (98, 42, 42)
            or sharing.arrow_injective or not sharing.arrow_surjective
            or not sharing.faithful or sharing.full or sharing.totalization_isomorphism
            or (sharing.source_route_lifts, sharing.target_route_lifts,
                sharing.route_image_count, sharing.maximum_route_fiber)
            != (14, 7, 7, 2)
            or (sharing.source_lifted_diamonds,
                sharing.nondegenerate_diamond_images,
                sharing.collapsed_diamond_images) != (7, 0, 7)
        ):
            return False
        controls = report.controls
        if not controls.partial_cover_rejected or any((
            controls.state_code_without_base_is_point,
            controls.eml_fold_is_totalization_isomorphism,
            controls.eml_fold_preserves_expanded_diamond,
            controls.native_cells_inferred, controls.proof_cells_inferred,
            controls.branch_cells_inferred, controls.universal_ontology_claimed,
        )):
            return False
        if len(report.theorem_instances) != 4 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work194DisplayedTotalizationReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work194_displayed_totalization_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("missing-factor-object", replace(report, factor=replace(
            report.factor, displayed_object_count=255), digest=""), True),
        ("hidden-lift-failure", replace(report, factor=replace(
            report.factor, unique_cover_lift_failures=1), digest=""), True),
        ("eml-components-merged", replace(report, eml_expanded=replace(
            report.eml_expanded, undirected_component_sizes=(35,)), digest=""), True),
        ("translation-not-iso", replace(report, factor_translation=replace(
            report.factor_translation, object_injective=False), digest=""), True),
        ("sharing-made-injective", replace(report, eml_sharing=replace(
            report.eml_sharing, object_injective=True), digest=""), True),
        ("sharing-made-full", replace(report, eml_sharing=replace(
            report.eml_sharing, full=True), digest=""), True),
        ("diamond-not-collapsed", replace(report, eml_sharing=replace(
            report.eml_sharing, collapsed_diamond_images=0), digest=""), True),
        ("partial-admitted", replace(report, controls=replace(
            report.controls, partial_cover_rejected=False), digest=""), True),
        ("native-inferred", replace(report, controls=replace(
            report.controls, native_cells_inferred=True), digest=""), True),
        ("universalized", replace(report, controls=replace(
            report.controls, universal_ontology_claimed=True), digest=""), True),
    )
    return tuple((name, not verify_work194_displayed_totalization_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for name, candidate, reseal in mutations)


def self_check(*, check_expected_digest: bool = True) -> Work194DisplayedTotalizationReport:
    report = build_work194_displayed_totalization_report()
    if not verify_work194_displayed_totalization_report(
        report, check_expected_digest=check_expected_digest,
    ):
        raise AssertionError("Work 194 displayed-totalization report failed verification")
    if not all(rejected for _name, rejected in focused_attacks(report)):
        raise AssertionError("Work 194 focused attack was not rejected")
    return report


if __name__ == "__main__":
    result = self_check()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
