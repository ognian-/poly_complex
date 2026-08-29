"""Work 350: occurrence folds and the object-per-dimension filtration probe."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import conductor_different_adapter as adapter
from . import conductor_cotangent_vanishing as cotangent


IDENTIFIER = "Coh_poly/work350-conductor-fold-dimension/v1"
EXPECTED_REPORT_DIGEST = "319d16dc53b4fa715022b7d4ee868223d6486e1d7522c7bd17b3eb1381470a6f"
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca", filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_different_adapter.py", "3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e", adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_cotangent_vanishing.py", "811ae59975911cfdd231b8609a05425a20984e6b9a2a325eb501bc14ccb616fd", cotangent.IDENTIFIER, cotangent.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class ConductorOccurrence:
    token: str
    source_address: str
    profile: str
    kind: str
    filtration_level: int
    codimension: int
    weight_numerator: int
    weight_denominator: int
    contribution_numerator: int
    contribution_denominator: int
    residue_degree: int


def _component_occurrences(component, profile_map):
    profile = profile_map.get(component.profile)
    rows = []
    if profile is not None and profile.steps:
        for step in profile.steps:
            contribution = Fraction(step.contribution_numerator,
                                    step.contribution_denominator) * component.residue_degree
            rows.append(ConductorOccurrence(
                f"{component.address}/I{step.level}", component.address,
                component.profile, "filtration-step", step.level,
                step.codimension, step.weight_numerator, step.weight_denominator,
                contribution.numerator, contribution.denominator,
                component.residue_degree,
            ))
    elif component.artin == 0:
        rows.append(ConductorOccurrence(
            f"{component.address}/I0", component.address, component.profile,
            "unramified-zero", 0, 0, 1, 1, 0, 1, component.residue_degree,
        ))
    else:
        tame = component.tame_defect * component.residue_degree
        swan = component.swan * component.residue_degree
        rows.append(ConductorOccurrence(
            f"{component.address}/I0", component.address, component.profile,
            "supplied-tame-summary", 0, component.tame_defect, 1, 1,
            tame, 1, component.residue_degree,
        ))
        if swan:
            rows.append(ConductorOccurrence(
                f"{component.address}/Swan", component.address, component.profile,
                "unresolved-swan-summary", -1, component.swan, 1, 1,
                swan, 1, component.residue_degree,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class FoldPanel:
    name: str
    occurrences: tuple[ConductorOccurrence, ...]
    addressed_occurrence_count: int
    distinct_source_addresses: int
    folded_tame: int
    folded_swan: int
    folded_artin: int
    branch_divisor_coefficient: int
    exact: bool
    provenance_before_fold: bool
    provenance_reconstructible_after_scalar_fold: bool


def fold_panels():
    profile_map = {row.name: row for row in filtration.profiles()}
    rows = []
    for panel in adapter.panels():
        occurrences = tuple(item for component in panel.components
                            for item in _component_occurrences(component, profile_map))
        total = sum((Fraction(item.contribution_numerator,
                              item.contribution_denominator) for item in occurrences),
                    Fraction(0))
        tame = sum(item.contribution_numerator // item.contribution_denominator
                   for item in occurrences if item.kind in
                   ("filtration-step", "supplied-tame-summary") and
                   item.filtration_level == 0)
        swan = total - tame
        rows.append(FoldPanel(
            panel.name, occurrences, len(occurrences),
            len({item.source_address for item in occurrences}), tame,
            int(swan), int(total), panel.branch_divisor_coefficient,
            total.denominator == 1 and int(total) == panel.artin_conductor ==
            panel.branch_divisor_coefficient,
            len({item.token for item in occurrences}) == len(occurrences), False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class GradedCarrier:
    name: str
    coefficient_kind: str
    levels: tuple[int, ...]
    contributions: tuple[tuple[int, int], ...]
    total_numerator: int
    total_denominator: int
    integral_total: bool
    every_level_integral: bool
    canonical_boundary_supplied: bool
    d_squared_zero_verified: bool
    cellular_complex_claimed: bool
    natural_interpretation: str


def graded_carriers():
    as_profile = filtration.artin_schreier_profile(3, 2)
    as_contributions = tuple((step.contribution_numerator,
                              step.contribution_denominator) for step in as_profile.steps)
    as_total = sum((Fraction(a, b) for a, b in as_contributions), Fraction(0))
    cyclic_four = ((1, 1), (1, 2), (1, 2))
    cyclic_total = sum((Fraction(a, b) for a, b in cyclic_four), Fraction(0))
    tame = ((4, 1),)
    return (
        GradedCarrier(
            "AS-p3-break2-permutation", "integral permutation conductor",
            (0, 1, 2), as_contributions, as_total.numerator,
            as_total.denominator, as_total.denominator == 1,
            all(b == 1 for _, b in as_contributions), False, False, False,
            "three lower-inertia depths with equal fixed-space defect",
        ),
        GradedCarrier(
            "cyclic-four-character-control", "rational weighted character conductor",
            (0, 1, 2), cyclic_four, cyclic_total.numerator,
            cyclic_total.denominator, cyclic_total.denominator == 1,
            all(b == 1 for _, b in cyclic_four), False, False, False,
            "I0=C4 and I1=I2=C2; two half-contributions group to one integer",
        ),
        GradedCarrier(
            "tame-single-level", "integral tame conductor", (0,), tame, 4, 1,
            True, True, False, False, False,
            "one augmentation-defect level and no positive-depth Swan data",
        ),
    )


@dataclass(frozen=True, slots=True)
class FoldTwin:
    left: str
    right: str
    same_folded_artin: bool
    different_occurrence_count: bool
    different_depth_spectrum: bool
    scalar_fold_nonfaithful: bool


@dataclass(frozen=True, slots=True)
class Collision:
    target: str
    source_panels: tuple[str, ...]
    source_tokens: tuple[str, ...]
    pushed_coefficient: int
    token_count_before: int
    scalar_count_after: int
    provenance_lost: bool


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
    folds: tuple[FoldPanel, ...]
    graded_carriers: tuple[GradedCarrier, ...]
    fold_twins: tuple[FoldTwin, ...]
    collisions: tuple[Collision, ...]
    attacks: tuple[Attack, ...]
    exact_fold_count: int
    fractional_level_carriers: int
    integral_total_carriers: int
    cellular_complexes_claimed: int
    canonical_boundaries_supplied: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (filtration.self_check(), adapter.self_check(), cotangent.self_check())
    folds = fold_panels()
    by_name = {row.name: row for row in folds}
    graded = graded_carriers()
    twins = (
        FoldTwin(
            "as-p2-m3", "as-p3-m1",
            by_name["as-p2-m3"].folded_artin == by_name["as-p3-m1"].folded_artin,
            by_name["as-p2-m3"].addressed_occurrence_count != by_name["as-p3-m1"].addressed_occurrence_count,
            tuple(item.filtration_level for item in by_name["as-p2-m3"].occurrences) !=
            tuple(item.filtration_level for item in by_name["as-p3-m1"].occurrences), True,
        ),
        FoldTwin(
            "tame-cubic", "tame-split-22",
            by_name["tame-cubic"].folded_artin == by_name["tame-split-22"].folded_artin,
            by_name["tame-cubic"].distinct_source_addresses != by_name["tame-split-22"].distinct_source_addresses,
            tuple(item.source_address for item in by_name["tame-cubic"].occurrences) !=
            tuple(item.source_address for item in by_name["tame-split-22"].occurrences), True,
        ),
    )
    collision_sources = (by_name["as-p3-m1"], by_name["tame-split-22"])
    collision_tokens = tuple(item.token for row in collision_sources for item in row.occurrences)
    collisions = (Collision(
        "shared-target-b", tuple(row.name for row in collision_sources),
        collision_tokens, sum(row.folded_artin for row in collision_sources),
        len(collision_tokens), 1, len(collision_tokens) > 1,
    ),)
    attacks = (
        Attack("fold-is-faithful", "recover occurrence depths and addresses from the scalar conductor",
               all(row.scalar_fold_nonfaithful and row.same_folded_artin for row in twins),
               "two fold twins have equal output and different source geometry"),
        Attack("pushforward-retains-provenance", "recover collided source tokens from B_f",
               all(row.provenance_lost for row in collisions),
               "four addressed occurrences collapse to one target coefficient"),
        Attack("integral-total-means-integral-levels", "turn every weighted depth into an integral number of cells",
               any(row.integral_total and not row.every_level_integral for row in graded),
               "the cyclic-four character has two half-level contributions and integral total two"),
        Attack("filtration-is-chain", "interpret inclusions I_(r+1)<=I_r as a differential",
               all(not row.canonical_boundary_supplied and not row.cellular_complex_claimed for row in graded),
               "no signed boundary or d^2=0 law is supplied"),
        Attack("swan-is-one-untyped-scalar", "erase the positive-depth decomposition",
               by_name["as-p3-m2"].addressed_occurrence_count == 3,
               "the break-two profile retains levels zero, one, and two"),
    )
    exact = tuple(row for row in folds if row.exact and row.provenance_before_fold and
                  not row.provenance_reconstructible_after_scalar_fold)
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(folds) == 14, len(exact) == len(folds), len(graded) == 3,
        len(twins) == 2, len(collisions) == 1,
        all(row.same_folded_artin and row.scalar_fold_nonfaithful for row in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], folds, graded, twins,
        collisions, attacks, len(exact),
        sum(not row.every_level_integral for row in graded),
        sum(row.integral_total for row in graded),
        sum(row.cellular_complex_claimed for row in graded),
        sum(row.canonical_boundary_supplied for row in graded),
        sum(not check for check in checks),
        "ramification depth supplies a meaningful weighted graded object and an exact occurrence fold, but neither integral total nor filtration inclusions manufacture a cellular boundary; object-per-dimension gains traction without becoming an ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.folds) == report.exact_fold_count == 14
        and len(report.graded_carriers) == 3 and len(report.fold_twins) == 2
        and len(report.collisions) == 1 and len(report.attacks) == 5
        and report.fractional_level_carriers == 1
        and report.integral_total_carriers == 3
        and report.cellular_complexes_claimed == report.canonical_boundaries_supplied == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 350 conductor fold dimension")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
