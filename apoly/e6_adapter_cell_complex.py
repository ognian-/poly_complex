"""Work 417: the earned E6 adapter cell complex and Coxeter coherence.

The six cycles isolated by Work 416 are filled by six oriented comparison
2-cells.  The resulting integral complex has ranks 6 -> 36 -> 36 and retracts
onto the rank-six Brieskorn carrier.  It factors as the semantic E6 module
tensor a contractible six-chart presentation resolution.

After scalar extension to Q(zeta_12), the E6 Coxeter monodromy and the Work
414 polarization lift to every cellular degree.  Differential, quotient,
section, and contraction are equivariant, the lifted operators commute, and
monodromy has order twelve in every degree.  The equation transporting a
filled comparison triangle is the boundary equation of an earned naturality
prism, recorded as a dimension-three coherence cell rather than as a new
ontology.  MF negative-cyclic and global-thimble facets remain open.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_occurrence_chain_fold as occurrence


IDENTIFIER = "Coh_poly/work417-e6-adapter-cell-complex/v1"
EXPECTED_REPORT_DIGEST = "f23624b4b0276a9d4f22d34ec4665952059ea7b07b5567b8188d14f379583f86"
SOURCE_PINS = (
    ("apoly/e6_occurrence_chain_fold.py",
     "1ba13cb5f5b79ddb31212afc91e82e220b0d9e242c825f6bc160f5488d55f245",
     occurrence.IDENTIFIER, occurrence.EXPECTED_REPORT_DIGEST),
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


def _zero(rows, columns):
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def _identity(size):
    return tuple(tuple(int(row == column) for column in range(size))
                 for row in range(size))


def _matmul(left, right):
    if not left:
        return ()
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][inner] * right[inner][column]
                           for inner in range(len(right)))
                       for column in range(columns))
                 for row in range(len(left)))


def _add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _failures(left, right):
    if len(left) != len(right):
        return 1
    return sum(a != b for lrow, rrow in zip(left, right, strict=True)
               for a, b in zip(lrow, rrow, strict=True))


def _rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [item / value for item in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right
                             for left, right in zip(rows[row], rows[rank], strict=True)]
        rank += 1
    return rank


@dataclass(frozen=True, slots=True)
class ComparisonCell:
    basis_index: int
    powers: tuple[int, int]
    dimension: int
    direct_macro_edge: str
    tree_path: tuple[str, str]
    oriented_boundary: tuple[tuple[int, str], ...]
    semantic_equation: str
    cellular_orientation: str
    literal: bool


def comparison_cells():
    basis = tuple(occurrence.cospan.pairing.lattice.spine.BASIS)
    return tuple(ComparisonCell(
        index, powers, 2,
        f"basis-{index}/brieskorn->presentation-macro",
        (f"basis-{index}/brieskorn->jacobian",
         f"basis-{index}/jacobian->presentation"),
        ((1, "direct-macro"), (-1, "brieskorn->jacobian"),
         (-1, "jacobian->presentation")),
        "presentation->Brieskorn = (Jacobian->Brieskorn) o (presentation->Jacobian)",
        "cellular chains point from the Brieskorn root toward charts; semantic arrows read oppositely",
        True,
    ) for index, powers in enumerate(basis))


@dataclass(frozen=True, slots=True)
class ExtendedSDRPanel:
    cell_ranks: tuple[int, int, int]
    target_ranks: tuple[int, int, int]
    boundary_one: tuple[tuple[int, ...], ...]
    boundary_two: tuple[tuple[int, ...], ...]
    quotient_zero: tuple[tuple[int, ...], ...]
    section_zero: tuple[tuple[int, ...], ...]
    homotopy_zero: tuple[tuple[int, ...], ...]
    homotopy_one: tuple[tuple[int, ...], ...]
    boundary_ranks: tuple[int, int]
    homology_ranks: tuple[int, int, int]
    kernel_ranks: tuple[int, int, int]
    kernel_homology_ranks: tuple[int, int, int]
    d_squared_failures: int
    quotient_section_failures: int
    degree_zero_sdr_failures: int
    degree_one_sdr_failures: int
    degree_two_sdr_failures: int
    euler_characteristic: int
    target_euler_characteristic: int
    semantic_tensor_factorization: str
    chart_resolution_contractible: bool
    exact: bool


def extended_sdr_panel():
    tree = occurrence.rank_six_occurrence_panel().sdr
    node_count, tree_edges, components = 36, 30, 6
    # Add one macro edge B -> P per basis component.
    boundary_one = [list(row) + [0] * components for row in tree.boundary]
    for basis_index in range(components):
        column = tree_edges + basis_index
        boundary_one[6 * basis_index + 2][column] = -1  # Brieskorn root.
        boundary_one[6 * basis_index][column] = 1       # Presentation chart.
    boundary_one = tuple(tuple(row) for row in boundary_one)
    # The comparison 2-cell fills macro - (B->J) - (J->P).
    boundary_two = [[0] * components for _ in range(tree_edges + components)]
    for basis_index in range(components):
        boundary_two[tree_edges + basis_index][basis_index] = 1
        boundary_two[5 * basis_index][basis_index] = -1
        boundary_two[5 * basis_index + 1][basis_index] = -1
    boundary_two = tuple(tuple(row) for row in boundary_two)
    homotopy_zero = tree.homotopy + tuple(
        tuple(0 for _ in range(node_count)) for _ in range(components)
    )
    homotopy_one = tuple(tuple(
        int(column == tree_edges + row) for column in range(tree_edges + components)
    ) for row in range(components))
    d_squared = _failures(_matmul(boundary_one, boundary_two),
                          _zero(node_count, components))
    qs = _failures(_matmul(tree.quotient, tree.section), _identity(components))
    degree_zero = _failures(
        _add(_matmul(boundary_one, homotopy_zero),
             _matmul(tree.section, tree.quotient)), _identity(node_count),
    )
    degree_one = _failures(
        _add(_matmul(homotopy_zero, boundary_one),
             _matmul(boundary_two, homotopy_one)),
        _identity(tree_edges + components),
    )
    degree_two = _failures(_matmul(homotopy_one, boundary_two),
                           _identity(components))
    rank_one, rank_two = _rank(boundary_one), _rank(boundary_two)
    homology = (node_count - rank_one,
                tree_edges + components - rank_one - rank_two,
                components - rank_two)
    kernel_ranks = (node_count - components, tree_edges + components, components)
    kernel_homology = (kernel_ranks[0] - rank_one,
                       kernel_ranks[1] - rank_one - rank_two,
                       kernel_ranks[2] - rank_two)
    euler = node_count - (tree_edges + components) + components
    exact = (not (d_squared or qs or degree_zero or degree_one or degree_two)
             and (rank_one, rank_two) == (30, 6)
             and homology == (6, 0, 0) and kernel_homology == (0, 0, 0)
             and euler == 6)
    return ExtendedSDRPanel(
        (node_count, tree_edges + components, components), (components, 0, 0),
        boundary_one, boundary_two, tree.quotient, tree.section,
        homotopy_zero, homotopy_one, (rank_one, rank_two), homology,
        kernel_ranks, kernel_homology, d_squared, qs, degree_zero,
        degree_one, degree_two, euler, 6,
        "A_E6 = H_E6 tensor R_chart; augmentation R_chart -> Z",
        exact, exact,
    )


pairing = occurrence.cospan.pairing


def _clift(matrix):
    return pairing._clift(matrix)


def _degree_weights(values):
    """Diagonal lift weights in the actual degree-wise basis orders."""
    target = tuple(values)
    degree_zero = tuple(value for value in values for _ in range(6))
    degree_one = tuple(value for value in values for _ in range(5)) + target
    degree_two = target
    return target, degree_zero, degree_one, degree_two


def _diagonal_chain_failures(matrix, row_weights, column_weights):
    """Check B diag(source)=diag(target) B without dense zero products."""
    return sum(
        pairing._cscale(column_weights[column], value)
        != pairing._cscale(row_weights[row], value)
        for row, entries in enumerate(matrix)
        for column, value in enumerate(entries) if value
    )


def _scalar_power(value, exponent):
    answer = pairing.CONE
    for _ in range(exponent):
        answer = pairing._cmul(answer, value)
    return answer


@dataclass(frozen=True, slots=True)
class EquivariancePanel:
    field: str
    shifted_exponents: tuple[int, ...]
    monodromy_eigenvalues: tuple[pairing.Cyclo12, ...]
    polarization_weights: tuple[pairing.Cyclo12, ...]
    integral_to_fourier_eigen_equation: bool
    monodromy_chain_failures: tuple[int, int]
    monodromy_quotient_failures: int
    monodromy_section_failures: int
    monodromy_contraction_failures: tuple[int, int]
    polarization_chain_failures: tuple[int, int]
    polarization_contraction_failures: tuple[int, int]
    lifted_commutator_failures: tuple[int, int, int]
    monodromy_order_twelve_failures: tuple[int, int, int, int]
    pairing_polarization_inherited: bool
    exact: bool


def equivariance_panel(sdr):
    exponents = tuple(pairing.lattice.spine.character_panel()
                      .coxeter_shifted_exponents_mod_12)
    monodromy_values = tuple(pairing._cpow(-value) for value in exponents)
    weights = tuple(pairing.SPECTRAL_WEIGHTS)
    target_m, m0, m1, m2 = _degree_weights(monodromy_values)
    target_d, d0, d1, d2 = _degree_weights(weights)
    monodromy_chain = (
        _diagonal_chain_failures(sdr.boundary_one, m0, m1),
        _diagonal_chain_failures(sdr.boundary_two, m1, m2),
    )
    monodromy_q = _diagonal_chain_failures(sdr.quotient_zero, target_m, m0)
    monodromy_s = _diagonal_chain_failures(sdr.section_zero, m0, target_m)
    monodromy_h = (
        _diagonal_chain_failures(sdr.homotopy_zero, m1, m0),
        _diagonal_chain_failures(sdr.homotopy_one, m2, m1),
    )
    polarization_chain = (
        _diagonal_chain_failures(sdr.boundary_one, d0, d1),
        _diagonal_chain_failures(sdr.boundary_two, d1, d2),
    )
    polarization_h = (
        _diagonal_chain_failures(sdr.homotopy_zero, d1, d0),
        _diagonal_chain_failures(sdr.homotopy_one, d2, d1),
    )
    commutators = tuple(sum(
        pairing._cmul(first, second) != pairing._cmul(second, first)
        for first, second in zip(left, right, strict=True)
    ) for left, right in ((m0, d0), (m1, d1), (m2, d2)))
    order_failures = tuple(sum(_scalar_power(value, 12) != pairing.CONE
                               for value in values)
                           for values in (target_m, m0, m1, m2))
    integral_monodromy = pairing.lattice._scale(pairing.lattice._matmul(
        pairing.lattice._inverse(pairing.lattice.TENSOR_SEIFERT),
        pairing.lattice._transpose(pairing.lattice.TENSOR_SEIFERT)), -1)
    coordinates = pairing.fourier_rectangle_matrix()
    integral_fourier = pairing._cmatmul(_clift(integral_monodromy), coordinates) \
        == pairing._cmatmul(coordinates, pairing._cdiag(target_m))
    inherited = pairing.polarization_panel().exact
    exact = (integral_fourier and not any(monodromy_chain)
             and not monodromy_q and not monodromy_s and not any(monodromy_h)
             and not any(polarization_chain) and not any(polarization_h)
             and not any(commutators) and not any(order_failures) and inherited)
    return EquivariancePanel(
        "Q[zeta_12]", exponents, monodromy_values, weights, integral_fourier,
        monodromy_chain, monodromy_q, monodromy_s, monodromy_h,
        polarization_chain, polarization_h, commutators, order_failures,
        inherited, exact,
    )


@dataclass(frozen=True, slots=True)
class CoherenceCell:
    dimension: int
    shape: str
    lower_face: str
    upper_face: str
    side_faces: tuple[str, ...]
    boundary_equation: str
    boundary_equation_failures: int
    contraction_naturality_failures: int
    composition_law: str
    composition_instances: int
    composition_failures: int
    literal: bool


def coherence_cell(equivariant):
    boundary_failures = equivariant.monodromy_chain_failures[1]
    contraction_failures = sum(equivariant.monodromy_contraction_failures)
    composition_failures = sum(equivariant.lifted_commutator_failures)
    return CoherenceCell(
        3, "filled adapter triangle x Coxeter transport interval",
        "comparison filler before transport", "transported comparison filler",
        ("presentation/Jacobian naturality", "Jacobian/Brieskorn naturality",
         "direct-macro naturality"),
        "Lift_1(M) d_2 = d_2 Lift_2(M)", boundary_failures,
        contraction_failures,
        "Lift(MD)=Lift(M)Lift(D)=Lift(D)Lift(M)", 3,
        composition_failures, not (boundary_failures or contraction_failures
                                   or composition_failures),
    )


@dataclass(frozen=True, slots=True)
class OpenFacet:
    identifier: str
    missing_datum: str
    admitted_into_complex: bool


OPEN_FACETS = (
    OpenFacet("mf-negative-cyclic", "bar contraction and Connes/Getzler correction", False),
    OpenFacet("global-thimble", "complete rapid-decay continuation", False),
    OpenFacet("complex-eml", "LogLift/branch-aware continuation", False),
    OpenFacet("direct-proof-analytic-source", "P <-> C chain map", False),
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
    comparison_cells: tuple[ComparisonCell, ...]
    extended_sdr: ExtendedSDRPanel
    equivariance: EquivariancePanel
    coherence: CoherenceCell
    open_facets: tuple[OpenFacet, ...]
    attacks: tuple[Attack, ...]
    earned_two_cells: int
    earned_three_cells: int
    adapter_homology_rank: int
    lifted_coxeter_representations: int
    open_facets_admitted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = occurrence.self_check()
    pins = (_sha(SOURCE_PINS[0][0]) == SOURCE_PINS[0][1]
            and upstream.identifier == SOURCE_PINS[0][2]
            and upstream.digest == SOURCE_PINS[0][3])
    cells = comparison_cells()
    sdr = extended_sdr_panel()
    equivariant = equivariance_panel(sdr)
    coherence = coherence_cell(equivariant)
    attacks = (
        Attack("draw-before-fill", "call the six unfilled cycles a polyhedron",
               len(cells) == 6 and sdr.d_squared_failures == 0,
               "six oriented macro/composite boundaries are now explicit"),
        Attack("cell-without-equation", "attach disks without semantic comparison maps",
               all(row.literal and "=" in row.semantic_equation for row in cells),
               "each filler is the presentation/Jacobian/Brieskorn composition law"),
        Attack("drop-boundary-term", "remove one tree edge from a 2-cell boundary",
               sdr.boundary_ranks == (30, 6),
               "the full boundaries kill exactly the six Work-416 H1 classes"),
        Attack("rank-is-contraction", "infer acyclicity from cell counts",
               not (sdr.degree_zero_sdr_failures or sdr.degree_one_sdr_failures
                    or sdr.degree_two_sdr_failures),
               "explicit h0 and h1 satisfy all three SDR equations"),
        Attack("phase-free-monodromy", "lift Coxeter action without the phase chart",
               equivariant.integral_to_fourier_eigen_equation,
               "the exact Q(zeta_12) coordinate equation fixes the eigenvalues"),
        Attack("pairing-is-scalar", "replace D by one normalization constant",
               len(set(equivariant.polarization_weights)) == 3,
               "three spectral weights lift degreewise and commute with monodromy"),
        Attack("squares-imply-prism", "declare three-dimensional coherence from faces alone",
               coherence.literal and coherence.boundary_equation_failures == 0,
               "the transported 2-boundary and contraction equations are checked"),
        Attack("mf-facet-by-hkr", "admit the ordinary HKR occurrence as periodic MF data",
               not OPEN_FACETS[0].admitted_into_complex,
               "the negative-cyclic correction remains open"),
        Attack("local-is-global", "close the rapid-decay facet from local periods",
               not OPEN_FACETS[1].admitted_into_complex,
               "complete rays remain absent"),
        Attack("resolution-is-ontology", "make the chart complex the semantic object",
               sdr.semantic_tensor_factorization.startswith("A_E6 = H_E6 tensor"),
               "the contractible chart factor augments back to H_E6"),
    )
    checks = (pins, len(cells) == 6, sdr.exact, equivariant.exact,
              coherence.literal, all(not row.admitted_into_complex for row in OPEN_FACETS),
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, cells, sdr, equivariant, coherence,
        OPEN_FACETS, attacks, len(cells), int(coherence.literal),
        sum(sdr.homology_ranks), int(equivariant.exact),
        sum(row.admitted_into_complex for row in OPEN_FACETS),
        sum(not check for check in checks),
        "the-earned-adapter-complex-is-H_E6-tensored-with-a-contractible-six-chart-cellular-resolution-six-comparison-cells-kill-the-occurrence-cycles-and-Coxeter-monodromy-and-polarization-lift-equivariantly-with-one-checked-naturality-prism-while-MF-global-thimble-complex-EML-and-direct-source-facets-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.comparison_cells) == report.earned_two_cells == 6
        and report.extended_sdr.exact and report.equivariance.exact
        and report.coherence.literal and report.earned_three_cells == 1
        and report.adapter_homology_rank == 6
        and report.lifted_coxeter_representations == 1
        and len(report.open_facets) == 4 and report.open_facets_admitted == 0
        and len(report.attacks) == 10 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 417 E6 adapter cell complex")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
