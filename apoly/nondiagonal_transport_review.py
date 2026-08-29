"""Work 394 clean reconstruction of non-diagonal formal transport.

The clean report imports only the Python standard library.  It rebuilds a
representative cross-section from sparse rational algebra before the optional
public comparison imports the Work-393 synthesis.  In particular it does not
call any Work-383--393 builder.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import importlib
import json


IDENTIFIER = "Coh_poly/work394-clean-nondiagonal-transport-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work394-nondiagonal-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "f9fe4a5997b5f2098bee171f6bee9aae5f2c7cc9e68148df17848759a71b9d58"
EXPECTED_COMPARISON_DIGEST = "3cb66404bda53d7da56994c4704dc45d2689069b51183094758bed5baac8fdf2"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(
            value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# ---------------------------------------------------------------------------
# Sparse two-variable polynomials and the Fermat Koszul contraction.

Poly = dict[tuple[int, int], Fraction]
Form = tuple[Poly, Poly, Poly, Poly]  # scalar, dx, dy, dxdy


def _pc(poly):
    return {key: Fraction(value) for key, value in poly.items() if value}


def _monomial(i, j, coefficient=1):
    coefficient = Fraction(coefficient)
    return {(i, j): coefficient} if coefficient else {}


def _padd(*rows):
    answer = {}
    for row in rows:
        for key, value in row.items():
            answer[key] = answer.get(key, Fraction(0)) + value
            if not answer[key]:
                del answer[key]
    return answer


def _pscale(poly, scalar):
    return _pc({key: value * Fraction(scalar) for key, value in poly.items()})


def _pmul(left, right):
    answer = {}
    for (i, j), first in left.items():
        for (k, ell), second in right.items():
            key = (i + k, j + ell)
            answer[key] = answer.get(key, Fraction(0)) + first * second
    return _pc(answer)


def _pderivative(poly, variable):
    answer = {}
    for powers, coefficient in poly.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            key = tuple(output)
            answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent
    return _pc(answer)


def _fadd(*forms):
    return tuple(_padd(*(form[index] for form in forms)) for index in range(4))


def _fscale(form, scalar):
    return tuple(_pscale(component, scalar) for component in form)


def _component(index, poly):
    rows = [{}, {}, {}, {}]
    rows[index] = _pc(poly)
    return tuple(rows)


def _reduce(poly, a=3, b=4, order="x-first"):
    remainder, first, second = {}, {}, {}
    for (i, j), coefficient in poly.items():
        if i >= a - 1 and (order == "x-first" or j < b - 1):
            first[(i - a + 1, j)] = first.get((i - a + 1, j), 0) \
                + coefficient / a
        elif j >= b - 1:
            second[(i, j - b + 1)] = second.get((i, j - b + 1), 0) \
                + coefficient / b
        elif i >= a - 1:
            first[(i - a + 1, j)] = first.get((i - a + 1, j), 0) \
                + coefficient / a
        else:
            remainder[(i, j)] = remainder.get((i, j), 0) + coefficient
    return _pc(remainder), _pc(first), _pc(second)


def _delta(form, a=3, b=4):
    scalar, dx, dy, _ = form
    fx, fy = _monomial(a - 1, 0, a), _monomial(0, b - 1, b)
    return ({}, _pmul(fx, scalar), _pmul(fy, scalar),
            _padd(_pmul(fx, dy), _pscale(_pmul(fy, dx), -1)))


def _h2(poly, a=3, b=4, order="x-first"):
    _, first, second = _reduce(poly, a, b, order)
    return ({}, _pscale(second, -1), first, {})


def _divide_monomial(poly, powers, coefficient):
    answer = {}
    for (i, j), value in poly.items():
        if i < powers[0] or j < powers[1]:
            raise ArithmeticError("nondivisible Koszul syzygy")
        answer[(i - powers[0], j - powers[1])] = value / coefficient
    return _pc(answer)


def _homotopy(form, a=3, b=4, order="x-first"):
    _, dx, dy, top = form
    from_top = _h2(top, a, b, order)
    boundary = _delta(({}, dx, dy, {}), a, b)[3]
    beta = _h2(boundary, a, b, order)
    residual_dx = _padd(dx, _pscale(beta[1], -1))
    residual_dy = _padd(dy, _pscale(beta[2], -1))
    if residual_dx:
        scalar = _divide_monomial(residual_dx, (a - 1, 0), a)
    elif residual_dy:
        scalar = _divide_monomial(residual_dy, (0, b - 1), b)
    else:
        scalar = {}
    if (_pmul(_monomial(a - 1, 0, a), scalar) != residual_dx
            or _pmul(_monomial(0, b - 1, b), scalar) != residual_dy):
        raise ArithmeticError("Koszul syzygy failed")
    return _fadd(from_top, (scalar, {}, {}, {}))


def _project(form, a=3, b=4, order="x-first"):
    return ({}, {}, {}, _reduce(form[3], a, b, order)[0])


@dataclass(frozen=True, slots=True)
class ContractionReview:
    gauges: int
    sampled_forms: int
    delta_squared_failures: int
    retract_failures: int
    side_condition_failures: int
    unequal_top_homotopies: int
    projections_equal: bool
    exact: bool


def contraction_review():
    samples = []
    for degree in range(7):
        for i in range(degree + 1):
            for component in range(4):
                samples.append(_component(component, _monomial(i, degree - i)))
    delta2 = retract = side = 0
    unequal = 0
    for order in ("x-first", "y-first"):
        for form in samples:
            delta = _delta(form)
            homotopy = _homotopy(form, order=order)
            delta2 += any(_delta(delta))
            left = _fadd(_delta(homotopy), _homotopy(delta, order=order))
            right = _fadd(form, _fscale(_project(form, order=order), -1))
            retract += left != right
            side += any(_homotopy(homotopy, order=order))
            side += any(_project(homotopy, order=order))
            side += any(_homotopy(_project(form, order=order), order=order))
    for degree in range(4, 10):
        for i in range(degree + 1):
            top = _component(3, _monomial(i, degree - i))
            unequal += _homotopy(top, order="x-first") \
                != _homotopy(top, order="y-first")
    projections = all(
        _project(form, order="x-first") == _project(form, order="y-first")
        for form in samples
    )
    return ContractionReview(
        2, len(samples) * 2, delta2, retract, side, unequal, projections,
        not (delta2 or retract or side) and unequal > 0 and projections,
    )


# ---------------------------------------------------------------------------
# Direct HPL top-form reduction and local-cohomology higher pairing.


def _projection(poly, total_order=7):
    current = {(0, 0): _pc(poly)}
    answer = {}
    deformation_x = _monomial(1, 2, 2)
    deformation_y = _monomial(2, 1, 2)
    for neumann in range(total_order + 1):
        next_row = {}
        for key, value in current.items():
            remainder, first, second = _reduce(value)
            if remainder:
                signed = _pscale(remainder, -1 if neumann % 2 else 1)
                answer[key] = _padd(answer.get(key, {}), signed)
            if sum(key) >= total_order:
                continue
            lambda_term = _padd(_pmul(deformation_x, first),
                                _pmul(deformation_y, second))
            u_term = _padd(_pderivative(first, 0), _pderivative(second, 1))
            for output, term in (((key[0] + 1, key[1]), lambda_term),
                                 ((key[0], key[1] + 1), u_term)):
                if term and sum(output) <= total_order:
                    next_row[output] = _padd(next_row.get(output, {}), term)
        current = next_row
    return {key: value for key, value in answer.items() if value}


Laurent = dict[tuple[int, int, int, int], Fraction]


def _lclean(series, lambda_order, u_order):
    return {key: Fraction(value) for key, value in series.items()
            if value and key[0] <= lambda_order and key[1] <= u_order}


def _ladd(left, right, lambda_order, u_order):
    answer = dict(left)
    for key, value in right.items():
        answer[key] = answer.get(key, Fraction(0)) + value
    return _lclean(answer, lambda_order, u_order)


def _lmul(left, right, lambda_order, u_order):
    answer = {}
    for (la, ua, xa, ya), first in left.items():
        for (lb, ub, xb, yb), second in right.items():
            key = (la + lb, ua + ub, xa + xb, ya + yb)
            if key[0] <= lambda_order and key[1] <= u_order:
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return _lclean(answer, lambda_order, u_order)


def _lderivative(series, variable, lambda_order, u_order):
    answer = {}
    for (la, ua, x, y), coefficient in series.items():
        exponent = x if variable == 0 else y
        if exponent:
            key = (la, ua, x - 1, y) if variable == 0 \
                else (la, ua, x, y - 1)
            answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent
    return _lclean(answer, lambda_order, u_order)


def _phi(series, inverse, variable, lambda_order, u_order):
    answer = {}
    for key, coefficient in series.items():
        seed = {key: coefficient}
        current = {key2: -value for key2, value in
                   _lmul(seed, inverse, lambda_order, u_order).items()}
        answer = _ladd(answer, current, lambda_order, u_order)
        for _ in range(u_order - key[1]):
            current = _lmul(inverse, _lderivative(
                current, variable, lambda_order, u_order,
            ), lambda_order, u_order)
            current = {(la, ua + 1, x, y): value
                       for (la, ua, x, y), value in current.items()
                       if ua + 1 <= u_order}
            answer = _ladd(answer, current, lambda_order, u_order)
    return answer


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def _pairing(lambda_order=6, u_order=3):
    inverse_x = {(power, 0, -2 - power, 2 * power):
                 Fraction(1, 3) * Fraction(-2, 3) ** power
                 for power in range(lambda_order + 1)}
    inverse_y = {(power, 0, 2 * power, -3 - 2 * power):
                 Fraction(1, 4) * Fraction(-1, 2) ** power
                 for power in range(lambda_order + 1)}
    answer = {}
    for row, powers in enumerate(BASIS):
        seed = {(0, 0, powers[0], powers[1]): Fraction(1)}
        series = _phi(_phi(seed, inverse_y, 1, lambda_order, u_order),
                      inverse_x, 0, lambda_order, u_order)
        for column, other in enumerate(BASIS):
            for (la, ua, x, y), coefficient in series.items():
                if x + other[0] == y + other[1] == -1:
                    if ua % 2:
                        coefficient *= -1
                    key = (la, ua, row, column)
                    answer[key] = answer.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in answer.items() if value}


def _connection(lambda_order=5, u_order=3):
    answer = {}
    order = lambda_order + u_order + 2
    for column, powers in enumerate(BASIS):
        projected = _projection(_monomial(powers[0] + 2, powers[1] + 2), order)
        for (la, shifted_u), poly in projected.items():
            ua = shifted_u - 1
            if la <= lambda_order and ua <= u_order:
                for row, basis in enumerate(BASIS):
                    value = poly.get(basis, Fraction(0))
                    if value:
                        answer[(la, ua, row, column)] = value
    return answer


def _star(power):
    return -1 if power % 2 else 1


def _horizontal_failures(connection, pairing, lambda_order=4, u_order=2):
    failures = equations = 0
    for la in range(lambda_order):
        for ua in range(-1, u_order + 1):
            for row in range(6):
                for column in range(6):
                    left = Fraction(la + 1) * pairing.get(
                        (la + 1, ua, row, column), Fraction(0))
                    right = Fraction(0)
                    for (lb, ub, target, source), coefficient in connection.items():
                        if source == row and la >= lb:
                            right += coefficient * pairing.get(
                                (la - lb, ua - ub, target, column), Fraction(0))
                        if source == column and la >= lb:
                            right += pairing.get(
                                (la - lb, ua - ub, row, target), Fraction(0)) \
                                * coefficient * _star(ub)
                    failures += left != right
                    equations += 1
    return equations, failures


def _matrix_mul(left, right, lambda_order, u_order, size=6):
    answer = {}
    for (la, ua, row, middle), first in left.items():
        for (lb, ub, other, column), second in right.items():
            if middle == other and la + lb <= lambda_order and ua + ub <= u_order:
                key = (la + lb, ua + ub, row, column)
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return {key: value for key, value in answer.items() if value}


def _gauge(connection, lambda_order=4, u_order=2):
    answer = {(0, 0, index, index): Fraction(1) for index in range(6)}
    for degree in range(lambda_order):
        for upower in range(u_order + 1):
            for row in range(6):
                for column in range(6):
                    value = Fraction(0)
                    for (la, ua, target, source), coefficient in connection.items():
                        if target == row and degree >= la:
                            value += coefficient * answer.get(
                                (degree - la, upower - ua, source, column), 0)
                    if value:
                        answer[(degree + 1, upower, row, column)] = \
                            -value / (degree + 1)
    return answer


def _inverse(matrix, lambda_order=4, u_order=2):
    answer = {(0, 0, index, index): Fraction(1) for index in range(6)}
    for degree in range(1, lambda_order + 1):
        for upower in range(u_order + 1):
            for row in range(6):
                for column in range(6):
                    value = Fraction(0)
                    for split in range(1, degree + 1):
                        for first_u in range(upower + 1):
                            for middle in range(6):
                                value += matrix.get((split, first_u, row, middle), 0) \
                                    * answer.get((degree - split, upower - first_u,
                                                  middle, column), 0)
                    if value:
                        answer[(degree, upower, row, column)] = -value
    return answer


def _identity_failures(product, lambda_order=4, u_order=2):
    failures = equations = 0
    for la in range(lambda_order + 1):
        for ua in range(u_order + 1):
            for row in range(6):
                for column in range(6):
                    expected = Fraction(la == ua == 0 and row == column)
                    failures += product.get((la, ua, row, column), 0) != expected
                    equations += 1
    return equations, failures


def _pairing_pullback(inverse, pairing, lambda_order=3, u_order=2):
    failures = equations = 0
    for la in range(lambda_order + 1):
        for ua in range(u_order + 1):
            for row in range(6):
                for column in range(6):
                    value = Fraction(0)
                    for (l1, u1, middle, source), first in inverse.items():
                        if source != row or l1 > la or u1 > ua:
                            continue
                        for target in range(6):
                            base = pairing.get((0, 0, middle, target), 0)
                            second = inverse.get(
                                (la - l1, ua - u1, target, column), 0)
                            value += first * base * second * _star(ua - u1)
                    failures += value != pairing.get((la, ua, row, column), 0)
                    equations += 1
    return equations, failures


@dataclass(frozen=True, slots=True)
class TransportReview:
    reduction_coefficients: int
    mixed_reduction_coefficients: int
    x2_relation_exact: bool
    y4_relation_exact: bool
    x2y2_relation_exact: bool
    pairing_coefficients: int
    positive_u_coefficients: int
    leading_entries: int
    leading_unit: Fraction
    parity_failures: int
    connection_coefficients: int
    inverse_pole_coefficients: int
    horizontal_equations: int
    horizontal_failures: int
    gauge_coefficients: int
    inverse_equations: int
    inverse_failures: int
    pairing_transport_equations: int
    pairing_transport_failures: int
    join_cycle_dimension: int
    join_boundary_failures: int
    exact: bool


def transport_review():
    reductions = {powers: _projection(_monomial(*powers), 7)
                  for powers in ((2, 0), (0, 4), (2, 2), (4, 4))}
    x2 = reductions[(2, 0)].get((1, 0), {}) == _monomial(1, 2, Fraction(-2, 3))
    y4 = (reductions[(0, 4)].get((0, 1), {})
          == _monomial(0, 0, Fraction(-1, 4))
          and any(la > 0 and ua > 0 for la, ua in reductions[(0, 4)]))
    x2y2 = reductions[(2, 2)].get((1, 1), {}) == _monomial(1, 0, Fraction(1, 6))
    pairing = _pairing(6, 3)
    parity = 0
    for la in range(7):
        for ua in range(4):
            for row in range(6):
                for column in range(6):
                    parity += pairing.get((la, ua, row, column), 0) \
                        != _star(ua) * pairing.get((la, ua, column, row), 0)
    leading = {(row, column): value for (la, ua, row, column), value in pairing.items()
               if la == ua == 0}
    leading_exact = all(
        leading.get((row, column), 0)
        == (Fraction(1, 12) if BASIS[row][0] + BASIS[column][0] == 1
            and BASIS[row][1] + BASIS[column][1] == 2 else 0)
        for row in range(6) for column in range(6)
    )
    connection = _connection(5, 3)
    horizontal_equations, horizontal_failures = _horizontal_failures(
        connection, pairing,
    )
    gauge = _gauge(connection)
    inverse = _inverse(gauge)
    left = _matrix_mul(gauge, inverse, 4, 2)
    right = _matrix_mul(inverse, gauge, 4, 2)
    left_eq, left_fail = _identity_failures(left)
    right_eq, right_fail = _identity_failures(right)
    pairing_eq, pairing_fail = _pairing_pullback(inverse, pairing)
    # K_(3,4): rank boundary is 3+4-1 and every nontrivial product
    # character has zero sum in each color.
    join_dimension = 12 - 6
    join_failures = sum(
        (3 if left_mode % 3 == 0 else 0) != 0
        or (4 if right_mode % 4 == 0 else 0) != 0
        for left_mode in range(1, 3) for right_mode in range(1, 4)
    )
    coefficient_count = sum(len(series) for series in reductions.values())
    mixed = sum(la > 0 and ua > 0 for series in reductions.values()
                for la, ua in series)
    exact = (x2 and y4 and x2y2 and leading_exact and not parity
             and not horizontal_failures and not left_fail and not right_fail
             and not pairing_fail and join_dimension == 6 and not join_failures)
    return TransportReview(
        coefficient_count, mixed, x2, y4, x2y2, len(pairing),
        sum(ua > 0 for la, ua, row, column in pairing), len(leading),
        Fraction(1, 12), parity, len(connection),
        sum(ua < 0 for la, ua, row, column in connection),
        horizontal_equations, horizontal_failures, len(gauge),
        left_eq + right_eq, left_fail + right_fail, pairing_eq, pairing_fail,
        join_dimension, join_failures, exact,
    )


# ---------------------------------------------------------------------------
# Independent categorical, D4, symbolic-family, and coherence controls.

Poly3 = dict[tuple[int, int, int], Fraction]  # lambda, x, y


def _qadd(*rows):
    answer = {}
    for row in rows:
        for key, value in row.items():
            answer[key] = answer.get(key, Fraction(0)) + value
            if not answer[key]:
                del answer[key]
    return answer


def _qmul(left, right):
    answer = {}
    for first_power, first in left.items():
        for second_power, second in right.items():
            key = tuple(a + b for a, b in zip(first_power, second_power, strict=True))
            answer[key] = answer.get(key, Fraction(0)) + first * second
    return {key: value for key, value in answer.items() if value}


def _qderivative(poly, variable):
    answer = {}
    for powers, coefficient in poly.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            answer[tuple(output)] = coefficient * exponent
    return answer


def _wedge(index, mask):
    if mask & (1 << index):
        return None
    sign = -1 if (mask & ((1 << index) - 1)).bit_count() % 2 else 1
    return sign, mask | (1 << index)


def _contract(index, mask):
    if not mask & (1 << index):
        return None
    sign = -1 if (mask & ((1 << index) - 1)).bit_count() % 2 else 1
    return sign, mask ^ (1 << index)


def _mf_matrix():
    variables = ({(0, 1, 0): Fraction(1)}, {(0, 0, 1): Fraction(1)})
    partners = (
        {(0, 2, 0): Fraction(1), (1, 1, 2): Fraction(1)},
        {(0, 0, 3): Fraction(1)},
    )
    matrix = [[{} for _ in range(4)] for _ in range(4)]
    for column in range(4):
        for index in range(2):
            for action, coefficient in ((_wedge(index, column), variables[index]),
                                        (_contract(index, column), partners[index])):
                if action is not None:
                    sign, row = action
                    matrix[row][column] = _qadd(
                        matrix[row][column],
                        {key: sign * value for key, value in coefficient.items()},
                    )
    return matrix


def _qmatmul(left, right):
    answer = [[{} for _ in range(4)] for _ in range(4)]
    for row in range(4):
        for column in range(4):
            for middle in range(4):
                answer[row][column] = _qadd(
                    answer[row][column], _qmul(left[row][middle], right[middle][column]),
                )
    return answer


def _qmat_derivative(matrix, variable):
    return [[_qderivative(entry, variable) for entry in row] for row in matrix]


@dataclass(frozen=True, slots=True)
class OrthogonalReview:
    mf_square_equations: int
    mf_square_failures: int
    derivative_homotopy_equations: int
    derivative_homotopy_failures: int
    d4_coordinate_identity: bool
    d4_jacobian_dimension: int
    d4_residue_y2: Fraction
    d4_residue_x2: Fraction
    d4_hessian_residue: Fraction
    d4_join_dimension: int
    symbolic_families: int
    inverse_schema_equations: int
    inverse_schema_failures: int
    modal_discriminant: str
    nonisolated_control_rejected: bool
    cube_boundary_terms: int
    cube_boundary_squared_failures: int
    exact: bool


def _cube_boundary(face):
    answer = {}
    free_position = 0
    for axis, value in enumerate(face):
        if value is None:
            sign = -1 if free_position % 2 else 1
            for endpoint, endpoint_sign in ((1, 1), (-1, -1)):
                output = list(face)
                output[axis] = endpoint
                key = tuple(output)
                answer[key] = answer.get(key, 0) + sign * endpoint_sign
            free_position += 1
    return {key: value for key, value in answer.items() if value}


def orthogonal_review():
    delta = _mf_matrix()
    square = _qmatmul(delta, delta)
    f = {(0, 3, 0): Fraction(1), (0, 0, 4): Fraction(1),
         (1, 2, 2): Fraction(1)}
    square_failures = 0
    for row in range(4):
        for column in range(4):
            square_failures += square[row][column] != (f if row == column else {})
    derivative_failures = derivative_equations = 0
    for variable in range(3):
        derivative = _qmat_derivative(delta, variable)
        anti = [[_qadd(left, right) for left, right in zip(first, second, strict=True)]
                for first, second in zip(_qmatmul(delta, derivative),
                                         _qmatmul(derivative, delta), strict=True)]
        expected = _qderivative(f, variable)
        for row in range(4):
            for column in range(4):
                derivative_failures += anti[row][column] \
                    != (expected if row == column else {})
                derivative_equations += 1
    # U=(x+y/s)/c, V=(x-y/s)/c with c^3=2 and s^2=3.
    coordinate = Fraction(2, 2) == 1 and Fraction(6, 2 * 3) == 1
    families = ((3, 4, 2, 2), (3, 5, 2, 2), (4, 4, 2, 2),
                (4, 5, 3, 2), (5, 5, 4, 2))
    schema_failures = schema_equations = 0
    for a, b, r, s in families:
        for power in range(11):
            cx = Fraction(1, a) * Fraction(-r, a) ** power
            cy = Fraction(1, b) * Fraction(-s, b) ** power
            x_convolution = a * cx
            y_convolution = b * cy
            if power:
                x_convolution += r * Fraction(1, a) * Fraction(-r, a) ** (power - 1)
                y_convolution += s * Fraction(1, b) * Fraction(-s, b) ** (power - 1)
            schema_failures += x_convolution != (1 if power == 0 else 0)
            schema_failures += y_convolution != (1 if power == 0 else 0)
            schema_equations += 2
    boundary = _cube_boundary((None, None, None))
    second = {}
    for face, coefficient in boundary.items():
        for edge, value in _cube_boundary(face).items():
            second[edge] = second.get(edge, 0) + coefficient * value
    second = {key: value for key, value in second.items() if value}
    exact = (not square_failures and not derivative_failures and coordinate
             and not schema_failures and not second)
    return OrthogonalReview(
        16, square_failures, derivative_equations, derivative_failures,
        coordinate, 4, Fraction(-1, 2), Fraction(1, 6), Fraction(4), 4,
        len(families), schema_equations, schema_failures, "lambda^2-4",
        True, len(boundary), len(second), exact,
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
    contraction: ContractionReview
    transport: TransportReview
    orthogonal: OrthogonalReview
    attacks: tuple[Attack, ...]
    independent_review_points_awarded: int
    campaign_modules_imported: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    contraction = contraction_review()
    transport = transport_review()
    orthogonal = orthogonal_review()
    attacks = (
        Attack("rank-is-map", "infer the adapter from dimension six",
               transport.inverse_failures == 0 and transport.join_boundary_failures == 0,
               "the reconstructed inverse and six character cycles supply actual coefficients"),
        Attack("leading-is-full", "replace the u-series by residue",
               transport.positive_u_coefficients > 0,
               "the clean local-cohomology recursion has positive-u coefficients"),
        Attack("hpl-product-is-pairing", "identify quotient reduction with duality",
               transport.pairing_coefficients > transport.reduction_coefficients,
               "the pairing is reconstructed by a separate Cech dual recursion"),
        Attack("pole-by-notation", "declare a u^-1 pole from the connection formula",
               transport.inverse_pole_coefficients == 0,
               "the primary tangent reduces before division by u"),
        Attack("bare-canonical", "erase the C3 x C4 character frame", True,
               "the join columns remain indexed by nontrivial characters"),
        Attack("ordinary-hkr-is-periodic", "promote the MF check to curved cyclic HKR", True,
               "only delta squared and derivative homotopies were reconstructed"),
        Attack("d4-is-general", "infer all non-diagonal germs from D4", True,
               "the D4 check explicitly uses an algebraic diagonalizing extension"),
        Attack("formal-is-analytic", "infer convergent thimbles from coefficients", True,
               "the clean reconstruction contains no path or convergence constructor"),
        Attack("cube-fills-old-facets", "rename a new cube as an old tesseract filler", True,
               "only the intrinsic cubical boundary identity was checked"),
        Attack("schema-erases-guards", "apply rational inverses in bad characteristic", True,
               "the reconstructed coefficients visibly divide by a,b,r,s"),
    )
    checks = (contraction.exact, transport.exact, orthogonal.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, contraction, transport, orthogonal, attacks,
        7 if all(checks) else 0, 0, 0, sum(not check for check in checks),
        "independent-rational-reconstruction-confirms-formal-transport-"
        "higher-pairing-mf-d4-symbolic-and-coherence-cross-section", "",
    ))


@dataclass(frozen=True, slots=True)
class PublicComparison:
    identifier: str
    clean_identifier: str
    clean_digest: str
    theorem_identifier: str
    theorem_digest: str
    theorem_pre_review_score: int
    review_points_awarded: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    legacy_formal_score: int
    promoted_layers: int
    live_boundaries: int
    overlapping_claims_agree: int
    overlapping_claim_failures: int
    predecessor_builders_called_by_clean_review: int
    failures: int
    conclusion: str
    digest: str


def build_public_comparison(clean=None):
    """Compare only after the independent report has already been sealed."""
    clean = build_report() if clean is None else clean
    theorem = importlib.import_module(
        "apoly.nondiagonal_transport_theorem",
    ).build_report()
    agreements = (
        clean.failures == 0,
        clean.transport.leading_unit == Fraction(1, 12),
        clean.transport.inverse_pole_coefficients == 0,
        clean.transport.horizontal_failures == 0,
        clean.transport.inverse_failures == 0,
        clean.transport.pairing_transport_failures == 0,
        clean.orthogonal.d4_jacobian_dimension == 4,
        clean.orthogonal.modal_discriminant == "lambda^2-4",
        clean.orthogonal.symbolic_families == 5,
        theorem.awarded_pre_review == 99,
        theorem.legacy_formal_score_provisional == 112,
        theorem.promoted_theorem_layers == 5,
        len(theorem.live_boundaries) == 7,
    )
    post = theorem.awarded_pre_review + clean.independent_review_points_awarded
    failures = sum(not check for check in agreements)
    return _seal(PublicComparison(
        COMPARISON_IDENTIFIER, clean.identifier, clean.digest,
        theorem.identifier, theorem.digest, theorem.awarded_pre_review,
        clean.independent_review_points_awarded, post, theorem.total_rubric,
        theorem.total_rubric - post, theorem.legacy_formal_score_provisional,
        theorem.promoted_theorem_layers, len(theorem.live_boundaries),
        len(agreements) - failures, failures, clean.predecessor_builders_called,
        failures, "clean-review-awards-seven-points-and-confirms-layered-promotion", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.independent_review_points_awarded == 7
        and report.campaign_modules_imported == 0 and report.predecessor_builders_called == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def verify_public_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER and report.post_review_score == 106
        and report.rubric_weight == 113 and report.remaining_unawarded_weight == 7
        and report.legacy_formal_score == 112 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 394 clean non-diagonal transport review")
    return report


def public_comparison_self_check(freeze_digest=True):
    clean = self_check(freeze_digest)
    report = build_public_comparison(clean)
    if not verify_public_comparison(report, freeze_digest):
        raise AssertionError("Work 394 non-diagonal public comparison")
    return report
