"""Actual Fermat-octic curves, exact intersection presentation, no saturation.

The sparse cycle polynomials retain the permutation determinant and diagonal
volume character.  Cyclotomic arithmetic is integral and exact.  Sage is an
optional, explicitly invoked backend for integral normal forms; it is not
needed to construct or independently check any of the intersection entries.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product, permutations
import json
import base64
import zlib


MATCHINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
ODD = tuple(range(1, 16, 2))
SEED_TERMS = (
    ((6, 5, 1, 4), 256, 1), ((6, 1, 5, 4), -256, 1),
    ((4, 6, 2, 4), 256, 2), ((4, 2, 6, 4), -256, 2),
    ((2, 7, 3, 4), 256, 3), ((2, 3, 7, 4), -256, 3),
)


def sign(slots):
    return (-1)**sum(slots[i] > slots[j] for i in range(4) for j in range(i+1, 4))


def lines():
    """L(m,a,b): x_i=eta^a*x_j, x_k=eta^b*x_l; eta=exp(pi*i/8)."""
    return tuple(('line', m, a, b) for m in range(3) for a in ODD for b in ODD)


def exceptional_cycles():
    """48 actual degree-eight CI curves, not rational orbit projections.

    Substitute seed y_j=x_slots[j], then pull back by multiplying x_slots[1]
    by zeta_8**t.  Swapping slots[1],slots[2] preserves the seed equations.
    """
    return tuple(('surface4', slots, t)
                 for slots in permutations(range(4)) if slots[1] < slots[2]
                 for t in range(4))


def validate(cycle):
    if type(cycle) is not tuple:
        raise ValueError('literal addressed curve tuple required')
    if (len(cycle) == 4 and cycle[0] == 'line'
            and all(type(x) is int for x in cycle[1:])
            and cycle[1] in range(3) and cycle[2] in ODD and cycle[3] in ODD):
        return cycle
    if (len(cycle) == 3 and cycle[0] == 'surface4'
            and type(cycle[1]) is tuple and len(cycle[1]) == 4
            and all(type(x) is int for x in cycle[1])
            and sorted(cycle[1]) == list(range(4))
            and type(cycle[2]) is int and cycle[2] in range(8)):
        return cycle
    raise ValueError('invalid line or native surface4 curve address')


def degree(cycle):
    return 1 if validate(cycle)[0] == 'line' else 8


def line_intersection(left, right):
    """Weighted constraint graph, independent of the residue formula.

    Each consistent component supplies one affine coordinate parameter;
    an inconsistent phase cycle forces every coordinate in that component
    to vanish.  Subtract one for the projective intersection dimension.
    """
    if validate(left)[0] != 'line' or validate(right)[0] != 'line':
        raise ValueError('two line addresses required')
    graph = [[] for _ in range(4)]
    for row in (left, right):
        for (i, j), power in zip(MATCHINGS[row[1]], row[2:]):
            graph[i].append((j, -power % 16))
            graph[j].append((i, power % 16))
    potentials = {}
    dimension = 0
    for root in range(4):
        if root in potentials:
            continue
        potentials[root] = 0
        stack, consistent = [root], True
        while stack:
            i = stack.pop()
            for j, shift in graph[i]:
                value = (potentials[i]+shift) % 16
                if j in potentials:
                    consistent &= potentials[j] == value
                else:
                    potentials[j] = value
                    stack.append(j)
        dimension += consistent
    if left == right:
        assert dimension == 2
        return -6  # Adjunction, K_S=4h, genus(L)=0.
    assert dimension in (0, 1)
    return dimension


@lru_cache(maxsize=400)
def cycle_polynomial(cycle):
    """Character -> (integer coefficient, a power, eta power).

    alpha indexes x**(alpha-1).  a=positive fourth root of 2,
    eta=exp(pi*i/8), so a^2=eta^2-eta^6 and I=eta^4.
    All terms are derived from the actual interleaved CI determinants.
    """
    validate(cycle)
    if cycle[0] == 'line':
        _, m, a, b = cycle
        slots = sum(MATCHINGS[m], ())
        result = {}
        for r, q in product(range(1, 8), repeat=2):
            alpha = [0]*4
            for j, value in enumerate((8-r, r, 8-q, q)):
                alpha[slots[j]] = value
            result[tuple(alpha)] = (64*sign(slots), 0, (a*r+b*q) % 16)
        return result
    _, slots, t = cycle
    result = {}
    for source, coefficient, power in SEED_TERMS:
        alpha = [0]*4
        for j, value in enumerate(source):
            alpha[slots[j]] = value
        result[tuple(alpha)] = (coefficient*sign(slots), power,
                                (4+2*t*source[1]) % 16)
    return result


def reduce_field_terms(terms):
    """Basis (1,eta,...,eta^7,a,a*eta,...,a*eta^7), entirely over Z.

    Used only as an exact arithmetic container; a nonconstant residual is
    an error, not a rounded integer pairing.  The defining algebra is the
    genuine degree-sixteen field Q(eta,a), since sqrt[4](2) is not in the
    abelian cyclotomic field Q(eta).
    """
    out = [0]*16
    for coefficient, a_power, eta_power in terms:
        coefficient *= 2**(a_power//4)
        a_power %= 4
        pieces = ((coefficient, eta_power),) if a_power < 2 else (
            (coefficient, eta_power+2), (-coefficient, eta_power+6))
        for c, e in pieces:
            e %= 16
            out[8*(a_power % 2)+e % 8] += c if e < 8 else -c
    return tuple(out)


def top_product(left, right):
    p, q = cycle_polynomial(left), cycle_polynomial(right)
    terms = []
    for alpha, (c, a, e) in p.items():
        value = q.get(tuple(8-v for v in alpha))
        if value is not None:
            d, b, f = value
            terms.append((c*d, a+b, e+f))
    answer = reduce_field_terms(terms)
    if any(answer[1:]):
        raise ArithmeticError('nonconstant exact field residual in cycle pairing')
    return answer[0]


def intersection(left, right):
    """Source-normalized actual intersection, never an orbit-basis pairing."""
    numerator = degree(left)*degree(right)*8**4-top_product(left, right)
    result, residual = divmod(numerator, 8**5)
    if residual:
        raise ArithmeticError('nonintegral intersection of addressed actual curves')
    return result


@lru_cache(maxsize=2)
def presentation(extended=True):
    if type(extended) is not bool:
        raise ValueError('literal extension flag required')
    curves = lines()+(exceptional_cycles() if extended else ())
    G = [[0]*len(curves) for _ in curves]
    for i, left in enumerate(curves):
        for j in range(i+1):
            value = intersection(left, curves[j])
            if i < 192:
                assert value == line_intersection(left, curves[j])
            G[i][j] = G[j][i] = value
    return curves, tuple(tuple(row) for row in G)


def primitive_presentation(extended=True):
    """Generators C_i-deg(C_i)*L_0, i>0, for the INTEGRAL degree kernel."""
    curves, G = presentation(extended)
    d = tuple(degree(c) for c in curves)
    return tuple(tuple(G[i][j]-d[i]*G[0][j]-d[j]*G[i][0]+d[i]*d[j]*G[0][0]
                       for j in range(1, len(G))) for i in range(1, len(G)))


def modular_pivots(rows, prime=1009):
    """Exact modular nonzero-minor certificate; not an upper-rank oracle."""
    if prime != 1009:
        raise ValueError('this audited sentinel uses the fixed prime 1009')
    a = [[v % prime for v in row] for row in rows]
    r, pivots = 0, []
    for column in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][column], -1, prime)
        a[r] = [v*inv % prime for v in a[r]]
        for i in range(r+1, len(a)):
            c = a[i][column]
            if c:
                a[i] = [(v-c*w) % prime for v, w in zip(a[i], a[r])]
        pivots.append(column)
        r += 1
        if r == len(a):
            break
    return tuple(pivots)


def digest(rows):
    return sha256(json.dumps(rows, separators=(',', ':')).encode()).hexdigest()


def compact_smith(values):
    return {str(k): v for k, v in sorted(Counter(abs(int(x)) for x in values).items())}


def integral_quotient(rows):
    """Sage exact HNF lifts a basis of Z^n / ker(G), not a sublattice.

    H=U*G is a row-lattice basis.  Its rows have integral preimages U, and
    every original generator is an integral combination modulo the radical.
    G is nondegenerate on the actual span because that span contains h.
    Thus B=U*G*U^t is the Gram matrix of the FULL generated curve lattice.
    """
    from sage.all import matrix, ZZ
    G = matrix(ZZ, rows)
    H, U = G.hermite_form(include_zero_rows=False, transformation=True)
    assert H == U*G
    B = U*G*U.transpose()
    assert B.rank() == H.nrows()
    # Rectangular HNF really preserves the entire row lattice.
    assert H.row_module() == G.row_module()
    factors = B.elementary_divisors()
    out = {'rank': int(B.nrows()), 'nullity': int(G.nrows()-B.nrows()),
           'basis_gram': [[int(x) for x in row] for row in B.rows()],
           'basis_integral_lifts': [[int(x) for x in row] for row in U.rows()],
           'discriminant': str(abs(B.det())),
           'discriminant_factorization': [[int(p), int(e)] for p, e in abs(B.det()).factor()],
           'smith_factor_multiplicities': compact_smith(factors),
           'basis_method': 'exact row-HNF image basis H=U*G, with integral lifts U'}
    return out


def receipt(with_integral_normal_forms=False):
    curves, G = presentation(True)
    line_G = tuple(row[:192] for row in G[:192])
    primitive_G = primitive_presentation(True)
    line_primitive_G = primitive_presentation(False)
    line_support = set().union(*(cycle_polynomial(c) for c in lines()))
    all_support = set().union(*(cycle_polynomial(c) for c in curves))
    ranks = tuple(len(modular_pivots(A)) for A in (line_G, line_primitive_G, G, primitive_G))
    assert ranks == (128, 127, 176, 175)
    assert len(line_support) == 127 and len(all_support) == 175
    assert all(sum(row[j] for j in range(8)) == degree(c) for row, c in zip(G, curves))
    neighbors = [sum(value == 1 for value in row) for row in line_G]
    skew = [sum(value == 0 for value in row) for row in line_G]
    assert set(neighbors) == {30} and set(skew) == {161}
    result = {
        'schema': 'Theory304IntegralCurvePresentation-v1',
        'baseline': 'c8f84db7c64c91aff8f382b3141da8c4b228eadd',
        'receiver': 'smooth complex Fermat octic surface sum(x_i^8)=0 in P3',
        'authority': 'receiver-local exact integral Gram; source CI intersection formula; no saturation proof',
        'automatic_promotions': 0,
        'root_conventions': {'eta': 'exp(pi*i/8)', 'zeta8': 'eta^2',
                             'a': 'positive real fourth root of 2', 'a_squared': 'eta^2-eta^6'},
        'curve_addresses': curves,
        'surface4_equations': ['y0^2-a*y1*y2', 'y3^4-eta^4*(y1^4+y2^4)'],
        'surface4_action': 'seed y_j -> x_slots[j], then pullback x_slots[1] -> zeta8^t*x_slots[1]',
        'line_count': 192, 'extra_actual_curve_count': 48, 'generator_count': 240,
        'degrees': [degree(c) for c in curves],
        'hyperplane_generator_indices': list(range(8)),
        'hyperplane_square': 8,
        'gram': G, 'gram_sha256': digest(G),
        'rank_certificate': {'method': 'mod1009 lower bound + exact character-support upper bound',
                             'prime': 1009, 'line_rank': ranks[0], 'primitive_line_rank': ranks[1],
                             'full_rank': ranks[2], 'primitive_full_rank': ranks[3],
                             'line_character_support_count': len(line_support),
                             'full_character_support_count': len(all_support)},
        'all_line_formula_graph_comparisons': 192*193//2,
        'line_neighbors_each': 30, 'line_skew_each': 161,
        'ordered_skew_pairs': sum(skew),
        'primitive_short_vector_count': {
            'bound': 12, 'count': sum(skew),
            'authority': 'source-authorized Yu-Zhu2609.26862 prop:linediff plus independently complete line classification',
            'enumerated_by_lattice_short_vector_solver': False},
        'primitive_integral_generator_rule': 'C_i-deg(C_i)*L_0 for i=1,...,239',
        'primitive_gram_sha256': digest(primitive_G),
        'source_premises': ['1812.03964v5 s4.tex Corollary4.8.2018.3 intform',
                            '2609.26862 source/YuZhu.tex prop:voisin-bound, prop:linediff, cor:ns-generation'],
        'source_sha256': {
            '2609.26862/source/YuZhu.tex': 'afd461b172811997da57c5bea92dea081dd8421dcba90b85de9c00dca37de0aa',
            '1812.03964v5/source.tar': 'd914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e',
            '1812.03964v5/source.tar::s4.tex': 'b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856',
            'apoly/theory301_hodge.py': 'e3e3152630d5b547b421fecea58e4627403b3854269d6b2000ad3f2f62e46d03'},
        'full_NS_rank_premise': '176, inherited Fermat-octic rational Hodge-character calculation',
        'contains_all_lines': True, 'full_rank_NS_sublattice': True,
        'integral_NS_generation_proved': False, 'eight_saturation_proved': False,
        'all_prime_isotropic_subgroups_tested': False,
        'residual': 'Compute every eligible prime-index even overlattice and test acquisition of a new norm<=12 vector; actual NS gluing not inferred from abstract overlap alone.',
    }
    if with_integral_normal_forms:
        result['line_lattice'] = integral_quotient(line_G)
        result['full_curve_lattice'] = integral_quotient(G)
        result['primitive_full_curve_lattice'] = integral_quotient(primitive_G)
        disc = int(result['full_curve_lattice']['discriminant'])
        primitive_disc = int(result['primitive_full_curve_lattice']['discriminant'])
        assert primitive_disc == 8*disc
        result['degree_gluing_check'] = {'primitive_disc_over_full_disc': 8,
                                       'index_of_Zh_plus_N_in_M': 8}
        result['saturation_search_size_guard'] = {
            'eligible_primes': [2],
            'two_torsion_dimension_of_primitive_discriminant_group': 123,
            'nonzero_order_two_elements_before_isotropy_filter': str(2**123-1),
            'prime_subgroups_enumerated': 0,
            'isotropy_and_short_vector_search_completed': False}
    return result


def pack_matrix(rows):
    raw = json.dumps(rows, separators=(',', ':')).encode()
    return {'encoding': 'zlib+base64 canonical JSON integer rows',
            'rows': len(rows), 'columns': len(rows[0]),
            'sha256': sha256(raw).hexdigest(),
            'data': base64.b64encode(zlib.compress(raw, 9)).decode()}


def unpack_matrix(packet):
    raw = zlib.decompress(base64.b64decode(packet['data']))
    if sha256(raw).hexdigest() != packet['sha256']:
        raise ValueError('packed matrix digest mismatch')
    rows = json.loads(raw)
    if (len(rows) != packet['rows'] or any(len(r) != packet['columns'] for r in rows)
            or any(type(x) is not int for row in rows for x in row)):
        raise ValueError('packed matrix shape/type mismatch')
    return rows


def packed_receipt(with_integral_normal_forms=False):
    out = receipt(with_integral_normal_forms)
    out['gram'] = pack_matrix(out['gram'])
    for key in ('line_lattice', 'full_curve_lattice', 'primitive_full_curve_lattice'):
        if key in out:
            for field in ('basis_gram', 'basis_integral_lifts'):
                out[key][field] = pack_matrix(out[key][field])
    return out


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--normal-forms', action='store_true')
    parser.add_argument('--pack', action='store_true')
    args = parser.parse_args()
    function = packed_receipt if args.pack else receipt
    print(json.dumps(function(args.normal_forms), sort_keys=True, separators=(',', ':')))
