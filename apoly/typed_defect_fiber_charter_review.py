"""Independent Work-157 reconstruction and lazy public comparison.

The clean phase reconstructs the five-probe charter without importing the
production module.  The public phase loads production only after the clean
result is sealed and compares typed projections and mutation rejection.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "PinReview", "CleanProbe",
    "CleanWork157Review", "PublicComparison", "Work157IndependentReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work157_independent_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work157-typed-defect-fiber-charter-clean-review/v1"
PUBLIC_MODULE_SHA256 = "d8c6c018b35b3263b73a30fb668ac85f6ce536906729197fb2ad09f6a8420ce6"
PUBLIC_REPORT_DIGEST = "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2"
EXPECTED_CLEAN_DIGEST = "d872768c1f9ca41a81583c5ac5e7d85571bc574c9efd0c35da11e2ae5e63f388"
EXPECTED_PUBLIC_DIGEST = "2f1f30410e1d6887899f47ca745dd96923e6a3581676fffd2c55d8b0fbd191fe"
EXPECTED_COMBINED_DIGEST = "18f7ff92a0c8c90323e03be27e3863f1f6cf6580e2a7cf55bbf75b1476301c48"


SOURCE_ROWS = (
    (149, "apoly/colored_p4_tower.py",
     "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3"),
    (150, "apoly/root_eml_branch_cover.py",
     "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca"),
    (151, "apoly/factor_graph_adapter.py",
     "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2"),
    (152, "apoly/coefficient_micro_adapter.py",
     "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9"),
    (153, "apoly/branching_reconstruction.py",
     "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e"),
    (155, "apoly/faithful_interface_reconstruction.py",
     "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9"),
    (156, "apoly/composable_adapter_synthesis.py",
     "ff26ed9d8fd2083dcd775ca4c1b45e37feba5547bf31c54e7404a3c661109fca"),
)


@dataclass(frozen=True, slots=True)
class PinReview:
    work: int
    path: str
    expected_sha256: str
    actual_sha256: str
    exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanProbe:
    lane: str
    release_leg_count: int
    source_target_measures: tuple[tuple[int, int], ...]
    fiber_profiles: tuple[tuple[tuple[int, int], ...], ...]
    kernel_measures: tuple[int, ...]
    dependent_fibers_present: bool
    sections_completed: bool
    product_split_proved: bool
    transport_completed: bool
    metric_completed: bool
    supplied_cells: int
    next_work: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork157Review:
    identifier: str
    pins: tuple[PinReview, ...]
    probes: tuple[CleanProbe, ...]
    priority_order: tuple[str, ...]
    release_leg_count: int
    measured_defect_count: int
    completed_construction_count: int
    candidate_corpus_complete: bool
    global_ontology_claimed: bool
    production_imported: bool
    nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    production_report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attack_rows: tuple[tuple[str, bool], ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work157IndependentReview:
    identifier: str
    clean: CleanWork157Review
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


def _pin_reviews() -> tuple[PinReview, ...]:
    return tuple(_seal(PinReview(
        work, path, expected, _file_sha(path), _file_sha(path) == expected, "",
    )) for work, path, expected in SOURCE_ROWS)


def build_clean_room_review() -> CleanWork157Review:
    probes = tuple(_seal(row) for row in (
        CleanProbe(
            "root-chart-erasure", 1, ((18, 14),), (((1, 10), (2, 4)),),
            (4,), True, False, False, False, False, 0, 158, "",
        ),
        CleanProbe(
            "path-to-sink", 1, ((8, 4),), (((1, 2), (2, 1), (4, 1)),),
            (4,), True, False, False, False, False, 0, 158, "",
        ),
        CleanProbe(
            "raw-fresh-factorization", 1, ((81, 27),), (((3, 27),),),
            (54,), True, False, False, False, False, 0, 159, "",
        ),
        CleanProbe(
            "work2-current-coefficients", 2, ((16, 2), (8, 2)),
            (((8, 2),), ((4, 2),)), (8, 4), True, False, False, False,
            False, 0, 159, "",
        ),
        CleanProbe(
            "colored-p4-tower", 1, ((70, 60),), ((),), (10,), True,
            False, False, False, False, 0, 160, "",
        ),
    ))
    return _seal(CleanWork157Review(
        REVIEW_IDENTIFIER, _pin_reviews(), probes,
        ("root-chart-erasure", "path-to-sink", "raw-fresh-factorization",
         "work2-current-coefficients", "colored-p4-tower"),
        6, 6, 0, False, False, False,
        (
            "no section census is complete",
            "no product split or nonsplitting theorem is promoted",
            "no transport, metric, descent, or higher-cell result is promoted",
            "the finite candidate corpus is not complete",
            "the registry is not a global ontology",
        ), "",
    ))


def verify_clean_room_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanWork157Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review() or report.identifier != REVIEW_IDENTIFIER:
            return False
        if replay_sources and not all(row.exact for row in report.pins):
            return False
        if not (
            len(report.pins) == 7 and len(report.probes) == 5
            and report.release_leg_count == report.measured_defect_count == 6
            and report.completed_construction_count == 0
            and sum(row.release_leg_count for row in report.probes) == 6
            and all(row.dependent_fibers_present for row in report.probes)
            and all(not row.sections_completed and not row.product_split_proved
                    and not row.transport_completed and not row.metric_completed
                    and row.supplied_cells == 0 for row in report.probes)
            and not report.candidate_corpus_complete
            and not report.global_ontology_claimed
            and not report.production_imported and len(report.nonclaims) == 5
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, TypeError, ValueError):
        return False


def _load_public():
    path = _root() / "apoly/typed_defect_fiber_charter.py"
    name = "work157_public_for_review"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load Work157 production module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def review_public_artifacts(
    clean: CleanWork157Review | None = None,
) -> Work157IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean reconstruction")
    public = _load_public()
    report = public.build_work157_typed_defect_fiber_charter_report()
    rows = (
        ("identifier", report.identifier == public.WORK157_IDENTIFIER),
        ("report digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("source works", tuple(row.work for row in report.source_pins)
         == tuple(row.work for row in clean.pins)),
        ("source hashes", tuple(row.sha256 for row in report.source_pins)
         == tuple(row.expected_sha256 for row in clean.pins)),
        ("probe count", report.probe_count == len(clean.probes) == 5),
        ("release legs", report.release_leg_count == clean.release_leg_count == 6),
        ("measured defects", report.measured_defect_count
         == clean.measured_defect_count == 6),
        ("priority", tuple(row.value for row in report.priority_order)
         == clean.priority_order),
        ("lanes", tuple(row.lane.value for row in report.probes)
         == tuple(row.lane for row in clean.probes)),
        ("leg counts", tuple(len(row.release_legs) for row in report.probes)
         == tuple(row.release_leg_count for row in clean.probes)),
        ("measures", tuple(tuple((leg.source_measure, leg.target_measure)
                                 for leg in row.release_legs)
                            for row in report.probes)
         == tuple(row.source_target_measures for row in clean.probes)),
        ("fiber profiles", tuple(tuple(leg.fiber_profile for leg in row.release_legs)
                                 for row in report.probes)
         == tuple(row.fiber_profiles for row in clean.probes)),
        ("kernel measures", tuple(tuple(leg.kernel_measure for leg in row.release_legs)
                                  for row in report.probes)
         == tuple(row.kernel_measures for row in clean.probes)),
        ("all dependent fibers present", all(
            row.dependent_fiber_state.value == "present" for row in report.probes)),
        ("no sections complete", report.completed_section_census_count
         == clean.completed_construction_count == 0),
        ("no product split", report.proved_product_split_count == 0),
        ("no nonsplit theorem", report.proved_nonsplit_count == 0),
        ("no descent or transport", report.completed_descent_count
         == report.completed_transport_count == 0),
        ("no metric or cell", report.completed_metric_count
         == report.supplied_comparison_cell_count == 0),
        ("no ontology", not report.candidate_corpus_complete
         and not report.global_factorization_system_claimed
         and not report.global_defect_ontology_claimed),
    )
    attacks = public.focused_attacks(report)
    comparison = _seal(PublicComparison(
        _file_sha("apoly/typed_defect_fiber_charter.py"), report.digest,
        rows, attacks, clean.digest, "",
    ))
    return _seal(Work157IndependentReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def verify_work157_independent_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work157IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, replay_sources=replay_sources,
            require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        if not (
            public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.production_report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 20
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attack_rows) == 10
            and all(value for _label, value in public.production_attack_rows)
            and report == review_public_artifacts(report.clean)
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work157IndependentReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("claim production imported cleanly", _seal(replace(
            clean, production_imported=True, digest=""))),
        ("erase a probe", _seal(replace(
            clean, probes=clean.probes[:-1], digest=""))),
        ("invent completed construction", _seal(replace(
            clean, completed_construction_count=1, digest=""))),
        ("claim corpus complete", _seal(replace(
            clean, candidate_corpus_complete=True, digest=""))),
        ("claim ontology", _seal(replace(
            clean, global_ontology_claimed=True, digest=""))),
        ("corrupt priority", _seal(replace(
            clean, priority_order=tuple(reversed(clean.priority_order)), digest=""))),
        ("corrupt leg count", _seal(replace(
            clean, release_leg_count=5, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work157IndependentReview:
    report = review_public_artifacts()
    if not verify_work157_independent_review(report):
        raise AssertionError("Work157 independent review failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work157 review attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("focused-attacks", len(focused_attacks(built)))
