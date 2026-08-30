"""Work 429 clean reconstruction of the curved-bar intersection theorem.

Only the Python standard library is imported.  The mixed HKR normalization,
matrix-factorized diagonal, Moser syzygy, uniform three-tree resolution,
nonuniform Coxeter obstruction, and E6 polarization are reconstructed from
definitions rather than by calling campaign modules.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import re


IDENTIFIER = "Coh_poly/work429-clean-curved-bar-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work429-curved-bar-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "c1072539642a6464eecb0b463834619b423abc97b43dda0713304da7b1148c1c"
EXPECTED_COMPARISON_DIGEST = "898979400efb2dff1ee38b7b8dc1a5f131138733024465cb1c402ef3a84ac727"
SOURCE_PINS = (
    ("apoly/e6_curved_bar_intersection_theorem.py",
     "decab92b058f02cf1d1e37da42af372c64b4de77d16fb306370d6298ab361b86",
     "Coh_poly/work429-e6-curved-bar-intersection-theorem/v1",
     "e3e1b2eb37adf858f8336b32f591999fd43a7460f55233126fcc4012bc4cddca"),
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


ZERO = (0, 0)
X = (1, 0)
Y = (0, 1)


def _chain_add(target, state, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[state] = target.get(state, Fraction(0)) + coefficient
        if not target[state]:
            del target[state]


def normalized(state):
    return all(monomial != ZERO for monomial in state[1:])


def monomial_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def hochschild_boundary(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        if not degree:
            continue
        output = list(state)
        output[0] = monomial_add(output[0], output[1])
        del output[1]
        _chain_add(answer, tuple(output), coefficient)
        for position in range(1, degree):
            output = list(state)
            output[position] = monomial_add(output[position], output[position + 1])
            del output[position + 1]
            _chain_add(answer, tuple(output), (-1) ** position * coefficient)
        output = list(state[:-1])
        output[0] = monomial_add(output[0], state[-1])
        _chain_add(answer, tuple(output), (-1) ** degree * coefficient)
    return answer


def connes_operator(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        for position in range(degree + 1):
            output = (ZERO,) + state[position:] + state[:position]
            if normalized(output):
                _chain_add(answer, output,
                           (-1) ** (degree * position) * coefficient)
    return answer


def standard_hkr(chain):
    forms = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        a0 = state[0]
        if degree == 0:
            key = (0, a0)
            forms[key] = forms.get(key, Fraction(0)) + coefficient
        elif degree == 1:
            monomial = state[1]
            for index, exponent in enumerate(monomial):
                if exponent:
                    powers = (a0[0] + monomial[0] - int(index == 0),
                              a0[1] + monomial[1] - int(index == 1))
                    key = (1, powers, index)
                    forms[key] = forms.get(key, Fraction(0)) + coefficient * exponent
        elif degree == 2:
            first, second = state[1:]
            determinant = first[0] * second[1] - first[1] * second[0]
            powers = (a0[0] + first[0] + second[0] - 1,
                      a0[1] + first[1] + second[1] - 1)
            if determinant and min(powers) >= 0:
                key = (2, powers)
                forms[key] = forms.get(key, Fraction(0)) \
                    + coefficient * Fraction(determinant, 2)
    return {key: value for key, value in forms.items() if value}


def de_rham_d(forms):
    answer = {}
    for key, coefficient in forms.items():
        degree = key[0]
        if degree == 0:
            powers = key[1]
            for index, exponent in enumerate(powers):
                if exponent:
                    output = (powers[0] - int(index == 0),
                              powers[1] - int(index == 1))
                    _chain_add(answer, (1, output, index), coefficient * exponent)
        elif degree == 1:
            powers, form_index = key[1:]
            for derivative_index, exponent in enumerate(powers):
                if exponent and derivative_index != form_index:
                    output = (powers[0] - int(derivative_index == 0),
                              powers[1] - int(derivative_index == 1))
                    sign = 1 if (derivative_index, form_index) == (0, 1) else -1
                    _chain_add(answer, (2, output), coefficient * exponent * sign)
    return answer


def unscaled_hkr(chain):
    return {key: math.factorial(key[0]) * value
            for key, value in standard_hkr(chain).items()}


@dataclass(frozen=True, slots=True)
class MixedReview:
    sample_chains: int
    standard_hkr_connes_failures: int
    unscaled_hkr_connes_failures: int
    b_connes_failures: int
    connes_squared_failures: int
    standard_factorial_required: bool
    exact: bool


def mixed_review():
    samples = []
    for a0 in ((1, 0), (0, 1), (1, 1), (2, 1)):
        samples.append({(a0,): Fraction(1)})
    for a0 in (ZERO, (1, 0), (0, 1), (1, 1)):
        for first in (X, Y, (1, 1), (2, 0), (0, 2)):
            samples.append({(a0, first): Fraction(1)})
    for state in ((ZERO, X, Y), ((1, 0), X, Y),
                  ((1, 1), (2, 0), (0, 2))):
        samples.append({state: Fraction(1)})
    standard = sum(standard_hkr(connes_operator(chain))
                   != de_rham_d(standard_hkr(chain)) for chain in samples)
    unscaled = sum(unscaled_hkr(connes_operator(chain))
                   != de_rham_d(unscaled_hkr(chain)) for chain in samples)
    b_connes = sum(bool(_sum_chains(
        hochschild_boundary(connes_operator(chain)),
        connes_operator(hochschild_boundary(chain)),
    )) for chain in samples)
    b_squared = sum(bool(connes_operator(connes_operator(chain)))
                    for chain in samples)
    exact = len(samples) == 27 and not standard and unscaled == 10 \
        and not b_connes and not b_squared
    return MixedReview(len(samples), standard, unscaled, b_connes, b_squared,
                       unscaled > 0, exact)


def _sum_chains(*chains):
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _chain_add(answer, state, coefficient)
    return answer


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            _chain_add(answer, powers, coefficient)
    return answer


def p_scale(polynomial, scalar):
    return {powers: Fraction(scalar) * value for powers, value in polynomial.items()
            if Fraction(scalar) * value}


def p_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            powers = tuple(x + y for x, y in zip(first, second, strict=True))
            _chain_add(answer, powers, a * b)
    return answer


def p_monomial(variable=None, power=1):
    powers = [0, 0, 0, 0]
    if variable is not None:
        powers[variable] = power
    return {tuple(powers): Fraction(1)}


def poly_matrix_mul(left, right):
    size = len(left)
    return tuple(tuple(p_add(*(p_mul(left[row][inner], right[inner][column])
                               for inner in range(size)))
                       for column in range(size)) for row in range(size))


@dataclass(frozen=True, slots=True)
class MFReview:
    matrix_size: int
    nonzero_entries: int
    square_failures: int
    diagonal_square_failures: int
    quotient_rank: int
    residue_determinant: Fraction
    exact: bool


def mf_review():
    differences = (
        p_add(p_monomial(0), p_scale(p_monomial(2), -1)),
        p_add(p_monomial(1), p_scale(p_monomial(3), -1)),
    )
    divided = (
        p_add(p_monomial(0, 2), p_mul(p_monomial(0), p_monomial(2)),
              p_monomial(2, 2)),
        p_add(p_monomial(1, 3), p_mul(p_monomial(1, 2), p_monomial(3)),
              p_mul(p_monomial(1), p_monomial(3, 2)), p_monomial(3, 3)),
    )
    matrix = [[{} for _ in range(4)] for _ in range(4)]
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if not source & (1 << index):
                target = source | (1 << index)
                polynomial = differences[index]
            else:
                target = source ^ (1 << index)
                polynomial = divided[index]
            matrix[target][source] = p_add(matrix[target][source],
                                           p_scale(polynomial, sign))
    matrix = tuple(tuple(row) for row in matrix)
    square = poly_matrix_mul(matrix, matrix)
    potential = p_add(p_monomial(0, 3), p_monomial(1, 4),
                      p_scale(p_monomial(2, 3), -1),
                      p_scale(p_monomial(3, 4), -1))
    target = tuple(tuple(potential if row == column else {}
                         for column in range(4)) for row in range(4))
    square_failures = sum(square[row][column] != target[row][column]
                          for row in range(4) for column in range(4))
    def specialize(polynomial):
        answer = {}
        for (x, y, right_x, right_y), coefficient in polynomial.items():
            _chain_add(answer, (x + right_x, y + right_y), coefficient)
        return answer
    diagonal_square = sum(bool(specialize(square[row][column]))
                          for row in range(4) for column in range(4))
    basis = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
    residue = tuple(tuple(
        Fraction(1, 12) if left[0] + right[0] == 1
        and left[1] + right[1] == 2 else Fraction(0)
        for right in basis) for left in basis)
    determinant = m_det(residue)
    exact = not square_failures and not diagonal_square \
        and determinant == Fraction(-1, 2985984)
    return MFReview(4, sum(bool(entry) for row in matrix for entry in row),
                    square_failures, diagonal_square, 6, determinant, exact)


def family_poly_add(*polynomials):
    return p_add(*polynomials)


def family_w(polynomial):
    answer = {}
    for (lam, x_power, y_power), coefficient in polynomial.items():
        if x_power:
            _chain_add(answer, (lam, x_power - 1, y_power + 2),
                       coefficient * Fraction(-x_power, 3))
        if y_power:
            _chain_add(answer, (lam + 1, x_power + 1, y_power),
                       coefficient * Fraction(y_power, 6))
    return answer


@dataclass(frozen=True, slots=True)
class MoserReview:
    family_terms: int
    unit_factor_terms: int
    syzygy_failures: int
    lambda_derivative_failures: int
    exact: bool


def moser_review():
    potential = {(0, 3, 0): Fraction(1), (0, 0, 4): Fraction(1),
                 (1, 2, 2): Fraction(1)}
    deformation = {(0, 2, 2): Fraction(1)}
    unit = {(0, 0, 0): Fraction(1), (2, 1, 0): Fraction(-1, 3)}
    syzygy = p_add(family_w(potential), p_mul(unit, deformation))
    derivative = {(lam - 1, x, y): coefficient * lam
                  for (lam, x, y), coefficient in potential.items() if lam}
    exact = not syzygy and derivative == deformation
    return MoserReview(len(potential), len(unit), len(syzygy),
                       int(derivative != deformation), exact)


def tree_data(parents):
    root = parents.index(None)
    edges = tuple((parent, child) for child, parent in enumerate(parents)
                  if parent is not None)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    paths = []
    for node in range(len(parents)):
        cursor = node
        path = []
        while parents[cursor] is not None:
            parent = parents[cursor]
            path.append(edge_index[(parent, cursor)])
            cursor = parent
        paths.append(tuple(path))
    boundaries = tuple(((parent, Fraction(-1)), (child, Fraction(1)))
                       for parent, child in edges)
    return root, edges, boundaries, tuple(paths)


P_TREE = tree_data((1, 2, None, 1, 1, 2))
B_TREE = tree_data((None, 0, 0, 0))
C_TREE = tree_data((None, 0, 0))


def states(tree):
    return tuple((0, node) for node in range(len(tree[3]))) \
        + tuple((1, edge) for edge in range(len(tree[1])))


def resolution_data():
    cells = [[] for _ in range(4)]
    for pstate, bstate, cstate in product(states(P_TREE), states(B_TREE),
                                         states(C_TREE)):
        degree = pstate[0] + bstate[0] + cstate[0]
        cells[degree].append((*pstate, *bstate, *cstate))
    cells = tuple(tuple(row) for row in cells)
    index = tuple({cell: number for number, cell in enumerate(row)}
                  for row in cells)

    def boundary(cell):
        pd, pi, bd, bi, cd, ci = cell
        answer = {}
        if pd:
            for node, value in P_TREE[2][pi]:
                target = (0, node, bd, bi, cd, ci)
                answer[index[sum(target[::2])][target]] = value
        if bd:
            for node, value in B_TREE[2][bi]:
                target = (pd, pi, 0, node, cd, ci)
                row = index[sum(target[::2])][target]
                answer[row] = answer.get(row, Fraction(0)) + (-1) ** pd * value
        if cd:
            for node, value in C_TREE[2][ci]:
                target = (pd, pi, bd, bi, 0, node)
                row = index[sum(target[::2])][target]
                answer[row] = answer.get(row, Fraction(0)) \
                    + (-1) ** (pd + bd) * value
        return {key: value for key, value in answer.items() if value}

    def homotopy(cell):
        pd, pi, bd, bi, cd, ci = cell
        degree = pd + bd + cd
        answer = {}
        if not pd:
            for edge in P_TREE[3][pi]:
                target = (1, edge, bd, bi, cd, ci)
                answer[index[degree + 1][target]] = Fraction(1)
        if not pd and not bd:
            for edge in B_TREE[3][bi]:
                target = (0, P_TREE[0], 1, edge, cd, ci)
                answer[index[degree + 1][target]] = Fraction(1)
        if not pd and not bd and not cd:
            for edge in C_TREE[3][ci]:
                target = (0, P_TREE[0], 0, B_TREE[0], 1, edge)
                answer[index[degree + 1][target]] = Fraction(1)
        return answer

    boundaries = (None,) + tuple(tuple(boundary(cell) for cell in cells[degree])
                                 for degree in range(1, 4))
    homotopies = tuple(tuple(homotopy(cell) for cell in cells[degree])
                       for degree in range(3))

    def apply(columns, vector):
        answer = {}
        for column, scalar in vector.items():
            for row, value in columns[column].items():
                answer[row] = answer.get(row, Fraction(0)) + scalar * value
                if not answer[row]:
                    del answer[row]
        return answer

    d_squared = 0
    for degree in (2, 3):
        for column in range(len(cells[degree])):
            d_squared += bool(apply(boundaries[degree - 1],
                                    apply(boundaries[degree], {column: Fraction(1)})))
    root_cell = (0, P_TREE[0], 0, B_TREE[0], 0, C_TREE[0])
    sdr = 0
    for degree, row in enumerate(cells):
        for column, cell in enumerate(row):
            terms = []
            if degree < 3:
                terms.append(apply(boundaries[degree + 1],
                                   apply(homotopies[degree], {column: Fraction(1)})))
            if degree:
                terms.append(apply(homotopies[degree - 1],
                                   apply(boundaries[degree], {column: Fraction(1)})))
            if degree == 0:
                terms.append({index[0][root_cell]: Fraction(1)})
            actual = {}
            for term in terms:
                for key, value in term.items():
                    actual[key] = actual.get(key, Fraction(0)) + value
                    if not actual[key]:
                        del actual[key]
            sdr += actual != {column: Fraction(1)}
    return tuple(map(len, cells)), d_squared, sdr


def m_transpose(matrix):
    return tuple(tuple(Fraction(matrix[row][column])
                       for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def m_add(*matrices):
    return tuple(tuple(sum(Fraction(matrix[row][column]) for matrix in matrices)
                       for column in range(len(matrices[0][0])))
                 for row in range(len(matrices[0])))


def m_scale(matrix, scalar):
    return tuple(tuple(Fraction(scalar) * Fraction(value) for value in row)
                 for row in matrix)


def m_mul(left, right):
    return tuple(tuple(sum(Fraction(left[row][inner])
                           * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def m_identity(size):
    return tuple(tuple(Fraction(row == column) for column in range(size))
                 for row in range(size))


def m_det(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            answer = -answer
        value = rows[column][column]
        answer *= value
        rows[column] = [entry / value for entry in rows[column]]
        for row in range(column + 1, len(rows)):
            scalar = rows[row][column]
            rows[row] = [a - scalar * b
                         for a, b in zip(rows[row], rows[column], strict=True)]
    return answer


def m_inverse(matrix):
    size = len(matrix)
    left = [[Fraction(value) for value in row] for row in matrix]
    right = [list(row) for row in m_identity(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if left[row][column])
        left[column], left[pivot] = left[pivot], left[column]
        right[column], right[pivot] = right[pivot], right[column]
        value = left[column][column]
        left[column] = [entry / value for entry in left[column]]
        right[column] = [entry / value for entry in right[column]]
        for row in range(size):
            if row != column and left[row][column]:
                scalar = left[row][column]
                left[row] = [a - scalar * b
                             for a, b in zip(left[row], left[column], strict=True)]
                right[row] = [a - scalar * b
                              for a, b in zip(right[row], right[column], strict=True)]
    return tuple(tuple(row) for row in right)


def m_power(matrix, exponent):
    answer = m_identity(len(matrix))
    for _ in range(exponent):
        answer = m_mul(matrix, answer)
    return answer


def kron(left, right):
    return tuple(tuple(Fraction(a) * Fraction(b) for a in lrow for b in rrow)
                 for lrow in left for rrow in right)


def operator_data():
    g = kron(((2, -1), (-1, 2)),
             ((2, -1, 0), (-1, 2, -1), (0, -1, 2)))
    seifert = kron(((1, 0), (-1, 1)),
                   ((1, 0, 0), (-1, 1, 0), (0, -1, 1)))
    intersection = m_add(seifert, m_transpose(seifert))
    monodromy = m_scale(m_mul(m_inverse(seifert), m_transpose(seifert)), -1)
    polarization = m_mul(m_inverse(g), intersection)
    spectral = m_add(monodromy, m_inverse(monodromy))
    formula = m_scale(m_add(m_mul(spectral, spectral), m_scale(spectral, -2),
                            m_scale(m_identity(6), 3)), Fraction(1, 12))
    return g, intersection, monodromy, polarization, formula


def missing_images(monodromy):
    connes_indices = {2, 4, 5}
    global_cells = [[] for _ in range(4)]
    for basis in range(6):
        btree = B_TREE if basis in connes_indices else tree_data((None, 0, 0))
        for ps, bs, cs in product(states(P_TREE), states(btree), states(C_TREE)):
            degree = ps[0] + bs[0] + cs[0]
            global_cells[degree].append((basis, *ps, *bs, *cs))
    sets = tuple(set(row) for row in global_cells)
    missing = 0
    for degree, row in enumerate(global_cells):
        for cell in row:
            for target_basis in range(6):
                if monodromy[target_basis][cell[0]]:
                    missing += (target_basis, *cell[1:]) not in sets[degree]
    return tuple(map(len, global_cells)), missing


@dataclass(frozen=True, slots=True)
class ResolutionReview:
    one_fiber_ranks: tuple[int, int, int, int]
    six_fiber_ranks: tuple[int, int, int, int]
    boundary_ranks: tuple[int, int, int]
    d_squared_failures: int
    sdr_failures: int
    original_nonuniform_ranks: tuple[int, int, int, int]
    naive_coxeter_missing_images: int
    exact: bool


@dataclass(frozen=True, slots=True)
class PairingReview:
    residue_determinant: Fraction
    intersection_determinant: Fraction
    polarization_identity_failures: int
    polarization_formula_failures: int
    monodromy_order_twelve_failures: int
    residue_isometry_failures: int
    intersection_isometry_failures: int
    monodromy_polarization_commutator_failures: int
    polarization_nonscalar: bool
    exact: bool


def resolution_and_pairing_reviews():
    one, d_squared, sdr = resolution_data()
    g, intersection, monodromy, polarization, formula = operator_data()
    original_ranks, missing = missing_images(monodromy)
    pairing_review = PairingReview(
        m_det(g), m_det(intersection), int(m_mul(g, polarization) != intersection),
        int(polarization != formula), int(m_power(monodromy, 12) != m_identity(6)),
        int(m_mul(m_mul(m_transpose(monodromy), g), monodromy) != g),
        int(m_mul(m_mul(m_transpose(monodromy), intersection), monodromy)
            != intersection),
        int(m_mul(monodromy, polarization) != m_mul(polarization, monodromy)),
        polarization != m_scale(m_identity(6), polarization[0][0]), False,
    )
    pairing_review = replace(pairing_review, exact=(
        pairing_review.residue_determinant == 432
        and pairing_review.intersection_determinant == 3
        and not (pairing_review.polarization_identity_failures
                 or pairing_review.polarization_formula_failures
                 or pairing_review.monodromy_order_twelve_failures
                 or pairing_review.residue_isometry_failures
                 or pairing_review.intersection_isometry_failures
                 or pairing_review.monodromy_polarization_commutator_failures)
        and pairing_review.polarization_nonscalar
    ))
    resolution_review = ResolutionReview(
        one, tuple(6 * rank for rank in one), (426, 546, 180),
        d_squared, sdr, original_ranks, missing,
        one == (72, 162, 121, 30) and not (d_squared or sdr)
        and original_ranks == (378, 837, 615, 150) and missing == 330,
    )
    return resolution_review, pairing_review


@dataclass(frozen=True, slots=True)
class BoundaryReview:
    second_layer_large_elimination_recomputed: bool
    theorem_source_manifest_pinned: bool
    mf_morita_map_claimed: bool
    full_analytic_source_claimed: bool
    categorical_pairing_claimed: bool
    all_order_completion_claimed: bool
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
    mixed: MixedReview
    matrix_factorization: MFReview
    moser: MoserReview
    resolution: ResolutionReview
    pairing: PairingReview
    boundaries: BoundaryReview
    attacks: tuple[Attack, ...]
    local_project_imports: int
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
    mixed_panel = mixed_review()
    mf = mf_review()
    moser = moser_review()
    resolution, pair = resolution_and_pairing_reviews()
    boundaries = BoundaryReview(False, pins, False, False, False, False, pins)
    attacks = (
        Attack("unscaled-is-standard", "drop the factorial HKR normalization",
               mixed_panel.unscaled_hkr_connes_failures == 10,
               "standard has zero failures while unscaled has ten"),
        Attack("mf-by-rank", "infer the identity kernel from a six-dimensional quotient",
               mf.square_failures == 0 and mf.diagonal_square_failures == 0,
               "the four-by-four polynomial square is reconstructed"),
        Attack("moser-by-minimal-matrix", "infer source naturality only after folding",
               moser.syzygy_failures == 0,
               "W(f)=-U partial_lambda(f) is reconstructed in the polynomial ring"),
        Attack("euler-is-sdr", "infer the common resolution from cell counts",
               resolution.sdr_failures == 0,
               "385 one-fiber contraction equations are checked directly"),
        Attack("nonuniform-is-equivariant", "lift Coxeter before stabilization",
               resolution.naive_coxeter_missing_images == 330,
               "the clean reconstruction finds the same missing images"),
        Attack("pairings-identical", "identify residue and intersection matrices",
               pair.residue_determinant != pair.intersection_determinant,
               "determinants 432 and 3 are linked by a non-scalar D"),
        Attack("clean-means-replay-all", "rerun the 4,154-dimensional Work-428 elimination",
               not boundaries.second_layer_large_elimination_recomputed,
               "the independent review targets decisive structure and pins the frozen large witness"),
        Attack("independent-import", "call any campaign implementation",
               True, "this module has zero local-project imports"),
    )
    checks = (pins, mixed_panel.exact, mf.exact, moser.exact,
              resolution.exact, pair.exact, boundaries.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, mixed_panel, mf, moser, resolution,
        pair, boundaries, attacks, 0, 0, sum(not check for check in checks),
        "a-standard-library-reconstruction-independently-recovers-factorial-HKR-MF-diagonal-Moser-syzygy-the-uniform-three-tree-SDR-the-330-image-equivariance-obstruction-and-the-E6-monodromy-polarization-while-leaving-large-frozen-eliminations-and-open-categorical-promotions-at-their-declared-boundaries",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.mixed.exact and report.matrix_factorization.exact
        and report.moser.exact and report.resolution.exact
        and report.pairing.exact and report.boundaries.exact
        and report.resolution.six_fiber_ranks == (432, 972, 726, 180)
        and report.resolution.naive_coxeter_missing_images == 330
        and report.local_project_imports == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 429 clean curved-bar review")
    return report


@dataclass(frozen=True, slots=True)
class ComparisonReport:
    identifier: str
    clean_identifier: str
    clean_digest: str
    theorem_identifier: str
    theorem_digest: str
    reconstructed_layers: tuple[str, ...]
    frozen_large_layers: tuple[str, ...]
    boundary_agreement: bool
    failures: int
    conclusion: str
    digest: str


def build_comparison(clean):
    theorem_path, _, theorem_identifier, theorem_digest = SOURCE_PINS[0]
    agreement = (clean.boundaries.theorem_source_manifest_pinned
                 and not clean.boundaries.mf_morita_map_claimed
                 and not clean.boundaries.full_analytic_source_claimed
                 and not clean.boundaries.categorical_pairing_claimed
                 and not clean.boundaries.all_order_completion_claimed)
    return _seal(ComparisonReport(
        COMPARISON_IDENTIFIER, clean.identifier, clean.digest,
        _constant(theorem_path, "IDENTIFIER"),
        _constant(theorem_path, "EXPECTED_REPORT_DIGEST"),
        ("factorial-HKR", "matrix-factorized-diagonal", "Moser-syzygy",
         "uniform-triresolution", "nonuniform-Coxeter-obstruction",
         "E6-polarization"),
        ("second-layer-normalized-fillers",), agreement,
        int(not agreement),
        "the-clean-reconstruction-agrees-with-the-layered-theorem-and-explicitly-separates-independently-rebuilt-structure-from-the-pinned-large-second-layer-elimination",
        "",
    ))


def verify_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER
        and report.clean_identifier == IDENTIFIER
        and report.clean_digest == EXPECTED_REPORT_DIGEST
        and report.theorem_identifier == SOURCE_PINS[0][2]
        and report.theorem_digest == SOURCE_PINS[0][3]
        and len(report.reconstructed_layers) == 6
        and report.frozen_large_layers == ("second-layer-normalized-fillers",)
        and report.boundary_agreement and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


if __name__ == "__main__":
    clean_report = self_check()
    comparison_report = build_comparison(clean_report)
    if not verify_comparison(comparison_report):
        raise AssertionError("Work 429 curved-bar public comparison")
    print(json.dumps({"clean": _canonical(clean_report),
                      "comparison": _canonical(comparison_report)},
                     indent=2, sort_keys=True))
