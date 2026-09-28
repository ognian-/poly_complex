"""Independent sparse-bar and symbolic-polynomial review probes.

Only frozen Theory313 S,T tables are imported; the new Hom residual builder
and new path Form/tree implementation are not imported by this reviewer.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sympy as s

from theory313_hom import native_pair

ROOT = Path(__file__).resolve().parents[1]


def sparse_add(target, word, output, coefficient):
    key = (word, output)
    target[key] += coefficient


def compose_slot(outer, inner, slot, inner_degree, degrees):
    result = defaultdict(Q)
    for (word, output), coefficient in outer.items():
        for (inputs, inner_output), q in inner.items():
            if inner_output == word[slot]:
                sign = (-1)**(inner_degree*sum(degrees[j] for j in word[:slot]))
                sparse_add(result, word[:slot]+inputs+word[slot+1:], output,
                           coefficient*q*sign)
    return {key: q for key, q in result.items() if q}


def reconstruct_hom():
    data = native_pair()
    degrees = data['sdr'].degrees
    D = {((j,), i): q for j, col in enumerate(data['sdr'].differential)
         for i, q in enumerate(col) if q}
    bs, bt = data['bs'].entries, data['bt'].entries
    a, b, u, v = (data[name] for name in ('a', 'b', 'u', 'v'))
    assert all(out not in (a, b, u) for word, out in bs)
    assert {(word, out): q for (word, out), q in bt.items() if u in word} == {((u,b),v): -1}
    count = 0
    for scale, k in ((Q(2), Q(3)), (Q(-1,2), Q(0)), (Q(0), Q(5)),
                     (Q(1), Q(-7)), (Q(3,2), Q(-2,5))):
        f = {1: {((j,), j): scale**(degree+1)
                 for j, degree in enumerate(degrees) if j not in (u, v)}}
        f[1].update({((u,), u): k, ((v,), v): k})
        for n in range(2, 10):
            f[n] = {((a,a)+(b,)*(n-2), u): (-1)**(n-1)*scale**n,
                    ((u,)+(b,)*(n-1), u): (-1)**(n-1)*k*(scale-1)*scale**(n-2)}
        for n in range(1, 10):
            defect = defaultdict(Q)
            # Corestriction of B_T F: unary output differential plus every
            # ordered partition into two target blocks.
            for key, q in compose_slot(D, f[n], 0, 0, degrees).items():
                defect[key] += q
            for i in range(1, n):
                for (left, lo), cq in f[i].items():
                    for (right, ro), dq in f[n-i].items():
                        for (inputs, output), eq in bt.items():
                            if inputs == (lo, ro):
                                defect[(left+right, output)] += cq*dq*eq
            # Corestriction of F B_S: all unary and binary insertions.
            for slot in range(n):
                for key, q in compose_slot(f[n], D, slot, 1, degrees).items():
                    defect[key] -= q
            if n >= 2:
                for slot in range(n-1):
                    for key, q in compose_slot(f[n-1], bs, slot, 1, degrees).items():
                        defect[key] -= q
            assert not {key: q for key, q in defect.items() if q}, (scale, k, n)
            count += 1
    return {'direct_bar_equations': count, 'through_arity': 9,
            'scale_pairs': [['2','3'],['-1/2','0'],['0','5'],['1','-7'],['3/2','-2/5']],
            'all_positive_source_products_avoid_a_b_u': True,
            'only_target_u_product': 'b2(u,b)=-v'}


def reconstruct_path():
    t = s.symbols('t')
    def primitive(poly):
        return s.integrate(poly, (t, 0, t))
    def integral(poly):
        return s.integrate(poly, (t, 0, 1))
    monomial_checks = naturality_checks = 0
    example_values = []
    for phi in (t, t**2, 2*t-t**2, 3*t-2*t**2, t**3):
        h = lambda g: s.expand(primitive(g)-phi*integral(g))
        h0 = lambda g: s.expand(primitive(g)-t*integral(g))
        pull1 = lambda g: s.expand(g.subs(t, phi)*s.diff(phi,t))
        for power in range(13):
            g = t**power
            # Full zero- and one-form contraction identities.
            assert s.expand(h(s.diff(g,t))-(g-g.subs(t,0)-phi*(g.subs(t,1)-g.subs(t,0)))) == 0
            assert s.expand(s.diff(h(g),t)-(g-s.diff(phi,t)*integral(g))) == 0
            assert h(g).subs(t,0) == h(g).subs(t,1) == 0
            assert s.expand(h(pull1(g))-h0(g).subs(t,phi)) == 0
            assert integral(pull1(g)) == integral(g)
            assert s.expand(s.diff(g.subs(t,phi),t)-pull1(s.diff(g,t))) == 0
            monomial_checks += 2
            naturality_checks += 3
        # Compute b3(e0,u,u) directly from its two binary trees: the tree
        # with the first pair u,u vanishes since dt^2=0.
        lift2 = h((1-phi)*s.diff(phi,t))
        value = s.simplify(integral(lift2*s.diff(phi,t)))
        assert value == s.Rational(1,12)
        example_values.append({'phi': str(phi), 'b3_e0_u_u': str(value)})
    return {'polynomial_monomial_contraction_checks': monomial_checks,
            'polynomial_naturality_checks': naturality_checks,
            'polynomial_degree_bound': 12, 'direct_b3_tree_values': example_values,
            'coefficient_factor': 'x*x*1=x^2, so b3(x e0,x u,u)=x^2 u/12'}


if __name__ == '__main__':
    data = {'schema':'Theory315IndependentHomTransferReview-v1',
            'Hom': reconstruct_hom(), 'path': reconstruct_path(),
            'authority': 'independent bounded probes plus written all-arity and all-polynomial review',
            'automatic_promotions': 0}
    (ROOT/'theory315-review-hom-transfer.json').write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    print(json.dumps(data, sort_keys=True))
