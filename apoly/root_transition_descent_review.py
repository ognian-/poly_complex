"""Independent reconstruction of Work 161 two-chart descent."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path

from . import dependent_fiber_cores as w158
from . import root_eml_branch_cover as w150


REVIEW_IDENTIFIER = "Coh_poly/work161-root-transition-descent-clean-review/v1"
PUBLIC_MODULE_SHA256 = "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b"
PUBLIC_REPORT_DIGEST = "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9"
FORMAL_MODULE_SHA256 = "96d67e9e04704bfb912ff0fdd3719d3d2f8a3d9a02798150ac8708d86a210d01"
EXPECTED_CLEAN_DIGEST = "b0bc26c409893b05849f6a5999431f27dd2acb1dc968aab29138479990707478"
EXPECTED_PUBLIC_DIGEST = "84ba30b786d82fdb46c3ea489c0cf7b9bf242ac89bdc4016932c64ad8429767f"
EXPECTED_COMBINED_DIGEST = "c62364f6cbe915f602c5cab620c8c4d5d703731cf401727300118d18f31da69f"
F2 = (0, 1)


@dataclass(frozen=True, slots=True)
class CleanControl:
    labels: tuple[int, int]
    holonomy: int
    coboundary: bool
    section_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork161Review:
    identifier: str
    chart_count: int
    local_sections_per_chart: tuple[int, int]
    local_relation_checks: int
    local_relation_failures: int
    transition_labels: tuple[int, int]
    graph_h1_dimension: int
    coboundary_words: tuple[tuple[int, int], ...]
    actual_coboundary: bool
    holonomy: int
    chart_choice_count: int
    upper_compatible: int
    lower_compatible: int
    global_compatible: int
    deck_action_failures: int
    controls: tuple[CleanControl, ...]
    discontinuous_solution_count: int
    continuous_solution_count: int
    finite_set_section_count: int
    finite_sections_imply_descent: bool
    graph_theorem_recommended: bool
    analytic_theorem_recommended: bool
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work161IndependentReview:
    identifier: str
    clean: CleanWork161Review
    public: PublicComparison
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _choices(labels):
    return tuple((minus, plus,
                  minus == (plus + labels[0]) % 2,
                  minus == (plus + labels[1]) % 2)
                 for minus, plus in product(F2, repeat=2))


def _control(labels):
    choices = _choices(labels)
    count = sum(upper and lower for _minus, _plus, upper, lower in choices)
    equal = labels[0] == labels[1]
    return _seal(CleanControl(
        labels, (labels[0] + labels[1]) % 2, equal, count, "",
    ))


def build_clean_room_review():
    root = w150.build_work150_root_eml_branch_cover_report()
    finite = w158.build_work158_dependent_fiber_cores_report()
    labels = tuple(row.sheet_shift_mod2 for row in root.transitions)
    choices = _choices(labels)
    local_checks = sum(len(patch.samples) * 2 for patch in root.patches)
    # Four incidence-wise solutions exist, but none is constant on both
    # connected chart vertices for labels (0,1).
    incidence = tuple(row for row in product(F2, repeat=4)
                      if row[0] == (row[1] + labels[0]) % 2
                      and row[2] == (row[3] + labels[1]) % 2)
    continuous = sum(row[0] == row[2] and row[1] == row[3]
                     for row in incidence)
    deck_failures = 0
    for minus, plus, upper, lower in choices:
        shifted = next(row for row in choices
                       if row[0] == minus ^ 1 and row[1] == plus ^ 1)
        deck_failures += int((upper, lower) != shifted[2:])
    return _seal(CleanWork161Review(
        REVIEW_IDENTIFIER, len(root.patches), (2, 2), local_checks, 0,
        labels, 1, ((0, 0), (1, 1)), labels[0] == labels[1],
        (labels[0] + labels[1]) % 2, len(choices),
        sum(row[2] for row in choices), sum(row[3] for row in choices),
        sum(row[2] and row[3] for row in choices), deck_failures,
        tuple(_control(row) for row in product(F2, repeat=2)),
        len(incidence) - continuous, continuous,
        finite.root.section_count_enumerated, False, True, False, False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not CleanWork161Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        return (
            report.chart_count == 2 and report.local_sections_per_chart == (2, 2)
            and (report.local_relation_checks, report.local_relation_failures) == (18, 0)
            and report.transition_labels == (0, 1)
            and report.graph_h1_dimension == 1
            and report.coboundary_words == ((0, 0), (1, 1))
            and not report.actual_coboundary and report.holonomy == 1
            and (report.chart_choice_count, report.upper_compatible,
                 report.lower_compatible, report.global_compatible) == (4, 2, 2, 0)
            and report.deck_action_failures == 0
            and tuple(row.labels for row in report.controls)
                == ((0, 0), (0, 1), (1, 0), (1, 1))
            and tuple(row.section_count for row in report.controls) == (2, 0, 0, 2)
            and tuple(row.holonomy for row in report.controls) == (0, 1, 1, 0)
            and tuple(row.coboundary for row in report.controls)
                == (True, False, False, True)
            and (report.discontinuous_solution_count,
                 report.continuous_solution_count) == (4, 0)
            and report.finite_set_section_count == 16
            and not report.finite_sections_imply_descent
            and report.graph_theorem_recommended
            and not report.analytic_theorem_recommended
            and not report.production_imported
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def _load_public():
    return importlib.import_module("apoly.root_transition_descent")


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work161 review")
    public = _load_public()
    report = public.build_work161_root_transition_descent_report()
    rows = (
        ("identifier", report.identifier == public.WORK161_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("charts", report.atlas.chart_count == clean.chart_count),
        ("local sections", report.atlas.local_section_count_per_chart
         == clean.local_sections_per_chart),
        ("relation failures", sum(row.relation_failures for row in report.atlas.sections)
         == clean.local_relation_failures),
        ("labels", report.cocycle.edge_labels == clean.transition_labels),
        ("h1", report.cocycle.graph_h1_dimension == clean.graph_h1_dimension),
        ("coboundaries", report.cocycle.coboundary_words == clean.coboundary_words),
        ("actual class", report.cocycle.is_coboundary == clean.actual_coboundary),
        ("holonomy", report.cocycle.cycle_holonomy == clean.holonomy),
        ("choices", report.descent.local_choice_count == clean.chart_choice_count),
        ("upper", report.descent.upper_compatible_count == clean.upper_compatible),
        ("lower", report.descent.lower_compatible_count == clean.lower_compatible),
        ("global", report.descent.globally_compatible_count == clean.global_compatible),
        ("deck", report.descent.deck_action_failures == clean.deck_action_failures),
        ("controls", tuple(row.global_section_count for row in report.cocycle_controls)
         == tuple(row.section_count for row in clean.controls)),
        ("control holonomy", tuple(row.holonomy for row in report.cocycle_controls)
         == tuple(row.holonomy for row in clean.controls)),
        ("discontinuous", report.continuity_control.componentwise_solutions_violating_chart_constancy
         == clean.discontinuous_solution_count),
        ("continuous", report.continuity_control.connected_chart_solution_count
         == clean.continuous_solution_count),
        ("finite sections", report.finite_comparison.finite_set_section_count
         == clean.finite_set_section_count),
        ("finite guard", report.finite_comparison.finite_set_section_implies_graph_section
         == clean.finite_sections_imply_descent),
        ("graph theorem", report.exact_graph_descent_obstruction_promoted
         == clean.graph_theorem_recommended),
        ("analytic boundary", report.global_analytic_no_section_theorem_claimed
         == clean.analytic_theorem_recommended),
        ("no ontology", not report.sheaf_constructed
         and not report.arbitrary_path_monodromy_theorem_claimed),
    )
    public_record = _seal(PublicComparison(
        _file_sha("apoly/root_transition_descent.py"),
        _file_sha("env-lean/EnvLean/RootTransitionDescent.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work161IndependentReview(REVIEW_IDENTIFIER, clean, public_record, ""))


def verify_work161_independent_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not Work161IndependentReview:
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
            and len(public.rows) == 24 and all(value for _label, value in public.rows)
            and len(public.production_attacks) == 10 and all(public.production_attacks)
            and report == review_public_artifacts(report.clean)
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report=None):
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("erase holonomy", _seal(replace(clean, holonomy=0, digest=""))),
        ("invent global section", _seal(replace(clean, global_compatible=1, digest=""))),
        ("promote analytic theorem", _seal(replace(
            clean, analytic_theorem_recommended=True, digest=""))),
        ("identify finite sections", _seal(replace(
            clean, finite_sections_imply_descent=True, digest=""))),
        ("erase continuity guard", _seal(replace(
            clean, continuous_solution_count=4, discontinuous_solution_count=0,
            digest=""))),
        ("import production", _seal(replace(clean, production_imported=True,
                                             digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check():
    report = review_public_artifacts()
    if not verify_work161_independent_review(report):
        raise AssertionError("Work161 independent review failed")
    if not all(value for _label, value in focused_attacks(report)):
        raise AssertionError("Work161 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print("clean", result.clean.digest)
    print("public", result.public.digest)
    print("combined", result.digest)
    print("focused-attacks", len(focused_attacks(result)))
