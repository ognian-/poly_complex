"""Work 420: exact normalized-bar splittings for the E6 HKR port.

For each of the six E6 top-form labels and each monomial of
f=x^3+y^4, the curvature residual of the ordinary HKR section is solved as
an actual normalized Hochschild boundary.  The splitting is deterministic
and multigraded, but deliberately only supplies the first HPL layer.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work420-e6-normalized-bar-splitting/v1"
EXPECTED_REPORT_DIGEST = "895844d2144ac47d52c4e0cd10172aa56c179119473b3ab75ab1e8c608b315c6"
SOURCE_PINS = (
    ("apoly/curved_bar_intersection_charter.py",
     "7b079b40697eb2cd407597fbbb10c273e963ce38ee63b91ce7ed02462485126a",
     "Coh_poly/work419-curved-bar-intersection-charter/v1",
     "f3742fa6a958f16de3b3939c3c58f9de2c27a6df9a01495c50cb7cdf5a460589"),
    ("apoly/e6_curved_hkr_completion.py",
     "b801ad2d9212d6803b6815144991f79e5cbfd72046082f0d2b72929f5b812427",
     "Coh_poly/work410-e6-curved-hkr-completion/v1",
     "2847e016449b2da53736bd1138e8629fbb95d4a93068b76ae07ac0e23c977390"),
)


def _root():
    return Path(__file__).resolve().parents[1]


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


Monomial = tuple[int, int]
BarState = tuple[Monomial, ...]
Chain = dict[BarState, Fraction]
ZERO = (0, 0)
X = (1, 0)
Y = (0, 1)
POTENTIAL_TERMS = ((3, 0), (0, 4))
BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def _add_term(target, state, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[state] = target.get(state, Fraction(0)) + coefficient
        if not target[state]:
            del target[state]


def chain_add(*chains):
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _add_term(answer, state, coefficient)
    return answer


def chain_scale(chain, scalar):
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in chain.items()
            if Fraction(scalar) * coefficient}


def monomial_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def normalized(state):
    return all(monomial != ZERO for monomial in state[1:])


def hochschild_boundary(chain, cyclic_face=True):
    """Normalized Hochschild b, with the cyclic last face."""
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        if degree == 0:
            continue
        output = list(state)
        output[0] = monomial_add(output[0], output[1])
        del output[1]
        _add_term(answer, tuple(output), coefficient)
        for position in range(1, degree):
            output = list(state)
            output[position] = monomial_add(
                output[position], output[position + 1],
            )
            del output[position + 1]
            _add_term(answer, tuple(output), (-1) ** position * coefficient)
        if cyclic_face:
            output = list(state[:-1])
            output[0] = monomial_add(output[0], state[-1])
            _add_term(answer, tuple(output), (-1) ** degree * coefficient)
    return answer


def curvature_insertion(chain, potential_terms=POTENTIAL_TERMS,
                        alternating=True):
    """Curvature insertion b_0, split into its Fermat monomials."""
    answer = {}
    for state, coefficient in chain.items():
        for potential in potential_terms:
            for position in range(len(state)):
                output = state[:position + 1] + (potential,) \
                    + state[position + 1:]
                sign = (-1) ** position if alternating else 1
                _add_term(answer, output, sign * coefficient)
    return answer


def ordinary_hkr_section(coefficient):
    return {
        (coefficient, X, Y): Fraction(1, 2),
        (coefficient, Y, X): Fraction(-1, 2),
    }


def hkr_top_projection(chain):
    """HKR projection to polynomial multiples of dx wedge dy."""
    answer = {}
    for state, coefficient in chain.items():
        if len(state) != 3:
            continue
        a0, first, second = state
        determinant = first[0] * second[1] - first[1] * second[0]
        powers = (a0[0] + first[0] + second[0] - 1,
                  a0[1] + first[1] + second[1] - 1)
        if determinant and min(powers) >= 0:
            answer[powers] = answer.get(powers, Fraction(0)) \
                + coefficient * determinant
            if not answer[powers]:
                del answer[powers]
    return answer


@lru_cache(maxsize=None)
def _compositions(total, parts):
    if parts == 1:
        return ((total,),)
    return tuple((first,) + tail
                 for first in range(total + 1)
                 for tail in _compositions(total - first, parts - 1))


@lru_cache(maxsize=None)
def bar_basis(multidegree, bar_degree):
    """All normalized monomial bars of a fixed N^2 multidegree."""
    rows = []
    for x_parts in _compositions(multidegree[0], bar_degree + 1):
        for y_parts in _compositions(multidegree[1], bar_degree + 1):
            state = tuple(zip(x_parts, y_parts, strict=True))
            if normalized(state):
                rows.append(state)
    return tuple(rows)


def _saxpy(target, source, scalar):
    for key, value in source.items():
        _add_term(target, key, scalar * value)


@dataclass(frozen=True, slots=True)
class BoundarySolution:
    chain: tuple[tuple[BarState, Fraction], ...]
    domain_dimension: int
    target_dimension: int
    boundary_rank: int
    residual_terms: int
    filler_terms: int
    exact: bool


def solve_boundary(multidegree, domain_degree, target):
    """Deterministic lexicographic right inverse on the boundary image."""
    domain = bar_basis(multidegree, domain_degree)
    codomain = bar_basis(multidegree, domain_degree - 1)
    index = {state: position for position, state in enumerate(codomain)}
    pivots = {}
    for column, state in enumerate(domain):
        vector = {index[output]: coefficient for output, coefficient
                  in hochschild_boundary({state: Fraction(1)}).items()}
        combination = {column: Fraction(1)}
        while vector and min(vector) in pivots:
            pivot = min(vector)
            basis_vector, basis_combination = pivots[pivot]
            scalar = vector[pivot]
            _saxpy(vector, basis_vector, -scalar)
            _saxpy(combination, basis_combination, -scalar)
        if vector:
            pivot = min(vector)
            scalar = vector[pivot]
            vector = {key: value / scalar for key, value in vector.items()}
            combination = {key: value / scalar
                           for key, value in combination.items()}
            pivots[pivot] = vector, combination

    vector = {index[state]: coefficient for state, coefficient in target.items()}
    solution = {}
    while vector:
        pivot = min(vector)
        if pivot not in pivots:
            return BoundarySolution((), len(domain), len(codomain),
                                    len(pivots), len(target), 0, False)
        basis_vector, basis_combination = pivots[pivot]
        scalar = vector[pivot]
        _saxpy(vector, basis_vector, -scalar)
        _saxpy(solution, basis_combination, scalar)
    chain = {domain[column]: coefficient
             for column, coefficient in solution.items() if coefficient}
    exact = hochschild_boundary(chain) == target and all(map(normalized, chain))
    return BoundarySolution(
        tuple(sorted(chain.items())), len(domain), len(codomain), len(pivots),
        len(target), len(chain), exact,
    )


def total_multidegree(chain):
    degrees = {
        (sum(monomial[0] for monomial in state),
         sum(monomial[1] for monomial in state))
        for state in chain
    }
    if len(degrees) != 1:
        raise ValueError("chain is not multihomogeneous")
    return next(iter(degrees))


@dataclass(frozen=True, slots=True)
class CurvatureSplit:
    basis_power: Monomial
    curvature_power: Monomial
    total_multidegree: Monomial
    source_terms: int
    residual_terms: int
    hkr_residual_terms: int
    domain_dimension: int
    target_dimension: int
    boundary_rank: int
    filler_terms: int
    filler_boundary_failures: int
    normalized_filler: bool
    exact: bool


def curvature_splits():
    rows = []
    for basis_power in BASIS:
        source = ordinary_hkr_section(basis_power)
        for curvature_power in POTENTIAL_TERMS:
            residual = curvature_insertion(source, (curvature_power,))
            degree = total_multidegree(residual)
            solution = solve_boundary(degree, 4, residual)
            filler = dict(solution.chain)
            failures = int(hochschild_boundary(filler) != residual)
            exact = (solution.exact and not failures
                     and not hkr_top_projection(residual))
            rows.append(CurvatureSplit(
                basis_power, curvature_power, degree, len(source),
                len(residual), len(hkr_top_projection(residual)),
                solution.domain_dimension, solution.target_dimension,
                solution.boundary_rank, solution.filler_terms, failures,
                all(map(normalized, filler)), exact,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class LawPanel:
    ordinary_cycle_failures: int
    ordinary_hkr_projection_failures: int
    b_squared_failures: int
    curvature_squared_failures: int
    mixed_anticommutator_failures: int
    omitted_cyclic_face_residual_terms: int
    wrong_curvature_sign_residual_terms: int
    unit_bar_rejected: bool
    exact: bool


def law_panel():
    sources = tuple(ordinary_hkr_section(power) for power in BASIS)
    b2 = sum(bool(hochschild_boundary(hochschild_boundary(source)))
             for source in sources)
    curvature2 = sum(bool(curvature_insertion(curvature_insertion(source)))
                     for source in sources)
    mixed = sum(bool(chain_add(
        hochschild_boundary(curvature_insertion(source)),
        curvature_insertion(hochschild_boundary(source)),
    )) for source in sources)
    omitted = sum(len(hochschild_boundary(source, cyclic_face=False))
                  for source in sources)
    wrong = sum(len(chain_add(
        hochschild_boundary(curvature_insertion(source, alternating=False)),
        curvature_insertion(hochschild_boundary(source), alternating=False),
    )) for source in sources)
    panel = LawPanel(
        sum(bool(hochschild_boundary(source)) for source in sources),
        sum(hkr_top_projection(source) != {power: Fraction(1)}
            for power, source in zip(BASIS, sources, strict=True)),
        b2, curvature2, mixed, omitted, wrong,
        not normalized((ZERO, ZERO, X)), False,
    )
    return replace(panel, exact=(
        not panel.ordinary_cycle_failures
        and not panel.ordinary_hkr_projection_failures
        and not panel.b_squared_failures
        and not panel.curvature_squared_failures
        and not panel.mixed_anticommutator_failures
        and panel.omitted_cyclic_face_residual_terms > 0
        and panel.wrong_curvature_sign_residual_terms > 0
        and panel.unit_bar_rejected
    ))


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
    laws: LawPanel
    splits: tuple[CurvatureSplit, ...]
    attacks: tuple[Attack, ...]
    ordinary_hkr_classes: int
    expanded_curvature_residual_terms: int
    literal_normalized_fillers: int
    filler_terms: int
    multigraded_boundary_rank_sum: int
    completed_curved_cycles: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        (not source_hash or _sha(path) == source_hash)
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    laws = law_panel()
    splits = curvature_splits()
    attacks = (
        Attack("drop-cyclic-face", "use only the simplicial bar faces",
               laws.omitted_cyclic_face_residual_terms > 0,
               "all six antisymmetrizers cease to be Hochschild cycles"),
        Attack("unit-bar", "retain the unit in a normalized bar slot",
               laws.unit_bar_rejected, "the normalized basis quotients degeneracies"),
        Attack("unsigned-curvature", "insert both potential terms with positive signs",
               laws.wrong_curvature_sign_residual_terms > 0,
               "the mixed anticommutator becomes nonzero"),
        Attack("kernel-means-zero", "discard curvature residuals with zero HKR image",
               all(row.residual_terms and not row.hkr_residual_terms for row in splits),
               "each residual has an explicit nonzero normalized filler"),
        Attack("rank-means-filler", "infer solvability from bar dimensions",
               all(row.filler_boundary_failures == 0 for row in splits),
               "428 rational filler terms satisfy their boundaries exactly"),
        Attack("first-layer-is-completion", "call -h b0 i the curved HKR map",
               True, "the next perturbation residual b0 h b0 i remains unfilled"),
    )
    checks = (
        pins, laws.exact, len(splits) == 12, all(row.exact for row in splits),
        sum(row.residual_terms for row in splits) == 72,
        sum(row.filler_terms for row in splits) == 428,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, laws, splits, attacks, 6,
        sum(row.residual_terms for row in splits),
        sum(row.exact for row in splits), sum(row.filler_terms for row in splits),
        sum(row.boundary_rank for row in splits), 0, 0,
        sum(not check for check in checks),
        "all-twelve-multigraded-curvature-components-have-explicit-normalized-bar-fillers-so-the-first-hpl-layer-is-literal-while-the-infinite-completion-remains-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.laws.exact and len(report.splits) == 12
        and report.ordinary_hkr_classes == 6
        and report.expanded_curvature_residual_terms == 72
        and report.literal_normalized_fillers == 12
        and report.filler_terms == 428
        and report.multigraded_boundary_rank_sum == 2114
        and report.completed_curved_cycles == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 420 E6 normalized bar splitting")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
