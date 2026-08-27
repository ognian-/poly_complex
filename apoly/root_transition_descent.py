"""Work 161: local root sections and a two-chart descent obstruction.

The graph-cover model has two chart vertices and two parallel overlap edges.
Work 150 supplies transition bits 0 on the upper edge and 1 on the lower.
All four pairs of chartwise sheet choices are enumerated; none satisfies both
edge equations.  The edge word (0,1) is not a graph coboundary and has
holonomy one around the unique cycle.

This is an exact theorem for the declared graph cover.  It is not promoted to
a sheaf theorem or an arbitrary-path analytic continuation theorem.  The 16
set-theoretic sections of Work 158 are retained as a sharp control: they make
independent finite fiber choices and do not satisfy the chartwise continuity
and transition type required here.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import dependent_fiber_cores as w158
from . import root_eml_branch_cover as w150


__all__ = [
    "WORK161_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "LocalSection", "ChartAtlas", "TransitionCocycle", "LocalChoice",
    "DescentCensus", "CocycleControl", "ContinuityControl",
    "FiniteSectionComparison", "Work161RootTransitionDescentReport",
    "SOURCE_PINS", "build_work161_root_transition_descent_report",
    "verify_work161_root_transition_descent_report", "focused_attacks",
    "self_check",
]


WORK161_IDENTIFIER = "Coh_poly/work161-root-transition-descent/v1"
EXPECTED_REPORT_DIGEST = "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9"
F2 = (0, 1)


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
        158, "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
    ),
    ArtifactPin(
        160, "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1",
    ),
)


@dataclass(frozen=True, slots=True)
class LocalSection:
    identifier: str
    chart: str
    sheet: int
    local_relation: str
    local_macro: str
    sample_count: int
    relation_checks: int
    relation_failures: int
    local_section: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ChartAtlas:
    identifier: str
    charts: tuple[str, ...]
    overlap_components: tuple[str, ...]
    chart_count: int
    overlap_component_count: int
    chart_connectedness_guard: tuple[bool, ...]
    sections: tuple[LocalSection, ...]
    local_section_count_per_chart: tuple[int, ...]
    total_local_sections: int
    every_local_section_valid: bool
    discriminant_excluded: bool
    global_section_selected_locally: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TransitionCocycle:
    identifier: str
    coefficient_group: str
    vertices: tuple[str, ...]
    edges: tuple[str, ...]
    edge_labels: tuple[int, ...]
    source_transition_matches: tuple[bool, ...]
    graph_connected: bool
    vertex_count: int
    edge_count: int
    graph_h1_dimension: int
    coboundary_words: tuple[tuple[int, ...], ...]
    is_coboundary: bool
    cohomology_class: int
    cycle_edge_word: tuple[tuple[str, int], ...]
    cycle_holonomy: int
    holonomy_nonzero: bool
    cocycle_condition_checks: int
    cocycle_condition_failures: int
    comparison_two_cell_supplied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LocalChoice:
    minus_sheet: int
    plus_sheet: int
    upper_equation: bool
    lower_equation: bool
    satisfied_component_count: int
    globally_compatible: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DescentCensus:
    identifier: str
    transition_labels: tuple[int, int]
    choices: tuple[LocalChoice, ...]
    local_choice_count: int
    upper_compatible_count: int
    lower_compatible_count: int
    globally_compatible_count: int
    every_choice_fails_exactly_one_component: bool
    section_exists_iff_transition_labels_equal: bool
    global_graph_section_exists: bool
    no_global_graph_section_theorem_promoted: bool
    deck_action_checks: int
    deck_action_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CocycleControl:
    edge_labels: tuple[int, int]
    coboundary: bool
    holonomy: int
    global_section_count: int
    section_exists: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ContinuityControl:
    identifier: str
    componentwise_chart_variable_count: int
    componentwise_solution_count: int
    componentwise_solutions_violating_chart_constancy: int
    connected_chart_solution_count: int
    allowing_componentwise_labels_changes_problem_type: bool
    componentwise_solutions_promoted_as_global_sections: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteSectionComparison:
    identifier: str
    finite_erasure_source_count: int
    finite_erasure_interface_count: int
    finite_set_section_count: int
    graph_chart_local_choice_count: int
    descent_compatible_graph_section_count: int
    finite_sections_checked_for_transition_compatibility: bool
    finite_set_section_implies_graph_section: bool
    missing_structure: tuple[str, ...]
    section_notions_identified: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work161RootTransitionDescentReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    atlas: ChartAtlas
    cocycle: TransitionCocycle
    descent: DescentCensus
    cocycle_controls: tuple[CocycleControl, ...]
    continuity_control: ContinuityControl
    finite_comparison: FiniteSectionComparison
    local_section_count: int
    graph_global_section_count: int
    nontrivial_cech_class_count: int
    exact_graph_descent_obstruction_promoted: bool
    global_analytic_no_section_theorem_claimed: bool
    sheaf_constructed: bool
    arbitrary_path_monodromy_theorem_claimed: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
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


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _atlas(source: w150.Work150RootEmlBranchCoverReport) -> ChartAtlas:
    sections = []
    for patch, patch_map in zip(source.patches, source.patch_maps, strict=True):
        for sheet in F2:
            failures = 0
            for sample in patch.samples:
                root = sample.branch_zero if sheet == 0 else sample.branch_one
                failures += int(not (
                    root.amplitude ** 2 == sample.base.amplitude
                    and root.phase_mod8 % 4 == sample.base.phase_mod4
                ))
            sections.append(_seal(LocalSection(
                f"work161/local/{patch.identifier}/sheet-{sheet}", patch.identifier,
                sheet, "y^2=x", f"(-1)^{sheet} exp((1/2)Log_U(x))",
                len(patch.samples), len(patch.samples), failures,
                not failures and patch_map.local_eml_macro_checked
                and patch_map.branch_compatible, "",
            )))
    return _seal(ChartAtlas(
        "work161/two-chart-root-atlas",
        tuple(patch.identifier for patch in source.patches),
        tuple(row.overlap_component for row in source.transitions),
        len(source.patches), len(source.transitions), (True, True),
        tuple(sections), (2, 2), len(sections),
        all(row.local_section for row in sections),
        source.discriminant.cover_excludes_point, False, "",
    ))


def _coboundaries() -> tuple[tuple[int, int], ...]:
    return tuple(sorted({((plus - minus) % 2, (plus - minus) % 2)
                         for minus, plus in product(F2, repeat=2)}))


def _cocycle(source: w150.Work150RootEmlBranchCoverReport) -> TransitionCocycle:
    labels = tuple(row.sheet_shift_mod2 for row in source.transitions)
    coboundaries = _coboundaries()
    holonomy = (labels[0] + labels[1]) % 2
    return _seal(TransitionCocycle(
        "work161/cech-graph/root-transition", "F2/deck group",
        ("U-minus", "U-plus"), ("upper-overlap", "lower-overlap"),
        labels, tuple(row.transition_matches for row in source.transitions),
        True, 2, 2, 1, coboundaries, labels in coboundaries,
        holonomy, (("upper-forward", labels[0]), ("lower-backward", labels[1])),
        holonomy, holonomy != 0, 0, 0, False, "",
    ))


def _choices(labels: tuple[int, int]) -> tuple[LocalChoice, ...]:
    rows = []
    upper, lower = labels
    for minus, plus in product(F2, repeat=2):
        upper_ok = minus == (plus + upper) % 2
        lower_ok = minus == (plus + lower) % 2
        rows.append(_seal(LocalChoice(
            minus, plus, upper_ok, lower_ok, int(upper_ok) + int(lower_ok),
            upper_ok and lower_ok, "",
        )))
    return tuple(rows)


def _descent(labels: tuple[int, int]) -> DescentCensus:
    choices = _choices(labels)
    deck_failures = 0
    for row in choices:
        shifted = next(candidate for candidate in choices
                       if candidate.minus_sheet == row.minus_sheet ^ 1
                       and candidate.plus_sheet == row.plus_sheet ^ 1)
        deck_failures += int(
            (row.upper_equation, row.lower_equation, row.globally_compatible)
            != (shifted.upper_equation, shifted.lower_equation,
                shifted.globally_compatible)
        )
    compatible = sum(row.globally_compatible for row in choices)
    return _seal(DescentCensus(
        "work161/descent/complete-chart-choice-census", labels, choices,
        len(choices), sum(row.upper_equation for row in choices),
        sum(row.lower_equation for row in choices), compatible,
        all(row.satisfied_component_count == 1 for row in choices),
        compatible > 0 if labels[0] == labels[1] else compatible == 0,
        compatible > 0, compatible == 0, len(choices), deck_failures, "",
    ))


def _controls() -> tuple[CocycleControl, ...]:
    rows = []
    coboundaries = _coboundaries()
    for labels in product(F2, repeat=2):
        choices = _choices(labels)
        count = sum(row.globally_compatible for row in choices)
        rows.append(_seal(CocycleControl(
            labels, labels in coboundaries, (labels[0] + labels[1]) % 2,
            count, count > 0, "",
        )))
    return tuple(rows)


def _continuity_control(labels: tuple[int, int]) -> ContinuityControl:
    # Independent labels on each chart-overlap incidence leave two free bits,
    # hence four solutions.  None is constant on both connected charts for
    # the nontrivial transition word.
    solutions = []
    for minus_upper, plus_upper, minus_lower, plus_lower in product(F2, repeat=4):
        if (minus_upper == (plus_upper + labels[0]) % 2
                and minus_lower == (plus_lower + labels[1]) % 2):
            solutions.append((minus_upper, plus_upper, minus_lower, plus_lower))
    constant = sum(row[0] == row[2] and row[1] == row[3] for row in solutions)
    return _seal(ContinuityControl(
        "work161/control/componentwise-chart-labels", 4, len(solutions),
        len(solutions) - constant, constant, True, False, "",
    ))


def _finite_comparison(previous: w158.Work158DependentFiberCoresReport,
                       descent: DescentCensus) -> FiniteSectionComparison:
    return _seal(FiniteSectionComparison(
        "work161/control/finite-section-vs-chart-descent",
        previous.root.source_count, previous.root.target_count,
        previous.root.section_count_enumerated, descent.local_choice_count,
        descent.globally_compatible_count, False, False,
        ("connected-chart constancy", "overlap-component transition equations",
         "deck holonomy around the graph cycle"), False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work161RootTransitionDescentReport:
    source = w150.build_work150_root_eml_branch_cover_report()
    finite = w158.build_work158_dependent_fiber_cores_report()
    atlas = _atlas(source)
    cocycle = _cocycle(source)
    descent = _descent(cocycle.edge_labels)
    return _seal(Work161RootTransitionDescentReport(
        WORK161_IDENTIFIER, SOURCE_PINS,
        (source.digest, finite.digest, SOURCE_PINS[2].report_digest),
        atlas, cocycle, descent, _controls(),
        _continuity_control(cocycle.edge_labels),
        _finite_comparison(finite, descent), atlas.total_local_sections,
        descent.globally_compatible_count, int(not cocycle.is_coboundary),
        True, False, False, False,
        (
            "EnvLean.RootTransitionDescent.exists_compatible_iff",
            "EnvLean.RootTransitionDescent.isCoboundary_iff",
            "EnvLean.RootTransitionDescent.holonomy_zero_iff",
            "EnvLean.RootTransitionDescent.rootTransition_noSection",
            "EnvLean.RootTransitionDescent.equalTransition_twoSections",
        ),
        (
            "each named slit chart has exactly two valid local sheet sections in the declared finite model",
            "the upper/lower transition word (0,1) is the nonzero H1 class of the two-edge graph",
            "all four chartwise sheet choices fail descent, so the declared graph cover has no global section",
            "transition labels admit a global chart section exactly when the two overlap-component labels agree",
            "the sixteen Work-158 finite set sections do not supply the connected-chart and overlap data required for descent",
        ),
        (
            "the graph-cover theorem is not promoted to a full analytic sheaf theorem",
            "no arbitrary-path continuation or global analytic monodromy theorem is claimed",
            "the discriminant remains outside the cover",
            "componentwise-varying chart labels are rejected as discontinuous problem data",
            "a nonzero transition on every edge can still be a coboundary; only cycle holonomy obstructs",
            "no comparison 2-cell or global root ontology is supplied",
        ), "",
    ))


def build_work161_root_transition_descent_report(
) -> Work161RootTransitionDescentReport:
    report = _assemble()
    if not verify_work161_root_transition_descent_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work161 root-descent report")
    return report


def verify_work161_root_transition_descent_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work161RootTransitionDescentReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK161_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        atlas = report.atlas
        if not (
            atlas.chart_count == atlas.overlap_component_count == 2
            and atlas.chart_connectedness_guard == (True, True)
            and atlas.local_section_count_per_chart == (2, 2)
            and atlas.total_local_sections == len(atlas.sections) == 4
            and all(row.sample_count == row.relation_checks
                    and row.relation_failures == 0 and row.local_section
                    for row in atlas.sections)
            and atlas.every_local_section_valid and atlas.discriminant_excluded
            and not atlas.global_section_selected_locally
        ):
            return False
        cocycle = report.cocycle
        if not (
            cocycle.coefficient_group == "F2/deck group"
            and (cocycle.vertex_count, cocycle.edge_count,
                 cocycle.graph_h1_dimension) == (2, 2, 1)
            and cocycle.edge_labels == (0, 1)
            and all(cocycle.source_transition_matches)
            and cocycle.graph_connected
            and cocycle.coboundary_words == ((0, 0), (1, 1))
            and not cocycle.is_coboundary and cocycle.cohomology_class == 1
            and cocycle.cycle_holonomy == 1 and cocycle.holonomy_nonzero
            and cocycle.cocycle_condition_checks == 0
            and cocycle.cocycle_condition_failures == 0
            and not cocycle.comparison_two_cell_supplied
        ):
            return False
        descent = report.descent
        if not (
            descent.transition_labels == (0, 1)
            and descent.local_choice_count == len(descent.choices) == 4
            and descent.upper_compatible_count == descent.lower_compatible_count == 2
            and descent.globally_compatible_count == 0
            and all(row.satisfied_component_count == 1
                    and not row.globally_compatible for row in descent.choices)
            and descent.every_choice_fails_exactly_one_component
            and descent.section_exists_iff_transition_labels_equal
            and not descent.global_graph_section_exists
            and descent.no_global_graph_section_theorem_promoted
            and (descent.deck_action_checks, descent.deck_action_failures) == (4, 0)
        ):
            return False
        controls = report.cocycle_controls
        if not (
            tuple(row.edge_labels for row in controls)
                == ((0, 0), (0, 1), (1, 0), (1, 1))
            and tuple(row.global_section_count for row in controls) == (2, 0, 0, 2)
            and tuple(row.coboundary for row in controls) == (True, False, False, True)
            and tuple(row.holonomy for row in controls) == (0, 1, 1, 0)
            and all(row.section_exists == row.coboundary for row in controls)
        ):
            return False
        continuity = report.continuity_control
        if not (
            continuity.componentwise_chart_variable_count == 4
            and continuity.componentwise_solution_count == 4
            and continuity.componentwise_solutions_violating_chart_constancy == 4
            and continuity.connected_chart_solution_count == 0
            and continuity.allowing_componentwise_labels_changes_problem_type
            and not continuity.componentwise_solutions_promoted_as_global_sections
        ):
            return False
        comparison = report.finite_comparison
        if not (
            (comparison.finite_erasure_source_count,
             comparison.finite_erasure_interface_count,
             comparison.finite_set_section_count) == (18, 14, 16)
            and comparison.graph_chart_local_choice_count == 4
            and comparison.descent_compatible_graph_section_count == 0
            and not comparison.finite_sections_checked_for_transition_compatibility
            and not comparison.finite_set_section_implies_graph_section
            and len(comparison.missing_structure) == 3
            and not comparison.section_notions_identified
        ):
            return False
        return (
            (report.local_section_count, report.graph_global_section_count,
             report.nontrivial_cech_class_count) == (4, 0, 1)
            and report.exact_graph_descent_obstruction_promoted
            and not report.global_analytic_no_section_theorem_claimed
            and not report.sheaf_constructed
            and not report.arbitrary_path_monodromy_theorem_claimed
            and len(report.formal_declarations) == 5
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 6
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report: Work161RootTransitionDescentReport) -> tuple[bool, ...]:
    attacks = (
        replace(report, graph_global_section_count=1),
        replace(report, global_analytic_no_section_theorem_claimed=True),
        replace(report, sheaf_constructed=True),
        replace(report, cocycle=replace(report.cocycle, is_coboundary=True)),
        replace(report, cocycle=replace(report.cocycle, cycle_holonomy=0)),
        replace(report, descent=replace(report.descent, globally_compatible_count=1)),
        replace(report, descent=replace(
            report.descent, every_choice_fails_exactly_one_component=False)),
        replace(report, continuity_control=replace(
            report.continuity_control,
            componentwise_solutions_promoted_as_global_sections=True)),
        replace(report, finite_comparison=replace(
            report.finite_comparison, finite_set_section_implies_graph_section=True)),
        replace(report, cocycle=replace(
            report.cocycle, comparison_two_cell_supplied=True)),
    )
    return tuple(not verify_work161_root_transition_descent_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check() -> Work161RootTransitionDescentReport:
    report = build_work161_root_transition_descent_report()
    if not verify_work161_root_transition_descent_report(report):
        raise AssertionError("Work161 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work161 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
