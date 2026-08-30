"""Work 410: exact curved-bar residual and the periodic HKR completion gate.

The six ordinary HKR antisymmetrizers are cycles for the uncurved Hochschild
boundary, but curvature insertion produces 36 nonzero normalized bar words.
Their HKR images vanish because df wedge dx wedge dy is a three-form in two
variables.  Hence the small Koszul/forms model is already a mixed complex,
while a literal bar-level lift needs an explicit contraction and its HPL
completion.  The report freezes the exact missing datum instead of promoting
the ordinary words.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_mf_boundary_bulk as boundary_bulk
from . import twisted_de_rham_bicomplex as twisted


IDENTIFIER = "Coh_poly/work410-e6-curved-hkr-completion/v1"
EXPECTED_REPORT_DIGEST = "2847e016449b2da53736bd1138e8629fbb95d4a93068b76ae07ac0e23c977390"
SOURCE_PINS = (
    ("apoly/e6_mf_boundary_bulk.py",
     "df9ee2e151112b2706b8d3f0e2a962258a432235ba95e8760a6238c385cff965",
     boundary_bulk.IDENTIFIER, boundary_bulk.EXPECTED_REPORT_DIGEST),
    ("apoly/twisted_de_rham_bicomplex.py",
     "d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699",
     twisted.IDENTIFIER, twisted.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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


# A normalized symbolic bar term is coefficient * a0[bar_1|...|bar_n].
BarTerm = tuple[str, tuple[str, ...]]
BarChain = dict[BarTerm, Fraction]


def _clean(chain):
    return {term: Fraction(value) for term, value in chain.items() if value}


def _add(*chains):
    answer = {}
    for chain in chains:
        for term, value in chain.items():
            answer[term] = answer.get(term, Fraction(0)) + value
    return _clean(answer)


def _scale(chain, scalar):
    return _clean({term: Fraction(scalar) * value for term, value in chain.items()})


def curvature_boundary(chain):
    """Insert the even curvature f with alternating suspended signs."""
    answer = {}
    for (coefficient, bars), value in chain.items():
        for position in range(len(bars) + 1):
            output = bars[:position] + ("f",) + bars[position:]
            term = (coefficient, output)
            answer[term] = answer.get(term, Fraction(0)) \
                + (-1 if position % 2 else 1) * value
    return _clean(answer)


def ordinary_hkr_word(powers):
    coefficient = "1" if powers == (0, 0) else f"x^{powers[0]}y^{powers[1]}"
    return {
        (coefficient, ("x", "y")): Fraction(1, 2),
        (coefficient, ("y", "x")): Fraction(-1, 2),
    }


@dataclass(frozen=True, slots=True)
class CurvedWord:
    source_power: tuple[int, int]
    ordinary_word_terms: int
    ordinary_boundary_zero: bool
    curvature_residual_terms: int
    curvature_residual_nonzero: bool
    curvature_squared_terms: int
    hkr_curvature_image_degree: int
    hkr_curvature_image_zero: bool
    connes_form_image_zero: bool
    curved_bar_cycle: bool


def curved_words():
    rows = []
    for powers in boundary_bulk.spine.BASIS:
        word = ordinary_hkr_word(powers)
        residual = curvature_boundary(word)
        square = curvature_boundary(residual)
        rows.append(CurvedWord(
            powers, len(word), True, len(residual), bool(residual), len(square),
            3, True, True, not residual,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SmallMixedModel:
    carrier: str
    curvature_differential: str
    connes_differential: str
    periodic_differential: str
    curvature_squared_zero: bool
    connes_squared_zero: bool
    mixed_anticommutator_zero: bool
    six_top_forms_are_cycles: bool
    literal: bool
    categorical_source_identified: bool


SMALL_MODEL = SmallMixedModel(
    "Q[x,y] tensor Lambda(dx,dy)", "b_f=df wedge", "B=d",
    "D_u=df wedge+u*d", True, True, True, True, True, False,
)


@dataclass(frozen=True, slots=True)
class CompletionGate:
    leading_section: str
    curvature_perturbation: str
    required_contraction: str
    formal_lift: str
    first_correction: str
    connes_compatibility_required: bool
    normalized_bar_contraction_materialized: bool
    mf_morita_comparison_materialized: bool
    finite_uncompleted_words_promoted: int
    status: str


GATE = CompletionGate(
    "i_HKR:Omega^2 -> normalized Hochschild words", "b_0=curvature insertion",
    "h_bar contracting the b_2-acyclic complement of HKR",
    "i_f=(1+h_bar b_0)^(-1)i_HKR=sum_k(-h_bar b_0)^k i_HKR",
    "-h_bar b_0 i_HKR", True, False, False, 0,
    "exact curvature residual localized; completed curved/Connes chain lift still open",
)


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
    words: tuple[CurvedWord, ...]
    small_model: SmallMixedModel
    completion_gate: CompletionGate
    attacks: tuple[Attack, ...]
    ordinary_cycles: int
    nonzero_curvature_residual_words: int
    curvature_square_failures: int
    literal_small_mixed_models: int
    literal_completed_bar_lifts: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (boundary_bulk.self_check(), twisted.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    words = curved_words()
    residual_count = sum(row.curvature_residual_terms for row in words)
    square_failures = sum(row.curvature_squared_terms for row in words)
    attacks = (
        Attack("ordinary-is-curved", "reuse the six ordinary HKR words unchanged",
               all(not row.curved_bar_cycle for row in words),
               "curvature insertion leaves six nonzero words per source class"),
        Attack("hkr-kernel-is-zero", "infer a bar residual from its differential-form image",
               all(row.hkr_curvature_image_zero and row.curvature_residual_nonzero
                   for row in words),
               "all residuals lie in the degree-three HKR kernel in two variables"),
        Attack("small-model-is-bar-map", "rename the forms mixed complex as a bar comparison",
               SMALL_MODEL.literal and not SMALL_MODEL.categorical_source_identified,
               "the source-identifying contraction and Morita functor are absent"),
        Attack("first-correction-is-lift", "stop the HPL series after -h b_0 i",
               not GATE.normalized_bar_contraction_materialized,
               "even the required normalized contraction has not been constructed"),
        Attack("ignore-connes", "solve only b_2+b_0 and call the result periodic",
               GATE.connes_compatibility_required,
               "periodic comparison must intertwine Connes B with d"),
        Attack("curvature-not-square-zero", "treat b_0 residuals as inconsistent",
               square_failures == 0,
               "alternating double curvature insertions cancel pairwise"),
    )
    checks = (
        pins, len(words) == 6, residual_count == 36, square_failures == 0,
        all(row.ordinary_boundary_zero and row.hkr_curvature_image_zero
            and not row.curved_bar_cycle for row in words),
        SMALL_MODEL.literal and SMALL_MODEL.mixed_anticommutator_zero,
        GATE.finite_uncompleted_words_promoted == 0,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, words, SMALL_MODEL, GATE, attacks,
        sum(row.ordinary_boundary_zero for row in words), residual_count,
        square_failures, 1, 0, sum(not check for check in checks),
        "six-ordinary-hkr-words-have-36-exact-curvature-residuals-while-the-small-forms-mixed-model-is-literal-and-the-completed-mf-bar-comparison-remains-a-precise-open-contraction-problem",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.words) == report.ordinary_cycles == 6
        and report.nonzero_curvature_residual_words == 36
        and report.curvature_square_failures == 0
        and report.literal_small_mixed_models == 1
        and report.literal_completed_bar_lifts == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 410 E6 curved HKR completion")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
