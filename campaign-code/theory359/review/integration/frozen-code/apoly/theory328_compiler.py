"""Actual linear ideals, exact class reconstruction and explicit target authority.

The cubic cohomology comparison uses the written intersection/excess proof
and source-scoped Hodge dimension, not an invented singular-chain model.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def rational(value):
    if type(value) is not str:
        raise ValueError('exact rational string, not float/bool/metadata, required')
    try:
        result=F(value)
    except (ValueError,ZeroDivisionError) as error:
        raise ValueError('valid exact rational required') from error
    if max(abs(result.numerator).bit_length(),result.denominator.bit_length())>256:
        raise ValueError('rational resource bound exceeded')
    return result


def matchings(vertices):
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for second in vertices[1:]:
        rest = tuple(v for v in vertices if v not in (first, second))
        for tail in matchings(rest):
            yield ((first, second),) + tail


@lru_cache(maxsize=1)
def planes():
    return tuple((pairs, phases) for pairs in matchings(tuple(range(6)))
                 for phases in product(range(3), repeat=3))


def ideal(index):
    pairs, phases = planes()[index]
    return {'coefficient_field': 'Q(zeta3), zeta3^2+zeta3+1=0, embedded in C',
            'generators': [f'x{i}+zeta3^{a}*x{j}' for (i, j), a in zip(pairs, phases)],
            'parametrization': [{'free': j, 'dependent': i, 'factor': f'-zeta3^{a}'}
                                for (i, j), a in zip(pairs, phases)],
            'dimension_projective': 2, 'codimension_in_X': 2,
            'prime_and_saturated': 'independent homogeneous linear generators',
            'F_restriction': 'sum of three ((-zeta3^a)^3+1)*u_j^3=0'}


def intersection_dimension(left, right):
    """Dimension of the VECTOR-space intersection, by exact sixth-root transport."""
    graph = [[] for _ in range(6)]
    for pairs, phases in (planes()[left], planes()[right]):
        for (i, j), phase in zip(pairs, phases):
            exponent = (3 + 2 * phase) % 6  # xi = eta6^exponent * xj
            graph[j].append((i, exponent))
            graph[i].append((j, -exponent % 6))
    marked, dimension = {}, 0
    for vertex in range(6):
        if vertex in marked:
            continue
        marked[vertex] = 0
        queue, consistent = [vertex], True
        while queue:
            v = queue.pop()
            for w, offset in graph[v]:
                expected = (marked[v] + offset) % 6
                if w in marked:
                    consistent &= marked[w] == expected
                else:
                    marked[w] = expected
                    queue.append(w)
        dimension += int(consistent)
    return dimension


@lru_cache(maxsize=1)
def gram():
    # Clean excess line gives -1; point gives1; self normal c2 gives3.
    return tuple(tuple((0, 1, -1, 3)[intersection_dimension(i, j)]
                       for j in range(405)) for i in range(405))


@lru_cache(maxsize=1)
def comparison():
    """Greedy nonsingular principal block plus ALL-row exact reconstruction."""
    g = gram()
    basis, inverse, determinant = [], [], F(1)
    for candidate in range(405):
        v = [F(g[b][candidate]) for b in basis]
        iv = [sum(row[j] * v[j] for j in range(len(v))) for row in inverse]
        pivot = F(g[candidate][candidate]) - sum(v[j] * iv[j] for j in range(len(v)))
        if pivot == 0:
            continue
        if pivot < 0:
            raise AssertionError('unexpected negative algebraic Hodge direction')
        inverse = [[inverse[i][j] + iv[i] * iv[j] / pivot for j in range(len(v))] + [-iv[i]/pivot]
                   for i in range(len(v))] + [[-x/pivot for x in iv] + [1/pivot]]
        determinant *= pivot
        basis.append(candidate)
        if len(basis) == 21:
            break
    assert len(basis) == 21
    coefficients = []
    for candidate in range(405):
        v = [F(g[b][candidate]) for b in basis]
        c = [sum(inverse[i][j]*v[j] for j in range(21)) for i in range(21)]
        denominator = 1
        from math import lcm
        for x in c:
            denominator = lcm(denominator, x.denominator)
        integers = [int(x*denominator) for x in c]
        assert all(sum(integers[k]*g[basis[k]][j] for k in range(21)) == denominator*g[candidate][j]
                   for j in range(405)), candidate
        coefficients.append(tuple(c))
    assert all(sum(g[i]) == 135 for i in range(405))
    return tuple(basis), tuple(tuple(r) for r in inverse), determinant, tuple(coefficients)


def reconstruct(pairings):
    if len(pairings) != 21:
        raise ValueError('all21 marked basis pairings required; a two-observer panel is insufficient')
    _, inv, _, _ = comparison()
    b = [F(x) for x in pairings]
    return tuple(sum(row[j]*b[j] for j in range(21)) for row in inv)


def fixture(mode='cubic'):
    if mode == 'quadric':
        return {'receiver': 'CellularQuadricCycleCompiler', 'coefficient': 'Q',
                'target_AB': ['1', '-1'], 'allow_signed': True}
    if mode != 'cubic':
        raise ValueError('cubic or quadric')
    # A linear codimension2 section splits into planes0,1,2.
    return {'receiver': 'Fermat405GeometricCompiler', 'coefficient': 'Q',
            'cycle': [[0, '2'], [1, '-1'], [2, '-1']],
            'target_authority': 'actual supplied ideal-defined signed cycle',
            'allow_signed': True, 'comparison': 'full21-marked-pairings'}


def receive_packet(p):
    if type(p) is not dict:
        raise ValueError('literal packet required')
    if p.get('receiver') == 'CellularQuadricCycleCompiler':
        expected = fixture('quadric')
        if set(p) != set(expected) or p['coefficient'] != 'Q' or type(p['allow_signed']) is not bool:
            raise ValueError('exact rational cellular receiver fields required')
        if type(p['target_AB']) is not list or len(p['target_AB']) != 2:
            raise ValueError('full cellular middle class required')
        c, d = map(rational, p['target_AB'])
        if not p['allow_signed'] and min(c, d) < 0:
            raise ValueError('positive-only producer cannot realize negative degree coordinates')
        return {'schema': 'Theory328QuadricCompiler-v1', 'cycle': [
            {'ideal': ['x3','x4','x5'], 'coefficient': str(c)},
            {'ideal': ['x0','x1','x2'], 'coefficient': str(d)}],
            'full_cellular_class': [str(c),str(d)], 'primitive_eta': str((c-d)/2),
            'full_comparison': True, 'cohomology_equal': True,
            'singular_bounding_chain_constructed': False,
            'divisor_span_dimension': 1, 'primitive_span_dimension': 1,
            'automatic_promotions': 0}
    expected = fixture()
    if set(p) != set(expected) or any(p[k] != expected[k] for k in
            ('receiver','coefficient','target_authority','comparison')) or type(p['allow_signed']) is not bool:
        raise ValueError('exact cubic fields, full marked comparison and actual cycle authority required')
    if type(p['cycle']) is not list or len(p['cycle']) > 405:
        raise ValueError('finite actual cycle coefficients required')
    coeff = [F(0)]*405
    for row in p['cycle']:
        if type(row) is not list or len(row)!=2 or type(row[0]) is not int or not 0<=row[0]<405:
            raise ValueError('bounded native plane occurrence required')
        coeff[row[0]] += rational(row[1])
    if not p['allow_signed'] and any(x < 0 for x in coeff):
        raise ValueError('signed target not in the positive-only literal grammar')
    basis, _, det, coordinates = comparison()
    g = gram()
    pairings = [sum(coeff[j]*g[b][j] for j in range(405)) for b in basis]
    solution = reconstruct(pairings)
    assert all(sum(solution[i]*g[basis[i]][j] for i in range(21)) == sum(coeff[k]*g[k][j] for k in range(405))
               for j in range(405))
    degree = sum(coeff)
    square = sum(solution[i]*pairings[i] for i in range(21))
    return {'schema':'Theory328FermatCompiler-v1', 'ambient': 'smooth Fermat cubic fourfold',
            'input': p, 'plane_count':405, 'full_class_rank':21, 'primitive_rank':20,
            'basis_indices': list(basis), 'basis_determinant':str(det),
            'all405_class_relations_checked': True,
            'target_pairings':list(map(str,pairings)), 'reconstructed_coefficients':list(map(str,solution)),
            'producer_cycle':[{'plane':i,'coefficient':str(c),'ideal':ideal(i)} for i,c in zip(basis,solution) if c],
            'degree_h2':str(degree), 'square':str(square),
            'primitive':degree==0, 'primitive_projection_square':str(square-degree*degree/3),
            'same_Hilbert_polynomial_not_same_class': g[0][0]!=g[0][1],
            'cohomology_comparison':'intersection/excess proof plus source-scoped h22=21 bound',
            'arbitrary_unbound_Hodge_target_accepted':False,
            'singular_bounding_chain_constructed':False,
            'integral_saturation_proved':False, 'universal_Hodge_proved':False,
            'automatic_promotions':0}


def certificate():
    basis, _, det, _ = comparison()
    return {'schema':'Theory328CompilerEvidence-v1', 'cubic': receive_packet(fixture()),
            'quadric':receive_packet(fixture('quadric')), 'basis_determinant':str(det),
            'Jacobian_degree3_squarefree_basis': [list(i) for i in __import__('itertools').combinations(range(6),3)],
            'Hodge_dimension_premise':'Griffiths residue theorem: primitive H22=R3; ambient adds1',
            'automatic_promotions':0}
