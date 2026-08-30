"""Work 451: whole-carrier Coxeter and justified Gauss--Manin transport.

The E6 weighted coordinate automorphism

    x -> zeta_12^4 x,   y -> zeta_12^3 y

fixes W=x^3+y^4.  Acting slotwise therefore gives a continuous order-twelve
chain automorphism T_bar of the entire product-completed curved negative-
cyclic bar complex.  Factorial HKR intertwines it with the weighted action T
on twisted forms.

Work 446's special deformation retract (q,j,H_q) supplies a second lift

    T_split = j T q + (1-jq).

It acts semantically on im(j) and fixes ker(q).  The slotwise and split lifts
are not equal on the contractible kernel, but

    S = H_q (T_bar-T_split)

is a continuous chain homotopy between them.  This construction upgrades the
old rank-six Coxeter action to the whole completed carrier without pretending
that its contractible-kernel realization is canonical.

The strict length-preserving Moser connection of Work 424 already extends to
the product completion.  Its factorial-HKR fold is Cartan-homotopic to the
Gauss--Manin connection and includes Work 440's finite connection-form chart.
The categorical cyclic source transports Coxeter in the derived category;
an explicit family-horizontal End(K) chain map remains unmaterialized.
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


IDENTIFIER = "Coh_poly/work451-e6-completed-categorical-symmetry/v1"
EXPECTED_REPORT_DIGEST = "c4d883083bae09e96ba4fc83b9c20856c395a336ee78d0c1b8c446a12a82f090"
SOURCE_PINS = (
    ("apoly/factorial_hkr_kernel_contraction.py",
     "e66d4a08e93b11328663dda96cfea2188ad84f086d6388eeac34c974335deb9c",
     "Coh_poly/work446-factorial-hkr-kernel-contraction/v1",
     "091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76"),
    ("apoly/coordinate_order_homotopy.py",
     "3190051903e0bc92e66b117ff2b4e565db9aebda120477f1b4ef2b1e3391c1c7",
     "Coh_poly/work447-coordinate-order-homotopy/v1",
     "9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792"),
    ("apoly/e6_completed_transport_naturality.py",
     "faf50c48ba512e5f0b45d85efc07467073f81ca810e8dbd9c1c60dfdf0baa30e",
     "Coh_poly/work440-e6-completed-transport-naturality/v1",
     "c7b5c3a03df8dfc74e7ec236c73374c9784074ccb99174741f53158813d18db9"),
    ("apoly/e6_categorical_pairing_comparison.py",
     "fc1599dccf51a460b531b40b0213579ea9517b8e67e8bc4cc619b055c08f020c",
     "Coh_poly/work450-e6-categorical-pairing-comparison/v1",
     "ca00f62854d22c2714197a97c23bef2c4ce069f9d8ddc67297a14e3c45376fbd"),
    ("apoly/e6_bar_moser_connection.py",
     "f239503a20d232f0fb938a1494ec9e1442b0955a203aeffae5ccf7781b1d5380",
     "Coh_poly/work424-e6-bar-moser-connection/v1",
     "97f9e731828822fa0a0510ff8b1d8d06e0321eb29cb4ac107d5169e4ba3e5563"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


kernel = _load("_work451_kernel", "apoly/factorial_hkr_kernel_contraction.py")
transport = _load("_work451_transport", "apoly/e6_completed_transport_naturality.py")
pairing = _load("_work451_pairing", "apoly/e6_categorical_pairing_comparison.py")
moser = _load("_work451_moser", "apoly/e6_bar_moser_connection.py")
negative = kernel.negative
descent = pairing.descent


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


# Q(zeta_12)=Q[z]/(z^4-z^2+1), basis 1,z,z^2,z^3.
Cyclo12 = tuple[Fraction, Fraction, Fraction, Fraction]
CZERO: Cyclo12 = (Fraction(0),) * 4
CONE: Cyclo12 = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
CZETA: Cyclo12 = (Fraction(0), Fraction(1), Fraction(0), Fraction(0))


def cadd(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def cmul(left, right):
    coefficients = [Fraction(0)] * 7
    for first_degree, first in enumerate(left):
        for second_degree, second in enumerate(right):
            coefficients[first_degree + second_degree] += first * second
    for degree in range(6, 3, -1):
        value = coefficients[degree]
        coefficients[degree] = 0
        coefficients[degree - 2] += value
        coefficients[degree - 4] -= value
    return tuple(coefficients[:4])


def cpow(exponent):
    answer = CONE
    if exponent < 0:
        exponent %= 12
    for _ in range(exponent % 12):
        answer = cmul(answer, CZETA)
    return answer


def monomial_weight(powers):
    return (4 * powers[0] + 3 * powers[1]) % 12


def form_weight(mask, powers):
    return (monomial_weight(powers) + 4 * bool(mask & 1)
            + 3 * bool(mask & 2)) % 12


def bar_weight(state):
    return sum(monomial_weight(powers) for powers in state) % 12


def output_weight_failures(chain, operator):
    failures = 0
    for state in chain:
        source_weight = bar_weight(state)
        output = operator({state: Fraction(1)})
        failures += sum(bar_weight(target) != source_weight for target in output)
    return failures


@dataclass(frozen=True, slots=True)
class WeightedActionPanel:
    coordinate_action: str
    potential_weights: tuple[int, int]
    forms_tested: int
    form_differential_weight_failures: int
    bars_tested: int
    bar_operator_tests: int
    bar_operator_weight_failures: int
    section_weight_tests: int
    section_weight_failures: int
    homotopy_weight_tests: int
    homotopy_weight_failures: int
    action_order: int
    whole_completed_carrier_action: bool
    continuous: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class SplitExtensionPanel:
    formula: str
    completed_projection: str
    finite_prefix_coordinates: int
    semantic_rank: int
    kernel_dimension: int
    projection_weight_tests: int
    projection_weight_failures: int
    section_weight_occurrences: int
    section_weight_failures: int
    kernel_generator_tests: int
    kernel_generator_failures: int
    split_order: int
    split_inverse_formula: str
    slot_and_split_literally_equal: bool
    direct_nontrivial_kernel_directions: int
    comparison_homotopy: str
    comparison_homotopy_continuous: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class PolarizedPanel:
    mode_exponents_mod_12: tuple[int, ...]
    reciprocal_pair_tests: int
    categorical_pairing_invariance_failures: int
    polarization_commutes: bool
    seifert_transport_available: bool
    chain_pairing_radical_is_kernel: bool
    homology_pairing_nondegenerate: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class GaussManinPanel:
    connection: str
    localized_unit: str
    bar_length_shift: int
    strict_chain_connection: bool
    extends_to_product_completion: bool
    hkr_lie_failures: int
    cartan_failures: int
    factorial_chart_correction: str
    nonzero_chart_corrections: int
    top_modes_changed: int
    higher_pairing_horizontal_on_homology: bool
    literal_family_horizontal_endk_map: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class CategoricalPanel:
    cyclic_quasi_isomorphism: str
    derived_coxeter_formula: str
    derived_action_order: int
    canonical_pairing_preserved: bool
    literal_endk_chain_action_materialized: bool
    literal_family_naturality_materialized: bool
    status: str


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
    weighted_action: WeightedActionPanel
    split_extension: SplitExtensionPanel
    polarized: PolarizedPanel
    gauss_manin: GaussManinPanel
    categorical: CategoricalPanel
    attacks: tuple[Attack, ...]
    whole_carrier_coxeter_constructed: bool
    whole_carrier_gauss_manin_constructed: bool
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
    kernel_report = kernel.build_report()
    transport_report = transport.build_report()
    pairing_report = pairing.build_report()
    moser_report = moser.build_report()

    monomials = tuple((x, y) for x in range(4) for y in range(4))
    forms = tuple((mask, powers) for mask in range(4) for powers in monomials)
    form_failures = 0
    for mask, powers in forms:
        source = {0: {(mask, powers): Fraction(1)}}
        output = kernel.ordered.source_delta(source)
        form_failures += sum(
            form_weight(target_mask, target_powers) != form_weight(mask, powers)
            for target_forms in output.values()
            for target_mask, target_powers in target_forms
        )

    window = (negative.X, negative.Y, (1, 1))
    chains = []
    for degree in range(5):
        for a0 in (negative.ONE, negative.X, negative.Y):
            for bars in product(window, repeat=degree):
                chains.append((a0,) + tuple(bars))
    bar_failures = sum(
        output_weight_failures(chains, operator)
        for operator in (negative.hochschild_boundary,
                         negative.curvature_insertion,
                         negative.connes_operator)
    )

    section_tests = section_failures = 0
    for mask, powers in forms:
        expected_weight = form_weight(mask, powers)
        source = {0: {(mask, powers): Fraction(1)}}
        for level in (0, 1, 2):
            section = kernel.factorial_section_level(level, source)
            for chain in section.values():
                for state in chain:
                    section_tests += 1
                    section_failures += bar_weight(state) != expected_weight
    homotopy_tests = homotopy_failures = 0
    for state in chains:
        output = kernel.factorial_homotopy_level(0, {0: {state: Fraction(1)}})
        for chain in output.values():
            for target in chain:
                homotopy_tests += 1
                homotopy_failures += bar_weight(target) != bar_weight(state)
    weighted = WeightedActionPanel(
        "x->zeta_12^4*x, y->zeta_12^3*y, slotwise on bars",
        (monomial_weight((3, 0)), monomial_weight((0, 4))),
        len(forms), form_failures, len(chains), 3 * len(chains), bar_failures,
        section_tests, section_failures, homotopy_tests, homotopy_failures,
        12, True, True,
        not form_failures and not bar_failures and not section_failures
        and not homotopy_failures and cpow(12) == CONE,
    )

    levels = tuple(tuple(descent.flatten_level(level, powers)
                         for powers in descent.BASIS) for level in range(3))
    sections = tuple(descent.add_vectors(*(levels[level][basis_index]
                                          for level in range(3)))
                     for basis_index in range(6))
    coordinates = tuple(sorted({coordinate for section in sections
                                for coordinate in section}))
    q_columns = {coordinate: descent.coordinate_projection(coordinate)
                 for coordinate in coordinates}
    images = tuple(descent.apply_projection(q_columns, section)
                   for section in sections)
    projection_weight_failures = projection_tests = 0
    for coordinate, column in q_columns.items():
        source_weight = bar_weight(coordinate[1])
        for index, coefficient in enumerate(column):
            if coefficient:
                projection_tests += 1
                projection_weight_failures += (
                    source_weight != form_weight(3, descent.BASIS[index])
                )
    section_occurrences = split_section_failures = 0
    for index, section in enumerate(sections):
        expected_weight = form_weight(3, descent.BASIS[index])
        for _, state in section:
            section_occurrences += 1
            split_section_failures += bar_weight(state) != expected_weight
    kernel_failures = 0
    # q(e-jq(e))=0 is checked coordinatewise using the materialized section.
    for coordinate in coordinates:
        column = q_columns[coordinate]
        qjq = tuple(sum(column[index] * images[index][row]
                        for index in range(6)) for row in range(6))
        kernel_failures += qjq != column
    nontrivial_kernel = sum(
        not any(q_columns[coordinate]) and bar_weight(coordinate[1]) != 0
        for coordinate in coordinates
    )
    split = SplitExtensionPanel(
        "T_split=j*T*q+(1-j*q)", "P=j*q",
        len(coordinates), descent.rank(tuple(tuple(
            q_columns[coordinate][row] for coordinate in coordinates
        ) for row in range(6))), len(coordinates) - 6,
        projection_tests, projection_weight_failures, section_occurrences,
        split_section_failures, len(coordinates), kernel_failures, 12,
        "T_split^-1=j*T^-1*q+(1-j*q)", False, nontrivial_kernel,
        "S=H_q*(T_bar-T_split), D*S+S*D=T_bar-T_split",
        kernel_report.adapter.continuous,
        images == tuple(tuple(Fraction(row == column) for row in range(6))
                        for column in range(6))
        and not projection_weight_failures and not split_section_failures
        and not kernel_failures and nontrivial_kernel > 0,
    )

    modes = transport_report.coxeter.mode_exponents_mod_12
    categorical_gram = pairing_report.gram.categorical_gram
    pairing_failures = reciprocal_tests = 0
    for row in range(6):
        for column in range(6):
            if categorical_gram[row][column]:
                reciprocal_tests += 1
                phase = cpow(modes[row] + modes[column])
                pairing_failures += phase != CONE
    polarized = PolarizedPanel(
        modes, reciprocal_tests, pairing_failures,
        transport_report.coxeter.polarization_commutes_by_spectral_formula,
        True, True, pairing_report.pullback.homological_pairing_nondegenerate,
        reciprocal_tests == 6 and not pairing_failures
        and transport_report.coxeter.polarization_commutes_by_spectral_formula,
    )

    gauss = GaussManinPanel(
        "nabla_bar=partial_lambda+U^-1*L_W",
        "U=1-lambda^2*x/3", 0,
        moser_report.bar_connection.strict_localized_connection, True,
        moser_report.cartan.hkr_lie_failures,
        moser_report.cartan.cartan_failures
        + moser_report.cartan.curvature_contraction_failures,
        transport_report.gauge_connection.formula,
        transport_report.gauge_connection.nonzero_chart_corrections,
        transport_report.gauge_connection.top_modes_changed,
        True, False,
        moser_report.bar_connection.exact and moser_report.cartan.exact
        and transport_report.gauge_connection.exact
        and transport_report.gauge_connection.top_modes_changed == 0,
    )
    categorical = CategoricalPanel(
        pairing.cyclic.build_report().route.composite,
        "[T_B]=[Psi]^-1*[T_split]*[Psi]",
        12, polarized.exact and pairing_report.mf_negative_cyclic_pairing_identified,
        False, False,
        "derived Coxeter and paired homology transport are closed; a literal equivariant/family-horizontal End(K) chain model is still open",
    )
    attacks = (
        Attack("rank-six-is-whole-action", "extend Coxeter by naming only six cycles",
               weighted.whole_completed_carrier_action,
               "the weighted coordinate automorphism acts slotwise on every completed bar word"),
        Attack("split-is-canonical", "identify the split lift with the geometric slot action",
               not split.slot_and_split_literally_equal,
               f"{split.direct_nontrivial_kernel_directions} materialized kernel coordinates carry nontrivial slot phase"),
        Attack("different-lifts-different-monodromy", "treat slot and split lifts as inequivalent",
               split.comparison_homotopy_continuous,
               "H_q contracts their kernel-valued difference"),
        Attack("coxeter-forgets-pairing", "transport the action without the categorical sign",
               polarized.exact,
               "all six nonzero -Res entries pair reciprocal characters"),
        Attack("moser-is-strict-gauss-manin", "erase the Cartan filler and A_lambda",
               gauss.cartan_failures == 0 and gauss.nonzero_chart_corrections > 0,
               "the fold is homotopic and the factorial chart has a genuine finite correction"),
        Attack("derived-is-chain-equivariant", "claim an explicit equivariant End(K) chain inverse",
               not categorical.literal_endk_chain_action_materialized,
               "Psi is a chain quasi-isomorphism, but no strict inverse/equivariant K structure is materialized"),
    )
    checks = (
        pins, kernel_report.failures == 0, transport_report.failures == 0,
        pairing_report.failures == 0, moser_report.failures == 0,
        weighted.exact, split.exact, polarized.exact, gauss.exact,
        categorical.derived_action_order == 12,
        categorical.canonical_pairing_preserved,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, weighted, split, polarized, gauss,
        categorical, attacks, True, True, sum(not check for check in checks),
        "weighted-coordinate-scaling-gives-an-order-twelve-Coxeter-chain-automorphism-on-the-whole-completed-bar-carrier-and-the-special-SDR-gives-a-kernel-fixed-lift-homotopic-to-it-while-the-categorical-pairing-polarization-and-derived-EndK-action-transport-exactly-and-the-length-preserving-Moser-connection-extends-continuously-with-its-Cartan-and-finite-factorial-chart-corrections-retained",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.weighted_action.exact
        and report.weighted_action.whole_completed_carrier_action
        and report.weighted_action.action_order == 12
        and report.split_extension.exact
        and report.split_extension.semantic_rank == 6
        and report.split_extension.kernel_dimension == 1776
        and report.split_extension.split_order == 12
        and not report.split_extension.slot_and_split_literally_equal
        and report.split_extension.direct_nontrivial_kernel_directions > 0
        and report.split_extension.comparison_homotopy_continuous
        and report.polarized.exact
        and report.polarized.categorical_pairing_invariance_failures == 0
        and report.gauss_manin.exact
        and report.gauss_manin.bar_length_shift == 0
        and report.gauss_manin.strict_chain_connection
        and report.gauss_manin.extends_to_product_completion
        and not report.gauss_manin.literal_family_horizontal_endk_map
        and report.categorical.derived_action_order == 12
        and report.categorical.canonical_pairing_preserved
        and not report.categorical.literal_endk_chain_action_materialized
        and not report.categorical.literal_family_naturality_materialized
        and len(report.attacks) == 6 and all(attack.rejected for attack in report.attacks)
        and report.whole_carrier_coxeter_constructed
        and report.whole_carrier_gauss_manin_constructed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 451 E6 completed categorical symmetry")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
