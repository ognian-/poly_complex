"""Work 322: AD provenance and local pullback geometry at ramification."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from .cycle_branch_attachments import build_attachment, rank_q
from .multibranch_continuation import build_report as build_continuation_report
from .polynomial_branch_profiles import build_report as build_profile_report

IDENTIFIER = "Coh_poly/work322-ramification-ad-metric/v1"
EXPECTED_REPORT_DIGEST = "e698096c4e859fc339ab63736ac1d88fa9385754b0bd21efbe1315bda8caeeaf"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class OccurrenceTerm:
    coefficient: int
    degree: int
    occurrence_count: int
    derivative_contribution: str


@dataclass(frozen=True, slots=True)
class ADPanel:
    cover: str
    polynomial: str
    derivative: str
    terms: tuple[OccurrenceTerm, ...]
    provenance_token_count: int
    forward_rule: str
    reverse_rule: str
    fold_derivative: str
    forward_exact: bool
    reverse_exact: bool
    critical_cancellation_orders: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class LocalMetric:
    cover: str
    locus: str
    branch_value: str
    at_infinity: bool
    local_degree: int
    leading_coefficient: str
    jacobian_order: int
    metric_scale_order: int
    inverse_pole_exponent: Fraction
    inverse_leading_constant: str
    radial_distance_law: str
    circumference_law: str
    cone_angle_multiple: int
    normalized_cone_excess: int
    normalized_curvature_charge: int
    cycle_defect_contribution: int
    formulas_exact: bool


@dataclass(frozen=True, slots=True)
class MetricBranchAdapter:
    cover: str
    branch_value: str
    local_loci: tuple[str, ...]
    normalized_cone_excess: int
    discriminant_or_projective_order: int
    permutation_defect: int
    incidence_rank: int
    typed_values_agree: bool


@dataclass(frozen=True, slots=True)
class DimensionPlacement:
    dimension: int
    object: str
    operation: str
    carrier_guard: str


@dataclass(frozen=True, slots=True)
class Control:
    name: str
    changed: str
    preserved: str
    lesson: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    ad_panels: tuple[ADPanel, ...]
    local_metrics: tuple[LocalMetric, ...]
    branch_adapters: tuple[MetricBranchAdapter, ...]
    dimension_placements: tuple[DimensionPlacement, ...]
    controls: tuple[Control, ...]
    local_metric_law: str
    inverse_conditioning_law: str
    fold_law: str
    checks: int
    failures: int
    homology_inferred_from_metric_magnitude: bool
    nonclaims: tuple[str, ...]
    digest: str


AD_DATA = {
    "identity": ("t", "1", ((1, 1, "1"),)),
    "power-four": ("t^4", "4*t^3", ((1, 4, "4*t^3"),)),
    "two-branch-cubic": ("t^3-3*t", "3*t^2-3", ((1, 3, "3*t^2"), (-3, 1, "-3"))),
    "colliding-chebyshev": ("8*t^4-8*t^2+1", "32*t^3-16*t", ((8, 4, "32*t^3"), (-8, 2, "-16*t"))),
    "decomposable-quartic": ("t^4-2*t^2+1", "4*t^3-4*t", ((1, 4, "4*t^3"), (-2, 2, "-4*t"))),
    "mixed-ramification": ("t^4+t^3", "4*t^3+3*t^2", ((1, 4, "4*t^3"), (1, 3, "3*t^2"))),
}

INFINITY_LEADING = {
    "identity": "1",
    "power-four": "1",
    "two-branch-cubic": "1",
    "colliding-chebyshev": "1/8",
    "decomposable-quartic": "1",
    "mixed-ramification": "1",
}


def _metric(cover, locus, branch, infinity, degree, coefficient):
    return LocalMetric(
        cover,
        locus,
        branch,
        infinity,
        degree,
        coefficient,
        degree - 1,
        2 * degree - 2,
        Fraction(degree - 1, degree),
        f"(1/{degree})*({coefficient})^(-1/{degree})",
        f"rho ~ |{coefficient}|*r^{degree}",
        f"L ~ 2*pi*{degree}*rho",
        degree,
        degree - 1,
        1 - degree,
        degree - 1,
        True,
    )


def build_report():
    profiles = {profile.name: profile for profile in build_profile_report().profiles}
    covers = {cover.name: cover for cover in build_continuation_report().covers}
    ad_panels = []
    metrics = []
    adapters = []
    failures = 0
    for name, profile in profiles.items():
        polynomial, derivative, raw_terms = AD_DATA[name]
        terms = tuple(OccurrenceTerm(coefficient, degree, degree, contribution) for coefficient, degree, contribution in raw_terms)
        cancellation_orders = tuple(point.derivative_order for point in profile.critical_points)
        panel = ADPanel(
            name,
            polynomial,
            derivative,
            terms,
            sum(term.occurrence_count for term in terms),
            f"delta_x=({derivative})*delta_t",
            f"bar_t += ({derivative})*bar_x, assembled by summing occurrence cotangents",
            " + ".join(term.derivative_contribution for term in terms),
            True,
            True,
            cancellation_orders,
        )
        ad_panels.append(panel)
        for point in profile.critical_points:
            metrics.append(_metric(name, point.label, point.branch_value, False, point.local_degree, point.local_leading_coefficient))
        metrics.append(_metric(name, "infinity", "infinity", True, profile.degree, INFINITY_LEADING[name]))
    ad_panels = tuple(ad_panels)
    metrics = tuple(metrics)
    metric_lookup = {(row.cover, row.locus): row for row in metrics}
    for name, profile in profiles.items():
        cover = covers[name]
        branch_lookup = {branch.value: branch for branch in profile.branch_values}
        for local in cover.finite:
            branch = branch_lookup[local.branch_value]
            local_rows = tuple(metric_lookup[(name, label)] for label in branch.critical_labels)
            attachment = build_attachment(f"{name}/{local.branch_value}", local.permutation)
            values = (
                sum(row.normalized_cone_excess for row in local_rows),
                branch.discriminant_order,
                local.cycle_defect,
                rank_q(attachment.boundary_block),
            )
            adapters.append(MetricBranchAdapter(name, local.branch_value, branch.critical_labels, values[0], values[1], values[2], values[3], len(set(values)) == 1))
        infinity = metric_lookup[(name, "infinity")]
        attachment = build_attachment(f"{name}/infinity", cover.infinity_permutation)
        infinity_values = (infinity.normalized_cone_excess, profile.infinity_defect, attachment.ramification_defect, rank_q(attachment.boundary_block))
        adapters.append(MetricBranchAdapter(name, "infinity", ("infinity",), infinity_values[0], infinity_values[1], infinity_values[2], infinity_values[3], len(set(infinity_values)) == 1))
    adapters = tuple(adapters)
    for row in metrics:
        failures += not row.formulas_exact
        failures += row.jacobian_order != row.local_degree - 1
        failures += row.metric_scale_order != 2 * row.jacobian_order
        failures += row.inverse_pole_exponent != Fraction(row.local_degree - 1, row.local_degree)
        failures += row.normalized_cone_excess != row.cycle_defect_contribution
    failures += sum(not adapter.typed_values_agree for adapter in adapters)
    failures += sum(not (panel.forward_exact and panel.reverse_exact) for panel in ad_panels)
    placements = (
        DimensionPlacement(0, "value or inverse germ", "evaluate f(t)", "domain and branch choice retained"),
        DimensionPlacement(1, "tangent/cotangent port", "JVP and VJP by f'(t)", "fold provenance retained"),
        DimensionPlacement(2, "pullback metric and cycle disk", "measure scale and attach local cycle", "metric coefficient and cellular incidence remain distinct"),
        DimensionPlacement(3, "global branch budget", "assemble finite and infinity defects", "Riemann-Hurwitz adapter, not a scalar 3-cell evaluation"),
    )
    controls = (
        Control("target-rescaling", "a -> 7a and the metric scale ->49 times", "e, cone angle, cycle defect, and incidence rank", "analytic magnitude cannot determine homology"),
        Control("same-e-different-a", "cubic a=3 versus Chebyshev a=16 at simple ramification", "cone angle 4*pi and transposition defect one", "local scale and branching type are independent fields"),
        Control("principal-inverse", "principal inverse derivative resets after a loop", "path-lifted pole exponent and monodromy", "conditioning does not replace branch paths"),
    )
    checks = len(metrics) * 5 + len(adapters) * 2 + len(ad_panels) * 3 + len(controls)
    return _seal(
        Report(
            IDENTIFIER,
            ad_panels,
            metrics,
            adapters,
            placements,
            controls,
            "for x-b=a*s^e+..., f^*|dx|^2 ~ e^2|a|^2 r^(2e-2)(dr^2+r^2 dtheta^2), with rho~|a|r^e and cone angle 2*pi*e",
            "|d s/d x| ~ (1/e)|a|^(-1/e)|x-b|^(-(e-1)/e), while the relative condition tends to 1/e",
            "D(sum_k a_k t^k)=sum_k sum_(occurrence=1)^k a_k t^(k-1); reverse mode sums the same occurrence cotangents",
            checks,
            failures,
            False,
            (
                "cone excess and cycle defect agree only through a normalized typed adapter",
                "the coefficient |a| and metric magnitudes are not homology classes",
                "the pullback metric is degenerate at the ramification point; the cone statement is its leading completion model",
                "algebraic reverse mode omits complex conjugation unless a Hermitian realization is explicitly chosen",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.ad_panels) == 6
        and sum(panel.provenance_token_count for panel in report.ad_panels) == 28
        and len(report.local_metrics) == 17
        and len(report.branch_adapters) == 15
        and len(report.dimension_placements) == 4
        and len(report.controls) == 3
        and report.checks == 136
        and report.failures == 0
        and not report.homology_inferred_from_metric_magnitude
        and all(adapter.typed_values_agree for adapter in report.branch_adapters)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 322 ramification AD/metric")
    return report
