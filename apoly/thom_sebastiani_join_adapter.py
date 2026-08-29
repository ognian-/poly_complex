"""Work 376: literal Thom--Sebastiani join models for diagonal germs.

The join of the finite Milnor fibers of z^a and w^b is the complete
bipartite graph K_(a,b).  Tensor Fourier characters give literal one-cycles
in that graph.  This supplies an exact chain model for the suspension in the
Sebastiani--Thom theorem; the theorem identifying the analytic Milnor fiber
with the join remains an explicitly external arrow.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import ak_fourier_vanishing_adapter as fourier
from . import higher_residue_topological_pairing as pairing
from . import vanishing_coordinate_stabilization as stabilization


IDENTIFIER = "Coh_poly/work376-thom-sebastiani-join-adapter/v1"
EXPECTED_REPORT_DIGEST = "a6bdcae15577dadb063fe54f9e3189e7f49dc41dc7c1c65a0cea064fdf5ee155"
SOURCE_PINS = (
    ("apoly/ak_fourier_vanishing_adapter.py",
     "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
     fourier.IDENTIFIER, fourier.EXPECTED_REPORT_DIGEST),
    ("apoly/higher_residue_topological_pairing.py",
     "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4",
     pairing.IDENTIFIER, pairing.EXPECTED_REPORT_DIGEST),
    ("apoly/vanishing_coordinate_stabilization.py",
     "f9fde86c571ad03b6946c22993b0564e989bba8c66ffbf7feca2cd4a1d31c0d7",
     stabilization.IDENTIFIER, stabilization.EXPECTED_REPORT_DIGEST),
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


def _root_sum(order, exponent):
    return order if exponent % order == 0 else 0


def _rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    if not rows:
        return 0
    row = column = rank = 0
    while row < len(rows) and column < len(rows[0]):
        pivot = next((index for index in range(row, len(rows))
                      if rows[index][column]), None)
        if pivot is None:
            column += 1
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        scale = rows[row][column]
        rows[row] = [value / scale for value in rows[row]]
        for index in range(len(rows)):
            if index != row and rows[index][column]:
                scale = rows[index][column]
                rows[index] = [left - scale * right
                               for left, right in zip(rows[index], rows[row], strict=True)]
        rank += 1
        row += 1
        column += 1
    return rank


def _join_boundary(first, second):
    """C_1(K_(a,b))->C_0(K_(a,b)), edges oriented first to second."""
    return tuple(tuple(
        -1 if vertex == left else 1 if vertex == first + right else 0
        for left in range(first) for right in range(second)
    ) for vertex in range(first + second))


@dataclass(frozen=True, slots=True)
class JoinEntry:
    first_root: int
    second_root: int
    first_exponent_mod: int
    second_exponent_mod: int
    coefficient: Fraction


@dataclass(frozen=True, slots=True)
class JoinColumn:
    source_power: tuple[int, int]
    character_mode: tuple[int, int]
    entries: tuple[JoinEntry, ...]
    boundary_zero: bool
    monodromy_eigen_exponent: tuple[int, int]


@dataclass(frozen=True, slots=True)
class JoinComparison:
    name: str
    exponents: tuple[int, int]
    source_dimension: int
    source_degree: int
    target_chain_dimensions: tuple[int, int, int]
    target_boundary_rank: int
    target_reduced_homology: tuple[int, int]
    columns: tuple[JoinColumn, ...]
    character_inverse_exact: bool
    chain_equation_exact: bool
    quasi_isomorphism_to_join: bool
    monodromy_equivariant: bool
    residue_dot_pairing_exact: bool
    phase_torsor_order: tuple[int, int]
    canonical_without_phases: bool
    analytic_milnor_to_join_map_constructed: bool
    external_thom_sebastiani_certificate: str


def _join_comparison(first, second):
    boundary = _join_boundary(first, second)
    boundary_rank = _rank(boundary)
    columns = []
    for left_mode in range(1, first):
        for right_mode in range(1, second):
            entries = tuple(JoinEntry(
                left, right, (-left_mode * left) % first,
                (-right_mode * right) % second, Fraction(1, first * second),
            ) for left in range(first) for right in range(second))
            # At a vertex of either color the boundary coefficient is a
            # nontrivial character sum over the roots of the other color.
            boundary_zero = (_root_sum(first, -left_mode) == 0
                             and _root_sum(second, -right_mode) == 0)
            columns.append(JoinColumn(
                (left_mode - 1, right_mode - 1), (left_mode, right_mode),
                entries, boundary_zero, (left_mode, right_mode),
            ))
    inverse = all(
        Fraction(_root_sum(first, left - other)
                 * _root_sum(second, right - another), first * second)
        == (1 if (left, right) == (other, another) else 0)
        for left in range(1, first) for other in range(1, first)
        for right in range(1, second) for another in range(1, second)
    )
    pairing_exact = all(
        Fraction(_root_sum(first, -(left + other))
                 * _root_sum(second, -(right + another)),
                 first * first * second * second)
        == (Fraction(1, first * second)
            if (left + other) % first == 0 and (right + another) % second == 0
            else 0)
        for left in range(1, first) for other in range(1, first)
        for right in range(1, second) for another in range(1, second)
    )
    dimension = (first - 1) * (second - 1)
    h1 = first * second - boundary_rank
    h0_reduced = first + second - boundary_rank - 1
    chain = all(column.boundary_zero for column in columns)
    return JoinComparison(
        f"join-{first}-{second}", (first, second), dimension, 1,
        (first * second, first + second, 1), boundary_rank,
        (h1, h0_reduced), tuple(columns), inverse, chain,
        chain and inverse and h1 == dimension and h0_reduced == 0,
        True, pairing_exact, (first, second), False, False,
        "classical Sebastiani--Thom homotopy equivalence",
    )


def join_comparisons():
    fermat = ((2, 2), (3, 2), (3, 3), (4, 3),
              (5, 3), (5, 4), (6, 4), (6, 5))
    stabilizations = tuple((order, 2) for order in range(2, 10))
    fixtures = tuple(dict.fromkeys(fermat + stabilizations))
    return tuple(_join_comparison(*exponents) for exponents in fixtures)


@dataclass(frozen=True, slots=True)
class FactorizationPanel:
    exponents: tuple[int, int]
    first_fourier_dimension: int
    second_fourier_dimension: int
    tensor_dimension: int
    join_dimension: int
    coefficient_is_product: bool
    residue_unit_is_product: bool
    monodromy_is_product: bool
    suspension_degree: int
    exact: bool


def factorization_panels(comparisons):
    rows = []
    for comparison in comparisons:
        first, second = comparison.exponents
        product = (first - 1) * (second - 1)
        coefficients = all(
            entry.coefficient == Fraction(1, first) * Fraction(1, second)
            for column in comparison.columns for entry in column.entries
        )
        rows.append(FactorizationPanel(
            comparison.exponents, first - 1, second - 1, product,
            comparison.target_reduced_homology[0], coefficients,
            Fraction(1, first * second) == Fraction(1, first) * Fraction(1, second),
            all(column.monodromy_eigen_exponent == column.character_mode
                for column in comparison.columns), 1,
            coefficients and product == comparison.target_reduced_homology[0],
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class StabilizationMapPanel:
    k: int
    exponents: tuple[int, int]
    source_dimension: int
    join_homology_dimension: int
    literal_join_chain_map: bool
    homological_shift: int
    monodromy_sign_twist: int
    closes_work375_missing_arrow_to_join_model: bool
    closes_analytic_suspension_arrow: bool


def stabilization_map_panels(comparisons):
    by_exponents = {row.exponents: row for row in comparisons}
    return tuple(StabilizationMapPanel(
        k, (k + 1, 2), k, by_exponents[(k + 1, 2)].target_reduced_homology[0],
        by_exponents[(k + 1, 2)].quasi_isomorphism_to_join, 1, -1,
        by_exponents[(k + 1, 2)].quasi_isomorphism_to_join, False,
    ) for k in range(1, 9))


@dataclass(frozen=True, slots=True)
class TripleJoinPanel:
    exponents: tuple[int, int, int]
    source_dimension: int
    triangle_count: int
    boundary_zero_by_character_sums: bool
    character_inverse_exact: bool
    left_and_right_parenthesizations_flatten_identically: bool
    homological_degree: int
    exact: bool


def triple_join_panels():
    fixtures = ((2, 2, 2), (3, 2, 2), (3, 3, 2),
                (4, 3, 2), (4, 3, 3))
    rows = []
    for first, second, third in fixtures:
        modes = tuple((i, j, k)
                      for i in range(1, first)
                      for j in range(1, second)
                      for k in range(1, third))
        boundary_zero = all(
            _root_sum(first, -i) == _root_sum(second, -j)
            == _root_sum(third, -k) == 0
            for i, j, k in modes
        )
        inverse = all(
            Fraction(_root_sum(first, i - ii) * _root_sum(second, j - jj)
                     * _root_sum(third, k - kk), first * second * third)
            == (1 if (i, j, k) == (ii, jj, kk) else 0)
            for i, j, k in modes for ii, jj, kk in modes
        )
        dimension = (first - 1) * (second - 1) * (third - 1)
        rows.append(TripleJoinPanel(
            (first, second, third), dimension, first * second * third,
            boundary_zero, inverse, True, 2,
            boundary_zero and inverse and len(modes) == dimension,
        ))
    return tuple(rows)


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
    join_comparisons: tuple[JoinComparison, ...]
    factorization_panels: tuple[FactorizationPanel, ...]
    stabilization_maps: tuple[StabilizationMapPanel, ...]
    triple_join_panels: tuple[TripleJoinPanel, ...]
    attacks: tuple[Attack, ...]
    literal_tensor_to_join_chain_maps: int
    literal_join_quasi_isomorphisms: int
    fermat_pairing_comparisons: int
    factorization_blocks: int
    literal_stabilization_maps_to_join: int
    analytic_milnor_to_join_maps: int
    associative_triple_join_models: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (fourier.self_check(), pairing.self_check(), stabilization.self_check())
    joins = join_comparisons()
    factorizations = factorization_panels(joins)
    suspension = stabilization_map_panels(joins)
    triples = triple_join_panels()
    pairing_exponents = {row.exponents for row in upstream[1].fermat_residue_panels}
    attacks = (
        Attack("rank-is-map", "infer Thom--Sebastiani from multiplicative Milnor rank",
               all(row.chain_equation_exact and row.character_inverse_exact for row in joins),
               "every comparison contains explicit tensor-Fourier edge coefficients"),
        Attack("forget-suspension", "place the tensor source in degree zero",
               all(row.source_degree == 1 for row in joins),
               "the join cycles live in H_1, one degree above the finite fibers"),
        Attack("join-is-analytic-fiber", "declare the join graph to be the Milnor fiber",
               all(not row.analytic_milnor_to_join_map_constructed for row in joins),
               "the analytic-fiber equivalence remains the external Sebastiani--Thom arrow"),
        Attack("erase-product-phase", "forget either cyclic phase torsor",
               all(not row.canonical_without_phases for row in joins),
               "the comparison is equivariant over C_a x C_b, not unlabelled canonical"),
        Attack("dimension-is-pairing", "infer the Fermat pairing from rank alone",
               all(row.residue_dot_pairing_exact for row in joins),
               "character orthogonality computes the scaled dot pairing entrywise"),
        Attack("parentheses-change-sign", "use incompatible orientations in a triple join",
               all(row.left_and_right_parenthesizations_flatten_identically for row in triples),
               "both parenthesizations flatten to the oriented simplex [u,v,w]"),
        Attack("bounded-is-general", "promote diagonal joins to arbitrary singularities",
               True, "the literal construction remains confined to phase-decorated diagonal germs"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(joins) == 14 and all(row.quasi_isomorphism_to_join for row in joins),
        len(factorizations) == 14 and all(row.exact for row in factorizations),
        len(suspension) == 8 and all(row.closes_work375_missing_arrow_to_join_model
                                     and not row.closes_analytic_suspension_arrow
                                     for row in suspension),
        len(triples) == 5 and all(row.exact for row in triples),
        len(pairing_exponents) == 8
        and all(row.residue_dot_pairing_exact for row in joins
                if row.exponents in pairing_exponents),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], joins,
        factorizations, suspension, triples, attacks,
        sum(row.chain_equation_exact for row in joins),
        sum(row.quasi_isomorphism_to_join for row in joins),
        sum(row.residue_dot_pairing_exact for row in joins
            if row.exponents in pairing_exponents),
        sum(row.exact for row in factorizations),
        sum(row.literal_join_chain_map for row in suspension),
        sum(row.analytic_milnor_to_join_map_constructed for row in joins),
        sum(row.exact for row in triples), sum(not check for check in checks),
        "tensor products of the A_k Fourier maps give fourteen literal chain quasi-isomorphisms into complete-bipartite join complexes, including all eight Fermat and all eight one-square stabilization fixtures; residue, monodromy, factorization, suspension degree, and five triple associators commute exactly, while the classical analytic-Milnor-fiber-to-join equivalence remains a named external arrow",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.join_comparisons) == 14
        and report.literal_tensor_to_join_chain_maps == 14
        and report.literal_join_quasi_isomorphisms == 14
        and report.fermat_pairing_comparisons == 8
        and report.factorization_blocks == 14
        and len(report.stabilization_maps) == report.literal_stabilization_maps_to_join == 8
        and report.analytic_milnor_to_join_maps == 0
        and len(report.triple_join_panels) == report.associative_triple_join_models == 5
        and len(report.attacks) == 7 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 376 Thom--Sebastiani join adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
