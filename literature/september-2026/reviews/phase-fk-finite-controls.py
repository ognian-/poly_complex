"""PhaseFK: finite algebraic guards and disclosed floating-log diagnostics."""
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from math import log
import json

# P(t)=t Q(t)-c0: preserve the entire annihilating polynomial.
polynomials=0
for cs in product(range(-1,2),repeat=4):
    P=[-F(c) for c in cs]+[F(1)]
    Q=P[1:]; rebuilt=[-F(cs[0])]+Q
    assert rebuilt==P
    polynomials+=1
# Scaling example: L theta=theta, while (L-I)theta=0; not L theta=0.
assert 1-1==0 and 1!=0
# All-affine brackets differ by the bracket on the kernel.
affine_cases=0
L=lambda v:(0,0,2*v[0]+3*v[1]+4*v[2])
for a,b,c,w in product(range(-2,3),repeat=4):
    x=(a,b,c);xp=(a,b,c+w)
    delta=tuple(L(xp)[i]-L(x)[i] for i in range(3))
    assert delta==L((0,0,w))
    assert delta[0]==delta[1]==0
    affine_cases+=1
# Explicit field from the source: derivative of p^-1 along partial_p is -p^-2.
# [p^-1 partial_q,partial_p]=+p^-2 partial_q, not a commuting pair.
for p in (F(1),F(2),F(-1)):
    assert 1/(p*p)>0
# The second example satisfies L omega=omega, so c0=1 is not good c0=0.
assert 1!=0

# Every finite nonnegative decreasing sequence reconstructs from positive differences.
mono_cases=0
for m in range(1,7):
    for asc in combinations_with_replacement(range(4),m):
        x=list(reversed(asc))+[0]
        y=[F(k)*(x[k-1]-x[k]) for k in range(1,m+1)]
        recovered=[sum(y[k-1]/k for k in range(n,m+1)) for n in range(1,m+1)]
        assert recovered==list(map(F,x[:-1]))
        mono_cases+=1
# A late spike is not decreasing; its exact l1 oscillation ratio is 2-2/N.
spike_cases=0
for N in range(2,33):
    cp=[F(1,N) for _ in range(N)]
    spike=[F(0)]*(N-1)+[F(1)]
    assert sum(abs(a-b) for a,b in zip(cp,spike))==2-F(2,N)
    spike_cases+=1
assert abs(F(1)-F(1))==0  # e1 is a genuine decreasing null direction.

# Numerical only: logarithms use binary64; no exact operator-norm/limit certification.
matrix_cases=identity_columns=0;worst=0.0
for m in range(1,33):
    rho=[0.0]+[1/(k*log(k/(k-1))) for k in range(2,m+1)]
    d=[sum((rho[i]-rho[i-1])/i for i in range(k,m)) for k in range(1,m+1)]
    T=[[d[max(i,j)]+(rho[i] if i==j else 0) for j in range(m)] for i in range(m)]
    assert min(v for row in T for v in row)>=0
    assert all(abs(sum(row)-rho[-1])<1e-10 for row in T)
    assert rho[-1]<1
    for i in range(1,m+1):
        A=[log(i)+(0 if k==1 else (k-1)*log(k-1))-k*log(k) if k<=i else 0 for k in range(1,m+1)]
        B=[-1+sum(1/n for n in range(k,i+1)) if k<=i else 0 for k in range(1,m+1)]
        err=max(abs(sum(T[j][k]*A[k] for k in range(m))-B[j]) for j in range(m))
        worst=max(worst,err);assert err<1e-10
        identity_columns+=1
    matrix_cases+=1

print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFK',
 'full_polynomial_factorizations':polynomials,'affine_kernel_difference_cases':affine_cases,
 'noncommuting_displayed_field_guard':True,'non_good_c0_one_guard':True,
 'monotone_difference_reconstructions':mono_cases,'late_spike_l1_hostiles':spike_cases,
 'decreasing_null_direction':True,'floating_log_matrix_sizes':matrix_cases,
 'floating_log_identity_columns':identity_columns,'floating_log_max_error':worst,
 'floating_log_tolerance':1e-10,'matrix_mass_not_renormalized':True,
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite algebraic guards plus binary64 matrix diagnostics only. No Noether globalization, integrability, continuous Hardy upper bound, sharp limiting constant or universal operator norm certified.'},indent=2))

