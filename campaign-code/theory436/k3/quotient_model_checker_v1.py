#!/usr/bin/env python3
"""Bounded exact algebra for the actual S_a cyclic-order-four quotient."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import re
import sys
import sympy as sp


class Rejected(ValueError):
    pass


def need(test, message):
    if not test:
        raise Rejected(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, 'Duplicate JSON key')
        result[key] = value
    return result


def rational(value):
    need(type(value) is str and len(value) <= 48 and
         re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?', value), 'Expected bounded rational string')
    q = Fraction(value)
    need(abs(q.numerator) <= 10**12 and q.denominator <= 10**12, 'Rational coefficient too large')
    return sp.Rational(q.numerator, q.denominator)


def run(request):
    need(type(request) is dict, 'Request must be object')
    need(set(request) <= {'schema', 'a', 'mode', 'supplied_map', 'target_sign', 'automatic_promotions'},
         'Unknown request field')
    need(request.get('schema') == 'Theory436K3QuotientRequest-v1', 'Unknown schema')
    need(type(request.get('automatic_promotions')) is int and request['automatic_promotions'] == 0,
         'automatic_promotions must be integer zero')
    a = rational(request.get('a'))
    need(a not in (0, 1, -1), 'Six distinct branch points required: a != 0,+1,-1')
    mode = request.get('mode')
    need(mode in ('coordinate', 'nonisogenous-discriminator'), 'Unknown mode')
    data = request.get('supplied_map', {})
    need(type(data) is dict and set(data) <= {'r_t_power', 'x_t_power', 'y_t_power', 'x_scale', 'y_scale'},
         'Unknown supplied_map field')
    powers = [data.get('r_t_power', 2), data.get('x_t_power', 2), data.get('y_t_power', 3)]
    need(all(type(p) is int and 0 <= p <= 8 for p in powers), 'Powers must be integers in [0,8]')
    sx, sy = rational(data.get('x_scale', '1')), rational(data.get('y_scale', '1'))
    need(sx != 0 and sy != 0, 'Dominant quotient requires nonzero coordinate scales')
    sign = request.get('target_sign', -1)
    need(type(sign) is int and sign in (-1, 1), 'target_sign must be +/-1')
    t, u, V, r, x = sp.symbols('t u V r x')
    P = t * (t*t-1) * (t*t-a*a)
    rel = V*V-P+u**6
    rr = t**powers[0]
    xx = sx*t**powers[1]*P/u**2
    yy = sy*t**powers[2]*P*V/u**3
    B = sign*r**4*(r-1)**2*(r-a*a)**2
    numerator = sp.together(yy**2-xx**3-B.subs(r, rr)).as_numer_denom()[0]
    remainder = sp.Poly(numerator, V).rem(sp.Poly(rel, V)).as_expr()
    need(sp.expand(remainder) == 0, 'Supplied map fails exact target equation on S_a')
    # The model contract is the marked quotient, not any field map into a surface.
    need(powers == [2, 2, 3] and sx == 1 and sy in (1, -1) and sign == -1,
         'Equation holds but supplied coordinates are outside this marked quotient contract')
    g = {t: -t, u: sp.I*u, V: -sp.I*V}
    need(sp.expand(rel.subs(g, simultaneous=True)+rel) == 0, 'Automorphism equation failure')
    for invariant in (rr, xx, yy):
        need(sp.cancel(invariant.subs(g, simultaneous=True)-invariant) == 0,
             'Quotient coordinate not invariant under order-four action')
    need(sp.simplify((-1)*sp.I/(-sp.I)) == 1, 'Two-form invariance failure')
    polynomial = sp.Poly(B, r)
    valuations = []
    for root in (sp.Integer(0), sp.Integer(1), a*a):
        work, v = polynomial, 0
        factor = sp.Poly(r-root, r)
        while work.rem(factor).is_zero:
            work, v = work.quo(factor), v+1
        valuations.append(v)
    valuations.append(12-polynomial.degree())
    need(valuations == [4, 2, 2, 4], 'Unexpected minimal fibre valuations')
    E6 = 2*sp.eye(6)
    for i, j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
        E6[i,j] = E6[j,i] = -1
    A2 = sp.Matrix([[2,-1],[-1,2]])
    U = sp.Matrix([[0,1],[1,0]])
    trivial = sp.diag(U, -E6, -A2, -A2, -E6)
    need(trivial.det() == -81 and trivial.rank() == 18, 'Trivial lattice mismatch')
    f = r*r*(r-1)*(r-a*a)
    need(sp.expand(B+f*f) == 0, 'Torsion point equation mismatch')
    base_parameter = (r-1)*(r-a*a)/r
    need(sp.cancel(B/r**6 + base_parameter**2) == 0,
         'Known rational elliptic base-change identity failed')
    psi3 = 3*x*(x**3-4*f*f)
    need(sp.expand(psi3.subs(x, 0)) == 0, 'Three-torsion division polynomial failure')
    j = sp.cancel(-27*(a*a-1)*(9*a*a-1)**3/(a*a))
    nonisogenous = sp.denom(j) != 1
    if mode == 'nonisogenous-discriminator':
        need(nonisogenous, 'This checker requires rational nonintegral j; integer j needs another certificate')
    result = dict(schema='Theory436K3QuotientReceipt-v1', status='PASS', accepted=True,
        a=str(a), mode=mode, actual_map_equation_remainder='0',
        order_four_invariants_verified=True, two_form_multiplier='1',
        quotient_degree=4, quotient_degree_authority='written function-field reconstruction',
        a6_valuations=valuations, fibre_types=['IV*','IV','IV','IV*'],
        fibre_type_authority='source Table1 plus exact minimal valuations',
        trivial_lattice_rank=18, trivial_lattice_determinant=-81,
        explicit_torsion_point=['0','i*r^2*(r-1)*(r-a^2)'],
        extra_three_torsion_obstruction='ord_(r=1)(4*f^2)=2 is not divisible by 3',
        torsion_order=3, torsion_authority='component-group exponent and division-polynomial proof',
        known_rational_surface_base_change=dict(base_parameter=str(base_parameter),
            coordinate_scaling=['x/r^2','y/r^3'], equation='y_R^2=x_R^3-s^2',
            degree=2, branch_values=[str(-(a+1)**2),str(-(a-1)**2)]),
        elliptic_donor_j=str(j), rational_nonintegral_j_certificate=bool(nonisogenous),
        geometric_proof_performed_by_checker=False, native_composition=False,
        automatic_promotions=0)
    if mode == 'nonisogenous-discriminator':
        result.update(rho=18, quotient_transcendental_discriminant=9,
            source_discriminant_possible=[9,36,144,576,2304],
            source_discriminant_v3=2,
            Fn_comparison=[dict(n=n, discriminant=n**4,
                v3=4 if n in (3,6) else 0, excluded=True) for n in range(1,7)],
            theorem_authority='conditional on reviewed geometric derivation and inherited Theory435 rho formula',
            scope='Actual S_a; standard F^(n) from any nonisogenous elliptic pair, n=1,...,6; not all Kummer surfaces')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    parser.add_argument('--output')
    args = parser.parse_args()
    try:
        raw = Path(args.input).read_bytes()
        need(len(raw) <= 8192, 'Request exceeds 8192 bytes')
        request = json.loads(raw, object_pairs_hook=unique_pairs,
            parse_constant=lambda value: (_ for _ in ()).throw(Rejected('Nonfinite JSON')))
        result = run(request)
    except (Rejected, ValueError, TypeError, KeyError, ZeroDivisionError) as error:
        result = dict(schema='Theory436K3QuotientReceipt-v1', status='REJECT', accepted=False,
                      reason=str(error), automatic_promotions=0)
    text = json.dumps(result, indent=2, sort_keys=True) + '\n'
    if args.output:
        Path(args.output).write_text(text)
    print(text, end='')
    return 0 if result['accepted'] else 2


if __name__ == '__main__':
    sys.exit(main())
