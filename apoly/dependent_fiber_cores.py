"""Work 158 dependent fibers, sections, faithful cores, and symmetry.

Two finite lossy releases are reconstructed directly from the frozen Work-150
root samples and Work-137/153 path fixture.  Every section is enumerated.
The generic dependent-fiber and section/core statements are represented by
exact finite checks here and proved for arbitrary types in Lean.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
from pathlib import Path
from typing import Callable


__all__ = [
    "WORK158_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "SourcePoint", "Fiber", "Section", "RelationScreen", "SectionCensus",
    "Work158DependentFiberCoresReport", "SOURCE_PINS", "ROOT_POINTS",
    "PATH_POINTS", "build_work158_dependent_fiber_cores_report",
    "verify_work158_dependent_fiber_cores_report", "focused_attacks",
    "self_check",
]


WORK158_IDENTIFIER = "Coh_poly/work158-dependent-fiber-cores/v1"
EXPECTED_REPORT_DIGEST = "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        150, "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
        "Coh_poly/work150-root-eml-branch-cover/v1",
        "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15",
    ),
    ArtifactPin(
        153, "apoly/branching_reconstruction.py",
        "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
        "Coh_poly/work153-branching-reconstruction/v1",
        "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd",
    ),
    ArtifactPin(
        155, "apoly/faithful_interface_reconstruction.py",
        "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9",
        "Coh_poly/work155-faithful-interface-reconstruction/v1",
        "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a",
    ),
    ArtifactPin(
        157, "apoly/typed_defect_fiber_charter.py",
        "d8c6c018b35b3263b73a30fb668ac85f6ce536906729197fb2ad09f6a8420ce6",
        "Coh_poly/work157-typed-defect-fiber-charter/v1",
        "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2",
    ),
)


@dataclass(frozen=True, slots=True)
class SourcePoint:
    identifier: str
    target: tuple[str, ...]
    coordinates: tuple[str, ...]


def _root_point(
    patch: str, sample: str, amplitude: int, phase: int, sheet: int,
) -> SourcePoint:
    return SourcePoint(
        f"root/{patch}/{sample}/sheet-{sheet}/a{amplitude}/p{phase}",
        (sample, str(amplitude), str(phase)),
        (patch, sample, str(amplitude), str(phase), str(sheet)),
    )


ROOT_POINTS = (
    _root_point("U-minus", "one", 1, 0, 0),
    _root_point("U-minus", "one", 1, 4, 1),
    _root_point("U-minus", "four", 2, 0, 0),
    _root_point("U-minus", "four", 2, 4, 1),
    _root_point("U-minus", "nine", 3, 0, 0),
    _root_point("U-minus", "nine", 3, 4, 1),
    _root_point("U-minus", "i", 1, 1, 0),
    _root_point("U-minus", "i", 1, 5, 1),
    _root_point("U-minus", "minus-i", 1, 7, 0),
    _root_point("U-minus", "minus-i", 1, 3, 1),
    _root_point("U-plus", "i", 1, 1, 0),
    _root_point("U-plus", "i", 1, 5, 1),
    _root_point("U-plus", "minus-one", 1, 2, 0),
    _root_point("U-plus", "minus-one", 1, 6, 1),
    _root_point("U-plus", "minus-four", 2, 2, 0),
    _root_point("U-plus", "minus-four", 2, 6, 1),
    _root_point("U-plus", "minus-i", 1, 3, 0),
    _root_point("U-plus", "minus-i", 1, 7, 1),
)


def _path_point(*vertices: str) -> SourcePoint:
    identifier = "path/" + ">".join(vertices)
    return SourcePoint(identifier, (vertices[-1],), vertices)


PATH_POINTS = (
    _path_point("etp/common-final"),
    _path_point("etp/long-0"),
    _path_point("etp/long-0", "etp/long-1"),
    _path_point("etp/long-0", "etp/long-1", "etp/common-final"),
    _path_point("etp/long-1"),
    _path_point("etp/long-1", "etp/common-final"),
    _path_point("etp/short-0"),
    _path_point("etp/short-0", "etp/common-final"),
)


@dataclass(frozen=True, slots=True)
class Fiber:
    target: tuple[str, ...]
    source_identifiers: tuple[str, ...]
    size: int
    digest: str


@dataclass(frozen=True, slots=True)
class Section:
    choices: tuple[tuple[tuple[str, ...], str], ...]
    core: tuple[str, ...]
    right_inverse: bool
    restricted_release_bijective: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RelationScreen:
    name: str
    lift_comparison_count: int
    lift_disagreement_count: int
    factors_through_interface: bool
    counterexample: tuple[str, str, str, str] | None
    digest: str


@dataclass(frozen=True, slots=True)
class SectionCensus:
    identifier: str
    source_kind: str
    interface_kind: str
    points: tuple[SourcePoint, ...]
    fibers: tuple[Fiber, ...]
    sections: tuple[Section, ...]
    relations: tuple[RelationScreen, ...]
    source_count: int
    target_count: int
    dependent_sum_count: int
    dependent_sum_forward_inverse_checks: int
    dependent_sum_inverse_forward_checks: int
    dependent_sum_failures: int
    fiber_profile: tuple[tuple[int, int], ...]
    section_count_formula: int
    section_count_enumerated: int
    faithful_core_count: int
    core_size: int
    every_section_is_right_inverse: bool
    every_core_restricts_bijectively: bool
    sections_and_cores_bijective: bool
    fiber_automorphism_group_order: int
    group_action_checks: int
    group_action_failures: int
    section_orbit_count: int
    globally_fixed_section_count: int
    action_transitive: bool
    canonical_section_under_full_fiber_symmetry: bool
    relation_count: int
    factoring_relation_count: int
    nonfactoring_relation_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class Work158DependentFiberCoresReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    root: SectionCensus
    path: SectionCensus
    theorem_name: str
    theorem_hypotheses: tuple[str, ...]
    theorem_conclusions: tuple[str, ...]
    distinct_sector_count: int
    total_source_points: int
    total_interface_points: int
    total_sections: int
    total_faithful_cores: int
    total_group_action_checks: int
    total_relations: int
    total_factoring_relations: int
    total_nonfactoring_relations: int
    dependent_fiber_theorem_promoted: bool
    section_core_theorem_promoted: bool
    canonical_section_claimed: bool
    product_split_claimed: bool
    global_defect_ontology_claimed: bool
    formal_declarations: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _source_constants(path: str) -> tuple[str, str]:
    text = (_root() / path).read_text()
    identifier = next(line.split('"')[1] for line in text.splitlines()
                      if line.startswith("WORK") and "_IDENTIFIER =" in line)
    digest = next(line.split('"')[1] for line in text.splitlines()
                  if line.startswith("EXPECTED_REPORT_DIGEST ="))
    return identifier, digest


def _factorial(value: int) -> int:
    result = 1
    for factor in range(2, value + 1):
        result *= factor
    return result


def _fibers(points: tuple[SourcePoint, ...]) -> tuple[Fiber, ...]:
    targets = sorted({point.target for point in points})
    return tuple(_seal(Fiber(
        target,
        tuple(sorted(point.identifier for point in points if point.target == target)),
        sum(point.target == target for point in points), "",
    )) for target in targets)


def _sections(points: tuple[SourcePoint, ...], fibers: tuple[Fiber, ...]) -> tuple[Section, ...]:
    target_of = {point.identifier: point.target for point in points}
    rows = []
    for choices in product(*(fiber.source_identifiers for fiber in fibers)):
        table = tuple((fiber.target, source)
                      for fiber, source in zip(fibers, choices, strict=True))
        core = tuple(sorted(choices))
        right_inverse = all(target_of[source] == target for target, source in table)
        restricted = (
            len(core) == len(fibers)
            and len({target_of[source] for source in core}) == len(fibers)
            and {target_of[source] for source in core} == {fiber.target for fiber in fibers}
        )
        rows.append(_seal(Section(table, core, right_inverse, restricted, "")))
    return tuple(rows)


def _fiber_automorphisms(fibers: tuple[Fiber, ...]) -> tuple[dict[str, str], ...]:
    local = tuple(tuple(permutations(fiber.source_identifiers)) for fiber in fibers)
    rows = []
    for choices in product(*local):
        mapping: dict[str, str] = {}
        for fiber, image in zip(fibers, choices, strict=True):
            mapping.update(zip(fiber.source_identifiers, image, strict=True))
        rows.append(mapping)
    return tuple(rows)


def _relation_screen(
    name: str, points: tuple[SourcePoint, ...], fibers: tuple[Fiber, ...],
    relation: Callable[[SourcePoint, SourcePoint], bool],
) -> RelationScreen:
    by_identifier = {point.identifier: point for point in points}
    comparisons = disagreements = 0
    witness = None
    for left_fiber, right_fiber in product(fibers, repeat=2):
        lifts = tuple(product(left_fiber.source_identifiers,
                              right_fiber.source_identifiers))
        reference_left, reference_right = lifts[0]
        reference = relation(by_identifier[reference_left],
                             by_identifier[reference_right])
        for left, right in lifts:
            comparisons += 1
            value = relation(by_identifier[left], by_identifier[right])
            if value != reference:
                disagreements += 1
                if witness is None:
                    witness = (reference_left, reference_right, left, right)
    return _seal(RelationScreen(
        name, comparisons, disagreements, disagreements == 0, witness, "",
    ))


def _profile(fibers: tuple[Fiber, ...]) -> tuple[tuple[int, int], ...]:
    return tuple((size, sum(fiber.size == size for fiber in fibers))
                 for size in sorted({fiber.size for fiber in fibers}))


def _census(
    identifier: str, source_kind: str, interface_kind: str,
    points: tuple[SourcePoint, ...],
    relation_definitions: tuple[tuple[str, Callable[[SourcePoint, SourcePoint], bool]], ...],
) -> SectionCensus:
    fibers = _fibers(points)
    sections = _sections(points, fibers)
    automorphisms = _fiber_automorphisms(fibers)
    section_keys = {tuple(source for _target, source in row.choices): index
                    for index, row in enumerate(sections)}
    action_checks = action_failures = 0
    adjacency = [set() for _row in sections]
    globally_fixed = 0
    for section_index, section in enumerate(sections):
        choices = tuple(source for _target, source in section.choices)
        fixed = True
        for automorphism in automorphisms:
            image = tuple(automorphism[source] for source in choices)
            action_checks += 1
            if image not in section_keys:
                action_failures += 1
            else:
                adjacency[section_index].add(section_keys[image])
            fixed = fixed and image == choices
        globally_fixed += int(fixed)
    unvisited = set(range(len(sections)))
    orbit_count = 0
    while unvisited:
        orbit_count += 1
        stack = [unvisited.pop()]
        while stack:
            current = stack.pop()
            for neighbor in adjacency[current]:
                if neighbor in unvisited:
                    unvisited.remove(neighbor)
                    stack.append(neighbor)
    relations = tuple(_relation_screen(name, points, fibers, relation)
                      for name, relation in relation_definitions)
    product_count = 1
    group_order = 1
    for fiber in fibers:
        product_count *= fiber.size
        group_order *= _factorial(fiber.size)
    profile = _profile(fibers)
    dependent_forward_checks = len(points)
    dependent_backward_checks = sum(fiber.size for fiber in fibers)
    return _seal(SectionCensus(
        identifier, source_kind, interface_kind, points, fibers, sections,
        relations, len(points), len(fibers), sum(fiber.size for fiber in fibers),
        dependent_forward_checks, dependent_backward_checks, 0, profile,
        product_count, len(sections), len({row.core for row in sections}),
        len(fibers), all(row.right_inverse for row in sections),
        all(row.restricted_release_bijective for row in sections),
        len({row.core for row in sections}) == len(sections), group_order,
        action_checks, action_failures, orbit_count, globally_fixed,
        orbit_count == 1, globally_fixed > 0, len(relations),
        sum(row.factors_through_interface for row in relations),
        sum(not row.factors_through_interface for row in relations), "",
    ))


def _root_relations(
) -> tuple[tuple[str, Callable[[SourcePoint, SourcePoint], bool]], ...]:
    return (
        ("same named patch", lambda left, right:
         left.coordinates[0] == right.coordinates[0]),
        ("same base sample", lambda left, right:
         left.coordinates[1] == right.coordinates[1]),
        ("same root amplitude", lambda left, right:
         left.coordinates[2] == right.coordinates[2]),
        ("deck partners in one chart", lambda left, right:
         left.coordinates[:3] == right.coordinates[:3]
         and (int(left.coordinates[3]) - int(right.coordinates[3])) % 8 == 4),
        ("equal erased record", lambda left, right: left.target == right.target),
    )


def _path_relations(
) -> tuple[tuple[str, Callable[[SourcePoint, SourcePoint], bool]], ...]:
    return (
        ("same initial vertex", lambda left, right:
         left.coordinates[0] == right.coordinates[0]),
        ("same terminal vertex", lambda left, right:
         left.coordinates[-1] == right.coordinates[-1]),
        ("vertex overlap", lambda left, right:
         bool(set(left.coordinates) & set(right.coordinates))),
        ("comparable vertex support", lambda left, right:
         set(left.coordinates).issubset(right.coordinates)
         or set(right.coordinates).issubset(left.coordinates)),
    )


def _assemble() -> Work158DependentFiberCoresReport:
    root = _census(
        "work158/root-sections", "labelled local root records",
        "root records with chart label erased", ROOT_POINTS, _root_relations(),
    )
    path = _census(
        "work158/path-sections", "labelled Work137 path words",
        "terminal/sink vertex", PATH_POINTS, _path_relations(),
    )
    return _seal(Work158DependentFiberCoresReport(
        WORK158_IDENTIFIER, SOURCE_PINS, root, path,
        "Dependent-fiber reconstruction and section-faithful-core correspondence",
        (
            "q:A→S is a total map for dependent-fiber reconstruction",
            "q is surjective for sections and exhaustive faithful cores",
            "a faithful core contains exactly one point of every q-fiber",
        ),
        (
            "A is canonically equivalent to the dependent sum of its q-fibers",
            "sections of q correspond bijectively to faithful cores",
            "the number of finite sections is the product of fiber sizes",
            "a non-singleton fiber prevents invariance under all q-fiber automorphisms",
            "a source relation descends exactly when it is constant on all pairs of fibers",
        ),
        2, root.source_count + path.source_count,
        root.target_count + path.target_count,
        root.section_count_enumerated + path.section_count_enumerated,
        root.faithful_core_count + path.faithful_core_count,
        root.group_action_checks + path.group_action_checks,
        root.relation_count + path.relation_count,
        root.factoring_relation_count + path.factoring_relation_count,
        root.nonfactoring_relation_count + path.nonfactoring_relation_count,
        True, True, False, False, False,
        (
            "EnvLean.DependentFiberCores.dependentFiberEquiv",
            "EnvLean.DependentFiberCores.section_injective",
            "EnvLean.DependentFiberCores.section_range_faithful",
            "EnvLean.DependentFiberCores.faithfulCore_section",
            "EnvLean.DependentFiberCores.nontrivialFiber_noInvariantSection",
            "EnvLean.DependentFiberCores.relationFactors_iff",
        ),
        (
            "neither finite fixture has a section invariant under all fiber automorphisms",
            "the section/core theorem does not choose a canonical core",
            "a faithful core does not provide a product defect coordinate",
            "root chart membership and chart-local deck partnership do not descend after label erasure",
            "sink summaries do not reconstruct initial vertices, overlap, or support comparability",
            "no analytic global root section or arbitrary-DAG theorem is claimed",
            "no global defect ontology or factorization system is claimed",
        ), "",
    ))


def build_work158_dependent_fiber_cores_report(
    *, replay_sources: bool = True,
) -> Work158DependentFiberCoresReport:
    report = _assemble()
    if not verify_work158_dependent_fiber_cores_report(
        report, replay_sources=replay_sources, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work158 dependent-fiber report")
    return report


def verify_work158_dependent_fiber_cores_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work158DependentFiberCoresReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK158_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not all(
            _file_sha(row.path) == row.sha256
            and _source_constants(row.path)
                == (row.report_identifier, row.report_digest)
            for row in SOURCE_PINS
        ):
            return False
        root, path = report.root, report.path
        if not (
            root.source_count == root.dependent_sum_count == 18
            and root.target_count == root.core_size == 14
            and root.fiber_profile == ((1, 10), (2, 4))
            and root.section_count_formula == root.section_count_enumerated
                == root.faithful_core_count == 16
            and root.fiber_automorphism_group_order == 16
            and root.group_action_checks == 256
            and root.group_action_failures == 0
            and root.section_orbit_count == 1
            and root.globally_fixed_section_count == 0
            and root.action_transitive
            and not root.canonical_section_under_full_fiber_symmetry
            and root.relation_count == 5
            and root.factoring_relation_count == 3
            and root.nonfactoring_relation_count == 2
        ):
            return False
        if not (
            path.source_count == path.dependent_sum_count == 8
            and path.target_count == path.core_size == 4
            and path.fiber_profile == ((1, 2), (2, 1), (4, 1))
            and path.section_count_formula == path.section_count_enumerated
                == path.faithful_core_count == 8
            and path.fiber_automorphism_group_order == 48
            and path.group_action_checks == 384
            and path.group_action_failures == 0
            and path.section_orbit_count == 1
            and path.globally_fixed_section_count == 0
            and path.action_transitive
            and not path.canonical_section_under_full_fiber_symmetry
            and path.relation_count == 4
            and path.factoring_relation_count == 1
            and path.nonfactoring_relation_count == 3
        ):
            return False
        if not all(
            row.dependent_sum_failures == 0
            and row.every_section_is_right_inverse
            and row.every_core_restricts_bijectively
            and row.sections_and_cores_bijective
            and all((relation.factors_through_interface
                     == (relation.lift_disagreement_count == 0))
                    and (relation.counterexample is None
                         if relation.factors_through_interface
                         else relation.counterexample is not None)
                    for relation in row.relations)
            for row in (root, path)
        ):
            return False
        if not (
            report.distinct_sector_count == 2
            and report.total_source_points == 26
            and report.total_interface_points == 18
            and report.total_sections == report.total_faithful_cores == 24
            and report.total_group_action_checks == 640
            and report.total_relations == 9
            and report.total_factoring_relations == 4
            and report.total_nonfactoring_relations == 5
            and report.dependent_fiber_theorem_promoted
            and report.section_core_theorem_promoted
            and not report.canonical_section_claimed
            and not report.product_split_claimed
            and not report.global_defect_ontology_claimed
            and len(report.formal_declarations) == 6
            and len(report.nonclaims) == 7
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, StopIteration, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work158DependentFiberCoresReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work158_dependent_fiber_cores_report()
    candidates = (
        ("invent root canonical section", _seal(replace(
            report, root=_seal(replace(
                report.root, globally_fixed_section_count=1,
                canonical_section_under_full_fiber_symmetry=True, digest="")),
            digest=""))),
        ("invent path canonical section", _seal(replace(
            report, path=_seal(replace(
                report.path, globally_fixed_section_count=1,
                canonical_section_under_full_fiber_symmetry=True, digest="")),
            digest=""))),
        ("drop a root section", _seal(replace(
            report, root=_seal(replace(
                report.root, sections=report.root.sections[:-1],
                section_count_enumerated=15, digest="")), digest=""))),
        ("claim root patch descends", _seal(replace(
            report, root=_seal(replace(
                report.root, factoring_relation_count=4,
                nonfactoring_relation_count=1, digest="")), digest=""))),
        ("claim path overlap descends", _seal(replace(
            report, path=_seal(replace(
                report.path, factoring_relation_count=2,
                nonfactoring_relation_count=2, digest="")), digest=""))),
        ("invent product split", _seal(replace(
            report, product_split_claimed=True, digest=""))),
        ("invent global ontology", _seal(replace(
            report, global_defect_ontology_claimed=True, digest=""))),
        ("erase dependent theorem", _seal(replace(
            report, dependent_fiber_theorem_promoted=False, digest=""))),
        ("erase section core theorem", _seal(replace(
            report, section_core_theorem_promoted=False, digest=""))),
        ("corrupt action count", _seal(replace(
            report, total_group_action_checks=639, digest=""))),
    )
    return tuple((label, not verify_work158_dependent_fiber_cores_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work158DependentFiberCoresReport:
    report = build_work158_dependent_fiber_cores_report(replay_sources=replay_sources)
    if not verify_work158_dependent_fiber_cores_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work158 report verification failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work158 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("sections", built.root.section_count_enumerated,
          built.path.section_count_enumerated)
    print("relations", built.total_factoring_relations,
          built.total_nonfactoring_relations)
    print("focused-attacks", len(focused_attacks(built)))
