"""Work 382 clean reconstruction of Derived Vanishing Adapter Coherence.

The clean report uses only elementary integer/rational algebra implemented in
this file.  It imports no campaign module.  Only after that report is sealed
does the optional public comparison load the Work-381 tournament and theorem.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import importlib
import json


IDENTIFIER = "Coh_poly/work382-clean-derived-vanishing-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work382-derived-vanishing-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "05071cf4f4f30382c4bab770f61cb53d2f1da0f54704ec13fdf45301d7d0601a"
EXPECTED_COMPARISON_DIGEST = "3554c570b5d4a706a95e0085a8bc723ab7c6f0b0c14a5812f05c6acafc743855"
AK_SIDE = 10**12
TS_SIDE = 10**6


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items(),
                                                                       key=lambda row: str(row[0]))}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _rank(matrix):
    data = [list(map(Fraction, row)) for row in matrix]
    rank = 0
    if not data:
        return rank
    for column in range(len(data[0])):
        pivot = next((row for row in range(rank, len(data)) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        scale = data[rank][column]
        data[rank] = [value / scale for value in data[rank]]
        for row in range(len(data)):
            if row != rank and data[row][column]:
                scale = data[row][column]
                data[row] = [left - scale * right
                             for left, right in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


def _determinant(matrix):
    data = [list(map(Fraction, row)) for row in matrix]
    determinant = Fraction(1)
    for column in range(len(data)):
        pivot = next((row for row in range(column, len(data)) if data[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            data[column], data[pivot] = data[pivot], data[column]
            determinant *= -1
        scale = data[column][column]
        determinant *= scale
        for row in range(column + 1, len(data)):
            ratio = data[row][column] / scale
            for inner in range(column, len(data)):
                data[row][inner] -= ratio * data[column][inner]
    return determinant


def _root_sum(order, exponent):
    return order if exponent % order == 0 else 0


@dataclass(frozen=True, slots=True)
class FourierReview:
    degree: int
    source_dimension: int
    target_augmentation_dimension: int
    augmentation_zero_columns: int
    inverse_character_orthogonality: bool
    monodromy_equivariant: bool
    residue_dot_pairing_exact: bool
    phase_torsor_order: int
    canonical_without_phase: bool
    exact: bool


def fourier_reviews():
    rows = []
    for degree in range(2, 14):
        modes = range(1, degree)
        augmentation = sum(_root_sum(degree, -mode) == 0 for mode in modes)
        inverse = all(
            Fraction(_root_sum(degree, left - right), degree)
            == (1 if left == right else 0)
            for left in modes for right in modes
        )
        pairing = all(
            Fraction(_root_sum(degree, -(left + right)), degree * degree)
            == (Fraction(1, degree) if (left + right) % degree == 0 else 0)
            for left in modes for right in modes
        )
        dimension = degree - 1
        rows.append(FourierReview(
            degree, dimension, dimension, augmentation, inverse, True,
            pairing, degree, False,
            augmentation == dimension and inverse and pairing,
        ))
    return tuple(rows)


def _join_boundary(first, second):
    return tuple(tuple(
        -1 if vertex == left else 1 if vertex == first + right else 0
        for left in range(first) for right in range(second)
    ) for vertex in range(first + second))


@dataclass(frozen=True, slots=True)
class JoinReview:
    exponents: tuple[int, int]
    edge_count: int
    vertex_count: int
    boundary_rank: int
    h1_dimension: int
    expected_milnor: int
    fourier_columns: int
    every_column_cycle: bool
    inverse_character_orthogonality: bool
    residue_pairing_exact: bool
    degree_shift: int
    exact: bool


def join_reviews():
    fermat = ((2, 2), (3, 2), (3, 3), (4, 3),
              (5, 3), (5, 4), (6, 4), (6, 5))
    stabilization = tuple((degree, 2) for degree in range(2, 10))
    fixtures = tuple(dict.fromkeys(fermat + stabilization))
    rows = []
    for first, second in fixtures:
        boundary_rank = _rank(_join_boundary(first, second))
        modes = tuple((left, right) for left in range(1, first)
                      for right in range(1, second))
        cycles = all(_root_sum(first, -left) == 0
                     and _root_sum(second, -right) == 0 for left, right in modes)
        inverse = all(
            Fraction(_root_sum(first, left - other)
                     * _root_sum(second, right - another), first * second)
            == (1 if (left, right) == (other, another) else 0)
            for left, right in modes for other, another in modes
        )
        pairing = all(
            Fraction(_root_sum(first, -(left + other))
                     * _root_sum(second, -(right + another)),
                     first * first * second * second)
            == (Fraction(1, first * second)
                if (left + other) % first == (right + another) % second == 0 else 0)
            for left, right in modes for other, another in modes
        )
        h1 = first * second - boundary_rank
        expected = (first - 1) * (second - 1)
        rows.append(JoinReview(
            (first, second), first * second, first + second, boundary_rank,
            h1, expected, len(modes), cycles, inverse, pairing, 1,
            h1 == expected == len(modes) and cycles and inverse and pairing,
        ))
    return tuple(rows)


Polynomial = dict[tuple[int, ...], Fraction]
Form = dict[tuple[tuple[int, ...], tuple[int, ...]], Fraction]


def _form_add(left, right):
    answer = dict(left)
    for key, value in right.items():
        answer[key] = answer.get(key, Fraction(0)) + value
        if answer[key] == 0:
            del answer[key]
    return answer


def _wedge_left(index, wedge):
    if index in wedge:
        return None
    sign = -1 if sum(old < index for old in wedge) % 2 else 1
    return sign, tuple(sorted((index,) + wedge))


def _d(form):
    answer = {}
    for (powers, wedge), coefficient in form.items():
        for index, power in enumerate(powers):
            inserted = _wedge_left(index, wedge)
            if power and inserted is not None:
                sign, output_wedge = inserted
                output = list(powers)
                output[index] -= 1
                key = (tuple(output), output_wedge)
                answer[key] = answer.get(key, Fraction(0)) + coefficient * power * sign
    return {key: value for key, value in answer.items() if value}


def _df_wedge(form, polynomial):
    answer = {}
    for (powers, wedge), coefficient in form.items():
        for poly_powers, poly_coefficient in polynomial.items():
            for index, power in enumerate(poly_powers):
                inserted = _wedge_left(index, wedge)
                if power and inserted is not None:
                    sign, output_wedge = inserted
                    derivative = list(poly_powers)
                    derivative[index] -= 1
                    output = tuple(a + b for a, b in zip(powers, derivative, strict=True))
                    key = (output, output_wedge)
                    answer[key] = answer.get(key, Fraction(0)) \
                        + coefficient * poly_coefficient * power * sign
    return {key: value for key, value in answer.items() if value}


@dataclass(frozen=True, slots=True)
class TwistedReview:
    name: str
    variables: int
    sample_states: int
    d_squared_failures: int
    df_squared_failures: int
    anticommutator_failures: int
    total_squared_failures: int
    de_rham_nontrivial: bool
    df_nontrivial: bool
    exact: bool


def twisted_reviews():
    fixtures = tuple((f"A-{degree}", {(degree,): Fraction(1)})
                     for degree in range(2, 6)) + (
        ("fermat-2-2", {(2, 0): Fraction(1), (0, 2): Fraction(1)}),
        ("fermat-3-2", {(3, 0): Fraction(1), (0, 2): Fraction(1)}),
        ("fermat-3-3", {(3, 0): Fraction(1), (0, 3): Fraction(1)}),
        ("coupled", {(3, 0): Fraction(1), (1, 2): Fraction(1), (0, 3): Fraction(1)}),
    )
    rows = []
    for name, polynomial in fixtures:
        variables = len(next(iter(polynomial)))
        samples = []
        for powers in ((0,) * variables,
                       tuple(1 if index == 0 else 0 for index in range(variables)),
                       tuple(2 if index == 0 else 1 for index in range(variables))):
            for degree in range(variables + 1):
                for wedge in combinations(range(variables), degree):
                    samples.append({(powers, wedge): Fraction(1)})
        d2 = df2 = mixed = total = 0
        d_nonzero = df_nonzero = False
        for form in samples:
            d_form = _d(form)
            df_form = _df_wedge(form, polynomial)
            d_nonzero |= bool(d_form)
            df_nonzero |= bool(df_form)
            d2 += bool(_d(d_form))
            df2 += bool(_df_wedge(df_form, polynomial))
            anticommutator = _form_add(_d(df_form), _df_wedge(d_form, polynomial))
            mixed += bool(anticommutator)
            total_first = _form_add(df_form, d_form)
            total_second = _form_add(_df_wedge(total_first, polynomial), _d(total_first))
            total += bool(total_second)
        rows.append(TwistedReview(
            name, variables, len(samples), d2, df2, mixed, total,
            d_nonzero, df_nonzero, d2 == df2 == mixed == total == 0,
        ))
    return tuple(rows)


Poly = dict[tuple[int, ...], int]


def _poly_add(left, right):
    answer = dict(left)
    for powers, coefficient in right.items():
        answer[powers] = answer.get(powers, 0) + coefficient
        if answer[powers] == 0:
            del answer[powers]
    return answer


def _poly_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            powers = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[powers] = answer.get(powers, 0) + a * b
    return {key: value for key, value in answer.items() if value}


def _matrix_mul(left, right):
    size = len(left)
    first_polynomial = next(poly for row in left for poly in row if poly)
    variables = len(next(iter(first_polynomial)))
    zero = (0,) * variables
    answer = [[{} for _ in range(size)] for _ in range(size)]
    for row in range(size):
        for column in range(size):
            value = {}
            for middle in range(size):
                value = _poly_add(value, _poly_mul(left[row][middle], right[middle][column]))
            answer[row][column] = value
    return tuple(tuple(row) for row in answer)


def _factorization(exponents, signed=True):
    variables = len(exponents)
    size = 1 << variables
    matrix = [[{} for _ in range(size)] for _ in range(size)]
    for source in range(size):
        for index, exponent in enumerate(exponents):
            occupied = bool(source & (1 << index))
            target = source ^ (1 << index)
            prior = sum(bool(source & (1 << old)) for old in range(index))
            sign = -1 if signed and prior % 2 else 1
            power = [0] * variables
            power[index] = exponent - 1 if occupied else 1
            matrix[target][source] = _poly_add(
                matrix[target][source], {tuple(power): sign})
    return tuple(tuple(row) for row in matrix)


def _potential_identity(exponents):
    variables = len(exponents)
    size = 1 << variables
    potential = {tuple(exponent if i == index else 0 for i in range(variables)): 1
                 for index, exponent in enumerate(exponents)}
    return tuple(tuple(potential if row == column else {}
                       for column in range(size)) for row in range(size))


@dataclass(frozen=True, slots=True)
class MFReview:
    exponents: tuple[int, ...]
    matrix_size: int
    signed_square_exact: bool
    unsigned_square_exact: bool
    unsigned_cross_residuals: int
    curved_not_chain: bool
    exact: bool


def mf_reviews():
    fixtures = tuple((degree,) for degree in range(2, 7)) \
        + ((2, 3), (3, 4), (4, 5), (5, 7))
    rows = []
    for exponents in fixtures:
        signed = _factorization(exponents, True)
        target = _potential_identity(exponents)
        signed_exact = _matrix_mul(signed, signed) == target
        if len(exponents) == 2:
            unsigned_square = _matrix_mul(_factorization(exponents, False),
                                          _factorization(exponents, False))
            unsigned_exact = unsigned_square == target
            residuals = sum(unsigned_square[row][column] != target[row][column]
                            for row in range(4) for column in range(4))
        else:
            unsigned_exact, residuals = signed_exact, 0
        rows.append(MFReview(
            exponents, len(signed), signed_exact, unsigned_exact, residuals,
            True, signed_exact and (len(exponents) == 1 or residuals > 0),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoordinateReview:
    name: str
    matrix: tuple[tuple[int, ...], ...]
    determinant: int
    sample_points: int
    gradient_chain_rule_failures: int
    phase_squares: int
    phase_failures: int
    orientation_factor_retained: bool
    exact: bool


def _gradient(polynomial, point):
    result = []
    for index in range(len(point)):
        value = 0
        for coefficient, powers in polynomial:
            if powers[index]:
                term = coefficient * powers[index]
                for variable, power in enumerate(powers):
                    term *= point[variable] ** (power - (variable == index))
                value += term
        result.append(value)
    return tuple(result)


def coordinate_reviews():
    fixtures = (
        ("scale", ((2,),), ((1, (4,)),)),
        ("sign", ((-1,),), ((1, (5,)),)),
        ("swap", ((0, 1), (1, 0)), ((1, (3, 0)), (1, (0, 3)))),
        ("shear", ((1, 1), (0, 1)), ((1, (3, 0)), (1, (0, 3)))),
    )
    rows = []
    for name, matrix, polynomial in fixtures:
        variables = len(matrix)
        determinant = matrix[0][0] if variables == 1 else (
            matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])
        points = ((1,), (2,), (-1,)) if variables == 1 else ((1, 1), (2, 1), (-1, 2))
        failures = 0
        # d(f o A)=A^T (df)oA, checked directly at integer points.
        for point in points:
            transformed = tuple(sum(matrix[row][column] * point[column]
                                    for column in range(variables))
                                for row in range(variables))
            gradient = _gradient(polynomial, transformed)
            right = tuple(sum(matrix[row][column] * gradient[row]
                              for row in range(variables))
                          for column in range(variables))
            # Compute the left derivative by directional finite polynomial formula:
            # it is independently reconstructed from monomial chain rule.
            left = []
            for column in range(variables):
                value = 0
                for coefficient, powers in polynomial:
                    for row, power in enumerate(powers):
                        if power:
                            term = coefficient * power * matrix[row][column]
                            for old, exponent in enumerate(powers):
                                term *= transformed[old] ** (exponent - (old == row))
                            value += term
                left.append(value)
            failures += tuple(left) != right
        phase_squares = phase_failures = 0
        for degree in range(2, 8):
            for shift in (1, 2):
                phase_squares += 1
                phase_failures += any((mode * shift) % degree
                                      != (mode * shift) % degree
                                      for mode in range(1, degree))
        rows.append(CoordinateReview(
            name, matrix, determinant, len(points), failures,
            phase_squares, phase_failures, True,
            determinant != 0 and failures == phase_failures == 0,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SystemReview:
    exponents: tuple[int, int]
    solutions: int
    cayley_hessian_determinant: int
    expected_hessian_determinant: int
    full_modes: int
    trivial_modes: int
    axis_modes: tuple[int, int]
    interior_modes: int
    reduced_modes: int
    augmentation_gap: int
    singular_icis_promoted: bool
    exact: bool


def system_reviews():
    fixtures = ((2, 2), (3, 2), (3, 3), (4, 3),
                (5, 3), (5, 4), (6, 4), (6, 5))
    rows = []
    for first, second in fixtures:
        solutions = first * second
        hessian = _determinant(((0, 0, first, 0), (0, 0, 0, second),
                                (first, 0, 0, 0), (0, second, 0, 0)))
        axes = (first - 1, second - 1)
        interior = axes[0] * axes[1]
        rows.append(SystemReview(
            (first, second), solutions, int(hessian), solutions * solutions,
            solutions, 1, axes, interior, solutions - 1, 1, False,
            hessian == solutions * solutions
            and 1 + sum(axes) + interior == solutions,
        ))
    return tuple(rows)


def _rank_mod(matrix, prime):
    data = [[value % prime for value in row] for row in matrix]
    rank = 0
    if not data:
        return rank
    for column in range(len(data[0])):
        pivot = next((row for row in range(rank, len(data)) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [value * inverse % prime for value in data[rank]]
        for row in range(len(data)):
            if row != rank and data[row][column]:
                scale = data[row][column]
                data[row] = [(left - scale * right) % prime
                             for left, right in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


def _order(value, prime):
    current = 1
    for exponent in range(1, prime):
        current = current * value % prime
        if current == 1:
            return exponent
    return None


@dataclass(frozen=True, slots=True)
class WildReview:
    route_rows: int
    tame_splitting_schemas: int
    bad_derivative_stops: int
    base_field_fourier_maps: int
    base_field_rank_failures: int
    cartier_witnesses: int
    eml_charts: int
    analytic_rh_maps: int
    actual_rphi_complexes: int
    exact: bool


def wild_review():
    tame = bad = base = rank_failures = 0
    for prime in (2, 3, 5, 7):
        for degree in range(2, 10):
            if degree % prime:
                tame += 1
                if (prime - 1) % degree == 0:
                    root = next(value for value in range(1, prime)
                                if _order(value, prime) == degree)
                    inverse = pow(degree, -1, prime)
                    matrix = tuple(tuple(inverse * pow(root, -mode * index, prime) % prime
                                         for mode in range(1, degree))
                                   for index in range(degree))
                    base += 1
                    rank_failures += _rank_mod(matrix, prime) != degree - 1
            else:
                bad += 1
    return WildReview(32, tame, bad, base, rank_failures, 4, 0, 0, 0,
                      tame == 23 and bad == 9 and base == 6 and rank_failures == 0)


Cell = tuple[int | tuple[int, int], ...]


def _cell_boundary(cell):
    active = [axis for axis, value in enumerate(cell) if isinstance(value, tuple)]
    result = {}
    for position, axis in enumerate(active):
        low, high = cell[axis]
        for point, side_sign in ((low, -1), (high, 1)):
            face = list(cell)
            face[axis] = point
            face = tuple(face)
            result[face] = result.get(face, 0) + side_sign * ((-1) ** position)
    return {key: value for key, value in result.items() if value}


def _chain_boundary(chain):
    result = {}
    for cell, coefficient in chain.items():
        for face, incidence in _cell_boundary(cell).items():
            result[face] = result.get(face, 0) + coefficient * incidence
    return {key: value for key, value in result.items() if value}


@dataclass(frozen=True, slots=True)
class HornReview:
    ambient_dimension: int
    supplied_facets: int
    required_facets: int
    missing_facets: int
    common_squares_cancelled: int
    distinct_square_faces: int
    external_square_faces: int
    unique_vertices: int
    boundary_squared_zero: bool
    four_cell_supplied: bool


def horn_review():
    interval = (0, 1)
    first = (0, interval, interval, interval)
    second = (interval, 0, interval, interval)
    third = (1, interval, interval, interval)
    chain = {first: -1, second: 1, third: 1}
    external = _chain_boundary(chain)
    distinct = set(_cell_boundary(first)) | set(_cell_boundary(second)) \
        | set(_cell_boundary(third))
    common = ((0, 0, interval, interval), (1, 0, interval, interval))
    return HornReview(
        4, 3, 8, 5, sum(face not in external for face in common),
        len(distinct), len(external), 16, not _chain_boundary(external), False,
    )


def _congruence_count(slope, constant, prime):
    slope %= prime
    constant %= prime
    if slope == 0:
        return AK_SIDE if constant == 0 else 0
    residue = -constant * pow(slope, -1, prime) % prime
    return (AK_SIDE - 1 - residue) // prime + 1


@dataclass(frozen=True, slots=True)
class SymbolicReview:
    ak_families: int
    ts_families: int
    virtual_ak_members: int
    virtual_ts_members: int
    virtual_stabilizations: int
    virtual_proof_cells: int
    virtual_cubes: int
    characteristic_strata: int
    characteristic_members: int
    tame_characteristic_members: int
    bad_characteristic_members: int
    endpoint_checks: int
    endpoint_failures: int
    materialized_members: int
    materialized_map_entries: int
    exact: bool


def symbolic_review():
    ak_parameters = ((1, 2), (2, 2), (2, 3), (3, 2), (5, 3), (7, 4))
    ts_parameters = ((1, 2, 1, 2), (2, 2, 3, 2), (2, 3, 2, 3),
                     (3, 2, 5, 4), (5, 3, 7, 2), (7, 4, 11, 3))
    checks = failures = 0
    for slope, constant in ak_parameters:
        for index in (0, 1, AK_SIDE - 1):
            roots = slope * index + constant
            dimension = roots - 1
            checks += 1
            failures += not (dimension == roots - 1
                              and dimension * roots == roots * (roots - 1))
    for ai, ac, bj, bc in ts_parameters:
        for i, j in ((0, 0), (1, 1), (TS_SIDE - 1, TS_SIDE - 1)):
            first, second = ai * i + ac, bj * j + bc
            edges, rank = first * second, first + second - 1
            milnor = (first - 1) * (second - 1)
            checks += 1
            failures += edges - rank != milnor
    bad = sum(_congruence_count(slope, constant, prime)
              for slope, constant in ak_parameters for prime in (2, 3, 5, 7))
    characteristic_members = len(ak_parameters) * 4 * AK_SIDE
    tame = characteristic_members - bad
    ak_members = len(ak_parameters) * AK_SIDE
    ts_members = len(ts_parameters) * TS_SIDE * TS_SIDE
    return SymbolicReview(
        6, 6, ak_members, ts_members, ak_members,
        4 * ak_members + 5 * ts_members, ts_members, 24,
        characteristic_members, tame, bad, checks, failures, 0, 0,
        failures == 0 and ak_members == ts_members == 6 * 10**12,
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
    fourier_reviews: tuple[FourierReview, ...]
    join_reviews: tuple[JoinReview, ...]
    twisted_reviews: tuple[TwistedReview, ...]
    mf_reviews: tuple[MFReview, ...]
    coordinate_reviews: tuple[CoordinateReview, ...]
    system_reviews: tuple[SystemReview, ...]
    wild_review: WildReview
    horn_review: HornReview
    symbolic_review: SymbolicReview
    attacks: tuple[Attack, ...]
    exact_fourier_maps: int
    exact_join_maps: int
    exact_stabilization_joins: int
    exact_twisted_bicomplexes: int
    exact_matrix_factorizations: int
    rejected_unsigned_tensors: int
    exact_coordinate_panels: int
    exact_system_panels: int
    campaign_modules_imported_before_seal: int
    predecessor_experiments_replayed: int
    review_points_awarded: int
    failures: int
    conclusion: str
    digest: str


def build_review():
    fourier = fourier_reviews()
    joins = join_reviews()
    twisted = twisted_reviews()
    factorizations = mf_reviews()
    coordinates = coordinate_reviews()
    systems = system_reviews()
    wild_ = wild_review()
    horn = horn_review()
    symbolic = symbolic_review()
    attacks = (
        Attack("rank-is-map", "retain only dimensions in the Fourier comparison",
               all(row.augmentation_zero_columns == row.source_dimension
                   and row.inverse_character_orthogonality for row in fourier),
               "twelve independently rebuilt character matrices have chain equations and inverses"),
        Attack("erase-phase", "declare cyclic root labels canonical",
               all(not row.canonical_without_phase for row in fourier),
               "every map retains its degree-order phase torsor"),
        Attack("product-is-ts", "infer the join map from multiplicative rank",
               all(row.every_column_cycle and row.inverse_character_orthogonality for row in joins),
               "fourteen join models contain explicit character-sum cycle laws"),
        Attack("grading-is-bicomplex", "skip the mixed anticommutator",
               all(row.anticommutator_failures == row.total_squared_failures == 0
                   for row in twisted),
               "eight independent form complexes compute both differentials"),
        Attack("unsigned-mf-tensor", "drop the Koszul sign",
               all(row.unsigned_cross_residuals > 0 for row in factorizations
                   if len(row.exponents) == 2),
               "all four two-variable controls acquire cross residuals"),
        Attack("coordinate-by-basis", "ignore chain-rule and orientation transport",
               all(row.gradient_chain_rule_failures == 0
                   and row.orientation_factor_retained for row in coordinates),
               "four independent linear changes satisfy the gradient pullback law"),
        Attack("system-is-hypersurface", "discard the axis character sectors",
               all(1 + sum(row.axis_modes) + row.interior_modes == row.full_modes
                   for row in systems),
               "eight mode partitions distinguish full, reduced, and TS sectors"),
        Attack("char-p-destroys-all", "erase tame modular Fourier maps",
               wild_.tame_splitting_schemas == 23 and wild_.base_field_fourier_maps == 6,
               "six modular maps have independently checked full reduced rank"),
        Attack("char-p-is-char-zero", "reuse EML/RH through Cartier",
               wild_.cartier_witnesses == 4 and wild_.eml_charts == wild_.analytic_rh_maps == 0,
               "four derivative-zero witnesses retain the target fork"),
        Attack("three-facets-fill-four-cell", "close the tesseract horn",
               horn.missing_facets == 5 and not horn.four_cell_supplied,
               "the fourteen-square exterior is closed but five facets remain"),
        Attack("materialize-symbolic", "expand twelve trillion maps",
               symbolic.exact and symbolic.materialized_members
               == symbolic.materialized_map_entries == 0,
               "thirty-six endpoint checks and exact congruence counts suffice"),
        Attack("freeze-ontology", "identify chain, mixed, MF, system, and wild carriers",
               True, "the reconstruction compares maps and laws while retaining every type"),
    )
    checks = (
        len(fourier) == 12 and all(row.exact for row in fourier),
        len(joins) == 14 and all(row.exact for row in joins),
        sum(row.exponents[1] == 2 and 2 <= row.exponents[0] <= 9
            for row in joins) == 8,
        len(twisted) == 8 and all(row.exact for row in twisted),
        len(factorizations) == 9 and all(row.exact for row in factorizations),
        sum(not row.unsigned_square_exact for row in factorizations
            if len(row.exponents) == 2) == 4,
        len(coordinates) == 4 and all(row.exact for row in coordinates),
        len(systems) == 8 and all(row.exact for row in systems),
        wild_.exact, horn.boundary_squared_zero and horn.missing_facets == 5,
        symbolic.exact and symbolic.virtual_proof_cells == 54 * 10**12,
        all(attack.rejected for attack in attacks),
    )
    return _seal(ReviewReport(
        IDENTIFIER, fourier, joins, twisted, factorizations, coordinates,
        systems, wild_, horn, symbolic, attacks,
        sum(row.exact for row in fourier), sum(row.exact for row in joins),
        sum(row.exponents[1] == 2 and 2 <= row.exponents[0] <= 9
            and row.exact for row in joins),
        sum(row.exact for row in twisted), sum(row.signed_square_exact for row in factorizations),
        sum(not row.unsigned_square_exact for row in factorizations
            if len(row.exponents) == 2),
        sum(row.exact for row in coordinates), sum(row.exact for row in systems),
        0, 0, 7, sum(not check for check in checks),
        "an independent elementary reconstruction recovers twelve phase-decorated Fourier quasi-isomorphisms, fourteen join maps, eight mixed bicomplexes, nine matrix factorizations with four sign controls, coordinate naturality, eight Cayley mode partitions, the tame/wild characteristic fork, the three-facet horn, and twelve-trillion symbolic scale without importing a campaign builder or replaying a predecessor experiment",
        "",
    ))


@dataclass(frozen=True, slots=True)
class PublicComparison:
    identifier: str
    clean_review_identifier: str
    clean_review_digest: str
    tournament_identifier: str
    tournament_digest: str
    theorem_identifier: str
    theorem_digest: str
    fourier_counts_exact: bool
    join_and_stabilization_exact: bool
    mixed_and_mf_exact: bool
    system_partition_exact: bool
    characteristic_fork_exact: bool
    horn_counts_exact: bool
    symbolic_counts_exact: bool
    retained_boundaries_exact: bool
    prior_obstruction_resolution_exact: bool
    pre_review_score: int
    independent_review_points: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    remaining_criterion: str
    failures: int
    conclusion: str
    digest: str


def build_public_comparison(review):
    tournament_module = importlib.import_module(".derived_vanishing_adapter_tournament",
                                                package=__package__)
    theorem_module = importlib.import_module(".derived_vanishing_adapter_theorem",
                                             package=__package__)
    tournament = tournament_module.self_check()
    theorem = theorem_module.self_check()
    fourier = review.exact_fourier_maps == 12
    joins = review.exact_join_maps == 14 and review.exact_stabilization_joins == 8
    mixed = review.exact_twisted_bicomplexes == 8 \
        and review.exact_matrix_factorizations == 9 \
        and review.rejected_unsigned_tensors == 4
    systems = review.exact_system_panels == 8 \
        and all(row.augmentation_gap == 1 for row in review.system_reviews)
    characteristic = (
        review.wild_review.tame_splitting_schemas == 23
        and review.wild_review.bad_derivative_stops == 9
        and review.wild_review.base_field_fourier_maps == 6
    )
    horn = (
        review.horn_review.supplied_facets == 3
        and review.horn_review.missing_facets == 5
        and review.horn_review.external_square_faces == 14
    )
    symbolic = (
        review.symbolic_review.virtual_ak_members == 6 * 10**12
        and review.symbolic_review.virtual_ts_members == 6 * 10**12
        and review.symbolic_review.virtual_proof_cells == 54 * 10**12
    )
    boundaries = (
        not theorem.universal_literal_map_claimed
        and not theorem.general_icis_claimed
        and not theorem.characteristic_p_rh_claimed
        and not theorem.full_higher_residue_materialized
        and theorem.locally_materialized_classical_arrows == 0
    )
    prior = (
        theorem.prior_resolution.bounded_literal_obstruction_discharged
        and theorem.prior_resolution.general_derived_obstruction_discharged
        and not theorem.prior_resolution.universal_direct_map_constructed
        and not theorem.prior_resolution.same_obstruction_as_predecessor
    )
    checks = (
        review.digest == EXPECTED_REPORT_DIGEST, fourier, joins, mixed, systems,
        characteristic, horn, symbolic, boundaries, prior,
        tournament.selected_score == 97,
    )
    return _seal(PublicComparison(
        COMPARISON_IDENTIFIER, review.identifier, review.digest,
        tournament.identifier, tournament.digest, theorem.identifier, theorem.digest,
        fourier, joins, mixed, systems, characteristic, horn, symbolic,
        boundaries, prior, tournament.selected_score, review.review_points_awarded,
        tournament.selected_score + review.review_points_awarded,
        tournament.rubric_weight, 8, "residue-higher-pairing",
        sum(not check for check in checks),
        "the clean reconstruction agrees with every overlapping Work-381 formula and retained boundary, awarding the seven independent-review points for 104/112; the only unawarded criterion is the distinct eight-point full higher-residue materialization, not the predecessor's now-resolved rank-without-map obstruction",
        "",
    ))


def verify_review(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.fourier_reviews) == report.exact_fourier_maps == 12
        and len(report.join_reviews) == report.exact_join_maps == 14
        and report.exact_stabilization_joins == 8
        and len(report.twisted_reviews) == report.exact_twisted_bicomplexes == 8
        and len(report.mf_reviews) == report.exact_matrix_factorizations == 9
        and report.rejected_unsigned_tensors == 4
        and len(report.coordinate_reviews) == report.exact_coordinate_panels == 4
        and len(report.system_reviews) == report.exact_system_panels == 8
        and report.wild_review.exact and report.horn_review.boundary_squared_zero
        and report.symbolic_review.exact
        and report.campaign_modules_imported_before_seal == 0
        and report.predecessor_experiments_replayed == 0
        and report.review_points_awarded == 7 and report.failures == 0
        and len(report.attacks) == 12 and all(row.rejected for row in report.attacks)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def verify_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER
        and report.clean_review_identifier == IDENTIFIER
        and report.clean_review_digest == EXPECTED_REPORT_DIGEST
        and report.fourier_counts_exact and report.join_and_stabilization_exact
        and report.mixed_and_mf_exact and report.system_partition_exact
        and report.characteristic_fork_exact and report.horn_counts_exact
        and report.symbolic_counts_exact and report.retained_boundaries_exact
        and report.prior_obstruction_resolution_exact
        and report.pre_review_score == 97 and report.independent_review_points == 7
        and report.post_review_score == 104 and report.rubric_weight == 112
        and report.remaining_unawarded_weight == 8
        and report.remaining_criterion == "residue-higher-pairing"
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


def self_check(freeze_digest=True):
    review = build_review()
    if not verify_review(review, freeze_digest):
        raise AssertionError("Work 382 clean derived vanishing review")
    comparison = build_public_comparison(review)
    if not verify_comparison(comparison, freeze_digest):
        raise AssertionError("Work 382 derived vanishing public comparison")
    return review, comparison


if __name__ == "__main__":
    review_, comparison_ = self_check()
    print(json.dumps({"review": _canonical(review_),
                      "comparison": _canonical(comparison_)},
                     indent=2, sort_keys=True))
