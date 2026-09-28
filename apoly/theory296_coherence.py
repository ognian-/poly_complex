"""Ordered Q-simplex comparison in every finite dimension; adic bar jets.

The theorem is unbounded. The public literal service declares dimension/arity
caps; finite validation is not the proof. No geometric or strict-magma cast.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial

import theory290_coherence as p
import theory295_coherence as old

Form, simplices, parity_sign = p.Form, p.simplices, p.parity_sign
compositions, blocks = old.compositions, old.blocks


@dataclass(frozen=True)
class Cochain:
    n: int
    degree: int
    values: tuple

    def __post_init__(self):
        if type(self.n) is not int or self.n < 0 or type(self.degree) is not int:
            raise ValueError('finite nonnegative simplex dimension and integer degree required')
        if len(self.values) != len(simplices(self.n, self.degree)):
            raise ValueError('cochain degree/rank mismatch')
        object.__setattr__(self, 'values', tuple(p.rational(x) for x in self.values))

    def __add__(self, other):
        if (self.n, self.degree) != (other.n, other.degree):
            raise ValueError('cochain grading mismatch')
        return Cochain(self.n, self.degree, tuple(x+y for x, y in zip(self.values, other.values)))

    def __neg__(self):
        return self.scale(-1)

    def __sub__(self, other):
        return self+-other

    def scale(self, q):
        return Cochain(self.n, self.degree, tuple(p.rational(q)*x for x in self.values))

    def d(self):
        if self.degree < 0:
            return zero(self.n, self.degree+1)
        entries = dict(zip(simplices(self.n, self.degree), self.values))
        return Cochain(self.n, self.degree+1, tuple(
            sum(((-1)**j*entries[sigma[:j]+sigma[j+1:]] for j in range(len(sigma))), Q(0))
            for sigma in simplices(self.n, self.degree+1)))

    def is_zero(self):
        return not any(self.values)


def zero(n, degree):
    return Cochain(n, degree, (Q(0),)*len(simplices(n, degree)))


@lru_cache(None)
def basis(n):
    return tuple(Cochain(n, d, tuple(Q(i == j) for j in range(len(simplices(n, d)))))
                 for d in range(n+1) for i in range(len(simplices(n, d))))


def components(a):
    offset = sum(len(simplices(a.n, d)) for d in range(max(0, a.degree)))
    return tuple((offset+i, q) for i, q in enumerate(a.values) if q)


def _args(args):
    if not args or any(not isinstance(a, Cochain) for a in args) or len({a.n for a in args}) != 1:
        raise ValueError('nonempty homogeneous cochains on one finite ordered Q simplex required')


def pullback(a, vertices):
    if not vertices or any(type(i) is not int or not 0 <= i <= a.n for i in vertices):
        raise ValueError('nonempty simplex vertex map required')
    source = dict(zip(simplices(a.n, a.degree), a.values))
    values = []
    for sigma in simplices(len(vertices)-1, a.degree):
        image = tuple(vertices[j] for j in sigma)
        sign = parity_sign(sum(x > y for j, x in enumerate(image) for y in image[j+1:]))
        values.append(sign*source[tuple(sorted(image))] if len(set(image)) == len(image) else Q(0))
    return Cochain(len(vertices)-1, a.degree, tuple(values))


def form_pullback(a, vertices):
    if not vertices or any(type(i) is not int or not 0 <= i <= a.n for i in vertices):
        raise ValueError('nonempty simplex vertex map required')
    m = len(vertices)-1
    bary = p.barycentric(m)
    images = []
    for j in range(a.n):
        image = p.constant(m, 0)
        for k, vertex in enumerate(vertices):
            if vertex == j+1:
                image = image+bary[k]
        images.append(image)
    return a.pullback(images, m)


def integrate(a):
    return Cochain(a.n, a.degree, tuple(p.integrate_standard_simplex(form_pullback(a, sigma))
                                       for sigma in simplices(a.n, a.degree)))


def key(a):
    return a.n, a.degree, tuple(sorted(a.terms.items()))


def form_from_key(k):
    return Form(k[0], k[1], dict(k[2]))


@lru_cache(None)
def _raw_dupont(k):
    a = form_from_key(k)
    out = Form(a.n, a.degree-1, {})
    for degree in range(min(a.n, max(0, a.degree))):
        for sigma in simplices(a.n, degree):
            term = a
            for vertex in sigma:
                term = p.vertex_homotopy(term, vertex)
            out = out+(p.whitney_simplex(a.n, sigma)*term).scale((-1)**degree)
    return out


def raw_dupont(a):
    return _raw_dupont(key(a))


def polynomial_q(a):
    return a-p.whitney(integrate(a))


@lru_cache(None)
def _pre_normalized(k):
    return polynomial_q(raw_dupont(polynomial_q(form_from_key(k))))


def pre_normalized(a):
    return _pre_normalized(key(a))


@lru_cache(None)
def _homotopy(k):
    a = form_from_key(k)
    if a.n <= 2:
        return raw_dupont(a)
    # If dJ+Jd=q and qJ=Jq=J, then JdJ is square-zero and still contracts q.
    return pre_normalized(pre_normalized(a).d())


def homotopy(a):
    return _homotopy(key(a))


def normalized(a):
    return Cochain(a.n, 0, tuple(x-a.values[0] for x in a.values)) if a.degree == 0 else a


def cone_homotopy(a):
    if a.degree <= 0:
        return zero(a.n, a.degree-1)
    source = dict(zip(simplices(a.n, a.degree), a.values))
    return Cochain(a.n, a.degree-1, tuple(Q(0) if 0 in face else source[(0,)+face]
                                         for face in simplices(a.n, a.degree-1)))


def aw_b(*args):
    _args(args)
    if len(args) == 1:
        return -args[0].d()
    degree = sum(a.degree for a in args)-len(args)+2
    if len(args) != 2 or min(a.degree for a in args) < 0 or not 0 <= degree <= args[0].n:
        return zero(args[0].n, degree)
    a, z = args
    left, right = dict(zip(simplices(a.n, a.degree), a.values)), dict(zip(simplices(z.n, z.degree), z.values))
    return Cochain(a.n, degree, tuple(parity_sign(a.degree)*left[sigma[:a.degree+1]]*right[sigma[a.degree:]]
                                     for sigma in simplices(a.n, degree)))


@lru_cache(None)
def lift(*args):
    return p.whitney(args[0]) if len(args) == 1 else homotopy(vertex(*args))


@lru_cache(None)
def vertex(*args):
    degree = sum(a.degree for a in args)-len(args)+2
    out = Form(args[0].n, degree, {})
    if not 0 <= degree <= args[0].n or any(a.is_zero() for a in args):
        return out
    for cut in range(1, len(args)):
        left, right = lift(*args[:cut]), lift(*args[cut:])
        out = out+(left*right).scale(parity_sign(left.degree))
    return out


def _old_value(op, args):
    a = op(*(old.Cochain(x.n, x.degree, x.values) for x in args))
    return Cochain(a.n, a.degree, a.values)


@lru_cache(None)
def b(*args):
    _args(args)
    if len(args) == 1:
        return -args[0].d()
    if args[0].n in (1, 2):
        return _old_value(old.b, args)
    return integrate(vertex(*args))


@lru_cache(None)
def boundary_component(*args):
    n, degree = args[0].n, sum(a.degree for a in args)-len(args)+1
    if not 0 <= degree < n:
        return zero(n, degree)
    return Cochain(n, degree, tuple(f(*(pullback(a, face) for a in args)).values[0]
                                    for face in simplices(n, degree)))


def delta_component(op, args):
    out = -op(*args).d()
    for pos, a in enumerate(args):
        out = out+op(*(args[:pos]+(a.d(),)+args[pos+1:])).scale(
            parity_sign(sum(x.degree-1 for x in args[:pos])))
    return out


@lru_cache(None)
def comparison_rhs(*args):
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    if any(a.is_zero() for a in args):
        return out
    for size in range(2, len(args)+1):
        for pos in range(len(args)-size+1):
            out = out+f(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(
                parity_sign(sum(x.degree-1 for x in args[:pos])))
    for cut in range(1, len(args)):
        out = out-aw_b(f(*args[:cut]), f(*args[cut:]))
    return out


@lru_cache(None)
def obstruction(*args):
    return comparison_rhs(*args)-delta_component(boundary_component, args)


@lru_cache(None)
def f(*args):
    _args(args)
    if len(args) == 1:
        return args[0]
    if args[0].n in (1, 2):
        return _old_value(old.f, args)
    degree = sum(a.degree for a in args)-len(args)+1
    if args[0].n == 0 or not 0 <= degree <= args[0].n or any(a.is_zero() for a in args):
        return zero(args[0].n, degree)
    if degree < args[0].n:
        return boundary_component(*args)
    reduced = tuple(normalized(a) for a in args)
    return obstruction(cone_homotopy(reduced[0]), *reduced[1:])


@lru_cache(None)
def inverse_f(*args):
    _args(args)
    if len(args) == 1:
        return args[0]
    if args[0].n in (1, 2):
        return _old_value(old.inverse_f, args)
    out = -f(*args)
    for cuts in compositions(len(args)):
        if 1 < len(cuts) < len(args):
            out = out-f(*blocks(args, cuts, inverse_f))
    return out


def morphism_residual(args, inverse=False, omit_highest=False):
    source, target, op = (aw_b, b, inverse_f) if inverse else (b, aw_b, f)
    def component(*xs):
        return zero(xs[0].n, sum(a.degree for a in xs)-len(xs)+1) if omit_highest and len(xs) == len(args) else op(*xs)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    for cuts in compositions(len(args)):
        out = out+target(*blocks(args, cuts, component))
    for size in range(1, len(args)+1):
        for pos in range(len(args)-size+1):
            out = out-component(*(args[:pos]+(source(*args[pos:pos+size]),)+args[pos+size:])).scale(
                parity_sign(sum(x.degree-1 for x in args[:pos])))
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
            out = out+b(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(
                parity_sign(sum(x.degree-1 for x in args[:pos])))
    return out


def obstruction_cocycle_residual(args):
    out = -obstruction(*args).d()
    for pos, a in enumerate(args):
        out = out-obstruction(*(args[:pos]+(a.d(),)+args[pos+1:])).scale(
            parity_sign(sum(x.degree-1 for x in args[:pos])))
    return out


def _word(n, word):
    if type(n) is not int or n < 0 or type(word) is not tuple:
        raise ValueError('finite ordered simplex and tuple word required')
    if any(type(i) is not int or not 0 <= i < len(basis(n)) for i in word):
        raise ValueError('homogeneous basis indexes required')


def _add(out, key, q):
    out[key] = out.get(key, Q(0))+q
    if not out[key]:
        del out[key]


def bar_map(n, tensor, inverse=False):
    _word(n, ())
    if type(tensor) is not dict or type(inverse) is not bool:
        raise ValueError('finite tensor dictionary and Boolean direction required')
    out, op = {}, inverse_f if inverse else f
    for word, q in tensor.items():
        _word(n, word)
        q = p.rational(q)
        if not word:
            _add(out, (), q)
            continue
        args = tuple(basis(n)[i] for i in word)
        for cuts in compositions(len(word)):
            for choices in product(*(components(a) for a in blocks(args, cuts, op))):
                coefficient = q
                for _, x in choices:
                    coefficient *= x
                _add(out, tuple(i for i, _ in choices), coefficient)
    return out


def bar_differential(n, tensor, kind):
    _word(n, ())
    if type(tensor) is not dict:
        raise ValueError('finite tensor dictionary required')
    if kind not in ('aw', 'whitney'):
        raise ValueError('explicit product kind required')
    out, op = {}, aw_b if kind == 'aw' else b
    for word, q in tensor.items():
        _word(n, word)
        q = p.rational(q)
        args = tuple(basis(n)[i] for i in word)
        for size in range(1, len(word)+1):
            for pos in range(len(word)-size+1):
                sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
                for index, x in components(op(*args[pos:pos+size])):
                    _add(out, word[:pos]+(index,)+word[pos+size:], q*sign*x)
    return out


def adic_jet(n, coefficients, precision, inverse=False):
    """F modulo h^precision: each coefficient is a FINITE word dictionary."""
    _word(n, ())
    if type(precision) is not int or not 1 <= precision <= 32:
        raise ValueError('explicit adic precision 1..32 required')
    if type(coefficients) is not list or len(coefficients) != precision or any(type(x) is not dict for x in coefficients):
        raise ValueError('one finite word dictionary for each coefficient below precision')
    return [bar_map(n, value, inverse) for value in coefficients]


def service(value):
    fields = {'dimension', 'inputs', 'direction', 'arity_cap', 'dimension_cap', 'receiver'}
    if type(value) is not dict or set(value) != fields:
        raise ValueError('exact ordered simplex comparison fields required')
    n, cap, dc = value['dimension'], value['arity_cap'], value['dimension_cap']
    if type(dc) is not int or not 0 <= dc <= 4 or type(n) is not int or not 0 <= n <= dc:
        raise ValueError('operator dimension cap 0..4 required')
    if type(cap) is not int or not 1 <= cap <= 6 or type(value['inputs']) is not list or not 1 <= len(value['inputs']) <= cap:
        raise ValueError('operator arity cap 1..6 required')
    if value['receiver'] != 'finite-ordered-rational-simplex' or value['direction'] not in ('whitney-to-aw', 'aw-to-whitney'):
        raise ValueError('native rational receiver and comparison direction required')
    args = []
    for row in value['inputs']:
        if type(row) is not dict or set(row) != {'degree', 'values'} or type(row['degree']) is not int or not 0 <= row['degree'] <= n or type(row['values']) is not list:
            raise ValueError('literal homogeneous cochain required')
        a = Cochain(n, row['degree'], tuple(row['values']))
        if any(abs(x.numerator) > 10**6 or x.denominator > 10**6 for x in a.values):
            raise ValueError('rational coefficient size bound exceeded')
        args.append(a)
    args = tuple(args)
    inverse = value['direction'] == 'aw-to-whitney'
    result = (inverse_f if inverse else f)(*args)
    if not morphism_residual(args, inverse).is_zero():
        raise AssertionError('native comparison equation failed')
    return {'schema': 'Theory296OrderedSimplexComparison-v1', 'coefficient': 'Q',
            'dimension': n, 'arity': len(args), 'degree': result.degree, 'values': list(map(str, result.values)),
            'morphism_residual_zero': True, 'dimension_cap': dc, 'arity_cap': cap,
            'mathematical_dimension_bound': None, 'mathematical_arity_bound': None,
            'naturality': 'increasing face inclusions', 'naive_word_product_completion': False,
            'completion': 'coefficient-adic restricted product after adjoining h',
            'geometric_partial_cochains': False, 'strict_magma_transport': False, 'automatic_promotions': 0}


def glue_outputs(facets, outputs):
    """Exact compatible values on a finite labelled ordered complex, mixed dimensions allowed."""
    if not facets or len(facets) != len(outputs) or len({a.degree for a in outputs}) != 1:
        raise ValueError('nonempty labelled facets and homogeneous outputs required')
    result = {}
    for face, a in zip(facets, outputs):
        if type(face) is not tuple or not face or tuple(sorted(set(face))) != face or a.n != len(face)-1:
            raise ValueError('increasing labelled facet with matching dimension required')
        for sigma, q in zip(simplices(a.n, a.degree), a.values):
            native = tuple(face[j] for j in sigma)
            if native in result and result[native] != q:
                raise ValueError('common-face mismatch')
            result[native] = q
    return result


def build_report(progress=None):
    from itertools import combinations
    notify = progress or (lambda _: None)
    report = {'schema': 'Theory296HigherSimplexValidation-v1', 'automatic_promotions': 0,
              'finite_checks_are_not_quantified_proof': True, 'coefficient': 'Q',
              'mathematical_dimension_bound': None, 'mathematical_arity_bound': None}
    cone_count = 0
    for n in range(7):
        for a in basis(n):
            assert cone_homotopy(a).d()+cone_homotopy(a.d()) == normalized(a)
            assert cone_homotopy(cone_homotopy(a)).is_zero()
            cone_count += 1
    report['cone_basis_checks_dimensions_0_to_6'] = cone_count
    form_count, face_count = 0, 0
    for n in (3, 4):
        powers = [(0,)*n, (1,)+(0,)*(n-1), (2,)+(0,)*(n-1)]
        for power in powers:
            for degree in range(n+1):
                for wedge in combinations(range(n), degree):
                    a = p.monomial_form(n, power, wedge)
                    h = homotopy(a)
                    assert raw_dupont(a).d()+raw_dupont(a.d()) == polynomial_q(a)
                    assert h.d()+homotopy(a.d()) == polynomial_q(a)
                    assert homotopy(h).is_zero() and integrate(h).is_zero()
                    assert integrate(a.d()) == integrate(a).d()
                    form_count += 1
                    for face in simplices(n, n-1):
                        assert form_pullback(h, face) == homotopy(form_pullback(a, face))
                        face_count += 1
        for a in basis(n):
            assert integrate(p.whitney(a)) == a
            assert homotopy(p.whitney(a)).is_zero()
            assert p.whitney(a).d() == p.whitney(a.d())
    report['polynomial_contraction_monomials'] = form_count
    report['polynomial_face_checks'] = face_count
    notify(('polynomial', form_count, face_count))
    report['complete_bases'] = {}
    for n, arity in ((3, 2), (3, 3), (4, 2)):
        count, faces, nonzero = 0, 0, 0
        witness = None
        for args in product(basis(n), repeat=arity):
            assert coderivation_residual(args).is_zero()
            for inverse in (False, True):
                assert morphism_residual(args, inverse).is_zero()
                assert composition_residual(args, inverse).is_zero()
                op = inverse_f if inverse else f
                value = op(*args)
                for face in simplices(n, n-1):
                    assert pullback(value, face) == op(*(pullback(a, face) for a in args))
                    faces += 1
            value = f(*args)
            if not value.is_zero():
                nonzero += 1
                if witness is None and value.degree == n:
                    witness = {'basis_indices': [basis(n).index(a) for a in args],
                               'f_values': list(map(str, value.values))}
            count += 1
        report['complete_bases'][f'{n}:{arity}'] = {
            'basis_tuples': count, 'directed_morphism_checks': 2*count,
            'directed_inverse_checks': 2*count, 'face_checks': faces,
            'nonzero_f_tuples': nonzero, 'top_witness': witness}
        notify(('complete_basis', n, arity, count))
    # Higher-arity top outputs and dense rational inputs, not an exhaustive census.
    e = basis(3)
    fixtures = [(e[4], e[4], e[4], e[-1]), (e[4], e[5], e[10], e[10]),
                (Cochain(3, 0, (Q(1, 3), Q(2, 5), -1, 0)),
                 Cochain(3, 1, (1, 0, Q(-1, 2), 0, 1, 0)),
                 Cochain(3, 2, (1, Q(1, 7), -1, 0)), Cochain(3, 3, (Q(2, 3),)))]
    for args in fixtures:
        assert coderivation_residual(args).is_zero()
        assert obstruction_cocycle_residual(args).is_zero()
        for reverse in (False, True):
            assert morphism_residual(args, reverse).is_zero()
            assert composition_residual(args, reverse).is_zero()
    report['tetrahedron_arity4_fixtures'] = len(fixtures)
    unit_count = 0
    for n in (3, 4):
        unit, edge, top = Cochain(n, 0, (1,)*(n+1)), basis(n)[n+1], basis(n)[-1]
        for arity in (2, 3, 4):
            for pos in range(arity):
                args = [top]+[edge]*(arity-1)
                args[pos] = unit
                for op in (f, inverse_f):
                    assert op(*args).is_zero()
                    unit_count += 1
    report['strict_unit_checks'] = unit_count
    # Full coefficient-adic jets: finite support PER h-coefficient, no uniform word bound.
    precision = 9
    jet = [{(): Q(1)}]+[{(2,)*j: Q(1)} for j in range(1, precision)]
    forward, backward = adic_jet(1, jet, precision), adic_jet(1, jet, precision, True)
    assert adic_jet(1, forward, precision, True) == jet
    assert adic_jet(1, backward, precision) == jet
    for j in range(1, precision):
        assert forward[j][(2,)] == Q(1, factorial(j))
        assert backward[j][(2,)] == Q((-1)**(j+1), j)
    # Exact coefficientwise chain, inverse and coalgebra identities at new dimensions.
    bar_count = 0
    for n, words in ((3, [(), (4, 14), (0, 4, 14), (4, 4, 14)]), (4, [(), (5, 30)])):
        for word in words:
            value = {word: Q(1)}
            for reverse in (False, True):
                source, target = ('aw', 'whitney') if reverse else ('whitney', 'aw')
                mapped = bar_map(n, value, reverse)
                assert bar_map(n, mapped, not reverse) == value
                assert bar_differential(n, mapped, target) == bar_map(n, bar_differential(n, value, source), reverse)
                left = old.deconcatenate(mapped)
                right = {}
                for (a, z), coefficient in old.deconcatenate(value).items():
                    for u, q in bar_map(n, {a: Q(1)}, reverse).items():
                        for v, r in bar_map(n, {z: Q(1)}, reverse).items():
                            _add(right, (u, v), coefficient*q*r)
                assert left == right
                bar_count += 1
    report['directed_bar_word_checks'] = bar_count
    report['adic'] = {'precision': precision, 'two_sided_inverse': True,
                      'interval_forward_linear_coefficients': [str(forward[j][(2,)]) for j in range(1, precision)],
                      'interval_inverse_linear_coefficients': [str(backward[j][(2,)]) for j in range(1, precision)],
                      'original_operations_rescaled': False, 'full_unrestricted_product_admitted': False}
    u = basis(1)[2]
    assert pullback(f(u, u), (1, 0)) != f(pullback(u, (1, 0)), pullback(u, (1, 0)))
    assert not morphism_residual((basis(3)[0], basis(3)[4]), omit_highest=True).is_zero()
    report['hostiles'] = {'opposite_orientation_rejected': True, 'zero_binary_extension_rejected': True,
                          'constant_coefficient_infinite_word_family': 'not a member of the adic restricted product',
                          'specialization_h_equals_1': 'not continuous or defined on arbitrary formal series'}
    return report
