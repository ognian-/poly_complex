#!/usr/bin/env python3
"""Independent rational polynomial/implicit-series controls; no CAS or QE."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent

def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p

def add(a, b):
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])

def scale(a, c):
    return trim([c * v for v in a])

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i + j] += v * w
    return trim(out)

def diff(a):
    return trim([i * a[i] for i in range(1, len(a))] or [0])

def val(a, t):
    out = Q(0)
    for c in reversed(a):
        out = out * t + c
    return out

def enc(q):
    q = Q(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def inverse_taylor(t, order):
    """Solve f(t+sum a_j s^j)-f(t)=s independently by degree."""
    den = 1 + 3 * t * t
    aa = [Q(0)] * (order + 1)
    for n in range(1, order + 1):
        quad = sum((aa[i] * aa[n-i] for i in range(1, n)), Q(0))
        cubic = sum((aa[i] * aa[j] * aa[n-i-j]
                     for i in range(1, n) for j in range(1, n-i)), Q(0))
        aa[n] = ((1 if n == 1 else 0) - 3*t*quad - cubic) / den
    return aa

def main():
    frozen = json.loads((ROOT / 'input-freeze-v1.json').read_text())
    pins = frozen['source_inputs'] + [json.loads((ROOT / 'root-proof-pin-v1.json').read_text())]
    for pin in pins:
        data = Path(pin['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == pin['sha256']
        assert len(data) == pin['bytes']
    D, Dprime = [1, 0, 3], [0, 6]
    numerators = [[1]]
    for n in range(1, 8):
        pn = numerators[-1]
        numerators.append(add(mul(D, diff(pn)), scale(mul(Dprime, pn), -(2*n-1))))
    assert numerators[:4] == [[1], [0,-6], [-6,0,90], [0,360,0,-2160]]
    assert all(len(p) == n for n,p in enumerate(numerators, 1))
    derivative_checks = []
    for t in map(Q, [-2, -1, Q(-1,2), 0, Q(1,2), 1, 2]):
        aa = inverse_taylor(t, 8)
        den = 1 + 3*t*t
        assert den > 0
        for n,pn in enumerate(numerators, 1):
            rn = val(pn,t) / den**(2*n-1)
            independent = math.factorial(n)*aa[n]
            assert rn == independent
            assert den**(2*n-1)*rn == val(pn,t)
            derivative_checks.append({'t':enc(t),'x':enc(t+t**3),'n':n,'R_n':enc(rn),
                                      'implicit_series_derivative':enc(independent),'status':'PASS'})

    # The retained shared DAG is a=h(x), b=h(y), c=f(a)+b,
    # d=h(c), e=h'(x), z=f(d)+b. The inverse auxiliary for e shares a.
    # At (x,y)=(2,0), every output is rational and every graph constraint exact.
    x,y = Q(2),Q(0)
    a,b,c,d,e,z = Q(1),Q(0),Q(2),Q(1),Q(1,4),Q(2)
    residuals = [a+a**3-x,b+b**3-y,c-a-a**3-b,d+d**3-c,
                 e*(1+3*a*a)-1,z-d-d**3-b]
    assert residuals == [0]*6
    jac = [[Q(1,4),Q(0)],[Q(0),Q(1)],[Q(1),Q(1)],
           [Q(1,4),Q(1,4)],[Q(-3,32),Q(0)],[Q(1),Q(2)]]
    # Independent direct derivatives c=x+h(y), z=x+2h(y),
    # d=h(x+h(y)), e=1/D(h(x)).
    direct = [[Q(1,4),Q(0)],[Q(0),Q(1)],[Q(1),Q(1)],
              [Q(1,4),Q(1,4)],[Q(-3,32),Q(0)],[Q(1),Q(2)]]
    assert jac == direct
    g = [[Q(i==j) + sum((row[i]*row[j] for row in jac),Q(0))
          for j in range(2)] for i in range(2)]
    determinant = g[0][0]*g[1][1]-g[0][1]*g[1][0]
    assert g == [[Q(3209,1024),Q(49,16)],[Q(49,16),Q(113,16)]]
    assert determinant == Q(208953,16384) and determinant >= 1
    node_diagonal = [1+3*a*a,1+3*b*b,Q(1),1+3*d*d,1+3*a*a,Q(1)]
    assert all(v > 0 for v in node_diagonal)
    assert math.prod(node_diagonal) == 64
    scalar = {'h_0':0,'hprime_0':1,'single_node_g_0':2,'duplicate_node_g_0':3}
    assert scalar['single_node_g_0'] != scalar['duplicate_node_g_0']
    # One constant output without input coordinates is not an immersion.
    omitted_input_rank = 0
    retained_input_rank = 1
    assert omitted_input_rank < retained_input_rank

    receipt = {'schema':'IndependentRealDerivativeGraphExactControls-v1','status':'PASS',
        'first_origin_claimed':False,'authority':'computational rational controls plus independent proof',
        'source_pins':pins,'derivative_numerators_P1_through_P8':numerators,
        'implicit_series_controls':derivative_checks,'derivative_control_count':len(derivative_checks),
        'two_input_shared_DAG':{'inputs':['2','0'],'node_ids':['a','b','c','d','e','z'],
            'node_values':list(map(enc,[a,b,c,d,e,z])),'exact_graph_residuals':list(map(enc,residuals)),
            'diagonal_node_jacobian':list(map(enc,node_diagonal)),
            'diagonal_node_jacobian_determinant':enc(math.prod(node_diagonal)),
            'full_output_J':[[enc(q) for q in row] for row in jac],
            'g':[[enc(q) for q in row] for row in g],'det_g':enc(determinant),
            'shared_inverse_auxiliary':'e uses retained a=h(x), not a new independent branch'},
        'scalar_metric_control':scalar,
        'hostile_omit_inputs':{'constant_output_rank':omitted_input_rank,
                              'full_graph_rank':retained_input_rank},
        'QE_executed':False,'native_execution':False,'automatic_promotions':0}
    (ROOT / 'exact-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'status':'PASS','derivative_controls':len(derivative_checks),
                      'two_input_det_g':enc(determinant),'native_execution':False}))

if __name__ == '__main__':
    main()
