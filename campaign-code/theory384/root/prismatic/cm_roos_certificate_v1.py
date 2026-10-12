"""Finite certificates for the actual CM Nygaard tower. No infinite-limit oracle."""
from fractions import Fraction
from pathlib import Path
import argparse
import json
import sys


def integer(x, lo, hi, name):
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError(name + ' must be an integer in the declared bounds')
    return x


def certificate(data):
    required = {'schema', 'curve', 'prime', 'frobenius', 'r', 'precision',
                'epsilon_valuation', 'forcing'}
    if type(data) is not dict or set(data) != required:
        raise ValueError('exact schema fields required')
    if data['schema'] != 'CMNygaardRoosInput-v1':
        raise ValueError('wrong schema')
    if data['curve'] != 'y^2=x^3-x' or type(data['prime']) is not int or data['prime'] != 3:
        raise ValueError('fixed actual elliptic receiver at3 required')
    if data['frobenius'] != 'inverse-Witt-i-to-minus-i':
        raise ValueError('inverse Witt twist required')
    r = integer(data['r'], 1, 32, 'r')
    n = integer(data['precision'], 1, 16, 'precision')
    epsilon = data['epsilon_valuation']
    if type(epsilon) is not list or len(epsilon) != 2:
        raise ValueError('epsilon must be an exact positive rational pair')
    epsilon = Fraction(integer(epsilon[0], 1, 10**6, 'epsilon numerator'),
                       integer(epsilon[1], 1, 10**6, 'epsilon denominator'))
    forcing = data['forcing']
    if type(forcing) is not list or not 2*n+1 <= len(forcing) <= 128:
        raise ValueError('forcing prefix length must be between2n+1 and128')
    modulus = 3**n
    ys = []
    for v in forcing:
        if type(v) is not list or len(v) != 4:
            raise ValueError('each vector has two Z/3^n[i] coordinates, four integer coefficients')
        ys.append(tuple(integer(x, -10**9, 10**9, 'coefficient') % modulus for x in v))

    def T(v):
        # v=(x0+x1*i,y0+y1*i), i^2=-1, inverse Frobenius conjugates i.
        return (3**r*v[2] % modulus, -3**r*v[3] % modulus,
                -3**(r-1)*v[0] % modulus, 3**(r-1)*v[1] % modulus)

    def add(u, v):
        return tuple((a+b) % modulus for a,b in zip(u,v))

    def scale(a, v):
        return tuple(a*x % modulus for x in v)

    # The two-step scalar has valuation2r-1; use the exact minimal even cutoff.
    pairs = (n + (2*r-1)-1)//(2*r-1)
    cutoff = 2*pairs
    count = len(ys)-cutoff
    xs = []
    for s in range(count+1):
        z = (0,0,0,0)
        for j in range(cutoff):
            v = ys[s+j]
            for _ in range(j):
                v = T(v)
            z = add(z,v)
        xs.append(z)
    # Independent reconstruction groups even/odd terms using T^2=-3^(2r-1).
    scalar = -3**(2*r-1)
    for s,z in enumerate(xs):
        alternate = (0,0,0,0)
        for j in range(pairs):
            alternate = add(alternate, scale(scalar**j, add(ys[s+2*j],T(ys[s+2*j+1]))))
        if z != alternate:
            raise ArithmeticError('even/odd reconstruction mismatch')
    for s in range(count):
        if add(xs[s],scale(-1,T(xs[s+1]))) != ys[s]:
            raise ArithmeticError('actual Roos equation failed')
    for basis in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]:
        z = basis
        for _ in range(cutoff):
            z = T(z)
        if any(z):
            raise ArithmeticError('tail cutoff not nilpotent')

    rows = []
    for row,alpha in enumerate([Fraction(12*r-3,8),Fraction(12*r-9,8)]):
        beta = Fraction(0)
        depth = 0
        while alpha-beta >= epsilon:
            beta += Fraction(r-((depth+row)%2),3**depth)
            depth += 1
            if depth > 64:
                raise ArithmeticError('declared epsilon did not reach tail bound')
        # Exact closed tail, independent of the accumulated prefix.
        e0 = r-((depth+row)%2)
        e1 = r-((depth+1+row)%2)
        tail = Fraction(9*e0+3*e1,8*3**depth)
        if beta+tail != alpha or not 0 < tail < epsilon:
            raise ArithmeticError('valuation tail certificate failed')
        rows.append(dict(row=row, alpha=str(alpha), depth=depth, beta=str(beta),
                         tail=str(tail), epsilon=str(epsilon),
                         inequality='beta+epsilon>alpha>=all later beta_s'))
    return dict(schema='CMNygaardRoosCertificate-v1',status='checked-finite-certificate',
        automatic_promotions=0,coefficient_ring=f'(Z/{modulus}Z)[i]/(i^2+1)',
        r=r,precision=n,tail_cutoff=cutoff,verified_roos_equations=count,
        solved_prefix=[list(x)for x in xs[:count]],valuation_rows=rows,
        independent_even_odd_reconstruction=True,
        authority='Finite specialized Roos equations and rational source-tail inequalities only.',
        infinite_limit_computed=False,solid_realization=False,native_ports=0,
        guards=['Actual fixed CM curve at3 and inverse Witt twist.',
                'Arbitrary infinite forcing extensions give the same displayed prefix modulo3^n, because T^cutoff=0.',
                'Source lim1, residue tensor and derived specialization require the separate written proof.',
                'Valuation tail arithmetic does not construct Ainf period coordinates or an infinite nested-coset witness.'])


def unique_pairs(pairs):
    out={}
    for k,v in pairs:
        if k in out:
            raise ValueError('duplicate JSON key')
        out[k]=v
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input')
    args=parser.parse_args()
    try:
        if args.input:
            with Path(args.input).open('rb') as stream:
                raw=stream.read(100001)
        else:
            raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000:
            raise ValueError('input exceeds100000 bytes')
        data=json.loads(raw,object_pairs_hook=unique_pairs)
        result=certificate(data)
    except (ValueError,TypeError,KeyError,OverflowError,ArithmeticError,RecursionError) as e:
        result=dict(schema='CMNygaardRoosCertificate-v1',status='guard-rejected',
                    reason=str(e),automatic_promotions=0)
    print(json.dumps(result,sort_keys=True,allow_nan=False))
    return 2 if result['status']=='guard-rejected' else 0


if __name__=='__main__':
    raise SystemExit(main())
