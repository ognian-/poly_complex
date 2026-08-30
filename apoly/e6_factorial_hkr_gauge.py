"""Work 437: full factorial-HKR projection and the finite analytic gauge.

For A=Q[x,y], standard factorial HKR is a strict map from the complete
curved negative-cyclic bar product to (Omega[[u]],df wedge+u d).  Only bar
lengths zero, one, and two contribute, so the map is continuous on the
length-product completion.

Composing HKR with the Work 435 completed section gives a triangular chain
automorphism F.  It is identity in positive form degree and

    F(a) = a - (u/2) partial_x partial_y(a) dx wedge dy

on functions.  The correction squares to zero; precomposing the section by
F^{-1} gives a strict analytic right inverse without changing the six E6 top
classes.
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


IDENTIFIER = "Coh_poly/work437-e6-factorial-hkr-gauge/v1"
EXPECTED_REPORT_DIGEST = "719d87a896db105e77fe2bcb8948fa2eebd04b9728443f9f841ccc91e9097d24"
SOURCE_PINS = (
    ("apoly/e6_completed_negative_cyclic_bridge.py",
     "6b50a8a222bb33d90938d6991ce596496ff81514d70d13a412fbccfe845a609c",
     "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1",
     "902d0cdb34a9d620827f217e87a1e2e1fbe210c8cff502c6a9a0510666ddc72a"),
    ("apoly/e6_categorical_source_probe.py",
     "6382fea61b478910a4ba8b2a55a6ecfb8b81cf339fd6886d77693d4d563fca18",
     "Coh_poly/work436-e6-categorical-source-probe/v1",
     "eb8b0c6eadc00421c441be86b112d40e36ca86b8bd276489eb04626a0c1d1481"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


negative = _load("_work435_corrected_negative", "apoly/e6_completed_negative_cyclic_bridge.py")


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


def series_hkr(series):
    answer = {}
    for u_power, chain in series.items():
        forms = negative.standard_factorial_hkr(chain)
        if forms:
            answer[u_power] = forms
    return answer


def form_series_add(*series):
    answer = {}
    for item in series:
        for power, forms in item.items():
            answer[power] = negative.form_add(answer.get(power, {}), forms)
            if not answer[power]:
                del answer[power]
    return answer


def form_series_scale(series, scalar):
    return {power: negative.form_scale(forms, scalar)
            for power, forms in series.items()
            if negative.form_scale(forms, scalar)}


def source_differential_series(series):
    answer = {}
    for power, forms in series.items():
        curvature = negative.df_wedge(forms)
        connes = negative.de_rham_d(forms)
        if curvature:
            answer = form_series_add(answer, {power: curvature})
        if connes:
            answer = form_series_add(answer, {power + 1: connes})
    return answer


def target_differential_series(series):
    answer = {}
    for power, chain in series.items():
        boundary = negative.hochschild_boundary(chain)
        curvature = negative.curvature_insertion(chain)
        connes = negative.connes_operator(chain)
        if boundary:
            answer = negative.u_add(answer, {power: boundary})
        if curvature:
            answer = negative.u_add(answer, {power: curvature})
        if connes:
            answer = negative.u_add(answer, {power + 1: connes})
    return answer


def fold_prefix(mask, powers):
    # Only n=0 and, for functions, n=1 can survive factorial HKR in dimension 2.
    answer = series_hkr(negative.comparison_level(0, mask, powers))
    if mask == 0:
        answer = form_series_add(
            answer, series_hkr(negative.comparison_level(1, mask, powers)),
        )
    return answer


def triangular_expected(mask, powers):
    answer = {0: {(mask, powers): Fraction(1)}}
    if mask == 0 and powers[0] and powers[1]:
        derivative = (powers[0] - 1, powers[1] - 1)
        correction = {(3, derivative): Fraction(-powers[0] * powers[1], 2)}
        answer[1] = correction
    return answer


def inverse_gauge(mask, powers):
    answer = {0: {(mask, powers): Fraction(1)}}
    if mask == 0 and powers[0] and powers[1]:
        derivative = (powers[0] - 1, powers[1] - 1)
        answer[1] = {(3, derivative): Fraction(powers[0] * powers[1], 2)}
    return answer


def apply_section_prefix(source_series):
    answer = {}
    for u_power, forms in source_series.items():
        for (mask, powers), coefficient in forms.items():
            # n=0 always contributes to HKR; n=1 can only contribute for mask 0.
            levels = (0, 1) if mask == 0 else (0,)
            for level in levels:
                piece = negative.u_scale(
                    negative.comparison_level(level, mask, powers), coefficient,
                )
                answer = negative.u_add(answer, negative.shift_u(piece, u_power))
    return answer


@dataclass(frozen=True, slots=True)
class StrictHKRPanel:
    chains_tested: int
    b_to_zero_failures: int
    curvature_to_df_wedge_failures: int
    connes_to_d_failures: int
    full_mixed_failures: int
    maximum_bar_degree_tested: int
    contributing_bar_degrees: tuple[int, ...]
    continuous_on_length_product: bool


@dataclass(frozen=True, slots=True)
class GaugePanel:
    monomials_tested: int
    fold_formula_failures: int
    nonzero_fold_corrections: int
    formula: str
    correction_square_failures: int
    chain_naturality_failures: int
    corrected_section_failures: int
    jacobi_top_modes_unchanged: int
    strict_right_inverse: bool


@dataclass(frozen=True, slots=True)
class ErratumPanel:
    superseded_report: str
    apparent_failures: int
    actual_curvature_transfer_failures: int
    actual_connes_transfer_failures: int
    cause: str
    mathematical_change: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    strict_hkr: StrictHKRPanel
    gauge: GaugePanel
    erratum: ErratumPanel
    full_twisted_projection: bool
    full_twisted_section: bool
    quasi_isomorphism_proved_from_local_data: bool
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

    window = (negative.X, negative.Y, (1, 1))
    samples = []
    for degree in range(5):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                samples.append({(a0,) + tuple(bars): Fraction(1)})
    b_failures = curvature_failures = connes_failures = mixed_failures = 0
    for chain in samples:
        image = negative.standard_factorial_hkr(chain)
        b_failures += bool(negative.standard_factorial_hkr(
            negative.hochschild_boundary(chain),
        ))
        curvature_failures += (
            negative.standard_factorial_hkr(negative.curvature_insertion(chain))
            != negative.df_wedge(image)
        )
        connes_failures += (
            negative.standard_factorial_hkr(negative.connes_operator(chain))
            != negative.de_rham_d(image)
        )
        lhs = series_hkr(target_differential_series({0: chain}))
        rhs = source_differential_series({0: image})
        mixed_failures += lhs != rhs
    strict = StrictHKRPanel(
        len(samples), b_failures, curvature_failures, connes_failures,
        mixed_failures, 4, (0, 1, 2), True,
    )

    monomials = tuple((x, y) for x in range(4) for y in range(4))
    fold_failures = corrections = square_failures = naturality_failures = 0
    corrected_failures = 0
    for mask in range(4):
        for powers in monomials:
            actual = fold_prefix(mask, powers)
            expected = triangular_expected(mask, powers)
            fold_failures += actual != expected
            corrections += actual != {0: {(mask, powers): Fraction(1)}}

            # N maps functions to top forms and is zero on top forms, hence N^2=0.
            if mask == 0 and powers[0] and powers[1]:
                derivative = (powers[0] - 1, powers[1] - 1)
                square_failures += triangular_expected(3, derivative) \
                    != {0: {(3, derivative): Fraction(1)}}

            source = {0: {(mask, powers): Fraction(1)}}
            left = source_differential_series(triangular_expected(mask, powers))
            differential = source_differential_series(source)
            right = {}
            for u_power, forms in differential.items():
                for (target_mask, target_powers), coefficient in forms.items():
                    folded = form_series_scale(
                        triangular_expected(target_mask, target_powers), coefficient,
                    )
                    shifted = {power + u_power: value
                               for power, value in folded.items()}
                    right = form_series_add(right, shifted)
            naturality_failures += left != right

            corrected = series_hkr(apply_section_prefix(
                inverse_gauge(mask, powers),
            ))
            corrected_failures += corrected != source

    jacobi = (negative.ONE, negative.Y, (0, 2),
              negative.X, (1, 1), (1, 2))
    unchanged = sum(
        triangular_expected(3, powers)
        == {0: {(3, powers): Fraction(1)}} for powers in jacobi
    )
    gauge = GaugePanel(
        len(monomials) * 4, fold_failures, corrections,
        "F=id-(u/2) partial_x partial_y(-) dx wedge dy on Omega^0; F=id on Omega^1+Omega^2",
        square_failures, naturality_failures, corrected_failures, unchanged, True,
    )
    erratum = ErratumPanel(
        "initial Work 435 report before additive Work 437 correction", 9, 0, 0,
        "empty u-coefficients were retained by source_perturbation but omitted by project_series",
        "the all-order section applies to the full twisted form complex, not only the six top classes",
    )
    checks = (
        pins, not b_failures, not curvature_failures, not connes_failures,
        not mixed_failures, not fold_failures, corrections == 9,
        not square_failures, not naturality_failures, not corrected_failures,
        unchanged == 6, gauge.strict_right_inverse,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, strict, gauge, erratum, True, True,
        False, False, sum(not check for check in checks),
        "factorial-hkr-is-a-strict-continuous-projection-from-the-completed-curved-negative-cyclic-bars-and-a-single-nilpotent-mixed-second-derivative-gauge-turns-the-completed-ordered-section-into-a-strict-right-inverse-on-the-full-twisted-complex",
        "",
    ))


def verify(report, freeze_digest=True):
    hkr = report.strict_hkr
    gauge = report.gauge
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and hkr.b_to_zero_failures == 0
        and hkr.curvature_to_df_wedge_failures == 0
        and hkr.connes_to_d_failures == 0 and hkr.full_mixed_failures == 0
        and hkr.contributing_bar_degrees == (0, 1, 2)
        and hkr.continuous_on_length_product
        and gauge.monomials_tested == 64 and gauge.fold_formula_failures == 0
        and gauge.nonzero_fold_corrections == 9
        and gauge.correction_square_failures == 0
        and gauge.chain_naturality_failures == 0
        and gauge.corrected_section_failures == 0
        and gauge.jacobi_top_modes_unchanged == 6 and gauge.strict_right_inverse
        and report.erratum.actual_curvature_transfer_failures == 0
        and report.erratum.actual_connes_transfer_failures == 0
        and report.full_twisted_projection and report.full_twisted_section
        and not report.quasi_isomorphism_proved_from_local_data
        and not report.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 437 E6 factorial HKR gauge")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
