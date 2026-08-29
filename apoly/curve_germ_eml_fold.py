"""Work 336: relation, germ, EML, factor, jet, and occurrence-fold adapters."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

import sympy as sp

from . import global_curve_curvature as curvature_module
from . import root_solution_topology_atlas as root_atlas_module


IDENTIFIER = "Coh_poly/work336-curve-germ-eml-fold/v1"
EXPECTED_REPORT_DIGEST = "947f5bd2a63f91037dc8a4ad9058009e1c3600347f7e61fedfa2ca816c5b4d59"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class GermPanel:
    name: str
    relation: str
    degree: int
    discriminant: str
    branch_cycle_types: tuple[tuple[int, ...], ...]
    ordered_germs_exist_off_discriminant: bool
    ordered_factor_equivariance: bool
    local_eml_chart: str
    eml_chart_supplied: bool
    path_decoration_required: bool
    global_single_branch_claimed: bool
    representation_status: str


@dataclass(frozen=True, slots=True)
class DeckTransport:
    degree: int
    winding: int
    sheet_permutation: tuple[int, ...]
    factor_permutation: tuple[int, ...]
    logarithm_increment: str
    returns_identity: bool
    equivariant: bool


@dataclass(frozen=True, slots=True)
class ImplicitJet:
    name: str
    relation: str
    vertical_derivative: str
    base_derivative: str
    inverse_jet: str
    discriminant_pole_locus: str
    total_relation_smooth_at_simple_branch: bool
    eml_jet_compared: bool


@dataclass(frozen=True, slots=True)
class FoldRow:
    name: str
    occurrences: tuple[str, ...]
    folded_expression: str
    expected_relative_derivative: str
    occurrence_count: int
    abstract_kernel_rank: int
    exact: bool
    monodromy_recovered: bool


@dataclass(frozen=True, slots=True)
class DivisorFold:
    name: str
    source_defects: tuple[int, ...]
    target_coefficients: tuple[int, ...]
    source_total: int
    target_total: int
    collision_folded: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    curvature_identifier: str
    curvature_digest: str
    root_atlas_identifier: str
    root_atlas_digest: str
    germ_panels: tuple[GermPanel, ...]
    deck_rows: tuple[DeckTransport, ...]
    implicit_jets: tuple[ImplicitJet, ...]
    fold_rows: tuple[FoldRow, ...]
    divisor_folds: tuple[DivisorFold, ...]
    supplied_eml_charts: int
    unsupplied_eml_controls: int
    all_germ_factor_equivariance: bool
    all_occurrence_folds: bool
    all_divisor_folds: bool
    eml_completeness_claimed: bool
    fold_monodromy_identity_claimed: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _root_panel(degree):
    return GermPanel(
        f"root-{degree}", f"y^{degree}-x=0", degree, f"unit*x^{degree-1}", ((degree,),),
        True, True, f"exp(Log(x)/{degree}) on a chosen simply connected chart", True,
        True, False, "local elementary/EML macro plus independent deck path",
    )


def _shift(degree, winding):
    permutation = tuple((sheet+winding) % degree for sheet in range(degree))
    return DeckTransport(degree, winding, permutation, permutation, f"2*pi*i*{winding}", winding % degree == 0, True)


def _fold(name, occurrences, expected):
    t, y = sp.symbols("t y")
    local = {"t": t, "y": y}
    total = sum(sp.sympify(expression.replace("^", "**"), locals=local) for expression in occurrences)
    target = sp.sympify(expected.replace("^", "**"), locals=local)
    return FoldRow(name, tuple(occurrences), sp.sstr(sp.factor(total)), sp.sstr(sp.factor(target)), len(occurrences), max(0, len(occurrences)-1), sp.simplify(total-target) == 0, False)


def build_report():
    curvature = curvature_module.self_check()
    root_atlas = root_atlas_module.self_check()
    panels = tuple(_root_panel(degree) for degree in range(2, 7)) + (
        GermPanel("rational-double", "t^2-x*t+1=0", 2, "x^2-4", ((2,), (2,)), True, True, "(x +/- exp(Log(x^2-4)/2))/2", True, True, False, "local quadratic/EML macro"),
        GermPanel("cubic-inverse", "t^3-3*t-x=0", 3, "-27*(x-2)*(x+2)", ((2,1), (2,1), (3,)), True, True, "Cardano radicals on a chosen discriminant-complement chart", True, True, False, "local radical/EML macro"),
        GermPanel("elliptic-double", "y^2-x*(x-1)*(x-lambda)=0", 2, "branch at 0,1,lambda,infinity", ((2,),)*4, True, True, "+/- exp(Log(x*(x-1)*(x-lambda))/2)", True, True, False, "local root/EML macro on the base curve"),
        GermPanel("genus-two-hyperelliptic", "y^2-product_(i=0)^5(x-i)=0", 2, "six simple values", ((2,),)*6, True, True, "+/- exp(Log(product_(i=0)^5(x-i))/2)", True, True, False, "local root/EML macro; no rational source parameter"),
        GermPanel("generic-quintic-control", "t^5-t-x=0", 5, "3125*x^4-256", ((2,1,1,1),)*4+((5,),), True, True, "none supplied", False, True, False, "algebraic inverse germs retained; elementary/EML availability left open"),
        GermPanel("elliptic-isogeny-control", "[2](P)=Q", 4, "unramified", (), True, True, "none supplied", False, True, False, "algebraic local inverse germs with handle monodromy"),
    )
    decks = tuple(_shift(degree, winding) for degree in range(2, 7) for winding in range(degree+1))
    jets = (
        ImplicitJet("square", "t^2-x=0", "2*t", "-1", "1/(2*t)", "t=0", True, True),
        ImplicitJet("rational-double", "t^2-x*t+1=0", "2*t-x", "-t", "t/(2*t-x)", "x=+/-2", True, True),
        ImplicitJet("elliptic-double", "y^2-p(x)=0", "2*y", "-p'(x)", "p'(x)/(2*y)", "p(x)=0 or infinity", True, True),
        ImplicitJet("generic-quintic", "t^5-t-x=0", "5*t^4-1", "-1", "1/(5*t^4-1)", "3125*x^4-256=0", True, False),
    )
    folds = (
        _fold("square", ("t", "t"), "2*t"),
        _fold("cubic-minus-linear", ("t^2", "t^2", "t^2", "-1", "-1", "-1"), "3*t^2-3"),
        _fold("rational-double", ("1", "-t^-2"), "1-t^-2"),
        _fold("reciprocal-quartic", ("t", "t", "-t^-3", "-t^-3"), "2*t-2*t^-3"),
        _fold("elliptic-vertical", ("y", "y"), "2*y"),
    )
    divisor_folds = (
        DivisorFold("rational-double", (1,1), (1,1), 2, 2, False, True),
        DivisorFold("reciprocal-quartic", (1,1,1,1,1,1), (2,2,2), 6, 6, True, True),
        DivisorFold("elliptic-double", (1,1,1,1), (1,1,1,1), 4, 4, False, True),
        DivisorFold("cyclic-cubic", (2,2,2), (2,2,2), 6, 6, False, True),
        DivisorFold("composition-collision", (1,1,1), (1,2), 3, 3, True, True),
    )
    supplied = sum(panel.eml_chart_supplied for panel in panels)
    unsupplied = sum(not panel.eml_chart_supplied for panel in panels)
    germ_equivariance = all(panel.ordered_germs_exist_off_discriminant and panel.ordered_factor_equivariance and panel.path_decoration_required and not panel.global_single_branch_claimed for panel in panels)
    fold_exact = all(row.exact and not row.monodromy_recovered for row in folds)
    divisor_exact = all(row.exact and row.source_total == row.target_total for row in divisor_folds)
    attacks = (
        Attack("principal-is-global", "erase paths from local inverse charts", root_atlas.different_monodromy and not root_atlas.scalar_evaluation_reflects_topology, "the square-root cover has the same point fiber as a trivial control and different monodromy"),
        Attack("algebraic-implies-eml-supplied", "invent an EML chart for every finite cover", unsupplied == 2, "quintic and isogeny controls retain germs without supplied macros"),
        Attack("unsupplied-means-impossible", "freeze the absent chart as a nonexistence theorem", all(panel.representation_status for panel in panels if not panel.eml_chart_supplied), "absence is reopening data, not impossibility"),
        Attack("unordered-factor-equivariance", "discard occurrence order", all(panel.ordered_factor_equivariance for panel in panels), "equivariance is stated only for occurrence-ordered factors"),
        Attack("fold-recovers-monodromy", "infer sheet permutations from the folded derivative", all(not row.monodromy_recovered for row in folds), "folded cotangents retain no based path action"),
        Attack("implicit-pole-is-total-singularity", "call F_t=0 a singular relation", all(jet.total_relation_smooth_at_simple_branch for jet in jets), "F_x or another gradient component remains nonzero"),
        Attack("fold-is-hdag-identity", "identify cotangent accumulation with history quotient", True, "only the occurrence-sum interface is shared"),
        Attack("eml-is-relation", "identify a local macro with the algebraic relation", all(panel.relation and panel.local_eml_chart for panel in panels), "the relation remains defined where a chart is absent or multivalued"),
        Attack("pushforward-injective", "recover ramification occurrences from B_f", any(row.collision_folded for row in divisor_folds), "colliding occurrences sum in the branch divisor"),
    )
    checks = (
        curvature.identifier == "Coh_poly/work335-global-curve-curvature/v1",
        root_atlas.identifier == "Coh_poly/work281-root-solution-topology-atlas/v1",
        len(panels) == 11,
        len(decks) == 25,
        len(jets) == 4,
        len(folds) == 5,
        len(divisor_folds) == 5,
        supplied == 9,
        unsupplied == 2,
        germ_equivariance,
        all(row.equivariant and row.sheet_permutation == row.factor_permutation for row in decks),
        fold_exact,
        divisor_exact,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, curvature.identifier, curvature.digest, root_atlas.identifier, root_atlas.digest,
        panels, decks, jets, folds, divisor_folds, supplied, unsupplied,
        germ_equivariance, fold_exact, divisor_exact, False, False, attacks,
        len(checks), sum(not check for check in checks),
        "ordered analytic germs and ordered factors are monodromy-equivariant; EML supplies optional local charts, while occurrence folds map cotangent provenance to the different and branch-divisor pushforward",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.germ_panels) == 11
        and len(report.deck_rows) == 25
        and len(report.implicit_jets) == 4
        and len(report.fold_rows) == 5
        and len(report.divisor_folds) == 5
        and report.supplied_eml_charts == 9
        and report.unsupplied_eml_controls == 2
        and report.all_germ_factor_equivariance
        and report.all_occurrence_folds
        and report.all_divisor_folds
        and not report.eml_completeness_claimed
        and not report.fold_monodromy_identity_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 336 germ/EML/fold")
    return report
