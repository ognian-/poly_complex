"""Finite horizontal-divisor specialization, with collision torsion retained.

The receiver is a local polynomial ring, not A_inf or a perfectoid tower.
"""
from copy import deepcopy
from hashlib import sha256
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sympy as sp

SCHEMA = 'Theory347FiniteSpecializationInput-v1'
INPUT_SORT = SCHEMA
OUTPUT_SORT = 'NativeFiniteThickenedDivisorSpecialization'
MODES = ('point', 'intersection')
ROOT = Path(__file__).resolve().parent.parent
SOURCE = '../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex'
SOURCE_SHA = '726c30d468f18e7794f3f4a96212be50f4316289240d857a1884acf109b43bbd'
x, y = sp.symbols('x y')


def fixture(mode='intersection'):
    if mode not in MODES:
        raise ValueError('finite specialization mode')
    return {'schema': SCHEMA, 'mode': mode, 'p': 3, 'r': 2,
            'a': 1, 'b': 2, 'coefficient': 'Z_(p)[x,y]_(p,x,y)',
            'specialization': 'x=y=0; xi1=p-x; xi2=p-y',
            'automatic_promotions': 0}


def checked(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError('exact supplied finite specialization packet')
    if packet['mode'] not in MODES:
        raise ValueError('mode')
    fixed = fixture(packet['mode'])
    for k in ('schema', 'coefficient', 'specialization', 'automatic_promotions'):
        if type(packet[k]) is not type(fixed[k]) or packet[k] != fixed[k]:
            raise ValueError('changed coefficient, branch or authority guard')
    if type(packet['p']) is not int or packet['p'] not in (2, 3, 5, 7):
        raise ValueError('bounded literal prime2,3,5,7')
    if any(type(packet[k]) is not int or not 1 <= packet[k] <= 6 for k in ('r', 'a', 'b')):
        raise ValueError('literal exponents1..6')
    return deepcopy(packet)


def minors(matrix, rank):
    return [sp.expand(matrix.extract(rows, cols).det())
            for rows in combinations(range(matrix.rows), rank)
            for cols in combinations(range(matrix.cols), rank)]


def horizontal_order(f, divisor):
    if f == 0:
        return None
    value = sp.Poly(f, x, y, domain=sp.QQ)
    prime = sp.Poly(divisor, x, y, domain=sp.QQ)
    order = 0
    while True:
        quotient, remainder = sp.div(value, prime)
        if not remainder.is_zero:
            return order
        value = quotient
        order += 1


def vertical_order(value, p):
    value = abs(int(value))
    if not value:
        return None
    order = 0
    while value % p == 0:
        value //= p
        order += 1
    return order


def finite_min(values):
    return min(v for v in values if v is not None)


def analyze(packet):
    data = checked(packet)
    p, r, a, b = (data[k] for k in ('p', 'r', 'a', 'b'))
    xi1, xi2 = p-x, p-y
    q = xi1*xi2
    if data['mode'] == 'point':
        d0, d1 = sp.Matrix([[q**r]]), sp.zeros(0, 1)
        ranks = (1, 0)
    else:
        u, v = xi1**a, xi2**b
        d0 = sp.Matrix([[q**r, 0], [0, -v], [0, u]])
        d1 = sp.Matrix([[0, u, v]])
        ranks = (2, 1)
    assert (d1*d0).applyfunc(sp.expand) == sp.zeros(d1.rows, d0.cols)
    spec0, spec1 = d0.subs({x: 0, y: 0}), d1.subs({x: 0, y: 0})
    assert (d0.rank(), d1.rank()) == ranks
    assert (spec0.rank(), spec1.rank()) == ranks
    degree_results = []
    for degree, matrix, rank in ((1, d0, ranks[0]), (2, d1, ranks[1])):
        if not rank:
            degree_results.append({'degree': degree, 'rank': 0,
                                   'horizontal_lengths': [0, 0], 'vertical_length': 0})
            continue
        ms = minors(matrix, rank)
        horizontal = [finite_min([horizontal_order(f, xi) for f in ms]) for xi in (xi1, xi2)]
        specialized = [int(f.subs({x: 0, y: 0})) for f in ms]
        vertical = finite_min([vertical_order(f, p) for f in specialized])
        assert vertical >= sum(horizontal)
        degree_results.append({'degree': degree, 'rank': rank,
                               'maximal_minors': [str(f) for f in ms],
                               'specialized_minors': specialized,
                               'minor_gcd': abs(gcd(*specialized)),
                               'horizontal_lengths': horizontal,
                               'vertical_length': vertical,
                               'specialization_excess': vertical-sum(horizontal)})
    expected = [2*r, 0] if data['mode'] == 'point' else [2*r+min(a,b), min(a,b)]
    assert [v['vertical_length'] for v in degree_results] == expected
    return {'output_sort': OUTPUT_SORT, 'mode': data['mode'],
            'coefficient': data['coefficient'], 'prime': p,
            'term_dimensions': [d0.cols, d0.rows, d1.rows],
            'd0': [[str(sp.expand(v)) for v in row] for row in d0.tolist()],
            'd1': [[str(sp.expand(v)) for v in row] for row in d1.tolist()],
            'd_squared_zero': True, 'field_and_specialized_ranks': list(ranks),
            'finite_point_filtration_length': r,
            'point_branch_lengths': [r, r], 'point_special_length': 2*r,
            'degrees': degree_results,
            'guards': ['two distinct horizontal primes; neither divides p',
                       'perfect finite free complex; acyclic after inverting q',
                       'ordinary finite DVR lengths in a specified cohomological degree',
                       'local polynomial receiver is not A_inf or ordinary Witt vectors',
                       'no infinite Nygaard or solid tensor/limit bridge'],
            'automatic_promotions': 0}


def receive_packet(packet):
    data = checked(packet)
    return {'accepted': True, 'analysis': {'result': analyze(data)},
            'input': data, 'automatic_promotions': 0}


def certificate():
    source = ROOT/SOURCE
    assert sha256(source.read_bytes()).hexdigest() == SOURCE_SHA
    return {'schema': 'Theory347FiniteSpecializationEvidence-v1',
            'source': {'path': SOURCE, 'sha256': SOURCE_SHA,
                       'anchors': [[346, 373], [551, 568]]},
            'point': analyze(fixture('point')),
            'intersection': analyze(fixture('intersection')),
            'thin_divisor_hostile': {'r': 2, 's': 2,
                                     'retained_branch_lengths': [2, 2],
                                     'retained_special_length': 4,
                                     'replacement_by_reduced_q_lengths': [1, 1, 2],
                                     'conclusion': 'discarding divisor thickness changes this receiver'},
            'authority': 'native written proof with exact polynomial/minor companion; no formal or global geometric claim',
            'automatic_promotions': 0}


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2, sort_keys=True))
