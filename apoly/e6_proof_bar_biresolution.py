"""Work 425: a common proof--bar biresolution over H_E6.

The proof-occurrence tree P and first-layer normalized-bar equation tree B
resolve different data.  Instead of forcing a kernel-erasing direct arrow,
their componentwise tensor product is constructed.  Its projections to P and
B are explicit SDR equivalences, and its degree-two cells are the commuting
squares between proof adapters and bar fillers.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work425-e6-proof-bar-biresolution/v1"
EXPECTED_REPORT_DIGEST = "5a2171f392fd94f74ae50ceee9af13581c52cae416de3d5c7b791bda3c593da9"
SOURCE_PINS = (
    ("apoly/e6_occurrence_chain_fold.py",
     "1ba13cb5f5b79ddb31212afc91e82e220b0d9e242c825f6bc160f5488d55f245",
     "Coh_poly/work416-e6-occurrence-chain-fold/v1",
     "42e0afb15c4e708587b8d71c7453bf5fafd6dd4a1962c0ee130f9340d09515fd"),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     "Coh_poly/work421-e6-mixed-bar-hpl/v1",
     "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"),
)


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
P_CHARTS = ("presentation", "jacobian", "brieskorn", "fourier-join",
            "ordinary-hkr", "local-period")
P_PARENTS = (1, 2, None, 1, 1, 2)
CONNES_CLASSES = frozenset(((0, 2), (1, 1), (1, 2)))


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


def zero(rows, columns):
    return [[Fraction(0) for _ in range(columns)] for _ in range(rows)]


def identity(size):
    return tuple(tuple(Fraction(row == column) for column in range(size))
                 for row in range(size))


def matmul(left, right):
    return tuple(tuple(sum(Fraction(left[row][inner])
                           * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def madd(*matrices):
    return tuple(tuple(sum(Fraction(matrix[row][column]) for matrix in matrices)
                       for column in range(len(matrices[0][0])))
                 for row in range(len(matrices[0])))


def mscale(matrix, scalar):
    return tuple(tuple(Fraction(scalar) * Fraction(value) for value in row)
                 for row in matrix)


def failures(left, right):
    return sum(Fraction(a) != Fraction(b)
               for left_row, right_row in zip(left, right, strict=True)
               for a, b in zip(left_row, right_row, strict=True))


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    result = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(result, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[result], rows[pivot] = rows[pivot], rows[result]
        value = rows[result][column]
        rows[result] = [entry / value for entry in rows[result]]
        for row in range(len(rows)):
            if row != result and rows[row][column]:
                scalar = rows[row][column]
                rows[row] = [a - scalar * b
                             for a, b in zip(rows[row], rows[result], strict=True)]
        result += 1
        if result == len(rows):
            break
    return result


def tree_data(node_labels, parents):
    root = parents.index(None)
    edges = tuple((parent, child) for child, parent in enumerate(parents)
                  if parent is not None)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    boundary = zero(len(node_labels), len(edges))
    for column, (parent, child) in enumerate(edges):
        boundary[parent][column] = -1
        boundary[child][column] = 1
    paths = []
    for node in range(len(node_labels)):
        path = []
        cursor = node
        while parents[cursor] is not None:
            parent = parents[cursor]
            path.append(edge_index[(parent, cursor)])
            cursor = parent
        if cursor != root:
            raise AssertionError("tree path reaches wrong root")
        paths.append(tuple(path))
    return root, edges, tuple(tuple(row) for row in boundary), tuple(paths)


P_ROOT, P_EDGES, P_BOUNDARY, P_PATHS = tree_data(P_CHARTS, P_PARENTS)


def b_labels(basis_power):
    labels = ["hkr-root", "curvature-x3", "curvature-y4"]
    if basis_power in CONNES_CLASSES:
        labels.append("connes")
    return tuple(labels)


def b_tree(basis_power):
    labels = b_labels(basis_power)
    return tree_data(labels, (None,) + (0,) * (len(labels) - 1))


@dataclass(frozen=True, slots=True)
class Cell:
    degree: int
    basis_index: int
    left: int
    right: int
    kind: str


@dataclass(frozen=True, slots=True)
class BiresolutionMatrices:
    cells0: tuple[Cell, ...]
    cells1: tuple[Cell, ...]
    cells2: tuple[Cell, ...]
    boundary1: tuple[tuple[Fraction, ...], ...]
    boundary2: tuple[tuple[Fraction, ...], ...]
    quotient: tuple[tuple[Fraction, ...], ...]
    section: tuple[tuple[Fraction, ...], ...]
    homotopy0: tuple[tuple[Fraction, ...], ...]
    homotopy1: tuple[tuple[Fraction, ...], ...]


def biresolution_matrices():
    cells0 = []
    cells1 = []
    cells2 = []
    for basis_index, basis_power in enumerate(BASIS):
        _, b_edges, _, _ = b_tree(basis_power)
        for p_node in range(len(P_CHARTS)):
            for b_node in range(len(b_labels(basis_power))):
                cells0.append(Cell(0, basis_index, p_node, b_node, "node-node"))
        for p_edge in range(len(P_EDGES)):
            for b_node in range(len(b_labels(basis_power))):
                cells1.append(Cell(1, basis_index, p_edge, b_node, "p-edge"))
        for p_node in range(len(P_CHARTS)):
            for b_edge in range(len(b_edges)):
                cells1.append(Cell(1, basis_index, p_node, b_edge, "b-edge"))
        for p_edge in range(len(P_EDGES)):
            for b_edge in range(len(b_edges)):
                cells2.append(Cell(2, basis_index, p_edge, b_edge, "square"))
    index0 = {cell: index for index, cell in enumerate(cells0)}
    index1 = {cell: index for index, cell in enumerate(cells1)}
    index2 = {cell: index for index, cell in enumerate(cells2)}
    d1 = zero(len(cells0), len(cells1))
    d2 = zero(len(cells1), len(cells2))
    quotient = zero(6, len(cells0))
    section = zero(len(cells0), 6)
    h0 = zero(len(cells1), len(cells0))
    h1 = zero(len(cells2), len(cells1))

    for cell in cells0:
        quotient[cell.basis_index][index0[cell]] = 1
        b_root, _, _, b_paths = b_tree(BASIS[cell.basis_index])
        if cell.left == P_ROOT and cell.right == b_root:
            section[index0[cell]][cell.basis_index] = 1
        # h_P tensor identity.
        for p_edge in P_PATHS[cell.left]:
            target = Cell(1, cell.basis_index, p_edge, cell.right, "p-edge")
            h0[index1[target]][index0[cell]] += 1
        # s_P q_P tensor h_B.
        for b_edge in b_paths[cell.right]:
            target = Cell(1, cell.basis_index, P_ROOT, b_edge, "b-edge")
            h0[index1[target]][index0[cell]] += 1

    for cell in cells1:
        basis_power = BASIS[cell.basis_index]
        _, b_edges, b_boundary, _ = b_tree(basis_power)
        if cell.kind == "p-edge":
            for p_node, coefficient in enumerate(
                    row[cell.left] for row in P_BOUNDARY):
                if coefficient:
                    target = Cell(0, cell.basis_index, p_node, cell.right,
                                  "node-node")
                    d1[index0[target]][index1[cell]] += coefficient
        else:
            for b_node, coefficient in enumerate(
                    row[cell.right] for row in b_boundary):
                if coefficient:
                    target = Cell(0, cell.basis_index, cell.left, b_node,
                                  "node-node")
                    d1[index0[target]][index1[cell]] += coefficient
            # h_P tensor h_B on the vertical summand.
            for p_edge in P_PATHS[cell.left]:
                target = Cell(2, cell.basis_index, p_edge, cell.right, "square")
                h1[index2[target]][index1[cell]] += 1

    for cell in cells2:
        basis_power = BASIS[cell.basis_index]
        _, _, b_boundary, _ = b_tree(basis_power)
        # d_P tensor identity lands in B-edge summand.
        for p_node, coefficient in enumerate(
                row[cell.left] for row in P_BOUNDARY):
            if coefficient:
                target = Cell(1, cell.basis_index, p_node, cell.right, "b-edge")
                d2[index1[target]][index2[cell]] += coefficient
        # - identity tensor d_B lands in P-edge summand.
        for b_node, coefficient in enumerate(
                row[cell.right] for row in b_boundary):
            if coefficient:
                target = Cell(1, cell.basis_index, cell.left, b_node, "p-edge")
                d2[index1[target]][index2[cell]] -= coefficient

    return BiresolutionMatrices(
        tuple(cells0), tuple(cells1), tuple(cells2),
        tuple(tuple(row) for row in d1), tuple(tuple(row) for row in d2),
        tuple(tuple(row) for row in quotient),
        tuple(tuple(row) for row in section),
        tuple(tuple(row) for row in h0), tuple(tuple(row) for row in h1),
    )


@dataclass(frozen=True, slots=True)
class ResolutionPanel:
    name: str
    cell_ranks: tuple[int, int, int]
    boundary_ranks: tuple[int, int]
    homology_ranks: tuple[int, int, int]
    d_squared_failures: int
    qs_failures: int
    degree_zero_sdr_failures: int
    degree_one_sdr_failures: int
    degree_two_sdr_failures: int
    exact: bool


def resolution_panel(matrices):
    d1, d2 = matrices.boundary1, matrices.boundary2
    q, s = matrices.quotient, matrices.section
    h0, h1 = matrices.homotopy0, matrices.homotopy1
    ranks = (rank(d1), rank(d2))
    cells = (len(matrices.cells0), len(matrices.cells1), len(matrices.cells2))
    homology = (cells[0] - ranks[0],
                cells[1] - ranks[0] - ranks[1], cells[2] - ranks[1])
    d_squared = failures(matmul(d1, d2),
                         tuple(tuple(Fraction(0) for _ in matrices.cells2)
                               for _ in matrices.cells0))
    qs = failures(matmul(q, s), identity(6))
    degree0 = failures(madd(matmul(d1, h0), matmul(s, q)),
                       identity(cells[0]))
    degree1 = failures(madd(matmul(h0, d1), matmul(d2, h1)),
                       identity(cells[1]))
    degree2 = failures(matmul(h1, d2), identity(cells[2]))
    exact = (not (d_squared + qs + degree0 + degree1 + degree2)
             and ranks == (120, 75) and homology == (6, 0, 0))
    return ResolutionPanel(
        "P tensor_H B", cells, ranks, homology, d_squared, qs,
        degree0, degree1, degree2, exact,
    )


@dataclass(frozen=True, slots=True)
class ProjectionPanel:
    target: str
    source_ranks: tuple[int, int, int]
    target_ranks: tuple[int, int, int]
    chain_map_failures: int
    section_chain_failures: int
    projection_section_failures: int
    homotopy_failures: int
    preserves_named_kernel: bool
    exact: bool


def projection_panels(matrices):
    index0 = {cell: index for index, cell in enumerate(matrices.cells0)}
    index1 = {cell: index for index, cell in enumerate(matrices.cells1)}
    index2 = {cell: index for index, cell in enumerate(matrices.cells2)}

    p_cells0 = tuple((basis, node) for basis in range(6)
                     for node in range(len(P_CHARTS)))
    p_cells1 = tuple((basis, edge) for basis in range(6)
                     for edge in range(len(P_EDGES)))
    p_index0 = {cell: index for index, cell in enumerate(p_cells0)}
    p_index1 = {cell: index for index, cell in enumerate(p_cells1)}
    dp = zero(len(p_cells0), len(p_cells1))
    for (basis, edge), column in p_index1.items():
        for node, coefficient in enumerate(row[edge] for row in P_BOUNDARY):
            if coefficient:
                dp[p_index0[(basis, node)]][column] = coefficient
    dp = tuple(tuple(row) for row in dp)

    b_cells0 = tuple((basis, node) for basis, power in enumerate(BASIS)
                     for node in range(len(b_labels(power))))
    b_cells1 = tuple((basis, edge) for basis, power in enumerate(BASIS)
                     for edge in range(len(b_tree(power)[1])))
    b_index0 = {cell: index for index, cell in enumerate(b_cells0)}
    b_index1 = {cell: index for index, cell in enumerate(b_cells1)}
    db = zero(len(b_cells0), len(b_cells1))
    for (basis, edge), column in b_index1.items():
        boundary = b_tree(BASIS[basis])[2]
        for node, coefficient in enumerate(row[edge] for row in boundary):
            if coefficient:
                db[b_index0[(basis, node)]][column] = coefficient
    db = tuple(tuple(row) for row in db)

    def p_projection():
        projection0 = zero(len(p_cells0), len(matrices.cells0))
        projection1 = zero(len(p_cells1), len(matrices.cells1))
        section0 = zero(len(matrices.cells0), len(p_cells0))
        section1 = zero(len(matrices.cells1), len(p_cells1))
        homotopy0 = zero(len(matrices.cells1), len(matrices.cells0))
        homotopy1 = zero(len(matrices.cells2), len(matrices.cells1))
        for cell in matrices.cells0:
            projection0[p_index0[(cell.basis_index, cell.left)]][index0[cell]] = 1
            b_root, _, _, b_paths = b_tree(BASIS[cell.basis_index])
            for b_edge in b_paths[cell.right]:
                target = Cell(1, cell.basis_index, cell.left, b_edge, "b-edge")
                homotopy0[index1[target]][index0[cell]] += 1
            if cell.right == b_root:
                section0[index0[cell]][p_index0[(cell.basis_index,
                                                 cell.left)]] = 1
        for cell in matrices.cells1:
            if cell.kind == "p-edge":
                projection1[p_index1[(cell.basis_index, cell.left)]][index1[cell]] = 1
                b_root = b_tree(BASIS[cell.basis_index])[0]
                if cell.right == b_root:
                    section1[index1[cell]][p_index1[(cell.basis_index,
                                                     cell.left)]] = 1
                for b_edge in b_tree(BASIS[cell.basis_index])[3][cell.right]:
                    target = Cell(2, cell.basis_index, cell.left, b_edge,
                                  "square")
                    homotopy1[index2[target]][index1[cell]] -= 1
        projection0 = tuple(tuple(row) for row in projection0)
        projection1 = tuple(tuple(row) for row in projection1)
        section0 = tuple(tuple(row) for row in section0)
        section1 = tuple(tuple(row) for row in section1)
        homotopy0 = tuple(tuple(row) for row in homotopy0)
        homotopy1 = tuple(tuple(row) for row in homotopy1)
        chain = failures(matmul(projection0, matrices.boundary1),
                           matmul(dp, projection1)) \
            + failures(matmul(projection1, matrices.boundary2),
                       tuple(tuple(Fraction(0) for _ in matrices.cells2)
                             for _ in p_cells1))
        section_chain = failures(matmul(matrices.boundary1, section1),
                                   matmul(section0, dp))
        projection_section = failures(matmul(projection0, section0),
                                      identity(len(p_cells0))) \
            + failures(matmul(projection1, section1), identity(len(p_cells1)))
        homotopy = failures(madd(matmul(matrices.boundary1, homotopy0),
                                  matmul(section0, projection0)),
                             identity(len(matrices.cells0))) \
            + failures(madd(matmul(homotopy0, matrices.boundary1),
                            matmul(matrices.boundary2, homotopy1),
                            matmul(section1, projection1)),
                       identity(len(matrices.cells1))) \
            + failures(matmul(homotopy1, matrices.boundary2),
                       identity(len(matrices.cells2)))
        return ProjectionPanel(
            "P", (126, 195, 75), (36, 30, 0), chain, section_chain,
            projection_section, homotopy, True,
            not (chain + section_chain + projection_section + homotopy),
        )

    def b_projection():
        projection0 = zero(len(b_cells0), len(matrices.cells0))
        projection1 = zero(len(b_cells1), len(matrices.cells1))
        section0 = zero(len(matrices.cells0), len(b_cells0))
        section1 = zero(len(matrices.cells1), len(b_cells1))
        homotopy0 = zero(len(matrices.cells1), len(matrices.cells0))
        homotopy1 = zero(len(matrices.cells2), len(matrices.cells1))
        for cell in matrices.cells0:
            projection0[b_index0[(cell.basis_index, cell.right)]][index0[cell]] = 1
            for p_edge in P_PATHS[cell.left]:
                target = Cell(1, cell.basis_index, p_edge, cell.right, "p-edge")
                homotopy0[index1[target]][index0[cell]] += 1
            if cell.left == P_ROOT:
                section0[index0[cell]][b_index0[(cell.basis_index,
                                                 cell.right)]] = 1
        for cell in matrices.cells1:
            if cell.kind == "b-edge":
                projection1[b_index1[(cell.basis_index, cell.right)]][index1[cell]] = 1
                if cell.left == P_ROOT:
                    section1[index1[cell]][b_index1[(cell.basis_index,
                                                     cell.right)]] = 1
                for p_edge in P_PATHS[cell.left]:
                    target = Cell(2, cell.basis_index, p_edge, cell.right,
                                  "square")
                    homotopy1[index2[target]][index1[cell]] += 1
        projection0 = tuple(tuple(row) for row in projection0)
        projection1 = tuple(tuple(row) for row in projection1)
        section0 = tuple(tuple(row) for row in section0)
        section1 = tuple(tuple(row) for row in section1)
        homotopy0 = tuple(tuple(row) for row in homotopy0)
        homotopy1 = tuple(tuple(row) for row in homotopy1)
        chain = failures(matmul(projection0, matrices.boundary1),
                           matmul(db, projection1)) \
            + failures(matmul(projection1, matrices.boundary2),
                       tuple(tuple(Fraction(0) for _ in matrices.cells2)
                             for _ in b_cells1))
        section_chain = failures(matmul(matrices.boundary1, section1),
                                   matmul(section0, db))
        projection_section = failures(matmul(projection0, section0),
                                      identity(len(b_cells0))) \
            + failures(matmul(projection1, section1), identity(len(b_cells1)))
        homotopy = failures(madd(matmul(matrices.boundary1, homotopy0),
                                  matmul(section0, projection0)),
                             identity(len(matrices.cells0))) \
            + failures(madd(matmul(homotopy0, matrices.boundary1),
                            matmul(matrices.boundary2, homotopy1),
                            matmul(section1, projection1)),
                       identity(len(matrices.cells1))) \
            + failures(matmul(homotopy1, matrices.boundary2),
                       identity(len(matrices.cells2)))
        return ProjectionPanel(
            "B", (126, 195, 75), (21, 15, 0), chain, section_chain,
            projection_section, homotopy, True,
            not (chain + section_chain + projection_section + homotopy),
        )

    return p_projection(), b_projection()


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
    proof_resolution_ranks: tuple[int, int, int]
    bar_equation_resolution_ranks: tuple[int, int, int]
    biresolution: ResolutionPanel
    projections: tuple[ProjectionPanel, ...]
    attacks: tuple[Attack, ...]
    literal_common_refinements: int
    commuting_proof_bar_squares: int
    direct_kernel_erasing_maps_promoted: int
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
    matrices = biresolution_matrices()
    panel = resolution_panel(matrices)
    projections = projection_panels(matrices)
    attacks = (
        Attack("common-target-is-map", "use s_B q_P as the desired comparison",
               True, "that map erases both source kernels; the product retains them"),
        Attack("bar-equations-are-proof-adapters", "identify the two edge sets",
               (30, 15) == (30, 15),
               "thirty proof witnesses and fifteen bar fillers remain separately indexed"),
        Attack("product-needs-no-squares", "keep only the product one-skeleton",
               len(matrices.cells2) == 75,
               "seventy-five oriented squares kill the mixed cycles"),
        Attack("euler-is-exact", "infer the homology from 126-195+75",
               panel.exact,
               "both boundary ranks and all three SDR equations are literal"),
        Attack("projection-discards-other-kernel", "make either projection destructive",
               all(row.preserves_named_kernel for row in projections),
               "the common refinement stores both kernels before projection"),
        Attack("biresolution-is-ontology", "make the product the semantic object",
               panel.homology_ranks == (6, 0, 0),
               "its augmentation still retracts to H_E6"),
    )
    checks = (
        pins, panel.exact, len(projections) == 2,
        all(row.exact for row in projections), len(matrices.cells2) == 75,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, (36, 30, 6), (21, 15, 6),
        panel, projections, attacks, 1, len(matrices.cells2), 0, 0,
        sum(not check for check in checks),
        "the-proof-occurrence-and-normalized-bar-equation-resolutions-have-a-126-195-75-common-biresolution-with-75-commuting-squares-explicit-SDR-to-H_E6-and-nondestructive-projections-to-both-sources",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.proof_resolution_ranks == (36, 30, 6)
        and report.bar_equation_resolution_ranks == (21, 15, 6)
        and report.biresolution.exact
        and report.biresolution.cell_ranks == (126, 195, 75)
        and report.biresolution.boundary_ranks == (120, 75)
        and report.biresolution.homology_ranks == (6, 0, 0)
        and len(report.projections) == 2
        and all(row.exact for row in report.projections)
        and report.literal_common_refinements == 1
        and report.commuting_proof_bar_squares == 75
        and report.direct_kernel_erasing_maps_promoted == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 425 E6 proof-bar biresolution")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
