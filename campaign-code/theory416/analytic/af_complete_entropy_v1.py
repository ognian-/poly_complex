"""Actual nine-phase five-grade expectation: sharp complete pinching entropy bound."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;j=json.load(open('campaign-code/theory415/analytic/af-all-phases-output-v1.json'));K=CyclotomicField(5);z=K.gen();rows=[]
for r in j['rows']:
 grades=r['grades'];U=diagonal_matrix(K,[z**(g+2)for g in grades]);assert U**5==1
 # full6x6 identities include the retained double zero-grade slot
 checks=0
 for i in range(6):
  for k in range(6):
   E=matrix(K,6);E[i,k]=1;avg=sum((U**n*E*U**(-n)for n in range(5)),matrix(K,6))/5
   assert avg==(E if grades[i]==grades[k]else matrix(K,6));checks+=1
 chosen=[grades.index(g)for g in [-2,-1,0,1,2]];rho=matrix(QQ,6)
 for i in chosen:
  for k in chosen:rho[i,k]=QQ(1)/5
 erho=matrix(QQ,6,lambda i,k:rho[i,k]if grades[i]==grades[k]else 0)
 assert rho*rho==rho and rho.trace()==1 and (5*erho-rho).is_positive_semidefinite()
 assert erho.rank()==5 and erho.charpoly()==(polygen(QQ)**1)*(polygen(QQ)-QQ(1)/5)**5
 rows.append({'phase':r['phase'],'actual_prefix_indices':r['prefix_indices'],'all_matrix_units_checked':checks,'grade_order':grades,'pure_input_rank':rho.rank(),'output_eigenvalues':['1/5']*5+['0'],'entropy_loss_exact':'log5'})
out={'schema':'Theory416AFCompleteEntropyBound-v1','status':'PASS','rows':rows,'whole_original_AF_expectation':'E=one fifth sum_(k=0)^4 Ad(U^k), U=sum_(g=-2)^2 zeta5^(g+2)p_g, on each original phase and after full54 compression.','complete_bound':'For every finite ancillary dimension, D(rho||(E_* tensor id)rho)<=log5. The actual chosen five-prefix pure input attains log5.','proof':'Pinching gives rho<=5(E_* tensor id)rho; operator monotonicity log gives the bound. Equivalent five-unitary mixing proof. Source conditional relative-entropy chain identity transfers only for E-invariant reference state.','state_comparison':'For the actual grade-diagonal PF reference sigma, D(rho||sigma)-D(E_*rho||sigma)=D(rho||E_*rho) whenever finite. Conditional corner weights are retained.','hostile':'Only4 grade terms leaves at least one actual grade out and changes both unity and the exact entropy constant.','remaining':'No unital whole-to-corner equivalence, original graph expectation, free amenable invariant-probability action, metric/core rate or physical-clock comparison.','automatic_promotions':0}
(D/'af-complete-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all9 actual phases: sharp complete grade entropy boundlog5')
