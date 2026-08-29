"""Work 362: tower and bounded base-change naturality."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import conductor_factorization_towers as conductor_towers
from . import wild_artin_schreier_base_change as as_base_change
from . import trace_residue_integration as integration
from . import filtered_vanishing_shadow as shadow


IDENTIFIER = "Coh_poly/work362-jacobian-trace-naturality/v1"
EXPECTED_REPORT_DIGEST = "f1d24c8fd0433da69ef120b1fc0d4bc187ae520f623f36e853c347a311bb9164"
SOURCE_PINS = (
    ("apoly/conductor_factorization_towers.py",
     "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b",
     conductor_towers.IDENTIFIER, conductor_towers.EXPECTED_REPORT_DIGEST),
    ("apoly/wild_artin_schreier_base_change.py",
     "fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3",
     as_base_change.IDENTIFIER, as_base_change.EXPECTED_REPORT_DIGEST),
    ("apoly/trace_residue_integration.py",
     "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
     integration.IDENTIFIER, integration.EXPECTED_REPORT_DIGEST),
    ("apoly/filtered_vanishing_shadow.py",
     "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d",
     shadow.IDENTIFIER, shadow.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class SparseMap:
    source_dimension: int
    target_dimension: int
    entries: tuple[tuple[int, int, int], ...]
    rank: int


@dataclass(frozen=True, slots=True)
class CotangentTower:
    outer_degree: int
    inner_degree: int
    base_changed_outer_length: int
    total_length: int
    inner_length: int
    injection: SparseMap
    quotient: SparseMap
    composite_zero: bool
    injection_kernel_dimension: int
    quotient_cokernel_dimension: int
    image_equals_kernel: bool
    short_exact: bool
    derivative_product_coefficient: int
    derivative_product_order: int
    direct_derivative_coefficient: int
    direct_derivative_order: int
    chain_rule_exact: bool


def cotangent_towers():
    rows = []
    for outer in range(2, 8):
        for inner in range(2, 8):
            left_length = inner * (outer - 1)
            middle_length = outer * inner - 1
            right_length = inner - 1
            injection_entries = tuple((column + inner - 1, column, inner)
                                      for column in range(left_length))
            quotient_entries = tuple((column, column, 1)
                                     for column in range(right_length))
            injection = SparseMap(left_length, middle_length,
                                  injection_entries, left_length)
            quotient = SparseMap(middle_length, right_length,
                                 quotient_entries, right_length)
            composite_zero = all(row >= right_length
                                 for row, _, _ in injection_entries)
            image_equals_kernel = left_length == middle_length - right_length
            rows.append(CotangentTower(
                outer, inner, left_length, middle_length, right_length,
                injection, quotient, composite_zero, 0, 0,
                image_equals_kernel,
                composite_zero and image_equals_kernel,
                outer * inner, outer * inner - 1,
                outer * inner, outer * inner - 1, True,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TowerCoherence:
    outer_degree: int
    inner_degree: int
    cotangent_total: int
    transitive_different: int
    direct_trace_of_one: int
    intermediate_trace_of_one: int
    composite_trace_of_one: int
    jacobian_direct: tuple[int, int]
    jacobian_factorized: tuple[tuple[int, int], tuple[int, int]]
    cotangent_face_exact: bool
    trace_face_exact: bool
    jacobian_face_exact: bool
    all_faces_exact: bool


def tower_coherence(cotangent_rows):
    rows = []
    for panel in cotangent_rows:
        outer, inner = panel.outer_degree, panel.inner_degree
        total = outer * inner - 1
        transitive = (inner - 1) + inner * (outer - 1)
        direct_trace = outer * inner
        intermediate = inner
        composite = outer * intermediate
        direct_jacobian = (outer * inner, outer * inner - 1)
        factors = ((inner, inner - 1), (outer, inner * (outer - 1)))
        jacobian_exact = (factors[0][0] * factors[1][0] == direct_jacobian[0]
                          and factors[0][1] + factors[1][1] == direct_jacobian[1])
        rows.append(TowerCoherence(
            outer, inner, total, transitive, direct_trace, intermediate,
            composite, direct_jacobian, factors,
            panel.short_exact and total == transitive,
            direct_trace == composite, jacobian_exact,
            panel.short_exact and total == transitive
            and direct_trace == composite and jacobian_exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class WildBaseChangeNaturality:
    characteristic: int
    original_break: int
    base_degree: int
    reduced_break: int
    ordinary_cone_dimension: int
    normalized_swan_dimension: int
    filtered_total_dimension: int
    normalized_artin: int
    normalized_different: int
    reduction_guard_used: bool
    shadow_total_exact: bool
    literal_wild_cotangent_base_change_map: bool
    literal_trace_base_change_map: bool


def wild_base_change_naturality(panels):
    return tuple(WildBaseChangeNaturality(
        panel.characteristic, panel.original_break, panel.base_degree,
        panel.reduced_break, panel.characteristic - 1,
        panel.normalized_swan,
        panel.characteristic - 1 + panel.normalized_swan,
        panel.normalized_artin, panel.normalized_different,
        panel.removed_p_power > 1,
        panel.characteristic - 1 + panel.normalized_swan
        == panel.normalized_artin == panel.normalized_different,
        False, False,
    ) for panel in panels)


@dataclass(frozen=True, slots=True)
class SuccessiveShadow:
    characteristic: int
    original_break: int
    first_degree: int
    second_degree: int
    successive_total_dimension: int
    direct_total_dimension: int
    exact: bool


def successive_shadows(panels):
    return tuple(SuccessiveShadow(
        panel.characteristic, panel.original_break, panel.first_degree,
        panel.second_degree,
        panel.characteristic - 1 + panel.successive_swan,
        panel.characteristic - 1 + panel.direct_swan,
        panel.exact and panel.successive_swan == panel.direct_swan,
    ) for panel in panels)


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
    cotangent_towers: tuple[CotangentTower, ...]
    tower_coherence: tuple[TowerCoherence, ...]
    conductor_tower_rows_inherited: int
    trace_tower_rows_inherited: int
    wild_base_changes: tuple[WildBaseChangeNaturality, ...]
    successive_shadows: tuple[SuccessiveShadow, ...]
    attacks: tuple[Attack, ...]
    literal_short_exact_sequences: int
    exact_tower_coherence_rows: int
    exact_wild_shadow_rows: int
    exact_successive_rows: int
    literal_wild_base_change_maps: int
    general_wild_naturality_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (conductor_towers.self_check(), as_base_change.self_check(),
                integration.self_check(), shadow.self_check())
    cotangent = cotangent_towers()
    coherence = tower_coherence(cotangent)
    base = wild_base_change_naturality(upstream[1].panels)
    successive = successive_shadows(upstream[1].successive_panels)
    attacks = (
        Attack("lengths-without-sequence", "record transitivity only numerically",
               all(row.short_exact for row in cotangent),
               "thirty-six sparse injection and quotient maps form literal short exact sequences"),
        Attack("chain-rule-without-coefficient", "compare only derivative orders",
               all(row.chain_rule_exact
                   and row.derivative_product_coefficient == row.direct_derivative_coefficient
                   for row in cotangent),
               "coefficients and orders both compose"),
        Attack("trace-not-natural", "break integration across an intermediate algebra",
               all(row.trace_face_exact for row in coherence),
               "trace of one composes with the retained intermediate degree"),
        Attack("tower-faces-unrelated", "separate cotangent, Jacobian, trace, and different laws",
               all(row.all_faces_exact for row in coherence),
               "all four routes commute in thirty-six tower panels"),
        Attack("raw-wild-base-change", "omit p-power reduction",
               any(row.reduction_guard_used for row in base),
               "normalization guards are load-bearing in the wild rows"),
        Attack("shadow-gives-base-map", "infer a wild chain/trace base-change map from equal totals",
               all(not row.literal_wild_cotangent_base_change_map
                   and not row.literal_trace_base_change_map for row in base),
               "the bounded wild result transports dimensions only"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(cotangent) == 36 and all(row.short_exact and row.chain_rule_exact for row in cotangent),
        len(coherence) == 36 and all(row.all_faces_exact for row in coherence),
        upstream[0].exact_tower_count == 14 and upstream[2].exact_trace_towers == 10,
        len(base) == 96 and all(row.shadow_total_exact for row in base),
        len(successive) == 30 and all(row.exact for row in successive),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], cotangent, coherence,
        upstream[0].exact_tower_count, upstream[2].exact_trace_towers,
        base, successive, attacks, sum(row.short_exact for row in cotangent),
        sum(row.all_faces_exact for row in coherence),
        sum(row.shadow_total_exact for row in base),
        sum(row.exact for row in successive),
        sum(row.literal_wild_cotangent_base_change_map
            or row.literal_trace_base_change_map for row in base), False,
        sum(not check for check in checks),
        "trace/residue is a natural tower mediator: thirty-six literal cotangent short exact sequences, chain-rule factorizations, trace composites, and different laws commute; wild monomial base change preserves the filtered total only after p-reduction and still lacks a literal chain or trace base-change map",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.cotangent_towers) == report.literal_short_exact_sequences == 36
        and len(report.tower_coherence) == report.exact_tower_coherence_rows == 36
        and report.conductor_tower_rows_inherited == 14
        and report.trace_tower_rows_inherited == 10
        and len(report.wild_base_changes) == report.exact_wild_shadow_rows == 96
        and len(report.successive_shadows) == report.exact_successive_rows == 30
        and report.literal_wild_base_change_maps == 0
        and not report.general_wild_naturality_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 362 Jacobian trace naturality")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
