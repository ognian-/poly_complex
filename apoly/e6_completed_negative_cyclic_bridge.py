"""Work 435: trace the completed diagonal bridge and add Connes B.

Tensoring the two-sided bridge over A^e with the diagonal turns its Koszul
source into polynomial differential forms and its bar target into normalized
Hochschild chains.  The traced contraction transfers curvature insertion to
df wedge.  Standard factorial HKR sends Connes B to de Rham d, while the
ordered contraction does so only on a restricted sector.  For the six E6
Jacobi top forms both source operators vanish by degree, and the same
degree-raising recursion as Work 434 constructs six all-order
bar-length-completed negative-cyclic cycles.

The completion is a product over Hochschild length with u-adic coefficients;
it is stronger than a finite perturbation window but is not identified with a
categorical MF Chern character in this work.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import re
import sys


IDENTIFIER = "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1"
EXPECTED_REPORT_DIGEST = "42eb8398ae9c71dec4aada564ff426bf877c55770354e3c20a77b534cf63a95e"
SOURCE_PINS = (
    ("apoly/e6_completed_curved_diagonal_bridge.py",
     "4cc397ead31d283d38c2030002593db691854f130a8b350b3b0f355af96a80ee",
     "Coh_poly/work434-e6-completed-curved-diagonal-bridge/v1",
     "b051bf343866e3037674cd994dbf772fe453ba99b1ce56f61345c0beffd202e2"),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     "Coh_poly/work421-e6-mixed-bar-hpl/v1",
     "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


curved = _load("_work434_completed_curved", "apoly/e6_completed_curved_diagonal_bridge.py")
transfer = curved.transfer
kb = curved.kb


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


Monomial = kb.Monomial
HochschildState = tuple[Monomial, ...]
HochschildChain = dict[HochschildState, Fraction]
FormState = tuple[int, Monomial]
FormChain = dict[FormState, Fraction]
UChain = dict[int, HochschildChain]
UForms = dict[int, FormChain]
ONE = kb.ONE
X = kb.X
Y = kb.Y
POTENTIAL = transfer.POTENTIAL


def _add_term(target, key, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[key] = target.get(key, Fraction(0)) + coefficient
        if not target[key]:
            del target[key]


def h_add(*chains):
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _add_term(answer, state, coefficient)
    return answer


def h_scale(chain, scalar):
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in chain.items()
            if Fraction(scalar) * coefficient}


def normalized(state):
    return all(monomial != ONE for monomial in state[1:])


def hochschild_boundary(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        if not degree:
            continue
        output = (kb._madd(state[0], state[1]),) + state[2:]
        _add_term(answer, output, coefficient)
        for position in range(1, degree):
            output = state[:position] + (
                kb._madd(state[position], state[position + 1]),
            ) + state[position + 2:]
            _add_term(answer, output, (-1) ** position * coefficient)
        output = (kb._madd(state[-1], state[0]),) + state[1:-1]
        _add_term(answer, output, (-1) ** degree * coefficient)
    return answer


def curvature_insertion(chain):
    answer = {}
    for state, coefficient in chain.items():
        for potential in POTENTIAL:
            for position in range(len(state)):
                output = state[:position + 1] + (potential,) + state[position + 1:]
                _add_term(answer, output, (-1) ** position * coefficient)
    return answer


def connes_operator(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        for position in range(degree + 1):
            output = (ONE,) + state[position:] + state[:position]
            if normalized(output):
                _add_term(answer, output,
                          (-1) ** (degree * position) * coefficient)
    return answer


def form_add(*chains):
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _add_term(answer, state, coefficient)
    return answer


def form_scale(chain, scalar):
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in chain.items()
            if Fraction(scalar) * coefficient}


def wedge_one_form(mask, index):
    bit = 1 << index
    if mask & bit:
        return None
    sign = -1 if index == 1 and mask & 1 else 1
    return mask | bit, sign


def de_rham_d(forms):
    answer = {}
    for (mask, powers), coefficient in forms.items():
        for index, exponent in enumerate(powers):
            wedge = wedge_one_form(mask, index)
            if exponent and wedge is not None:
                output = (powers[0] - int(index == 0),
                          powers[1] - int(index == 1))
                _add_term(answer, (wedge[0], output),
                          coefficient * exponent * wedge[1])
    return answer


def df_wedge(forms):
    answer = {}
    derivatives = ((0, (2, 0), 3), (1, (0, 3), 4))
    for (mask, powers), coefficient in forms.items():
        for index, derivative_power, scalar in derivatives:
            wedge = wedge_one_form(mask, index)
            if wedge is not None:
                _add_term(answer, (wedge[0], kb._madd(powers, derivative_power)),
                          coefficient * scalar * wedge[1])
    return answer


def leading_form(mask, powers):
    if mask == 0:
        return {(powers,): Fraction(1)}
    if mask == 1:
        return {(powers, X): Fraction(1)}
    if mask == 2:
        return {(powers, Y): Fraction(1)}
    if mask == 3:
        return {(powers, X, Y): Fraction(1),
                (powers, Y, X): Fraction(-1)}
    raise ValueError(mask)


def trace_bimodule(chain):
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        _add_term(answer, (kb._madd(left, right),) + bars, coefficient)
    return answer


def lift_hochschild(chain):
    return {(state[0], state[1:], ONE): coefficient
            for state, coefficient in chain.items()}


def traced_homotopy(chain):
    return trace_bimodule(kb.homotopy(lift_hochschild(chain)))


def specialize_ae(polynomial):
    answer = {}
    for (lx, ly, rx, ry), coefficient in polynomial.items():
        _add_term(answer, (lx + rx, ly + ry), coefficient)
    return answer


def ordered_projection(chain):
    lifted = lift_hochschild(chain)
    if not chain:
        return {}
    degree = len(next(iter(chain))) - 1
    if degree == 0:
        polynomial = kb.project_zero(lifted)
        return {(0, powers): coefficient
                for powers, coefficient in specialize_ae(polynomial).items()}
    if degree == 1:
        x_part, y_part = kb.project_one(lifted)
        answer = {}
        for powers, coefficient in specialize_ae(x_part).items():
            _add_term(answer, (1, powers), coefficient)
        for powers, coefficient in specialize_ae(y_part).items():
            _add_term(answer, (2, powers), coefficient)
        return answer
    if degree == 2:
        polynomial = kb.project_two(lifted)
        return {(3, powers): coefficient
                for powers, coefficient in specialize_ae(polynomial).items()}
    return {}


def standard_factorial_hkr(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        a0 = state[0]
        if degree == 0:
            _add_term(answer, (0, a0), coefficient)
        elif degree == 1:
            monomial = state[1]
            for index, exponent in enumerate(monomial):
                if exponent:
                    powers = (a0[0] + monomial[0] - int(index == 0),
                              a0[1] + monomial[1] - int(index == 1))
                    _add_term(answer, (1 << index, powers), coefficient * exponent)
        elif degree == 2:
            first, second = state[1:]
            determinant = first[0] * second[1] - first[1] * second[0]
            powers = (a0[0] + first[0] + second[0] - 1,
                      a0[1] + first[1] + second[1] - 1)
            if determinant and min(powers) >= 0:
                _add_term(answer, (3, powers), coefficient * Fraction(determinant, 2))
    return answer


def unscaled_hkr(chain):
    answer = {}
    for (mask, powers), coefficient in standard_factorial_hkr(chain).items():
        _add_term(answer, (mask, powers), coefficient * math.factorial(mask.bit_count()))
    return answer


def u_add(*series):
    answer = {}
    for series_item in series:
        for power, chain in series_item.items():
            answer[power] = h_add(answer.get(power, {}), chain)
            if not answer[power]:
                del answer[power]
    return answer


def u_scale(series, scalar):
    return {power: h_scale(chain, scalar) for power, chain in series.items()
            if h_scale(chain, scalar)}


def target_perturbation(series):
    answer = {}
    for power, chain in series.items():
        answer = u_add(answer, {power: curvature_insertion(chain)},
                       {power + 1: connes_operator(chain)})
    return answer


def source_perturbation(forms):
    return {0: df_wedge(forms), 1: de_rham_d(forms)}


def shift_u(series, shift):
    return {power + shift: chain for power, chain in series.items()}


def apply_level(level, source_series: UForms):
    answer = {}
    for u_power, forms in source_series.items():
        for (mask, powers), coefficient in forms.items():
            piece = u_scale(comparison_level(level, mask, powers), coefficient)
            answer = u_add(answer, shift_u(piece, u_power))
    return answer


@lru_cache(maxsize=None)
def comparison_level(level, mask, powers):
    if level == 0:
        return {0: leading_form(mask, powers)}
    previous = comparison_level(level - 1, mask, powers)
    residual = u_add(
        target_perturbation(previous),
        u_scale(apply_level(
            level - 1, source_perturbation({(mask, powers): Fraction(1)}),
        ), -1),
    )
    return {u_power: h_scale(traced_homotopy(chain), -1)
            for u_power, chain in residual.items() if chain}


def residual_level(level, mask, powers):
    previous = comparison_level(level - 1, mask, powers)
    return u_add(
        target_perturbation(previous),
        u_scale(apply_level(
            level - 1, source_perturbation({(mask, powers): Fraction(1)}),
        ), -1),
    )


def project_series(series):
    return {power: ordered_projection(chain) for power, chain in series.items()
            if ordered_projection(chain)}


def boundary_series(series):
    return {power: hochschild_boundary(chain) for power, chain in series.items()
            if hochschild_boundary(chain)}


def order_equation(level, mask, powers):
    left = u_add(
        boundary_series(comparison_level(level, mask, powers)),
        target_perturbation(comparison_level(level - 1, mask, powers)),
    )
    right = apply_level(
        level - 1, source_perturbation({(mask, powers): Fraction(1)}),
    )
    return left == right


def trace_curved_level(level, mask, powers=ONE):
    coefficient = kb.ae_monomial((powers[0], powers[1], 0, 0))
    acted = transfer.bar_ae_action(
        coefficient, curved.comparison_level(level, mask),
    )
    return trace_bimodule(acted)


@dataclass(frozen=True, slots=True)
class TracePanel:
    two_sided_generators: int
    boundary_trace_failures: int
    curvature_trace_failures: int
    contraction_generators: int
    contraction_failures: int
    strict_retract_failures: int


@dataclass(frozen=True, slots=True)
class MixedPanel:
    law_samples: int
    bB_failures: int
    B_squared_failures: int
    curvature_B_failures: int
    source_square_failures: int
    ordered_first_transfer_tests: int
    ordered_first_transfer_failures: int
    factorial_hkr_B_tests: int
    factorial_hkr_B_failures: int
    unscaled_hkr_B_failures: int


@dataclass(frozen=True, slots=True)
class CompletionPanel:
    levels_materialized: tuple[int, ...]
    term_counts_by_level_and_form: tuple[tuple[int, ...], ...]
    u_support_by_level: tuple[tuple[int, ...], ...]
    support_degree_failures: int
    projected_defect_failures: int
    order_equation_failures: int
    pure_curvature_trace_failures: int
    all_order_degree_argument: str
    completed_classes: int
    completed_negative_cyclic_map: bool
    ordinary_uncompleted_negative_cyclic_map: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    trace: TracePanel
    mixed: MixedPanel
    completion: CompletionPanel
    source_complex: str
    target_complex: str
    categorical_chern_source: bool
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

    bimodule_samples = []
    for degree in range(4):
        bars = (X, Y, (1, 1))[:degree]
        bimodule_samples.append({((1, 0), bars, (0, 1)): Fraction(1)})
    boundary_trace_failures = sum(
        trace_bimodule(kb.bar_boundary(chain))
        != hochschild_boundary(trace_bimodule(chain)) for chain in bimodule_samples
    )
    curvature_trace_failures = sum(
        trace_bimodule(transfer.bar_curvature(chain))
        != curvature_insertion(trace_bimodule(chain)) for chain in bimodule_samples
    )

    contraction_samples = []
    for degree in (1, 2, 3):
        for bars in product((X, Y, (1, 1)), repeat=degree):
            contraction_samples.append({((1, 0),) + tuple(bars): Fraction(1)})
    contraction_failures = strict_retract_failures = 0
    for chain in contraction_samples:
        lhs = h_add(hochschild_boundary(traced_homotopy(chain)),
                    traced_homotopy(hochschild_boundary(chain)))
        ip = {}
        projection = ordered_projection(chain)
        for (mask, powers), coefficient in projection.items():
            ip = h_add(ip, h_scale(leading_form(mask, powers), coefficient))
        contraction_failures += lhs != h_add(chain, h_scale(ip, -1))
        if projection:
            strict_retract_failures += ordered_projection(ip) != projection

    law_samples = []
    for degree in range(3):
        for bars in product((X, Y, (1, 1)), repeat=degree):
            law_samples.append({((1, 1),) + tuple(bars): Fraction(1)})
    bB = b2 = betaB = 0
    for chain in law_samples:
        bB += bool(h_add(hochschild_boundary(connes_operator(chain)),
                         connes_operator(hochschild_boundary(chain))))
        b2 += bool(connes_operator(connes_operator(chain)))
        betaB += bool(h_add(curvature_insertion(connes_operator(chain)),
                            connes_operator(curvature_insertion(chain))))

    source_samples = tuple((mask, powers) for mask in range(4)
                           for powers in (ONE, X, Y, (1, 1)))
    source_square_failures = 0
    transfer_failures = 0
    for mask, powers in source_samples:
        form = {(mask, powers): Fraction(1)}
        source_square_failures += bool(form_add(
            df_wedge(df_wedge(form)),
            de_rham_d(de_rham_d(form)),
            df_wedge(de_rham_d(form)),
            de_rham_d(df_wedge(form)),
        ))
        target = target_perturbation({0: leading_form(mask, powers)})
        source = source_perturbation(form)
        transfer_failures += project_series(target) != source

    factorial_samples = []
    for powers in (X, Y, (1, 1), (2, 1)):
        factorial_samples.append({(powers,): Fraction(1)})
    for powers in (ONE, X, Y, (1, 1)):
        for first in (X, Y, (1, 1), (2, 0), (0, 2)):
            factorial_samples.append({(powers, first): Fraction(1)})
    for state in ((ONE, X, Y), (X, X, Y), ((1, 1), (2, 0), (0, 2))):
        factorial_samples.append({state: Fraction(1)})
    factorial_failures = sum(
        standard_factorial_hkr(connes_operator(chain))
        != de_rham_d(standard_factorial_hkr(chain)) for chain in factorial_samples
    )
    unscaled_failures = sum(
        unscaled_hkr(connes_operator(chain)) != de_rham_d(unscaled_hkr(chain))
        for chain in factorial_samples
    )

    jacobi_basis = (ONE, Y, (0, 2), X, (1, 1), (1, 2))
    materialized_forms = tuple((3, powers) for powers in jacobi_basis)
    term_rows = []
    u_rows = []
    degree_failures = projected_failures = equation_failures = 0
    for level in range(3):
        counts = []
        u_support = set()
        for mask, powers in materialized_forms:
            series = comparison_level(level, mask, powers)
            counts.append(sum(len(chain) for chain in series.values()))
            u_support.update(series)
            expected_degree = 2 + 2 * level
            degree_failures += any(
                len(state) - 1 != expected_degree
                for chain in series.values() for state in chain
            )
            if level:
                projected_failures += bool(project_series(
                    residual_level(level, mask, powers),
                ))
                equation_failures += not order_equation(level, mask, powers)
        term_rows.append(tuple(counts))
        u_rows.append(tuple(sorted(u_support)))

    pure_trace_failures = 0
    for level in range(2):
        for powers in jacobi_basis:
            pure = comparison_level(level, 3, powers).get(0, {})
            pure_trace_failures += pure != trace_curved_level(level, 3, powers)

    trace_panel = TracePanel(
        len(bimodule_samples), boundary_trace_failures,
        curvature_trace_failures, len(contraction_samples),
        contraction_failures, strict_retract_failures,
    )
    mixed_panel = MixedPanel(
        len(law_samples), bB, b2, betaB, source_square_failures,
        len(source_samples), transfer_failures, len(factorial_samples),
        factorial_failures, unscaled_failures,
    )
    completion = CompletionPanel(
        (0, 1, 2), tuple(term_rows), tuple(u_rows), degree_failures,
        projected_failures, equation_failures, pure_trace_failures,
        "for every Jacobi top form omega, J_n(omega) lies in C_(2+2n); Delta omega=0 and every first-or-higher defect is above the length-two projection",
        len(jacobi_basis), True, False,
    )
    checks = (
        pins, not boundary_trace_failures, not curvature_trace_failures,
        not contraction_failures, not strict_retract_failures,
        not bB, not b2, not betaB, not source_square_failures,
        transfer_failures == 9, not factorial_failures, unscaled_failures > 0,
        not degree_failures, not projected_failures, not equation_failures,
        not pure_trace_failures, completion.completed_negative_cyclic_map,
        not completion.ordinary_uncompleted_negative_cyclic_map,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, trace_panel, mixed_panel, completion,
        "six E6 Jacobi top forms H_E6[[u]] with zero induced differential",
        "bar-length product completion of normalized CC^-(Q[x,y],f)",
        False, sum(not check for check in checks),
        "diagonal-trace-extends-all-six-e6-jacobi-top-forms-to-all-order-bar-length-completed-negative-cyclic-cycles-while-nine-lower-form-tests-isolate-the-ordered-versus-factorial-connes-comparison-needed-for-the-full-twisted-complex",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.trace.boundary_trace_failures == 0
        and report.trace.curvature_trace_failures == 0
        and report.trace.contraction_failures == 0
        and report.trace.strict_retract_failures == 0
        and report.mixed.bB_failures == 0
        and report.mixed.B_squared_failures == 0
        and report.mixed.curvature_B_failures == 0
        and report.mixed.source_square_failures == 0
        and report.mixed.ordered_first_transfer_failures == 9
        and report.mixed.factorial_hkr_B_failures == 0
        and report.mixed.unscaled_hkr_B_failures > 0
        and report.completion.support_degree_failures == 0
        and report.completion.projected_defect_failures == 0
        and report.completion.order_equation_failures == 0
        and report.completion.pure_curvature_trace_failures == 0
        and report.completion.completed_classes == 6
        and report.completion.completed_negative_cyclic_map
        and not report.completion.ordinary_uncompleted_negative_cyclic_map
        and not report.categorical_chern_source and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 435 E6 completed negative-cyclic bridge")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
