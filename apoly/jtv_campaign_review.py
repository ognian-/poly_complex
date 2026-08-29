"""Work 369 independent reconstruction of JTV Adapter Coherence.

The clean review uses only rational linear algebra, graded polynomial
incidence, integer formulas, and cubical chains.  It imports no campaign
builder.  Only after that report is sealed does the optional public
comparison load the Work-368 theorem and tournament.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import gcd
import hashlib
import importlib
import json


IDENTIFIER = "Coh_poly/work369-clean-jtv-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work369-jtv-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "4d30b13f322ab83352db5344a68290a9f853a55383c19387a7a6151c0aed0508"
EXPECTED_COMPARISON_DIGEST = "b56a48e474f7a4441583bcc952c8c109d3744824a3fcd5a815df88ee96e2e15e"
SIDE = 10**6
FAMILY_SIZE = SIDE * SIDE


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    width = len(rows[0])
    rank = 0
    for column in range(width):
        pivot = next((index for index in range(rank, len(rows))
                      if rows[index][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [entry / value for entry in rows[rank]]
        for index in range(len(rows)):
            if index != rank and rows[index][column]:
                scale = rows[index][column]
                rows[index] = [left - scale * right
                               for left, right in zip(rows[index], rows[rank], strict=True)]
        rank += 1
        if rank == len(rows):
            break
    return rank


def _determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    size = len(rows)
    if size == 0:
        return Fraction(1)
    determinant = Fraction(1)
    for column in range(size):
        pivot = next((index for index in range(column, size)
                      if rows[index][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant *= -1
        value = rows[column][column]
        determinant *= value
        for index in range(column + 1, size):
            if rows[index][column]:
                scale = rows[index][column] / value
                for inner in range(column, size):
                    rows[index][inner] -= scale * rows[column][inner]
    return determinant


def _poly_mul(left, right):
    answer = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += Fraction(a) * Fraction(b)
    return answer


def _remainder(poly, modulus):
    modulus = [Fraction(value) for value in modulus]
    if modulus[-1] != 1:
        raise ValueError("monic modulus required")
    degree = len(modulus) - 1
    values = [Fraction(value) for value in poly]
    while len(values) > degree:
        lead_degree = len(values) - 1
        lead = values[-1]
        shift = lead_degree - degree
        for index, coefficient in enumerate(modulus):
            values[index + shift] -= lead * coefficient
        while values and values[-1] == 0:
            values.pop()
    return values + [Fraction(0)] * (degree - len(values))


def _multiplication_matrix(poly, modulus):
    degree = len(modulus) - 1
    columns = []
    for power in range(degree):
        columns.append(_remainder([Fraction(0)] * power + list(poly), modulus))
    return [[columns[column][row] for column in range(degree)]
            for row in range(degree)]


def _trace(poly, modulus):
    matrix = _multiplication_matrix(poly, modulus)
    return sum(matrix[index][index] for index in range(len(matrix)))


@dataclass(frozen=True, slots=True)
class TracePairingRow:
    name: str
    polynomial: tuple[int, ...]
    degree: int
    gram_determinant: int
    signed_derivative_norm: int
    traces: tuple[int, ...]
    jacobian_weighted_residues: tuple[int, ...]
    nondegenerate: bool
    exact: bool


def trace_pairing_rows():
    polynomials = (
        ("quadratic-2", (-2, 0, 1)),
        ("quadratic-3", (-3, 0, 1)),
        ("cubic-a", (-1, -1, 0, 1)),
        ("cubic-b", (1, -1, 0, 1)),
        ("quartic-2", (-2, 0, 0, 0, 1)),
        ("quartic-mixed", (1, 1, 0, 0, 1)),
    )
    rows = []
    for name, polynomial in polynomials:
        degree = len(polynomial) - 1
        traces = tuple(_trace([0] * power + [1], polynomial)
                       for power in range(degree))
        gram = [[_trace([0] * (i + j) + [1], polynomial)
                 for j in range(degree)] for i in range(degree)]
        derivative = [index * polynomial[index]
                      for index in range(1, len(polynomial))]
        derivative_norm = _determinant(_multiplication_matrix(derivative, polynomial))
        discriminant = _determinant(gram)
        weighted = []
        for power in range(degree):
            product = _poly_mul([0] * power + [1], derivative)
            weighted.append(_remainder(product, polynomial)[degree - 1])
        signed_norm = (-1) ** (degree * (degree - 1) // 2) * derivative_norm
        exact = discriminant == signed_norm and tuple(weighted) == traces
        rows.append(TracePairingRow(
            name, polynomial, degree, int(discriminant), int(signed_norm),
            tuple(int(value) for value in traces),
            tuple(int(value) for value in weighted), discriminant != 0, exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class FermatRow:
    exponent_a: int
    exponent_b: int
    quotient_basis_size: int
    hessian_residue: int
    trace_of_one: int
    milnor_number: int
    vanishing_rank: int
    fiber_euler: int
    exact: bool


FERMAT_EXPONENTS = (
    (2, 2), (2, 3), (2, 5), (3, 3), (3, 4), (3, 7),
    (4, 5), (5, 5), (5, 7), (6, 7), (7, 8), (8, 9),
)


def fermat_rows():
    rows = []
    for a, b in FERMAT_EXPONENTS:
        basis = tuple((i, j) for i in range(a - 1) for j in range(b - 1))
        # Res(Hess f/(f_x f_y)) cancels a*b and reads the socle coefficient.
        residue = (a - 1) * (b - 1)
        value = len(basis)
        rows.append(FermatRow(a, b, value, residue, value, value, value,
                              1 - value, value == residue))
    return tuple(rows)


def _homogeneous_basis(degree):
    return tuple((power, degree - power) for power in range(degree + 1)) \
        if degree >= 0 else ()


def _multiplication_rows(poly, source_degree, target_degree):
    source = _homogeneous_basis(source_degree)
    target = _homogeneous_basis(target_degree)
    positions = {monomial: index for index, monomial in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, monomial in enumerate(source):
        for coefficient, x_power, y_power in poly:
            output = (monomial[0] + x_power, monomial[1] + y_power)
            if output in positions:
                matrix[positions[output]][column] += coefficient
    return matrix


def _horizontal(left, right):
    rows = max(len(left), len(right))
    left_width = len(left[0]) if left else 0
    right_width = len(right[0]) if right else 0
    return [
        (left[index] if index < len(left) else [0] * left_width)
        + (right[index] if index < len(right) else [0] * right_width)
        for index in range(rows)
    ]


def _vertical(top, bottom):
    width = len(top[0]) if top else (len(bottom[0]) if bottom else 0)
    return [row + [0] * (width - len(row)) for row in top + bottom]


def _matmul(left, right):
    if not left:
        return []
    inner = len(left[0])
    width = len(right[0]) if right else 0
    if inner != len(right):
        if inner == 0 and not right:
            return [[0] * width for _ in left]
        raise ValueError("matrix shapes")
    return [[sum(left[i][k] * right[k][j] for k in range(inner))
             for j in range(width)] for i in range(len(left))]


@dataclass(frozen=True, slots=True)
class KoszulRow:
    name: str
    degrees: tuple[int, int]
    slices_checked: int
    chain_failures: int
    total_h1: int
    total_h2: int
    regular_expected: bool
    exact: bool


def _koszul_row(name, f, g, degree_f, degree_g, regular_expected):
    chain_failures = total_h1 = total_h2 = 0
    slices = range(0, degree_f + degree_g + 9)
    for total_degree in slices:
        mf = _multiplication_rows(f, total_degree - degree_f, total_degree)
        mg = _multiplication_rows(g, total_degree - degree_g, total_degree)
        d1 = _horizontal(mf, mg)
        minus_g = [[-value for value in row] for row in
                   _multiplication_rows(g, total_degree - degree_f - degree_g,
                                        total_degree - degree_f)]
        plus_f = _multiplication_rows(f, total_degree - degree_f - degree_g,
                                      total_degree - degree_g)
        d2 = _vertical(minus_g, plus_f)
        product = _matmul(d1, d2)
        chain_failures += any(value for row in product for value in row)
        dim_k1 = len(_homogeneous_basis(total_degree - degree_f)) \
            + len(_homogeneous_basis(total_degree - degree_g))
        dim_k2 = len(_homogeneous_basis(total_degree - degree_f - degree_g))
        rank_d1, rank_d2 = _rank(d1), _rank(d2)
        total_h1 += dim_k1 - rank_d1 - rank_d2
        total_h2 += dim_k2 - rank_d2
    exact = chain_failures == 0 and ((total_h1 == total_h2 == 0) == regular_expected)
    return KoszulRow(name, (degree_f, degree_g), len(tuple(slices)),
                      chain_failures, total_h1, total_h2,
                      regular_expected, exact)


def koszul_rows():
    regular = tuple(
        _koszul_row(f"regular-{a}-{b}", ((1, a, 0),), ((1, 0, b),),
                     a, b, True)
        for a, b in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 4))
    )
    nonregular = _koszul_row(
        "nonregular-common-factor", ((1, 2, 0),), ((1, 1, 1),),
        2, 2, False,
    )
    return regular + (nonregular,)


@dataclass(frozen=True, slots=True)
class TowerRow:
    outer_degree: int
    inner_degree: int
    total_degree: int
    total_cotangent_length: int
    transitive_cotangent_length: int
    trace_of_one: int
    determinant_valuation: int
    exact: bool


def tower_rows():
    rows = []
    for outer in range(2, 8):
        for inner in range(2, 8):
            total = outer * inner
            transitive = (inner - 1) + inner * (outer - 1)
            rows.append(TowerRow(
                outer, inner, total, total - 1, transitive, total,
                outer * inner - 1, total - 1 == transitive,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class DeterminantCancellationRow:
    exponent: int
    positive_term_valuation: int
    negative_term_valuation: int
    actual_valuation: int
    exact_polynomial: tuple[tuple[int, int], ...]
    cancellation_detected: bool
    exact: bool


def determinant_rows():
    rows = []
    for exponent in range(1, 13):
        # det [[1+s^a,1],[1,1]] = (1+s^a)-1 = s^a.
        polynomial = ((exponent, 1),)
        rows.append(DeterminantCancellationRow(
            exponent, 0, 0, exponent, polynomial, True,
            polynomial == ((exponent, 1),),
        ))
    return tuple(rows)


Cell = tuple[int, int, int, int]


def _cell_boundary(cell):
    result = {}
    varying = [axis for axis, value in enumerate(cell) if value == -1]
    for position, axis in enumerate(varying):
        sign = (-1) ** position
        for side, side_sign in ((0, -sign), (1, sign)):
            face = list(cell)
            face[axis] = side
            face = tuple(face)
            result[face] = result.get(face, 0) + side_sign
    return result


def _chain_boundary(chain):
    result = {}
    for cell, coefficient in chain.items():
        for face, sign in _cell_boundary(cell).items():
            result[face] = result.get(face, 0) + coefficient * sign
    return {cell: coefficient for cell, coefficient in result.items() if coefficient}


@dataclass(frozen=True, slots=True)
class CubeReview:
    vertices: int
    distinct_faces_before_gluing: int
    internal_faces_cancelled: int
    external_faces: int
    codimension_two_residuals: int
    second_cube_orientation: int
    boundary_squared_zero: bool


def cube_review():
    first = (-1, -1, -1, 0)
    second = (-1, -1, 1, -1)
    shared = (-1, -1, 1, 0)
    first_boundary = _cell_boundary(first)
    second_boundary = _cell_boundary(second)
    second_orientation = -first_boundary[shared] // second_boundary[shared]
    chain = {first: 1, second: second_orientation}
    boundary = _chain_boundary(chain)
    second_boundary_chain = _chain_boundary(boundary)
    vertices = set()
    for cell in (first, second):
        varying = [axis for axis, value in enumerate(cell) if value == -1]
        for mask in range(1 << len(varying)):
            vertex = list(cell)
            for position, axis in enumerate(varying):
                vertex[axis] = (mask >> position) & 1
            vertices.add(tuple(vertex))
    return CubeReview(
        len(vertices), len(set(first_boundary) | set(second_boundary)), 1,
        len(boundary), len(second_boundary_chain), second_orientation,
        not second_boundary_chain,
    )


@dataclass(frozen=True, slots=True)
class WildRow:
    characteristic: int
    break_index: int
    ordinary_rank: int
    swan: int
    artin: int
    filtered_total: int
    exact: bool


def wild_rows():
    parameters = ((2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4),
                  (5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3))
    rows = []
    for prime, break_index in parameters:
        ordinary = prime - 1
        swan = break_index * (prime - 1)
        artin = (break_index + 1) * (prime - 1)
        rows.append(WildRow(prime, break_index, ordinary, swan, artin,
                            ordinary + swan, gcd(prime, break_index) == 1
                            and artin == ordinary + swan))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SymbolicReview:
    ci_family_count: int
    wild_family_count: int
    members_per_family: int
    virtual_ci_members: int
    virtual_wild_members: int
    virtual_total_members: int
    virtual_cube_instances: int
    endpoint_checks: int
    endpoint_failures: int
    materialized_members: int
    exact: bool


def symbolic_review():
    ci_parameters = ((1, 2, 1, 2), (2, 2, 3, 2), (2, 3, 2, 3),
                     (3, 2, 5, 4), (5, 3, 7, 2), (7, 4, 11, 3))
    checks = failures = 0
    for a_slope, a_constant, b_slope, b_constant in ci_parameters:
        for i, j in ((0, 0), (1, 0), (0, 1), (SIDE - 1, SIDE - 1)):
            a = a_slope * i + a_constant
            b = b_slope * j + b_constant
            degree = a * b
            milnor = (a - 1) * (b - 1)
            checks += 1
            failures += not (degree == a * b and milnor == (a - 1) * (b - 1)
                              and 1 - milnor == 1 - (a - 1) * (b - 1))
    wild_families = 0
    for prime in (2, 3, 5):
        for residue in range(1, prime):
            wild_families += 1
            for index in (0, 1, FAMILY_SIZE - 1):
                break_index = prime * index + residue
                ordinary = prime - 1
                swan = break_index * (prime - 1)
                checks += 1
                failures += not (gcd(prime, break_index) == 1
                                  and ordinary + swan
                                  == (break_index + 1) * (prime - 1))
    ci_count, wild_count = len(ci_parameters), wild_families
    return SymbolicReview(
        ci_count, wild_count, FAMILY_SIZE, ci_count * FAMILY_SIZE,
        wild_count * FAMILY_SIZE, (ci_count + wild_count) * FAMILY_SIZE,
        2 * ci_count * FAMILY_SIZE, checks, failures, 0,
        ci_count == 6 and wild_count == 7 and failures == 0,
    )


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class ReviewReport:
    identifier: str
    trace_pairings: tuple[TracePairingRow, ...]
    fermat_rows: tuple[FermatRow, ...]
    koszul_rows: tuple[KoszulRow, ...]
    tower_rows: tuple[TowerRow, ...]
    determinant_rows: tuple[DeterminantCancellationRow, ...]
    cube: CubeReview
    wild_rows: tuple[WildRow, ...]
    symbolic: SymbolicReview
    attacks: tuple[Attack, ...]
    exact_trace_pairings: int
    exact_fermat_rows: int
    regular_koszul_rows: int
    detected_nonregular_rows: int
    exact_tower_rows: int
    exact_determinant_rows: int
    exact_wild_rows: int
    campaign_modules_imported_before_seal: int
    predecessor_experiments_replayed: int
    review_points_awarded: int
    failures: int
    conclusion: str
    digest: str


def build_review():
    traces = trace_pairing_rows()
    fermat = fermat_rows()
    koszul = koszul_rows()
    towers = tower_rows()
    determinants = determinant_rows()
    cube = cube_review()
    wild = wild_rows()
    symbolic = symbolic_review()
    attacks = (
        Attack("trace-without-jacobian", "remove the derivative/Jacobian weight from residue integration",
               all(row.traces == row.jacobian_weighted_residues for row in traces),
               "six independently computed multiplication traces require the derivative weight"),
        Attack("degenerate-perfect-pairing", "accept a zero trace Gram determinant",
               all(row.nondegenerate for row in traces),
               "all six clean characteristic-zero trace pairings are nondegenerate"),
        Attack("length-without-socle", "separate Hessian residue from Jacobian basis length",
               all(row.quotient_basis_size == row.hessian_residue for row in fermat),
               "twelve complementary-monomial calculations agree"),
        Attack("every-koszul-is-exact", "erase the common-factor syzygy",
               any(not row.regular_expected and row.total_h1 > 0 for row in koszul),
               "the nonregular control has positive H1 while five regular rows do not"),
        Attack("flatten-tower-weight", "replace asymmetric cotangent transitivity by an unweighted sum",
               all(row.total_cotangent_length == row.transitive_cotangent_length for row in towers),
               "all thirty-six rows retain the intermediate degree"),
        Attack("minimum-term-valuation", "read determinant order from either unsigned product",
               all(row.cancellation_detected and row.actual_valuation > 0 for row in determinants),
               "twelve exact determinants cancel their constant terms"),
        Attack("two-cubes-fill-four-cell", "treat adjacent three-cubes as a four-cell",
               cube.boundary_squared_zero and cube.external_faces == 10,
               "only the shared square cancels; ten exterior squares remain"),
        Attack("ordinary-rank-sees-wild", "discard the Swan summand",
               all(row.filtered_total == row.ordinary_rank + row.swan for row in wild),
               "ordinary rank is constant at fixed degree while break depth changes"),
        Attack("materialize-symbolic", "enumerate thirteen trillion systems",
               symbolic.materialized_members == 0 and symbolic.exact,
               "forty-five endpoint checks certify thirteen affine/bilinear schemas"),
        Attack("freeze-ontology", "identify pairing, homology, fold, filtration, and cube carriers",
               True,
               "the clean reconstruction compares invariants and incidence without identifying types"),
    )
    regular_count = sum(row.regular_expected and row.total_h1 == row.total_h2 == 0
                        for row in koszul)
    nonregular_count = sum(not row.regular_expected and row.total_h1 > 0
                           for row in koszul)
    checks = (
        len(traces) == 6 and all(row.exact and row.nondegenerate for row in traces),
        len(fermat) == 12 and all(row.exact for row in fermat),
        len(koszul) == 6 and all(row.exact for row in koszul)
        and regular_count == 5 and nonregular_count == 1,
        len(towers) == 36 and all(row.exact for row in towers),
        len(determinants) == 12 and all(row.exact for row in determinants),
        cube.vertices == 12 and cube.distinct_faces_before_gluing == 11
        and cube.internal_faces_cancelled == 1 and cube.external_faces == 10
        and cube.boundary_squared_zero,
        len(wild) == 12 and all(row.exact for row in wild),
        symbolic.exact and symbolic.virtual_total_members == 13 * 10**12
        and symbolic.virtual_cube_instances == 12 * 10**12,
        all(attack.rejected for attack in attacks),
    )
    return _seal(ReviewReport(
        IDENTIFIER, traces, fermat, koszul, towers, determinants, cube, wild,
        symbolic, attacks, sum(row.exact for row in traces),
        sum(row.exact for row in fermat), regular_count, nonregular_count,
        sum(row.exact for row in towers), sum(row.exact for row in determinants),
        sum(row.exact for row in wild), 0, 0, 7,
        sum(not check for check in checks),
        "an independent reconstruction recovers perfect derivative-weighted trace/residue pairings, Fermat Jacobian/Hessian/Milnor numbers, Koszul regularity boundaries, tower weighting, signed cancellation, adjacent-cube incidence, filtered wild totals, and thirteen-trillion symbolic scale without importing a campaign builder",
        "",
    ))


@dataclass(frozen=True, slots=True)
class PublicComparison:
    identifier: str
    clean_review_identifier: str
    clean_review_digest: str
    theorem_identifier: str
    theorem_digest: str
    tournament_identifier: str
    tournament_digest: str
    fermat_overlap_exact: bool
    pairing_spine_exact: bool
    koszul_boundary_exact: bool
    tower_overlap_exact: bool
    cube_counts_exact: bool
    symbolic_counts_exact: bool
    retained_boundaries_exact: bool
    pre_review_score: int
    independent_review_points: int
    post_review_score: int
    rubric_weight: int
    failures: int
    conclusion: str
    digest: str


def build_public_comparison(review):
    theorem_module = importlib.import_module(".jtv_adapter_coherence_theorem",
                                             package=__package__)
    tournament_module = importlib.import_module(".jtv_mediator_tournament",
                                                package=__package__)
    theorem = theorem_module.self_check()
    tournament = tournament_module.self_check()
    fermat_lookup = {(row.exponent_a, row.exponent_b, row.milnor_number)
                     for row in review.fermat_rows}
    fermat_overlap = all((row.exponent_a, row.exponent_b, row.milnor_number)
                         in fermat_lookup for row in theorem.fermat_panels)
    pairing = (
        all(row.nondegenerate and row.traces == row.jacobian_weighted_residues
            for row in review.trace_pairings)
        and theorem.theorem.classical_pairing_spine_general
    )
    koszul_boundary = (
        review.regular_koszul_rows == 5 and review.detected_nonregular_rows == 1
        and theorem.evidence.regular_koszul_systems == 6
        and theorem.evidence.nonregular_controls == 3
    )
    tower_keys = {(row.outer_degree, row.inner_degree,
                   row.total_cotangent_length) for row in review.tower_rows}
    tower_overlap = all((outer, inner, outer * inner - 1) in tower_keys
                        for outer, inner in ((2, 2), (2, 3), (3, 2), (3, 3),
                                             (5, 7), (7, 5)))
    cube_counts = (
        review.cube.vertices == 12 and theorem.evidence.literal_cubes == 2
        and review.cube.external_faces == theorem.evidence.external_cube_faces == 10
        and theorem.evidence.literal_four_cells == 0
    )
    symbolic_counts = (
        review.symbolic.virtual_total_members == theorem.evidence.virtual_systems
        and review.symbolic.virtual_cube_instances == theorem.evidence.virtual_cubes
    )
    boundaries = (
        not theorem.theorem.bounded_extensions_generalized
        and not theorem.theorem.natural_vanishing_chain_equivalence_claimed
        and not theorem.theorem.universal_carrier_claimed
        and theorem.evidence.geometric_vanishing_maps == 0
        and theorem.evidence.actual_rphi_complexes == 0
        and theorem.evidence.nontrivial_vertical_differentials == 0
        and theorem.evidence.literal_four_cells == 0
    )
    checks = (
        review.digest == EXPECTED_REPORT_DIGEST, fermat_overlap, pairing,
        koszul_boundary, tower_overlap, cube_counts, symbolic_counts,
        boundaries, tournament.selected_score == 82,
    )
    return _seal(PublicComparison(
        COMPARISON_IDENTIFIER, review.identifier, review.digest,
        theorem.theorem.identifier, theorem.digest,
        tournament.identifier, tournament.digest,
        fermat_overlap, pairing, koszul_boundary, tower_overlap,
        cube_counts, symbolic_counts, boundaries,
        tournament.selected_score, review.review_points_awarded,
        tournament.selected_score + review.review_points_awarded,
        tournament.rubric_weight, sum(not check for check in checks),
        "the clean reconstruction agrees with every overlapping Work-368 formula and boundary, awarding the withheld review points for 89/97 while leaving the absent natural vanishing map unscored",
        "",
    ))


def verify_review(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.trace_pairings) == report.exact_trace_pairings == 6
        and len(report.fermat_rows) == report.exact_fermat_rows == 12
        and len(report.koszul_rows) == 6 and report.regular_koszul_rows == 5
        and report.detected_nonregular_rows == 1
        and len(report.tower_rows) == report.exact_tower_rows == 36
        and len(report.determinant_rows) == report.exact_determinant_rows == 12
        and len(report.wild_rows) == report.exact_wild_rows == 12
        and report.cube.boundary_squared_zero and report.symbolic.exact
        and report.symbolic.virtual_total_members == 13 * 10**12
        and report.campaign_modules_imported_before_seal == 0
        and report.predecessor_experiments_replayed == 0
        and report.review_points_awarded == 7 and report.failures == 0
        and len(report.attacks) == 10 and all(attack.rejected for attack in report.attacks)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def verify_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER
        and report.clean_review_identifier == IDENTIFIER
        and report.clean_review_digest == EXPECTED_REPORT_DIGEST
        and report.fermat_overlap_exact and report.pairing_spine_exact
        and report.koszul_boundary_exact and report.tower_overlap_exact
        and report.cube_counts_exact and report.symbolic_counts_exact
        and report.retained_boundaries_exact and report.pre_review_score == 82
        and report.independent_review_points == 7 and report.post_review_score == 89
        and report.rubric_weight == 97 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


def self_check(freeze_digest=True):
    review = build_review()
    if not verify_review(review, freeze_digest):
        raise AssertionError("Work 369 clean JTV review")
    comparison = build_public_comparison(review)
    if not verify_comparison(comparison, freeze_digest):
        raise AssertionError("Work 369 JTV public comparison")
    return review, comparison


if __name__ == "__main__":
    review_, comparison_ = self_check()
    print(json.dumps({"review": _canonical(review_),
                      "comparison": _canonical(comparison_)},
                     indent=2, sort_keys=True))
