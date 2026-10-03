"""Finite rational controls only; not analytic or interval proof reconstruction."""
from fractions import Fraction as F
from itertools import product
import json

def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for n,x in enumerate(a):
        for m,y in enumerate(b):
            xx=F(x)*(1 if n==0 else 2)
            yy=F(y)*(1 if m==0 else 2)
            z[n+m]+=xx*yy/2
            z[abs(n-m)]+=xx*yy/2
    return [v/(1 if k==0 else 2) for k,v in enumerate(z)]
def norm(a,nu):
    return sum(abs(v)*(1 if n==0 else 2)*nu**n for n,v in enumerate(a))
cases=0
seq=list(product([-1,0,1],repeat=3))
for a,b in product(seq,repeat=2):
    z=mul(a,b)
    for nu in [F(1),F(3,2)]:
        assert norm(z,nu)<=norm(a,nu)*norm(b,nu);cases+=1
bands=0
for N in range(1,7):
    for n in range(N):
        for m in range(2*N,2*N+4):
            a=[F(0)]*(n+1);a[n]=1
            b=[F(0)]*(m+1);b[m]=1
            z=mul(a,b)
            assert all(v==0 for v in z[:N+1]);bands+=1
N=3;a=[0,0,1];b=[0]*6;b[5]=1
assert mul(a,b)[3]!=0 # Missing one cutoff mode violates the claimed gap.
far=[0]*9;far[8]=1
assert sum(v*(1 if n==0 else 2) for n,v in enumerate(far))==2
# Finite-head projection cannot certify a full residual vanishes.
residual=[0,0,7]
assert residual[:2]==[0,0] and any(residual)
# Inverse values at endpoints do not imply interval-wide injectivity.
assert F(-1)!=0 and F(1)!=0 and F(0)==0

def Q(Y,Z1,Z2,r):return Z2*r*r/2-(1-Z1)*r+Y
q0=Q(F(25,10**13),F(965,1000),F(585,10),F(1,10**10))
qp=Q(F(2,10**9),F(7,10),F(596,10),F(5,1000))
assert q0<F(-9,10**13) and qp<=F(-7,10000)
assert F(7,10)+F(596,10)*F(5,1000)<1
# Physical scaling remains singular at omega0.
assert F(1,4)**2*F(16)==1

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def tr(a):return a[0][0]+a[1][1]
I=[[F(1),F(0)],[F(0),F(1)]]
U=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
Ut=list(map(list,zip(*U)))
projectors=0
for low,high in product(range(-5,0),range(1,6)):
    S=mm(mm(U,[[F(low),0],[0,F(high)]]),Ut)
    P=[[(S[i][j]-low*I[i][j])/(high-low) for j in range(2)] for i in range(2)]
    assert mm(P,P)==P and tr(P)==1
    assert mm(S,P)==[[high*x for x in row] for row in P]
    projectors+=1
hopf=0
for H,tau,kappa in product(range(-4,5),range(1,5),range(1,5)):
    # (H+i*tau)(H-i*tau)+(kappa-4tau²)/4.
    q=F(H*H+tau*tau)+F(kappa-4*tau*tau,4)
    assert q==F(H*H)+F(kappa,4) and q>=F(kappa,4)
    assert F(2*H)*0-tau*tau==-tau*tau
    assert -tau*tau+tau*tau==0 # Extrinsic det<0 need not mean intrinsic K<0.
    hopf+=1
for m in range(1,21):
    index=-F(m,2)
    assert index<0 and 2*index==-m
assert sum([-F(1,2),-F(3,2)])!=2
assert 2-2*1==0
assert F(0)**2+F(-1,4)<0 # Positive-kappa lower bound cannot be reused here.
print(json.dumps({"schema":"SeptemberFiniteDiagnostic-v1","phase":"PhaseFR",
 "Chebyshev_weighted_product_tests":cases,"support_gap_tests":bands,
 "reported_radii_polynomials":[str(q0),str(qp)],
 "projector_cases":projectors,"Hopf_algebra_cases":hopf,"status":"PASS",
 "claim":"Exact finite algebra and conditional arithmetic, not source interval execution, PDE solvability or global index theorem verification.",
 "automatic_promotions":0,"native_checker_calls":0},indent=2))
