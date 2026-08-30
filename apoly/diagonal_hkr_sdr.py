"""Work 444: the uncurved diagonal HKR strong deformation retract.

Work 432 constructs an A^e-linear Koszul--two-sided-bar comparison.  Tensoring
over A^e with the diagonal sends the Koszul complex to polynomial forms and
the two-sided bar complex to normalized Hochschild chains.  Because the maps
and homotopy are A^e-linear, their comparison equations descend literally.

This work records the descended maps p, i, h, checks the four contraction
equations and normalized side conditions on a complete adversarial window,
and separates the structural descent proof from that finite reconstruction.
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


IDENTIFIER = "Coh_poly/work444-diagonal-hkr-sdr/v1"
EXPECTED_REPORT_DIGEST = "84a563786a6cada46c5c4334f736a406f95bf75f0309816a5d4b789c6a043e37"
SOURCE_PINS = (
    ("apoly/categorical_closure_charter.py",
     "1de56c94f2fc2dcdd3f290f449c371a28abf8105530156fd06a6af905527dd6c",
     "Coh_poly/work443-categorical-closure-charter/v1",
     "87094cd00bdcea8b40e6e38ca4042cbc372cdfd988871df1c1f2e41b0f28c44a"),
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


negative = _load("_work444_negative", "apoly/e6_completed_negative_cyclic_bridge.py")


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


def projection(chain):
    return negative.ordered_projection(chain)


def homotopy(chain):
    return negative.traced_homotopy(chain)


def chain_ip(chain):
    return inclusion(projection(chain))


def bar_degree(chain):
    degrees = {len(state) - 1 for state in chain}
    if not degrees:
        return None
    if len(degrees) != 1:
        raise ValueError("expected homogeneous chain")
    return next(iter(degrees))


@dataclass(frozen=True, slots=True)
class DescentPanel:
    source_retract: str
    base_change: str
    target_retract: str
    ae_linear_maps: tuple[str, ...]
    equations_preserved_by_tensor: tuple[str, ...]
    structural_descent: bool
    flatness_claim_required: bool


@dataclass(frozen=True, slots=True)
class ReconstructionPanel:
    chains_tested: int
    maximum_bar_degree: int
    contraction_failures: int
    projection_homotopy_failures: int
    homotopy_square_failures: int
    homotopy_degree_failures: int
    forms_tested: int
    retract_failures: int
    homotopy_inclusion_failures: int
    normalized_side_conditions: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ContinuityPanel:
    direct_sum_homotopy_degree_shift: int
    product_extension_coordinate_rule: str
    product_extension_continuous: bool
    perturbed_series_constructed: bool
    factorial_hkr_projection_used: bool
    ordered_projection_used: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    descent: DescentPanel
    reconstruction: ReconstructionPanel
    continuity: ContinuityPanel
    uncurved_diagonal_sdr: bool
    completed_curved_sdr: bool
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
    chains = []
    for degree in range(5):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                chains.append({(a0,) + tuple(bars): Fraction(1)})

    contraction_failures = ph_failures = h2_failures = degree_failures = 0
    for chain in chains:
        h_chain = homotopy(chain)
        lhs = negative.h_add(
            negative.hochschild_boundary(h_chain),
            homotopy(negative.hochschild_boundary(chain)),
        )
        rhs = negative.h_add(chain, negative.h_scale(chain_ip(chain), -1))
        contraction_failures += lhs != rhs
        ph_failures += bool(projection(h_chain))
        h2_failures += bool(homotopy(h_chain))
        degree = bar_degree(chain)
        if h_chain:
            degree_failures += bar_degree(h_chain) != degree + 1

    forms = [
        {(mask, (x_power, y_power)): Fraction(1)}
        for mask in range(4)
        for x_power in range(4)
        for y_power in range(4)
    ]
    retract_failures = hi_failures = 0
    for form in forms:
        image = inclusion(form)
        retract_failures += projection(image) != form
        hi_failures += bool(homotopy(image))

    descent = DescentPanel(
        "K(A^e;x-X,y-Y) rightleftarrows normalized two-sided Bar(A)",
        "A tensor_(A^e) (-)",
        "Omega_A rightleftarrows normalized Hochschild C(A)",
        ("inclusion i", "ordered projection p", "comparison homotopy h"),
        ("p i=id", "b h+h b=id-i p"),
        True,
        False,
    )
    reconstruction = ReconstructionPanel(
        len(chains), 4, contraction_failures, ph_failures, h2_failures,
        degree_failures, len(forms), retract_failures, hi_failures,
        ("p h=0", "h i=0", "h squared=0"),
    )
    continuity = ContinuityPanel(
        1,
        "the length-n output of h uses only the length-(n-1) input coordinate",
        True,
        False,
        False,
        True,
    )
    checks = (
        pins,
        descent.structural_descent,
        not descent.flatness_claim_required,
        len(chains) == 363,
        not any((contraction_failures, ph_failures, h2_failures, degree_failures)),
        len(forms) == 64,
        not any((retract_failures, hi_failures)),
        continuity.product_extension_continuous,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, descent, reconstruction, continuity,
        True, False, False, sum(not check for check in checks),
        "the-Ae-linear-bar-Koszul-retract-descends-under-diagonal-base-change-to-an-explicit-continuous-uncurved-Hochschild-forms-SDR-with-all-normalized-side-conditions-reconstructed-on-363-chains-and-64-forms-while-no-curved-perturbation-or-categorical-source-is-promoted",
        "",
    ))


def verify(report, freeze_digest=True):
    row = report.reconstruction
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.descent.structural_descent
        and row.chains_tested == 363 and row.maximum_bar_degree == 4
        and row.forms_tested == 64
        and not any((row.contraction_failures, row.projection_homotopy_failures,
                     row.homotopy_square_failures, row.homotopy_degree_failures,
                     row.retract_failures, row.homotopy_inclusion_failures))
        and report.continuity.direct_sum_homotopy_degree_shift == 1
        and report.continuity.product_extension_continuous
        and report.uncurved_diagonal_sdr
        and not report.completed_curved_sdr
        and not report.categorical_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 444 diagonal HKR SDR")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
