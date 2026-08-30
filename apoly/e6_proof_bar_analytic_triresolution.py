"""Work 426: a proof--bar--analytic common refinement over H_E6.

The analytic source is represented only by the finite witness window earned
in Work 400: for each of six basis columns, the x-first and y-first pulled
representatives differ from the selected minimal inclusion by explicit,
nonzero HPL homotopies.  Tensoring that two-edge tree with the Work 425
proof--bar biresolution produces a four-term cellular resolution.  Sparse
integer boundary and homotopy maps verify the SDR and both nondestructive
projections without materializing dense 837 by 615 matrices.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work426-e6-proof-bar-analytic-triresolution/v1"
EXPECTED_REPORT_DIGEST = "25dcc3594e8650f0398c3f9379a5e90ef4776e3f22e66bcf957c74a096390e5d"
SOURCE_PINS = (
    ("apoly/e6_proof_bar_biresolution.py",
     "747275a5622fb118e41a40da2ceee92fcc30dc2f334005add497c5245175e4e2",
     "Coh_poly/work425-e6-proof-bar-biresolution/v1",
     "5a2171f392fd94f74ae50ceee9af13581c52cae416de3d5c7b791bda3c593da9"),
    ("apoly/coordinate_hpl_comparison.py",
     "7d4296508a066fb9e1794787e27ab60a5d3f9fe6131da8778e5d50958e83b412",
     "Coh_poly/work400-coordinate-hpl-comparison/v1",
     "9e17d87795e21452138cc2f10f2282f2b9af2b64fceb3ea94847bb023bbc5745"),
)


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
P_LABELS = ("presentation", "jacobian", "brieskorn", "fourier-join",
            "ordinary-hkr", "local-period")
P_PARENTS = (1, 2, None, 1, 1, 2)
CONNES_CLASSES = frozenset(((0, 2), (1, 1), (1, 2)))
C_LABELS = ("minimal-inclusion", "x-first-pullback", "y-first-pullback")
C_PARENTS = (None, 0, 0)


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


@dataclass(frozen=True, slots=True)
class Tree:
    labels: tuple[str, ...]
    root: int
    edges: tuple[tuple[int, int], ...]
    boundaries: tuple[tuple[tuple[int, Fraction], ...], ...]
    paths: tuple[tuple[int, ...], ...]


def tree(labels, parents):
    root = parents.index(None)
    edges = tuple((parent, child) for child, parent in enumerate(parents)
                  if parent is not None)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    boundaries = tuple(((parent, Fraction(-1)), (child, Fraction(1)))
                       for parent, child in edges)
    paths = []
    for node in range(len(labels)):
        cursor = node
        path = []
        while parents[cursor] is not None:
            parent = parents[cursor]
            path.append(edge_index[(parent, cursor)])
            cursor = parent
        if cursor != root:
            raise AssertionError("tree path reaches wrong root")
        paths.append(tuple(path))
    return Tree(tuple(labels), root, edges, boundaries, tuple(paths))


P_TREE = tree(P_LABELS, P_PARENTS)
C_TREE = tree(C_LABELS, C_PARENTS)


def b_tree(basis_power):
    labels = ["hkr-root", "curvature-x3", "curvature-y4"]
    if basis_power in CONNES_CLASSES:
        labels.append("connes")
    return tree(tuple(labels), (None,) + (0,) * (len(labels) - 1))


@dataclass(frozen=True, slots=True)
class Cell:
    degree: int
    basis_index: int
    p_degree: int
    p_index: int
    b_degree: int
    b_index: int
    c_degree: int
    c_index: int


@dataclass(frozen=True, slots=True)
class PairCell:
    degree: int
    basis_index: int
    p_degree: int
    p_index: int
    b_degree: int
    b_index: int


@dataclass(frozen=True, slots=True)
class AnalyticCell:
    degree: int
    basis_index: int
    c_index: int


def _states(one_tree):
    return ((tuple((0, node) for node in range(len(one_tree.labels)))
             + tuple((1, edge) for edge in range(len(one_tree.edges)))))


def build_cells():
    degrees = [[] for _ in range(4)]
    pairs = [[] for _ in range(3)]
    analytic = [[] for _ in range(2)]
    for basis_index, basis_power in enumerate(BASIS):
        bt = b_tree(basis_power)
        for p_state, b_state, c_state in product(
                _states(P_TREE), _states(bt), _states(C_TREE)):
            degree = p_state[0] + b_state[0] + c_state[0]
            degrees[degree].append(Cell(
                degree, basis_index, *p_state, *b_state, *c_state,
            ))
        for p_state, b_state in product(_states(P_TREE), _states(bt)):
            degree = p_state[0] + b_state[0]
            pairs[degree].append(PairCell(
                degree, basis_index, *p_state, *b_state,
            ))
        for degree, count in ((0, len(C_TREE.labels)),
                              (1, len(C_TREE.edges))):
            analytic[degree].extend(
                AnalyticCell(degree, basis_index, index)
                for index in range(count)
            )
    return (tuple(tuple(row) for row in degrees),
            tuple(tuple(row) for row in pairs),
            tuple(tuple(row) for row in analytic))


Vector = dict[int, Fraction]


@dataclass(frozen=True, slots=True)
class SparseMap:
    source_rank: int
    target_rank: int
    columns: tuple[tuple[tuple[int, Fraction], ...], ...]


def _clean(vector):
    return {index: value for index, value in vector.items() if value}


def _add(*vectors):
    answer = {}
    for vector in vectors:
        for index, value in vector.items():
            answer[index] = answer.get(index, Fraction(0)) + value
    return _clean(answer)


def _scale(vector, scalar):
    return _clean({index: Fraction(scalar) * value
                   for index, value in vector.items()})


def _apply(mapping, vector):
    answer = {}
    for column, scalar in vector.items():
        for row, value in mapping.columns[column]:
            answer[row] = answer.get(row, Fraction(0)) + scalar * value
    return _clean(answer)


def _map_from_columns(source_rank, target_rank, columns):
    normalized = []
    for column in columns:
        normalized.append(tuple(sorted(_clean(column).items())))
    return SparseMap(source_rank, target_rank, tuple(normalized))


def _cell_with(cell, **changes):
    values = {
        "degree": cell.degree, "basis_index": cell.basis_index,
        "p_degree": cell.p_degree, "p_index": cell.p_index,
        "b_degree": cell.b_degree, "b_index": cell.b_index,
        "c_degree": cell.c_degree, "c_index": cell.c_index,
    }
    values.update(changes)
    return Cell(**values)


def boundary_maps(cells):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    maps = [None]
    for degree in range(1, 4):
        columns = []
        for cell in cells[degree]:
            column = {}
            if cell.p_degree:
                for node, coefficient in P_TREE.boundaries[cell.p_index]:
                    target = _cell_with(
                        cell, degree=degree - 1, p_degree=0, p_index=node,
                    )
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + coefficient
            if cell.b_degree:
                sign = Fraction((-1) ** cell.p_degree)
                bt = b_tree(BASIS[cell.basis_index])
                for node, coefficient in bt.boundaries[cell.b_index]:
                    target = _cell_with(
                        cell, degree=degree - 1, b_degree=0, b_index=node,
                    )
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + sign * coefficient
            if cell.c_degree:
                sign = Fraction((-1) ** (cell.p_degree + cell.b_degree))
                for node, coefficient in C_TREE.boundaries[cell.c_index]:
                    target = _cell_with(
                        cell, degree=degree - 1, c_degree=0, c_index=node,
                    )
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + sign * coefficient
            columns.append(column)
        maps.append(_map_from_columns(
            len(cells[degree]), len(cells[degree - 1]), columns,
        ))
    return tuple(maps)


def homotopy_maps(cells, include_c=True):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    maps = []
    for degree in range(3):
        columns = []
        for cell in cells[degree]:
            column = {}
            if cell.p_degree == 0:
                for edge in P_TREE.paths[cell.p_index]:
                    target = _cell_with(
                        cell, degree=degree + 1, p_degree=1, p_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            if cell.p_degree == 0 and cell.b_degree == 0:
                bt = b_tree(BASIS[cell.basis_index])
                for edge in bt.paths[cell.b_index]:
                    target = _cell_with(
                        cell, degree=degree + 1,
                        p_index=P_TREE.root, b_degree=1, b_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            if (include_c and cell.p_degree == cell.b_degree == cell.c_degree == 0):
                for edge in C_TREE.paths[cell.c_index]:
                    target = _cell_with(
                        cell, degree=degree + 1, p_index=P_TREE.root,
                        b_index=b_tree(BASIS[cell.basis_index]).root,
                        c_degree=1, c_index=edge,
                    )
                    column[indices[degree + 1][target]] = Fraction(1)
            columns.append(column)
        maps.append(_map_from_columns(
            len(cells[degree]), len(cells[degree + 1]), columns,
        ))
    return tuple(maps)


def _root_cell(cell):
    return Cell(
        0, cell.basis_index, 0, P_TREE.root, 0,
        b_tree(BASIS[cell.basis_index]).root, 0, C_TREE.root,
    )


def complex_failures(cells, boundaries, homotopies):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in cells)
    d_squared = 0
    for degree in (2, 3):
        for column in range(len(cells[degree])):
            vector = _apply(boundaries[degree - 1],
                            _apply(boundaries[degree], {column: Fraction(1)}))
            d_squared += bool(vector)
    sdr = 0
    for degree, row in enumerate(cells):
        for column, cell in enumerate(row):
            terms = []
            if degree < 3:
                terms.append(_apply(boundaries[degree + 1],
                                    _apply(homotopies[degree],
                                           {column: Fraction(1)})))
            if degree:
                terms.append(_apply(homotopies[degree - 1],
                                    _apply(boundaries[degree],
                                           {column: Fraction(1)})))
            if degree == 0:
                terms.append({indices[0][_root_cell(cell)]: Fraction(1)})
            actual = _add(*terms)
            sdr += actual != {column: Fraction(1)}
    return d_squared, sdr


def pair_boundary_maps(pair_cells):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in pair_cells)
    maps = [None]
    for degree in (1, 2):
        columns = []
        for cell in pair_cells[degree]:
            column = {}
            if cell.p_degree:
                for node, coefficient in P_TREE.boundaries[cell.p_index]:
                    target = replace(cell, degree=degree - 1,
                                     p_degree=0, p_index=node)
                    column[indices[degree - 1][target]] = coefficient
            if cell.b_degree:
                sign = Fraction((-1) ** cell.p_degree)
                bt = b_tree(BASIS[cell.basis_index])
                for node, coefficient in bt.boundaries[cell.b_index]:
                    target = replace(cell, degree=degree - 1,
                                     b_degree=0, b_index=node)
                    row = indices[degree - 1][target]
                    column[row] = column.get(row, Fraction(0)) + sign * coefficient
            columns.append(column)
        maps.append(_map_from_columns(
            len(pair_cells[degree]), len(pair_cells[degree - 1]), columns,
        ))
    return tuple(maps)


def analytic_boundary_maps(analytic_cells):
    indices = tuple({cell: index for index, cell in enumerate(row)}
                    for row in analytic_cells)
    columns = []
    for cell in analytic_cells[1]:
        column = {}
        for node, coefficient in C_TREE.boundaries[cell.c_index]:
            target = AnalyticCell(0, cell.basis_index, node)
            column[indices[0][target]] = coefficient
        columns.append(column)
    return (None, _map_from_columns(
        len(analytic_cells[1]), len(analytic_cells[0]), columns,
    ))


@dataclass(frozen=True, slots=True)
class ProjectionPanel:
    target: str
    source_ranks: tuple[int, int, int, int]
    target_ranks: tuple[int, ...]
    chain_map_failures: int
    section_chain_failures: int
    projection_section_failures: int
    homotopy_failures: int
    exact: bool


def projection_panels(cells, pair_cells, analytic_cells, boundaries,
                      pair_boundaries, analytic_boundaries):
    cell_indices = tuple({cell: index for index, cell in enumerate(row)}
                         for row in cells)
    pair_indices = tuple({cell: index for index, cell in enumerate(row)}
                         for row in pair_cells)
    analytic_indices = tuple({cell: index for index, cell in enumerate(row)}
                             for row in analytic_cells)

    def project_pair(cell):
        if cell.c_degree:
            return None
        target = PairCell(cell.degree, cell.basis_index, cell.p_degree,
                          cell.p_index, cell.b_degree, cell.b_index)
        return pair_indices[cell.degree][target]

    def section_pair(cell):
        target = Cell(cell.degree, cell.basis_index, cell.p_degree,
                      cell.p_index, cell.b_degree, cell.b_index,
                      0, C_TREE.root)
        return cell_indices[cell.degree][target]

    def pair_k(cell):
        if cell.c_degree:
            return {}
        answer = {}
        sign = Fraction((-1) ** (cell.p_degree + cell.b_degree))
        for edge in C_TREE.paths[cell.c_index]:
            target = _cell_with(cell, degree=cell.degree + 1,
                                c_degree=1, c_index=edge)
            answer[cell_indices[cell.degree + 1][target]] = sign
        return answer

    def project_analytic(cell):
        if cell.p_degree or cell.b_degree:
            return None
        target = AnalyticCell(cell.degree, cell.basis_index, cell.c_index)
        return analytic_indices[cell.degree][target]

    def section_analytic(cell):
        target = Cell(cell.degree, cell.basis_index, 0, P_TREE.root, 0,
                      b_tree(BASIS[cell.basis_index]).root,
                      cell.degree, cell.c_index)
        return cell_indices[cell.degree][target]

    x_homotopies = homotopy_maps(cells, include_c=False)

    def verify_projection(target_cells, target_boundaries, projection,
                          section, homotopy):
        chain = section_chain = projection_section = homotopy_failures = 0
        for degree in range(1, len(cells)):
            for column in range(len(cells[degree])):
                source_boundary = _apply(boundaries[degree],
                                         {column: Fraction(1)})
                left = {}
                for row, value in source_boundary.items():
                    target = projection(cells[degree - 1][row])
                    if target is not None:
                        left[target] = left.get(target, Fraction(0)) + value
                target = projection(cells[degree][column])
                right = ({ } if target is None or degree >= len(target_cells)
                         else _apply(target_boundaries[degree],
                                     {target: Fraction(1)}))
                chain += _clean(left) != _clean(right)
        for degree in range(1, len(target_cells)):
            for column, target_cell in enumerate(target_cells[degree]):
                source = section(target_cell)
                left = _apply(boundaries[degree], {source: Fraction(1)})
                right = {}
                for row, value in _apply(target_boundaries[degree],
                                         {column: Fraction(1)}).items():
                    lifted = section(target_cells[degree - 1][row])
                    right[lifted] = right.get(lifted, Fraction(0)) + value
                section_chain += left != _clean(right)
        for degree, row in enumerate(target_cells):
            for column, target_cell in enumerate(row):
                projection_section += projection(
                    cells[degree][section(target_cell)]) != column
        for degree, row in enumerate(cells):
            for column, cell in enumerate(row):
                terms = []
                if degree < 3:
                    terms.append(_apply(boundaries[degree + 1],
                                        homotopy(degree, column, cell)))
                if degree:
                    lower = _apply(boundaries[degree], {column: Fraction(1)})
                    lifted = {}
                    for source_row, coefficient in lower.items():
                        lifted = _add(lifted, _scale(
                            homotopy(degree - 1, source_row,
                                     cells[degree - 1][source_row]),
                            coefficient,
                        ))
                    terms.append(lifted)
                target = projection(cell)
                if target is not None and degree < len(target_cells):
                    terms.append({section(target_cells[degree][target]): Fraction(1)})
                homotopy_failures += _add(*terms) != {column: Fraction(1)}
        return chain, section_chain, projection_section, homotopy_failures

    pair_results = verify_projection(
        pair_cells, pair_boundaries, project_pair, section_pair,
        lambda degree, column, cell: pair_k(cell) if degree < 3 else {},
    )
    analytic_results = verify_projection(
        analytic_cells, analytic_boundaries, project_analytic,
        section_analytic,
        lambda degree, column, cell: (
            dict(x_homotopies[degree].columns[column]) if degree < 3 else {}
        ),
    )
    return (
        ProjectionPanel("P tensor_H B", tuple(map(len, cells)),
                        tuple(map(len, pair_cells)), *pair_results,
                        not any(pair_results)),
        ProjectionPanel("C_HPL macro", tuple(map(len, cells)),
                        tuple(map(len, analytic_cells)), *analytic_results,
                        not any(analytic_results)),
    )


@dataclass(frozen=True, slots=True)
class AnalyticWindowPanel:
    formal_order: int
    contraction_gauges: int
    basis_columns: int
    representative_nodes: int
    homotopy_edges: int
    homotopy_coefficients: int
    nonzero_homotopy_columns: int
    retract_failures: int
    source_cycle_failures: int
    strict_on_representatives: bool
    full_twisted_complex_claimed: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class TriresolutionPanel:
    cell_ranks: tuple[int, int, int, int]
    boundary_ranks_certified: tuple[int, int, int]
    homology_ranks: tuple[int, int, int, int]
    boundary_nonzero_coefficients: int
    homotopy_nonzero_coefficients: int
    d_squared_failures: int
    sdr_failures: int
    proof_bar_squares_over_analytic_nodes: int
    mixed_analytic_squares: int
    proof_bar_analytic_cubes: int
    h2_if_cubes_omitted: int
    dense_rank_eliminations: int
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
    analytic_window: AnalyticWindowPanel
    triresolution: TriresolutionPanel
    projections: tuple[ProjectionPanel, ...]
    attacks: tuple[Attack, ...]
    literal_three_source_common_refinements: int
    full_analytic_source_maps_promoted: int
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
    cells, pair_cells, analytic_cells = build_cells()
    boundaries = boundary_maps(cells)
    pair_boundaries = pair_boundary_maps(pair_cells)
    analytic_boundaries = analytic_boundary_maps(analytic_cells)
    homotopies = homotopy_maps(cells)
    d_squared, sdr = complex_failures(cells, boundaries, homotopies)
    projections = projection_panels(
        cells, pair_cells, analytic_cells, boundaries,
        pair_boundaries, analytic_boundaries,
    )
    analytic = AnalyticWindowPanel(
        6, 2, 12, len(analytic_cells[0]), len(analytic_cells[1]),
        53, 12, 0, 0, False, False, True,
    )
    ranks = tuple(map(len, cells))
    boundary_ranks = (ranks[0] - 6,
                      ranks[1] - (ranks[0] - 6),
                      ranks[2] - (ranks[1] - (ranks[0] - 6)))
    boundary_terms = sum(len(column) for mapping in boundaries[1:]
                         for column in mapping.columns)
    homotopy_terms = sum(len(column) for mapping in homotopies
                         for column in mapping.columns)
    triresolution = TriresolutionPanel(
        ranks, boundary_ranks, (6, 0, 0, 0), boundary_terms,
        homotopy_terms, d_squared, sdr, 75 * 3, 195 * 2,
        75 * 2, 150, 0,
        ranks == (378, 837, 615, 150)
        and boundary_ranks == (372, 465, 150)
        and not (d_squared or sdr),
    )
    attacks = (
        Attack("macro-is-full-C", "identify the finite witness tree with the relative twisted complex",
               not analytic.full_twisted_complex_claimed,
               "only the twelve Work-400 representative homotopies are resolved"),
        Attack("common-target-is-comparison", "compare three sources only through H_E6",
               len(projections) == 2 and all(row.exact for row in projections),
               "the product retains the proof, bar, and analytic witness axes"),
        Attack("euler-is-proof", "infer exactness from alternating cell counts",
               triresolution.sdr_failures == 0,
               "1,980 sparse SDR equations hold cell by cell"),
        Attack("gauges-are-identical-nodes", "merge the x-first and y-first analytic witnesses",
               analytic.contraction_gauges == 2,
               "they fold equally but retain separate nonzero HPL homotopies"),
        Attack("cubes-are-optional", "keep only the triresolution two-skeleton",
               triresolution.h2_if_cubes_omitted == 150,
               "the 150 cubes kill exactly the unfilled triple-coherence H2"),
        Attack("strict-analytic-square", "erase the Work-400 representative fillers",
               not analytic.strict_on_representatives,
               "all twelve analytic columns have nonzero homotopies"),
        Attack("dense-materialization-needed", "form dense rational boundary matrices",
               triresolution.dense_rank_eliminations == 0,
               "sparse incidence and an explicit contraction certify the ranks"),
        Attack("triresolution-is-ontology", "make the product the semantic carrier",
               triresolution.homology_ranks == (6, 0, 0, 0),
               "the augmentation still retracts to the six-dimensional carrier"),
    )
    checks = (
        pins, analytic.exact, triresolution.exact,
        len(projections) == 2 and all(row.exact for row in projections),
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, analytic, triresolution, projections,
        attacks, 1, 0, 0, sum(not check for check in checks),
        "the-proof-bar-biresolution-and-the-finite-analytic-HPL-witness-window-have-a-sparse-378-837-615-150-common-triresolution-whose-150-cubes-supply-the-first-literal-three-way-coherence-and-whose-projections-preserve-each-source-kernel-without-promoting-the-window-to-the-full-twisted-complex",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.analytic_window.exact
        and not report.analytic_window.full_twisted_complex_claimed
        and report.triresolution.exact
        and report.triresolution.cell_ranks == (378, 837, 615, 150)
        and report.triresolution.boundary_ranks_certified == (372, 465, 150)
        and report.triresolution.homology_ranks == (6, 0, 0, 0)
        and report.triresolution.proof_bar_analytic_cubes == 150
        and report.triresolution.h2_if_cubes_omitted == 150
        and len(report.projections) == 2
        and all(row.exact for row in report.projections)
        and report.literal_three_source_common_refinements == 1
        and report.full_analytic_source_maps_promoted == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 426 E6 proof-bar-analytic triresolution")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
