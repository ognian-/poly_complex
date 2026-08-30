"""Work 428: split the second mixed bar layer and expose its next frontier.

Every Work 421 curvature--Connes residual is solved as a normalized
Hochschild boundary, component by component.  The complete pure-curvature
second layer is also solved for the unit class.  These are literal second
HPL corrections, not a completed negative-cyclic cycle: their third tails
are materialized and remain nonzero.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import re

from . import e6_mixed_bar_hpl as mixed


IDENTIFIER = "Coh_poly/work428-e6-second-bar-coherence/v1"
EXPECTED_REPORT_DIGEST = "4b6a3ad8ecc4c13831cd8c822ffd99911233d43f10e1f091927251e11a295638"
SOURCE_PINS = (
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     mixed.IDENTIFIER, mixed.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_triresolution_polarization.py",
     "34251eb74f36e21004341f1ef66751948c4d42c5ba2be5309bccad25bf42eb5f",
     "Coh_poly/work427-e6-triresolution-polarization/v1",
     "d938e6762793c2c9ae85eb53e9deb4694299b739a2b78daa3f2d3d5312323ded"),
)


bar = mixed.bar


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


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


def _chain_digest(chain):
    payload = tuple((state, value.numerator, value.denominator)
                    for state, value in sorted(chain.items()))
    return hashlib.sha256(repr(payload).encode("ascii")).hexdigest()


def split_multidegrees(chain):
    answer = defaultdict(dict)
    for state, coefficient in chain.items():
        degree = (sum(monomial[0] for monomial in state),
                  sum(monomial[1] for monomial in state))
        answer[degree][state] = coefficient
    return {degree: component for degree, component in sorted(answer.items())}


@dataclass(frozen=True, slots=True)
class SplitWitness:
    kind: str
    basis_power: tuple[int, int]
    multidegree: tuple[int, int]
    residual_terms: int
    filler_terms: int
    domain_dimension: int
    target_dimension: int
    boundary_rank: int
    boundary_failures: int
    normalized_filler: bool
    filler_digest: str
    exact: bool


def solve_components(kind, basis_power, target):
    witnesses = []
    correction = {}
    for multidegree, component in split_multidegrees(target).items():
        solution = bar.solve_boundary(multidegree, 6, component)
        filler = bar.chain_scale(dict(solution.chain), -1)
        boundary_failure = int(bool(bar.chain_add(
            bar.hochschild_boundary(filler), component,
        )))
        normalized = all(map(bar.normalized, filler))
        exact = solution.exact and not boundary_failure and normalized
        witnesses.append(SplitWitness(
            kind, basis_power, multidegree, len(component), len(filler),
            solution.domain_dimension, solution.target_dimension,
            solution.boundary_rank, boundary_failure, normalized,
            _chain_digest(filler), exact,
        ))
        correction = bar.chain_add(correction, filler)
    return tuple(witnesses), correction


@dataclass(frozen=True, slots=True)
class MixedSquarePanel:
    source_classes: int
    nonzero_source_classes: int
    multigraded_components: int
    residual_terms: int
    filler_terms: int
    curvature_leg_terms_before_cancellation: int
    connes_leg_terms_before_cancellation: int
    classes_with_both_legs_nonzero: int
    boundary_failures: int
    normalized_failures: int
    anticommutator_failures: int
    semantic_two_cells_earned: int
    equivariant_uniformization_constructed: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class UnitPurePanel:
    basis_power: tuple[int, int]
    multigraded_components: int
    residual_terms: int
    filler_terms: int
    boundary_failures: int
    normalized_failures: int
    complete_second_curvature_layer: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class ThirdTailPanel:
    connes_of_mixed_fillers_terms: int
    connes_of_mixed_fillers_closed_failures: int
    curvature_of_mixed_fillers_terms: int
    unit_curvature_cubed_terms: int
    unit_curvature_cubed_closed_failures: int
    unit_curvature_squared_connes_terms: int
    unit_curvature_squared_connes_closed_failures: int
    next_u_direction_reopens: bool
    all_order_completion_claimed: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class CoherencePanel:
    stabilized_triresolution_cubes: int
    coxeter_transport_four_prisms: int
    new_bar_curvature_connes_two_cells: int
    mixed_cell_equation: str
    higher_product_cells_attached: int
    matrix_factorization_source_cells_attached: int
    status: str
    exact: bool


@lru_cache(maxsize=1)
def second_layer_data():
    layers, raw = mixed.mixed_layer_data()
    mixed_witnesses = []
    mixed_fillers = []
    curvature_leg_terms = connes_leg_terms = both_legs = 0
    anticommutators = 0
    for layer, (_, curvature_first, connes_first) in zip(
            layers, raw, strict=True):
        curvature_leg = bar.curvature_insertion(connes_first)
        connes_leg = mixed.connes_operator(curvature_first)
        target = bar.chain_add(curvature_leg, connes_leg)
        curvature_leg_terms += len(curvature_leg)
        connes_leg_terms += len(connes_leg)
        both_legs += bool(curvature_leg) and bool(connes_leg)
        anticommutators += bool(bar.hochschild_boundary(target))
        witnesses, filler = solve_components(
            "curvature-connes", layer.basis_power, target,
        )
        mixed_witnesses.extend(witnesses)
        mixed_fillers.append(filler)

    unit_source, unit_curvature_first, _ = raw[0]
    del unit_source
    unit_target = bar.curvature_insertion(unit_curvature_first)
    unit_witnesses, unit_filler = solve_components(
        "curvature-squared", layers[0].basis_power, unit_target,
    )

    next_b = tuple(mixed.connes_operator(filler) for filler in mixed_fillers)
    next_curvature = tuple(bar.curvature_insertion(filler)
                           for filler in mixed_fillers)
    unit_third_curvature = bar.curvature_insertion(unit_filler)
    unit_third_connes = mixed.connes_operator(unit_filler)
    third = ThirdTailPanel(
        sum(map(len, next_b)),
        sum(bool(bar.hochschild_boundary(chain)) for chain in next_b),
        sum(map(len, next_curvature)), len(unit_third_curvature),
        int(bool(bar.hochschild_boundary(unit_third_curvature))),
        len(unit_third_connes),
        int(bool(bar.hochschild_boundary(unit_third_connes))),
        any(next_b), False, False,
    )
    third = replace(third, exact=(
        third.connes_of_mixed_fillers_closed_failures == 0
        and third.unit_curvature_cubed_closed_failures == 0
        and third.unit_curvature_squared_connes_closed_failures == 0
        and third.next_u_direction_reopens
        and not third.all_order_completion_claimed
    ))
    return (tuple(mixed_witnesses), tuple(unit_witnesses), third,
            curvature_leg_terms, connes_leg_terms, both_legs,
            anticommutators)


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
    mixed_witnesses: tuple[SplitWitness, ...]
    unit_pure_witnesses: tuple[SplitWitness, ...]
    mixed_square: MixedSquarePanel
    unit_pure: UnitPurePanel
    third_tails: ThirdTailPanel
    coherence: CoherencePanel
    attacks: tuple[Attack, ...]
    completed_negative_cyclic_cycles: int
    full_second_curvature_layers: int
    full_second_mixed_layers: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    (mixed_witnesses, unit_witnesses, third, curvature_leg_terms,
     connes_leg_terms, both_legs, anticommutators) = second_layer_data()
    mixed_square = MixedSquarePanel(
        6, len({row.basis_power for row in mixed_witnesses}),
        len(mixed_witnesses), sum(row.residual_terms for row in mixed_witnesses),
        sum(row.filler_terms for row in mixed_witnesses),
        curvature_leg_terms, connes_leg_terms, both_legs,
        sum(row.boundary_failures for row in mixed_witnesses),
        sum(not row.normalized_filler for row in mixed_witnesses),
        anticommutators, len(mixed_witnesses), False,
        len(mixed_witnesses) == 6
        and sum(row.residual_terms for row in mixed_witnesses) == 450
        and sum(row.filler_terms for row in mixed_witnesses) == 535
        and all(row.exact for row in mixed_witnesses)
        and anticommutators == 0,
    )
    unit_pure = UnitPurePanel(
        (0, 0), len(unit_witnesses),
        sum(row.residual_terms for row in unit_witnesses),
        sum(row.filler_terms for row in unit_witnesses),
        sum(row.boundary_failures for row in unit_witnesses),
        sum(not row.normalized_filler for row in unit_witnesses),
        len(unit_witnesses) == 3 and all(row.exact for row in unit_witnesses),
        len(unit_witnesses) == 3
        and sum(row.residual_terms for row in unit_witnesses) == 320
        and sum(row.filler_terms for row in unit_witnesses) == 726
        and all(row.exact for row in unit_witnesses),
    )
    coherence = CoherencePanel(
        180, 180, len(mixed_witnesses),
        "b c_(fu) + b_0 c_u + B c_f = 0 in each multigrade",
        0, 0,
        "six intrinsic bar two-cells are earned; their equivariant tensor product awaits a uniform second-layer attachment",
        mixed_square.exact,
    )
    attacks = (
        Attack("closed-is-obstructed", "call the Work-421 mixed cycles nonsplittable",
               mixed_square.boundary_failures == 0,
               "535 normalized terms split all 450 residual terms"),
        Attack("mixed-tail-zero", "discard curvature--Connes interaction",
               mixed_square.residual_terms == 450,
               "six nonzero multigraded components remain visible"),
        Attack("drop-curvature-leg", "keep only B c_f in the square boundary",
               mixed_square.curvature_leg_terms_before_cancellation == 140,
               "three source classes have a nonzero b_0 c_u leg"),
        Attack("drop-connes-leg", "keep only b_0 c_u in the square boundary",
               mixed_square.connes_leg_terms_before_cancellation == 390,
               "four source classes have a nonzero B c_f leg"),
        Attack("unit-second-is-completion", "stop the unit curvature series after c_ff",
               third.unit_curvature_cubed_terms == 10148,
               "the next pure curvature tail is large, nonzero, and b-closed"),
        Attack("u-direction-terminated", "infer termination from B c_u=0",
               third.next_u_direction_reopens,
               "B c_fu contributes 427 terms at the following layer"),
        Attack("chosen-filler-is-canonical", "promote the lexicographic right inverse",
               len({row.filler_digest for row in mixed_witnesses}) == 6,
               "the digests freeze chosen witnesses, not uniqueness"),
        Attack("second-cells-auto-equivariant", "tensor the six uneven cells with Coxeter action",
               not mixed_square.equivariant_uniformization_constructed,
               "the component distribution 0,0,1,1,2,2 is again nonuniform"),
    )
    checks = (
        pins, mixed_square.exact, unit_pure.exact, third.exact,
        coherence.exact, all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, mixed_witnesses, unit_witnesses,
        mixed_square, unit_pure, third, coherence, attacks, 0, 1, 6, 0,
        sum(not check for check in checks),
        "all-six-second-curvature-Connes-components-and-the-three-component-unit-curvature-square-have-explicit-normalized-fillers-earning-six-bar-bicomplex-two-cells-and-one-complete-unit-second-layer-while-427-fu2-889-f2u-and-10148-f3-third-tail-terms-show-that-the-periodic-completion-remains-open-and-nonuniform",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.mixed_witnesses) == 6
        and len(report.unit_pure_witnesses) == 3
        and report.mixed_square.exact
        and report.mixed_square.residual_terms == 450
        and report.mixed_square.filler_terms == 535
        and report.unit_pure.exact
        and report.unit_pure.residual_terms == 320
        and report.unit_pure.filler_terms == 726
        and report.third_tails.exact
        and report.third_tails.connes_of_mixed_fillers_terms == 427
        and report.third_tails.unit_curvature_cubed_terms == 10148
        and report.third_tails.unit_curvature_squared_connes_terms == 889
        and report.coherence.exact
        and report.completed_negative_cyclic_cycles == 0
        and report.full_second_curvature_layers == 1
        and report.full_second_mixed_layers == 6
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 428 E6 second bar coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
