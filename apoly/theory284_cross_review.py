"""Independent bounded reconstruction of framed moments and service guards.

Does not import the author's spectral multiplication, pruning, or formula.
Mellin checks are exact rational recurrence checks, not analytic proofs.
"""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

from theory284_native import receiver
from theory258_constructors import GuardError

ROOT = Path(__file__).resolve().parents[1]


def reduced(left, right):
    stack = list(left)
    for letter in right:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def product(left, right):
    result = defaultdict(int)
    for x, a in left.items():
        for y, b in right.items():
            result[reduced(x, y)] += a*b
    return {word: value for word, value in result.items() if value}


def add(left, right):
    result = defaultdict(int, left)
    for word, value in right.items():
        result[word] += value
    return {word: value for word, value in result.items() if value}


def matrix_product(left, right):
    return [[add(product(left[i][0], right[0][j]),
                 product(left[i][1], right[1][j])) for j in range(2)] for i in range(2)]


def matrix(m, coupling, phase):
    lap = {(): 4, (1,): -1, (-1,): -1, (2,): -1, (-2,): -1}
    square = product(lap, lap)
    return [[square, product(lap, {(1,)*m: coupling*phase})],
            [product({(-1,)*m: coupling*phase}, lap), add(square, {(): coupling**2})]]


def run():
    rows = []
    # Two genuinely unpruned matrix expansions for each m; c=3 is outside
    # the author's c=1,2 finite arithmetic panel but inside the stated service.
    for m in range(6):
        plus = matrix(m, 3, 1)
        minus = matrix(m, 3, -1)
        pp = [[{(): 1}, {}], [{}, {(): 1}]]
        pm = [[{(): 1}, {}], [{}, {(): 1}]]
        first = None
        for n in range(4):
            observed = pp[0][1].get((), 0)
            negative = pm[0][1].get((), 0)
            assert observed == -negative
            assert pp[0][0].get((), 0) == pm[0][0].get((), 0)
            assert pp[1][1].get((), 0) == pm[1][1].get((), 0)
            if observed and first is None:
                first = (n, observed)
            rows.append({"m": m, "c": 3, "n": n, "positive": observed,
                         "negative": negative, "diagonal_agreement": True})
            if n < 3:
                pp, pm = matrix_product(pp, plus), matrix_product(pm, minus)
        certificate = receiver({"m": m, "c": 3, "phase": 1, "coefficient": "Z"})
        assert first == (certificate["first_order"], certificate["first_response"])

    payload = {"m": 7, "c": 2, "phase": -1, "coefficient": "Z"}
    assert receiver(payload)["first_response"] == 8
    hostile_changes = [{"m": True}, {"m": 2.0}, {"m": "2"}, {"m": -1}, {"m": 65},
                       {"c": True}, {"c": 0}, {"c": 5}, {"c": Q(1, 1)},
                       {"phase": True}, {"phase": 1.0}, {"phase": 0},
                       {"coefficient": "Q"}, {"unexpected": None}]
    for change in hostile_changes:
        try:
            receiver({**payload, **change})
        except GuardError:
            pass
        else:
            raise AssertionError(("service accepted hostile", change))
    for invalid in [None, [], {}, {"m": 1, "c": 1, "phase": 1}]:
        try:
            receiver(invalid)
        except GuardError:
            pass
        else:
            raise AssertionError(("service accepted malformed", invalid))

    recurrence_checks = 0
    for a, b in [(Q(1, 5), Q(1, 7)), (Q(1, 8), Q(1, 8)), (Q(1, 6), Q(1, 9))]:
        for n in range(1, 13):
            ratio = (n-1+a)*(n-1+b)/n**2
            increment = Q(2, n)-1/(n-1+a)-1/(n-1+b)
            assert n*n*ratio*increment-2*n*ratio+(2*n-2+a+b) == 0
            recurrence_checks += 1
        z = Q(2, 7)
        logarithmic_W_derivative = -1/z+(a+b)/(1-z)
        negative_ODE_coefficient = -(1-(a+b+1)*z)/(z*(1-z))
        assert logarithmic_W_derivative == negative_ODE_coefficient
    # For a=b=1/8 the exponent at 1 is 3/4 and eta=-i, not 1.
    # The lower-left commutator is kappa*(1-eta), nonzero independently
    # of the connection coefficient; retaining only commuting phases fails.
    assert 1-Q(1, 8)-Q(1, 8) == Q(3, 4)
    return {"schema": "Theory284IndependentMellinSpectralServiceReview-v1",
            "automatic_promotions": 0, "status": "passed bounded reconstruction",
            "spectral_unpruned_rows": rows, "service_hostile_rejections": 18,
            "mellin_exact_recurrence_checks": recurrence_checks,
            "mellin_Wronskian_coefficient_checks": 3,
            "authority": "Finite arithmetic plus separate written independent review; not analytic proof",
            "pins": [{"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}
                     for path in [ROOT/name for name in ["theory284-mellin.md", "theory284-spectral.md",
                                  "theory284-native.md", "apoly/theory284_native.py",
                                  "apoly/theory284_cross_review.py"]]]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
