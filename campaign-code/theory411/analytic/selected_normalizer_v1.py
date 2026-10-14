"""Certified original-clock incomplete-Gamma normalizer at noninteger shape.

The contour is on Re(s)=-1/8 for the gamma survival transform, and the
original clock is evaluated only at -s in the right half-plane.
"""
from sage.all import QQ, RealBallField, ComplexBallField, NaN
from pathlib import Path
import json, re, sys

R = RealBallField(200)
C = ComplexBallField(200)
ii = C.gen(0)

def rat(x):
    if type(x) is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?', x):
        raise ValueError('canonical rational string required')
    q = QQ(x)
    if str(q) != x or abs(q.numerator()) > 10**8 or q.denominator() > 10**8:
        raise ValueError('canonical rational size guard')
    return q

def psi(s, analytic=False):
    if analytic and not s.real() > 0:
        return C(NaN)
    z = (C(QQ(3)/4)*s).sqrt()
    return z.log(analytic=analytic) + R.euler_constant() - z.cos()*z.Ci() - z.sin()*(z.Si()-C.pi()/2)

def evaluate(req):
    if set(req) != {'schema', 'receiver', 'u', 'a', 'absolute_error'} or req['schema'] != 'Theory411SelectedNormalizerRequest-v1' or req['receiver'] != 'original-k1-r2-clock':
        raise ValueError('exact selected-normalizer schema and original receiver required')
    u, a, eps = map(rat, [req['u'], req['a'], req['absolute_error']])
    if not 2 <= u <= 12 or not 0 < a <= 8 or not QQ(1)/10**7 <= eps <= QQ(1)/100:
        raise ValueError('bounded request guard: 2<=u<=12, 0<a<=8, 1e-7<=error<=1e-2')
    c = QQ(1)/8
    m = u/2
    K = R(QQ(4)/3)**m * (-u*R.euler_constant()).exp()
    def tail(t):
        return K*(R(t)**(-m)/m + R(t)**(-m-a)/(m+a))/R.pi()
    T = QQ(8)
    while tail(T).upper() > eps/4:
        T *= 2
        if T > 4096:
            raise ValueError('finite tail work budget exhausted')
    calls = [0]
    def integrand(t, analytic):
        calls[0] += 1
        s = -C(c) + ii*t
        if analytic and (not (-s).real() > 0 or not (1+s).real() > 0 or s.contains_zero()):
            return C(NaN)
        qhat = (1 - (-a*(1+s).log(analytic=analytic)).exp())/s
        return qhat * (-u*psi(-s, analytic)).exp()
    val = C(0)
    for tick in range(8*int(T)):
        start = QQ(tick)/8
        val += C.integral(integrand, start, start+QQ(1)/8,
                          abs_tol=QQ(1)/10**20, rel_tol=QQ(1)/10**25,
                          eval_limit=100000, depth_limit=60, use_heap=True)
    center = 1-val.real()/R.pi()
    bound = tail(T)
    ans = center + R(0, bound.upper())
    if not ans.is_finite() or ans.rad() > eps or not ans.lower() > 0 or not ans.upper() < 1:
        raise ValueError('quadrature/positivity certificate not obtained: '+str(ans))
    return dict(schema='Theory411SelectedNormalizerOutput-v1', status='PASS',
                request=req, value_ball=str(ans), central_integral_ball=str(center),
                tail_bound=str(bound), cutoff=str(T), abscissa=str(-c),
                quadrature_calls=calls[0], automatic_promotions=0,
                native_composable=False,
                scope='Actual original clock. The all-a and all-u>0 contour theorem is written; this bounded evaluator can reject valid parameters for finite work or positivity resolution.')

def unique(pairs):
    out = {}
    for key, val in pairs:
        if key in out:
            raise ValueError('duplicate key')
        out[key] = val
    return out

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('one request file required')
        p = Path(sys.argv[1])
        if p.stat().st_size > 4096:
            raise ValueError('request too large')
        print(json.dumps(evaluate(json.loads(p.read_text(), object_pairs_hook=unique)), indent=2))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps(dict(status='REJECT', reason=str(exc), automatic_promotions=0)))
        sys.exit(2)
