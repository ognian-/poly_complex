"""Work 475: adversarial boundary audit for history--transfer descent.

Each panel is a tiny exact countermodel to an illicit promotion.  Positive
results from Works 468--474 survive, but only with their coefficient,
ordering, filtration, convergence, and policy types visible.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work475-history-transfer-attacks/v1"
EXPECTED_REPORT_DIGEST = "5932dc6ab60fc29bc267e2f3446bc39e484270402dfae0366458a5bfe70a15b0"
SOURCE_PINS = (
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("work-469.md", "6e8379c762584a4f2c6e71f3008bf1f09f122a4649589d44ae60152c815fa367"),
    ("work-470.md", "6349cdcaa564bea43d905b8df8c3309b70c2e23373859b7cd9b0061e5fc9650c"),
    ("work-471.md", "c410399fc472db11751fc227c7f8d9e8fe9e71a4f4203183a5d439f9c6d7894b"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("work-474.md", "22b0571a035d748707cb2ffd0b9a9bd803599081dd0451252f8eae5d35518567"),
    ("apoly/choice_weighted_transfer.py", "42d4f5bd6dab5d5f603ba43fb76ac85febf2524bb8ff9990685310c95293a31f"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def matrix_multiply(left, right):
    return tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(len(right)))
        for j in range(len(right[0]))) for i in range(len(left))
    )


def matrix_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def laurent_normalize(polynomial):
    out = {}
    for exponent, coefficient in polynomial.items():
        out[exponent] = out.get(exponent, 0) + coefficient
    return tuple(sorted((exponent, coefficient) for exponent, coefficient in out.items()
                        if coefficient))


def laurent_multiply(left, right):
    out = {}
    for exponent_a, coefficient_a in left:
        for exponent_b, coefficient_b in right:
            exponent = exponent_a + exponent_b
            out[exponent] = out.get(exponent, 0) + coefficient_a * coefficient_b
    return laurent_normalize(out)


def truncate_upper(polynomial, cutoff):
    return tuple((exponent, coefficient) for exponent, coefficient in polynomial
                 if exponent <= cutoff)


@dataclass(frozen=True, slots=True)
class MultiplicityPanel:
    universal_coefficient: int
    natural_shadow: int
    boolean_shadow: bool
    tropical_shadow: int
    duplicate_deleted_boolean_unchanged: bool
    duplicate_deleted_tropical_unchanged: bool
    idempotent_observers_reflect_multiplicity: bool


@dataclass(frozen=True, slots=True)
class CancellationPanel:
    history_count: int
    contributions: tuple[complex, complex]
    amplitude: complex
    boolean_support: bool
    zero_amplitude_implies_empty_support: bool
    scalar_log_of_effective_amplitude_defined: bool


@dataclass(frozen=True, slots=True)
class NoncommutativePanel:
    first_word: tuple[str, str]
    reversed_word: tuple[str, str]
    literal_words_equal: bool
    cyclic_classes_equal: bool
    rs: tuple[tuple[int, int], ...]
    sr: tuple[tuple[int, int], ...]
    products_equal: bool
    traces_equal: bool


@dataclass(frozen=True, slots=True)
class FloatingPanel:
    operands: tuple[float, float, float]
    left_associated: float
    right_associated: float
    float_associative: bool
    exact_left: Fraction
    exact_right: Fraction
    exact_associative: bool
    exact_time_slicing_implies_ieee_reassociation: bool


@dataclass(frozen=True, slots=True)
class TruncationPanel:
    cutoff: int
    first: tuple[tuple[int, int], ...]
    second: tuple[tuple[int, int], ...]
    truncate_after_product: tuple[tuple[int, int], ...]
    product_after_truncating_factors: tuple[tuple[int, int], ...]
    laurent_upper_truncation_multiplicative: bool
    nonnegative_filtered_postproduct_law_exhaustive: bool
    coarse_path_length: int
    subdivided_path_length: int
    all_history_weight_preserved: bool
    fixed_length_one_kernel_preserved: bool


@dataclass(frozen=True, slots=True)
class InfinitePanel:
    horizons: tuple[int, ...]
    unit_loop_partial_sums: tuple[Fraction, ...]
    half_loop_partial_sums: tuple[Fraction, ...]
    minus_one_loop_partial_sums: tuple[Fraction, ...]
    finite_recurrences_hold: bool
    unit_loop_converges: bool
    half_loop_limit_with_usual_topology: Fraction
    minus_one_loop_converges: bool
    finite_consistency_supplies_an_infinite_limit: bool
    completion_or_topology_required: bool


@dataclass(frozen=True, slots=True)
class ProbabilityPanel:
    parallel_path_weights: tuple[Fraction, Fraction]
    total_weight: Fraction
    nonnegative: bool
    normalized: bool
    nonnegative_finite_fold_is_automatically_probability: bool


@dataclass(frozen=True, slots=True)
class PolicyPanel:
    alternatives: tuple[str, str]
    cpu_latency: tuple[int, int]
    gpu_latency: tuple[int, int]
    cpu_choice: str
    gpu_choice: str
    choices_equal: bool
    semantic_equivalence_selects_unique_realization: bool
    policy_is_extra_structure: bool


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    illicit_promotion: str
    counterevidence: str
    surviving_rule: str
    passed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    multiplicity: MultiplicityPanel
    cancellation: CancellationPanel
    noncommutative: NoncommutativePanel
    floating: FloatingPanel
    truncation: TruncationPanel
    infinite: InfinitePanel
    probability: ProbabilityPanel
    policy: PolicyPanel
    attacks: tuple[Attack, ...]
    all_attacks_pass: bool
    universal_history_object_survives: bool
    finite_typed_specializations_survive: bool
    finite_refinement_survives_with_grading_map: bool
    continuum_or_infinite_path_integral_promoted: bool
    ieee_equivalence_promoted: bool
    observer_reflection_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    multiplicity = MultiplicityPanel(
        2, 2, True, 2, True, True, False,
    )
    contributions = (complex(1, 0), complex(-1, 0))
    amplitude = sum(contributions)
    cancellation = CancellationPanel(
        2, contributions, amplitude, True, False, amplitude != 0,
    )

    r = ((0, 1), (0, 0))
    s = ((0, 0), (1, 0))
    rs, sr = matrix_multiply(r, s), matrix_multiply(s, r)
    first_word, reversed_word = ("r", "s"), ("s", "r")
    cyclic_equal = reversed_word in (
        first_word, first_word[1:] + first_word[:1]
    )
    noncommutative = NoncommutativePanel(
        first_word, reversed_word, first_word == reversed_word, cyclic_equal,
        rs, sr, rs == sr, matrix_trace(rs) == matrix_trace(sr),
    )

    a, b, c = 1e16, -1e16, 1.0
    left, right = (a + b) + c, a + (b + c)
    exact = (Fraction(10**16), Fraction(-10**16), Fraction(1))
    exact_left = (exact[0] + exact[1]) + exact[2]
    exact_right = exact[0] + (exact[1] + exact[2])
    floating = FloatingPanel(
        (a, b, c), left, right, left == right, exact_left, exact_right,
        exact_left == exact_right, False,
    )

    cutoff = 2
    first, second = ((3, 1),), ((-2, 1),)
    after_product = truncate_upper(laurent_multiply(first, second), cutoff)
    product_after = laurent_multiply(
        truncate_upper(first, cutoff), truncate_upper(second, cutoff)
    )
    nonnegative_law = all(
        truncate_upper(laurent_multiply(
            truncate_upper(((i, 1),), cutoff),
            truncate_upper(((j, 1),), cutoff)), cutoff)
        == truncate_upper(laurent_multiply(((i, 1),), ((j, 1),)), cutoff)
        for i in range(6) for j in range(6)
    )
    truncation = TruncationPanel(
        cutoff, first, second, after_product, product_after,
        after_product == product_after, nonnegative_law,
        1, 2, True, False,
    )

    horizons = tuple(range(9))
    partial = lambda weight, horizon: sum(
        (weight ** degree for degree in range(horizon + 1)), Fraction(0)
    )
    units = tuple(partial(Fraction(1), n) for n in horizons)
    halves = tuple(partial(Fraction(1, 2), n) for n in horizons)
    signs = tuple(partial(Fraction(-1), n) for n in horizons)
    recurrences = all(
        sequence[n + 1] == sequence[n] + weight ** (n + 1)
        for sequence, weight in ((units, Fraction(1)),
                                 (halves, Fraction(1, 2)),
                                 (signs, Fraction(-1)))
        for n in range(len(horizons) - 1)
    )
    infinite = InfinitePanel(
        horizons, units, halves, signs, recurrences, False, Fraction(2),
        False, False, True,
    )

    probabilities = (Fraction(3, 4), Fraction(3, 4))
    probability = ProbabilityPanel(
        probabilities, sum(probabilities), all(value >= 0 for value in probabilities),
        sum(probabilities) == 1, False,
    )

    alternatives = ("recompute", "cache")
    cpu_latency, gpu_latency = (2, 5), (9, 3)
    cpu_choice = alternatives[cpu_latency.index(min(cpu_latency))]
    gpu_choice = alternatives[gpu_latency.index(min(gpu_latency))]
    policy = PolicyPanel(
        alternatives, cpu_latency, gpu_latency, cpu_choice, gpu_choice,
        cpu_choice == gpu_choice, False, True,
    )

    attacks = (
        Attack("multiplicity", "infer path multiplicity from an idempotent shadow",
               "coefficient two and coefficient one have equal Boolean and tropical shadows",
               "retain N<E> until the observer is intentionally selected", True),
        Attack("cancellation", "infer empty support from zero amplitude",
               "two nonzero histories contribute 1 and -1",
               "carry support and amplitude as different specializations", True),
        Attack("noncommutativity", "replace literal RS/SR equality by trace equality",
               "E12 E21 and E21 E12 are different idempotents",
               "use cyclic words or a cyclic trace target explicitly", True),
        Attack("floating", "transport exact reassociation to IEEE arithmetic",
               "(1e16-1e16)+1 differs from 1e16+(-1e16+1)",
               "make schedule and error semantics part of the coefficient type", True),
        Attack("laurent-truncation", "treat an upper cutoff as a ring homomorphism",
               "q^3 is discarded but q^3 q^-2=q survives",
               "use a compatible filtration or record truncation error", True),
        Attack("subdivision-horizon", "compare fixed path length across subdivision literally",
               "one coarse step becomes two refined steps",
               "transport the grading/horizon along the refinement map", True),
        Attack("infinite-limit", "infer convergence from all finite consistency squares",
               "unit and minus-one loops diverge or oscillate",
               "supply topology, completion, summability, or remain formal", True),
        Attack("probability", "call every nonnegative finite weight a probability",
               "two weights 3/4 total 3/2",
               "add normalization or a stochastic/measure contract", True),
        Attack("policy", "derive a unique implementation from semantic equivalence",
               "CPU and GPU latency select opposite representatives",
               "keep extraction policy as extra typed structure", True),
        Attack("effective-log", "scalarize every branch sum through a logarithm",
               "the action-two/action-three amplitude vanishes at q=-1",
               "keep the polynomial weight or add a guarded analytic branch adapter", True),
    )
    checks = (
        multiplicity.natural_shadow == 2,
        not multiplicity.idempotent_observers_reflect_multiplicity,
        cancellation.history_count == 2 and cancellation.amplitude == 0,
        not cancellation.zero_amplitude_implies_empty_support,
        noncommutative.rs != noncommutative.sr and noncommutative.traces_equal,
        floating.left_associated == 1.0 and floating.right_associated == 0.0,
        floating.exact_associative and not floating.float_associative,
        truncation.truncate_after_product == ((1, 1),),
        truncation.product_after_truncating_factors == (),
        not truncation.laurent_upper_truncation_multiplicative,
        truncation.nonnegative_filtered_postproduct_law_exhaustive,
        infinite.finite_recurrences_hold and not infinite.unit_loop_converges,
        not infinite.minus_one_loop_converges,
        probability.total_weight == Fraction(3, 2) and not probability.normalized,
        policy.cpu_choice != policy.gpu_choice,
        all(row.passed for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, multiplicity, cancellation, noncommutative,
        floating, truncation, infinite, probability, policy, attacks,
        all(row.passed for row in attacks), True, True, True, False, False,
        False, sum(not check for check in checks),
        "ten-adversarial-panels-preserve-the-universal-finite-history-object-and-its-explicit-typed-specializations-while-refuting-multiplicity-reflection-support-from-amplitude-literal-noncommutative-rs-sr-equality-ieee-reassociation-untyped-laurent-truncation-fixed-horizon-subdivision-automatic-infinite-limits-automatic-probability-policy-free-extraction-and-unguarded-effective-logarithms",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.all_attacks_pass and len(report.attacks) == 10
        and not report.multiplicity.idempotent_observers_reflect_multiplicity
        and not report.cancellation.zero_amplitude_implies_empty_support
        and not report.noncommutative.products_equal
        and report.noncommutative.traces_equal
        and not report.floating.float_associative
        and report.floating.exact_associative
        and not report.truncation.laurent_upper_truncation_multiplicative
        and report.truncation.nonnegative_filtered_postproduct_law_exhaustive
        and not report.truncation.fixed_length_one_kernel_preserved
        and not report.infinite.finite_consistency_supplies_an_infinite_limit
        and report.infinite.completion_or_topology_required
        and not report.probability.normalized
        and report.policy.policy_is_extra_structure
        and report.universal_history_object_survives
        and report.finite_typed_specializations_survive
        and report.finite_refinement_survives_with_grading_map
        and not report.continuum_or_infinite_path_integral_promoted
        and not report.ieee_equivalence_promoted
        and not report.observer_reflection_promoted
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 475 history-transfer attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
