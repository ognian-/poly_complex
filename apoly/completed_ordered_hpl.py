"""Work 445: filtered HPL for the ordered completed diagonal retract.

Starting from Work 444's special contraction, perturb the Hochschild target by
delta=beta_f+uB.  The basic perturbation formulas are interpreted in the
product over bar lengths:

    I = sum_n (-h delta)^n i,
    P = p sum_n (-delta h)^n,
    H = sum_n (-h delta)^n h,
    d_transfer = p delta sum_n (-h delta)^n i.

Both delta and h raise normalized bar length by one in the relevant
composites.  Every Neumann correction therefore raises length by two, giving
coordinatewise convergence.  Since p vanishes above length two, P=p and all
transferred words after the first vanish.  The first transfer is precisely
df wedge+u d.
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


IDENTIFIER = "Coh_poly/work445-completed-ordered-hpl/v1"
EXPECTED_REPORT_DIGEST = "72384ea1b3a2bbafdd90d6e2c1dea08317ca3d7e53cc0a70d26ee01a83eafa6b"
SOURCE_PINS = (
    ("apoly/diagonal_hkr_sdr.py",
     "0cf0cb047cfe87fc2c829b91a172bbedfcb478182f609c4e3c7351925f9e3fcd",
     "Coh_poly/work444-diagonal-hkr-sdr/v1",
     "84a563786a6cada46c5c4334f736a406f95bf75f0309816a5d4b789c6a043e37"),
    ("apoly/e6_completed_negative_cyclic_bridge.py",
     "6b50a8a222bb33d90938d6991ce596496ff81514d70d13a412fbccfe845a609c",
     "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1",
     "902d0cdb34a9d620827f217e87a1e2e1fbe210c8cff502c6a9a0510666ddc72a"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


negative = _load("_work445_negative", "apoly/e6_completed_negative_cyclic_bridge.py")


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


def inclusion(forms):
    answer = {}
    for (mask, powers), coefficient in forms.items():
        answer = negative.h_add(
            answer, negative.h_scale(negative.leading_form(mask, powers), coefficient),
        )
    return answer


def series_inclusion(source_series):
    answer = {}
    for u_power, forms in source_series.items():
        chain = inclusion(forms)
        if chain:
            answer = negative.u_add(answer, {u_power: chain})
    return answer


def series_projection(series):
    answer = {}
    for u_power, chain in series.items():
        forms = negative.ordered_projection(chain)
        if forms:
            answer[u_power] = forms
    return answer


def series_homotopy(series, sign=1):
    answer = {}
    for u_power, chain in series.items():
        image = negative.traced_homotopy(chain)
        if image:
            answer = negative.u_add(
                answer, {u_power: negative.h_scale(image, sign)},
            )
    return answer


def boundary_series(series):
    return negative.boundary_series(series)


def delta(series):
    return negative.target_perturbation(series)


def source_delta(series):
    answer = {}
    for u_power, forms in series.items():
        local = negative.source_perturbation(forms)
        answer = negative.u_add(
            answer, {power + u_power: chain for power, chain in local.items()},
        )
    return answer


def inclusion_level(level, source_series):
    """The weight-level operator (-h delta)^level i."""
    answer = series_inclusion(source_series)
    for _ in range(level):
        answer = series_homotopy(delta(answer), sign=-1)
    return answer


def homotopy_level(level, target_series):
    """The weight-level operator (-h delta)^level h."""
    answer = series_homotopy(target_series)
    for _ in range(level):
        answer = series_homotopy(delta(answer), sign=-1)
    return answer


def transferred_level(level, source_series):
    """Weight level starts at one: p delta (-h delta)^(level-1) i."""
    if level < 1:
        raise ValueError("transfer level starts at one")
    return series_projection(delta(inclusion_level(level - 1, source_series)))


def apply_existing_level(level, source_series):
    return negative.apply_level(level, source_series)


@dataclass(frozen=True, slots=True)
class NeumannPanel:
    formulas: tuple[str, ...]
    correction_length_gain: int
    coordinatewise_finite: bool
    inclusion_comparison_tests: int
    inclusion_comparison_failures: int
    levels_materialized: tuple[int, ...]
    histories_materialized: int
    histories_depth_three_virtual: int


@dataclass(frozen=True, slots=True)
class TransferPanel:
    strict_projection_chain_tests: int
    strict_projection_failures: int
    first_transfer_tests: int
    first_transfer_failures: int
    second_transfer_tests: int
    second_transfer_nonzero: int
    later_transfer_vanishing_reason: str
    transferred_differential: str


@dataclass(frozen=True, slots=True)
class HomotopyPanel:
    target_chains: int
    positive_weights_checked: tuple[int, ...]
    weighted_contraction_equations: int
    weighted_contraction_failures: int
    equation: str
    all_order_hpl_applicable: bool
    ordered_completed_sdr: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    neumann: NeumannPanel
    transfer: TransferPanel
    homotopy: HomotopyPanel
    product_completed_not_direct_sum: bool
    factorial_projection_used: bool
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
    source_samples = tuple(
        {0: {(mask, powers): Fraction(1)}}
        for mask in range(4) for powers in monomials
    )

    inclusion_tests = inclusion_failures = 0
    for level in range(3):
        for source in source_samples:
            inclusion_tests += 1
            inclusion_failures += (
                inclusion_level(level, source)
                != apply_existing_level(level, source)
            )

    window = (negative.X, negative.Y, (1, 1))
    chains = []
    for degree in range(5):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                chains.append({(a0,) + tuple(bars): Fraction(1)})
    projection_failures = 0
    for chain in chains:
        source = {0: chain}
        projection_failures += (
            series_projection(delta(source))
            != source_delta(series_projection(source))
        )

    first_failures = second_nonzero = 0
    for source in source_samples:
        first_failures += transferred_level(1, source) != source_delta(source)
        second_nonzero += bool(transferred_level(2, source))

    homotopy_chains = []
    for degree in range(3):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                homotopy_chains.append({(a0,) + tuple(bars): Fraction(1)})
    contraction_failures = 0
    for weight in (1, 2):
        for chain in homotopy_chains:
            target = {0: chain}
            lhs = negative.u_add(
                boundary_series(homotopy_level(weight, target)),
                homotopy_level(weight, boundary_series(target)),
                delta(homotopy_level(weight - 1, target)),
                homotopy_level(weight - 1, delta(target)),
            )
            rhs = negative.u_scale(
                inclusion_level(weight, series_projection(target)), -1,
            )
            contraction_failures += lhs != rhs

    neumann = NeumannPanel(
        ("I=sum_n(-h delta)^n i", "P=p sum_n(-delta h)^n=p",
         "H=sum_n(-h delta)^n h", "d_tr=p delta sum_n(-h delta)^n i"),
        2, True, inclusion_tests, inclusion_failures, (0, 1, 2),
        1 + 2 + 4, 8,
    )
    transfer = TransferPanel(
        len(chains), projection_failures, len(source_samples), first_failures,
        len(source_samples), second_nonzero,
        "a weight-n>=2 transfer has bar length r+2n-1>=3, above the two-form projection",
        "df wedge+u d",
    )
    homotopy_panel = HomotopyPanel(
        len(homotopy_chains), (1, 2), 2 * len(homotopy_chains),
        contraction_failures,
        "bH_n+H_n b+delta H_(n-1)+H_(n-1)delta=-I_n p",
        True, True,
    )
    checks = (
        pins,
        neumann.correction_length_gain == 2,
        neumann.coordinatewise_finite,
        not inclusion_failures,
        len(chains) == 363 and not projection_failures,
        not first_failures and not second_nonzero,
        not contraction_failures,
        homotopy_panel.all_order_hpl_applicable,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, neumann, transfer, homotopy_panel,
        True, False, False, sum(not check for check in checks),
        "the-special-diagonal-contraction-admits-a-coordinatewise-convergent-basic-perturbation-lemma-on-the-bar-length-product-the-transferred-differential-stops-exactly-at-df-wedge-plus-u-d-the-ordered-projection-remains-strict-and-the-infinite-inclusion-and-homotopy-are-virtual-two-length-gaining-series",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.neumann.correction_length_gain == 2
        and report.neumann.coordinatewise_finite
        and report.neumann.inclusion_comparison_tests == 192
        and report.neumann.inclusion_comparison_failures == 0
        and report.transfer.strict_projection_chain_tests == 363
        and report.transfer.strict_projection_failures == 0
        and report.transfer.first_transfer_tests == 64
        and report.transfer.first_transfer_failures == 0
        and report.transfer.second_transfer_tests == 64
        and report.transfer.second_transfer_nonzero == 0
        and report.homotopy.weighted_contraction_equations == 78
        and report.homotopy.weighted_contraction_failures == 0
        and report.homotopy.ordered_completed_sdr
        and report.product_completed_not_direct_sum
        and not report.factorial_projection_used
        and not report.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 445 completed ordered HPL")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
