#!/usr/bin/env python3
"""New bounded exact receiver checks. No search, atlas, source or global writes."""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as S

HERE = Path(__file__).resolve().parent


def metric_lower(r, q):
    r, q = F(r), F(q)
    if not 0 < r < F(1, 3) or q <= 0:
        raise ValueError('Original radius0<r<1/3 and positive affine-deck q required')
    c2 = 3*r*r/(1-3*r)**2
    d = 1+c2/2
    return dict(r=str(r), q=str(q), C_squared=str(c2), D=str(d),
        rational_lower_lambda=str(9/d**2),
        sharp_lower_formula='9/[D sqrt(1+C_squared)]',
        exact_branch_regime=q*q*d*d*(1+c2) <= 9,
        old_branch_regime=q*d*(1+c2) <= 3,
        automatic_promotions=0,
        authority='Exact rational guard arithmetic; analytic spectral proof separate')


def faithful_order(delta, M):
    delta, M = F(delta), F(M)
    if not 0 < delta <= 1 or M < 1:
        raise ValueError('Explicit changed reference mixture0<delta<=1 and M>=1 required')
    return dict(lower=str(delta), upper=str(delta+(1-delta)*M),
        fixed_expectation='all81 original displacement coefficients retained',
        changed_producer='delta-reference mixture', automatic_promotions=0)


def rate_class(u):
    u=F(u)
    if u<=0:
        raise ValueError('Original positive u required')
    return dict(u=str(u), positive_exponential_rate=u<=2,
        all_u_positive_law=True, signed_cut_available=True,
        authority='Exact parameter classification backed by separate sharp endpoint proof')


def partial_transpose(x, d=3):
    out=S.zeros(d*d)
    for i in range(d):
        for j in range(d):
            for k in range(d):
                for l in range(d):
                    out[i*d+l,k*d+j]=x[i*d+j,k*d+l]
    return out


def entangled_control(delta=F(1,2)):
    delta=F(delta)
    if not 0<delta<F(3,4):
        raise ValueError('Faithful entangled example requires0<delta<3/4')
    q=S.Rational(delta.numerator,delta.denominator)
    u=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    p0=S.diag(1,0,0)
    units={(i,j):u**i*p0*u**(-j) for i in range(3) for j in range(3)}
    e=lambda x:sum((u**k*x*u**(-k) for k in range(3)),S.zeros(3))/3
    assert all(e(units[i,j])==u**(i-j)/3 for i in range(3) for j in range(3))
    vec=S.zeros(9,1)
    for i in range(3):vec[3*i+i]=1
    bell=vec*vec.T/3
    rho=q*S.eye(9)+(1-q)*9*bell
    u9=S.kronecker_product(u,S.eye(3))
    erho=sum((u9**k*rho*u9**(-k) for k in range(3)),S.zeros(9))/3
    diff=3*erho-rho
    assert all(v>=0 for v in diff.eigenvals())
    assert S.trace(rho)/9==1
    eig=partial_transpose(rho).eigenvals()
    assert min(eig)==4*q-3<0
    return dict(delta=str(delta), normalized_trace=str(S.trace(rho)/9),
        lower_eigenvalue=str(min(rho.eigenvals())),
        partial_transpose_eigenvalues={str(k):v for k,v in eig.items()},
        order_difference_eigenvalues={str(k):v for k,v in diff.eigenvals().items()},
        pure_Bell_expectation_rank=int((erho-q*S.eye(9)).rank()),
        exact_native_matrix_unit_expectation=True, entangled=True,
        complete_order_constant='3', automatic_promotions=0,
        authority='Exact rational actual crossed-M3 restriction; no unrestricted entangled claim')


def main():
    goals=json.loads((HERE/'independent-goals-freeze-v1.json').read_text())['expected']
    lower=metric_lower('1/8','13/5')
    assert lower['C_squared']==goals['C_squared']
    assert lower['D']==goals['D']
    assert lower['rational_lower_lambda']==goals['rational_lower_lambda']
    assert lower['exact_branch_regime']==goals['new_squared_branch_q_test']
    assert lower['old_branch_regime']==goals['old_branch_q_test']
    entangled=entangled_control()
    assert entangled['pure_Bell_expectation_rank']==goals['actual_M3_E_Bell_rank']
    assert entangled['lower_eigenvalue']==goals['rho_delta_lower']
    assert goals['partial_transpose_negative_eigenvalue'] in entangled['partial_transpose_eigenvalues']
    cases=[rate_class(x) for x in ('1','2','4')]
    for row in cases:assert row['positive_exponential_rate']==goals['positive_rate_u'+row['u']]
    hard=[]
    for tag,call in [('radius0',lambda:metric_lower('0','1')),
            ('criticalradius',lambda:metric_lower('1/3','1')),
            ('deckq0',lambda:metric_lower('1/8','0')),
            ('delta0',lambda:faithful_order('0','3')),
            ('entangleddelta1',lambda:entangled_control('1')),
            ('clocku0',lambda:rate_class('0'))]:
        try:call()
        except ValueError:hard.append(tag)
        else:raise AssertionError('Hostile accepted: '+tag)
    out=dict(schema='Theory368ExactClockReceiverReceipt-v1',status='PASS',
        automatic_promotions=0,metric_lower=lower,rate_cases=cases,
        faithful_mixture=faithful_order('1/2','3'),entangled=entangled,
        hostile_rejections=hard,broad_parent_closures=0,
        independent_goal='independent-goals-freeze-v1.json')
    with (HERE/'exact-receiver-receipt-v1.json').open('x') as f:
        json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS new rank-two lower spectral guard, sharp u2 rate endpoint and actual entangled-M3 order hostile')


if __name__=='__main__':main()
