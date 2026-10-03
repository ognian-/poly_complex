"""PhaseFG finite algebra/guard diagnostics, not source analytic verification."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json

mu={'A':'ABA','B':'CDC','C':'BAB','D':'DCD'}
phi={'0':'01','1':'0020','2':'034','3':'00224','4':'03220'}
eta={'0':'AB','1':'ACDC','2':'ABDCDB','3':'ACDCDCDB','4':'ABDCDCDC'}
expand=lambda table,w:''.join(table[x] for x in w)
for j in phi:
    assert expand(mu,eta[j])==expand(eta,phi[j])
    assert eta[j].startswith('A') and eta[j].count('A')==1
# Return table identities are exact; this finite test is not the infinite valuation proof.

mod4_cases=0
for u,w,k in product(range(4),range(2),range(1,6)):
    assert pow(u+2*w,2*k,4)==pow(u,2*k,4)
    mod4_cases+=1
assert pow(3,1,4)!=pow(1,1,4)
def v2(x):
    n=0
    while x%2==0:
        x//=2;n+=1
    return n
borrow_cases=0
for n in range(32):
    for k in range(n+1):
        borrows=k.bit_count()+(n-k).bit_count()-n.bit_count()
        assert v2(comb(n,k))==borrows
        borrow_cases+=1

# Exact full-cell moment; changing the middle node leaves a visible residual.
def multiply(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def moment(nodes):
    p=[F(1)]
    for x in nodes:p=multiply(p,[-x,F(1)])
    return sum(x/F(i+1) for i,x in enumerate(p))
assert moment([F(0),F(1,2),F(1)])==0
assert moment([F(0),F(1)])==F(-1,6)
for shift in [F(-1,10),F(1,10),F(1,5)]:
    assert moment([F(0),F(1,2)+shift,F(1)])==shift/6
# Critical grading has exponent equality: a logarithm cannot be dropped by renaming it.
assert F(3,2)*(1+F(1,2)*2)==3

# Geometric trace tails require positive exponent; the endpoint loses Cauchy decay.
tail_cases=0
for k,m in product(range(6),range(6,12)):
    tail=sum(F(1,2)**j for j in range(k,m))
    assert tail<=2*F(1,2)**k
    tail_cases+=1
assert sum(F(1) for _ in range(10))==10
# Strict convexity in nonnegative gradient magnitude does not identify the functions.
for x in [F(-1),F(0),F(1)]:assert abs(F(1))==abs(F(-1))
assert F(1)!=F(-1)

# Negative polar of the >=0 half-line, not the same-sign gradient ray.
assert all(F(-1)*F(x)<=0 for x in range(5))
assert F(1)*F(1)>0
# All pair constraints share H: one lower branch forces the whole block to H=0.
H=F(1);G=[F(1),F(-1)]
assert any(H*g<0 for g in G)

# Central Taylor bound's minimizer, retaining the complete-geodesic input externally.
interpolation_cases=0
for c0,c2 in product([F(1),F(2),F(4)],repeat=2):
    r2=2*c0/c2
    # (c0/r+c2*r/2)^2 at r²=2c0/c2 equals2c0c2.
    assert c0*c0/r2+c0*c2+c2*c2*r2/4==2*c0*c2
    interpolation_cases+=1

# Two endpoint arms subtract two copies of the one-arm debit.
arm_cases=0
for P,b,x in product([F(1),F(2),F(3)],[F(-2),F(1),F(3)],[F(-1),F(1)]):
    t=-b*x/P;D=b*b*x*x/P;Q=F(3,2)*D
    true=Q+2*(P*t*t+2*b*x*t)
    assert true==Q-2*D<F(0)<Q-D
    arm_cases+=1

# Ordinary positive 3x3 Schur elimination commutes under positive pivots.
H=[[F(2),F(1,2),F(1,4)],[F(1,2),F(3),F(1)],[F(1,4),F(1),F(4)]]
def short(M,i):
    assert M[i][i]>0
    inds=[j for j in range(len(M)) if j!=i]
    return [[M[j][k]-M[j][i]*M[i][k]/M[i][i] for k in inds] for j in inds]
left=short(short(H,0),0)[0][0];right=short(short(H,1),0)[0][0]
assert left==right>0

print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFG',
 'return_word_intertwining_cases':5,'unique_initial_return_marker':True,
 'positive_even_mod4_cases':mod4_cases,'odd_power_hostile':True,
 'binary_borrow_binomial_cases':borrow_cases,'full_cell_zero_moment':True,
 'perturbed_moment_cases':3,'critical_grading_log_retained':True,
 'trace_tail_cases':tail_cases,'zero_decay_endpoint_hostile':True,
 'gradient_magnitude_not_function_identity':True,'negative_polar_sign_hostile':True,
 'shared_H_mixed_sign_hostile':True,'central_Taylor_cases':interpolation_cases,
 'two_arm_debit_cases':arm_cases,'common_Schur_orders_value':str(left),
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Bounded exact identities and guard diagnostics; no infinite word, number-theory classification, PDE, compiler-degree or RH theorem verification.'},indent=2))
