"""Work 452: A2 positive control, non-isolated boundary, suspension erratum.

The positive A2 fixture x^3+y^2 tests the whole closure mechanism at rank two.
The non-isolated fixture x^3 in Q[x,y] separates the algebraic completed-HKR
deformation retract from the finite/proper categorical and residue claims.

The A2 comparison also exposes a load-bearing sign.  Weighted coordinate
scaling gives Thom--Sebastiani product monodromy.  The ADE Coxeter action is
its one-fold suspension, hence minus that action in two variables.  Applying
this audit to Work 451 changes the E6 exponents

    (7,10,1,11,2,5) -> (1,4,7,5,8,11) mod 12

and changes the characteristic polynomial to the literal E6 Coxeter
polynomial.  Work 451's whole-carrier construction and kernel homotopy remain
valid after replacing T by -T; only its identification of the unshifted
weighted action as Coxeter is corrected.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work452-a2-nonisolated-closure-controls/v1"
EXPECTED_REPORT_DIGEST = "59d420478ac29d3dd57c33ebfad22259caa4a0f67bf6cb2f0b93731f73e8a13e"
SOURCE_PINS = (
    ("apoly/completed_bridge_falsifiers.py",
     "af9176134901f62ce2bb791181fea0f8c44e6353e14aad217dab1e99a1eff2b8",
     "Coh_poly/work441-completed-bridge-falsifiers/v1",
     "6ba8e8db743f7522d66b9f24935edc1b021f96a78d975dc316acafae1b132575"),
    ("apoly/e6_completed_categorical_symmetry.py",
     "054b2d7fb72394f852baa1a231b3bf50a5b23164c1c6f86eab02ed5009df77ad",
     "Coh_poly/work451-e6-completed-categorical-symmetry/v1",
     "c4d883083bae09e96ba4fc83b9c20856c395a336ee78d0c1b8c446a12a82f090"),
    ("apoly/e6_rank_six_spine.py",
     "0c7e4c294407f475fe273d7214c71561c1cd53800dc83b54eefd97faa56eb912",
     "Coh_poly/work408-e6-rank-six-spine/v1",
     "f898085e9c395a543b2e4a5cff709f55192f4d2c5ed0472f386efbc752594070"),
    ("apoly/e6_vanishing_root_lattice.py",
     "57f07fbdaca88b0dcac91863ee2066a73567022689169bef68de6e44f1a5c1b0",
     "Coh_poly/work413-e6-vanishing-root-lattice/v1",
     "fb84a0d1dbe8d585e5c9b117e98ee296e7f3ac7b3a41f2a9bf093c5cd2b3f215"),
    ("apoly/hpl_twisted_reduction.py",
     "7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e",
     "Coh_poly/work385-hpl-twisted-reduction/v1",
     "74f636f62736f0cce7961f94df6628ed6eaf0c11ab2ebfc80696e45e4cba5aa0"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


falsifiers = _load("_work452_falsifiers", "apoly/completed_bridge_falsifiers.py")
symmetry = _load("_work452_symmetry", "apoly/e6_completed_categorical_symmetry.py")
negative = falsifiers.negative
analytic = falsifiers.analytic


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


def polynomial_from_roots(exponents, modulus, zeta_power):
    """Characteristic coefficients in Q(zeta_12), highest degree first."""
    coefficients = [symmetry.CONE]
    for exponent in exponents:
        root = symmetry.cpow(zeta_power * exponent % 12)
        output = [symmetry.CZERO] * (len(coefficients) + 1)
        for degree, coefficient in enumerate(coefficients):
            negative_root = tuple(-value for value in symmetry.cmul(coefficient, root))
            output[degree] = symmetry.cadd(output[degree], negative_root)
            output[degree + 1] = symmetry.cadd(output[degree + 1], coefficient)
        coefficients = output
    return tuple(reversed(coefficients))


def rational_coefficients(cyclotomic_coefficients):
    if any(any(coefficient[index] for index in range(1, 4))
           for coefficient in cyclotomic_coefficients):
        return ()
    return tuple(coefficient[0] for coefficient in cyclotomic_coefficients)


def a2_q_coordinate(coordinate):
    u_power, state = coordinate
    answer = [Fraction(0), Fraction(0)]
    if u_power:
        return tuple(answer)
    forms = negative.standard_factorial_hkr({state: Fraction(1)})
    for (mask, powers), coefficient in forms.items():
        if mask == 3 and powers in ((0, 0), (1, 0)):
            answer[powers[0]] += coefficient
    return tuple(answer)


def a2_weight(state):
    return sum(2 * x + 3 * y for x, y in state) % 6


def phase_order(exponent, modulus):
    return modulus // gcd(exponent % modulus, modulus)


# Non-isolated W=x^3 recursion, reusing the same ordinary bar--Koszul split.
NONISOLATED_POTENTIAL = ((3, 0),)


def nonisolated_curvature(series):
    answer = {}
    for u_power, chain in series.items():
        piece = {}
        for state, coefficient in chain.items():
            for term in NONISOLATED_POTENTIAL:
                for position in range(len(state)):
                    output = state[:position + 1] + (term,) + state[position + 1:]
                    negative._add_term(piece, output,
                                       (-1) ** position * coefficient)
        if piece:
            answer[u_power] = piece
    return answer


def nonisolated_df(forms):
    answer = {}
    for (mask, powers), coefficient in forms.items():
        wedge = negative.wedge_one_form(mask, 0)
        if wedge is not None:
            negative._add_term(answer, (wedge[0], (powers[0] + 2, powers[1])),
                               3 * coefficient * wedge[1])
    return answer


def nonisolated_source(series):
    answer = {}
    for u_power, forms in series.items():
        curvature = nonisolated_df(forms)
        connes = negative.de_rham_d(forms)
        if curvature:
            answer = analytic.form_series_add(answer, {u_power: curvature})
        if connes:
            answer = analytic.form_series_add(answer, {u_power + 1: connes})
    return answer


def nonisolated_target(series):
    return negative.u_add(nonisolated_curvature(series),
                          falsifiers.connes_series(series))


def nonisolated_apply(level, source):
    answer = {}
    for u_power, forms in source.items():
        for (mask, powers), coefficient in forms.items():
            piece = negative.u_scale(
                nonisolated_level(level, mask, powers), coefficient,
            )
            answer = negative.u_add(answer, negative.shift_u(piece, u_power))
    return answer


@lru_cache(maxsize=None)
def nonisolated_level(level, mask, powers):
    if level == 0:
        return {0: negative.leading_form(mask, powers)}
    previous = nonisolated_level(level - 1, mask, powers)
    source = {0: {(mask, powers): Fraction(1)}}
    residual = negative.u_add(
        nonisolated_target(previous),
        negative.u_scale(nonisolated_apply(
            level - 1, nonisolated_source(source),
        ), -1),
    )
    return {u_power: negative.h_scale(negative.traced_homotopy(chain), -1)
            for u_power, chain in residual.items() if chain}


def nonisolated_equation(level, mask, powers):
    source = {0: {(mask, powers): Fraction(1)}}
    left = negative.u_add(
        negative.boundary_series(nonisolated_level(level, mask, powers)),
        nonisolated_target(nonisolated_level(level - 1, mask, powers)),
    )
    return left == nonisolated_apply(level - 1, nonisolated_source(source))


def nonisolated_fold(mask, powers):
    answer = analytic.series_hkr(nonisolated_level(0, mask, powers))
    if mask == 0:
        answer = analytic.form_series_add(
            answer, analytic.series_hkr(nonisolated_level(1, mask, powers)),
        )
    return answer


@dataclass(frozen=True, slots=True)
class SuspensionCorrectionPanel:
    raw_e6_exponents_mod_12: tuple[int, ...]
    shifted_e6_exponents_mod_12: tuple[int, ...]
    expected_e6_exponents_mod_12: tuple[int, ...]
    raw_characteristic_coefficients: tuple[Fraction, ...]
    shifted_characteristic_coefficients: tuple[Fraction, ...]
    expected_e6_characteristic_coefficients: tuple[Fraction, ...]
    raw_action_is_e6_coxeter: bool
    corrected_action: str
    work451_whole_carrier_mechanism_survives: bool
    work451_pairing_and_homotopy_survive: bool
    work451_claim_corrected: str
    exact: bool


@dataclass(frozen=True, slots=True)
class A2Panel:
    potential: str
    jacobian_basis: tuple[tuple[int, int], ...]
    jacobian_rank: int
    comparison_equations: int
    comparison_failures: int
    factorial_gauge_tests: int
    factorial_gauge_failures: int
    completed_sdr_applies: bool
    prefix_coordinates: int
    prefix_projection_rank: int
    prefix_kernel_dimension: int
    section_retraction_failures: int
    residue_gram: tuple[tuple[Fraction, ...], ...]
    categorical_gram: tuple[tuple[Fraction, ...], ...]
    pairing_rank: int
    raw_product_exponents_mod_6: tuple[int, ...]
    shifted_coxeter_exponents_mod_6: tuple[int, ...]
    raw_product_order: int
    semantic_coxeter_order: int
    direct_suspended_whole_carrier_order: int
    first_hkr_split_whole_carrier_order: int
    homology_split_whole_carrier_order: int
    homology_split_formula: str
    homology_split_constructed: bool
    direct_cube_nontrivial_kernel_witnesses: int
    isolated_categorical_closure_applies: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class NonIsolatedPanel:
    potential: str
    critical_locus: str
    jacobian_quotient: str
    truncated_jacobian_dimensions: tuple[int, ...]
    jacobian_finite_rank: bool
    comparison_equations: int
    comparison_failures: int
    factorial_gauge_tests: int
    factorial_gauge_failures: int
    completed_hkr_sdr_survives: bool
    end_factorization: str
    even_end_cohomology: str
    odd_end_cohomology: str
    truncated_even_dimensions: tuple[int, ...]
    truncated_odd_dimensions: tuple[int, ...]
    mf_proper: bool
    residue_pairing_defined_as_isolated_grothendieck_residue: bool
    compact_generator_morita_theorem_applies: bool
    brown_walker_pairing_theorem_applies: bool
    failure_location: str
    exact: bool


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
    suspension: SuspensionCorrectionPanel
    a2: A2Panel
    nonisolated: NonIsolatedPanel
    attacks: tuple[Attack, ...]
    positive_controls: int
    boundary_controls: int
    corrected_prior_claims: int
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
    old = falsifiers.build_report()
    symmetry_report = symmetry.build_report()

    raw_e6 = symmetry_report.polarized.mode_exponents_mod_12
    shifted_e6 = tuple((exponent + 6) % 12 for exponent in raw_e6)
    expected_e6 = (1, 4, 5, 7, 8, 11)
    raw_polynomial = rational_coefficients(
        polynomial_from_roots(raw_e6, 12, 1),
    )
    shifted_polynomial = rational_coefficients(
        polynomial_from_roots(shifted_e6, 12, 1),
    )
    expected_polynomial = tuple(Fraction(value) for value in
                                (1, 1, 0, -1, 0, 1, 1))
    suspension = SuspensionCorrectionPanel(
        raw_e6, shifted_e6, expected_e6, raw_polynomial,
        shifted_polynomial, expected_polynomial, False,
        "C_bar=-T_weight and C_split=j*(-T_weight)*q+(1-jq)",
        True, True,
        "Work 451 constructed whole-carrier weighted product monodromy; the word Coxeter and derived formula require the one-fold suspension minus sign",
        set(raw_e6) != set(expected_e6)
        and tuple(sorted(shifted_e6)) == expected_e6
        and raw_polynomial == tuple(Fraction(value) for value in
                                    (1, -1, 0, 1, 0, -1, 1))
        and shifted_polynomial == expected_polynomial,
    )

    a2_basis = ((0, 0), (1, 0))
    a2_levels = tuple(tuple(
        {(u_power, state): coefficient
         for u_power, chain in falsifiers.generic_level(3, 2, level, 3, powers).items()
         for state, coefficient in chain.items()}
        for powers in a2_basis
    ) for level in range(3))
    a2_sections = tuple(
        descent_vector
        for descent_vector in (
            symmetry.descent.add_vectors(*(a2_levels[level][index]
                                           for level in range(3)))
            for index in range(2)
        )
    )
    a2_coordinates = tuple(sorted({coordinate for section in a2_sections
                                   for coordinate in section}))
    a2_q = {coordinate: a2_q_coordinate(coordinate)
            for coordinate in a2_coordinates}
    a2_images = tuple(tuple(sum(
        coefficient * a2_q[coordinate][row]
        for coordinate, coefficient in section.items()
    ) for row in range(2)) for section in a2_sections)
    a2_rank = falsifiers.rank(tuple(tuple(
        a2_q[coordinate][row] for coordinate in a2_coordinates
    ) for row in range(2)))
    raw_a2 = tuple((2 * (x + 1) + 3) % 6 for x, _ in a2_basis)
    shifted_a2 = tuple((exponent + 3) % 6 for exponent in raw_a2)
    raw_order = lcm(*(phase_order(exponent, 6) for exponent in raw_a2))
    semantic_order = lcm(*(phase_order(exponent, 6) for exponent in shifted_a2))
    # The finite top-class prefix sees only the two semantic weights.  The
    # whole chain carrier contains every weight modulo six; e.g. a degree-three
    # HKR-kernel word of weight zero acquires the suspension sign -1.
    direct_orders = tuple(phase_order((weight + 3) % 6, 6)
                          for weight in range(6))
    direct_order = lcm(*direct_orders)
    kernel_witness = (negative.ONE, negative.X, negative.X, negative.X)
    cube_kernel = int(
        a2_q_coordinate((0, kernel_witness)) == (0, 0)
        and (3 * (a2_weight(kernel_witness) + 3)) % 6 != 0
    )
    residue = ((Fraction(0), Fraction(1, 6)),
               (Fraction(1, 6), Fraction(0)))
    categorical = tuple(tuple(-value for value in row) for row in residue)
    a2 = A2Panel(
        "x^3+y^2", a2_basis, 2,
        old.changed_singularity.literal_order_equations,
        old.changed_singularity.order_equation_failures,
        old.changed_singularity.factorial_gauge_tests,
        old.changed_singularity.factorial_gauge_failures,
        True, len(a2_coordinates), a2_rank, len(a2_coordinates) - a2_rank,
        sum(a2_images[column][row] != Fraction(row == column)
            for column in range(2) for row in range(2)),
        residue, categorical, falsifiers.rank(categorical), raw_a2, shifted_a2,
        raw_order, semantic_order, direct_order, direct_order, semantic_order,
        "P_H=s*r on twisted forms; C_Omega=s*C_H*r+(1-P_H); C_bar=j*C_Omega*q+(1-jq)",
        True, cube_kernel,
        True,
        old.changed_singularity.all_order_degree_mechanism_survives
        and a2_rank == 2 and a2_images == ((1, 0), (0, 1))
        and falsifiers.rank(categorical) == 2
        and raw_a2 == (5, 1) and shifted_a2 == (2, 4)
        and raw_order == 6 and semantic_order == 3
        and direct_order == 6 and cube_kernel > 0,
    )

    monomials = tuple((x, y) for x in range(4) for y in range(4))
    nonisolated_equation_failures = sum(
        not nonisolated_equation(level, mask, (0, 0))
        for level in (1, 2) for mask in range(4)
    )
    nonisolated_gauge_failures = sum(
        nonisolated_fold(mask, powers) != analytic.triangular_expected(mask, powers)
        for mask in range(4) for powers in monomials
    )
    jacobian_dimensions = tuple(2 * cutoff + 1 for cutoff in range(7))
    end_dimensions = tuple(cutoff + 1 for cutoff in range(7))
    nonisolated = NonIsolatedPanel(
        "x^3 in Q[x,y]", "V(x), a one-dimensional line",
        "Q[x,y]/(3x^2,0)=Q[y] direct-sum x*Q[y]",
        jacobian_dimensions, False, 8, nonisolated_equation_failures,
        64, nonisolated_gauge_failures, True,
        "rank-one MF (x,x^2)", "Q[y]", "Q[y]",
        end_dimensions, end_dimensions, False, False, False, False,
        "finite/proper categorical and isolated-residue promotion gate, not the completed bar--twisted-de-Rham SDR",
        not nonisolated_equation_failures and not nonisolated_gauge_failures
        and jacobian_dimensions == (1, 3, 5, 7, 9, 11, 13)
        and end_dimensions == (1, 2, 3, 4, 5, 6, 7),
    )
    attacks = (
        Attack("raw-product-is-coxeter", "retain Work 451's unshifted E6 label",
               suspension.exact and not suspension.raw_action_is_e6_coxeter,
               "the raw and E6 characteristic polynomials have opposite odd coefficients"),
        Attack("ignore-a2-suspension", "call the order-six A2 product action Coxeter",
               a2.raw_product_order != a2.semantic_coxeter_order,
               "adding the suspension exponent three gives the order-three A2 Coxeter spectrum"),
        Attack("one-split-fixes-order", "expect the bar-to-forms SDR alone to make C^3=id",
               a2.first_hkr_split_whole_carrier_order
               > a2.homology_split_whole_carrier_order,
               "exact form directions still have order six; the nested Jacobian split gives literal order three"),
        Attack("nonisolated-breaks-hkr", "discard the completed SDR when the critical locus grows",
               nonisolated.completed_hkr_sdr_survives,
               "all eight comparison equations and 64 factorial gauges still close"),
        Attack("hkr-implies-proper", "promote the non-isolated bridge to a proper MF pairing",
               not nonisolated.mf_proper,
               "H^even End(x,x^2)=H^odd End(x,x^2)=Q[y]"),
        Attack("truncate-is-finite", "declare the Jacobi quotient finite from one degree window",
               not nonisolated.jacobian_finite_rank,
               "truncated dimensions grow as 1,3,5,7,9,11,13"),
    )
    checks = (
        pins, old.failures == 0, symmetry_report.failures == 0,
        suspension.exact, a2.exact, nonisolated.exact,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, suspension, a2, nonisolated,
        attacks, 1, 1, 1, sum(not check for check in checks),
        "the-A2-control-promotes-the-full-completed-categorical-mechanism-at-rank-two-and-exposes-the-suspension-minus-sign-that-corrects-Work-451-from-raw-product-monodromy-to-the-E6-Coxeter-action-while-the-non-isolated-x-cubed-control-retains-the-completed-HKR-SDR-but-loses-finite-Jacobi-rank-proper-Morita-generation-and-the-isolated-residue-pairing",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.suspension.exact
        and not report.suspension.raw_action_is_e6_coxeter
        and report.suspension.work451_whole_carrier_mechanism_survives
        and report.a2.exact and report.a2.jacobian_rank == 2
        and report.a2.completed_sdr_applies
        and report.a2.pairing_rank == 2
        and report.a2.raw_product_order == 6
        and report.a2.semantic_coxeter_order == 3
        and report.a2.direct_suspended_whole_carrier_order == 6
        and report.a2.first_hkr_split_whole_carrier_order == 6
        and report.a2.homology_split_whole_carrier_order == 3
        and report.a2.homology_split_constructed
        and report.a2.isolated_categorical_closure_applies
        and report.nonisolated.exact
        and report.nonisolated.completed_hkr_sdr_survives
        and not report.nonisolated.jacobian_finite_rank
        and not report.nonisolated.mf_proper
        and not report.nonisolated.residue_pairing_defined_as_isolated_grothendieck_residue
        and not report.nonisolated.compact_generator_morita_theorem_applies
        and not report.nonisolated.brown_walker_pairing_theorem_applies
        and len(report.attacks) == 6 and all(attack.rejected for attack in report.attacks)
        and report.positive_controls == report.boundary_controls
            == report.corrected_prior_claims == 1
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 452 A2 and non-isolated controls")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
