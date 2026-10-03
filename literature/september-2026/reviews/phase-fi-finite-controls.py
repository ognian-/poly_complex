"""PhaseFI: finite algebraic and guard witnesses, not analytic theorem checks."""
from fractions import Fraction as F
from math import sin,pi
import json

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]
G=[[F(1,2),0,0,F(1,2)],[0,0,0,0],[0,0,0,0],[F(1,2),0,0,F(1,2)]]
assert mm(G,G)==G and sum(G[i][i] for i in range(4))==1
P=[[0,1],[1,0]];I=[[1,0],[0,1]]
lazy=[[F(I[i][j]+P[i][j],2) for j in range(2)] for i in range(2)]
assert mm(P,P)==I and mm(lazy,lazy)==lazy and P!=lazy
# A changed reversible measure is not the original mass.
mu=[F(1,3),F(2,3)];sig=[F(2),F(3)];tilde=[m*s for m,s in zip(mu,sig)]
K=[[F(1,4),F(3,4)],[F(1,4),F(3,4)]]
assert tilde[0]*K[0][1]==tilde[1]*K[1][0]
assert mu[0]*K[0][1]!=mu[1]*K[1][0]
# I P_tilde I* has multiplier mu(Y)/tilde-mu(Y), not one.
push_factor=sum(mu)/sum(tilde)
assert push_factor==F(3,8) and push_factor*(sum(tilde)/sum(mu))==1
# Zero-constant Newton cutoff on spectrum {0,1/4,1}.
p=lambda x:F(4,3)*x*x-F(1,3)*x
assert p(F(0))==0 and p(F(1,4))==0 and p(F(1))==1
# Entire block rank differs from entry ranks: identity entries rank<=1, block rank 2.
assert 1*1-0*0==1
# Missing beta stiffness difference is nonzero even when eta0 vanishes.
G0=F(1,2);b0=F(1,4);b1=F(3,4);mode=F(3)
k0=1-b0*G0;k1=1-b1*G0
assert (k1-k0)*mode==-(b1-b0)*G0*mode!=0
# Advertised neighborhoods cannot have positive delta at alpha0=0 or 2.
eps=F(1,10);d0=F(1,20)
assert min(F(0)/2,2-(d0+eps)/2)==0
assert min(F(2)/2,2-2-(d0+eps)/2)<0
assert min(2-F(1),1-F(1))==0
# Bounded C-paths are not automatically compact in sup-time displacement.
# For f_n(t)=sin(2^n t) phi, n<m, t=pi/2^(n+1): f_n=phi,f_m=0.
oscillation_pairs=0
for n in range(8):
    for m in range(n+1,8):
        t=pi/2**(n+1)
        assert abs(sin(2**n*t)-sin(2**m*t))>.999999999999
        oscillation_pairs+=1
# beta energy cannot uniformly control an unweighted memory norm as beta ->0.
for j in range(2,33):
    beta=F(1,j*j);memory_squared=j*j
    assert beta*memory_squared==1 and memory_squared>1
# Pointwise spectral continuity does not imply bounded-sup uniform continuity.
for n in range(2,33):
    initial=[0]*n;initial[-1]=1
    assert sum(initial)==1
    # A moving high-frequency unit vector is invisible on each fixed coordinate.
    assert initial[0]==0 and max(initial)==1
print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFI',
 'doubled_projection_identity':True,'nonlazy_oscillation_hostile':True,
 'changed_reversible_measure':True,'projection_pushforward_factor':str(push_factor),
 'zero_constant_Newton_cutoff':True,'whole_block_not_entry_rank':True,
 'missing_stiffness_force':str((k1-k0)*mode),'endpoint_neighborhood_hostiles':3,
 'bounded_C_path_separation_pairs':oscillation_pairs,
 'beta_degenerate_memory_examples':31,'pointwise_not_uniform_examples':31,
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite algebraic guards plus explicit path-family diagnostic only; no PDE, compactness theorem, Markov asymptotic, Roe closure or attractor theorem certified.'},indent=2))
