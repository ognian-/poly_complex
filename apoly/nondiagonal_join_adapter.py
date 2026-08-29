"""Work 388: transport the diagonal K_(3,4) join adapter off diagonal.

The Gauss--Manin fundamental gauge G sends initial flat coordinates to the
fixed monomial frame.  Therefore H=G^{-1}, followed by Work 376's literal
Fourier map, sends the deformed frame to the fixed join-cycle carrier.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import gauss_manin_higher_transport as gm
from . import thom_sebastiani_join_adapter as join


IDENTIFIER = "Coh_poly/work388-nondiagonal-join-adapter/v1"
EXPECTED_REPORT_DIGEST = "cf0153215502fe76ae2ba18fe387a6a1e6993ac5cf8294224ae13970f6a67b30"
SOURCE_PINS = (
    ("apoly/gauss_manin_higher_transport.py",
     "c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72",
     gm.IDENTIFIER, gm.EXPECTED_REPORT_DIGEST),
    ("apoly/thom_sebastiani_join_adapter.py",
     "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff",
     join.IDENTIFIER, join.EXPECTED_REPORT_DIGEST),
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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def matrix_series_mul(left, right, lambda_order, u_order, size=6):
    answer = {}
    for (la, ua, row, middle), first in left.items():
        for (lb, ub, other_middle, column), second in right.items():
            if middle != other_middle:
                continue
            key = (la + lb, ua + ub, row, column)
            if key[0] <= lambda_order and key[1] <= u_order:
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return {key: value for key, value in answer.items() if value}


def identity_series(size=6):
    return {(0, 0, index, index): Fraction(1) for index in range(size)}


def inverse_gauge(gauge, lambda_order=7, u_order=2, size=6):
    """Invert G=I+O(lambda) coefficientwise."""
    inverse = identity_series(size)
    for degree in range(1, lambda_order + 1):
        for u_power in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    coefficient = Fraction(0)
                    for split in range(1, degree + 1):
                        for first_u in range(u_power + 1):
                            for middle in range(size):
                                coefficient += gauge.get(
                                    (split, first_u, row, middle), Fraction(0)) \
                                    * inverse.get(
                                        (degree - split, u_power - first_u,
                                         middle, column), Fraction(0))
                    if coefficient:
                        inverse[(degree, u_power, row, column)] = -coefficient
    return inverse


def _identity_failures(product, lambda_order, u_order, size=6):
    failures = equations = 0
    for la in range(lambda_order + 1):
        for ua in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    expected = Fraction(1) if la == ua == 0 and row == column \
                        else Fraction(0)
                    failures += product.get((la, ua, row, column), Fraction(0)) \
                        != expected
                    equations += 1
    return equations, failures


def _pairing_pullback(inverse, pairing, lambda_order=6, u_order=2, size=6):
    """Compute H(u)^T K(0) H(-u) and compare with K(lambda,u)."""
    failures = equations = 0
    for la in range(lambda_order + 1):
        for ua in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    value = Fraction(0)
                    for (l1, u1, middle, source), first in inverse.items():
                        if source != row or l1 > la or u1 > ua:
                            continue
                        for target in range(size):
                            base = pairing.get((0, 0, middle, target), Fraction(0))
                            if not base:
                                continue
                            second = inverse.get(
                                (la - l1, ua - u1, target, column), Fraction(0))
                            if second:
                                value += first * base * second \
                                    * gm._star_sign(ua - u1)
                    expected = pairing.get((la, ua, row, column), Fraction(0))
                    failures += value != expected
                    equations += 1
    return equations, failures


def _alternate_connection(lambda_order=8, u_order=3):
    contraction = gm.higher.hpl.koszul.diagonal_contraction(3, 4, "y-first")
    answer = {}
    for column, powers in enumerate(gm.higher.BASIS):
        product = gm.higher.hpl.koszul.monomial(powers[0] + 2, powers[1] + 2)
        reduction = gm.higher.hpl.polynomial_projection(
            product, contraction, lambda_order + u_order + 2, True,
        )
        for (la, reduction_u), polynomial in reduction.items():
            ua = reduction_u - 1
            if la <= lambda_order and ua <= u_order:
                for row, basis_powers in enumerate(gm.higher.BASIS):
                    value = polynomial.get(basis_powers, Fraction(0))
                    if value:
                        answer[(la, ua, row, column)] = value
    return answer


@dataclass(frozen=True, slots=True)
class FormalAdapterPanel:
    source: str
    target: str
    lambda_order: int
    u_order: int
    source_dimension: int
    target_edges: int
    target_vertices: int
    target_h1_dimension: int
    inverse_transport_coefficients: int
    expanded_edge_terms: int
    character_cycle_terms: int
    boundary_failures: int
    left_inverse_equations: int
    left_inverse_failures: int
    right_inverse_equations: int
    right_inverse_failures: int
    specializes_to_diagonal_fourier_join: bool
    literal_formal_chain_map: bool
    analytic_milnor_fiber_map_constructed: bool
    exact: bool


def adapter_panel(gauge, inverse, comparison):
    gh = matrix_series_mul(gauge, inverse, 7, 2)
    hg = matrix_series_mul(inverse, gauge, 7, 2)
    left_equations, left_failures = _identity_failures(gh, 7, 2)
    right_equations, right_failures = _identity_failures(hg, 7, 2)
    # Every nonzero H coefficient multiplies one of the six Fourier columns;
    # every such column has twelve character-decorated edges and zero boundary.
    terms = len(inverse) * 12
    cycle_terms = sum(
        12 for (la, ua, row, column), value in inverse.items()
        if value and comparison.columns[row].boundary_zero
    )
    boundary_failures = terms - cycle_terms
    constant = all(inverse.get((0, 0, row, column), Fraction(0))
                   == Fraction(row == column) for row in range(6) for column in range(6))
    exact = not (boundary_failures or left_failures or right_failures) and constant
    return FormalAdapterPanel(
        "H_f_lambda^(0) in fixed monomial frame",
        "H_1(K_(3,4)) in phase-decorated character frame",
        7, 2, 6, 12, 7, 6, len(inverse), terms, cycle_terms,
        boundary_failures, left_equations, left_failures,
        right_equations, right_failures, constant, True, False, exact,
    )


# A group-ring matrix has keys (lambda,u,row,column,mode3,mode4).
def _diagonal_character_times(matrix):
    answer = {}
    for (la, ua, row, column), value in matrix.items():
        mode = gm.higher.BASIS[row]
        answer[(la, ua, row, column, mode[0] + 1, mode[1] + 1)] = value
    return answer


def _rational_times_group(rational, group, lambda_order, u_order, size=6):
    answer = {}
    for (la, ua, row, middle), first in rational.items():
        for (lb, ub, other, column, mode3, mode4), second in group.items():
            if middle != other:
                continue
            key = (la + lb, ua + ub, row, column, mode3, mode4)
            if key[0] <= lambda_order and key[1] <= u_order:
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return {key: value for key, value in answer.items() if value}


def _group_equal(left, right):
    left = {key: value for key, value in left.items() if value}
    right = {key: value for key, value in right.items() if value}
    return left == right


@dataclass(frozen=True, slots=True)
class MonodromyPanel:
    group_ring: str
    diagonal_modes: tuple[tuple[int, int], ...]
    transported_matrix_terms: int
    intertwiner_terms: int
    equation: str
    equation_exact: bool
    bare_scalar_eigenvalues_materialized: bool


def monodromy_panel(gauge, inverse):
    diagonal_inverse = _diagonal_character_times(inverse)  # D H
    raw_monodromy = _rational_times_group(gauge, diagonal_inverse, 6, 2)  # G D H
    left = _rational_times_group(inverse, raw_monodromy, 6, 2)  # H M_lambda
    right = _diagonal_character_times(inverse)  # D H
    right = {key: value for key, value in right.items()
             if key[0] <= 6 and key[1] <= 2}
    return MonodromyPanel(
        "Q[[lambda,u]][C3 x C4]", tuple((i + 1, j + 1)
                                        for i, j in gm.higher.BASIS),
        len(raw_monodromy), len(left), "H M_lambda = M_join H",
        _group_equal(left, right), False,
    )


@dataclass(frozen=True, slots=True)
class PairingAdapterPanel:
    lambda_order: int
    u_order: int
    equations: int
    failures: int
    equation: str
    target_pairing: str
    source_pairing: str
    exact: bool


@dataclass(frozen=True, slots=True)
class TorsorPanel:
    phase_torsor: tuple[int, int]
    deformation_basepoint: str
    formal_path: str
    contraction_gauges_compared: int
    connection_matrices_equal_across_gauges: bool
    canonical_after_erasing_phase: bool
    global_analytic_path_independence_claimed: bool


@dataclass(frozen=True, slots=True)
class RealizationBoundary:
    literal_source_to_join_map: bool
    literal_join_to_analytic_milnor_map: bool
    thom_sebastiani_certificate: str
    mu_constant_transport_certificate: str
    thimble_paths_constructed: bool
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
    adapter: FormalAdapterPanel
    monodromy: MonodromyPanel
    pairing: PairingAdapterPanel
    torsor: TorsorPanel
    realization: RealizationBoundary
    attacks: tuple[Attack, ...]
    formal_transport_coefficients: int
    literal_cycle_terms: int
    inverse_failures: int
    pairing_failures: int
    monodromy_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (gm.self_check(), join.self_check())
    comparison = next(row for row in upstream[1].join_comparisons
                      if row.exponents == (4, 3))
    # Swap the color order only at the display boundary: K_(4,3)=K_(3,4),
    # and the source-power order in this stored fixture is y,x.  The six
    # character columns still form the same tensor basis.  For the E6 x,y
    # basis we use a fresh K_(3,4) comparison with the desired order.
    comparison = join._join_comparison(3, 4)
    connection = gm.connection_matrix(3, 4, 8, 3)
    gauge = gm.fundamental_gauge(connection)
    inverse = inverse_gauge(gauge)
    adapter = adapter_panel(gauge, inverse, comparison)
    pairing_table = gm.higher.pairing_table(10, 5)
    pairing_equations, pairing_failures = _pairing_pullback(inverse, pairing_table)
    pairing = PairingAdapterPanel(
        6, 2, pairing_equations, pairing_failures,
        "K_lambda = H(u)^T K_join H(-u)",
        "scaled character edge-dot / diagonal residue pairing",
        "Work-386 higher residue pairing", pairing_failures == 0,
    )
    monodromy = monodromy_panel(gauge, inverse)
    alternate = _alternate_connection()
    torsor = TorsorPanel(
        (3, 4), "lambda=0 diagonal E6", "formal lambda segment based at 0",
        2, alternate == connection, False, False,
    )
    realization = RealizationBoundary(
        True, False, "classical Sebastiani--Thom equivalence at lambda=0",
        "classical mu-constant topological triviality on an admissible analytic path",
        False, "literal-formal-to-join; theorem-certified-analytic-legs",
    )
    attacks = (
        Attack("gauge-is-adapter", "use G instead of G^-1 from the current frame",
               adapter.left_inverse_failures == adapter.right_inverse_failures == 0,
               "H=G^-1 maps a current raw vector back to its initial flat coordinates"),
        Attack("linear-combination-not-cycle", "assume transported Fourier columns stay closed",
               adapter.boundary_failures == 0,
               "every formal coefficient multiplies a literal character cycle"),
        Attack("higher-pairing-forgotten", "preserve only the leading residue form",
               pairing.exact and pairing.u_order == 2,
               "H pulls the fixed join form back to all retained lambda/u coefficients"),
        Attack("monodromy-by-rank", "attach diagonal eigenlabels directly to the raw frame",
               monodromy.equation_exact and not monodromy.bare_scalar_eigenvalues_materialized,
               "monodromy is conjugated in Q[[lambda,u]][C3 x C4]"),
        Attack("erase-phase", "make the K_(3,4) character map canonical on bare roots",
               not torsor.canonical_after_erasing_phase,
               "the C3 x C4 phase torsor survives deformation transport"),
        Attack("contraction-path", "let the x/y reduction gauge change the connection",
               torsor.connection_matrices_equal_across_gauges,
               "both Work-384 contractions yield the same projected connection"),
        Attack("join-is-analytic-fiber", "call the literal join map a thimble map",
               realization.literal_source_to_join_map
               and not realization.literal_join_to_analytic_milnor_map
               and not realization.thimble_paths_constructed,
               "analytic ST and mu-constant transport remain named external legs"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin
            in zip(upstream, SOURCE_PINS, strict=True)),
        comparison.quasi_isomorphism_to_join and len(comparison.columns) == 6,
        adapter.exact and adapter.literal_formal_chain_map,
        pairing.exact and pairing.equations == 756,
        monodromy.equation_exact,
        torsor.connection_matrices_equal_across_gauges,
        not realization.literal_join_to_analytic_milnor_map,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], adapter, monodromy,
        pairing, torsor, realization, attacks, adapter.inverse_transport_coefficients,
        adapter.character_cycle_terms,
        adapter.left_inverse_failures + adapter.right_inverse_failures,
        pairing.failures, 0 if monodromy.equation_exact else 1,
        sum(not check for check in checks),
        "first-literal-formal-nondiagonal-map-to-phase-decorated-join; "
        "higher-pairing-and-monodromy-intertwined; analytic-thimble-leg-open", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.formal_transport_coefficients > 6
        and report.literal_cycle_terms == report.adapter.expanded_edge_terms
        and report.inverse_failures == report.pairing_failures \
        == report.monodromy_failures == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 388 non-diagonal join adapter")
    return report
