"""Bounded proof-path topology for the Work-52 modulo-AC obstruction.

Work 52 joins every strict rewrite/rewrite critical branching after passing to
AC classes.  That calculation constructs no raw attaching boundary, in
particular none whose boundary uses an *equation proof edge*.  This module
restores the smallest erased proof-path
fixture, ``x+0`` versus additive commutativity, as a literal integral CW
complex.  Its three visible edges are the two rewrite paths and the equation
edge; the fourth side of the usual double-category square is an identity and
is collapsed in the CW model.

The missing confluence cell is deliberately kept separate from a finite
ground repair.  Adding that one cell kills the selected class in the fixture,
but it neither constructs a schematic coherent extension ``S(E)`` nor proves
finite derivation type for the unrestricted four-rule presentation.

The implementation is pure Python/SymPy.  It imports the Work-52 symbolic
inventory only when the caller asks for its exact 814-origin replay.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
import json
from typing import Iterable, Sequence

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from .ac_rewrite import Add, Var, ZERO, ac_equivalent, pretty, term_key


class EdgeKind(str, Enum):
    """Typed one-cells in the bounded proof-path complex."""

    REWRITE = "rewrite"
    EQUATION = "equation"


class CellKind(str, Enum):
    """Typed two-cells in the supplied and repaired inventories."""

    STRICT_CONFLUENCE = "strict-rewrite/rewrite-confluence"
    REWRITE_EQUATION = "rewrite/equation-confluence"


@dataclass(frozen=True, slots=True)
class ProofVertex:
    identifier: str
    display: str
    raw_key: tuple

    def __post_init__(self) -> None:
        if not self.identifier or not self.display or type(self.raw_key) is not tuple:
            raise ValueError("a proof vertex needs an id, display, and raw term key")


@dataclass(frozen=True, slots=True)
class ProofEdge:
    identifier: str
    source: str
    target: str
    kind: EdgeKind
    witness: str

    def __post_init__(self) -> None:
        if not all((self.identifier, self.source, self.target, self.witness)):
            raise ValueError("a proof edge has incomplete typed incidence")
        if not isinstance(self.kind, EdgeKind):
            raise TypeError("proof edge kind must be EdgeKind")
        if self.source == self.target:
            raise ValueError("identity paths are not stored as one-cells")


@dataclass(frozen=True, slots=True)
class ProofCell:
    identifier: str
    kind: CellKind
    # Sparse signed incidence in the declared edge order.
    boundary: tuple[tuple[str, int], ...]
    witness: str

    def __post_init__(self) -> None:
        if not self.identifier or not self.witness:
            raise ValueError("a proof cell needs an id and witness")
        if not isinstance(self.kind, CellKind):
            raise TypeError("proof cell kind must be CellKind")
        names = tuple(name for name, _ in self.boundary)
        if not self.boundary or len(set(names)) != len(names):
            raise ValueError("a proof-cell boundary must be nonempty and sparse")
        if any(type(coefficient) is not int or coefficient == 0
               for _, coefficient in self.boundary):
            raise ValueError("cell incidences must be nonzero integers")


@dataclass(frozen=True, slots=True)
class IntegralHomology:
    h0_rank: int
    h1_rank: int
    h1_torsion: tuple[int, ...]
    h2_rank: int


@dataclass(frozen=True, slots=True)
class FundamentalGroupPresentation:
    """A presentation after contracting the declared spanning tree."""

    generators: tuple[str, ...]
    relators: tuple[tuple[tuple[str, int], ...], ...]
    simplified_group: str
    abelianization: IntegralHomology


@dataclass(frozen=True, slots=True)
class ProofComplex:
    vertices: tuple[ProofVertex, ...]
    edges: tuple[ProofEdge, ...]
    cells: tuple[ProofCell, ...]
    # Integral columns spanning ker(d1), in edge coordinates.
    cycle_basis: tuple[tuple[int, ...], ...]
    spanning_tree_edges: tuple[str, ...]

    def __post_init__(self) -> None:
        validate_proof_complex(self)


@dataclass(frozen=True, slots=True)
class StrictInventoryCertificate:
    primary_rules: tuple[str, ...]
    equations: tuple[str, ...]
    ordered_origins: int
    strict_schemes: int
    joined_schemes: int
    strict_join_certificates: int
    constructed_raw_strict_cells: int
    constructed_equation_aware_cells: int
    raw_lift_status: str
    endpoint_digest: str


@dataclass(frozen=True, slots=True)
class EquationEdgeCocycle:
    """A cochain tested on any explicitly supplied checked raw strict cells."""

    edge_order: tuple[str, ...]
    coefficients: tuple[int, ...]
    candidate_pairing: int
    supplied_cell_pairings: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class GroundRepairCertificate:
    """One honest *finite ground* orientation and its generating cell."""

    equation_orientation: tuple[str, str]
    strict_term_order_drop: bool
    equation_terminating: bool
    normal_forms: tuple[tuple[str, str], ...]
    gamma_cells: tuple[str, ...]
    equation_coherence_cells: tuple[str, ...]
    repaired_homology: IntegralHomology
    repaired_pi1: FundamentalGroupPresentation
    unrestricted: bool


@dataclass(frozen=True, slots=True)
class CoherenceModuloData:
    current_fixture: ProofComplex
    repaired_fixture: ProofComplex
    current_homology: IntegralHomology
    repaired_homology: IntegralHomology
    current_pi1: FundamentalGroupPresentation
    repaired_pi1: FundamentalGroupPresentation
    separator: EquationEdgeCocycle
    ground_repair: GroundRepairCertificate
    classification: str
    retained_nonclaims: tuple[str, ...]


def _matrix_from_columns(nrows: int, columns: Sequence[Sequence[int]]) -> sp.Matrix:
    if not columns:
        return sp.zeros(nrows, 0)
    if any(len(column) != nrows for column in columns):
        raise ValueError("matrix columns have inconsistent lengths")
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def boundary_matrices(complex_: ProofComplex) -> tuple[sp.Matrix, sp.Matrix]:
    """Return ``d1 : C1 -> C0`` and ``d2 : C2 -> C1`` over ``ZZ``."""

    vertex_index = {vertex.identifier: i for i, vertex in enumerate(complex_.vertices)}
    edge_index = {edge.identifier: i for i, edge in enumerate(complex_.edges)}
    d1_columns: list[list[int]] = []
    for edge in complex_.edges:
        column = [0] * len(complex_.vertices)
        column[vertex_index[edge.source]] -= 1
        column[vertex_index[edge.target]] += 1
        d1_columns.append(column)
    d2_columns: list[list[int]] = []
    for cell in complex_.cells:
        column = [0] * len(complex_.edges)
        for edge, coefficient in cell.boundary:
            column[edge_index[edge]] = coefficient
        d2_columns.append(column)
    return (_matrix_from_columns(len(complex_.vertices), d1_columns),
            _matrix_from_columns(len(complex_.edges), d2_columns))


def _component_count(vertices: Sequence[ProofVertex], edges: Sequence[ProofEdge]) -> int:
    parent = {vertex.identifier: vertex.identifier for vertex in vertices}

    def find(item: str) -> str:
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left: str, right: str) -> None:
        left, right = find(left), find(right)
        if left != right:
            parent[max(left, right)] = min(left, right)

    for edge in edges:
        union(edge.source, edge.target)
    return len({find(vertex.identifier) for vertex in vertices})


def _smith_invariants(matrix_: sp.Matrix) -> tuple[int, ...]:
    if matrix_.rows == 0 or matrix_.cols == 0:
        return ()
    diagonal = smith_normal_form(matrix_, domain=ZZ)
    return tuple(abs(int(diagonal[i, i]))
                 for i in range(min(diagonal.rows, diagonal.cols))
                 if diagonal[i, i] != 0)


def validate_proof_complex(complex_: ProofComplex) -> bool:
    """Fail closed on incidence, chain, tree, and integral-cycle defects."""

    if not complex_.vertices:
        raise ValueError("a proof complex needs a vertex")
    vertex_ids = tuple(vertex.identifier for vertex in complex_.vertices)
    edge_ids = tuple(edge.identifier for edge in complex_.edges)
    cell_ids = tuple(cell.identifier for cell in complex_.cells)
    if len(set(vertex_ids)) != len(vertex_ids):
        raise ValueError("duplicate proof vertex id")
    if len(set(edge_ids)) != len(edge_ids):
        raise ValueError("duplicate proof edge id")
    if len(set(cell_ids)) != len(cell_ids):
        raise ValueError("duplicate proof cell id")
    if any(edge.source not in vertex_ids or edge.target not in vertex_ids
           for edge in complex_.edges):
        raise ValueError("proof edge references an unknown vertex")
    if any(name not in edge_ids for cell in complex_.cells
           for name, _ in cell.boundary):
        raise ValueError("proof cell references an unknown edge")
    if any(name not in edge_ids for name in complex_.spanning_tree_edges):
        raise ValueError("spanning tree references an unknown edge")
    if len(set(complex_.spanning_tree_edges)) != len(complex_.spanning_tree_edges):
        raise ValueError("duplicate spanning-tree edge")
    d1, d2 = boundary_matrices(complex_)
    if d1 * d2 != sp.zeros(d1.rows, d2.cols):
        raise ValueError("cellular boundary does not square to zero")
    cycles = _matrix_from_columns(len(complex_.edges), complex_.cycle_basis)
    if d1 * cycles != sp.zeros(d1.rows, cycles.cols):
        raise ValueError("declared cycle basis is not in ker(d1)")
    expected_cycle_rank = len(complex_.edges) - int(d1.rank())
    if cycles.cols != expected_cycle_rank or int(cycles.rank()) != expected_cycle_rank:
        raise ValueError("declared cycle basis does not span the rational cycle space")
    # In the fixtures below the basis is integral and saturated; unit Smith
    # invariants make that trust boundary executable.
    if cycles.cols and _smith_invariants(cycles) != (1,) * cycles.cols:
        raise ValueError("declared integral cycle lattice is not saturated")
    tree_edges = [edge for edge in complex_.edges
                  if edge.identifier in complex_.spanning_tree_edges]
    if (len(tree_edges) != len(complex_.vertices) - _component_count(
            complex_.vertices, complex_.edges)
            or _component_count(complex_.vertices, tree_edges)
            != _component_count(complex_.vertices, complex_.edges)):
        raise ValueError("declared edges are not a spanning forest")
    return True


def integral_homology(complex_: ProofComplex) -> IntegralHomology:
    """Compute exact low integral homology from the saturated cycle basis."""

    d1, d2 = boundary_matrices(complex_)
    cycles = _matrix_from_columns(len(complex_.edges), complex_.cycle_basis)
    if d2.cols:
        # Solve C*coordinates=d2 over QQ, then require integral coordinates.
        solution = cycles.gauss_jordan_solve(d2)[0]
        if any(not value.is_Integer for value in solution):
            raise ArithmeticError("2-boundaries are not integral in cycle coordinates")
        relations = sp.Matrix(solution)
    else:
        relations = sp.zeros(cycles.cols, 0)
    invariants = _smith_invariants(relations)
    relation_rank = len(invariants)
    return IntegralHomology(
        h0_rank=_component_count(complex_.vertices, complex_.edges),
        h1_rank=cycles.cols - relation_rank,
        h1_torsion=tuple(value for value in invariants if value > 1),
        h2_rank=d2.cols - int(d2.rank()),
    )


def fundamental_group_presentation(complex_: ProofComplex) -> FundamentalGroupPresentation:
    """Return the exact presentation for the selected three-edge fixture.

    Contracting ``az-source`` and ``add-comm`` leaves ``az-after-comm`` as the
    unique chord.  The rewrite/equation cell crosses that chord once, hence its
    relator is primitive.  The explicit restriction avoids pretending that a
    general Tietze simplifier has been implemented.
    """

    expected_edges = ("az-source", "add-comm", "az-after-comm")
    if tuple(edge.identifier for edge in complex_.edges) != expected_edges:
        raise ValueError("pi1 certificate is scoped to the selected Work-72 fixture")
    if complex_.spanning_tree_edges != ("az-source", "add-comm"):
        raise ValueError("unexpected Work-72 spanning tree")
    generators = ("g",)
    relators: list[tuple[tuple[str, int], ...]] = []
    for cell in complex_.cells:
        coefficient = dict(cell.boundary).get("az-after-comm", 0)
        if coefficient:
            relators.append((("g", coefficient),))
    homology = integral_homology(complex_)
    if not relators:
        simplified = "infinite cyclic group Z"
    elif all(abs(relator[0][1]) == 1 for relator in relators):
        simplified = "trivial group"
    else:
        simplified = "one-generator cyclic presentation"
    return FundamentalGroupPresentation(
        generators=generators,
        relators=tuple(relators),
        simplified_group=simplified,
        abelianization=homology,
    )


def candidate_fixture(*, attach_missing_cell: bool = False) -> ProofComplex:
    """Build the minimal raw proof-path fixture, before or after its cell."""

    x = Var("x")
    source = Add(x, ZERO)
    commuted = Add(ZERO, x)
    vertices = (
        ProofVertex("x-plus-zero", pretty(source), term_key(source)),
        ProofVertex("x", pretty(x), term_key(x)),
        ProofVertex("zero-plus-x", pretty(commuted), term_key(commuted)),
    )
    edges = (
        ProofEdge("az-source", "x-plus-zero", "x", EdgeKind.REWRITE,
                  "AZ at the displayed root"),
        ProofEdge("add-comm", "x-plus-zero", "zero-plus-x", EdgeKind.EQUATION,
                  "one primitive ADD-commutativity proof"),
        ProofEdge("az-after-comm", "zero-plus-x", "x", EdgeKind.REWRITE,
                  "AZ after the declared AC representative change"),
    )
    cells: tuple[ProofCell, ...] = ()
    if attach_missing_cell:
        cells = (ProofCell(
            "gamma-az-addcomm",
            CellKind.REWRITE_EQUATION,
            (("az-source", 1), ("add-comm", -1),
             ("az-after-comm", -1)),
            "the missing rewrite/equation generating confluence",
        ),)
    return ProofComplex(
        vertices=vertices,
        edges=edges,
        cells=cells,
        cycle_basis=((1, -1, -1),),
        spanning_tree_edges=("az-source", "add-comm"),
    )


def strict_inventory_certificate() -> StrictInventoryCertificate:
    """Replay Work 52's endpoint joins without relabelling them as raw cells."""

    from .ac_completion import (  # deferred: the symbolic replay is nontrivial
        BASE_PATTERN_RULES,
        join_strict_schemes,
        strict_critical_origins,
        strict_critical_schemes,
    )
    from .ac_rewrite import AC_EQUATIONS

    origins = strict_critical_origins()
    schemes = strict_critical_schemes()
    joins, obstruction = join_strict_schemes(schemes)
    payload = tuple(
        (pretty(scheme.source), pretty(scheme.outer_target),
         pretty(scheme.inner_target), len(scheme.origins))
        for scheme in schemes
    )
    digest = sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest()
    if obstruction is not None:
        raise ArithmeticError("the frozen strict Work-52 inventory stopped joining")
    return StrictInventoryCertificate(
        primary_rules=tuple(rule.name for rule in BASE_PATTERN_RULES),
        equations=tuple(AC_EQUATIONS),
        ordered_origins=len(origins),
        strict_schemes=len(schemes),
        joined_schemes=len(joins),
        strict_join_certificates=len(joins),
        constructed_raw_strict_cells=0,
        constructed_equation_aware_cells=0,
        raw_lift_status=(
            "Work 52 stores AC-class endpoint join paths, not attaching "
            "boundaries in a common raw proof complex"
        ),
        endpoint_digest=digest,
    )


def equation_edge_separator(
    current: ProofComplex,
    supplied_cells: Iterable[ProofCell] = (),
) -> EquationEdgeCocycle:
    """Pair the candidate with the equation-edge coordinate.

    The current selected fixture has no 2-cells.  More generally, this cochain
    vanishes on any *constructed and checked* cell boundary supported only on
    rewrite edges while pairing ``-1`` with the selected cycle.  Work 52's 190
    objects are endpoint join certificates on AC classes, not raw attaching
    boundaries, so they are not silently passed to this function.
    """

    edge_order = tuple(edge.identifier for edge in current.edges)
    coefficients = tuple(1 if edge.kind is EdgeKind.EQUATION else 0
                         for edge in current.edges)
    if len(current.cycle_basis) != 1:
        raise ValueError("the selected separator expects one candidate cycle")
    candidate_pairing = sum(a * b for a, b in zip(
        coefficients, current.cycle_basis[0]))
    pairings = []
    edge_coefficients = dict(zip(edge_order, coefficients))
    for cell in supplied_cells:
        if cell.kind is not CellKind.STRICT_CONFLUENCE:
            raise ValueError("current supplied cells must be strict confluences")
        pairing = sum(edge_coefficients.get(edge, 0) * coefficient
                      for edge, coefficient in cell.boundary)
        pairings.append(pairing)
    if candidate_pairing == 0 or any(pairings):
        raise ArithmeticError("equation-edge cochain does not separate the class")
    return EquationEdgeCocycle(
        edge_order=edge_order,
        coefficients=coefficients,
        candidate_pairing=candidate_pairing,
        supplied_cell_pairings=tuple(pairings),
    )


def ground_repair_certificate(repaired: ProofComplex) -> GroundRepairCertificate:
    """Certify a terminating coherent repair of this finite ground fixture.

    The equation edge is oriented from ``x+0`` to ``0+x`` by the raw term-key
    order.  This is not a schematic orientation: substituting swapped
    variables into commutativity recreates Work 52's two-cycle.  On these three
    named ground terms the equation graph has one edge, ``S(E)`` is empty, and
    the single ``Gamma`` cell makes the complex a disk.
    """

    vertices = {vertex.identifier: vertex for vertex in repaired.vertices}
    source = vertices["x-plus-zero"]
    target = vertices["zero-plus-x"]
    order_drop = source.raw_key > target.raw_key
    homology = integral_homology(repaired)
    pi1 = fundamental_group_presentation(repaired)
    if homology != IntegralHomology(1, 0, (), 0):
        raise ArithmeticError("the bounded repair is not integrally acyclic")
    if pi1.simplified_group != "trivial group":
        raise ArithmeticError("the bounded repair did not kill the selected pi1")
    return GroundRepairCertificate(
        equation_orientation=(source.identifier, target.identifier),
        strict_term_order_drop=order_drop,
        equation_terminating=order_drop,
        normal_forms=(("x-plus-zero", "x"), ("zero-plus-x", "x"), ("x", "x")),
        gamma_cells=("gamma-az-addcomm",),
        equation_coherence_cells=(),
        repaired_homology=homology,
        repaired_pi1=pi1,
        unrestricted=False,
    )


def build_coherence_modulo_data() -> CoherenceModuloData:
    current = candidate_fixture(attach_missing_cell=False)
    repaired = candidate_fixture(attach_missing_cell=True)
    current_homology = integral_homology(current)
    repaired_homology = integral_homology(repaired)
    current_pi1 = fundamental_group_presentation(current)
    repaired_pi1 = fundamental_group_presentation(repaired)
    separator = equation_edge_separator(current)
    repair = ground_repair_certificate(repaired)
    if not ac_equivalent(Add(Var("x"), ZERO), Add(ZERO, Var("x"))):
        raise ArithmeticError("the selected equation endpoints stopped being AC-equivalent")
    return CoherenceModuloData(
        current_fixture=current,
        repaired_fixture=repaired,
        current_homology=current_homology,
        repaired_homology=repaired_homology,
        current_pi1=current_pi1,
        repaired_pi1=repaired_pi1,
        separator=separator,
        ground_repair=repair,
        classification=(
            "the selected loop is a primitive nonzero H1 class and hence a "
            "nontrivial pi1 element in the selected zero-2-cell fixture; "
            "one explicit rewrite/equation cell kills it"
        ),
        retained_nonclaims=(
            "the 190 Work-52 endpoint joins have no constructed common raw proof-cell lifts",
            "the finite ground repair is not a schematic convergent orientation of AC",
            "killing the selected loop does not supply all rewrite/equation branchings",
            "no coherent extension S(E) or unrestricted finite homotopy basis is constructed",
            "four-rule convergence modulo AC and finite derivation type remain open",
        ),
    )


__all__ = [
    "EdgeKind", "CellKind", "ProofVertex", "ProofEdge", "ProofCell",
    "IntegralHomology", "FundamentalGroupPresentation", "ProofComplex",
    "StrictInventoryCertificate", "EquationEdgeCocycle",
    "GroundRepairCertificate", "CoherenceModuloData", "boundary_matrices",
    "validate_proof_complex", "integral_homology",
    "fundamental_group_presentation", "candidate_fixture",
    "strict_inventory_certificate", "equation_edge_separator",
    "ground_repair_certificate", "build_coherence_modulo_data",
]
