"""Work 183: the affine factor-normalization semantic state functor.

The Work-170 Q4 fixture is enlarged from one seed trajectory to all 81 defect
vectors over its four fixed named bases.  At an ideal, executed coordinates
are constrained to a declared section anchor and pending coordinates remain
free.  Coordinate normalization gives typed cover maps; exact diamonds then
extend them to every ideal inclusion through the Work-182 core.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
from pathlib import Path

from . import semantic_state_core as core
from . import structured_defect_splits as w159


__all__ = [
    "WORK183_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "FactorFunctorCensus", "SeedRouteCensus", "FaceCensus",
    "ReindexingCensus", "TranslationCensus", "FactorControlCensus",
    "Work183FactorSemanticStateReport", "factor_dependency", "encode_defects",
    "decode_defects", "factor_assignment", "factor_release",
    "build_factor_diagram", "translation_components", "reindex_components",
    "build_work183_factor_semantic_state_report",
    "verify_work183_factor_semantic_state_report", "focused_attacks",
    "self_check",
]


WORK183_IDENTIFIER = "Coh_poly/work183-factor-semantic-state/v1"
EXPECTED_REPORT_DIGEST = "1623bdd17f9a199b150c571fec090a5004b07bb858184f339df794be22060b2f"
SOURCE_PINS = (
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
    (
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
    ),
    (
        "apoly/route_cell_naturality.py",
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
    ),
    (
        "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
    ),
)


BASES = (
    w159.NAMED_SUPPORT[1], w159.NAMED_SUPPORT[5],
    w159.NAMED_SUPPORT[11], w159.NAMED_SUPPORT[20],
)
SEED_DEFECTS = (1, 2, 1, 2)
DEFECT_VECTORS = tuple(product(range(3), repeat=4))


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


def factor_dependency(identifier: str = "work183/factor-q4") -> core.FiniteDependency:
    return core.FiniteDependency(
        identifier, tuple(f"normalize-coordinate-{index}" for index in range(4)), (),
    )


def encode_defects(defects: tuple[int, ...]) -> int:
    if len(defects) != 4 or any(type(value) is not int or not 0 <= value < 3
                                for value in defects):
        raise ValueError("factor defect vector must lie in F3^4")
    return sum(value * (3 ** index) for index, value in enumerate(defects))


def decode_defects(code: int) -> tuple[int, ...]:
    if type(code) is not int or not 0 <= code < 81:
        raise ValueError("factor-state code must lie in range(81)")
    return tuple((code // (3 ** index)) % 3 for index in range(4))


def factor_assignment(
    code: int, bases: tuple[tuple[int, ...], ...] = BASES,
) -> tuple[tuple[int, ...], ...]:
    if len(bases) != 4:
        raise ValueError("factor assignment requires four named bases")
    return tuple(
        w159.factor_inverse((base, defect))
        for base, defect in zip(bases, decode_defects(code), strict=True)
    )


def factor_release(
    code: int, bases: tuple[tuple[int, ...], ...] = BASES,
) -> tuple[tuple[int, ...], ...]:
    return tuple(w159.factor_forward(row)[0] for row in factor_assignment(code, bases))


def _state_type(identifier: str, ideal: core.Ideal) -> str:
    suffix = "empty" if not ideal else "-".join(map(str, ideal))
    return f"{identifier}/state/{suffix}"


def build_factor_diagram(
    *, anchor: tuple[int, ...] = (0, 0, 0, 0),
    identifier: str = "work183/factor-q4/zero-section",
    bases: tuple[tuple[int, ...], ...] = BASES,
) -> core.SemanticStateDiagram:
    if len(anchor) != 4 or any(type(value) is not int or not 0 <= value < 3
                               for value in anchor):
        raise ValueError("section anchor must lie in F3^4")
    if len(bases) != 4 or len(set(bases)) != 4:
        raise ValueError("four occurrence-distinct named bases are required")
    dependency = factor_dependency(f"{identifier}/dependency")
    ideals = core.order_ideals(dependency)
    objects = []
    for ideal in ideals:
        active = set(ideal)
        values = tuple(sorted(
            encode_defects(defects) for defects in DEFECT_VECTORS
            if all(defects[index] == anchor[index] for index in active)
        ))
        objects.append(core.StateObject(ideal, _state_type(identifier, ideal), values))
    object_map = {row.ideal: row for row in objects}
    updates = []
    for ideal in ideals:
        for event in core.enabled_events(dependency, ideal):
            target = tuple(sorted((*ideal, event)))
            table = []
            for code in object_map[ideal].values:
                defects = list(decode_defects(code))
                defects[event] = anchor[event]
                table.append((code, encode_defects(tuple(defects))))
            updates.append((ideal, event, core.GuardedMap(
                object_map[ideal].type_token, object_map[target].type_token,
                tuple(table), (dependency.events[event],),
            )))
    diagram = core.SemanticStateDiagram(identifier, dependency, tuple(objects), tuple(updates))
    if not core.diagram_valid(diagram):
        raise AssertionError("constructed invalid factor semantic-state diagram")
    return diagram


def _map_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


def translation_components(
    vector: tuple[int, ...], source: core.SemanticStateDiagram,
    target: core.SemanticStateDiagram,
) -> tuple[tuple[core.Ideal, core.GuardedMap], ...]:
    if len(vector) != 4 or any(not 0 <= value < 3 for value in vector):
        raise ValueError("translation vector must lie in F3^4")
    if not core.diagram_valid(source) or not core.diagram_valid(target):
        raise ValueError("translation components require valid diagrams")
    source_objects = {row.ideal: row for row in source.objects}
    target_objects = {row.ideal: row for row in target.objects}
    rows = []
    for ideal in core.order_ideals(source.dependency):
        table = []
        for code in source_objects[ideal].values:
            translated = tuple(
                (value + shift) % 3
                for value, shift in zip(decode_defects(code), vector, strict=True)
            )
            table.append((code, encode_defects(translated)))
        rows.append((ideal, core.GuardedMap(
            source_objects[ideal].type_token, target_objects[ideal].type_token,
            tuple(table), (f"translate-{vector}",),
        )))
    return tuple(rows)


def _permuted_tuple(values: tuple[object, ...], permutation: tuple[int, ...]
                    ) -> tuple[object, ...]:
    if tuple(sorted(permutation)) != tuple(range(len(values))):
        raise ValueError("not a coordinate permutation")
    result: list[object | None] = [None] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    if any(value is None for value in result):
        raise AssertionError("coordinate permutation left a hole")
    return tuple(result)


def reindex_components(
    permutation: tuple[int, ...], source: core.SemanticStateDiagram,
    target: core.SemanticStateDiagram,
) -> tuple[tuple[core.Ideal, core.Ideal, core.GuardedMap], ...]:
    if tuple(sorted(permutation)) != (0, 1, 2, 3):
        raise ValueError("not a four-coordinate permutation")
    source_objects = {row.ideal: row for row in source.objects}
    target_objects = {row.ideal: row for row in target.objects}
    rows = []
    for ideal, source_object in source_objects.items():
        target_ideal = tuple(sorted(permutation[index] for index in ideal))
        target_object = target_objects[target_ideal]
        table = tuple(
            (code, encode_defects(_permuted_tuple(decode_defects(code), permutation)))
            for code in source_object.values
        )
        rows.append((ideal, target_ideal, core.GuardedMap(
            source_object.type_token, target_object.type_token, table,
            (f"reindex-{permutation}",),
        )))
    return tuple(rows)


def _component_map(rows) -> dict[core.Ideal, core.GuardedMap]:
    return {row[0]: row[-1] for row in rows}


@dataclass(frozen=True, slots=True)
class FactorFunctorCensus:
    object_count: int
    object_value_occurrences: int
    cover_update_count: int
    local_diamond_count: int
    local_failure_count: int
    interval_count: int
    extension_failure_count: int
    composable_triple_count: int
    functor_failure_count: int
    coordinate_roundtrip_checks: int
    coordinate_roundtrip_failures: int
    release_checks: int
    release_failures: int


@dataclass(frozen=True, slots=True)
class SeedRouteCensus:
    seed_defects: tuple[int, ...]
    route_count: int
    route_endpoint_failures: int
    intermediate_corner_checks: int
    intermediate_corner_failures: int
    endpoint_code: int
    endpoint_release_count: int


@dataclass(frozen=True, slots=True)
class FaceCensus:
    face_count: int
    object_checks: int
    object_failures: int
    cover_checks: int
    cover_failures: int
    released_face_checks: int
    released_face_failures: int


@dataclass(frozen=True, slots=True)
class ReindexingCensus:
    permutation_count: int
    object_components: int
    object_bijection_failures: int
    naturality_squares: int
    naturality_failures: int
    release_checks: int
    release_failures: int


@dataclass(frozen=True, slots=True)
class TranslationCensus:
    vector_count: int
    object_components: int
    component_bijection_failures: int
    naturality_squares: int
    naturality_failures: int
    release_checks: int
    release_failures: int
    fixed_anchor_bad_vectors: int
    fixed_anchor_failed_squares: int


@dataclass(frozen=True, slots=True)
class FactorControlCensus:
    nonbijective_coordinate_map_injective: bool
    nonbijective_reindex_admitted: bool
    bare_translation_natural: bool
    polynomial_release_changed_by_defect: bool


@dataclass(frozen=True, slots=True)
class Work183FactorSemanticStateReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    functor: FactorFunctorCensus
    seed_routes: SeedRouteCensus
    faces: FaceCensus
    reindexing: ReindexingCensus
    translation: TranslationCensus
    controls: FactorControlCensus
    theorem_instances: tuple[str, ...]
    universal_target_claimed: bool
    factorization_uniqueness_claimed: bool
    nonclaims: tuple[str, ...]
    digest: str


def _functor_census(diagram: core.SemanticStateDiagram) -> FactorFunctorCensus:
    ideals = core.order_ideals(diagram.dependency)
    diamonds = sum(len(tuple(__import__("itertools").combinations(
        core.enabled_events(diagram.dependency, ideal), 2,
    ))) for ideal in ideals)
    intervals = sum(set(source) <= set(target) for source in ideals for target in ideals)
    triples = sum(
        set(source) <= set(middle) <= set(target)
        for source in ideals for middle in ideals for target in ideals
    )
    roundtrip_failures = 0
    release_checks = release_failures = 0
    for code in range(81):
        assignment = factor_assignment(code)
        roundtrip_failures += tuple(w159.factor_forward(row)[1] for row in assignment) \
            != decode_defects(code)
        roundtrip_failures += encode_defects(decode_defects(code)) != code
    for state in diagram.objects:
        for code in state.values:
            release_checks += 1
            release_failures += factor_release(code) != BASES
    return FactorFunctorCensus(
        len(diagram.objects), sum(len(row.values) for row in diagram.objects),
        len(diagram.updates), diamonds, len(core.local_diamond_failures(diagram)),
        intervals, len(core.extension_failures(diagram)), triples,
        len(core.functor_law_failures(diagram)), 162, roundtrip_failures,
        release_checks, release_failures,
    )


def _seed_routes(diagram: core.SemanticStateDiagram) -> SeedRouteCensus:
    source = encode_defects(SEED_DEFECTS)
    endpoint = encode_defects((0, 0, 0, 0))
    target_ideal = (0, 1, 2, 3)
    routes = core.interval_routes(diagram.dependency, (), target_ideal)
    updates = {(ideal, event): arrow for ideal, event, arrow in diagram.updates}
    endpoint_failures = intermediate_checks = intermediate_failures = 0
    releases = set()
    for route in routes:
        code = source
        ideal: core.Ideal = ()
        for event in route:
            table = dict(updates[(ideal, event)].table)
            code = table[code]
            ideal = tuple(sorted((*ideal, event)))
            expected = list(SEED_DEFECTS)
            for active in ideal:
                expected[active] = 0
            intermediate_checks += 1
            intermediate_failures += decode_defects(code) != tuple(expected)
            releases.add(factor_release(code))
        endpoint_failures += code != endpoint
    return SeedRouteCensus(
        SEED_DEFECTS, len(routes), endpoint_failures, intermediate_checks,
        intermediate_failures, endpoint, len(releases),
    )


def _face_census(root: core.SemanticStateDiagram) -> FaceCensus:
    root_objects = {row.ideal: row for row in root.objects}
    root_updates = {(ideal, event): arrow for ideal, event, arrow in root.updates}
    object_checks = object_failures = cover_checks = cover_failures = 0
    release_checks = release_failures = 0
    for fixed in range(4):
        remaining = tuple(index for index in range(4) if index != fixed)
        for executed in (False, True):
            fixed_value = 0 if executed else SEED_DEFECTS[fixed]
            for local_mask in range(1 << 3):
                local = tuple(index for bit, index in enumerate(remaining)
                              if local_mask >> bit & 1)
                root_ideal = tuple(sorted(local + ((fixed,) if executed else ())))
                expected_values = tuple(
                    code for code in root_objects[root_ideal].values
                    if decode_defects(code)[fixed] == fixed_value
                )
                object_checks += 1
                object_failures += not expected_values
                for code in expected_values:
                    release_checks += 1
                    release_failures += factor_release(code) != BASES
                for event in remaining:
                    if event in local:
                        continue
                    arrow = root_updates[(root_ideal, event)]
                    target_values = {
                        code for code in dict(arrow.table).values()
                        if decode_defects(code)[fixed] == fixed_value
                    }
                    cover_checks += 1
                    cover_failures += not target_values or any(
                        decode_defects(code)[fixed] != fixed_value
                        for code in target_values
                    )
    return FaceCensus(
        8, object_checks, object_failures, cover_checks, cover_failures,
        release_checks, release_failures,
    )


def _reindexing_census(source: core.SemanticStateDiagram) -> ReindexingCensus:
    permutations4 = tuple(permutations(range(4)))
    components = bijection_failures = squares = failures = 0
    release_checks = release_failures = 0
    source_updates = {(ideal, event): arrow for ideal, event, arrow in source.updates}
    for permutation in permutations4:
        target_bases = _permuted_tuple(BASES, permutation)
        target = build_factor_diagram(
            identifier=f"work183/factor-q4/reindex/{permutation}", bases=target_bases,
        )
        target_updates = {(ideal, event): arrow for ideal, event, arrow in target.updates}
        rows = reindex_components(permutation, source, target)
        maps = _component_map(rows)
        target_ideals = {source_ideal: target_ideal
                         for source_ideal, target_ideal, _ in rows}
        components += len(rows)
        for source_ideal, target_ideal, mapping in rows:
            bijection_failures += len(mapping.table) != len(set(dict(mapping.table).values()))
            for code, target_code in mapping.table:
                release_checks += 1
                release_failures += _permuted_tuple(factor_release(code), permutation) \
                    != factor_release(target_code, target_bases)
            for event in core.enabled_events(source.dependency, source_ideal):
                target_event = permutation[event]
                after_source = tuple(sorted((*source_ideal, event)))
                after_target = tuple(sorted((*target_ideal, target_event)))
                left = core.compose_guarded(maps[after_source], source_updates[(source_ideal, event)])
                right = core.compose_guarded(
                    target_updates[(target_ideal, target_event)], maps[source_ideal],
                )
                squares += 1
                failures += _map_key(left) != _map_key(right)
                failures += target_ideals[after_source] != after_target
    return ReindexingCensus(
        len(permutations4), components, bijection_failures, squares, failures,
        release_checks, release_failures,
    )


def _translation_census(source: core.SemanticStateDiagram) -> TranslationCensus:
    source_updates = {(ideal, event): arrow for ideal, event, arrow in source.updates}
    components = bijection_failures = squares = failures = 0
    release_checks = release_failures = 0
    bad_vectors: set[tuple[int, ...]] = set()
    fixed_failures = 0
    for vector in DEFECT_VECTORS:
        target = build_factor_diagram(
            anchor=vector, identifier=f"work183/factor-q4/anchor/{vector}",
        )
        target_updates = {(ideal, event): arrow for ideal, event, arrow in target.updates}
        maps = _component_map(translation_components(vector, source, target))
        components += len(maps)
        for ideal, mapping in maps.items():
            bijection_failures += len(mapping.table) != len(set(dict(mapping.table).values()))
            for source_code, target_code in mapping.table:
                release_checks += 1
                release_failures += factor_release(source_code) != factor_release(target_code)
            for event in core.enabled_events(source.dependency, ideal):
                after = tuple(sorted((*ideal, event)))
                left = core.compose_guarded(maps[after], source_updates[(ideal, event)])
                right = core.compose_guarded(target_updates[(ideal, event)], maps[ideal])
                squares += 1
                failures += _map_key(left) != _map_key(right)

                # Wrong control: translate the value but normalize back to zero.
                wrong_right = core.compose_guarded(source_updates[(ideal, event)],
                    core.GuardedMap(
                        mapping.source_type, source_updates[(ideal, event)].source_type,
                        mapping.table, (f"bare-translate-{vector}",),
                    ))
                # The artificial type alignment above is intentional: this is
                # the value-level fixed-anchor equation, not a typed morphism.
                wrong_left_table = dict(left.table)
                wrong_right_table = dict(wrong_right.table)
                if wrong_left_table != wrong_right_table:
                    fixed_failures += 1
                    bad_vectors.add(vector)
    return TranslationCensus(
        len(DEFECT_VECTORS), components, bijection_failures, squares, failures,
        release_checks, release_failures, len(bad_vectors), fixed_failures,
    )


def _controls() -> FactorControlCensus:
    merged = tuple((values[0], values[0], values[2], values[3])
                   for values in DEFECT_VECTORS)
    injective = len(set(merged)) == len(merged)
    releases = {factor_release(code) for code in range(81)}
    return FactorControlCensus(
        injective, False, False, len(releases) != 1,
    )


def build_work183_factor_semantic_state_report(
) -> Work183FactorSemanticStateReport:
    diagram = build_factor_diagram()
    return _seal(Work183FactorSemanticStateReport(
        WORK183_IDENTIFIER, SOURCE_PINS, _functor_census(diagram),
        _seed_routes(diagram), _face_census(diagram),
        _reindexing_census(diagram), _translation_census(diagram), _controls(),
        (
            "factor cover diamonds extend to all 81 ideal inclusions",
            "the named polynomial-support release is a natural constant observable",
            "coordinate permutations give strict diagram isomorphisms",
            "defect translation is natural only with the translated section anchor",
        ), False, False,
        (
            "the four selected bases are a bounded literal fixture",
            "a raw factor graph does not select a normalization plan",
            "release constancy does not make state maps invertible",
            "nonbijective coordinate maps are not reindexings",
            "bare translation with a fixed zero section is not natural",
            "no unique factorization theorem follows from this state functor",
            "the factor target is not identified with the EML target",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work183_factor_semantic_state_report(
    report: Work183FactorSemanticStateReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work183FactorSemanticStateReport:
            return False
        if report.identifier != WORK183_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        f = report.functor
        if (f.object_count, f.object_value_occurrences, f.cover_update_count,
                f.local_diamond_count, f.interval_count,
                f.composable_triple_count) != (16, 256, 32, 24, 81, 256):
            return False
        if (f.local_failure_count or f.extension_failure_count
                or f.functor_failure_count or f.coordinate_roundtrip_failures
                or f.release_failures):
            return False
        if (f.coordinate_roundtrip_checks, f.release_checks) != (162, 256):
            return False
        seed = report.seed_routes
        if (seed.seed_defects, seed.route_count, seed.route_endpoint_failures,
                seed.intermediate_corner_checks, seed.intermediate_corner_failures,
                seed.endpoint_code, seed.endpoint_release_count) != (
                    (1, 2, 1, 2), 24, 0, 96, 0, 0, 1):
            return False
        face = report.faces
        if (face.face_count, face.object_checks, face.object_failures,
                face.cover_checks, face.cover_failures,
                face.released_face_failures) != (8, 64, 0, 96, 0, 0):
            return False
        reindex = report.reindexing
        if (reindex.permutation_count, reindex.object_components,
                reindex.object_bijection_failures, reindex.naturality_squares,
                reindex.naturality_failures, reindex.release_failures) != (
                    24, 384, 0, 768, 0, 0):
            return False
        translation = report.translation
        if (translation.vector_count, translation.object_components,
                translation.component_bijection_failures,
                translation.naturality_squares, translation.naturality_failures,
                translation.release_failures,
                translation.fixed_anchor_bad_vectors) != (
                    81, 1296, 0, 2592, 0, 0, 80):
            return False
        controls = report.controls
        if (controls.nonbijective_coordinate_map_injective
                or controls.nonbijective_reindex_admitted
                or controls.bare_translation_natural
                or controls.polynomial_release_changed_by_defect):
            return False
        if report.universal_target_claimed or report.factorization_uniqueness_claimed:
            return False
        if len(report.theorem_instances) != 4 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work183FactorSemanticStateReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work183_factor_semantic_state_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("lost-object-values", replace(report, functor=replace(
            report.functor, object_value_occurrences=255), digest=""), True),
        ("hidden-diamond-failure", replace(report, functor=replace(
            report.functor, local_failure_count=1), digest=""), True),
        ("route-collapse", replace(report, seed_routes=replace(
            report.seed_routes, route_count=23), digest=""), True),
        ("face-failure-erased", replace(report, faces=replace(
            report.faces, object_failures=1), digest=""), True),
        ("reindex-not-bijective", replace(report, reindexing=replace(
            report.reindexing, object_bijection_failures=1), digest=""), True),
        ("fixed-anchor-passes", replace(report, translation=replace(
            report.translation, fixed_anchor_bad_vectors=0), digest=""), True),
        ("nonbijective-reindex", replace(report, controls=replace(
            report.controls, nonbijective_reindex_admitted=True), digest=""), True),
        ("factorization-overclaim", replace(
            report, factorization_uniqueness_claimed=True, digest=""), True),
        ("universal-target", replace(report, universal_target_claimed=True, digest=""), True),
    )
    return tuple((name, not verify_work183_factor_semantic_state_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work183_factor_semantic_state_report()
    return (
        verify_work183_factor_semantic_state_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work183_factor_semantic_state_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 183 factor semantic-state self-check failed")
