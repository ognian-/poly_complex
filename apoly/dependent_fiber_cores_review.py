"""Independent reconstruction of Work 158 finite section censuses."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from typing import Callable


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "FORMAL_MODULE_SHA256", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_DIGEST", "EXPECTED_COMBINED_DIGEST", "CleanRelation",
    "CleanCensus", "CleanWork158Review", "PublicComparison",
    "Work158IndependentReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work158_independent_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work158-dependent-fiber-cores-clean-review/v1"
PUBLIC_MODULE_SHA256 = "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910"
PUBLIC_REPORT_DIGEST = "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48"
FORMAL_MODULE_SHA256 = "8993a18c8c1222ddf4c7bce936b9279c8301a646324c49b44827ba2187721812"
EXPECTED_CLEAN_DIGEST = "8e626b32c8d1bf17e9995591e7f86a0a82e560769c8a700c1a2e432bc4a3c1d9"
EXPECTED_PUBLIC_DIGEST = "f93472cd3615e4ac4723d0f21f8043e58fc5e119a125f20c6da94ae747de4425"
EXPECTED_COMBINED_DIGEST = "fb8eeada257d1c5926488c6e4cb97b1ee4e8588513a684b14383164a2a44429e"


ROOT_ROWS = (
    ("m/one/0", "m", "one", 1, 0), ("m/one/4", "m", "one", 1, 4),
    ("m/four/0", "m", "four", 2, 0), ("m/four/4", "m", "four", 2, 4),
    ("m/nine/0", "m", "nine", 3, 0), ("m/nine/4", "m", "nine", 3, 4),
    ("m/i/1", "m", "i", 1, 1), ("m/i/5", "m", "i", 1, 5),
    ("m/mi/7", "m", "minus-i", 1, 7), ("m/mi/3", "m", "minus-i", 1, 3),
    ("p/i/1", "p", "i", 1, 1), ("p/i/5", "p", "i", 1, 5),
    ("p/mo/2", "p", "minus-one", 1, 2), ("p/mo/6", "p", "minus-one", 1, 6),
    ("p/mf/2", "p", "minus-four", 2, 2), ("p/mf/6", "p", "minus-four", 2, 6),
    ("p/mi/3", "p", "minus-i", 1, 3), ("p/mi/7", "p", "minus-i", 1, 7),
)

PATH_ROWS = (
    ("f", ("f",)), ("l0", ("l0",)), ("l0-l1", ("l0", "l1")),
    ("l0-l1-f", ("l0", "l1", "f")), ("l1", ("l1",)),
    ("l1-f", ("l1", "f")), ("s0", ("s0",)), ("s0-f", ("s0", "f")),
)


@dataclass(frozen=True, slots=True)
class CleanRelation:
    name: str
    checks: int
    disagreements: int
    factors: bool
    witness_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanCensus:
    lane: str
    source_count: int
    target_count: int
    profile: tuple[tuple[int, int], ...]
    section_formula: int
    enumerated_sections: int
    distinct_cores: int
    core_size: int
    group_order: int
    action_checks: int
    action_failures: int
    orbit_count: int
    fixed_sections: int
    relations: tuple[CleanRelation, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork158Review:
    identifier: str
    root: CleanCensus
    path: CleanCensus
    total_sections: int
    total_action_checks: int
    factoring_relations: int
    nonfactoring_relations: int
    theorem_promotion_recommended: bool
    canonical_section_recommended: bool
    product_split_recommended: bool
    production_imported: bool
    nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[tuple[str, bool], ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work158IndependentReview:
    identifier: str
    clean: CleanWork158Review
    public: PublicComparison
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


def _factorial(value: int) -> int:
    answer = 1
    for factor in range(2, value + 1):
        answer *= factor
    return answer


def _compute(
    lane: str, rows: tuple[tuple[str, tuple[str, ...], tuple[str, ...]], ...],
    relation_defs: tuple[tuple[str, Callable[[tuple[str, ...], tuple[str, ...]], bool]], ...],
) -> CleanCensus:
    identifiers = tuple(row[0] for row in rows)
    source = {row[0]: row[1] for row in rows}
    target = {row[0]: row[2] for row in rows}
    targets = tuple(sorted(set(target.values())))
    fibers = tuple(tuple(item for item in identifiers if target[item] == value)
                   for value in targets)
    sections = tuple(product(*fibers))
    cores = {tuple(sorted(section)) for section in sections}
    permutations_by_fiber = tuple(tuple(permutations(fiber)) for fiber in fibers)
    automorphisms = []
    for local_images in product(*permutations_by_fiber):
        mapping = {}
        for fiber, image in zip(fibers, local_images, strict=True):
            mapping.update(zip(fiber, image, strict=True))
        automorphisms.append(mapping)
    section_index = {section: index for index, section in enumerate(sections)}
    adjacency = [set() for _section in sections]
    action_checks = action_failures = fixed = 0
    for index, section in enumerate(sections):
        globally_fixed = True
        for automorphism in automorphisms:
            image = tuple(automorphism[item] for item in section)
            action_checks += 1
            if image not in section_index:
                action_failures += 1
            else:
                adjacency[index].add(section_index[image])
            globally_fixed = globally_fixed and image == section
        fixed += int(globally_fixed)
    remaining = set(range(len(sections)))
    orbits = 0
    while remaining:
        orbits += 1
        stack = [remaining.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
    relations = []
    for name, relation in relation_defs:
        checks = disagreements = 0
        for left_fiber, right_fiber in product(fibers, repeat=2):
            pairs = tuple(product(left_fiber, right_fiber))
            reference = relation(source[pairs[0][0]], source[pairs[0][1]])
            for left, right in pairs:
                checks += 1
                disagreements += int(relation(source[left], source[right]) != reference)
        relations.append(_seal(CleanRelation(
            name, checks, disagreements, disagreements == 0,
            disagreements > 0, "",
        )))
    sizes = tuple(len(fiber) for fiber in fibers)
    profile = tuple((size, sizes.count(size)) for size in sorted(set(sizes)))
    section_formula = 1
    group_order = 1
    for size in sizes:
        section_formula *= size
        group_order *= _factorial(size)
    return _seal(CleanCensus(
        lane, len(rows), len(targets), profile, section_formula, len(sections),
        len(cores), len(targets), group_order, action_checks, action_failures,
        orbits, fixed, tuple(relations), "",
    ))


def _root_census() -> CleanCensus:
    rows = tuple((identifier, (patch, sample, str(amplitude), str(phase)),
                  (sample, str(amplitude), str(phase)))
                 for identifier, patch, sample, amplitude, phase in ROOT_ROWS)
    relations = (
        ("same named patch", lambda a, b: a[0] == b[0]),
        ("same base sample", lambda a, b: a[1] == b[1]),
        ("same root amplitude", lambda a, b: a[2] == b[2]),
        ("deck partners in one chart", lambda a, b:
         a[:3] == b[:3] and (int(a[3]) - int(b[3])) % 8 == 4),
        ("equal erased record", lambda a, b: a[1:] == b[1:]),
    )
    return _compute("root", rows, relations)


def _path_census() -> CleanCensus:
    rows = tuple((identifier, vertices, (vertices[-1],))
                 for identifier, vertices in PATH_ROWS)
    relations = (
        ("same initial vertex", lambda a, b: a[0] == b[0]),
        ("same terminal vertex", lambda a, b: a[-1] == b[-1]),
        ("vertex overlap", lambda a, b: bool(set(a) & set(b))),
        ("comparable vertex support", lambda a, b:
         set(a).issubset(b) or set(b).issubset(a)),
    )
    return _compute("path", rows, relations)


def build_clean_room_review() -> CleanWork158Review:
    root = _root_census()
    path = _path_census()
    factoring = sum(row.factors for census in (root, path)
                    for row in census.relations)
    return _seal(CleanWork158Review(
        REVIEW_IDENTIFIER, root, path,
        root.enumerated_sections + path.enumerated_sections,
        root.action_checks + path.action_checks, factoring,
        9 - factoring, True, False, False, False,
        (
            "fiber symmetry selects no section",
            "section/core correspondence supplies no product coordinate",
            "five source relations fail to descend",
            "root and path ontologies remain distinct",
        ), "",
    ))


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanWork158Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        root, path = report.root, report.path
        return (
            root.source_count == 18 and root.target_count == 14
            and root.profile == ((1, 10), (2, 4))
            and root.section_formula == root.enumerated_sections
                == root.distinct_cores == 16
            and root.group_order == 16 and root.action_checks == 256
            and root.action_failures == 0 and root.orbit_count == 1
            and root.fixed_sections == 0
            and path.source_count == 8 and path.target_count == 4
            and path.profile == ((1, 2), (2, 1), (4, 1))
            and path.section_formula == path.enumerated_sections
                == path.distinct_cores == 8
            and path.group_order == 48 and path.action_checks == 384
            and path.action_failures == 0 and path.orbit_count == 1
            and path.fixed_sections == 0
            and report.total_sections == 24 and report.total_action_checks == 640
            and report.factoring_relations == 4
            and report.nonfactoring_relations == 5
            and report.theorem_promotion_recommended
            and not report.canonical_section_recommended
            and not report.product_split_recommended
            and not report.production_imported and len(report.nonclaims) == 4
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, TypeError, ValueError):
        return False


def _load_public():
    name = "work158_public_for_review"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(
        name, _root() / "apoly/dependent_fiber_cores.py",
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load Work158 production")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def review_public_artifacts(
    clean: CleanWork158Review | None = None,
) -> Work158IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work158 review")
    public = _load_public()
    report = public.build_work158_dependent_fiber_cores_report()
    rows = (
        ("identifier", report.identifier == public.WORK158_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("root source", report.root.source_count == clean.root.source_count),
        ("root target", report.root.target_count == clean.root.target_count),
        ("root profile", report.root.fiber_profile == clean.root.profile),
        ("root sections", report.root.section_count_enumerated
         == clean.root.enumerated_sections),
        ("root cores", report.root.faithful_core_count == clean.root.distinct_cores),
        ("root group", report.root.fiber_automorphism_group_order
         == clean.root.group_order),
        ("root actions", report.root.group_action_checks == clean.root.action_checks),
        ("root fixed", report.root.globally_fixed_section_count
         == clean.root.fixed_sections),
        ("root relations", tuple((row.name, row.lift_disagreement_count)
                                 for row in report.root.relations)
         == tuple((row.name, row.disagreements) for row in clean.root.relations)),
        ("path source", report.path.source_count == clean.path.source_count),
        ("path target", report.path.target_count == clean.path.target_count),
        ("path profile", report.path.fiber_profile == clean.path.profile),
        ("path sections", report.path.section_count_enumerated
         == clean.path.enumerated_sections),
        ("path cores", report.path.faithful_core_count == clean.path.distinct_cores),
        ("path group", report.path.fiber_automorphism_group_order
         == clean.path.group_order),
        ("path actions", report.path.group_action_checks == clean.path.action_checks),
        ("path fixed", report.path.globally_fixed_section_count
         == clean.path.fixed_sections),
        ("path relations", tuple((row.name, row.lift_disagreement_count)
                                 for row in report.path.relations)
         == tuple((row.name, row.disagreements) for row in clean.path.relations)),
        ("totals", (report.total_sections, report.total_group_action_checks)
         == (clean.total_sections, clean.total_action_checks)),
        ("relation totals", (report.total_factoring_relations,
                             report.total_nonfactoring_relations)
         == (clean.factoring_relations, clean.nonfactoring_relations)),
        ("promotions", report.dependent_fiber_theorem_promoted
         and report.section_core_theorem_promoted),
        ("no canonical section", not report.canonical_section_claimed),
        ("no product or ontology", not report.product_split_claimed
         and not report.global_defect_ontology_claimed),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/dependent_fiber_cores.py"),
        _file_sha("env-lean/EnvLean/DependentFiberCores.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work158IndependentReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def verify_work158_independent_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work158IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 25
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attacks) == 10
            and all(value for _label, value in public.production_attacks)
            and report == review_public_artifacts(report.clean)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work158IndependentReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("invent root fixed section", _seal(replace(
            clean, root=_seal(replace(clean.root, fixed_sections=1, digest="")),
            digest=""))),
        ("invent path fixed section", _seal(replace(
            clean, path=_seal(replace(clean.path, fixed_sections=1, digest="")),
            digest=""))),
        ("drop root section", _seal(replace(
            clean, root=_seal(replace(clean.root, enumerated_sections=15, digest="")),
            digest=""))),
        ("claim canonical section", _seal(replace(
            clean, canonical_section_recommended=True, digest=""))),
        ("claim product split", _seal(replace(
            clean, product_split_recommended=True, digest=""))),
        ("corrupt relation count", _seal(replace(
            clean, factoring_relations=5, nonfactoring_relations=4, digest=""))),
        ("claim production import", _seal(replace(
            clean, production_imported=True, digest=""))),
        ("erase promotion", _seal(replace(
            clean, theorem_promotion_recommended=False, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work158IndependentReview:
    report = review_public_artifacts()
    if not verify_work158_independent_review(report):
        raise AssertionError("Work158 independent review failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work158 review attack accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("focused-attacks", len(focused_attacks(built)))
