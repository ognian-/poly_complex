"""Independent small arithmetic sentinels, not replay of old cell derivations."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).absolute().parent
ROOT = HERE.parents[3]


def bareiss(values):
    a = [list(row) for row in values]
    n, denominator, sign = len(a), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                assert numerator % denominator == 0
                a[i][j] = numerator // denominator
            a[i][k] = 0
        denominator = pivot_value
    return sign * a[-1][-1]


def one_dimensional(m):
    a = [[sum((m * v + k) % 3 == w for k in range(m))
          for v in range(3)] for w in range(3)]
    assert all(sum(row) == m for row in a)
    assert all(sum(a[w][v] for w in range(3)) == m for v in range(3))
    expected = m if m % 3 == 1 else -m if m % 3 == 2 else 0
    assert bareiss(a) == expected
    return a


def power():
    one_rows = [{'m': m, 'A': one_dimensional(m),
                 'determinant': bareiss(one_dimensional(m))} for m in range(1, 31)]
    labels = list(product(range(3), repeat=4))
    retained = [i for i in range(81) if i != 79]
    rows = []
    for m in (2, 3, 5):
        a = one_dimensional(m)
        matrix = [[1 for _ in range(81)] for _ in range(81)]
        for w, wl in enumerate(labels):
            for v, vl in enumerate(labels):
                for j in range(4):
                    matrix[w][v] *= a[wl[j]][vl[j]]
        quotient = [[matrix[w][v] - matrix[79][v] for v in retained]
                    for w in retained]
        determinant = bareiss(quotient)
        expected = 0 if m % 3 == 0 else m ** 104
        assert determinant == expected
        if m % 3 == 0:
            assert all(value == 0 for row in quotient for value in row)
        if m == 2:
            assert quotient[retained.index(1)][retained.index(0)] == 1
        rows.append({'m': m, 'quotient_det': str(determinant),
                     'expected': str(expected),
                     'C_1_0': quotient[retained.index(1)][retained.index(0)]})
    return {'one_dimensional': one_rows, 'quotient': rows}


def Witt():
    rows = []
    checked_transition_elements = 0
    for p, a, n in product((2, 3), range(1, 5), range(1, 5)):
        modulus = p ** n
        kernel = [x for x in range(modulus) if (p ** a * x) % modulus == 0]
        assert kernel == list(range(0, modulus, p ** max(n - a, 0)))
        if n >= a:
            for b in range(p ** a):
                source = p ** (n + 1 - a) * b % (p ** (n + 1))
                reduced = source % modulus
                target_coordinates = reduced // (p ** (n - a))
                assert target_coordinates == (p * b) % (p ** a)
                checked_transition_elements += 1
        high_modulus = p ** (n + a)
        high_kernel = list(range(0, high_modulus, p ** n))
        assert all(x % modulus == 0 for x in high_kernel)
        quotient_next = p ** min(a, n + 1)
        quotient_current = p ** min(a, n)
        assert set(x % quotient_current for x in range(quotient_next)) == set(range(quotient_current))
        rows.append({'p': p, 'a': a, 'n': n,
                     'kernel_length': min(a, n),
                     'actual_reduction_is_p_in_stable_coordinates': n >= a,
                     'n_plus_a_kernel_reduction_zero': True,
                     'quotient_reduction_surjective': True})
    return {'families': len(rows), 'transition_elements': checked_transition_elements,
            'rows': rows, 'arithmetic_only': 'W(Fp), not a geometric cardinality'}


if __name__ == '__main__':
    inputs = ['independent-power-Witt-goals-v1.json', 'reconstruct_power_Witt_v1.py']
    result = {'schema': 'Theory368IndependentPowerWittArithmetic-v1',
              'status': 'PASS', 'automatic_promotions': 0,
              'power': power(), 'Witt': Witt(),
              'pins': [{'path': str((HERE / name).relative_to(ROOT)),
                        'sha256': sha256((HERE / name).read_bytes()).hexdigest()}
                       for name in inputs]}
    (HERE / 'independent-power-Witt-arithmetic-v1.json').write_text(
        json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': result['status'],
                      'power_cases': len(result['power']['one_dimensional']),
                      'quotient_cases': len(result['power']['quotient']),
                      'Witt_families': result['Witt']['families']}))
