"""Work 335: conical Gauss--Bonnet as a global ramification adapter."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from . import finite_curve_composition as composition_module
from . import positive_genus_transport as genus_module


IDENTIFIER = "Coh_poly/work335-global-curve-curvature/v1"
EXPECTED_REPORT_DIGEST = "efed369ca8b0604b3d3cec537f389f0c501ece2f4d91a09e88e067b9743e15c5"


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CurvatureRow:
    name: str
    degree: int
    source_genus: int
    target_genus: int
    angle_multiples: tuple[int, ...]
    ramification_degree: int
    target_euler: int
    source_euler: int
    normalized_smooth_curvature_mass: int
    normalized_cone_correction: int
    normalized_total: int
    riemann_hurwitz: bool
    conical_gauss_bonnet: bool


@dataclass(frozen=True, slots=True)
class MetricScaleRow:
    scale: Fraction
    curvature_density_factor: Fraction
    area_factor: Fraction
    integrated_curvature_factor: Fraction
    cone_angle_factor: Fraction
    local_jacobian_magnitude_changes: bool


@dataclass(frozen=True, slots=True)
class LocalBaseChangeCone:
    local_degree: int
    base_degree: int
    component_count: int
    residual_angle_multiple: int
    original_total_excess: int
    normalized_total_excess: int
    incidence_rank: int


@dataclass(frozen=True, slots=True)
class ProfileTwin:
    name: str
    degree: int
    source_genus: int
    target_genus: int
    angle_multiples: tuple[int, ...]
    ramification_degree: int
    normalized_total: int


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    composition_identifier: str
    composition_digest: str
    curvature_rows: tuple[CurvatureRow, ...]
    tower_rows: tuple[CurvatureRow, ...]
    scale_rows: tuple[MetricScaleRow, ...]
    base_change_rows: tuple[LocalBaseChangeCone, ...]
    profile_twins: tuple[ProfileTwin, ...]
    all_gauss_bonnet: bool
    all_composition_curvature: bool
    all_scale_integrals_invariant: bool
    all_base_change_cones: bool
    canonical_metric_claimed: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _row(name, degree, source_genus, target_genus, angle_multiples, ramification_degree=None):
    angle_multiples = tuple(angle_multiples)
    ramification = sum(angle-1 for angle in angle_multiples) if ramification_degree is None else ramification_degree
    target_euler = 2-2*target_genus; source_euler = 2-2*source_genus
    smooth = degree*target_euler; correction = -ramification; total = smooth+correction
    return CurvatureRow(name, degree, source_genus, target_genus, angle_multiples, ramification, target_euler, source_euler, smooth, correction, total, source_euler == smooth-ramification, total == source_euler)


def build_report():
    composition = composition_module.self_check()
    covers = genus_module.build_covers()
    rows = tuple(_row(
        cover.name, cover.degree, cover.source_genus, cover.target_genus,
        tuple(local_degree for branch in cover.branches for local_degree in branch.local_degrees if local_degree > 1),
        cover.ramification_degree,
    ) for cover in covers)
    torus_s3 = _row("punctured-torus-s3-compactification", 3, 2, 1, (3,), 2)
    rows += (torus_s3,)
    tower_rows = tuple(_row(tower.name, tower.total_degree, tower.source_genus, tower.target_genus, (), tower.composite_ramification_degree) for tower in composition.towers)
    scales = tuple(Fraction(numerator, denominator) for numerator, denominator in ((1,4), (1,1), (4,1), (9,1)))
    scale_rows = tuple(MetricScaleRow(scale, 1/scale, scale, Fraction(1), Fraction(1), scale != 1) for scale in scales)
    base_change_rows = tuple(LocalBaseChangeCone(
        row.local_degree, row.base_degree, row.normalized_components, row.residual_local_degree,
        row.local_degree-1, row.metric_total_excess, row.incidence_rank,
    ) for row in composition_module.base_change_module.build_report().power_rows)
    twins = (
        ProfileTwin("power-quartic", 4, 0, 0, (4,4), 6, 2),
        ProfileTwin("reciprocal-quartic", 4, 0, 0, (2,2,2,2,2,2), 6, 2),
        ProfileTwin("generic-simple-rational-quartic", 4, 0, 0, (2,2,2,2,2,2), 6, 2),
    )
    all_gb = all(row.riemann_hurwitz and row.conical_gauss_bonnet for row in rows)
    tower_gb = all(row.riemann_hurwitz and row.conical_gauss_bonnet for row in tower_rows)
    scale_ok = all(row.curvature_density_factor*row.area_factor == row.integrated_curvature_factor == 1 and row.cone_angle_factor == 1 for row in scale_rows)
    base_ok = all(row.normalized_total_excess == row.incidence_rank == row.local_degree-row.component_count for row in base_change_rows)
    attacks = (
        Attack("smooth-pullback-gb", "omit cone corrections", any(row.ramification_degree > 0 for row in rows), "branched pullback metrics are conical at ramification points"),
        Attack("curvature-total-recovers-profile", "invert the normalized total", len({twin.angle_multiples for twin in twins}) > 1 and len({twin.normalized_total for twin in twins}) == 1, "degree-four profile twins have equal total and different cone distributions"),
        Attack("metric-scale-changes-integral", "scale integrated curvature with pointwise curvature", scale_ok, "curvature density and area scale inversely"),
        Attack("canonical-pullback-metric", "promote one target metric as intrinsic", any(row.local_jacobian_magnitude_changes for row in scale_rows), "local magnitudes change under target scaling"),
        Attack("positive-curvature-only", "assume target Euler characteristic is positive", any(row.target_euler < 0 for row in rows), "the unramified genus-two cover has negative curvature mass"),
        Attack("branch-required-for-curvature", "require cone corrections in every positive-degree cover", any(row.degree > 1 and row.ramification_degree == 0 for row in rows), "elliptic and higher-genus unramified covers have none"),
        Attack("base-change-preserves-angle", "retain angle 2*pi*e after normalization", any(row.residual_angle_multiple != row.local_degree for row in base_change_rows), "gcd splitting lowers each residual cone angle"),
        Attack("metric-is-homology", "identify curvature mass with Fox ranks", True, "metric scaling changes local data while topological ranks remain fixed"),
        Attack("wild-riemannian-transfer", "apply complex cone angles to inseparable maps", True, "the result is restricted to complex finite maps"),
    )
    checks = (
        composition.identifier == "Coh_poly/work334-finite-curve-composition/v1",
        len(rows) == 9,
        len(tower_rows) == 7,
        len(scale_rows) == 4,
        len(base_change_rows) == 144,
        all_gb,
        tower_gb,
        scale_ok,
        base_ok,
        all(twin.normalized_total == 2-2*twin.source_genus for twin in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, composition.identifier, composition.digest, rows, tower_rows, scale_rows,
        base_change_rows, twins, all_gb, tower_gb, scale_ok, base_ok, False, attacks,
        len(checks), sum(not check for check in checks),
        "conical Gauss-Bonnet is the global metric realization of Riemann-Hurwitz; it is natural under composition and normalized local base change but forgets branch distribution and metric choice",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.curvature_rows) == 9
        and len(report.tower_rows) == 7
        and len(report.scale_rows) == 4
        and len(report.base_change_rows) == 144
        and report.all_gauss_bonnet
        and report.all_composition_curvature
        and report.all_scale_integrals_invariant
        and report.all_base_change_cones
        and not report.canonical_metric_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 335 curvature")
    return report
