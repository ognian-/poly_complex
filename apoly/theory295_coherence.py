"""All-arity face-natural AW/Whitney comparison on ordered Q 1/2-complexes.

The frozen Taylor components through five are literal inputs. New components
use a normalized-input contraction, not an arity-specific matrix solve.
All finite arities are mathematically defined; the literal service has an
explicit operator-selected arity cap and makes no completed-bar claim.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
from math import factorial

import theory294_coherence as frozen
import theory292_coherence as tree

Cochain, Complex, GlobalCochain = frozen.Cochain, frozen.Complex, frozen.GlobalCochain
basis, components, zero = frozen.basis, frozen.components, frozen.zero
parity_sign, simplices = frozen.parity_sign, frozen.simplices
pullback, glue = frozen.simplex_cochain_pullback, frozen.glue
compositions, blocks = frozen.compositions, frozen.blocks
aw_b = frozen.aw_b


def _args(args):
    if not args or any(not isinstance(a, Cochain) for a in args):
        raise ValueError("nonempty homogeneous rational cochains required")
    if len({a.n for a in args}) != 1 or args[0].n not in (1, 2):
        raise ValueError("one literal ordered interval or triangle required")


def normalized(a):
    """q=id-1*evaluation_at_vertex_0; a chain projection killing the unit."""
    if a.degree == 0:
        return Cochain(a.n, 0, tuple(x-a.values[0] for x in a.values))
    return a


def cone_homotopy(a):
    """Dual cone at vertex 0: d s+s d=q, s^2=0, s(1)=0."""
    if a.degree <= 0:
        return zero(a.n, a.degree-1)
    entries = dict(zip(simplices(a.n, a.degree), a.values))
    return Cochain(a.n, a.degree-1,
                   tuple(Q(0) if 0 in face else entries[(0,)+face]
                         for face in simplices(a.n, a.degree-1)))


@lru_cache(None)
def b(*args):
    """Untruncated finite rooted-tree transferred coderivation component."""
    _args(args)
    if len(args) == 1:
        return -args[0].d()
    degree = sum(a.degree for a in args)-len(args)+2
    out = zero(args[0].n, degree)
    if not 0 <= degree <= args[0].n or any(a.is_zero() for a in args):
        return out
    for choices in product(*(components(a) for a in args)):
        coefficient = Q(1)
        for _, q in choices:
            coefficient *= q
        out = out+tree.integrate(tree.form_key(tree.vertex(args[0].n, tuple(i for i, _ in choices)))).scale(coefficient)
    return out


@lru_cache(None)
def boundary_component(*args):
    """Taylor output prescribed on all proper faces; top coefficient zero."""
    degree = sum(a.degree for a in args)-len(args)+1
    if args[0].n == 2 and degree == 1:
        return Cochain(2, 1, tuple(f(*(pullback(a, edge) for a in args)).values[0]
                                  for edge in simplices(2, 1)))
    return zero(args[0].n, degree)


@lru_cache(None)
def comparison_rhs(*args):
    """R_n in delta f_n=R_n; only comparison arities strictly below n."""
    n = len(args)
    out = zero(args[0].n, sum(a.degree for a in args)-n+2)
    if any(a.is_zero() for a in args) or not 0 <= out.degree <= args[0].n:
        return out
    for size in range(2, n+1):
        for pos in range(n-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out+f(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    for split in range(1, n):
        out = out-aw_b(f(*args[:split]), f(*args[split:]))
    return out


def delta_component(operation, args):
    """b1 operation-operation D, with D the shifted tensor differential."""
    out = -operation(*args).d()
    for pos, a in enumerate(args):
        out = out+operation(*(args[:pos]+(a.d(),)+args[pos+1:])).scale(
            parity_sign(sum(x.degree-1 for x in args[:pos])))
    return out


@lru_cache(None)
def obstruction(*args):
    """O=R-delta(t), a normalized cocycle with only top-cell output."""
    return comparison_rhs(*args)-delta_component(boundary_component, args)


@lru_cache(None)
def f(*args):
    _args(args)
    if len(args) <= 5:
        return frozen.f(*args)
    degree = sum(a.degree for a in args)-len(args)+1
    if not 0 <= degree <= args[0].n or any(a.is_zero() for a in args):
        return zero(args[0].n, degree)
    if degree < args[0].n:
        return boundary_component(*args)
    # On (s ker epsilon)^tensor n, h_D=-s on the first factor contracts D.
    # delta(-O h_D)=O, hence the desuspended correction is O(s a1,q a2,...).
    reduced = tuple(normalized(a) for a in args)
    contracted = (cone_homotopy(reduced[0]),)+reduced[1:]
    if any(a.is_zero() for a in contracted):
        return zero(args[0].n, degree)
    return obstruction(*contracted)


@lru_cache(None)
def inverse_f(*args):
    _args(args)
    if len(args) <= 5:
        return frozen.inverse_f(*args)
    degree = sum(a.degree for a in args)-len(args)+1
    if not 0 <= degree <= args[0].n or any(a.is_zero() for a in args):
        return zero(args[0].n, degree)
    out = -f(*args)
    for cuts in compositions(len(args)):
        if 1 < len(cuts) < len(args):
            out = out-f(*blocks(args, cuts, inverse_f))
    return out


def morphism_residual(args, inverse=False, omit_highest=False):
    _args(args)
    source, target, operation = (aw_b, b, inverse_f) if inverse else (b, aw_b, f)
    def component(*xs):
        if omit_highest and len(xs) == len(args):
            return zero(xs[0].n, sum(a.degree for a in xs)-len(xs)+1)
        return operation(*xs)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    for cuts in compositions(len(args)):
        out = out+target(*blocks(args, cuts, component))
    for size in range(1, len(args)+1):
        for pos in range(len(args)-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out-component(*(args[:pos]+(source(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    return out


def composition_residual(args, reverse=False):
    outer, inner = (inverse_f, f) if reverse else (f, inverse_f)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+1)
    for cuts in compositions(len(args)):
        out = out+outer(*blocks(args, cuts, inner))
    return out-args[0] if len(args) == 1 else out


def coderivation_residual(args):
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+3)
    for size in range(1, len(args)+1):
        for pos in range(len(args)-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out+b(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    return out


def obstruction_cocycle_residual(args):
    """delta O=b1 O+O D; useful independent sign/closedness diagnostic."""
    out = -obstruction(*args).d()
    for pos, a in enumerate(args):
        out = out-obstruction(*(args[:pos]+(a.d(),)+args[pos+1:])).scale(
            parity_sign(sum(x.degree-1 for x in args[:pos])))
    return out


def global_f(*args, inverse=False):
    if not args or len({a.complex for a in args}) != 1:
        raise ValueError("one named finite ordered complex required")
    operation = inverse_f if inverse else f
    return glue(args[0].complex, tuple(operation(*(a.restrict(face) for a in args))
                                     for face in args[0].complex.facets))


def _word(n, word):
    if type(n) is not int or n not in (1, 2) or not isinstance(word, tuple):
        raise ValueError("literal simplex and finite tuple word required")
    if any(type(i) is not int or not 0 <= i < len(basis(n)) for i in word):
        raise ValueError("homogeneous basis indexes required")


def _add(out, key, q):
    out[key] = out.get(key, Q(0))+q
    if not out[key]:
        del out[key]


@lru_cache(None)
def _bar_map_word(n, word, inverse):
    _word(n, word)
    if not word:
        return (((), Q(1)),)
    operation, out = (inverse_f if inverse else f), {}
    args = tuple(basis(n)[i] for i in word)
    for cuts in compositions(len(word)):
        for choices in product(*(components(a) for a in blocks(args, cuts, operation))):
            q = Q(1)
            for _, value in choices:
                q *= value
            _add(out, tuple(i for i, _ in choices), q)
    return tuple(sorted(out.items()))


def bar_map(n, tensor, inverse=False):
    out = {}
    for word, coefficient in tensor.items():
        for key, q in _bar_map_word(n, word, inverse):
            _add(out, key, coefficient*q)
    return out


def bar_differential(n, tensor, product_kind):
    if product_kind not in ("aw", "whitney"):
        raise ValueError("explicit product kind required")
    operation, out = (aw_b if product_kind == "aw" else b), {}
    for word, coefficient in tensor.items():
        _word(n, word)
        args = tuple(basis(n)[i] for i in word)
        for size in range(1, len(word)+1):
            for pos in range(len(word)-size+1):
                sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
                for index, q in components(operation(*args[pos:pos+size])):
                    _add(out, word[:pos]+(index,)+word[pos+size:], coefficient*sign*q)
    return out


def deconcatenate(tensor):
    out = {}
    for word, q in tensor.items():
        for cut in range(len(word)+1):
            _add(out, (word[:cut], word[cut:]), q)
    return out


def tensor_square_map(n, tensor, inverse=False):
    out = {}
    for (left, right), coefficient in tensor.items():
        for l, q in _bar_map_word(n, left, inverse):
            for r, t in _bar_map_word(n, right, inverse):
                _add(out, (l, r), coefficient*q*t)
    return out


def service(value):
    if type(value) is not dict or set(value) != {"dimension", "inputs", "direction", "arity_cap"}:
        raise ValueError("exact dimension/inputs/direction/arity_cap required")
    rows, cap = value['inputs'], value['arity_cap']
    if type(cap) is not int or not 1 <= cap <= 12:
        raise ValueError("literal operator arity cap 1..12 required")
    if type(rows) is not list or not 1 <= len(rows) <= cap:
        raise ValueError("nonempty inputs within declared arity cap required")
    if value['direction'] not in ('whitney-to-aw', 'aw-to-whitney'):
        raise ValueError("explicit comparison direction; no strict-magma cast")
    args = tree.parse_inputs({'dimension': value['dimension'], 'inputs': rows}, len(rows))
    inverse = value['direction'] == 'aw-to-whitney'
    answer = (inverse_f if inverse else f)(*args)
    if not morphism_residual(args, inverse).is_zero():
        raise AssertionError("all-arity constructor failed its exact local equation")
    return {'schema': 'Theory295AllArityComparisonCertificate-v1',
            'dimension': value['dimension'], 'arity': len(args), 'arity_cap': cap,
            'direction': value['direction'], 'coefficient': 'Q',
            'degree': answer.degree, 'values': list(map(str, answer.values)),
            'morphism_residual_zero': True, 'constructor': 'normalized-input-contraction',
            'mathematical_arity_bound': None, 'naturality': 'increasing faces only',
            'finite_word_bar_isomorphism': True, 'completed_bar_map': False,
            'geometric_partial_cochain_map': False, 'strict_magma_transport': False,
            'automatic_promotions': 0}


def build_report(progress=None):
    """Finite validation receipt; the all-arity quantifier has its own proof."""
    notify = progress or (lambda _: None)
    report = {'schema': 'Theory295AllArityCoherence-v1', 'automatic_promotions': 0,
              'coefficient': 'Q', 'simplex_dimensions': [1, 2],
              'mathematical_arity_bound': None, 'finite_validation_is_not_all_arity_proof': True,
              'lower_components': 'f1..f5 and g1..g5 literally reused',
              'constructor': 'normalized-input-contraction', 'interval': {}, 'triangle': {}}
    cone_checks = 0
    for dim in (1, 2):
        for a in basis(dim):
            assert cone_homotopy(a).d()+cone_homotopy(a.d()) == normalized(a)
            assert cone_homotopy(cone_homotopy(a)).is_zero()
            assert normalized(a).d() == normalized(a.d())
            cone_checks += 1
    report['complete_cone_basis_checks'] = cone_checks
    e0, e1, u = basis(1)
    for n in (6, 7):
        count = 0
        for args in product(basis(1), repeat=n):
            for reverse in (False, True):
                assert morphism_residual(args, reverse).is_zero(), ('interval-morphism', n, args, reverse)
                assert composition_residual(args, reverse).is_zero(), ('interval-inverse', n, args, reverse)
                count += 1
        report['interval'][str(n)] = {'basis_tuples': 3**n, 'directed_morphism_checks': count,
            'directed_inverse_checks': count, 'f_on_u_power': list(map(str, f(*((u,)*n)).values)),
            'g_on_u_power': list(map(str, inverse_f(*((u,)*n)).values)),
            'zero_highest_hostile_e0_u_power': list(map(str, morphism_residual((e0,)+(u,)*(n-1), omit_highest=True).values))}
        assert f(*((u,)*n)).values == (Q(1, factorial(n)),)
        assert inverse_f(*((u,)*n)).values == (Q((-1)**(n+1), n),)
        notify(('complete_interval', n, count))
    # Non-exhaustive arity/dimension stress: top-cell, face and dense inputs.
    triangle_args = []
    e = basis(2)
    for n in (6, 7):
        fixtures = []
        for v in (0, 1, 2):
            for edge in (3, 4, 5):
                for pos in (0, n//2, n-1):
                    args = [e[edge]]*n
                    args[0] = e[v]
                    args[pos] = e[6]
                    fixtures.append(tuple(args))
        # Top-cell values and a dense rational obstruction row.
        fixtures += [(e[3],)*(n-1)+(e[6],), (e[4],)+(e[3],)*(n-2)+(e[6],)]
        fixtures.append((Cochain(2, 0, (Q(2, 3), -1, Q(1, 5))),)
                        +(Cochain(2, 1, (1, Q(-1, 2), 0)),)*(n-2)
                        +(Cochain(2, 2, (Q(3, 7),)),))
        counts = {'fixture_tuples': len(fixtures), 'directed_morphism_checks': 0,
                  'directed_inverse_checks': 0, 'directed_face_checks': 0,
                  'coderivation_square_checks': 0, 'obstruction_closedness_checks': 0}
        for args in fixtures:
            assert coderivation_residual(args).is_zero(), ('B-square', n, args)
            assert obstruction_cocycle_residual(args).is_zero(), ('O-closed', n, args)
            counts['coderivation_square_checks'] += 1
            counts['obstruction_closedness_checks'] += 1
            for reverse in (False, True):
                assert morphism_residual(args, reverse).is_zero(), ('triangle-morphism', n, args, reverse)
                assert composition_residual(args, reverse).is_zero(), ('triangle-inverse', n, args, reverse)
                counts['directed_morphism_checks'] += 1
                counts['directed_inverse_checks'] += 1
                operation = inverse_f if reverse else f
                for edge in simplices(2, 1):
                    assert pullback(operation(*args), edge) == operation(*(pullback(a, edge) for a in args))
                    counts['directed_face_checks'] += 1
        counts['top_witness'] = {'degrees': [1]*(n-1)+[2],
            'basis_indices': [3]*(n-1)+[6],
            'f_values': list(map(str, f(*fixtures[-3]).values)),
            'g_values': list(map(str, inverse_f(*fixtures[-3]).values))}
        report['triangle'][str(n)] = counts
        triangle_args.extend(fixtures)
        notify(('triangle_fixtures', n, counts))
    unit_checks = 0
    for dim in (1, 2):
        unit = Cochain(dim, 0, (Q(1),)*(dim+1))
        positive = basis(dim)[dim+1]
        for n in (6, 7, 8):
            for pos in range(n):
                args = (positive,)*pos+(unit,)+(positive,)*(n-pos-1)
                for op in (f, inverse_f):
                    assert op(*args).is_zero()
                    unit_checks += 1
    report['strict_unit_checks'] = unit_checks
    bar_checks = 0
    for dim, words in ((1, [(), (2,)*6, (0,)+(2,)*5, (2,)*8]),
                       (2, [(), (3,)*6, (3,)*5+(6,), (0,)+(3,)*4+(6,)])):
        for word in words:
            tensor = {word: Q(1)}
            for reverse in (False, True):
                source, target = ('aw', 'whitney') if reverse else ('whitney', 'aw')
                assert bar_differential(dim, bar_map(dim, tensor, reverse), target) == bar_map(dim, bar_differential(dim, tensor, source), reverse)
                assert bar_map(dim, bar_map(dim, tensor, reverse), not reverse) == tensor
                assert not bar_differential(dim, bar_differential(dim, tensor, source), source)
                assert deconcatenate(bar_map(dim, tensor, reverse)) == tensor_square_map(dim, deconcatenate(tensor), reverse)
                bar_checks += 1
    report['bar'] = {'directed_finite_word_checks_each': bar_checks, 'includes_empty_word': True,
        'identities': ['chain-map', 'two-sided inverse', 'differential-square', 'deconcatenation'],
        'full_direct_sum_theorem': True, 'completed_product_claim': False}
    # The least naturality claim is faces; non-order-preserving maps are hostile.
    reverse = (1, 0)
    left = pullback(f(u, u), reverse)
    right = f(pullback(u, reverse), pullback(u, reverse))
    assert left != right
    report['orientation_reversal_hostile'] = {'pullback_f2_u_u': list(map(str, left.values)),
        'f2_pullbacks': list(map(str, right.values)), 'permutation_naturality_claimed': False}
    report['source_receiver_debts'] = ['partial-geometric-cochain domains', 'transversality',
        'full colax Leinster data', 'completed tensor topology', 'arbitrary simplex dimension']
    return report


if __name__ == '__main__':
    print(json.dumps(build_report(), indent=2, sort_keys=True))
