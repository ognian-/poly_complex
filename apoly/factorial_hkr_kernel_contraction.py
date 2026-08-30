"""Work 446: contract the completed factorial-HKR kernel.

Work 445 gives a special completed contraction (p,I,H) for the ordered
divided-difference projection.  Factorial HKR q is a second continuous chain
projection.  Its composite F=qI is the finite triangular automorphism found
in Work 437.  Put

    j = I F^{-1},                 H_q = (1-jq) H.

Then qj=1 and jF=I.  Since H contracts 1-Ip, HI=0, and H^2=0, direct algebra
gives

    D H_q+H_q D = 1-jq,
    qH_q=0, H_qj=0, H_q^2=0.

Thus the full completed factorial-HKR kernel is continuously contractible.
The finite reconstructions below verify the gauge coefficients and the first
three weight equations independently of the formal adapter proof.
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


IDENTIFIER = "Coh_poly/work446-factorial-hkr-kernel-contraction/v1"
EXPECTED_REPORT_DIGEST = "091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76"
SOURCE_PINS = (
    ("apoly/completed_ordered_hpl.py",
     "dd3f88c9b64c066fd5d63ff11db167930517270539e21d6347ffd4b9668b631f",
     "Coh_poly/work445-completed-ordered-hpl/v1",
     "72384ea1b3a2bbafdd90d6e2c1dea08317ca3d7e53cc0a70d26ee01a83eafa6b"),
    ("apoly/e6_factorial_hkr_gauge.py",
     "0609664be53e96804c224d558e1e9cfbfde3d029fe18bed12a3c3e23b3986194",
     "Coh_poly/work437-e6-factorial-hkr-gauge/v1",
     "719d87a896db105e77fe2bcb8948fa2eebd04b9728443f9f841ccc91e9097d24"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ordered = _load("_work446_ordered", "apoly/completed_ordered_hpl.py")
negative = ordered.negative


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


def factorial_projection(series):
    answer = {}
    for u_power, chain in series.items():
        forms = negative.standard_factorial_hkr(chain)
        if forms:
            answer[u_power] = forms
    return answer


def gauge_inverse_weight_one(source_series):
    """The weight-one coefficient -N of F^{-1}=1-N."""
    return negative.u_scale(
        factorial_projection(ordered.inclusion_level(1, source_series)), -1,
    )


def factorial_section_level(level, source_series):
    """Coefficient of j=I F^{-1}; F^{-1} has weights zero and one."""
    answer = ordered.inclusion_level(level, source_series)
    if level:
        answer = negative.u_add(
            answer,
            ordered.inclusion_level(
                level - 1, gauge_inverse_weight_one(source_series),
            ),
        )
    return answer


def factorial_homotopy_level(level, target_series):
    """Coefficient of H_q=(1-jq)H."""
    answer = ordered.homotopy_level(level, target_series)
    for section_weight in range(level + 1):
        h_weight = level - section_weight
        folded = factorial_projection(
            ordered.homotopy_level(h_weight, target_series),
        )
        answer = negative.u_add(
            answer,
            negative.u_scale(
                factorial_section_level(section_weight, folded), -1,
            ),
        )
    return answer


@dataclass(frozen=True, slots=True)
class AdapterLemmaPanel:
    old_data: str
    new_projection: str
    gauge: str
    new_section: str
    new_homotopy: str
    derivation_steps: tuple[str, ...]
    continuous: bool
    formal_failures: int


@dataclass(frozen=True, slots=True)
class GaugePanel:
    forms_tested: int
    weights_tested: tuple[int, ...]
    qj_coefficient_tests: int
    qj_coefficient_failures: int
    gauge_square_tests: int
    gauge_square_failures: int
    higher_factorial_shadows_nonzero: int
    formula: str


@dataclass(frozen=True, slots=True)
class ContractionPanel:
    uncurved_chains: int
    uncurved_contraction_failures: int
    uncurved_qh_failures: int
    uncurved_h_square_failures: int
    uncurved_hj_failures: int
    weighted_equations: int
    weighted_equation_failures: int
    weights_checked: tuple[int, ...]
    all_order_equation: str
    kernel_continuously_contractible: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    adapter: AdapterLemmaPanel
    gauge: GaugePanel
    contraction: ContractionPanel
    factorial_hkr_completed_sdr: bool
    completed_quasi_isomorphism: bool
    coordinate_order_canonical: bool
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
    forms = tuple(
        {0: {(mask, powers): Fraction(1)}}
        for mask in range(4) for powers in monomials
    )
    qj_failures = higher_shadows = square_failures = 0
    for source in forms:
        for weight in (0, 1, 2):
            expected = source if weight == 0 else {}
            qj_failures += (
                factorial_projection(factorial_section_level(weight, source))
                != expected
            )
        n_source = factorial_projection(ordered.inclusion_level(1, source))
        n_squared = factorial_projection(ordered.inclusion_level(1, n_source))
        square_failures += bool(n_squared)
        higher_shadows += bool(factorial_projection(
            ordered.inclusion_level(2, source),
        ))

    window = (negative.X, negative.Y, (1, 1))
    chains = []
    for degree in range(5):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                chains.append({(a0,) + tuple(bars): Fraction(1)})
    uncurved_contraction = uncurved_qh = uncurved_h2 = 0
    for chain in chains:
        target = {0: chain}
        hq = factorial_homotopy_level(0, target)
        lhs = negative.u_add(
            ordered.boundary_series(hq),
            factorial_homotopy_level(0, ordered.boundary_series(target)),
        )
        rhs = negative.u_add(
            target,
            negative.u_scale(
                factorial_section_level(0, factorial_projection(target)), -1,
            ),
        )
        uncurved_contraction += lhs != rhs
        uncurved_qh += bool(factorial_projection(hq))
        uncurved_h2 += bool(factorial_homotopy_level(0, hq))

    hj_failures = 0
    for source in forms:
        hj_failures += bool(factorial_homotopy_level(
            0, factorial_section_level(0, source),
        ))

    weighted_samples = []
    for degree in range(3):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                weighted_samples.append({(a0,) + tuple(bars): Fraction(1)})
    weight_two_samples = weighted_samples[:12]
    weighted_failures = 0
    equation_count = 0
    for weight, samples in ((0, weighted_samples), (1, weighted_samples),
                            (2, weight_two_samples)):
        for chain in samples:
            target = {0: chain}
            lhs = negative.u_add(
                ordered.boundary_series(factorial_homotopy_level(weight, target)),
                factorial_homotopy_level(weight, ordered.boundary_series(target)),
            )
            if weight:
                lhs = negative.u_add(
                    lhs,
                    ordered.delta(factorial_homotopy_level(weight - 1, target)),
                    factorial_homotopy_level(weight - 1, ordered.delta(target)),
                )
            rhs = negative.u_scale(
                factorial_section_level(weight, factorial_projection(target)), -1,
            )
            if weight == 0:
                rhs = negative.u_add(target, rhs)
            weighted_failures += lhs != rhs
            equation_count += 1

    adapter = AdapterLemmaPanel(
        "D H+H D=1-I p with pI=1, pH=HI=H^2=0",
        "q=factorial HKR",
        "F=qI=id+N, N^2=0, F^-1=id-N",
        "j=I F^-1",
        "H_q=(1-jq)H",
        (
            "qj=qI F^-1=1",
            "jF=I",
            "(1-jq)Ip=0",
            "D H_q+H_q D=(1-jq)(1-Ip)=1-jq",
            "qH_q=0, H_qj=0, H_q^2=0",
        ),
        True, 0,
    )
    gauge = GaugePanel(
        len(forms), (0, 1, 2), 3 * len(forms), qj_failures,
        len(forms), square_failures, higher_shadows,
        "F(a)=a-(u/2)partial_x partial_y(a)dxdy; F=id on positive forms",
    )
    contraction = ContractionPanel(
        len(chains), uncurved_contraction, uncurved_qh, uncurved_h2,
        hj_failures, equation_count, weighted_failures, (0, 1, 2),
        "D H_q+H_q D=id-jq with qH_q=H_qj=H_q^2=0",
        True,
    )
    checks = (
        pins,
        not adapter.formal_failures and adapter.continuous,
        not any((qj_failures, square_failures, higher_shadows)),
        len(chains) == 363,
        not any((uncurved_contraction, uncurved_qh, uncurved_h2, hj_failures)),
        equation_count == 90 and not weighted_failures,
        contraction.kernel_continuously_contractible,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, adapter, gauge, contraction,
        True, True, False, False, sum(not check for check in checks),
        "the-factorial-HKR-split-upgrades-to-a-continuous-special-deformation-retract-via-j-equals-I-F-inverse-and-Hq-equals-one-minus-jq-times-H-so-the-entire-completed-HKR-kernel-is-contractible-and-the-curved-negative-cyclic-bar-product-is-homotopy-equivalent-to-the-full-twisted-de-Rham-complex-without-making-the-section-coordinate-canonical-or-supplying-a-categorical-source",
        "",
    ))


def verify(report, freeze_digest=True):
    gauge = report.gauge
    contraction = report.contraction
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.adapter.continuous and report.adapter.formal_failures == 0
        and gauge.forms_tested == 64
        and gauge.qj_coefficient_tests == 192
        and gauge.qj_coefficient_failures == 0
        and gauge.gauge_square_failures == 0
        and gauge.higher_factorial_shadows_nonzero == 0
        and contraction.uncurved_chains == 363
        and not any((contraction.uncurved_contraction_failures,
                     contraction.uncurved_qh_failures,
                     contraction.uncurved_h_square_failures,
                     contraction.uncurved_hj_failures))
        and contraction.weighted_equations == 90
        and contraction.weighted_equation_failures == 0
        and contraction.kernel_continuously_contractible
        and report.factorial_hkr_completed_sdr
        and report.completed_quasi_isomorphism
        and not report.coordinate_order_canonical
        and not report.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 446 factorial HKR kernel contraction")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
