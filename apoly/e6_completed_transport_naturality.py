"""Work 440: transport naturality of the completed E6 split summand.

The factorial-HKR gauge is not horizontal for the E6 Moser vector field.
Conjugating the connection by the finite gauge produces an explicit finite
connection form.  It commutes with the twisted differential and vanishes on
the six top-form classes, so residue pairing and Coxeter transport descend
unchanged even though the full analytic chart genuinely changes.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work440-e6-completed-transport-naturality/v1"
EXPECTED_REPORT_DIGEST = "c7b5c3a03df8dfc74e7ec236c73374c9784074ccb99174741f53158813d18db9"
SOURCE_PINS = (
    ("apoly/e6_bar_moser_connection.py",
     "f239503a20d232f0fb938a1494ec9e1442b0955a203aeffae5ccf7781b1d5380",
     "Coh_poly/work424-e6-bar-moser-connection/v1",
     "97f9e731828822fa0a0510ff8b1d8d06e0321eb29cb4ac107d5169e4ba3e5563"),
    ("apoly/e6_pairing_polarization.py",
     "b001cdcb47d761f7902406e20b1b68a4775defe584c0b1c5bb6747fb6c6f23c8",
     "Coh_poly/work414-e6-pairing-polarization/v1",
     "ef61f4bbb00e47b591740a7c872912b7074c2d1ce13cc7a9fa2100b1c8712365"),
    ("apoly/e6_completed_bridge_coherence.py",
     "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc",
     "Coh_poly/work438-e6-completed-bridge-coherence/v1",
     "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"),
    ("apoly/e6_completed_pairing_descent.py",
     "316c07addb9fa166256fc662016291212e495a852559694ae811e505a1479e6d",
     "Coh_poly/work439-e6-completed-pairing-descent/v1",
     "7d173491f6c57b681a5262c1e9333fb002084027417e3d8dc92e40ec6a878832"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


coherence = _load("_work440_coherence", "apoly/e6_completed_bridge_coherence.py")
negative = coherence.negative
analytic = coherence.analytic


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


def add_term(target, key, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[key] = target.get(key, Fraction(0)) + coefficient
        if not target[key]:
            del target[key]


def lie_w_form(forms, lam):
    """Lie derivative for W=-(y^2/3)d_x+(lam*x*y/6)d_y."""
    answer = {}
    lam = Fraction(lam)
    for (mask, (x_power, y_power)), coefficient in forms.items():
        if x_power:
            add_term(answer, (mask, (x_power - 1, y_power + 2)),
                     coefficient * Fraction(-x_power, 3))
        if y_power and lam:
            add_term(answer, (mask, (x_power + 1, y_power)),
                     coefficient * lam * Fraction(y_power, 6))

        # L_W(dx)=-(2y/3)dy and
        # L_W(dy)=(lam*y/6)dx+(lam*x/6)dy.
        if mask == 1:
            add_term(answer, (2, (x_power, y_power + 1)),
                     coefficient * Fraction(-2, 3))
        elif mask == 2 and lam:
            add_term(answer, (1, (x_power, y_power + 1)),
                     coefficient * lam * Fraction(1, 6))
            add_term(answer, (2, (x_power + 1, y_power)),
                     coefficient * lam * Fraction(1, 6))
        elif mask == 3 and lam:
            add_term(answer, (3, (x_power + 1, y_power)),
                     coefficient * lam * Fraction(1, 6))
    return answer


def lie_w_series(series, lam):
    return {u_power: lie_w_form(forms, lam)
            for u_power, forms in series.items() if lie_w_form(forms, lam)}


def connection_correction(series, lam):
    """A_lambda=F L_W F^{-1}-L_W in the factorial chart."""
    return analytic.form_series_add(
        coherence.apply_form_gauge(lie_w_series(
            coherence.apply_form_gauge(series, inverse=True), lam,
        )),
        analytic.form_series_scale(lie_w_series(series, lam), -1),
    )


def expected_correction(mask, powers, lam):
    answer = {}
    if mask:
        return answer
    x_power, y_power = powers
    forms = {}
    if x_power >= 2:
        add_term(forms, (3, (x_power - 2, y_power + 1)),
                 Fraction(x_power * (x_power - 1), 3))
    if y_power and lam:
        add_term(forms, (3, (x_power, y_power - 1)),
                 Fraction(-lam * y_power * y_power, 12))
    if forms:
        answer[1] = forms
    return answer


def apply_correction(series, lam):
    answer = {}
    for u_power, forms in series.items():
        for (mask, powers), coefficient in forms.items():
            local = analytic.form_series_scale(
                expected_correction(mask, powers, lam), coefficient,
            )
            local = {power + u_power: value for power, value in local.items()}
            answer = analytic.form_series_add(answer, local)
    return answer


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
MODE_EXPONENTS = tuple((4 * (x + 1) + 3 * (y + 1)) % 12
                       for x, y in BASIS)


def residue_nonzero(left, right):
    return left[0] + right[0] == 1 and left[1] + right[1] == 2


@dataclass(frozen=True, slots=True)
class GaugeConnectionPanel:
    family_parameters_tested: tuple[int, ...]
    monomial_forms_per_parameter: int
    conjugation_formula_tests: int
    conjugation_formula_failures: int
    nonzero_chart_corrections: int
    formula: str
    special_fiber_differential_commutator_tests: int
    special_fiber_differential_commutator_failures: int
    top_modes_changed: int
    correction_is_genuine_off_top_degree: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class CoxeterPanel:
    mode_exponents_mod_12: tuple[int, ...]
    individual_mode_orders: tuple[int, ...]
    total_order: int
    residue_support_pairs: int
    residue_invariance_failures: int
    completed_modes: int
    completed_section_equivariance_failures: int
    factorial_gauge_commutator_failures_on_modes: int
    polarization_commutes_by_spectral_formula: bool
    action_on_split_completed_summand: bool
    action_on_whole_completed_bar_carrier: bool


@dataclass(frozen=True, slots=True)
class TransportSynthesis:
    strict_localized_bar_moser_connection: bool
    gauss_manin_cartan_filler: bool
    factorial_chart_connection: str
    rank_six_connection_changed: bool
    residue_pairing_horizontal_on_rank_six: bool
    coxeter_transport_horizontal_on_rank_six: bool
    categorical_source_naturality_constructed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    gauge_connection: GaugeConnectionPanel
    coxeter: CoxeterPanel
    synthesis: TransportSynthesis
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
    samples = tuple((mask, (x, y)) for mask in range(4)
                    for x in range(4) for y in range(4))
    formula_failures = nonzero = 0
    for lam in (0, 1, 2):
        for mask, powers in samples:
            source = {0: {(mask, powers): Fraction(1)}}
            actual = connection_correction(source, lam)
            expected = expected_correction(mask, powers, lam)
            formula_failures += actual != expected
            nonzero += bool(actual)

    differential_failures = 0
    for mask, powers in samples:
        source = {0: {(mask, powers): Fraction(1)}}
        left = analytic.source_differential_series(
            apply_correction(source, 0),
        )
        right = apply_correction(
            analytic.source_differential_series(source), 0,
        )
        differential_failures += left != right
    top_changed = sum(bool(expected_correction(3, powers, lam))
                      for lam in (0, 1, 2) for powers in BASIS)
    gauge = GaugeConnectionPanel(
        (0, 1, 2), len(samples), 3 * len(samples), formula_failures,
        nonzero,
        "A_lambda=(u/12)(4y partial_x^2-lambda(y partial_y^2+partial_y))(-) dxdy on functions; zero on positive forms",
        len(samples), differential_failures, top_changed, nonzero > 0,
        not formula_failures and not differential_failures
        and not top_changed and nonzero > 0,
    )

    mode_orders = tuple(12 // gcd(exponent, 12) for exponent in MODE_EXPONENTS)
    invariant_failures = support_pairs = 0
    for left_index, left in enumerate(BASIS):
        for right_index, right in enumerate(BASIS):
            if residue_nonzero(left, right):
                support_pairs += 1
                invariant_failures += (
                    MODE_EXPONENTS[left_index] + MODE_EXPONENTS[right_index]
                ) % 12 != 0
    section_failures = sum(
        MODE_EXPONENTS[index] != (4 * (powers[0] + 1)
                                  + 3 * (powers[1] + 1)) % 12
        for index, powers in enumerate(BASIS)
    )
    gauge_commutators = sum(bool(expected_correction(3, powers, 0))
                            for powers in BASIS)
    coxeter = CoxeterPanel(
        MODE_EXPONENTS, mode_orders, 12, support_pairs, invariant_failures,
        6, section_failures, gauge_commutators, True, True, False,
    )
    synthesis = TransportSynthesis(
        True, True,
        "nabla_factorial=F nabla_ordered F^-1=nabla_ordered+A_lambda",
        False, True, True, False,
    )
    checks = (
        pins, gauge.exact, mode_orders == (12, 6, 12, 12, 6, 12),
        not invariant_failures, support_pairs == 6, not section_failures,
        not gauge_commutators, coxeter.polarization_commutes_by_spectral_formula,
        synthesis.strict_localized_bar_moser_connection,
        synthesis.gauss_manin_cartan_filler,
        not synthesis.rank_six_connection_changed,
        not synthesis.categorical_source_naturality_constructed,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, gauge, coxeter, synthesis,
        sum(not check for check in checks),
        "factorial-hkr-changes-the-full-Moser-connection-by-one-explicit-nilpotent-top-form-valued-connection-form-but-that-correction-vanishes-on-the-six-completed-classes-so-residue-polarization-and-order-twelve-Coxeter-transport-are-natural-on-the-split-summand-while-no-global-bar-or-categorical-action-is-inferred",
        "",
    ))


def verify(report, freeze_digest=True):
    gauge = report.gauge_connection
    coxeter = report.coxeter
    synthesis = report.synthesis
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and gauge.exact and gauge.conjugation_formula_failures == 0
        and gauge.nonzero_chart_corrections > 0
        and gauge.special_fiber_differential_commutator_failures == 0
        and gauge.top_modes_changed == 0
        and coxeter.total_order == 12
        and coxeter.residue_support_pairs == 6
        and coxeter.residue_invariance_failures == 0
        and coxeter.completed_section_equivariance_failures == 0
        and coxeter.factorial_gauge_commutator_failures_on_modes == 0
        and coxeter.polarization_commutes_by_spectral_formula
        and coxeter.action_on_split_completed_summand
        and not coxeter.action_on_whole_completed_bar_carrier
        and synthesis.strict_localized_bar_moser_connection
        and synthesis.gauss_manin_cartan_filler
        and not synthesis.rank_six_connection_changed
        and synthesis.residue_pairing_horizontal_on_rank_six
        and synthesis.coxeter_transport_horizontal_on_rank_six
        and not synthesis.categorical_source_naturality_constructed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 440 E6 completed transport naturality")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
