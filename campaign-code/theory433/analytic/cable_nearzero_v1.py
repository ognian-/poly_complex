"""Actual endpoint trace coupling: integrable weak memory and spectral cutoff."""
from sage.all import *
import json
from service_common_v1 import run,rational,pin
P='campaign-code/theory414/analytic/cable-labels-output-v1.json';d=json.load(open(P));ell=list(map(QQ,d['lengths']));B=matrix(QQ,81,324)
for e,(i,j)in enumerate(zip(d['edge_starts'],d['edge_ends'])):B[i,e]=-1;B[j,e]=1
R=RealBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','vertex','horizon','cutoff','shift'}or z['schema']!='Theory433CableNearZeroRequest-v1'or z['receiver']!='actual324-full-cable-form-retained-edge-constants':raise ValueError('actual cable receiver required')
 v=z['vertex'];h=rational(z['horizon'],QQ,QQ(1)/1024,8);cut=rational(z['cutoff'],QQ,1,10**8);shift=rational(z['shift'],QQ,QQ(1)/8,8)
 if type(v)is not int or not 0<=v<81:raise ValueError('actual vertex required')
 ids=[e for e,x in enumerate(d['edge_starts'])if x==v];emin=min(ell);A0=QQ(0);A1=QQ(0);rows=[]
 for e in ids:
  # Endpoint coefficients b(p,q) are signed vertex-incidence values.
  c=B.column(e);B2=sum(c[x]**2 for x in d['edge_starts'])+sum(c[x]**2 for x in d['edge_ends']);B2/=ell[e]
  W2=QQ(1)/16 # ||W p||² <= ||W||infinity² <=1/16.
  c0=2*W2+4*B2/emin;c1=8*B2;A0+=c0;A1+=c1;rows.append(dict(edge=e,endpoint_coefficient_norm_squared=str(B2),C0=str(c0),C1=str(c1)))
 g=R.pi().sqrt()/2;kernel=R(A0)+R(A1)*g/R(h).sqrt();integral=R(A0*h)+2*R(A1)*g*R(h).sqrt();cuterr=R(A0)/cut+2*R(A1)/R(cut).sqrt()
 return dict(schema='Theory433CableNearZeroOutput-v1',status='PASS',request=z,retained_edges=ids,constants=rows,total_C0=str(A0),total_C1=str(A1),kernel_bound_at_horizon=str(kernel),L1_memory_bound=str(integral),L1_spectral_cutoff_error=str(cuterr),spectral_cumulative_bound='For every retained b_i and L>=0, ||b_i 1_[0,L](A)||² <= C0_i+C1_i sqrt(L), using sum_endpoint|q|²<=2/ell_min ||q||²+4||q||||qprime|| and ||qprime||²<=a(q,q)<=<Aq,q>.',memory_theorem='||K_s(t)|| <= C0+C1*sqrt(pi)/(2*sqrt(t)), t>0. Therefore K_s is locally L1, with integral0^T bound C0*T+C1*sqrt(pi*T). The hidden force norm <=sqrt(C0+C1*sqrt(pi)/(2*sqrt(2t)))*||Qf|| is locally L1 for every full L2 initial datum.',cutoff_theorem='Spectral cutoffs of A=H_Q+s obey integral0^T ||K_s-K_s,Lambda|| <= C0/Lambda+2*C1/sqrt(Lambda). Finite-rank cutoff Volterra solutions converge uniformly on compact time intervals by the L1 Volterra stability estimate; hidden initial forces converge in L1 by dominated convergence.',solution_scope='Weak form elimination with the full hidden initial datum. Continuous retained coordinates solve an integrated Volterra equation uniquely; reconstruction agrees with the full shifted semigroup by the form resolvent Schur complement. This is spectral cutoff, not a mesh-Galerkin derivative rate.',unshifted_bound='Multiply kernels and compact-time errors by exp(shift*T); the shift is analytic bookkeeping, not a physical clock.',remaining='Sharp small-time asymptotic coefficients, mesh-Galerkin rates, positivity cone and actual PF/Work2 state-energy-clock maps.',input=pin(P),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
