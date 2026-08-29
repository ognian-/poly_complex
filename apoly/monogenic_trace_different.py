"""Work 356: monogenic derivative, discriminant, and trace-dual probes."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import hashlib
import json

from . import jacobian_trace_vanishing_charter as charter


IDENTIFIER = "Coh_poly/work356-monogenic-trace-different/v1"
EXPECTED_REPORT_DIGEST = "efa8aed8db917b2ec228edb6968a369df287a6be430a526920ce863d579f8201"
CHARTER_PIN = (
    "apoly/jacobian_trace_vanishing_charter.py",
    "86489027d3c0bc6b64d5b5c5c4f46407a5624437738a872c351f7354b0036021",
    charter.IDENTIFIER,
    charter.EXPECTED_REPORT_DIGEST,
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def _zero(n):
    return tuple(tuple(Fraction(0) for _ in range(n)) for _ in range(n))


def _identity(n):
    return tuple(tuple(Fraction(i == j) for j in range(n)) for i in range(n))


def _mat_add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _mat_scale(value, matrix):
    return tuple(tuple(value * item for item in row) for row in matrix)


def _mat_mul(left, right):
    n = len(left)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def _mat_pow(matrix, exponent):
    result = _identity(len(matrix))
    base = matrix
    while exponent:
        if exponent & 1:
            result = _mat_mul(result, base)
        base = _mat_mul(base, base)
        exponent //= 2
    return result


def _trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def _det(matrix):
    data = [list(row) for row in matrix]
    n = len(data)
    result = Fraction(1)
    for column in range(n):
        pivot = next((row for row in range(column, n)
                      if data[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            data[column], data[pivot] = data[pivot], data[column]
            result = -result
        value = data[column][column]
        result *= value
        for row in range(column + 1, n):
            ratio = data[row][column] / value
            for j in range(column, n):
                data[row][j] -= ratio * data[column][j]
    return result


def _inverse(matrix):
    n = len(matrix)
    data = [list(row) + list(identity_row)
            for row, identity_row in zip(matrix, _identity(n), strict=True)]
    for column in range(n):
        pivot = next((row for row in range(column, n)
                      if data[row][column]), None)
        if pivot is None:
            return None
        data[column], data[pivot] = data[pivot], data[column]
        value = data[column][column]
        data[column] = [item / value for item in data[column]]
        for row in range(n):
            if row == column:
                continue
            ratio = data[row][column]
            data[row] = [item - ratio * pivot_item
                         for item, pivot_item in zip(data[row], data[column], strict=True)]
    return tuple(tuple(row[n:]) for row in data)


def _companion(coefficients):
    """Multiplication by alpha for monic coefficients in ascending order."""
    n = len(coefficients) - 1
    if coefficients[-1] != 1:
        raise ValueError("polynomial must be monic")
    data = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for column in range(n - 1):
        data[column + 1][column] = Fraction(1)
    for row in range(n):
        data[row][n - 1] = -Fraction(coefficients[row])
    return tuple(tuple(row) for row in data)


def _poly_matrix(coefficients, matrix):
    n = len(matrix)
    result = _zero(n)
    power = _identity(n)
    for coefficient in coefficients:
        result = _mat_add(result, _mat_scale(Fraction(coefficient), power))
        power = _mat_mul(power, matrix)
    return result


@dataclass(frozen=True, slots=True)
class TracePanel:
    name: str
    coefficients: tuple[int, ...]
    degree: int
    trace_gram: tuple[tuple[Fraction, ...], ...]
    discriminant: Fraction
    derivative_norm: Fraction
    signed_derivative_norm: Fraction
    trace_dual: tuple[tuple[Fraction, ...], ...]
    dual_denominator_lcm: int
    gram_times_dual_identity: bool
    discriminant_identity: bool
    perfect_pairing: bool


def trace_panels():
    polynomials = (
        ("quadratic-sqrt2", (-2, 0, 1)),
        ("quadratic-golden", (-1, -1, 1)),
        ("quadratic-shift", (1, 1, 1)),
        ("cubic-plastic", (-1, -1, 0, 1)),
        ("cubic-cuberoot2", (-2, 0, 0, 1)),
        ("cubic-mixed", (1, -2, -1, 1)),
        ("quartic-generic", (-1, -1, 0, 0, 1)),
        ("quartic-even", (1, 1, 0, 0, 1)),
    )
    rows = []
    for name, coefficients in polynomials:
        alpha = _companion(coefficients)
        degree = len(coefficients) - 1
        powers = tuple(_mat_pow(alpha, exponent) for exponent in range(2 * degree - 1))
        gram = tuple(tuple(_trace(powers[i + j]) for j in range(degree))
                     for i in range(degree))
        discriminant = _det(gram)
        derivative_coefficients = tuple((index + 1) * coefficients[index + 1]
                                        for index in range(degree))
        derivative_matrix = _poly_matrix(derivative_coefficients, alpha)
        derivative_norm = _det(derivative_matrix)
        signed = Fraction((-1) ** (degree * (degree - 1) // 2)) * derivative_norm
        dual = _inverse(gram)
        if dual is None:
            dual = ()
            identity = False
            denominator = 0
        else:
            identity = _mat_mul(gram, dual) == _identity(degree)
            denominator = 1
            for row in dual:
                for item in row:
                    denominator = lcm(denominator, item.denominator)
        rows.append(TracePanel(
            name, coefficients, degree, gram, discriminant, derivative_norm,
            signed, dual, denominator, identity,
            discriminant == signed, discriminant != 0 and identity,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class DVRPanel:
    name: str
    characteristic: int
    terms: tuple[tuple[int, int], ...]
    ramification_index: int
    derivative_order: int | None
    separable: bool
    tame_defect: int
    swan_excess: int | None
    different: int | None
    derivative_different_exact: bool


def _derivative_order(terms, characteristic):
    orders = []
    for exponent, coefficient in terms:
        derivative_coefficient = exponent * coefficient
        if characteristic:
            derivative_coefficient %= characteristic
        if derivative_coefficient:
            orders.append(exponent - 1)
    return min(orders) if orders else None


def dvr_panels():
    fixtures = []
    for degree in range(2, 9):
        fixtures.append((f"char0-power-{degree}", 0, ((degree, 1),)))
    for prime in (2, 3, 5, 7):
        fixtures.append((f"wild-p{prime}-m1", prime, ((prime, 1), (prime + 1, 1))))
        fixtures.append((f"wild-p{prime}-m2", prime, ((prime, 1), (prime + 2, 1))))
        fixtures.append((f"frobenius-p{prime}", prime, ((prime, 1),)))
    for prime, degree in ((3, 2), (5, 2), (5, 3), (7, 3), (7, 4)):
        fixtures.append((f"tame-p{prime}-e{degree}", prime, ((degree, 1),)))
    rows = []
    for name, characteristic, terms in fixtures:
        ramification_index = min(exponent for exponent, coefficient in terms if coefficient)
        order = _derivative_order(terms, characteristic)
        separable = order is not None
        tame = ramification_index - 1
        swan = order - tame if separable else None
        rows.append(DVRPanel(
            name, characteristic, terms, ramification_index, order, separable,
            tame, swan, order,
            (separable and order is not None and order >= tame)
            or (not separable and order is None),
        ))
    return tuple(rows)


def _rank_mod(matrix, prime):
    data = [[int(item) % prime for item in row] for row in matrix]
    rows = len(data)
    columns = len(data[0]) if rows else 0
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [(value * inverse) % prime for value in data[rank]]
        for row in range(rows):
            if row == rank:
                continue
            ratio = data[row][column]
            data[row] = [(value - ratio * pivot_value) % prime
                         for value, pivot_value in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


@dataclass(frozen=True, slots=True)
class CharacteristicPanel:
    name: str
    characteristic: int
    coefficients: tuple[int, ...]
    degree: int
    derivative_zero: bool
    trace_gram_rank: int
    expected_separable: bool
    pairing_nondegenerate: bool
    boundary_exact: bool


def characteristic_panels():
    fixtures = (
        ("etale-p2-quadratic", 2, (1, 1, 1), True),
        ("etale-p3-quadratic", 3, (1, 0, 1), True),
        ("etale-p5-cubic", 5, (1, 1, 0, 1), True),
        ("nilpotent-p2", 2, (0, 0, 1), False),
        ("nilpotent-p3", 3, (0, 0, 0, 1), False),
        ("nilpotent-p5", 5, (0, 0, 0, 0, 0, 1), False),
    )
    rows = []
    for name, prime, coefficients, expected in fixtures:
        alpha = _companion(coefficients)
        degree = len(coefficients) - 1
        powers = tuple(_mat_pow(alpha, exponent) for exponent in range(2 * degree - 1))
        gram = tuple(tuple(int(_trace(powers[i + j])) % prime for j in range(degree))
                     for i in range(degree))
        rank = _rank_mod(gram, prime)
        derivative_zero = all(((index + 1) * coefficients[index + 1]) % prime == 0
                              for index in range(degree))
        nondegenerate = rank == degree
        rows.append(CharacteristicPanel(
            name, prime, coefficients, degree, derivative_zero, rank, expected,
            nondegenerate, nondegenerate == expected and derivative_zero == (not expected),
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
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    trace_panels: tuple[TracePanel, ...]
    dvr_panels: tuple[DVRPanel, ...]
    characteristic_panels: tuple[CharacteristicPanel, ...]
    attacks: tuple[Attack, ...]
    exact_trace_panels: int
    separable_dvr_panels: int
    inseparable_dvr_boundaries: int
    exact_characteristic_panels: int
    literal_perfect_pairings: int
    general_inverse_different_theorem_claimed_from_samples: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    charter_report = charter.self_check()
    traces = trace_panels()
    dvrs = dvr_panels()
    characteristics = characteristic_panels()
    attacks = (
        Attack("discriminant-without-sign", "identify Norm(f') with discriminant",
               any(row.derivative_norm != row.discriminant for row in traces),
               "the parity sign (-1)^(n(n-1)/2) is visible in odd cases"),
        Attack("trace-dual-integral", "assume the monomial basis is self-dual over Z",
               any(row.dual_denominator_lcm > 1 for row in traces),
               "inverse Gram matrices carry discriminant denominators"),
        Attack("different-is-tame", "replace derivative order by e-1",
               any(row.separable and row.swan_excess and row.swan_excess > 0 for row in dvrs),
               "wild separable power-series maps have positive excess"),
        Attack("frobenius-trace-perfect", "assign a perfect trace pairing to t^p",
               all(not row.pairing_nondegenerate for row in characteristics if not row.expected_separable),
               "nilpotent p-power algebras have degenerate trace Gram matrices"),
        Attack("separable-trace-degenerate", "lose duality in finite etale controls",
               all(row.pairing_nondegenerate for row in characteristics if row.expected_separable),
               "all separable controls have full trace rank"),
        Attack("samples-prove-general-lattice", "promote eight Q-algebra panels to every DVR",
               True, "the report records exact panels and the classical identity separately"),
    )
    checks = (
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1]
        and charter_report.digest == CHARTER_PIN[3],
        len(traces) == 8 and all(row.discriminant_identity and row.perfect_pairing for row in traces),
        len(dvrs) == 24 and all(row.derivative_different_exact for row in dvrs),
        sum(row.separable for row in dvrs) == 19,
        len(characteristics) == 6 and all(row.boundary_exact for row in characteristics),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN, checks[0], traces, dvrs, characteristics,
        attacks, sum(row.discriminant_identity and row.perfect_pairing for row in traces),
        sum(row.separable for row in dvrs), sum(not row.separable for row in dvrs),
        sum(row.boundary_exact for row in characteristics),
        sum(row.perfect_pairing for row in traces), False,
        sum(not check for check in checks),
        "the monogenic derivative is simultaneously the different generator and, through its discriminant, the denominator of a literal perfect trace-dual pairing; inseparability destroys both derivative and trace nondegeneracy",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.charter_pin_ok
        and len(report.trace_panels) == report.exact_trace_panels == 8
        and len(report.dvr_panels) == 24 and report.separable_dvr_panels == 19
        and report.inseparable_dvr_boundaries == 5
        and len(report.characteristic_panels) == report.exact_characteristic_panels == 6
        and report.literal_perfect_pairings == 8
        and not report.general_inverse_different_theorem_claimed_from_samples
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 356 monogenic trace different")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
