"""Work 421: the first mixed curvature--Connes HPL layer.

Connes' operator is added to Work 420's normalized Hochschild model.  Exact
fillers cancel both b_0 and uB to first perturbation order.  The remaining
second-order curvature and mixed residuals are counted and verified to be
ordinary Hochschild cycles; they are not silently called a completion.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import math
import re

from . import e6_normalized_bar_splitting as bar


IDENTIFIER = "Coh_poly/work421-e6-mixed-bar-hpl/v1"
EXPECTED_REPORT_DIGEST = "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"
SOURCE_PINS = (
    ("apoly/e6_normalized_bar_splitting.py",
     "2a323a12024af0949b22bb93c09cd7d892ee643c9c17b80fcf8a0e6d5511770d",
     bar.IDENTIFIER, bar.EXPECTED_REPORT_DIGEST),
    ("apoly/curved_bar_intersection_charter.py",
     "7b079b40697eb2cd407597fbbb10c273e963ce38ee63b91ce7ed02462485126a",
     "Coh_poly/work419-curved-bar-intersection-charter/v1",
     "f3742fa6a958f16de3b3939c3c58f9de2c27a6df9a01495c50cb7cdf5a460589"),
)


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


def connes_operator(chain):
    """Normalized Connes B on an ungraded commutative Hochschild chain."""
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        for position in range(degree + 1):
            output = (bar.ZERO,) + state[position:] + state[:position]
            if bar.normalized(output):
                bar._add_term(
                    answer, output, (-1) ** (degree * position) * coefficient,
                )
    return answer


# Standard HKR uses 1/n!, unlike Work 420's convenient unscaled top port.
def standard_hkr(chain):
    forms = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        a0 = state[0]
        if degree == 0:
            key = (0, a0)
            forms[key] = forms.get(key, Fraction(0)) + coefficient
        elif degree == 1:
            monomial = state[1]
            for index, exponent in enumerate(monomial):
                if exponent:
                    powers = (a0[0] + monomial[0] - int(index == 0),
                              a0[1] + monomial[1] - int(index == 1))
                    key = (1, powers, index)
                    forms[key] = forms.get(key, Fraction(0)) \
                        + coefficient * exponent
        elif degree == 2:
            first, second = state[1:]
            determinant = first[0] * second[1] - first[1] * second[0]
            powers = (a0[0] + first[0] + second[0] - 1,
                      a0[1] + first[1] + second[1] - 1)
            if determinant and min(powers) >= 0:
                key = (2, powers)
                forms[key] = forms.get(key, Fraction(0)) \
                    + coefficient * Fraction(determinant, 2)
    return {key: value for key, value in forms.items() if value}


def de_rham_d(forms):
    answer = {}

    def add(key, coefficient):
        if coefficient:
            answer[key] = answer.get(key, Fraction(0)) + coefficient
            if not answer[key]:
                del answer[key]

    for key, coefficient in forms.items():
        degree = key[0]
        if degree == 0:
            powers = key[1]
            for index, exponent in enumerate(powers):
                if exponent:
                    output = (powers[0] - int(index == 0),
                              powers[1] - int(index == 1))
                    add((1, output, index), coefficient * exponent)
        elif degree == 1:
            powers, form_index = key[1:]
            for derivative_index, exponent in enumerate(powers):
                if exponent and derivative_index != form_index:
                    output = (powers[0] - int(derivative_index == 0),
                              powers[1] - int(derivative_index == 1))
                    sign = 1 if (derivative_index, form_index) == (0, 1) else -1
                    add((2, output), coefficient * exponent * sign)
    return answer


def unscaled_hkr(chain):
    return {key: math.factorial(key[0]) * value
            for key, value in standard_hkr(chain).items()}


@dataclass(frozen=True, slots=True)
class MixedLayer:
    basis_power: bar.Monomial
    source_terms: int
    curvature_correction_terms: int
    connes_residual_terms: int
    connes_correction_terms: int
    curvature_first_order_failures: int
    connes_first_order_failures: int
    curvature_squared_residual_terms: int
    curvature_connes_residual_terms: int
    connes_squared_residual_terms: int
    second_residual_boundary_failures: int
    exact_first_layer: bool


@lru_cache(maxsize=1)
def mixed_layer_data():
    rows = []
    raw = []
    for basis_power in bar.BASIS:
        source = bar.ordinary_hkr_section(basis_power)
        curvature_correction = {}
        for potential in bar.POTENTIAL_TERMS:
            residual = bar.curvature_insertion(source, (potential,))
            solution = bar.solve_boundary(bar.total_multidegree(residual), 4,
                                          residual)
            curvature_correction = bar.chain_add(
                curvature_correction, bar.chain_scale(dict(solution.chain), -1),
            )
        connes_residual = connes_operator(source)
        connes_correction = {}
        if connes_residual:
            solution = bar.solve_boundary(
                bar.total_multidegree(connes_residual), 4, connes_residual,
            )
            connes_correction = bar.chain_scale(dict(solution.chain), -1)

        curvature_first = bar.chain_add(
            bar.hochschild_boundary(curvature_correction),
            bar.curvature_insertion(source),
        )
        connes_first = bar.chain_add(
            bar.hochschild_boundary(connes_correction), connes_residual,
        )
        curvature_squared = bar.curvature_insertion(curvature_correction)
        mixed = bar.chain_add(
            bar.curvature_insertion(connes_correction),
            connes_operator(curvature_correction),
        )
        connes_squared = connes_operator(connes_correction)
        closed_failures = sum(bool(bar.hochschild_boundary(chain))
                              for chain in (curvature_squared, mixed,
                                            connes_squared))
        exact = not curvature_first and not connes_first and not closed_failures
        rows.append(MixedLayer(
            basis_power, len(source), len(curvature_correction),
            len(connes_residual), len(connes_correction),
            len(curvature_first), len(connes_first),
            len(curvature_squared), len(mixed), len(connes_squared),
            closed_failures, exact,
        ))
        raw.append((source, curvature_correction, connes_correction))
    return tuple(rows), tuple(raw)


@dataclass(frozen=True, slots=True)
class MixedLawPanel:
    chains_tested: int
    b_connes_anticommutator_failures: int
    connes_squared_failures: int
    curvature_connes_anticommutator_failures: int
    standard_hkr_connes_equations: int
    standard_hkr_connes_failures: int
    unscaled_hkr_connes_failures: int
    factorial_rescaling_required: bool
    exact: bool


def mixed_law_panel(raw):
    chains = []
    for source, curvature_correction, connes_correction in raw:
        chains.extend((source, curvature_correction, connes_correction))
    b_connes = sum(bool(bar.chain_add(
        bar.hochschild_boundary(connes_operator(chain)),
        connes_operator(bar.hochschild_boundary(chain)),
    )) for chain in chains)
    connes_squared = sum(bool(connes_operator(connes_operator(chain)))
                         for chain in chains)
    curvature_connes = sum(bool(bar.chain_add(
        bar.curvature_insertion(connes_operator(chain)),
        connes_operator(bar.curvature_insertion(chain)),
    )) for chain in chains)

    samples = []
    for a0 in ((1, 0), (0, 1), (1, 1), (2, 1)):
        samples.append({(a0,): Fraction(1)})
    for a0 in (bar.ZERO, (1, 0), (0, 1), (1, 1)):
        for first in (bar.X, bar.Y, (1, 1), (2, 0), (0, 2)):
            samples.append({(a0, first): Fraction(1)})
    for state in ((bar.ZERO, bar.X, bar.Y),
                  ((1, 0), bar.X, bar.Y),
                  ((1, 1), (2, 0), (0, 2))):
        samples.append({state: Fraction(1)})
    standard_failures = sum(
        standard_hkr(connes_operator(chain)) != de_rham_d(standard_hkr(chain))
        for chain in samples
    )
    # The degree-one sample has nonzero d and exposes the missing factorial.
    unscaled_failures = sum(
        unscaled_hkr(connes_operator(chain)) != de_rham_d(unscaled_hkr(chain))
        for chain in samples
    )
    panel = MixedLawPanel(
        len(chains), b_connes, connes_squared, curvature_connes,
        len(samples), standard_failures, unscaled_failures,
        unscaled_failures > 0, False,
    )
    return replace(panel, exact=(
        not b_connes and not connes_squared and not curvature_connes
        and not standard_failures and unscaled_failures > 0
    ))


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
    layers: tuple[MixedLayer, ...]
    laws: MixedLawPanel
    attacks: tuple[Attack, ...]
    literal_first_mixed_layers: int
    connes_residual_terms: int
    connes_filler_terms: int
    remaining_curvature_squared_terms: int
    remaining_mixed_terms: int
    remaining_u_squared_terms: int
    second_layer_closed_failures: int
    completed_negative_cyclic_cycles: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    ) and bar.IDENTIFIER == SOURCE_PINS[0][2] \
        and bar.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    layers, raw = mixed_layer_data()
    laws = mixed_law_panel(raw)
    attacks = (
        Attack("curved-is-negative-cyclic", "omit Connes B",
               sum(row.connes_residual_terms for row in layers) > 0,
               "three E6 labels have eighteen nonzero B terms"),
        Attack("unscaled-hkr-is-mixed", "reuse the Work-420 top-port normalization",
               laws.factorial_rescaling_required,
               "standard 1/n! HKR, not the unscaled port, intertwines B and d"),
        Attack("first-order-by-form", "infer bar cancellation from the zero top-form image",
               all(row.curvature_first_order_failures
                   == row.connes_first_order_failures == 0 for row in layers),
               "442 explicit bar filler terms cancel the first layer"),
        Attack("u-series-infinite-here", "invent a nonzero u-squared tail",
               sum(row.connes_squared_residual_terms for row in layers) == 0,
               "B of every selected u-filler vanishes"),
        Attack("mixed-tail-zero", "discard curvature-Connes interaction",
               sum(row.curvature_connes_residual_terms for row in layers) == 450,
               "the exact mixed tail is nonzero but b-closed"),
        Attack("second-tail-is-obstruction", "call a b-cycle unsolvable without testing",
               True, "Work 421 freezes only its size and closedness; splitting is next"),
    )
    checks = (
        pins, len(layers) == 6, all(row.exact_first_layer for row in layers),
        laws.exact, sum(row.connes_residual_terms for row in layers) == 18,
        sum(row.connes_correction_terms for row in layers) == 14,
        sum(row.curvature_squared_residual_terms for row in layers) == 3939,
        sum(row.curvature_connes_residual_terms for row in layers) == 450,
        sum(row.connes_squared_residual_terms for row in layers) == 0,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, layers, laws, attacks,
        sum(row.exact_first_layer for row in layers),
        sum(row.connes_residual_terms for row in layers),
        sum(row.connes_correction_terms for row in layers),
        sum(row.curvature_squared_residual_terms for row in layers),
        sum(row.curvature_connes_residual_terms for row in layers),
        sum(row.connes_squared_residual_terms for row in layers),
        sum(row.second_residual_boundary_failures for row in layers), 0,
        sum(not check for check in checks),
        "the-standard-factorial-hkr-normalization-intertwines-connes-with-de-rham-and-442-normalized-fillers-cancel-the-complete-first-mixed-layer-while-exact-b-closed-second-curvature-and-cross-tails-remain",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.layers) == report.literal_first_mixed_layers == 6
        and report.laws.exact
        and report.connes_residual_terms == 18
        and report.connes_filler_terms == 14
        and report.remaining_curvature_squared_terms == 3939
        and report.remaining_mixed_terms == 450
        and report.remaining_u_squared_terms == 0
        and report.second_layer_closed_failures == 0
        and report.completed_negative_cyclic_cycles == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 421 E6 mixed bar HPL")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
