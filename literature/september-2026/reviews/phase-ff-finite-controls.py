"""PhaseFF: bounded identities and hostile guards, not analytic verification."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
import json

# Translation operators represented exactly as finite Laurent polynomials.
mask=[(1,0),(-1,0),(0,1),(0,-1)]
def mult(A,B,mod):
    C={}
    for (x,y),a in A.items():
        for (u,v),b in B.items():
            key=(x+u,y+v);C[key]=(C.get(key,0)+a*b)%mod
    return {key:value for key,value in C.items() if value}
def power(A,n,mod):
    C={(0,0):1}
    for _ in range(n):C=mult(C,A,mod)
    return C
frobenius=[]
for p in (2,3):
    L={v:1 for v in mask}
    if (-4)%p:L[(0,0)]=(-4)%p
    for m in (1,2):
        exponent=p**m
        expected={(exponent*x,exponent*y):1 for x,y in mask}
        if (-4)%p:expected[(0,0)]=(-4)%p
        assert power(L,exponent,p)==expected
        frobenius.append((p,m))
L4={v:1 for v in mask}
assert power(L4,4,4)!={(4*x,4*y):1 for x,y in mask}
odd_checks=0
for x in range(-4,5):
    assert len({(x%k)%2 for k in (5,7,9,11)})==1
    odd_checks+=1
assert (-4%3)%2!=(-4%5)%2

# Native signed-pair labels: unrelated crossings have zero observer weight.
crossings=[(1,2,1),(1,2,1),(1,1,-1),(2,3,1)]
def link(data):return sum(F(sign,2) for a,b,sign in data if {a,b}=={1,2})
assert link(crossings)==1
reversed_one=[(a,b,-sign if (a==1)!=(b==1) else sign) for a,b,sign in crossings]
assert link(reversed_one)==-1

# Image not equal to the whole space can nevertheless linearly span it.
producer_values=((1,0),(0,1))
assert producer_values[0][0]*producer_values[1][1]-producer_values[0][1]*producer_values[1][0]==1

# Exact orthogonal width cost and strict endpoint.
cost=F(6,7)+F(4,31)
assert cost==F(214,217)<1 and 2401*19==45619
width_square=1/cost
assert width_square==F(217,214)
assert 1/F(1)==1  # equality budget never yields strict width>1.
midpoint_cases=0
for v in [F(i,2) for i in range(-12,13)]:
    dist=lambda x:max(F(0),abs(x)-1)
    interval_distance=max(F(0),abs(v)-2)
    assert interval_distance==2*dist(v/2)
    midpoint_cases+=1
assert 2*max(F(0),F(4,2)-1)==2  # exact norm cutoff gives equality, not strict separation.

# Scalar equal-weight stabilization vs a genuinely unequal weighted receiver.
p1,p2=F(0),F(2)
for weight in (F(1),F(2),F(5)):
    v=(p1+p2)/2
    objective=2*weight*((v-p1)**2+(v-p2)**2)
    assert objective==weight*(p1-p2)**2
vweighted=(p1+3*p2)/4
assert vweighted==F(3,2)
weighted_objective=lambda v:2*((v-p1)**2+3*(v-p2)**2)
assert weighted_objective(vweighted)==6<weighted_objective(F(1))==8
diag_checks=0
for k,p in product([F(0),F(1),F(4)],[F(1,10),F(1),F(3)]):
    S=1/(k+p)
    assert 0<=k*S<=1 and 0<=1-k*S<=1
    assert (1-k*S)*k<=p
    diag_checks+=1
normal_stiffness=F(1)/(F(0)+F(1,10))
assert normal_stiffness==10>1
# Rigid rotation (0,x) on the straight unit edge: k0 projection has nonzero error.
rotation_k0_squared_error=F(1,3)-F(1,2)+F(1,4)
assert rotation_k0_squared_error==F(1,12)>0

# Fixed-budget radius growth coefficient, not a probabilistic path proof.
d,alpha,eta,a=F(1),F(3),F(1,2),F(3)
barrier_exponent=d-a*(alpha*eta-d)
assert alpha*eta>d and a>d/(alpha*eta-d) and barrier_exponent==F(-1,2)

# Terminal radial gain compensates its two half-atom charges.
terminal_cases=0
for radius,atom in product(range(5),range(5)):
    gain=F(radius+atom-radius)
    assert gain-F(atom,2)-F(atom,2)==0
    terminal_cases+=1
# Fixed-p variance bound need not decay if p grows so that n=3^p.
assert all(F(3**p,3**p)==1 for p in range(1,6))

# Complementary principal-minor identity for positive diagonal test Hessians.
minor_cases=0
for H in product([F(1),F(2),F(3)],repeat=3):
    M=tuple(1/x for x in H);detM=M[0]*M[1]*M[2]
    weights=(F(1),F(2),F(0));P=F(0);Q=F(0)
    for weight,I in zip(weights,combinations(range(3),2)):
        J=next(i for i in range(3) if i not in I)
        P+=weight*H[I[0]]*H[I[1]]
        Q+=weight*M[J]
    assert P==Q/detM
    minor_cases+=1

print(json.dumps({
 "schema":"SeptemberFiniteDiagnosticReceipt-v1","phase":"PhaseFF",
 "Laurent_Frobenius_cases":frobenius,"composite4_hostile":True,
 "higher_odd_parity_cases":odd_checks,"below_threshold3_hostile":True,
 "persistent_label_linking":{"original":"1","reverse_component1":"-1","unrelated_weights_zero":True},
 "producer_image_span":{"two_produced_basis_values_span_Q2":True,"set_image_is_not_Q2":True},
 "orthogonal_width":{"inverse_square_cost":str(cost),"width_square":str(width_square),"color_product":45619,
                     "strict_equality_hostile":True},
 "midpoint_interval_cases":midpoint_cases,"cutoff_equality_hostile":True,
 "compliance_scalar_cases":diag_checks,"normal_zero_compliance_stiffness":str(normal_stiffness),
 "equal_weight_penalty_cases":3,"unequal_weight_minimizer":str(vweighted),
 "rigid_rotation_k0_face_error_square":str(rotation_k0_squared_error),
 "fixed_budget_barrier_exponent":str(barrier_exponent),
 "terminal_atom_gain_cases":terminal_cases,"growing_p_variance_bound_hostile":True,
 "complementary_minor_cases":minor_cases,
 "automatic_promotions":0,"native_checker_calls":0,
 "claim":"Finite operator, scalar, cochain-scope and guard controls only; no source geometry, stochastic, PDE or certificate theorem verification."
},indent=2))
