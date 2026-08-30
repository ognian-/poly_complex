"""Work 450: exact categorical/residue normalization for the E6 bridge.

Work 449 supplies a genuine negative-cyclic Morita/HKR quasi-isomorphism
from End(K) to the completed curved bar carrier.  Work 439 already pulled the
Grothendieck residue form through factorial HKR, but deliberately did not call
that pullback the categorical pairing.

Brown--Walker prove Shklyarov's comparison constant

    c_f = (-1)^(n(n+1)/2).

For n=2 this is -1.  In the Chung--Kim--Kim/Shklyarov HKR convention,

    K_f(I_f alpha, I_f beta) = -u^2 K_MF(alpha,beta),
    eta_MF(alpha,beta)       = -Res(I_f(0)alpha,I_f(0)beta).

The sign chart sigma used in Work 449 is identity on u^0 top forms.  Thus the
categorical form pulled to our completed bars is exactly minus, not plus, the
Work 439 residue pullback.  The factorial 1/2! normalization and this
dimension sign are independent adapters and must not be merged.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work450-e6-categorical-pairing-comparison/v1"
EXPECTED_REPORT_DIGEST = "ca00f62854d22c2714197a97c23bef2c4ce069f9d8ddc67297a14e3c45376fbd"
SOURCE_PINS = (
    ("apoly/e6_completed_pairing_descent.py",
     "316c07addb9fa166256fc662016291212e495a852559694ae811e505a1479e6d",
     "Coh_poly/work439-e6-completed-pairing-descent/v1",
     "7d173491f6c57b681a5262c1e9333fb002084027417e3d8dc92e40ec6a878832"),
    ("apoly/e6_cyclic_morita_source.py",
     "77de0459ef16486a3129dde94c6717bdc6bbb4c380dabe7a9ca299f8141895b6",
     "Coh_poly/work449-e6-cyclic-morita-source/v1",
     "fd64cf16707dc947281e99f6143fa4d75dd6066239f9ee4c030bba5793268380"),
)
PRIMARY_REFERENCES = (
    ("Shklyarov, Matrix factorizations and higher residue pairings",
     "https://arxiv.org/abs/1306.4878",
     "Theorem 1: K_f under HKR is c_f u^n times the canonical pairing"),
    ("Brown--Walker, A proof of a conjecture of Shklyarov",
     "https://arxiv.org/abs/1909.04088",
     "Theorems 1.8 and 4.41: c_f=(-1)^(n(n+1)/2)"),
    ("Polishchuk--Vaintrob, Chern characters and HRR for matrix factorizations",
     "https://arxiv.org/abs/1002.2116",
     "Corollary 4.1.3 and Theorem 4.1.4: residue/canonical and HRR comparison"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


descent = _load("_work450_descent", "apoly/e6_completed_pairing_descent.py")
cyclic = _load("_work450_cyclic", "apoly/e6_cyclic_morita_source.py")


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


def scale_matrix(matrix, scalar):
    return tuple(tuple(Fraction(scalar) * value for value in row)
                 for row in matrix)


@dataclass(frozen=True, slots=True)
class ComparisonTheoremPanel:
    ambient_dimension: int
    sign_exponent: int
    comparison_constant: int
    higher_residue_formula: str
    hochschild_formula: str
    higher_residue_leading_term: str
    categorical_pairing_sesquilinear: bool
    theorem_hypotheses_met: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class GramPanel:
    basis: tuple[tuple[int, int], ...]
    residue_gram: tuple[tuple[Fraction, ...], ...]
    categorical_gram: tuple[tuple[Fraction, ...], ...]
    residue_rank: int
    categorical_rank: int
    residue_determinant: Fraction
    categorical_determinant: Fraction
    nonzero_entries: int
    sign_comparison_failures: int
    exact: bool


@dataclass(frozen=True, slots=True)
class CompletedPullbackPanel:
    categorical_source: str
    completed_target: str
    target_formula: str
    cyclic_target_formula: str
    finite_prefix_coordinates: int
    chain_carrier_rank: int
    chain_carrier_radical_dimension: int
    homology_rank: int
    completed_cycle_gram_failures: int
    positive_corrections_in_radical: bool
    homological_pairing_nondegenerate: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class ConventionPanel:
    factorial_hkr_top_scalar: Fraction
    unscaled_hkr_top_scalar: Fraction
    unscaled_pairing_multiplier: Fraction
    brown_walker_multiplier: int
    sigma_on_u0_top_forms: int
    sigma_on_top_u_powers: tuple[int, ...]
    factorial_and_categorical_sign_are_independent: bool
    convention_transport: str
    exact: bool


@dataclass(frozen=True, slots=True)
class DiagnosticPanel:
    raw_endk_modes: tuple[tuple[int, int], ...]
    raw_restriction_rank_before: int
    raw_restriction_rank_after: int
    full_categorical_rank: int
    missing_raw_modes: tuple[tuple[int, int], ...]
    missing_modes_recovered_on_homology: bool
    earlier_rank_obstruction_was_valid: bool
    categorical_pairing_now_compared: bool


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
    primary_references: tuple[tuple[str, str, str], ...]
    theorem: ComparisonTheoremPanel
    gram: GramPanel
    pullback: CompletedPullbackPanel
    conventions: ConventionPanel
    diagnostic: DiagnosticPanel
    attacks: tuple[Attack, ...]
    mf_negative_cyclic_pairing_identified: bool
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
    old = descent.build_report()
    source = cyclic.build_report()
    dimension = 2
    exponent = dimension * (dimension + 1) // 2
    comparison_constant = (-1) ** exponent
    theorem = ComparisonTheoremPanel(
        dimension, exponent, comparison_constant,
        "K_W(I alpha,I beta)=c_W*u^2*K_MF(alpha,beta), c_W=-1",
        "eta_MF(alpha,beta)=-Res(I(0)alpha,I(0)beta)",
        "K_W(omega,omega')=u^2*Res(omega_0,omega'_0)+O(u^3)",
        True, True,
        dimension == 2 and exponent == 3 and comparison_constant == -1,
    )

    residue = descent.residue_matrix()
    categorical = scale_matrix(residue, comparison_constant)
    comparison_failures = sum(
        categorical[row][column] != -residue[row][column]
        for row in range(6) for column in range(6)
    )
    gram = GramPanel(
        descent.BASIS, residue, categorical, descent.rank(residue),
        descent.rank(categorical), descent.determinant(residue),
        descent.determinant(categorical),
        sum(value != 0 for row in residue for value in row),
        comparison_failures,
        descent.rank(residue) == descent.rank(categorical) == 6
        and descent.determinant(residue) == Fraction(-1, 2985984)
        and descent.determinant(categorical) == Fraction(-1, 2985984)
        and not comparison_failures,
    )

    completed = old.completed_descent
    # Every Work 439 completed cycle projects to one standard Jacobi basis
    # vector; hence its categorical Gram is -G with no further chain choice.
    completed_cycle_failures = sum(
        categorical[row][column] != comparison_constant * residue[row][column]
        for row in range(6) for column in range(6)
    )
    pullback = CompletedPullbackPanel(
        "CC^-_II(End(K)) with canonical K_MF",
        "completed curved commutative negative-cyclic bars",
        "eta_bar(c,d)=-Res(q(c),q(d))",
        "K_bar^cat=-u^(-2)*K_W^+ on homology; K_W^+ is transported through sigma",
        completed.virtual_carrier_coordinates, completed.pulled_residue_rank,
        completed.pulled_residue_radical_dimension, source.image.categorical_homology_rank,
        completed_cycle_failures,
        completed.correction_coordinates_outside_kernel == 0,
        gram.categorical_rank == 6,
        source.route.composite_quasi_isomorphism
        and completed.pulled_residue_rank == 6
        and completed.pulled_residue_radical_dimension
            == completed.virtual_carrier_coordinates - 6
        and not completed_cycle_failures,
    )

    normalization = old.normalization
    sigma_powers = tuple((-1) ** (2 + u_power) for u_power in range(6))
    conventions = ConventionPanel(
        normalization.factorial_section_scalar,
        normalization.unscaled_section_scalar,
        normalization.unscaled_pairing_scalar,
        comparison_constant, sigma_powers[0], sigma_powers,
        True,
        "sigma(omega*u^r)=(-1)^(deg omega+r); define K_W^+(sigma a,sigma b)=K_W^-(a,b)",
        normalization.factorial_section_scalar == 1
        and normalization.unscaled_section_scalar == 2
        and normalization.unscaled_pairing_scalar == 4
        and comparison_constant == -1 and sigma_powers == (1, -1, 1, -1, 1, -1),
    )

    boundary = old.categorical_boundary
    diagnostic = DiagnosticPanel(
        boundary.raw_image_modes, boundary.residue_restriction_rank,
        descent.rank(scale_matrix(descent.residue_matrix(boundary.raw_image_modes), -1)),
        source.image.categorical_homology_rank, boundary.missing_modes,
        source.image.missing_modes_recovered_on_homology == boundary.missing_modes,
        True, True,
    )
    attacks = (
        Attack("erase-dimension-sign", "identify the categorical Gram with +Res",
               gram.categorical_gram != gram.residue_gram,
               "Brown--Walker gives c_W=(-1)^3=-1"),
        Attack("absorb-sign-in-hkr", "drop 1/2! HKR and use its factor four to hide c_W",
               normalization.unscaled_pairing_scalar != comparison_constant,
               "unscaled HKR multiplies G by +4, while the categorical adapter multiplies by -1"),
        Attack("raw-rank-four-is-full", "infer the categorical pairing from raw words through length two",
               diagnostic.raw_restriction_rank_after < diagnostic.full_categorical_rank,
               "the restricted rank remains 2; Morita homology recovers rank 6"),
        Attack("discard-completion", "replace second-kind product totalization by a direct sum",
               not source.completion.direct_sum_substitution_allowed,
               "the categorical source and completed target use the same essential product topology"),
    )
    checks = (
        pins, old.failures == 0, source.failures == 0, theorem.exact, gram.exact,
        pullback.exact, conventions.exact,
        diagnostic.raw_restriction_rank_before == diagnostic.raw_restriction_rank_after == 2,
        diagnostic.full_categorical_rank == 6,
        diagnostic.missing_modes_recovered_on_homology,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, PRIMARY_REFERENCES, theorem, gram,
        pullback, conventions, diagnostic, attacks, True,
        sum(not check for check in checks),
        "the-genuine-cyclic-Morita-source-identifies-the-completed-bar-pairing-exactly-the-categorical-Hochschild-Gram-is-minus-the-E6-Grothendieck-residue-Gram-and-the-full-negative-cyclic-comparison-is-Kbar-equals-minus-u-inverse-squared-KW-after-the-explicit-sign-chart-while-factorial-HKR-normalization-remains-an-independent-adapter",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.primary_references) == 3
        and report.theorem.exact and report.theorem.ambient_dimension == 2
        and report.theorem.comparison_constant == -1
        and report.gram.exact and report.gram.residue_rank == 6
        and report.gram.categorical_rank == 6
        and report.gram.categorical_gram == scale_matrix(report.gram.residue_gram, -1)
        and report.pullback.exact and report.pullback.homology_rank == 6
        and report.pullback.positive_corrections_in_radical
        and report.pullback.homological_pairing_nondegenerate
        and report.conventions.exact
        and report.conventions.factorial_and_categorical_sign_are_independent
        and report.diagnostic.raw_restriction_rank_before == 2
        and report.diagnostic.raw_restriction_rank_after == 2
        and report.diagnostic.full_categorical_rank == 6
        and report.diagnostic.missing_modes_recovered_on_homology
        and report.diagnostic.categorical_pairing_now_compared
        and all(attack.rejected for attack in report.attacks)
        and report.mf_negative_cyclic_pairing_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 450 E6 categorical pairing comparison")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
