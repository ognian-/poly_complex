"""Sharp geometric core comparison and matrix-valued correlated entropy."""
from sage.all import QQ, PolynomialRing
from pathlib import Path
import json, numpy as np
from scipy.linalg import expm
D=Path(__file__).resolve().parent
P=PolynomialRing(QQ,'s');s=P.gen();h=3*s*s-2*s**3
energy=(h.derivative()**2).integral()(1)-(h.derivative()**2).integral()(0)
error=8*(h*h).integral()(QQ(1)/2)
defect=4*(h*(1-h)).integral()(1)
assert energy==QQ(6)/5
rows=[]
for eps in [QQ(1)/1000,QQ(1)/10000,QQ(1)/100000]:
 assert 4*eps<QQ(1)/81
 rows.append({'epsilon':str(eps),'U_coordinate_Dirichlet_energy':str(energy/eps),'L2_error_squared':str(error*eps),'integrated_idempotence_defect':str(defect*eps),'sup_idempotence_defect':'1/4','sup_distance_from_sharp_projection':'1/2'})
# Actual source40/41 PF reference, not uniform81 and not killed-L81 dynamics.
rr=np.sqrt(1609.);Qk=np.array([[8/15,4/15],[6/25,9/25]])
lam=(67+rr)/150;other=(67-rr)/150
hg=(Qk-other*np.eye(2))@np.ones(2)/(lam-other)
pi=np.array([9*hg[0]**2 if i<40 else 10*hg[1]**2 for i in range(81)]);pi/=pi.sum()
def expectation(labels):
 return np.array([[pi[j]/sum(pi[k] for k in range(81) if labels[k]==labels[i]) if labels[j]==labels[i] else 0 for j in range(81)] for i in range(81)])
EA=expectation([i>=40 for i in range(81)]);EB=expectation([i%3 for i in range(81)])
G=2.5*np.eye(81)-EA-1.5*EB
assert np.max(np.abs(EA@EB-EB@EA))>1e-4
ratios=[sum(pi[i] for i in range(81) if (i>=40)==a and i%3==b)/(sum(pi[i] for i in range(81) if (i>=40)==a)*sum(pi[i] for i in range(81) if i%3==b)) for a in [False,True] for b in range(3)]
rmin=min(ratios);C=1/min(pi)
tests=[]
for dim,t in [(2,1/3),(3,2/3)]:
 F=np.zeros((81,2,dim,dim))
 for i in range(81):
  for z in range(2):
   vec=np.array([((i+2*z+3*j)%7)-3 for j in range(dim)],dtype=float)
   if np.linalg.norm(vec)==0:vec[0]=1
   vec/=np.linalg.norm(vec);F[i,z]=dim*np.outer(vec,vec)
 Pt=expm(-t*G);Qt=np.array([[1+np.exp(-2*t),1-np.exp(-2*t)],[1-np.exp(-2*t),1+np.exp(-2*t)]])/2
 Ft=np.einsum('ij,zw,jwab->izab',Pt,Qt,F)
 rho=np.einsum('i,izab->zab',pi,Ft)
 ct=.75*t*t*np.exp(-2.5*t)*rmin
 lower=min(np.linalg.eigvalsh(Ft[i,z]-ct*rho[z]).min() for i in range(81) for z in range(2))
 upper=min(np.linalg.eigvalsh(C*rho[z]-Ft[i,z]).min() for i in range(81) for z in range(2))
 logs=np.array([[np.linalg.eigh(Ft[i,z]) for z in range(2)] for i in range(81)],dtype=object) if False else None
 def mlog(A):
  e,U=np.linalg.eigh(A);return (U*np.log(e))@U.T
 prod=0.;ent=0.
 head=np.einsum('ij,jzab->izab',G,Ft)
 for i in range(81):
  for z in range(2):
   lf=mlog(Ft[i,z]);prod+=pi[i]/2*np.trace(head[i,z]@lf)/dim;ent+=pi[i]/2*np.trace(Ft[i,z]@lf)/dim
 tests.append({'ancilla_dimension':dim,'t':t,'initial_rank_each_matrix':1,'changed_noncommuting_supports':True,'head_production':prod,'entropy_at_t':ent,'Doeblin_c':ct,'uniform_dimension_independent_head_bound':2.5*C*np.log(C/ct),'minimum_lower_Loewner_margin':lower,'minimum_upper_Loewner_margin':upper,'numeric_authority':'double-precision illustration; theorem and constants proven separately','tail_illustration':'two-state reset at declared rate2, not substitution for the original infinite hierarchy'})
 assert lower>0 and upper>0 and prod<=2.5*C*np.log(C/ct)
out={'schema':'Theory409SmoothCoreAndMatrixEntropy-v1','automatic_promotions':0,'smooth_checks':rows,'sharp_core_theorem':'Any unital embedding with E_ii equal to the original Rosenblatt cell multiplier fails to preserve the original H1 domain: it sends smooth constant1 to a sharp step. Every H1 approximation converging to that step inL2 has unbounded energy. Actual interior Rosenblatt coordinate smoothness and metric coercivity transport this local fact to the original geometric receiver.','quantitative_approximation':'On an interior cell, replace its two jumps on width2epsilon intervals by the cubic smoothstep3s²-2s³. Exact L2, energy and idempotence defects are recorded. The resulting positive approximate partition is not an exact M81 diagonal.','state_and_action_test':'The measurable matrix lift still preserves the original geometric state and the previously checked27 translations. The literal cyclic interval translation has a jump in the interval model; H1 failure already occurs for the diagonal projections. Any alternative smooth unitary realization must change the literal diagonal or the domain, and needs its own state/action comparison.','complete_ancillary_entropy':'For every finite ancilla M_d and every matrix-valued density F_i(z)>=0 of finite entropy on the original40/41 PF head times binary Psi(16^n) hierarchy, arbitrary correlations and moving initial supports are allowed. At every t>0 the head production is <=(5/2) C log(C/c_t), independent of d; tail production is <=Ent(F)/t. Here C=1/min(pi), c_t=(3/4)t²exp(-5t/2)r as in the actual source intersection formula.','matrix_proof':'P_t(i,j)>=c_t*pi_j yields c_t*rho_t<=F_i,t<=C*rho_t in operator order. On supp(rho_t), operator monotonicity oflog bounds logF_i-logF_j by±log(C/c_t)I. Thus each pair Jeffreys trace is <=2C Tr(rho_t)log(C/c_t); the reversible head Dirichlet formula gives the stated bound. For the tail, conditional expectations act entrywise and commute with P_t and S_t. Quantum relative-entropy data processing contracts each Jeffreys term. Production is nonincreasing under the hierarchy semigroup; integrate entropy dissipation to get I_tail(S_tF)<=Ent(F)/t. Finite truncation and lower semicontinuity extend the production bound to finite-entropy densities. No support floor at time0 is used.','changed_numerical_witnesses':tests,'guards':['This is the original diagonal PF-head algebra with arbitrary finite matrix ancilla, not the full coherent M81 head or arbitrary free-group generator.','Finite-entropy domain production bounds and integrated entropy dissipation are asserted; unrestricted infinite-factor differentiation or all-time smoothness requires further domain work.','The original critical scalar tail still has infinite initial production.','The cubic ramp is C1 and piecewise polynomial; smooth mollifications retain divergence, but it is not labeled C-infinity.','No original force, physical clock, compact elliptic realization or native recorder map is supplied.'],'native_composable':False}
(D/'smooth-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS sharp-core quantitative defects and2 matrix-valued moving-support witnesses')
