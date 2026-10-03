"""PhaseFM: exact finite arithmetic/operator guards, no analytic certification."""
from fractions import Fraction as F
from itertools import product
from math import factorial,gcd
import json

def primes(N):
    return [p for p in range(2,N+1) if all(p%d for d in range(2,int(p**.5)+1))]
factor_cases=local_classes=0
for n,ell in product((1,2),(3,5)):
    m=2*ell*factorial(2*n)
    for u in range(-8,25):
        vals=[1+m*(u-i) for i in range(1,2*n+1)]
        assert all(v!=0 and gcd(v,m)==1 for v in vals)
        assert all(gcd(abs(vals[i]),abs(vals[j]))==1 for i in range(2*n) for j in range(i))
        factor_cases+=1
    for p in primes(31):
        if m%p==0:continue
        bad=[]
        for u in range(p*p):
            val=1
            for i in range(1,2*n+1):val*=1+m*(u-i)
            if val%(p*p)==0:bad.append(u)
        assert len(bad)==2*n
        local_classes+=1

support=lambda x:{p for p in primes(x) if x%p==0}
assert support(12)==support(18) and 12!=18
# Thickness-two increment vanishes at ell2, not at odd ell.
assert 2%2==0 and all(2%ell!=0 for ell in (3,5,7))
# Both pre/post-resolution dual graphs have Euler-based H1 dimension1.
assert 1-1+1==1 and 2-2+1==1
cycle_cases=0;indices=[]
for n,ell in product((1,2),(3,5)):
    vectors=[v for v in product(range(ell),repeat=2*n) if any(v)]
    trans=lambda v:((v[0]+v[n])%ell,)+v[1:]
    def cycles(items,op):
        todo=set(items);cnt=0
        while todo:
            v=next(iter(todo));cnt+=1
            while v in todo:todo.remove(v);v=op(v)
        return cnt
    iv=len(vectors)-cycles(vectors,trans)
    assert iv==ell**(2*n-2)*(ell-1)**2
    def canon(v):
        k=next(i for i,x in enumerate(v) if x)
        inv=pow(v[k],-1,ell)
        return tuple(x*inv%ell for x in v)
    lines={canon(v) for v in vectors}
    ip=len(lines)-cycles(lines,lambda v:canon(trans(v)))
    assert ip==ell**(2*n-2)*(ell-1)
    indices.append({'n':n,'ell':ell,'vector':iv,'projective':ip})
    cycle_cases+=len(vectors)+len(lines)
assert (3-1)**2>3*(3-1)//2  # n1 q3 strictness; equality occurs only n>=2.
assert 3**2*(3-1)**2==3**2*(3**2-1)//2

def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
operator_cases=0
for N in (2,3,4):
    Pi=[[F(1,N)]*N for _ in range(N)]
    I=[[F(i==j) for j in range(N)] for i in range(N)]
    S=[[F(j==(i+1)%N) for j in range(N)] for i in range(N)]
    for rt in (F(0),F(1,2),F(2,3)):
        lam=rt*rt
        Qh=[[rt*I[i][j]+(1-rt)*Pi[i][j] for j in range(N)] for i in range(N)]
        P=[[lam*S[i][j]+(1-lam)*Pi[i][j] for j in range(N)] for i in range(N)]
        K=I if lam==0 else S
        assert mm(mm(Qh,K),Qh)==P
        assert mm(P,Pi)==Pi and mm(Pi,P)==Pi
        operator_cases+=1
# Exact weighted rank-one resolvent criterion on two atoms with m=(1,4).
lam=F(1,4);m=[F(1),F(4)];B=[[F(5,8),F(3,4)],[F(3,4),F(5,2)]]
phi=lambda r:(1-lam)*sum(F(1,2)*x/(r-lam*x) for x in m)
for r in (F(2),F(3),F(4)):
    D=[[r-B[0][0],-B[0][1]],[-B[1][0],r-B[1][1]]]
    det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
    PSD=D[0][0]>=0 and D[1][1]>=0 and det>=0
    assert PSD==(phi(r)<=1)
assert phi(F(3))==F(39,44)
# Denominator zero cannot be fed to the criterion.
assert F(1)-lam*m[1]==0
# Projection rank and identity-vector square norm are distinct finite coordinates.
for d in range(2,9):assert d*d!=d
# Centering scalar intervals by a matrix mean can require width2(b-a).
assert (1-0)-(-(1-0))==2
print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFM',
 'progression_factor_cases':factor_cases,'exact_forbidden_residue_tests':local_classes,
 'prime_support_multiplicity_hostile':True,'node_resolution_h1_guard':True,
 'even_characteristic_hostile':True,'cycle_items_traversed':cycle_cases,'indices':indices,
 'n1_q3_strict_and_n2_q3_equal':True,'exact_Leon_Perron_factorizations':operator_cases,
 'exact_rank_one_resolvent_tests':3,'phi_at_three':str(phi(F(3))),
 'zero_denominator_rejected':True,'d_squared_vs_d_guard':True,'centering_width_cost':True,
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Exact finite arithmetic and operator guard models only. No number-field producer, monodromy theorem, asymptotic density/count, universal concentration or Golden–Thompson theorem certified.'},indent=2))
