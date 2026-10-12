"""Faithful NPT population/ancilla witness retaining the full pinching expectation."""
import json,itertools
from pathlib import Path
from sage.all import QQ,RealIntervalField,matrix
R=RealIntervalField(180);D=Path(__file__).parent
eta=QQ(3)/4;q=QQ(2)/5;ps=[QQ(49)/100,QQ(1)/2,QQ(51)/100];target=[0,3,6]
probs=[ps,[1-p for p in ps]]
diags=[[R(probs[r][j]/27)for i in range(9)for j in range(3)]for r in [0,1]]
pairs=[(3*target[i]+j,3*target[j]+i,i,j)for i in range(3)for j in range(i+1,3)]
logs=[[v.log()for v in row]for row in diags];off={};Ipin=R(0);Ent=R(0)
for r in [0,1]:
 for aa,bb,i,j in pairs:
  a=diags[r][aa];b=diags[r][bb];v=-R(eta)*(R(probs[r][i]*probs[r][j])).sqrt()/27
  assert (a*b-v*v).lower()>0
  delta=((a-b)**2+4*v*v).sqrt();lm=(a+b-delta)/2;lp=(a+b+delta)/2;coeff=(lp.log()-lm.log())/delta
  logs[r][aa]=lm.log()+coeff*(a-lm);logs[r][bb]=lm.log()+coeff*(b-lm);off[r,aa,bb]=(v,coeff*v)
  Ipin+=2*v*v*coeff
 for k,v in enumerate(diags[r]):Ent+=v*(logs[r][k]-(R(q if r==0 else 1-q)/27).log())
 for aa,bb,_,_ in pairs:Ent+=2*off[r,aa,bb][0]*off[r,aa,bb][1]
Ipop=R(0)
for k in range(27):
 diff=(1-q)*diags[0][k]-q*diags[1][k]
 Ipop+=diff*(logs[0][k]-logs[1][k]-(R(q)/(1-q)).log())
for aa,bb,_,_ in pairs:
 diff=(1-q)*off[0,aa,bb][0]-q*off[1,aa,bb][0]
 Ipop+=2*diff*(off[0,aa,bb][1]-off[1,aa,bb][1])
ratio=(R(QQ(17)/10,10)*Ipin+Ipop)/Ent
assert Ent.lower()>0 and ratio.lower()>R('1.9865032').upper()
def enc(v):return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
out={'schema':'Theory393FaithfulEntangledWitness-v1','receiver':'M9 pinching timesC2 population timesM3 ancilla','base_diagonals':'rho_r(i,j;i,j)=p_r,j/27; p=(49/100,1/2,51/100)','changed_offdiagonals':'for distincti,j in{0,1,2}: rho_r(target_i,anc_j;target_j,anc_i)=-(3/4)sqrt(p_r,i p_r,j)/27; targetindices0,3,6','exact_positivity':'Each changed2x2 block has determinant p_i p_j(1-eta²)/27²>0; all other entries remain positive','partial_transpose_witness':'On target_i,anc_i, congruence bydiag(1/sqrt(p_i)) gives(I-eta(J-I))/27; vector(1,1,1) has quadratic value-1/18, so NPT and entangled','full_expectation':'E_pin E_pop rho=I9/9 tensor(q,1-q) tensorI3/3, exactly the prior reference','fixed_algebra_dimension':243,'ancilla_marginal':'I3/3','entropy':enc(Ent),'pinching_production_coefficient':enc(Ipin),'population_production':enc(Ipop),'actual_lambda_interval':['17/10','10'],'total_ratio':enc(ratio),'improves_previous_witness':False,'unrestricted_complete_optimum':False,'automatic_promotions':0,'native_composition':False}
(D/'entangled-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
