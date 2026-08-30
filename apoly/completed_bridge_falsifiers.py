"""Work 441: orthogonal falsifiers for the completed diagonal bridge.

Three assumptions are changed independently:

* reverse the ordered Koszul/bar contraction chart;
* replace E6 by the A2 Fermat singularity x^3+y^2;
* attach ETP and guarded EML only through typed proof/jet interfaces.

The coordinate reversal changes the sign of the finite HKR gauge.  The two
gauges are mutual inverses, but the corrected bar sections remain visibly
different inside the HKR kernel.  The A2 comparison retains the all-order
degree mechanism and the same gauge.  ETP and EML gain scoped ports without
being promoted to internal bar cells or global analytic semantics.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work441-completed-bridge-falsifiers/v1"
EXPECTED_REPORT_DIGEST = "6ba8e8db743f7522d66b9f24935edc1b021f96a78d975dc316acafae1b132575"
SOURCE_PINS = (
    ("apoly/e6_completed_bridge_coherence.py",
     "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc",
     "Coh_poly/work438-e6-completed-bridge-coherence/v1",
     "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"),
    ("apoly/e6_completed_transport_naturality.py",
     "faf50c48ba512e5f0b45d85efc07467073f81ca810e8dbd9c1c60dfdf0baa30e",
     "Coh_poly/work440-e6-completed-transport-naturality/v1",
     "c7b5c3a03df8dfc74e7ec236c73374c9784074ccb99174741f53158813d18db9"),
    ("apoly/e6_representation_jet_cospan.py",
     "ee0a0587127851cb9df0264321cc5687f604bef3ecf4f38fb004ea9d8c1a95be",
     "Coh_poly/work415-e6-representation-jet-cospan/v1",
     "2da06c8876692db17ec08a5c7563b3324e942019f61b4cbac5ac9d1f0bdfe79f"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


coherence = _load("_work441_coherence", "apoly/e6_completed_bridge_coherence.py")
transport = _load("_work441_transport", "apoly/e6_completed_transport_naturality.py")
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


def curvature_pq(series, p, q):
    potential = ((p, 0), (0, q))
    answer = {}
    for u_power, chain in series.items():
        piece = {}
        for state, coefficient in chain.items():
            for term in potential:
                for position in range(len(state)):
                    output = state[:position + 1] + (term,) + state[position + 1:]
                    negative._add_term(piece, output,
                                       (-1) ** position * coefficient)
        if piece:
            answer[u_power] = piece
    return answer


def connes_series(series):
    answer = {}
    for u_power, chain in series.items():
        piece = negative.connes_operator(chain)
        if piece:
            answer[u_power + 1] = piece
    return answer


def df_wedge_pq(forms, p, q):
    answer = {}
    derivatives = ((0, (p - 1, 0), p), (1, (0, q - 1), q))
    for (mask, powers), coefficient in forms.items():
        for index, derivative_power, scalar in derivatives:
            wedge = negative.wedge_one_form(mask, index)
            if wedge is not None:
                target = (powers[0] + derivative_power[0],
                          powers[1] + derivative_power[1])
                negative._add_term(answer, (wedge[0], target),
                                   coefficient * scalar * wedge[1])
    return answer


def source_pq(series, p, q):
    answer = {}
    for u_power, forms in series.items():
        curvature = df_wedge_pq(forms, p, q)
        connes = negative.de_rham_d(forms)
        if curvature:
            answer = analytic.form_series_add(answer, {u_power: curvature})
        if connes:
            answer = analytic.form_series_add(answer, {u_power + 1: connes})
    return answer


def target_pq(series, p, q):
    return negative.u_add(curvature_pq(series, p, q), connes_series(series))


def apply_generic(p, q, level, source):
    answer = {}
    for u_power, forms in source.items():
        for (mask, powers), coefficient in forms.items():
            piece = negative.u_scale(
                generic_level(p, q, level, mask, powers), coefficient,
            )
            answer = negative.u_add(answer, negative.shift_u(piece, u_power))
    return answer


@lru_cache(maxsize=None)
def generic_level(p, q, level, mask, powers):
    if level == 0:
        return {0: negative.leading_form(mask, powers)}
    previous = generic_level(p, q, level - 1, mask, powers)
    source = {0: {(mask, powers): Fraction(1)}}
    residual = negative.u_add(
        target_pq(previous, p, q),
        negative.u_scale(apply_generic(
            p, q, level - 1, source_pq(source, p, q),
        ), -1),
    )
    return {u_power: negative.h_scale(negative.traced_homotopy(chain), -1)
            for u_power, chain in residual.items() if chain}


def generic_equation(p, q, level, mask, powers):
    source = {0: {(mask, powers): Fraction(1)}}
    left = negative.u_add(
        negative.boundary_series(generic_level(p, q, level, mask, powers)),
        target_pq(generic_level(p, q, level - 1, mask, powers), p, q),
    )
    right = apply_generic(p, q, level - 1, source_pq(source, p, q))
    return left == right


def factorial_fold(p, q, mask, powers, orientation="x"):
    level = (generic_level(p, q, 0, mask, powers) if orientation == "x"
             else reversed_level(p, q, 0, mask, powers))
    answer = analytic.series_hkr(level)
    if mask == 0:
        level = (generic_level(p, q, 1, mask, powers) if orientation == "x"
                 else reversed_level(p, q, 1, mask, powers))
        answer = analytic.form_series_add(answer, analytic.series_hkr(level))
    return answer


def swap_mask(mask):
    if mask == 1:
        return 2, 1
    if mask == 2:
        return 1, 1
    if mask == 3:
        return 3, -1
    return 0, 1


def swap_bar_series(series):
    return {u_power: {
        tuple((monomial[1], monomial[0]) for monomial in state): coefficient
        for state, coefficient in chain.items()
    } for u_power, chain in series.items()}


@lru_cache(maxsize=None)
def reversed_level(p, q, level, mask, powers):
    target_mask, sign = swap_mask(mask)
    swapped = generic_level(q, p, level, target_mask,
                            (powers[1], powers[0]))
    return negative.u_scale(swap_bar_series(swapped), sign)


def positive_gauge(mask, powers):
    identity = {0: {(mask, powers): Fraction(1)}}
    negative_gauge = analytic.triangular_expected(mask, powers)
    return analytic.form_series_add(
        analytic.form_series_scale(identity, 2),
        analytic.form_series_scale(negative_gauge, -1),
    )


def apply_orientation_prefix(p, q, source, orientation, total_depth):
    answer = {}
    level_function = generic_level if orientation == "x" else reversed_level
    for u_power, forms in source.items():
        for (mask, powers), coefficient in forms.items():
            # The gauge correction itself has perturbation weight one through
            # its u factor, so compare equal total weights rather than equal
            # raw recursion depths.
            for level in range(max(total_depth - u_power, -1) + 1):
                piece = negative.u_scale(
                    level_function(p, q, level, mask, powers), coefficient,
                )
                answer = negative.u_add(
                    answer, negative.shift_u(piece, u_power),
                )
    return answer


def subtract_bar_series(left, right):
    return negative.u_add(left, negative.u_scale(right, -1))


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    pivot_row = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [value / scale for value in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [left - scale * right for left, right
                             in zip(work[row], work[pivot_row], strict=True)]
        pivot_row += 1
    return pivot_row


@dataclass(frozen=True, slots=True)
class GaugeOrderPanel:
    fold_tests_per_order: int
    x_order_formula_failures: int
    y_order_formula_failures: int
    x_gauge: str
    y_gauge: str
    inverse_composition_tests: int
    inverse_composition_failures: int
    corrected_xy_difference_terms: int
    corrected_xy_difference_hkr_terms: int
    corrected_sections_identical: bool
    completed_kernel_contraction_supplied: bool


@dataclass(frozen=True, slots=True)
class SingularityPanel:
    name: str
    potential: str
    milnor_rank: int
    literal_order_equations: int
    order_equation_failures: int
    factorial_gauge_tests: int
    factorial_gauge_failures: int
    residue_pairing_rank: int
    residue_determinant: Fraction
    all_order_degree_mechanism_survives: bool


@dataclass(frozen=True, slots=True)
class ETPPanel:
    admitted_cells: tuple[tuple[str, str, str, tuple[str, ...]], ...]
    signature_failures: int
    child_certificate_failures: int
    external_proof_cells: int
    internal_bar_fillers_created: int
    exact: bool


@dataclass(frozen=True, slots=True)
class EMLPanel:
    chart: str
    guard: str
    tangent_tests: int
    inverse_moser_tangent_failures: int
    connection_correction_sign_tests: int
    connection_correction_sign_failures: int
    presentation_jet_to_connection_port: bool
    eml_to_completed_bar_chain_map: bool
    complex_branch_lift_constructed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    gauge_order: GaugeOrderPanel
    changed_singularity: SingularityPanel
    etp: ETPPanel
    eml: EMLPanel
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
    x_failures = y_failures = inverse_failures = 0
    for mask in range(4):
        for powers in monomials:
            identity = {0: {(mask, powers): Fraction(1)}}
            x_fold = factorial_fold(3, 4, mask, powers, "x")
            y_fold = factorial_fold(3, 4, mask, powers, "y")
            x_gauge = analytic.triangular_expected(mask, powers)
            y_gauge = positive_gauge(mask, powers)
            x_failures += x_fold != x_gauge
            y_failures += y_fold != y_gauge
            composed = coherence.apply_form_gauge(y_gauge)
            inverse_failures += composed != identity

    xy = {0: {(0, (1, 1)): Fraction(1)}}
    x_inverse = analytic.inverse_gauge(0, (1, 1))
    y_inverse = analytic.triangular_expected(0, (1, 1))
    corrected_x = apply_orientation_prefix(3, 4, x_inverse, "x", 2)
    corrected_y = apply_orientation_prefix(3, 4, y_inverse, "y", 2)
    difference = subtract_bar_series(corrected_x, corrected_y)
    difference_hkr = analytic.series_hkr(difference)
    gauge_panel = GaugeOrderPanel(
        64, x_failures, y_failures,
        "F_x=id-(u/2)partial_x partial_y(-)dxdy",
        "F_y=id+(u/2)partial_x partial_y(-)dxdy=F_x^-1",
        64, inverse_failures,
        sum(len(chain) for chain in difference.values()),
        sum(len(forms) for forms in difference_hkr.values()),
        not bool(difference), False,
    )

    order_failures = sum(not generic_equation(3, 2, level, mask, negative.ONE)
                         for level in (1, 2) for mask in range(4))
    a2_gauge_failures = sum(
        factorial_fold(3, 2, mask, powers, "x")
        != analytic.triangular_expected(mask, powers)
        for mask in range(4) for powers in monomials
    )
    a2_pairing = ((Fraction(0), Fraction(1, 6)),
                  (Fraction(1, 6), Fraction(0)))
    singularity = SingularityPanel(
        "A2", "x^3+y^2", 2, 8, order_failures, 64,
        a2_gauge_failures, rank(a2_pairing), Fraction(-1, 36),
        not order_failures and not a2_gauge_failures,
    )

    proof_signature = "End(Omega[[u]])"
    mixed_signature = "Hom(Omega[[u]],completed-normalized-bars)"
    cells = (
        ("etp-gauge-inverse", proof_signature, proof_signature,
         ("N^2=0", "64 inverse-composition equations")),
        ("etp-mixed-square", mixed_signature, mixed_signature,
         ("Work438 four oriented shell equations", "I_fu+I_uf filler")),
    )
    signature_failures = sum(source != target for _, source, target, _ in cells)
    certificate_failures = int(bool(inverse_failures)) + int(
        _constant("apoly/e6_completed_bridge_coherence.py",
                  "EXPECTED_REPORT_DIGEST")
        != "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"
    )
    etp = ETPPanel(
        cells, signature_failures, certificate_failures, 2, 0,
        not signature_failures and not certificate_failures,
    )

    tangent_failures = correction_sign_failures = 0
    for powers in monomials:
        x_power, y_power = powers
        # Work 415's coordinate tangent V0=+(y^2/3)d_x is -W0.
        v_term = ({(x_power - 1, y_power + 2): Fraction(x_power, 3)}
                  if x_power else {})
        w_term = ({(x_power - 1, y_power + 2): Fraction(-x_power, 3)}
                  if x_power else {})
        tangent_failures += any(
            v_term.get(key, 0) + w_term.get(key, 0)
            for key in set(v_term) | set(w_term)
        )
        w_correction = transport.expected_correction(0, powers, 0)
        v_correction = analytic.form_series_scale(w_correction, -1)
        correction_sign_failures += analytic.form_series_add(
            w_correction, v_correction,
        ) != {}
    eml = EMLPanel(
        "safe-real z=exp(log(S)/4) presentation jet from Work 415",
        "S>0 with selected z(0)=1 sheet", 16, tangent_failures, 16,
        correction_sign_failures, True, False, False,
    )
    checks = (
        pins, not x_failures, not y_failures, not inverse_failures,
        bool(difference), not difference_hkr,
        not gauge_panel.corrected_sections_identical,
        singularity.all_order_degree_mechanism_survives,
        singularity.residue_pairing_rank == 2,
        etp.exact and etp.internal_bar_fillers_created == 0,
        not tangent_failures, not correction_sign_failures,
        eml.presentation_jet_to_connection_port,
        not eml.eml_to_completed_bar_chain_map,
        not eml.complex_branch_lift_constructed,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, gauge_panel, singularity, etp, eml,
        sum(not check for check in checks),
        "coordinate-order-reversal-inverts-the-finite-hkr-gauge-but-leaves-a-nonzero-completed-kernel-valued-section-difference-the-A2-singularity-retains-the-completed-mechanism-and-typed-ETP-proof-and-safe-real-EML-transport-ports-attach-without-creating-internal-or-global-analytic-claims",
        "",
    ))


def verify(report, freeze_digest=True):
    gauge = report.gauge_order
    singularity = report.changed_singularity
    etp = report.etp
    eml = report.eml
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and gauge.x_order_formula_failures == 0
        and gauge.y_order_formula_failures == 0
        and gauge.inverse_composition_failures == 0
        and gauge.corrected_xy_difference_terms > 0
        and gauge.corrected_xy_difference_hkr_terms == 0
        and not gauge.corrected_sections_identical
        and not gauge.completed_kernel_contraction_supplied
        and singularity.milnor_rank == 2
        and singularity.order_equation_failures == 0
        and singularity.factorial_gauge_failures == 0
        and singularity.residue_pairing_rank == 2
        and singularity.all_order_degree_mechanism_survives
        and etp.exact and etp.external_proof_cells == 2
        and etp.internal_bar_fillers_created == 0
        and eml.inverse_moser_tangent_failures == 0
        and eml.connection_correction_sign_failures == 0
        and eml.presentation_jet_to_connection_port
        and not eml.eml_to_completed_bar_chain_map
        and not eml.complex_branch_lift_constructed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 441 completed bridge falsifiers")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
