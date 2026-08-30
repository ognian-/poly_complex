"""Work 447: an internal homotopy between coordinate-order sections.

Work 441 found that the corrected x-first and y-first sections differ by 26
bar terms at perturbation weight two on xy, although factorial HKR kills the
difference.  Work 446 now contracts that kernel.  If Delta=j_x-j_y, define

    S = H_q Delta.

Both sections are chain maps and qDelta=0, hence

    D S+S d = (D H_q+H_q D)Delta = (1-j_x q)Delta = Delta.

This file reconstructs the two oriented sections by weight and materializes
the first nonzero filler.  Literal representatives remain order-dependent;
their derived maps are homotopic.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work447-coordinate-order-homotopy/v1"
EXPECTED_REPORT_DIGEST = "9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792"
SOURCE_PINS = (
    ("apoly/factorial_hkr_kernel_contraction.py",
     "e66d4a08e93b11328663dda96cfea2188ad84f086d6388eeac34c974335deb9c",
     "Coh_poly/work446-factorial-hkr-kernel-contraction/v1",
     "091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76"),
    ("apoly/completed_bridge_falsifiers.py",
     "af9176134901f62ce2bb791181fea0f8c44e6353e14aad217dab1e99a1eff2b8",
     "Coh_poly/work441-completed-bridge-falsifiers/v1",
     "6ba8e8db743f7522d66b9f24935edc1b021f96a78d975dc316acafae1b132575"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


kernel = _load("_work447_kernel", "apoly/factorial_hkr_kernel_contraction.py")
falsifier = _load("_work447_falsifier", "apoly/completed_bridge_falsifiers.py")
negative = falsifier.negative
analytic = falsifier.analytic
ordered = kernel.ordered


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


def raw_section_level(orientation, level, source_series):
    answer = {}
    level_function = (falsifier.generic_level if orientation == "x"
                      else falsifier.reversed_level)
    for u_power, forms in source_series.items():
        for (mask, powers), coefficient in forms.items():
            piece = negative.u_scale(
                level_function(3, 4, level, mask, powers), coefficient,
            )
            answer = negative.u_add(
                answer, negative.shift_u(piece, u_power),
            )
    return answer


def gauge_inverse_weight_one(orientation, source_series):
    answer = {}
    for u_power, forms in source_series.items():
        for (mask, powers), coefficient in forms.items():
            full = (analytic.inverse_gauge(mask, powers) if orientation == "x"
                    else analytic.triangular_expected(mask, powers))
            identity = {0: {(mask, powers): Fraction(1)}}
            correction = analytic.form_series_add(
                full, analytic.form_series_scale(identity, -1),
            )
            correction = analytic.form_series_scale(correction, coefficient)
            correction = {power + u_power: value
                          for power, value in correction.items()}
            answer = analytic.form_series_add(answer, correction)
    return answer


def corrected_section_level(orientation, level, source_series):
    answer = raw_section_level(orientation, level, source_series)
    if level:
        answer = negative.u_add(
            answer,
            raw_section_level(
                orientation, level - 1,
                gauge_inverse_weight_one(orientation, source_series),
            ),
        )
    return answer


def difference_level(level, source_series):
    return negative.u_add(
        corrected_section_level("x", level, source_series),
        negative.u_scale(
            corrected_section_level("y", level, source_series), -1,
        ),
    )


def order_homotopy_level(level, source_series):
    answer = {}
    for homotopy_weight in range(level + 1):
        difference_weight = level - homotopy_weight
        answer = negative.u_add(
            answer,
            kernel.factorial_homotopy_level(
                homotopy_weight,
                difference_level(difference_weight, source_series),
            ),
        )
    return answer


def source_delta(source_series):
    return ordered.source_delta(source_series)


@dataclass(frozen=True, slots=True)
class GeneralLemmaPanel:
    hypotheses: tuple[str, ...]
    filler: str
    calculation: tuple[str, ...]
    continuous: bool
    literal_equality_claimed: bool
    derived_order_independence: bool


@dataclass(frozen=True, slots=True)
class WeightPanel:
    weight_zero_one_forms: int
    weight_two_forms: int
    equations_checked: int
    homotopy_equation_failures: int
    kernel_tests: int
    kernel_failures: int
    weights: tuple[int, ...]
    equation: str


@dataclass(frozen=True, slots=True)
class WitnessPanel:
    input_form: str
    first_nonzero_weight: int
    difference_terms: int
    difference_u_support: tuple[int, ...]
    factorial_hkr_terms: int
    filler_terms: int
    filler_u_support: tuple[int, ...]
    bare_boundary_equals_difference: bool
    full_homotopy_equation: bool
    source_correction_required: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    lemma: GeneralLemmaPanel
    weights: WeightPanel
    witness: WitnessPanel
    coordinate_order_homotopy_constructed: bool
    section_canonical_as_literal_chain_map: bool
    categorical_source_identified: bool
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

    monomials = tuple((x, y) for x in range(4) for y in range(4))
    broad_forms = tuple(
        {0: {(mask, powers): Fraction(1)}}
        for mask in range(4) for powers in monomials
    )
    deep_forms = tuple(
        {0: {(mask, powers): Fraction(1)}}
        for mask in range(4)
        for powers in ((0, 0), (1, 0), (0, 1), (1, 1))
    )
    equation_failures = kernel_failures = equation_count = kernel_count = 0
    for level, samples in ((0, broad_forms), (1, broad_forms), (2, deep_forms)):
        for source in samples:
            filler = order_homotopy_level(level, source)
            lhs = ordered.boundary_series(filler)
            if level:
                lhs = negative.u_add(
                    lhs,
                    ordered.delta(order_homotopy_level(level - 1, source)),
                    order_homotopy_level(level - 1, source_delta(source)),
                )
            difference = difference_level(level, source)
            equation_failures += lhs != difference
            kernel_failures += bool(kernel.factorial_projection(difference))
            equation_count += 1
            kernel_count += 1

    xy = {0: {(0, (1, 1)): Fraction(1)}}
    difference = difference_level(2, xy)
    filler = order_homotopy_level(2, xy)
    bare_boundary = ordered.boundary_series(filler)
    full_left = negative.u_add(
        bare_boundary,
        ordered.delta(order_homotopy_level(1, xy)),
        order_homotopy_level(1, source_delta(xy)),
    )
    difference_terms = sum(len(chain) for chain in difference.values())
    filler_terms = sum(len(chain) for chain in filler.values())
    hkr_terms = sum(len(forms) for forms
                    in kernel.factorial_projection(difference).values())

    lemma = GeneralLemmaPanel(
        ("q j_x=q j_y=id", "D j_x=j_x d and D j_y=j_y d",
         "D H_q+H_q D=id-j_x q"),
        "S=H_q(j_x-j_y)",
        ("q(j_x-j_y)=0", "D(j_x-j_y)=(j_x-j_y)d",
         "D S+S d=(id-j_x q)(j_x-j_y)=j_x-j_y"),
        True, False, True,
    )
    weights = WeightPanel(
        len(broad_forms), len(deep_forms), equation_count,
        equation_failures, kernel_count, kernel_failures, (0, 1, 2),
        "bS_n+delta S_(n-1)+S_(n-1)(df wedge+u d)=Delta_n",
    )
    witness = WitnessPanel(
        "xy", 2, difference_terms, tuple(sorted(difference)), hkr_terms,
        filler_terms, tuple(sorted(filler)), bare_boundary == difference,
        full_left == difference, bare_boundary != difference,
    )
    checks = (
        pins,
        lemma.derived_order_independence and lemma.continuous,
        equation_count == 144 and not equation_failures,
        kernel_count == 144 and not kernel_failures,
        difference_terms == 26 and hkr_terms == 0,
        filler_terms == 8,
        not witness.bare_boundary_equals_difference,
        witness.full_homotopy_equation,
        witness.source_correction_required,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, lemma, weights, witness,
        True, False, False, sum(not check for check in checks),
        "the-x-first-and-y-first-corrected-factorial-sections-are-not-literally-equal-but-are-continuously-chain-homotopic-via-Hq-times-their-kernel-valued-difference-the-old-26-term-weight-two-witness-receives-an-eight-term-filler-whose-equation-essentially-includes-the-source-differential",
        "",
    ))


def verify(report, freeze_digest=True):
    weights = report.weights
    witness = report.witness
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.lemma.continuous
        and not report.lemma.literal_equality_claimed
        and report.lemma.derived_order_independence
        and weights.equations_checked == 144
        and weights.homotopy_equation_failures == 0
        and weights.kernel_tests == 144 and weights.kernel_failures == 0
        and witness.first_nonzero_weight == 2
        and witness.difference_terms == 26
        and witness.factorial_hkr_terms == 0
        and witness.filler_terms == 8
        and not witness.bare_boundary_equals_difference
        and witness.full_homotopy_equation
        and witness.source_correction_required
        and report.coordinate_order_homotopy_constructed
        and not report.section_canonical_as_literal_chain_map
        and not report.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 447 coordinate order homotopy")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
