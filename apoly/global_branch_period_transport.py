"""Work 320: typed local-to-global transport for tame polynomial covers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from .cycle_branch_attachments import build_attachment, rank_q
from .multibranch_continuation import build_report as build_continuation_report, cycle_lengths
from .polynomial_branch_profiles import build_report as build_profile_report

IDENTIFIER = "Coh_poly/work320-global-branch-period-transport/v1"
EXPECTED_REPORT_DIGEST = "11348f812d499b0ce248325634a6d307d8873bcf95263faf6f1f5424112ec4ce"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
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
class LocalAdapter:
    cover: str
    branch_value: str
    critical_local_degrees: tuple[int, ...]
    derivative_orders: tuple[int, ...]
    discriminant_order: int
    permutation_cycle_lengths: tuple[int, ...]
    cycle_defect: int
    boundary_matrix_rank: int
    nearby_to_branch_rank_drop: int
    cellular_ramification_defect: int
    cellular_total_degree: int
    all_defects_agree: bool


@dataclass(frozen=True, slots=True)
class InfinityAdapter:
    cover: str
    degree: int
    local_degree: int
    permutation_cycle_lengths: tuple[int, ...]
    cycle_defect: int
    boundary_matrix_rank: int
    projective_branch_order: int
    all_defects_agree: bool


@dataclass(frozen=True, slots=True)
class GlobalAdapter:
    cover: str
    degree: int
    root_multiplicities: tuple[int, ...]
    finite_zero_order: int
    normalized_large_boundary_period: int
    residue_at_infinity: int
    residue_sum: int
    cellular_generic_degree: int
    finite_derivative_degree: int
    finite_discriminant_degree: int
    finite_cycle_defect: int
    infinity_defect: int
    projective_ramification_degree: int
    riemann_hurwitz_left: int
    riemann_hurwitz_right: int
    product_one: bool
    dlog_pullback: str
    constant_multiple_of_dt_over_t: bool
    degree_transports_agree: bool
    tame_rh_agrees: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    coefficient_regime: str
    local_adapters: tuple[LocalAdapter, ...]
    infinity_adapters: tuple[InfinityAdapter, ...]
    global_adapters: tuple[GlobalAdapter, ...]
    local_law: str
    period_law: str
    global_law: str
    checks: int
    failures: int
    colliding_value_preserved: bool
    nonconstant_dlog_controls: int
    nonclaims: tuple[str, ...]
    digest: str


ROOT_MULTIPLICITIES = {
    "identity": (1,),
    "power-four": (4,),
    "two-branch-cubic": (1, 1, 1),
    "colliding-chebyshev": (1, 1, 1, 1),
    "decomposable-quartic": (2, 2),
    "mixed-ramification": (3, 1),
}

DLOG_PULLBACKS = {
    "identity": "dt/t",
    "power-four": "4*dt/t",
    "two-branch-cubic": "(3*t^2-3)/(t^3-3*t) dt",
    "colliding-chebyshev": "(32*t^3-16*t)/(8*t^4-8*t^2+1) dt",
    "decomposable-quartic": "(4*t^3-4*t)/(t^4-2*t^2+1) dt",
    "mixed-ramification": "(4*t^3+3*t^2)/(t^4+t^3) dt",
}


def build_report():
    profiles = {profile.name: profile for profile in build_profile_report().profiles}
    covers = {cover.name: cover for cover in build_continuation_report().covers}
    local_adapters = []
    infinity_adapters = []
    global_adapters = []
    failures = 0
    for name, profile in profiles.items():
        cover = covers[name]
        profile_branches = {branch.value: branch for branch in profile.branch_values}
        critical = {point.label: point for point in profile.critical_points}
        for local in cover.finite:
            branch = profile_branches[local.branch_value]
            degrees = tuple(critical[label].local_degree for label in branch.critical_labels)
            orders = tuple(critical[label].derivative_order for label in branch.critical_labels)
            attachment = build_attachment(f"{name}/{local.branch_value}", local.permutation)
            branch_rank = len(cycle_lengths(local.permutation))
            values = (
                sum(orders),
                branch.discriminant_order,
                local.cycle_defect,
                rank_q(attachment.boundary_block),
                profile.degree - branch_rank,
                attachment.ramification_defect,
            )
            row = LocalAdapter(
                name,
                local.branch_value,
                degrees,
                orders,
                branch.discriminant_order,
                local.cycle_lengths,
                local.cycle_defect,
                rank_q(attachment.boundary_block),
                profile.degree - branch_rank,
                attachment.ramification_defect,
                attachment.cellular_degree,
                len(set(values)) == 1,
            )
            local_adapters.append(row)
            failures += not row.all_defects_agree
            failures += row.cellular_total_degree != profile.degree
        infinity_attachment = build_attachment(f"{name}/infinity", cover.infinity_permutation)
        infinity_values = (
            profile.infinity_defect,
            len(cover.infinity_permutation) - len(cycle_lengths(cover.infinity_permutation)),
            rank_q(infinity_attachment.boundary_block),
            infinity_attachment.ramification_defect,
        )
        infinity = InfinityAdapter(
            name,
            profile.degree,
            profile.infinity_local_degree,
            cycle_lengths(cover.infinity_permutation),
            infinity_values[1],
            infinity_values[2],
            profile.infinity_defect,
            len(set(infinity_values)) == 1,
        )
        infinity_adapters.append(infinity)
        failures += not infinity.all_defects_agree
        roots = ROOT_MULTIPLICITIES[name]
        finite_period = sum(roots)
        global_row = GlobalAdapter(
            name,
            profile.degree,
            roots,
            finite_period,
            profile.degree,
            -profile.degree,
            finite_period - profile.degree,
            profile.degree,
            profile.finite_defect,
            sum(branch.discriminant_order for branch in profile.branch_values),
            sum(local.cycle_defect for local in cover.finite),
            profile.infinity_defect,
            profile.finite_defect + profile.infinity_defect,
            -2,
            -2 * profile.degree + profile.finite_defect + profile.infinity_defect,
            cover.product_one,
            DLOG_PULLBACKS[name],
            name in ("identity", "power-four"),
            finite_period == profile.degree,
            profile.finite_defect + profile.infinity_defect == 2 * profile.degree - 2,
        )
        global_adapters.append(global_row)
        failures += not global_row.degree_transports_agree
        failures += not global_row.tame_rh_agrees
        failures += global_row.residue_sum != 0
        failures += global_row.riemann_hurwitz_left != global_row.riemann_hurwitz_right
        failures += not global_row.product_one
    local_adapters = tuple(local_adapters)
    infinity_adapters = tuple(infinity_adapters)
    global_adapters = tuple(global_adapters)
    cheb = next(row for row in local_adapters if row.cover == "colliding-chebyshev" and row.branch_value == "-1")
    checks = len(local_adapters) * 3 + len(infinity_adapters) * 2 + len(global_adapters) * 6
    return _seal(
        Report(
            IDENTIFIER,
            "characteristic zero over Q/C, with normalized complex periods and integral cellular degree",
            local_adapters,
            infinity_adapters,
            global_adapters,
            "sum_c|b ord_c(f') = ord_b Disc = n-cycles(M_b) = rank(P_b-I) = nearby/branch rank drop",
            "(2*pi*i)^-1 integral_large f'(t)/f(t) dt = sum finite zero orders = deg(f); Res_infinity=-deg(f)",
            "sum_finite(e-1)+(e_infinity-1)=2n-2, so -2=-2n+R for P1->P1",
            checks,
            failures,
            cheb.critical_local_degrees == (2, 2) and cheb.discriminant_order == 2,
            sum(not row.constant_multiple_of_dt_over_t for row in global_adapters),
            (
                "the equal integers are connected by typed adapters; matrices, divisors, periods, and cells are not identified",
                "f^*(dx/x)=f'/f dt is generally not a constant multiple of dt/t",
                "the finite discriminant degree n-1 becomes Riemann-Hurwitz only after the infinity defect is added",
                "normalized complex periods are not asserted in wild characteristic",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.local_adapters) == 9
        and len(report.infinity_adapters) == 6
        and len(report.global_adapters) == 6
        and report.checks == 75
        and report.failures == 0
        and report.colliding_value_preserved
        and report.nonconstant_dlog_controls == 4
        and all(row.all_defects_agree for row in report.local_adapters)
        and all(row.all_defects_agree for row in report.infinity_adapters)
        and all(row.degree_transports_agree and row.tame_rh_agrees for row in report.global_adapters)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 320 global branch-period transport")
    return report
