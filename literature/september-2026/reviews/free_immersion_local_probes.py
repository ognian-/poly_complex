"""Exact bounded samples of the pinned 2609.24777v1 matrix recipe.

This is not a symbolic determinant identity, proof of the global immersion,
classification of representations, or an atlas constructor.  All matrices
are transcribed from free.tex lines 475--505; second jets are multiplied here.
"""
from fractions import Fraction as Q
import json


def matrix(rows):
    return [[Q(x) for x in row] for row in rows]


def block(left, right):
    n, m = len(left), len(right)
    return [row + [Q(0)] * m for row in left] + [[Q(0)] * n + row for row in right]


def times(a, b):
    return [[sum((x * y for x, y in zip(row, col)), Q(0))
             for col in zip(*b)] for row in a]


def act(a, v):
    return [sum((x * y for x, y in zip(row, v)), Q(0)) for row in a]


def determinant(a):
    a = [row[:] for row in a]
    value = Q(1)
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j]), None)
        if k is None:
            return Q(0)
        if k != j:
            a[j], a[k] = a[k], a[j]
            value = -value
        pivot = a[j][j]
        value *= pivot
        for k in range(j + 1, len(a)):
            ratio = a[k][j] / pivot
            for h in range(j + 1, len(a)):
                a[k][h] -= ratio * a[j][h]
    return value


def generators():
    h = Q(1, 2)
    l2 = [matrix(rows) for rows in [
        [[0, 1, 0, 0, 0], [-3, 0, 0, 0, -h], [0, 0, 0, h, 0],
         [0, 0, -2, 0, 0], [0, 2, 0, 0, 0]],
        [[0, 0, 1, 0, 0], [0, 0, 0, h, 0], [-3, 0, 0, 0, h],
         [0, -2, 0, 0, 0], [0, 0, -2, 0, 0]],
        [[0, 0, 0, 0, 0], [0, 0, -1, 0, 0], [0, 1, 0, 0, 0],
         [0, 0, 0, 0, -2], [0, 0, 0, 2, 0]],
    ]]
    l3 = [matrix(rows) for rows in [
        [[0, 3*h, 0, 0, 0, 0, 0], [-4, 0, 0, 0, -1, 0, 0],
         [0, 0, 0, 1, 0, 0, 0], [0, 0, -5*h, 0, 0, 0, -h],
         [0, 5*h, 0, 0, 0, h, 0], [0, 0, 0, 0, -3, 0, 0],
         [0, 0, 0, 3, 0, 0, 0]],
        [[0, 0, 3*h, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0],
         [-4, 0, 0, 0, 1, 0, 0], [0, -5*h, 0, 0, 0, h, 0],
         [0, 0, -5*h, 0, 0, 0, h], [0, 0, 0, -3, 0, 0, 0],
         [0, 0, 0, 0, -3, 0, 0]],
        [[0, 0, 0, 0, 0, 0, 0], [0, 0, -1, 0, 0, 0, 0],
         [0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, -2, 0, 0],
         [0, 0, 0, 2, 0, 0, 0], [0, 0, 0, 0, 0, 0, -3],
         [0, 0, 0, 0, 0, 3, 0]],
    ]]
    return [block(block(a, b), matrix([[0, 0], [0, 0]])) for a, b in zip(l2, l3)]


def jet(xs, c, s, parameters, equal_weight=False):
    a, b, alpha, beta, gamma = map(Q, parameters)
    v2 = [a, 0, 0, alpha*c, alpha*s]
    d2 = [0, 0, 0, -alpha*s, alpha*c]
    dd2 = [0, 0, 0, -alpha*c, -alpha*s]
    # Hostile variant puts both rotating blocks in weight one.
    if equal_weight:
        v2 = [a, alpha*c, alpha*s, 0, 0]
        d2 = [0, -alpha*s, alpha*c, 0, 0]
        dd2 = [0, -alpha*c, -alpha*s, 0, 0]
    v = list(map(Q, v2 + [b, beta*c, beta*s, 0, 0, 0, 0, gamma*c, gamma*s]))
    dv = list(map(Q, d2 + [0, -beta*s, beta*c, 0, 0, 0, 0, -gamma*s, gamma*c]))
    ddv = list(map(Q, dd2 + [0, -beta*c, -beta*s, 0, 0, 0, 0, -gamma*c, -gamma*s]))
    cols = [dv, ddv] + [act(x, v) for x in xs] + [act(x, dv) for x in xs]
    cols += [act(times(xs[i], xs[j]), v) for i in range(3) for j in range(i, 3)]
    return matrix(list(map(list, zip(*cols))))


def run():
    xs = generators()
    brackets = []
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        ab, ba = times(xs[i], xs[j]), times(xs[j], xs[i])
        brackets.append(all(ab[r][t] - ba[r][t] == xs[k][r][t]
                            for r in range(14) for t in range(14)))
    cases = []
    points = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(3, 5), Q(4, 5)),
              (Q(-5, 13), Q(12, 13)), (Q(2), Q(3))]
    for parameters in [(1, 1, 1, 1, 1), (2, -3, 4, -2, 5), (0, 1, 1, 1, 1)]:
        a, b, alpha, beta, gamma = map(Q, parameters)
        for c, s in points:
            actual = determinant(jet(xs, c, s, parameters))
            expected = -Q(50625, 2)*a*b*alpha**4*beta**6*gamma**2*(c*c+s*s)**6
            cases.append({'parameters': list(parameters), 'c': str(c), 's': str(s),
                          'determinant': str(actual), 'printed_formula': str(expected),
                          'equal': actual == expected, 'circle_point': c*c+s*s == 1})
    collisions = [{'c': str(c), 's': str(s),
                   'determinant': str(determinant(jet(xs, c, s, (1, 1, 1, 1, 1), True)))}
                  for c, s in points[:4]]
    return {'schema': 'SeptemberBoundedLocalProbe-v1', 'paper_id': '2609.24777v1',
            'matrix_source': 'free.tex:475-505', 'bracket_checks': brackets,
            'determinant_samples': cases, 'same_weight_hostile_samples': collisions,
            'all_guarded_samples_match': all(r['equal'] for r in cases),
            'all_same_weight_samples_singular': all(r['determinant'] == '0' for r in collisions),
            'bounds': '15 rational determinant samples and 4 weight-collision controls; no symbolic identity or global proof',
            'automatic_promotions': 0, 'composable': False, 'source_theorem_verified': False}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
