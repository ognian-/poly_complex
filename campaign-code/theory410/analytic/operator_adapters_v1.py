"""Smooth CP alternative, coherent jump bounds, and actual AF action obstruction."""
from pathlib import Path
from fractions import Fraction as Q
import json,numpy as np
from scipy.linalg import expm
D=Path(__file__).resolve().parent
# Finite spectral illustrations of the actual abstract heat-sandwich formula.
# The formula's CP and domain authority is the written Kraus/form proof.
cp=[]
for eps in[Q(1,10),Q(1,30),Q(1,100)]:
 H=np.array([[2.,1.,0.],[1.,3.,1.],[0.,1.,4.]])
 S=expm(-float(eps)*H);R=np.eye(3)-S@S
 def phi(A):return S@A@S+np.trace(A)/3*R
 E=np.eye(3);choi=np.zeros((9,9))
 for i in range(3):
  for j in range(3):
   a=np.zeros((3,3));a[i,j]=1;choi[i*3:(i+1)*3,j*3:(j+1)*3]=phi(a)
 p=np.diag([1.,0.,0.]);pf=phi(p)
 cp.append({'epsilon':str(eps),'unital_residual':float(np.max(np.abs(phi(E)-E))),'Choi_minimum':float(np.linalg.eigvalsh(choi).min()),'multiplication_defect_norm':float(np.linalg.norm(pf@pf-pf,2)),'scope':'finite3mode illustrative instance; actualM81/geometric theorem is the analytic form-domain proof'})
 assert cp[-1]['Choi_minimum']>0 and cp[-1]['multiplication_defect_norm']>0
# Actual81 nonnested state/head, now its coherent matrix-unit jump extension.
rr=np.sqrt(1609.);Qk=np.array([[8/15,4/15],[6/25,9/25]])
lam=(67+rr)/150;other=(67-rr)/150;hg=(Qk-other*np.eye(2))@np.ones(2)/(lam-other)
pi=np.array([9*hg[0]**2 if i<40 else 10*hg[1]**2 for i in range(81)]);pi/=pi.sum()
def expect(labels):return np.array([[pi[j]/sum(pi[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0 for j in range(81)]for i in range(81)])
EA=expect([i>=40 for i in range(81)]);EB=expect([i%3 for i in range(81)])
G=2.5*np.eye(81)-EA-1.5*EB;q=-G.copy();np.fill_diagonal(q,0)
d=np.diag(G);q2=q@q
assert q2.min()>0
# Dyson paths with exactly2 jumps produce CP rank-one transitions i<-j.
# c(t) sigma Tr <= T_t in CP order, not merely positive order on diagonals.
eta=min(q2[i,j]/pi[j]for i in range(81)for j in range(81))
ent=[]
for t in[.2,.5]:
 ct=t*t*np.exp(-d.max()*t)*eta/2
 v=np.arange(1,82,dtype=float);v/=np.linalg.norm(v);rho=np.outer(v,v)
 P=expm(-t*G);Rt=rho*np.exp(-t*(d[:,None]+d[None,:])/2);np.fill_diagonal(Rt,P.T@np.diag(rho))
 margin=np.linalg.eigvalsh(Rt-ct*np.diag(pi)).min()
 assert margin>0
 ent.append({'t':t,'two_jump_CP_Doeblin_c':ct,'coherent_pure_input':True,'minimum_Loewner_margin':float(margin),'maximum_exit_rate':float(d.max()),'eta_minimum':float(eta)})
out={'schema':'Theory410SmoothCPAndCoherentEntropy-v1','automatic_promotions':0,'actual_smooth_CP':'LetH>=0 be the actual positive geometric Friedrichs operator with formdomainH1 and S_e=exp(-eH). For the actual retained-tail sharp representation pi:M81->B(Hgeo), define Phi_e(A)=S_e pi(A) S_e+tr81(A)(I-S_e^2). This is unital completely positive, strongly converges to pi(A), and mapsH1 intoH1 for everye>0.','domain_bound':'||H^(1/2) S_e||<=1/sqrt(2 e exp(1)); hence ||H^(1/2)Phi_e(A)f||<=||A||||f||/sqrt(2 e exp(1))+|tr81(A)| ||H^(1/2)f||. The scalar preparation term preservesH1 by spectral calculus.','smooth_CP_checks':cp,'coherent_head_receiver':'Matrix-unit Lindblad extension of actual G0=(I-EA)+(3/2)(I-EBmod3) with40/41pi, independent of the different killedPF407 generator.','coherent_head_theorem':'Every two-jump coefficient is positive. With eta=min_ij(q^2)_ij/pi_j and dmax=max_iGii, T_t >=_CP c_t E_sigma where c_t=t²exp(-dmax t)eta/2 and E_sigma is the trace-dual replacer sigmaTr. Thus arbitrary coherent M81 states, any finite ancilla and arbitrary initial supports acquire a lower bound c_t sigma tensor rho_anc.','entropy_extension':'On the marginal support, rho<=81 I81 tensor rho_anc<=81/minpi sigma tensor rho_anc gives upperconstantC=81/minpi. The CPminorization and jump entropy identity bound positive-time coherent-head production by2 dmax log(C/c_t); the actual independent Gamma hierarchy retains I_tail<=Ent_initial/t by quantumDPI. Finite-cylinder truncation yields integrated dissipation, not unrestricted infinite-factor differentiability.','coherent_checks':ent,'PF_comparison':'Apply the same heat-sandwich channel to the actual killedPF matrix representation; its state changes by sigma->S_e sigma S_e+tr(sigma(I-S_e²))I81/81 after partial tracing the retained tail. Therefore the exact409 modular square is not automatically preserved. A state-preserving geometric heat choice or recovery map is a new explicit obligation.','hostile_controls':[{'change':'Phi_e assertedmultiplicative','reject':'positive finite spectral multiplicationdefects above'},{'change':'Phi_e asserted originalstatepreserving','reject':'generic geometric heat doesnotcommute with sharp state density'},{'change':'usecoherentG0 formula as killedPF G','reject':'differentoriginalgenerators/states and shiftedclock'},{'change':'q_ij transposed inHeisenberg map','reject':'diagonalrestriction is Gtranspose, notG'}],'guards':['Smooth means preservation of the declared formdomain; no global C-infinity regularity without elliptic-domain hypotheses.','All actual81entries are used for coherent numerical checks;3modeCP examples are only illustrations.','Q is positive generator, e^(-tQ) CP and -Q GKSL; Qitself is notCP.','No full sourceF2action,physicalclock,freegroupGrossconstant,or nativeport follows.'],'native_composable':False}
(D/'operator-adapters-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
delta=Q(1,5);eta0=Q(1,100);negative=eta0-delta/(1-delta)/6;assert negative==Q(-19,600)
af={'schema':'Theory410ActualAFActionOrderObstruction-v1','automatic_promotions':0,'actual_receiver':'The chosen403simpleAF strictorderedgroup C(X,Q), rho_delta=(1-delta)I+delta nu,delta1/5, with original F2boundaryaction','derivation':'rho_delta is a Qlinearautomorphism of all locallyconstantfunctions. Equivariance forces beta_g=rho_delta alpha_g rho_delta^-1=alpha_g+delta/(1-delta)(nu alpha_g-nu)I. For g=a and f=eta+1_[a], old exact nu(alpha_a1_[a])-nu(1_[a])=-1/6; at a point where alpha_af=eta, beta_af=eta-1/24.','positive_test_function_minimum':str(eta0),'forced_image_minimum':str(negative),'conclusion':'No orderedK0automorphism, hence no AF*automorphism, can extend generatora on THIS chosen embeddedboundaryalgebra. This removes the trace-preserving restriction from the old action obstruction.','changed_checks':[{'eta':str(e),'forced_minimum':str(e-Q(1,24)),'strict_order_failure':e<Q(1,24)}for e in[Q(1,100),Q(1,50),Q(1,30)]],'hostile':'Ateta1/12 the testedimage is positive; onepositiveexample cannot proveorderpreservation ontheentirecone.','guards':['This is the fixed rho1/5 embedding and originalboundaryaction only.','Changing the embedding, enlargedreceiver,or action is allowed and requiresitsownconstruction.','Compatible coarse inner torusand reflectedAForder remain completedinputs; neithercreates sourceF2equivariance.'],'native_composable':False}
(D/'af-action-output-v1.json').write_text(json.dumps(af,indent=2)+'\n')
print('PASS smoothUCP formula, actual81 coherent2jumpDoeblin, AF forcedorderobstruction')
