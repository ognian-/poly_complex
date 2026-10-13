"""Bounded rigorous evaluation of the actual interleaved AF spectral zeta.

Written meromorphic continuation and the actual labelled receiver are separate
required evidence. This candidate service is not yet admitted to public search.
"""
from sage.all import QQ, RealBallField, ComplexBallField, RealIntervalField
from math import comb
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
ACTUAL = 'campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json'
ACTUAL_SHA = '7f79423e1e46405302ffd228a5d456087583801a11ca5ca95d4d75f474c93063'


def exact_rational(value):
    if type(value) is not str or len(value) > 96 or re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?', value) is None:
        raise ValueError('Bounded exact rational string required')
    return QQ(value)


def tail_bound(J):
    # |s| <=9, both shifts delta/a <=3/13, a^(-Re s)<=46/5.
    # Each denominator has absolute value >=1/2 for j>=J>=12.
    r = QQ(3)/13
    q = r*(J+9)/(J+1)
    return QQ(419004)*35*2*QQ(46)/5*comb(J+8,8)*r**J/(1-q)


def evaluate(payload):
    required = {'schema','receiver','trace','s','absolute_bits','mode'}
    if type(payload) is not dict or set(payload) != required:
        raise ValueError('Exact request fields required')
    if payload['schema'] != 'Theory396ShiftedAFZetaRequest-v1' or payload['receiver'] != 'actual-labelled-interleaved-PF-AF':
        raise ValueError('Wrong schema or actual receiver')
    if payload['trace'] != 'Hilbert-space-minus-kernel':
        raise ValueError('Hilbert heat trace cannot be replaced by normalized PF state')
    if payload['mode'] not in ('zeta','heat-mellin'):
        raise ValueError('Unknown output mode')
    if type(payload['s']) is not dict or set(payload['s']) != {'real','imag'}:
        raise ValueError('Exact complex argument fields required')
    re_s, im_s = [exact_rational(payload['s'][k]) for k in ('real','imag')]
    bits = payload['absolute_bits']
    if type(bits) is not int or not 24 <= bits <= 80:
        raise ValueError('Absolute precision budget24..80 required')
    if not -1 <= re_s <= 4 or not abs(im_s) <= 8:
        raise ValueError('Compact domain Re(s) in[-1,4], |Im(s)|<=8 required')
    raw = (ROOT/ACTUAL).read_bytes()
    if sha256(raw).hexdigest() != ACTUAL_SHA:
        raise ValueError('Actual labelled receiver evidence changed')
    prec = 384
    C, R, I = ComplexBallField(prec), RealBallField(prec), RealIntervalField(prec)
    s = C(re_s,im_s)
    J = 12
    while J <= 192 and tail_bound(J) > QQ(2)**(-bits-80):
        J += 1
    if J > 192:
        raise ValueError('Finite series budget exhausted')
    denominators = [1+(-((2-s-j)*C(6).log()).exp()) for j in range(J)]
    if any(x.contains_zero() for x in denominators):
        raise ValueError('Pole or unresolved denominator; removable real points also excluded by this evaluator')
    value = C(314568)*(-s*C(4).log()).exp()
    for a, multiplicity in ((QQ(26)/5,3),(QQ(46)/5,32)):
        coefficient, total = C(1), C(0)
        ratio = (QQ(6)/5)/a
        for j in range(J):
            total += coefficient / denominators[j]
            coefficient *= (s+j)*ratio/(j+1)
        value += 419004*multiplicity*(-s*C(a).log()).exp()*total
    error = tail_bound(J)
    value = C(value.real().add_error(R(error)), value.imag().add_error(R(error)))
    if payload['mode'] == 'heat-mellin':
        value *= s.gamma()
    if not value.real().is_finite() or not value.imag().is_finite():
        raise ValueError('Nonfinite meromorphic value within declared resource guard')
    widths = [I(part).absolute_diameter() for part in (value.real(),value.imag())]
    if max(widths) >= QQ(2)**(-bits):
        raise ValueError('Requested absolute enclosure not resolved in fixed working precision')
    def interval(part):
        a = I(part)
        return [str(a.lower().exact_rational()), str(a.upper().exact_rational())]
    return dict(schema='Theory396ShiftedAFZetaCheckedValue-v1',
                actual_receiver=dict(path=ACTUAL,bytes=len(raw),sha256=ACTUAL_SHA),
                argument={k:str(v) for k,v in zip(('real','imag'),(re_s,im_s))},
                mode=payload['mode'],kernel_dimension=104436,
                base_positive_multiplicity=314568,base_positive_eigenvalue=4,
                tail_base_dimension=419004,tail_growth=36,eigenvalue_scale=6,
                trace=payload['trace'],series_terms=J,working_bits=prec,
                requested_absolute_bits=bits,absolute_zeta_tail_bound=str(error),
                real_interval=interval(value.real()),imag_interval=interval(value.imag()),
                value_ball=str(value),certified_width_below_requested=True,
                integral_representation_domain='Re(s)>2; elsewhere this is meromorphic continuation',
                service_excludes_removable_real_denominator_points=True,
                authority='Rigorous ball evaluation with written exact tail majorant on the fixed actual spectrum',
                native_composition=False,automatic_promotions=0)


def request(re_s,im_s,mode='zeta'):
    return dict(schema='Theory396ShiftedAFZetaRequest-v1',
                receiver='actual-labelled-interleaved-PF-AF',trace='Hilbert-space-minus-kernel',
                s=dict(real=str(re_s),imag=str(im_s)),absolute_bits=60,mode=mode)


def research_probe():
    inputs = [request(3,0),request(3,1),request(-1,1),
              request(2,'175337/50000'),request(3,1,'heat-mellin')]
    outputs = [evaluate(p) for p in inputs]
    # Independent direct spectrum sum in its convergent half-plane.
    C, R, I = ComplexBallField(384),RealBallField(384),RealIntervalField(384)
    independent=[]
    for p, result in zip(inputs[:2],outputs[:2]):
        s=C(QQ(p['s']['real']),QQ(p['s']['imag']));N=72
        value=314568*(-s*C(4).log()).exp()
        for n in range(N):
            for coefficient,mult in ((26,3),(46,32)):
                eigenvalue=QQ(coefficient*6**n-6)/5
                value+=419004*mult*36**n*(-s*C(eigenvalue).log()).exp()
        remainder=QQ(419004)*(QQ(3)/4**3+QQ(32)/8**3)*QQ(6)**(-N)/(1-QQ(1)/6)
        value=C(value.real().add_error(R(remainder)),value.imag().add_error(R(remainder)))
        for part,key in ((value.real(),'real_interval'),(value.imag(),'imag_interval')):
            bounds=result[key]
            assert I(part).overlaps(I(QQ(bounds[0]),QQ(bounds[1])))
        independent.append(dict(argument=p['s'],spectrum_terms=N,tail_bound=str(remainder),overlap=True))
    hostile=[]
    bad=[request(2,0),request(0,0),request(5,0),request(3,0)]
    bad[-1]['trace']='normalized-PF-state'
    for p in bad:
        try:evaluate(p)
        except ValueError as exc:hostile.append(dict(input=p,rejected=str(exc)))
        else:raise AssertionError('Hostile request accepted')
    result=dict(schema='Theory396ShiftedAFZetaProbe-v1',inputs=inputs,outputs=outputs,
                independent_direct_spectrum=independent,hostile=hostile,
                automatic_promotions=0,native_composition=False)
    (D/'shifted-af-zeta-probe-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('PASS5 rigorous changed values,2 independent spectrum sums,4 guard controls')


if __name__ == '__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input');args=ap.parse_args()
    if args.input:
        print(json.dumps(evaluate(json.loads(Path(args.input).read_bytes())),indent=2,sort_keys=True))
    else:
        research_probe()
