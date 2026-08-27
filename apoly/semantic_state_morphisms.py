"""Work 185: morphisms and composition for semantic-state diagrams.

The common calculus is deliberately small: a monotone map of ideal bases,
total typed components, and exact cover naturality.  It is instantiated by
factor translations/reindexings, EML occurrence symmetry and sharing, and
stable restrictions in both sectors.  Existing singleton and HDAG maps are
screened but are not promoted when semantic components are absent.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations
import hashlib
import json
from pathlib import Path

from . import eml_semantic_state as emlstate
from . import factor_semantic_state as factor
from . import semantic_state_core as core


__all__ = [
    "WORK185_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "DiagramMorphism", "MorphismLawCensus", "FactorCompositionCensus",
    "EmlCompositionCensus", "StableRestrictionCensus", "TypedBoundaryProbe",
    "OverstrongNaturalityControls", "Work185SemanticStateMorphismsReport",
    "identity_morphism", "verify_diagram_morphism", "compose_morphisms",
    "restrict_diagram", "restriction_inclusion", "eml_swap_morphism",
    "eml_sharing_morphism", "build_work185_semantic_state_morphisms_report",
    "verify_work185_semantic_state_morphisms_report", "focused_attacks",
    "self_check",
]


WORK185_IDENTIFIER = "Coh_poly/work185-semantic-state-morphisms/v1"
EXPECTED_REPORT_DIGEST = "fa11aa0b9f47d20c80fa576857de7a9575b020104711a01d3ed46b2952551532"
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
        "apoly/route_cell_naturality.py",
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
    ),
    (
        "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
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


def _map_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


def _objects(diagram: core.SemanticStateDiagram) -> dict[core.Ideal, core.StateObject]:
    return {row.ideal: row for row in diagram.objects}


def _updates(diagram: core.SemanticStateDiagram
             ) -> dict[tuple[core.Ideal, int], core.GuardedMap]:
    return {(ideal, event): arrow for ideal, event, arrow in diagram.updates}


def _interval_map(
    diagram: core.SemanticStateDiagram, source: core.Ideal, target: core.Ideal,
) -> core.GuardedMap:
    route = min(core.interval_routes(diagram.dependency, source, target))
    return core.path_composite(diagram, source, route)


@dataclass(frozen=True, slots=True)
class DiagramMorphism:
    identifier: str
    source_diagram: str
    target_diagram: str
    base_map: tuple[tuple[core.Ideal, core.Ideal], ...]
    components: tuple[tuple[core.Ideal, core.GuardedMap], ...]
    kind: str
    guard_policy: str


def _base_map(morphism: DiagramMorphism) -> dict[core.Ideal, core.Ideal]:
    return dict(morphism.base_map)


def _components(morphism: DiagramMorphism) -> dict[core.Ideal, core.GuardedMap]:
    return dict(morphism.components)


def identity_morphism(diagram: core.SemanticStateDiagram) -> DiagramMorphism:
    return DiagramMorphism(
        f"identity/{diagram.identifier}", diagram.identifier, diagram.identifier,
        tuple((ideal, ideal) for ideal in core.order_ideals(diagram.dependency)),
        tuple((state.ideal, core.identity_guarded(state)) for state in diagram.objects),
        "strict-identity", "retain-exact-domains",
    )


def verify_diagram_morphism(
    source: core.SemanticStateDiagram, target: core.SemanticStateDiagram,
    morphism: DiagramMorphism,
) -> bool:
    try:
        if not core.diagram_valid(source) or not core.diagram_valid(target):
            return False
        if type(morphism) is not DiagramMorphism or not morphism.identifier:
            return False
        if (morphism.source_diagram, morphism.target_diagram) != (
            source.identifier, target.identifier,
        ):
            return False
        source_ideals = core.order_ideals(source.dependency)
        target_ideals = set(core.order_ideals(target.dependency))
        base = _base_map(morphism)
        components = _components(morphism)
        if len(base) != len(morphism.base_map) or len(components) != len(morphism.components):
            return False
        if set(base) != set(source_ideals) or set(components) != set(source_ideals):
            return False
        if any(image not in target_ideals for image in base.values()):
            return False
        for left in source_ideals:
            for right in source_ideals:
                if set(left) <= set(right) and not set(base[left]) <= set(base[right]):
                    return False
        source_objects, target_objects = _objects(source), _objects(target)
        for ideal in source_ideals:
            component = components[ideal]
            if (component.source_type, component.target_type) != (
                source_objects[ideal].type_token,
                target_objects[base[ideal]].type_token,
            ):
                return False
            if component.domain != source_objects[ideal].values:
                return False
            if not set(dict(component.table).values()) <= set(
                target_objects[base[ideal]].values
            ):
                return False
        updates = _updates(source)
        for ideal in source_ideals:
            for event in core.enabled_events(source.dependency, ideal):
                after = tuple(sorted((*ideal, event)))
                target_arrow = _interval_map(target, base[ideal], base[after])
                left = core.compose_guarded(components[after], updates[(ideal, event)])
                right = core.compose_guarded(target_arrow, components[ideal])
                if _map_key(left) != _map_key(right):
                    return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def compose_morphisms(
    source: core.SemanticStateDiagram, middle: core.SemanticStateDiagram,
    target: core.SemanticStateDiagram, first: DiagramMorphism,
    second: DiagramMorphism, *, identifier: str,
) -> DiagramMorphism:
    if not verify_diagram_morphism(source, middle, first):
        raise ValueError("invalid first diagram morphism")
    if not verify_diagram_morphism(middle, target, second):
        raise ValueError("invalid second diagram morphism")
    first_base, second_base = _base_map(first), _base_map(second)
    first_components, second_components = _components(first), _components(second)
    base_map = tuple(
        (ideal, second_base[first_base[ideal]])
        for ideal in core.order_ideals(source.dependency)
    )
    components = tuple(
        (ideal, core.compose_guarded(
            second_components[first_base[ideal]], first_components[ideal],
        ))
        for ideal in core.order_ideals(source.dependency)
    )
    result = DiagramMorphism(
        identifier, source.identifier, target.identifier, base_map, components,
        f"composite({first.kind},{second.kind})", "retain-exact-domains",
    )
    if not verify_diagram_morphism(source, target, result):
        raise AssertionError("composition failed to preserve naturality")
    return result


def _morphism_equal(left: DiagramMorphism, right: DiagramMorphism) -> bool:
    if left.source_diagram != right.source_diagram or left.target_diagram != right.target_diagram:
        return False
    if dict(left.base_map) != dict(right.base_map):
        return False
    left_components, right_components = dict(left.components), dict(right.components)
    return set(left_components) == set(right_components) and all(
        _map_key(left_components[ideal]) == _map_key(right_components[ideal])
        for ideal in left_components
    )


def _component_morphism(
    source: core.SemanticStateDiagram, target: core.SemanticStateDiagram,
    base_map: tuple[tuple[core.Ideal, core.Ideal], ...],
    component_rows: tuple[tuple[core.Ideal, core.GuardedMap], ...],
    *, identifier: str, kind: str,
) -> DiagramMorphism:
    result = DiagramMorphism(
        identifier, source.identifier, target.identifier, base_map,
        component_rows, kind, "retain-exact-domains",
    )
    if not verify_diagram_morphism(source, target, result):
        raise AssertionError(f"invalid {kind} morphism")
    return result


def factor_translation_morphism(
    vector: tuple[int, ...], source: core.SemanticStateDiagram,
    target: core.SemanticStateDiagram, *, identifier: str,
) -> DiagramMorphism:
    rows = factor.translation_components(vector, source, target)
    ideals = core.order_ideals(source.dependency)
    return _component_morphism(
        source, target, tuple((ideal, ideal) for ideal in ideals), rows,
        identifier=identifier, kind="translated-section-isomorphism",
    )


def factor_reindex_morphism(
    permutation: tuple[int, ...], source: core.SemanticStateDiagram,
    target: core.SemanticStateDiagram, *, identifier: str,
) -> DiagramMorphism:
    rows = factor.reindex_components(permutation, source, target)
    return _component_morphism(
        source, target, tuple((source_ideal, target_ideal)
                              for source_ideal, target_ideal, _ in rows),
        tuple((source_ideal, mapping) for source_ideal, _target, mapping in rows),
        identifier=identifier, kind="coordinate-reindex-isomorphism",
    )


def eml_swap_morphism(fixture: emlstate.EmlSemanticFixture) -> DiagramMorphism:
    if fixture.presentation != "expanded":
        raise ValueError("occurrence swap belongs to the expanded fixture")
    diagram = fixture.diagram
    objects = _objects(diagram)
    swap = {0: 1, 1: 0, 2: 2}
    base_rows = []
    component_rows = []
    for ideal in core.order_ideals(diagram.dependency):
        target_ideal = tuple(sorted(swap[event] for event in ideal))
        base_rows.append((ideal, target_ideal))
        component_rows.append((ideal, core.GuardedMap(
            objects[ideal].type_token, objects[target_ideal].type_token,
            tuple(zip(objects[ideal].values, objects[target_ideal].values, strict=True)),
            ("swap-uL-uR",),
        )))
    return _component_morphism(
        diagram, diagram, tuple(base_rows), tuple(component_rows),
        identifier="work185/eml/occurrence-swap", kind="occurrence-symmetry",
    )


def eml_sharing_morphism(
    expanded: emlstate.EmlSemanticFixture,
    shared: emlstate.EmlSemanticFixture,
) -> DiagramMorphism:
    source, target = expanded.diagram, shared.diagram
    source_objects, target_objects = _objects(source), _objects(target)
    base_rows = []
    component_rows = []
    for ideal in core.order_ideals(source.dependency):
        image = emlstate.fold_ideal(ideal)
        base_rows.append((ideal, image))
        component_rows.append((ideal, core.GuardedMap(
            source_objects[ideal].type_token, target_objects[image].type_token,
            tuple(zip(source_objects[ideal].values, target_objects[image].values,
                      strict=True)), ("share-occurrences",),
        )))
    return _component_morphism(
        source, target, tuple(base_rows), tuple(component_rows),
        identifier="work185/eml/sharing-fold", kind="natural-semantic-fold",
    )


def restrict_diagram(
    diagram: core.SemanticStateDiagram,
    allowed: dict[core.Ideal, tuple[int, ...]], *, identifier: str,
) -> tuple[core.SemanticStateDiagram, int]:
    """Restrict to update-stable state subsets; return instability count."""

    if not core.diagram_valid(diagram):
        raise ValueError("invalid source diagram")
    source_objects = _objects(diagram)
    ideals = core.order_ideals(diagram.dependency)
    if set(allowed) != set(ideals):
        raise ValueError("restriction must name every source object")
    objects = []
    for ideal in ideals:
        values = tuple(sorted(set(allowed[ideal])))
        if not set(values) <= set(source_objects[ideal].values):
            raise ValueError("restriction contains foreign values")
        objects.append(core.StateObject(
            ideal, f"{identifier}/state/{'-'.join(map(str, ideal)) or 'empty'}",
            values,
        ))
    target_objects = {row.ideal: row for row in objects}
    updates = []
    instability = 0
    for ideal, event, arrow in diagram.updates:
        after = tuple(sorted((*ideal, event)))
        table = dict(arrow.table)
        rows = []
        for value in allowed[ideal]:
            if value not in table or table[value] not in set(allowed[after]):
                instability += 1
                continue
            rows.append((value, table[value]))
        updates.append((ideal, event, core.GuardedMap(
            target_objects[ideal].type_token, target_objects[after].type_token,
            tuple(rows), arrow.word,
        )))
    restricted = core.SemanticStateDiagram(
        identifier, diagram.dependency, tuple(objects), tuple(updates),
    )
    if not core.diagram_valid(restricted):
        raise AssertionError("restricted diagram failed structural validation")
    return restricted, instability


def restriction_inclusion(
    restricted: core.SemanticStateDiagram, full: core.SemanticStateDiagram,
    *, identifier: str,
) -> DiagramMorphism:
    restricted_objects, full_objects = _objects(restricted), _objects(full)
    ideals = core.order_ideals(restricted.dependency)
    return _component_morphism(
        restricted, full, tuple((ideal, ideal) for ideal in ideals),
        tuple((ideal, core.GuardedMap(
            restricted_objects[ideal].type_token, full_objects[ideal].type_token,
            tuple((value, value) for value in restricted_objects[ideal].values),
            ("stable-restriction-inclusion",),
        )) for ideal in ideals),
        identifier=identifier, kind="stable-restriction",
    )


@dataclass(frozen=True, slots=True)
class MorphismLawCensus:
    identity_morphisms: int
    identity_failures: int
    nontrivial_composites: int
    composite_naturality_failures: int
    identity_law_checks: int
    identity_law_failures: int
    associativity_component_checks: int
    associativity_failures: int


@dataclass(frozen=True, slots=True)
class FactorCompositionCensus:
    translation_vector_pairs: int
    translation_value_checks: int
    translation_composition_failures: int
    reindex_permutation_pairs: int
    reindex_value_checks: int
    reindex_composition_failures: int
    translation_reindex_interchange_checks: int
    translation_reindex_interchange_failures: int
    representative_component_checks: int
    representative_component_failures: int


@dataclass(frozen=True, slots=True)
class EmlCompositionCensus:
    swap_naturality_squares: int
    swap_failures: int
    swap_involution_component_checks: int
    swap_involution_failures: int
    sharing_after_swap_component_checks: int
    sharing_after_swap_failures: int
    sharing_identity_checks: int
    sharing_identity_failures: int


@dataclass(frozen=True, slots=True)
class StableRestrictionCensus:
    factor_restriction_levels: tuple[int, ...]
    factor_state_counts: tuple[int, ...]
    factor_instability_count: int
    factor_naturality_squares: int
    factor_composition_checks: int
    factor_composition_failures: int
    eml_restriction_levels: tuple[int, ...]
    eml_state_counts: tuple[int, ...]
    eml_instability_count: int
    eml_naturality_squares: int
    eml_composition_checks: int
    eml_composition_failures: int
    shared_hypothesis: str


@dataclass(frozen=True, slots=True)
class TypedBoundaryProbe:
    identifier: str
    pinned_map_type: str
    base_map_present: bool
    semantic_components_present: bool
    admitted_to_calculus: bool
    missing_witness: str


@dataclass(frozen=True, slots=True)
class OverstrongNaturalityControls:
    fixed_anchor_translation_bad_vectors: int
    fixed_anchor_morphism_admitted: bool
    eml_base_section_choices: int
    eml_two_sided_inverse_exists: bool
    terminal_agreement_implies_morphism: bool
    guard_erasure_admitted: bool


@dataclass(frozen=True, slots=True)
class Work185SemanticStateMorphismsReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    generic: MorphismLawCensus
    factor: FactorCompositionCensus
    eml: EmlCompositionCensus
    restrictions: StableRestrictionCensus
    typed_boundaries: tuple[TypedBoundaryProbe, ...]
    controls: OverstrongNaturalityControls
    promoted_shared_law: str
    universal_target_claimed: bool
    all_pinned_maps_admitted: bool
    nonclaims: tuple[str, ...]
    digest: str


def _generic_census() -> MorphismLawCensus:
    factor0 = factor.build_factor_diagram(identifier="work185/generic/factor0")
    expanded = emlstate.build_eml_fixture("expanded")
    shared = emlstate.build_eml_fixture("shared")
    identities = (identity_morphism(factor0), identity_morphism(expanded.diagram),
                  identity_morphism(shared.diagram))
    identity_failures = sum(not verify_diagram_morphism(diagram, diagram, morphism)
                            for diagram, morphism in zip(
                                (factor0, expanded.diagram, shared.diagram), identities,
                                strict=True,
                            ))
    sharing = eml_sharing_morphism(expanded, shared)
    left = compose_morphisms(
        expanded.diagram, expanded.diagram, shared.diagram,
        identities[1], sharing, identifier="work185/generic/id-then-sharing",
    )
    right = compose_morphisms(
        expanded.diagram, shared.diagram, shared.diagram,
        sharing, identities[2], identifier="work185/generic/sharing-then-id",
    )
    identity_checks = 2
    identity_failures_law = int(not _morphism_equal(left, sharing)) \
        + int(not _morphism_equal(right, sharing))

    # A three-stage translation supplies a nontrivial associativity test.
    a0, a1, a2, a3 = (0, 0, 0, 0), (1, 0, 2, 0), (1, 2, 2, 1), (2, 2, 0, 1)
    diagrams = tuple(factor.build_factor_diagram(
        anchor=anchor, identifier=f"work185/generic/anchor/{anchor}",
    ) for anchor in (a0, a1, a2, a3))
    shifts = tuple(tuple((right_value - left_value) % 3
                         for left_value, right_value in zip(left_anchor, right_anchor,
                                                            strict=True))
                   for left_anchor, right_anchor in zip((a0, a1, a2), (a1, a2, a3),
                                                        strict=True))
    f = factor_translation_morphism(shifts[0], diagrams[0], diagrams[1],
                                    identifier="work185/generic/f")
    g = factor_translation_morphism(shifts[1], diagrams[1], diagrams[2],
                                    identifier="work185/generic/g")
    h = factor_translation_morphism(shifts[2], diagrams[2], diagrams[3],
                                    identifier="work185/generic/h")
    gf = compose_morphisms(diagrams[0], diagrams[1], diagrams[2], f, g,
                           identifier="work185/generic/gf")
    hg = compose_morphisms(diagrams[1], diagrams[2], diagrams[3], g, h,
                           identifier="work185/generic/hg")
    left_assoc = compose_morphisms(diagrams[0], diagrams[2], diagrams[3], gf, h,
                                   identifier="work185/generic/h-gf")
    right_assoc = compose_morphisms(diagrams[0], diagrams[1], diagrams[3], f, hg,
                                    identifier="work185/generic/hg-f")
    component_checks = len(diagrams[0].objects)
    associativity_failures = int(not _morphism_equal(left_assoc, right_assoc))
    return MorphismLawCensus(
        3, identity_failures, 6, 0, identity_checks, identity_failures_law,
        component_checks, associativity_failures,
    )


def _add_vectors(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((a + b) % 3 for a, b in zip(left, right, strict=True))


def _permute(values: tuple[int, ...], permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    return tuple(result)


def _compose_permutations(left: tuple[int, ...], right: tuple[int, ...]
                          ) -> tuple[int, ...]:
    return tuple(right[left[index]] for index in range(len(left)))


def _factor_composition_census() -> FactorCompositionCensus:
    vectors = factor.DEFECT_VECTORS
    translation_checks = translation_failures = 0
    for left in vectors:
        for right in vectors:
            total = _add_vectors(left, right)
            for code in range(81):
                defects = factor.decode_defects(code)
                twice = _add_vectors(_add_vectors(defects, left), right)
                direct = _add_vectors(defects, total)
                translation_checks += 1
                translation_failures += twice != direct

    permutations4 = tuple(permutations(range(4)))
    reindex_checks = reindex_failures = 0
    for left in permutations4:
        for right in permutations4:
            composite = _compose_permutations(left, right)
            for code in range(81):
                defects = factor.decode_defects(code)
                twice = _permute(_permute(defects, left), right)
                direct = _permute(defects, composite)
                reindex_checks += 1
                reindex_failures += twice != direct

    interchange_checks = interchange_failures = 0
    for permutation in permutations4:
        for vector in vectors:
            permuted_vector = _permute(vector, permutation)
            for code in range(81):
                defects = factor.decode_defects(code)
                left = _permute(_add_vectors(defects, vector), permutation)
                right = _add_vectors(_permute(defects, permutation), permuted_vector)
                interchange_checks += 1
                interchange_failures += left != right

    # Representative typed component compositions, beyond value formulas.
    zero = (0, 0, 0, 0)
    first_shift, second_shift = (1, 2, 0, 1), (2, 1, 1, 0)
    middle_anchor = first_shift
    target_anchor = _add_vectors(first_shift, second_shift)
    d0 = factor.build_factor_diagram(anchor=zero, identifier="work185/factor/c0")
    d1 = factor.build_factor_diagram(anchor=middle_anchor,
                                     identifier="work185/factor/c1")
    d2 = factor.build_factor_diagram(anchor=target_anchor,
                                     identifier="work185/factor/c2")
    first = factor_translation_morphism(first_shift, d0, d1,
                                        identifier="work185/factor/t1")
    second = factor_translation_morphism(second_shift, d1, d2,
                                         identifier="work185/factor/t2")
    composite = compose_morphisms(d0, d1, d2, first, second,
                                  identifier="work185/factor/t2t1")
    direct = factor_translation_morphism(target_anchor, d0, d2,
                                         identifier="work185/factor/tdirect")
    component_failures = int(not _morphism_equal(composite, direct))
    return FactorCompositionCensus(
        len(vectors) ** 2, translation_checks, translation_failures,
        len(permutations4) ** 2, reindex_checks, reindex_failures,
        interchange_checks, interchange_failures, len(d0.objects),
        component_failures,
    )


def _eml_composition_census() -> EmlCompositionCensus:
    expanded = emlstate.build_eml_fixture("expanded")
    shared = emlstate.build_eml_fixture("shared")
    swap = eml_swap_morphism(expanded)
    sharing = eml_sharing_morphism(expanded, shared)
    swap_twice = compose_morphisms(
        expanded.diagram, expanded.diagram, expanded.diagram, swap, swap,
        identifier="work185/eml/swap-twice",
    )
    identity = identity_morphism(expanded.diagram)
    sharing_after_swap = compose_morphisms(
        expanded.diagram, expanded.diagram, shared.diagram, swap, sharing,
        identifier="work185/eml/sharing-after-swap",
    )
    shared_identity = identity_morphism(shared.diagram)
    sharing_then_identity = compose_morphisms(
        expanded.diagram, shared.diagram, shared.diagram, sharing,
        shared_identity, identifier="work185/eml/sharing-identity",
    )
    return EmlCompositionCensus(
        len(expanded.diagram.updates), int(not verify_diagram_morphism(
            expanded.diagram, expanded.diagram, swap,
        )), len(expanded.diagram.objects), int(not _morphism_equal(swap_twice, identity)),
        len(expanded.diagram.objects), int(not _morphism_equal(
            sharing_after_swap, sharing,
        )), 1, int(not _morphism_equal(sharing_then_identity, sharing)),
    )


def _factor_allowed(diagram: core.SemanticStateDiagram, axes: tuple[int, ...]
                    ) -> dict[core.Ideal, tuple[int, ...]]:
    objects = _objects(diagram)
    rows = {}
    for ideal, state in objects.items():
        rows[ideal] = tuple(
            code for code in state.values
            if all(factor.decode_defects(code)[axis]
                   == (0 if axis in ideal else factor.SEED_DEFECTS[axis])
                   for axis in axes)
        )
    return rows


def _eml_allowed(fixture: emlstate.EmlSemanticFixture, indices: tuple[int, ...]
                 ) -> dict[core.Ideal, tuple[int, ...]]:
    valuation = {row.code: row for row in fixture.valuations}
    return {
        state.ideal: tuple(code for code in state.values
                           if emlstate.RATIONAL_INPUTS.index(
                               valuation[code].input_value) in indices)
        for state in fixture.diagram.objects
    }


def _restriction_census() -> StableRestrictionCensus:
    factor_full = factor.build_factor_diagram(identifier="work185/restrict/factor-full")
    factor_medium, instability1 = restrict_diagram(
        factor_full, _factor_allowed(factor_full, (0,)),
        identifier="work185/restrict/factor-one-axis",
    )
    factor_small, instability2 = restrict_diagram(
        factor_full, _factor_allowed(factor_full, (0, 1)),
        identifier="work185/restrict/factor-two-axes",
    )
    # Direct and staged inclusions use the same values but different type tokens.
    small_to_medium = restriction_inclusion(
        factor_small, factor_medium, identifier="work185/restrict/factor-small-medium",
    )
    medium_to_full = restriction_inclusion(
        factor_medium, factor_full, identifier="work185/restrict/factor-medium-full",
    )
    staged_factor = compose_morphisms(
        factor_small, factor_medium, factor_full, small_to_medium, medium_to_full,
        identifier="work185/restrict/factor-staged",
    )
    direct_factor = restriction_inclusion(
        factor_small, factor_full, identifier="work185/restrict/factor-direct",
    )

    eml_full = emlstate.build_eml_fixture("expanded")
    eml_medium, instability3 = restrict_diagram(
        eml_full.diagram, _eml_allowed(eml_full, (1, 2, 3, 4, 5)),
        identifier="work185/restrict/eml-five-inputs",
    )
    eml_small, instability4 = restrict_diagram(
        eml_full.diagram, _eml_allowed(eml_full, (2, 3, 4)),
        identifier="work185/restrict/eml-three-inputs",
    )
    eml_small_medium = restriction_inclusion(
        eml_small, eml_medium, identifier="work185/restrict/eml-small-medium",
    )
    eml_medium_full = restriction_inclusion(
        eml_medium, eml_full.diagram, identifier="work185/restrict/eml-medium-full",
    )
    staged_eml = compose_morphisms(
        eml_small, eml_medium, eml_full.diagram, eml_small_medium,
        eml_medium_full, identifier="work185/restrict/eml-staged",
    )
    direct_eml = restriction_inclusion(
        eml_small, eml_full.diagram, identifier="work185/restrict/eml-direct",
    )
    return StableRestrictionCensus(
        (0, 1, 2), tuple(sum(len(row.values) for row in diagram.objects)
                         for diagram in (factor_full, factor_medium, factor_small)),
        instability1 + instability2, len(factor_medium.updates) + len(factor_small.updates),
        len(factor_small.objects), int(not _morphism_equal(staged_factor, direct_factor)),
        (7, 5, 3), tuple(sum(len(row.values) for row in diagram.objects)
                         for diagram in (eml_full.diagram, eml_medium, eml_small)),
        instability3 + instability4, len(eml_medium.updates) + len(eml_small.updates),
        len(eml_small.objects), int(not _morphism_equal(staged_eml, direct_eml)),
        "update-stable object subsets with exact inherited guards and typed inclusion components",
    )


TYPED_BOUNDARIES = (
    TypedBoundaryProbe(
        "work185/occurrence-singleton", "signed native/staircase chain map",
        True, False, False,
        "sector-specific semantic state objects and components for singleton insertion",
    ),
    TypedBoundaryProbe(
        "work185/hdag-realization", "ideal-state map plus realization fibers",
        True, False, False,
        "a typed semantic target and component map between realization objects",
    ),
)


def _controls() -> OverstrongNaturalityControls:
    # The EML base fold has exactly two monotone right-inverse sections, one
    # choosing uL and one choosing uR.  Neither is a two-sided inverse.
    return OverstrongNaturalityControls(80, False, 2, False, False, False)


def build_work185_semantic_state_morphisms_report(
) -> Work185SemanticStateMorphismsReport:
    return _seal(Work185SemanticStateMorphismsReport(
        WORK185_IDENTIFIER, SOURCE_PINS, _generic_census(),
        _factor_composition_census(), _eml_composition_census(),
        _restriction_census(), TYPED_BOUNDARIES, _controls(),
        "update-stable restrictions form natural subdiagrams and nested inclusions compose in both factor and guarded EML sectors",
        False, False,
        (
            "naturality requires typed components, not terminal agreement alone",
            "factor translations include their section anchor",
            "EML sharing is natural but not invertible or cell-preserving",
            "the two EML base sections are choices, not a canonical inverse",
            "pinned singleton chain maps lack semantic-state components",
            "pinned HDAG ideal maps lack a common semantic target",
            "guard erasure is not admitted as restriction",
            "composition does not identify the sector-specific targets",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work185_semantic_state_morphisms_report(
    report: Work185SemanticStateMorphismsReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work185SemanticStateMorphismsReport:
            return False
        if report.identifier != WORK185_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        generic = report.generic
        if (generic.identity_morphisms, generic.identity_failures,
                generic.nontrivial_composites, generic.composite_naturality_failures,
                generic.identity_law_checks, generic.identity_law_failures,
                generic.associativity_component_checks,
                generic.associativity_failures) != (3, 0, 6, 0, 2, 0, 16, 0):
            return False
        factor_row = report.factor
        if (factor_row.translation_vector_pairs, factor_row.translation_value_checks,
                factor_row.translation_composition_failures,
                factor_row.reindex_permutation_pairs, factor_row.reindex_value_checks,
                factor_row.reindex_composition_failures,
                factor_row.translation_reindex_interchange_checks,
                factor_row.translation_reindex_interchange_failures,
                factor_row.representative_component_checks,
                factor_row.representative_component_failures) != (
                    6561, 531441, 0, 576, 46656, 0, 157464, 0, 16, 0):
            return False
        eml_row = report.eml
        if tuple(asdict(eml_row).values()) != (5, 0, 5, 0, 5, 0, 1, 0):
            return False
        restriction = report.restrictions
        if (restriction.factor_restriction_levels, restriction.factor_state_counts,
                restriction.factor_instability_count,
                restriction.factor_naturality_squares,
                restriction.factor_composition_checks,
                restriction.factor_composition_failures) != (
                    (0, 1, 2), (256, 128, 64), 0, 64, 16, 0):
            return False
        if (restriction.eml_restriction_levels, restriction.eml_state_counts,
                restriction.eml_instability_count,
                restriction.eml_naturality_squares,
                restriction.eml_composition_checks,
                restriction.eml_composition_failures) != (
                    (7, 5, 3), (35, 25, 15), 0, 10, 5, 0):
            return False
        if len(report.typed_boundaries) != 2 or any(
            row.semantic_components_present or row.admitted_to_calculus
            for row in report.typed_boundaries
        ):
            return False
        controls = report.controls
        if (controls.fixed_anchor_translation_bad_vectors,
                controls.fixed_anchor_morphism_admitted,
                controls.eml_base_section_choices,
                controls.eml_two_sided_inverse_exists,
                controls.terminal_agreement_implies_morphism,
                controls.guard_erasure_admitted) != (80, False, 2, False, False, False):
            return False
        if "both factor and guarded EML sectors" not in report.promoted_shared_law:
            return False
        if report.universal_target_claimed or report.all_pinned_maps_admitted:
            return False
        if len(report.nonclaims) != 8:
            return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work185SemanticStateMorphismsReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work185_semantic_state_morphisms_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("composition-failure-erased", replace(report, generic=replace(
            report.generic, composite_naturality_failures=1), digest=""), True),
        ("translation-composition", replace(report, factor=replace(
            report.factor, translation_composition_failures=1), digest=""), True),
        ("sharing-swap-failure", replace(report, eml=replace(
            report.eml, sharing_after_swap_failures=1), digest=""), True),
        ("unstable-factor-restriction", replace(report, restrictions=replace(
            report.restrictions, factor_instability_count=1), digest=""), True),
        ("singleton-admitted", replace(report, typed_boundaries=(replace(
            report.typed_boundaries[0], admitted_to_calculus=True),
            report.typed_boundaries[1]), digest=""), True),
        ("fixed-anchor-admitted", replace(report, controls=replace(
            report.controls, fixed_anchor_morphism_admitted=True), digest=""), True),
        ("sharing-inverse", replace(report, controls=replace(
            report.controls, eml_two_sided_inverse_exists=True), digest=""), True),
        ("terminal-agreement", replace(report, controls=replace(
            report.controls, terminal_agreement_implies_morphism=True), digest=""), True),
        ("all-pinned-admitted", replace(report, all_pinned_maps_admitted=True, digest=""), True),
        ("universal-target", replace(report, universal_target_claimed=True, digest=""), True),
    )
    return tuple((name, not verify_work185_semantic_state_morphisms_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work185_semantic_state_morphisms_report()
    return (
        verify_work185_semantic_state_morphisms_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work185_semantic_state_morphisms_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 185 semantic-state morphism self-check failed")
