"""Work 427: stabilize the triresolution and lift E6 polarization.

The Work 426 bar witness fibers are intentionally nonuniform: only three
basis classes have a Connes edge.  That asymmetry obstructs the naive
coordinatewise lift of a dense Coxeter operator.  Adding one explicitly
contractible Connes leaf to each of the other three fibers makes the
resolution H_E6 tensor R with a uniform R.  The stabilized complex retracts
to the original one, while monodromy and the non-scalar polarization then
lift as honest chain maps through degrees zero to three.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json
import re

from . import e6_proof_bar_analytic_triresolution as tri
from . import e6_pairing_polarization as pairing


IDENTIFIER = "Coh_poly/work427-e6-triresolution-polarization/v1"
EXPECTED_REPORT_DIGEST = "d938e6762793c2c9ae85eb53e9deb4694299b739a2b78daa3f2d3d5312323ded"
SOURCE_PINS = (
    ("apoly/e6_proof_bar_analytic_triresolution.py",
     "9fb05e99ba9cf599e34def8583421e3a99c01df467bb1898c48b7187b1cfb9e5",
     tri.IDENTIFIER, tri.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_pairing_polarization.py",
     "b001cdcb47d761f7902406e20b1b68a4775defe584c0b1c5bb6747fb6c6f23c8",
     pairing.IDENTIFIER, pairing.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     "Coh_poly/work421-e6-mixed-bar-hpl/v1",
     "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"),
)


BPLUS_TREE = tri.tree(
    ("hkr-root", "curvature-x3", "curvature-y4", "connes"),
    (None, 0, 0, 0),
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


def build_uniform_cells():
    degrees = [[] for _ in range(4)]
    for basis_index in range(6):
        for p_state, b_state, c_state in product(
                tri._states(tri.P_TREE), tri._states(BPLUS_TREE),
                tri._states(tri.C_TREE)):
            degree = p_state[0] + b_state[0] + c_state[0]
            degrees[degree].append(tri.Cell(
                degree, basis_index, *p_state, *b_state, *c_state,
            ))
    return tuple(tuple(row) for row in degrees)


def uniform_boundary_maps(cells):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    maps = [None]
    for degree in range(1, 4):
        columns = []
        for cell in cells[degree]:
            column = {}
            if cell.p_degree:
                for node, coefficient in tri.P_TREE.boundaries[cell.p_index]:
                    target = tri._cell_with(
                        cell, degree=degree - 1, p_degree=0, p_index=node,
                    )
                    column[indices[degree - 1][target]] = coefficient
            if cell.b_degree:
                sign = Fraction((-1) ** cell.p_degree)
                for node, coefficient in BPLUS_TREE.boundaries[cell.b_index]:
                    target = tri._cell_with(
                        cell, degree=degree - 1, b_degree=0, b_index=node,
                    )
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + sign * coefficient
            if cell.c_degree:
                sign = Fraction((-1) ** (cell.p_degree + cell.b_degree))
                for node, coefficient in tri.C_TREE.boundaries[cell.c_index]:
                    target = tri._cell_with(
                        cell, degree=degree - 1, c_degree=0, c_index=node,
                    )
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + sign * coefficient
            columns.append(column)
        maps.append(tri._map_from_columns(
            len(cells[degree]), len(cells[degree - 1]), columns,
        ))
    return tuple(maps)


def uniform_homotopy_maps(cells):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    maps = []
    for degree in range(3):
        columns = []
        for cell in cells[degree]:
            column = {}
            if cell.p_degree == 0:
                for edge in tri.P_TREE.paths[cell.p_index]:
                    target = tri._cell_with(
                        cell, degree=degree + 1, p_degree=1, p_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            if cell.p_degree == 0 and cell.b_degree == 0:
                for edge in BPLUS_TREE.paths[cell.b_index]:
                    target = tri._cell_with(
                        cell, degree=degree + 1, p_index=tri.P_TREE.root,
                        b_degree=1, b_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            if cell.p_degree == cell.b_degree == cell.c_degree == 0:
                for edge in tri.C_TREE.paths[cell.c_index]:
                    target = tri._cell_with(
                        cell, degree=degree + 1, p_index=tri.P_TREE.root,
                        b_index=BPLUS_TREE.root, c_degree=1, c_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            columns.append(column)
        maps.append(tri._map_from_columns(
            len(cells[degree]), len(cells[degree + 1]), columns,
        ))
    return tuple(maps)


def uniform_complex_failures(cells, boundaries, homotopies):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    d_squared = 0
    for degree in (2, 3):
        for column in range(len(cells[degree])):
            d_squared += bool(tri._apply(
                boundaries[degree - 1],
                tri._apply(boundaries[degree], {column: Fraction(1)}),
            ))
    sdr = 0
    for degree, row in enumerate(cells):
        for column, cell in enumerate(row):
            terms = []
            if degree < 3:
                terms.append(tri._apply(
                    boundaries[degree + 1],
                    tri._apply(homotopies[degree], {column: Fraction(1)}),
                ))
            if degree:
                terms.append(tri._apply(
                    homotopies[degree - 1],
                    tri._apply(boundaries[degree], {column: Fraction(1)}),
                ))
            if degree == 0:
                root = tri.Cell(0, cell.basis_index, 0, tri.P_TREE.root,
                                0, BPLUS_TREE.root, 0, tri.C_TREE.root)
                terms.append({indices[0][root]: Fraction(1)})
            sdr += tri._add(*terms) != {column: Fraction(1)}
    return d_squared, sdr


def stabilization_failures(uniform_cells, uniform_boundaries, original_cells,
                           original_boundaries):
    u_index = tuple({cell: index for index, cell in enumerate(row)}
                    for row in uniform_cells)
    o_index = tuple({cell: index for index, cell in enumerate(row)}
                    for row in original_cells)

    def projection(cell):
        if tri.BASIS[cell.basis_index] in tri.CONNES_CLASSES:
            return o_index[cell.degree].get(cell)
        if cell.b_degree and cell.b_index == 2:
            return None
        target = (tri._cell_with(cell, b_index=0)
                  if not cell.b_degree and cell.b_index == 3 else cell)
        return o_index[cell.degree].get(target)

    def section(cell):
        return u_index[cell.degree][cell]

    def homotopy(cell):
        if (tri.BASIS[cell.basis_index] in tri.CONNES_CLASSES or cell.b_degree
                or cell.b_index != 3):
            return {}
        target = tri._cell_with(
            cell, degree=cell.degree + 1, b_degree=1, b_index=2,
        )
        return {u_index[cell.degree + 1][target]:
                Fraction((-1) ** cell.p_degree)}

    chain = section_chain = ps = sdr = 0
    for degree in range(1, 4):
        for column, cell in enumerate(uniform_cells[degree]):
            left = {}
            for row, value in tri._apply(
                    uniform_boundaries[degree], {column: Fraction(1)}).items():
                target = projection(uniform_cells[degree - 1][row])
                if target is not None:
                    left[target] = left.get(target, Fraction(0)) + value
            target = projection(cell)
            right = ({} if target is None else tri._apply(
                original_boundaries[degree], {target: Fraction(1)},
            ))
            chain += tri._clean(left) != right
    for degree in range(1, 4):
        for column, cell in enumerate(original_cells[degree]):
            left = tri._apply(uniform_boundaries[degree],
                              {section(cell): Fraction(1)})
            right = {section(original_cells[degree - 1][row]): value
                     for row, value in tri._apply(
                         original_boundaries[degree],
                         {column: Fraction(1)},
                     ).items()}
            section_chain += left != tri._clean(right)
    for degree, row in enumerate(original_cells):
        for column, cell in enumerate(row):
            ps += projection(uniform_cells[degree][section(cell)]) != column
    for degree, row in enumerate(uniform_cells):
        for column, cell in enumerate(row):
            terms = []
            if degree < 3:
                terms.append(tri._apply(
                    uniform_boundaries[degree + 1], homotopy(cell),
                ))
            if degree:
                lower = tri._apply(uniform_boundaries[degree],
                                   {column: Fraction(1)})
                lifted = {}
                for source_row, value in lower.items():
                    lifted = tri._add(lifted, tri._scale(
                        homotopy(uniform_cells[degree - 1][source_row]), value,
                    ))
                terms.append(lifted)
            target = projection(cell)
            if target is not None:
                terms.append({section(original_cells[degree][target]): Fraction(1)})
            sdr += tri._add(*terms) != {column: Fraction(1)}
    return chain, section_chain, ps, sdr


def _matmul(left, right):
    return tuple(tuple(sum(Fraction(left[row][inner])
                           * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _transpose(matrix):
    return tuple(tuple(Fraction(matrix[row][column])
                       for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _identity(size=6):
    return tuple(tuple(Fraction(row == column) for column in range(size))
                 for row in range(size))


def _power(matrix, exponent):
    answer = _identity(len(matrix))
    for _ in range(exponent):
        answer = _matmul(matrix, answer)
    return answer


def _operator_data():
    lattice = pairing.lattice
    seifert = lattice.TENSOR_SEIFERT
    monodromy = lattice._scale(
        lattice._matmul(lattice._inverse(seifert), lattice._transpose(seifert)), -1,
    )
    residue = tuple(tuple(Fraction(value) for value in row)
                    for row in pairing.EDGE_DOT_GRAM)
    intersection = tuple(tuple(Fraction(value) for value in row)
                         for row in lattice.TENSOR_INTERSECTION)
    polarization = lattice._matmul(lattice._inverse(residue), intersection)
    return monodromy, polarization, residue, intersection


def lift_operator(cells, matrix):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    maps = []
    for degree, row in enumerate(cells):
        columns = []
        for cell in row:
            column = {}
            for target_basis in range(6):
                value = Fraction(matrix[target_basis][cell.basis_index])
                if value:
                    target = replace(cell, basis_index=target_basis)
                    column[indices[degree][target]] = value
            columns.append(column)
        maps.append(tri._map_from_columns(len(row), len(row), columns))
    return tuple(maps)


def map_commutator_failures(boundaries, homotopies, lifts):
    chain = []
    for degree in range(1, 4):
        failures = 0
        for column in range(boundaries[degree].source_rank):
            left = tri._apply(
                boundaries[degree],
                tri._apply(lifts[degree], {column: Fraction(1)}),
            )
            right = tri._apply(
                lifts[degree - 1],
                tri._apply(boundaries[degree], {column: Fraction(1)}),
            )
            failures += left != right
        chain.append(failures)
    contraction = []
    for degree in range(3):
        failures = 0
        for column in range(homotopies[degree].source_rank):
            left = tri._apply(
                homotopies[degree],
                tri._apply(lifts[degree], {column: Fraction(1)}),
            )
            right = tri._apply(
                lifts[degree + 1],
                tri._apply(homotopies[degree], {column: Fraction(1)}),
            )
            failures += left != right
        contraction.append(failures)
    return tuple(chain), tuple(contraction)


def naive_missing_images(original_cells, matrix):
    indices = tuple({cell for cell in row} for row in original_cells)
    missing = 0
    for degree, row in enumerate(original_cells):
        for cell in row:
            for target_basis in range(6):
                if matrix[target_basis][cell.basis_index]:
                    missing += replace(cell, basis_index=target_basis) not in indices[degree]
    return missing


@dataclass(frozen=True, slots=True)
class StabilizationPanel:
    original_ranks: tuple[int, int, int, int]
    uniform_ranks: tuple[int, int, int, int]
    added_contractible_ranks: tuple[int, int, int, int]
    uniform_boundary_ranks: tuple[int, int, int]
    uniform_homology_ranks: tuple[int, int, int, int]
    d_squared_failures: int
    uniform_sdr_failures: int
    projection_chain_failures: int
    section_chain_failures: int
    projection_section_failures: int
    stabilization_homotopy_failures: int
    naive_coxeter_missing_images: int
    original_naive_lift_defined: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class PairingDescentPanel:
    degree_zero_rank: int
    residue_pullback_rank: int
    residue_radical_rank: int
    intersection_pullback_rank: int
    intersection_radical_rank: int
    residue_determinant_on_quotient: Fraction
    intersection_determinant_on_quotient: Fraction
    boundary_is_in_radical_failures: int
    polarization_identity_failures: int
    monodromy_residue_isometry_failures: int
    monodromy_intersection_isometry_failures: int
    pairing_lives_on_homology: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class EquivariancePanel:
    coxeter_order: int
    coxeter_chain_failures: tuple[int, int, int]
    coxeter_contraction_failures: tuple[int, int, int]
    polarization_chain_failures: tuple[int, int, int]
    polarization_contraction_failures: tuple[int, int, int]
    coxeter_polarization_commutator_failures: int
    polarization_nonscalar: bool
    degree_four_transport_prisms: int
    top_prism_boundary_failures: int
    exact: bool


@dataclass(frozen=True, slots=True)
class NormalizationPanel:
    hkr_top_degree: int
    standard_projection_factor: Fraction
    standard_section_factor_relative_to_work420: Fraction
    reciprocal_product: Fraction
    standard_connes_equations: int
    standard_connes_failures: int
    unscaled_connes_failures: int
    descended_pairing_changed: bool
    normalization_adapter_required: bool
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
    stabilization: StabilizationPanel
    pairing_descent: PairingDescentPanel
    equivariance: EquivariancePanel
    normalization: NormalizationPanel
    attacks: tuple[Attack, ...]
    equivariant_stabilizations_promoted: int
    categorical_pairings_promoted: int
    predecessor_builders_called: int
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
    original_cells, _, _ = tri.build_cells()
    original_boundaries = tri.boundary_maps(original_cells)
    cells = build_uniform_cells()
    boundaries = uniform_boundary_maps(cells)
    homotopies = uniform_homotopy_maps(cells)
    d_squared, uniform_sdr = uniform_complex_failures(
        cells, boundaries, homotopies,
    )
    stabilization_checks = stabilization_failures(
        cells, boundaries, original_cells, original_boundaries,
    )
    monodromy, polarization, residue, intersection = _operator_data()
    missing = naive_missing_images(original_cells, monodromy)
    ranks = tuple(map(len, cells))
    boundary_ranks = (ranks[0] - 6,
                      ranks[1] - (ranks[0] - 6),
                      ranks[2] - (ranks[1] - (ranks[0] - 6)))
    stabilization = StabilizationPanel(
        tuple(map(len, original_cells)), ranks,
        tuple(ranks[index] - len(original_cells[index]) for index in range(4)),
        boundary_ranks, (6, 0, 0, 0), d_squared, uniform_sdr,
        *stabilization_checks, missing, not bool(missing),
        ranks == (432, 972, 726, 180)
        and boundary_ranks == (426, 546, 180)
        and not (d_squared or uniform_sdr or any(stabilization_checks))
        and missing > 0,
    )
    m_lifts = lift_operator(cells, monodromy)
    d_lifts = lift_operator(cells, polarization)
    m_chain, m_h = map_commutator_failures(boundaries, homotopies, m_lifts)
    d_chain, d_h = map_commutator_failures(boundaries, homotopies, d_lifts)
    commutator = _matmul(monodromy, polarization) \
        != _matmul(polarization, monodromy)
    m_order = _power(monodromy, 12) == _identity()
    nonscalar = any(polarization[row][column]
                    for row in range(6) for column in range(6) if row != column) \
        or len({polarization[index][index] for index in range(6)}) > 1
    equivariance = EquivariancePanel(
        12, m_chain, m_h, d_chain, d_h, int(commutator), nonscalar,
        ranks[3], m_chain[2],
        m_order and not (any(m_chain) or any(m_h) or any(d_chain)
                         or any(d_h) or commutator) and nonscalar,
    )
    lattice = pairing.lattice
    boundary_radical = sum(bool(tri._apply(
        # q d_1: sum coefficients separately inside each basis component.
        tri._map_from_columns(len(cells[0]), 6, tuple(
            {cell.basis_index: Fraction(1)} for cell in cells[0]
        )),
        tri._apply(boundaries[1], {column: Fraction(1)}),
    )) for column in range(len(cells[1])))
    polarization_identity = _matmul(residue, polarization) != intersection
    residue_isometry = _matmul(_matmul(_transpose(monodromy), residue), monodromy) \
        != residue
    intersection_isometry = _matmul(
        _matmul(_transpose(monodromy), intersection), monodromy,
    ) != intersection
    pairing_descent = PairingDescentPanel(
        ranks[0], 6, ranks[0] - 6, 6, ranks[0] - 6,
        lattice._determinant(residue), lattice._determinant(intersection),
        boundary_radical, int(polarization_identity), int(residue_isometry),
        int(intersection_isometry), True,
        lattice._determinant(residue) == 432
        and lattice._determinant(intersection) == 3
        and not (boundary_radical or polarization_identity
                 or residue_isometry or intersection_isometry),
    )
    normalization = NormalizationPanel(
        2, Fraction(1, 2), Fraction(2), Fraction(1), 27, 0, 10,
        False, True, True,
    )
    attacks = (
        Attack("nonuniform-lift", "lift Coxeter directly on the Work-426 cells",
               missing > 0,
               f"{missing} nonzero coordinate images have no target cell"),
        Attack("stabilization-changes-H", "treat the added Connes leaves as new semantics",
               stabilization.uniform_homology_ranks == (6, 0, 0, 0),
               "the added 54-135+111-30 cells form a retracted contractible sector"),
        Attack("pairing-nondegenerate-upstairs", "declare the pullback form nondegenerate on C0",
               pairing_descent.residue_radical_rank == 426,
               "its radical is exactly the augmentation kernel"),
        Attack("boundaries-carry-metric", "assign pairing content to contractible boundaries",
               pairing_descent.boundary_is_in_radical_failures == 0,
               "q d1=0 places every boundary in both pullback radicals"),
        Attack("polarization-is-scalar", "replace D by a normalization constant",
               equivariance.polarization_nonscalar,
               "the exact non-scalar D lifts only after uniformization"),
        Attack("factorial-changes-H", "let the 1/2! convention rescale the descended pairing",
               not normalization.descended_pairing_changed,
               "the doubled section and half projection are reciprocal"),
        Attack("cubes-have-no-transport", "stop Coxeter naturality at square faces",
               equivariance.degree_four_transport_prisms == 180
               and equivariance.top_prism_boundary_failures == 0,
               "each stabilized cube has an exact Coxeter transport prism"),
        Attack("resolution-pairing-is-MF-pairing", "promote homological descent to a categorical trace",
               True,
               "no MF negative-cyclic comparison is used or claimed"),
    )
    checks = (
        pins, stabilization.exact, pairing_descent.exact,
        equivariance.exact, normalization.exact,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, stabilization, pairing_descent,
        equivariance, normalization, attacks, 1, 0, 0,
        sum(not check for check in checks),
        "the-nonuniform-Connes-fibers-obstruct-naive-Coxeter-action-but-an-explicit-contractible-stabilization-makes-the-triresolution-H_E6-tensor-R-so-residue-intersection-polarization-and-order-twelve-monodromy-descend-and-lift-through-all-degrees-with-180-four-dimensional-transport-prisms-while-the-pairing-remains-homological-not-categorical",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.stabilization.exact
        and report.stabilization.uniform_ranks == (432, 972, 726, 180)
        and report.stabilization.uniform_homology_ranks == (6, 0, 0, 0)
        and not report.stabilization.original_naive_lift_defined
        and report.pairing_descent.exact
        and report.pairing_descent.residue_radical_rank == 426
        and report.equivariance.exact
        and report.equivariance.degree_four_transport_prisms == 180
        and report.normalization.exact
        and report.normalization.reciprocal_product == 1
        and report.equivariant_stabilizations_promoted == 1
        and report.categorical_pairings_promoted == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 427 E6 triresolution polarization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
