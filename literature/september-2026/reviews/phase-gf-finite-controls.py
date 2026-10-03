"""PhaseGF local finite controls, not global blind-deconvolution certification."""
from fractions import Fraction as F
from itertools import product
import json

def project(y,alphabet):
    assert alphabet
    return min(alphabet,key=lambda x:((x-y)**2,-x))
projection_cases=0;ties=0
for alphabet in ([F(0)],[F(0),F(1)],[F(-1),F(0),F(2)],[F(1,7),F(2,7),F(4,7)]):
    for y in [F(k,28) for k in range(-56,85)]:
        z=project(y,alphabet)
        costs=[(x-y)**2 for x in alphabet]
        assert (z-y)**2==min(costs)
        ties+=sum(c==min(costs) for c in costs)>1
        for mu in (F(1,7),F(1),F(3)):
            assert mu*(z-y)**2==min(mu*(x-y)**2 for x in alphabet)
        projection_cases+=1
assert project(F(1,4),[F(0),F(1)])==0
assert min([F(0),F(1)],key=lambda x:-(x-F(1,4))**2)==1
mu_zero_minimizers=2
rho=F(1);lam=F(3,4);g=(F(1),F(1))
assert lam<rho*sum(x*x for x in g)/2
assert all(rho*x*x/2<lam for x in g)
x=(F(1,3)+rho*F(0))/(1+rho)
assert x==F(1,6) and x not in (F(0),F(1))
v=(F(2),F(1));normalized=tuple(x/sum(v) for x in v)
simplex=(F(1),F(0))
assert sum((a-b)**2 for a,b in zip(simplex,v))<sum((a-b)**2 for a,b in zip(normalized,v))
lambda2=F(1)
correct=F(1)/(1+2*lambda2);printed=F(1)/(1+lambda2)
assert correct==F(1,3) and printed==F(1,2)
assert (correct-1)+2*lambda2*correct==0
assert (printed-1)+2*lambda2*printed!=0

n=3;K=[[F(1,2) if (i-j)%n in (0,1) else F(0) for j in range(n)] for i in range(n)]
D=[[F((j-i)%n==1)-F(i==j) for j in range(n)] for i in range(n)]
r1=F(2);r2=F(3)
A=[[sum(K[k][i]*K[k][j]+r2*D[k][i]*D[k][j] for k in range(n))+r1*(i==j) for j in range(n)] for i in range(n)]
y=[F(1),F(0),F(-1)];u=[F(0),F(1),F(0)];vg=[F(1),F(0),F(0)]
b=[sum(K[k][i]*y[k]+r2*D[k][i]*vg[k] for k in range(n))+r1*u[i] for i in range(n)]
aug=[A[i][:]+[b[i]] for i in range(n)]
for i in range(n):
    pivot=aug[i][i];assert pivot
    aug[i]=[x/pivot for x in aug[i]]
    for j in range(n):
        if j!=i:
            t=aug[j][i];aug[j]=[x-t*z for x,z in zip(aug[j],aug[i])]
sol=[aug[i][-1] for i in range(n)]
assert all(sum(A[i][j]*sol[j] for j in range(n))==b[i] for i in range(n))
for z in product(range(-2,3),repeat=n):
    lhs=sum(F(z[i]*z[j])*A[i][j] for i,j in product(range(n),repeat=2))
    assert lhs>=r1*sum(F(x*x) for x in z)
print(json.dumps({"schema":"SeptemberFiniteControls-v1","phase":"PhaseGF","passed":True,
"projection_inputs":projection_cases,"positive_weight_checks":3*projection_cases,"midpoint_ties":ties,
"negative_weight_hostile_pass":True,"zero_weight_all_minimizers":mu_zero_minimizers,
"finite_penalty_infeasible_x":str(x),"group_component_threshold_separator":True,
"ridge_factor_two_separator":True,"clip_normalize_not_simplex_projection":True,
"periodic_normal_solution":[str(z) for z in sol],"exact_positive_floor_cases":125,
"scope":"Local exact fixtures only; no image reconstruction, Fourier implementation or joint convergence certified.",
"automatic_promotions":0,"native_checker_calls":0},indent=2))

