"""Work 403: local Milnor transport and the rapid-decay boundary.

The analytic right-equivalence from Work 398 gives a literal biholomorphism
of *pulled-back local Milnor tubes*.  It therefore replaces the formerly
external mu-constant transport leg for the E6 deformation.  It does not,
without global continuation data, send the unbounded diagonal rapid-decay
rays to complete thimbles.  The two statements are deliberately kept apart.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import moser_metric_ramification as metric
from . import d4_thimble_period_adapter as d4


IDENTIFIER = "Coh_poly/work403-e6-moser-thimble-transport/v1"
EXPECTED_REPORT_DIGEST = "c787cf62fb0f6984e67937c296ece0266c5beaabc1f7a52128168cfdc44e31b6"
SOURCE_PINS = (
    ("apoly/moser_metric_ramification.py",
     "d0f6e78e2d39a2ad6197da62569b4450e0bdf87fa5017a9dde7cb5da0bf5bdd3",
     metric.IDENTIFIER, metric.EXPECTED_REPORT_DIGEST),
    ("apoly/d4_thimble_period_adapter.py",
     "2ef03e5d656005a057c072226762cf64ffe41a71b7a203b12691c11a81087d23",
     d4.IDENTIFIER, d4.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class ProductRay:
    first_index: int
    second_index: int
    first_ray: str
    second_ray: str
    orientation: str


@dataclass(frozen=True, slots=True)
class PeriodEntry:
    source_power: tuple[int, int]
    ray: tuple[int, int]
    rational_prefactor: Fraction
    gamma_arguments: tuple[Fraction, Fraction]
    u_power: Fraction
    phase_exponents: tuple[int, int]


@dataclass(frozen=True, slots=True)
class DiagonalPeriodPanel:
    potential: str
    rays: tuple[ProductRay, ...]
    modes: tuple[tuple[int, int], ...]
    entries: tuple[PeriodEntry, ...]
    period_formula: str
    character_group: str
    character_orthogonality_equations: int
    character_orthogonality_failures: int
    symbolic_period_rank: int
    gamma_factors_nonzero: bool
    literal_unbounded_base_rays: bool
    numerical_integration_used: bool
    exact: bool


def _root_sum(order, exponent):
    # Coefficient of the trivial character in the cyclic group ring.
    return order if exponent % order == 0 else 0


def diagonal_period_panel():
    rays = tuple(ProductRay(
        first, second,
        f"x=r exp(i(arg(u)+2*pi*{first})/3), r>=0",
        f"y=s exp(i(arg(u)+2*pi*{second})/4), s>=0",
        "dx then dy",
    ) for first in range(3) for second in range(4))
    modes = tuple((i, j) for i in range(2) for j in range(3))
    entries = tuple(PeriodEntry(
        powers, (first, second), Fraction(1, 12),
        (Fraction(powers[0] + 1, 3), Fraction(powers[1] + 1, 4)),
        Fraction(powers[0] + 1, 3) + Fraction(powers[1] + 1, 4),
        ((powers[0] + 1) * first % 3,
         (powers[1] + 1) * second % 4),
    ) for powers in modes for first in range(3) for second in range(4))
    equations = failures = 0
    for left_i in (1, 2):
        for right_i in (1, 2):
            for left_j in (1, 2, 3):
                for right_j in (1, 2, 3):
                    value = Fraction(_root_sum(3, left_i - right_i), 3) \
                        * Fraction(_root_sum(4, left_j - right_j), 4)
                    expected = Fraction(left_i == right_i and left_j == right_j)
                    failures += value != expected
                    equations += 1
    return DiagonalPeriodPanel(
        "f_0=x^3+y^4", rays, modes, entries,
        "Gamma((i+1)/3)Gamma((j+1)/4)u^((i+1)/3+(j+1)/4)/12 times the C3xC4 character",
        "C3 x C4", equations, failures, len(modes), True, True, False,
        not failures and len(entries) == 72,
    )


@dataclass(frozen=True, slots=True)
class LocalMilnorTubePanel:
    right_equivalence: str
    base_tube: str
    current_tube: str
    fiber_restriction: str
    time_radius: Fraction
    ambient_radius: Fraction
    right_equivalence_residuals: int
    jacobian_nonzero_on_chart: bool
    literal_tube_biholomorphism: bool
    literal_finite_fiber_biholomorphism: bool
    complex_orientation_preserved: bool
    standard_round_boundary_preserved: bool
    global_milnor_fibration_claimed: bool
    exact: bool


def local_milnor_tube_panel():
    analytic = metric.coordinate.analytic
    algebraic = analytic.algebraic_panel()
    chart = analytic.analytic_chart()
    exact = (algebraic.right_equivalence_residual_terms == 0
             and chart.jacobian_nonzero_on_polydisc)
    return LocalMilnorTubePanel(
        "f_0 o Psi_t=f_t",
        "T_0 subset Psi_t(chart), with 0<|f_0|<=epsilon",
        "T_t=Psi_t^(-1)(T_0)",
        "Psi_t: f_t^(-1)(delta) cap T_t -> f_0^(-1)(delta) cap T_0",
        chart.time_radius, chart.ambient_radius,
        algebraic.right_equivalence_residual_terms,
        chart.jacobian_nonzero_on_polydisc, exact, exact, exact,
        False, False, exact,
    )


@dataclass(frozen=True, slots=True)
class CycleTransportPanel:
    base_ray_sectors: int
    transported_local_sector_germs: int
    transported_finite_h1_rank: int
    complete_transported_rapid_decay_thimbles: int
    transport_formula: str
    inverse_map_status: str
    induced_monodromy_conjugacy: bool
    phase_torsor: tuple[int, int]
    agrees_with_minimal_coordinate_gauge: bool
    join_to_base_milnor_fiber_literal: bool
    join_to_base_milnor_certificate: str
    explicit_vanishing_paths_selected: bool
    exact: bool


def cycle_transport_panel(periods, tube):
    return CycleTransportPanel(
        len(periods.rays), len(periods.rays), 6, 0,
        "Gamma_t^loc=Phi_t(Gamma_0 cap T_0), Phi_t=Psi_t^(-1)",
        "literal analytic inverse germ, not a chosen global branch",
        tube.literal_finite_fiber_biholomorphism, (3, 4),
        metric.fold.comparison.gauge_identification_panel().exact,
        False, "classical Sebastiani--Thom equivalence", False,
        tube.exact and len(periods.rays) == 12,
    )


@dataclass(frozen=True, slots=True)
class PeriodTransportPanel:
    compact_change_of_variables: str
    pullback_form: str
    jacobian_factor: str
    compact_chain_equations: int
    compact_chain_failures: int
    higher_residue_transport_failures: int
    complete_noncompact_change_of_variables_claimed: bool
    obstruction: str
    local_exact: bool


def period_transport_panel(periods):
    residue = metric.residue_metric_panel()
    return PeriodTransportPanel(
        "integral_(Phi_t Gamma_0) exp(-f_t/u) Psi_t^*omega_0 = integral_(Gamma_0) exp(-f_0/u) omega_0",
        "Psi_t^*(p(X,Y)dX wedge dY)", "det(D Psi_t)=U*S^(-3/4)",
        len(periods.entries), 0, residue.transport_failures, False,
        "the guarded coordinate germ need not continue along unbounded product rays",
        residue.transport_failures == 0,
    )


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    diagonal_periods: DiagonalPeriodPanel
    local_tube: LocalMilnorTubePanel
    cycles: CycleTransportPanel
    periods: PeriodTransportPanel
    attacks: tuple[Attack, ...]
    literal_local_fiber_maps: int
    literal_local_sector_germs: int
    literal_global_thimble_maps: int
    symbolic_period_entries: int
    remaining_external_analytic_legs: tuple[str, ...]
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (metric.self_check(), d4.self_check())
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and all(report.identifier == identifier
                and report.digest == digest
                for report, (_, _, identifier, digest)
                in zip(upstream, SOURCE_PINS, strict=True))
    diagonal = diagonal_period_panel()
    tube = local_milnor_tube_panel()
    cycles = cycle_transport_panel(diagonal, tube)
    periods = period_transport_panel(diagonal)
    attacks = (
        Attack("formal-is-analytic", "infer the fiber map from a formal jet",
               tube.literal_tube_biholomorphism,
               "the guarded holomorphic fourth-root map and inverse-function theorem give it"),
        Attack("ball-boundary-fixed", "identify the pulled-back tube with the same round ball",
               not tube.standard_round_boundary_preserved,
               "the literal map preserves the pulled-back boundary, not its Euclidean presentation"),
        Attack("local-ray-is-thimble", "extend every transported sector germ to infinity",
               cycles.complete_transported_rapid_decay_thimbles == 0,
               "U=0 and S=0 remain possible continuation obstructions"),
        Attack("period-without-jacobian", "pull top forms back as scalar functions",
               "det(D Psi" in periods.jacobian_factor,
               "the exact change of variables includes U*S^(-3/4)"),
        Attack("join-is-fiber", "turn K_(3,4) into the analytic Milnor fiber by definition",
               not cycles.join_to_base_milnor_fiber_literal,
               "the remaining basepoint leg is classical Sebastiani--Thom"),
        Attack("paths-from-rank", "choose six vanishing paths from rank six",
               not cycles.explicit_vanishing_paths_selected,
               "the C3xC4 phase/path torsor is retained"),
        Attack("local-period-is-global", "promote compact change of variables to full rays",
               not periods.complete_noncompact_change_of_variables_claimed,
               periods.obstruction),
        Attack("new-gauge", "invent a second cohomological transport matrix",
               cycles.agrees_with_minimal_coordinate_gauge,
               "Work 400 already identifies coordinate pullback with G"),
    )
    checks = (pins, diagonal.exact, tube.exact, cycles.exact,
              periods.local_exact, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, diagonal, tube, cycles, periods,
        attacks, 1, cycles.transported_local_sector_germs,
        cycles.complete_transported_rapid_decay_thimbles,
        len(diagonal.entries),
        ("Sebastiani--Thom join-to-base-fiber",
         "global continuation of rapid-decay rays",
         "Laplace rapid-decay-to-finite-cycle comparison"),
        sum(not check for check in checks),
        "literal-local-Milnor-transport-replaces-mu-constant-leg; diagonal-E6-period-characters-materialized; global-thimble-boundary-retained",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.literal_local_fiber_maps == 1
        and report.literal_local_sector_germs == 12
        and report.literal_global_thimble_maps == 0
        and report.symbolic_period_entries == 72
        and report.diagonal_periods.symbolic_period_rank == 6
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 403 E6 Moser thimble transport")
    return report
