from common419_v1 import *
from audit_services_v1 import run
from fractions import Fraction
import copy

def main():
 services={s['family']:s for s in read(D/'candidate-service-contract-proposals-v1.json')['services']};cases=[]
 def probe(family,label,q,success=True):
  r=run(dict(family=family,label=label,input=put('requests/'+family+'-'+label+'-v1.json',q),expected_success=success),services);assert r['passed'];cases.append(r);return read(r['response']['path'])
 q=read(services['general-complex-mellin']['changed']['path']);q['offset_imag']='-1/3';conj=probe('general-complex-mellin','conjugate',q);pos=read(D/'responses/general-complex-mellin-changed-v1.json')
 interval=lambda r,k:tuple(map(Fraction,r[k]));a,b=interval(pos,'real_interval'),interval(conj,'real_interval');assert max(a[0],b[0])<=min(a[1],b[1]);a,b=interval(pos,'imag_interval'),interval(conj,'imag_interval');assert max(a[0],-b[1])<=min(a[1],-b[0])
 a=read(D/'responses/signed-cycle-fill-positive-v1.json')['primitive'];b=read(D/'responses/signed-cycle-fill-changed-v1.json')['primitive'];assert b==[-2*x for x in a]
 q=read(services['quota-recorder']['positive']['path']);q['budget']=100;part=probe('quota-recorder','partial',q);assert part['status']=='budget-stop-reachable-checkpoint';q['checkpoint']=part['checkpoint'];q['budget']=100000;res=probe('quota-recorder','resumed',q);full=read(D/'responses/quota-recorder-positive-v1.json');assert res['checkpoint']==full['checkpoint'];bad=copy.deepcopy(q);bad['checkpoint']['head']+=1;probe('quota-recorder','forged-checkpoint',bad,False)
 q=read(services['original-cech-fv']['positive']['path']);q['precision']=2;low=probe('original-cech-fv','reduced-precision',q);high=read(D/'responses/original-cech-fv-positive-v1.json');assert low['F']==[[x%9 for x in row]for row in high['F']];assert low['V']==[[x%9 for x in row]for row in high['V']]
 cm=read(D/'responses/cm11-kummer-boundary-changed-v1.json');assert [r['order']for r in cm['divisors']]==[-1,-1,2,2,2,1,1,0,0];assert all(c['horizontal_exceptional_function']in['-2*r','2*r']for c in cm['chains']);assert cm['compact_H1_lift_rejected']
 ns=read(D/'responses/ns-one-long-changed-v1.json');assert ns['r_sign']==-1 and ns['constant_field']['complex_embedding_selected']is False and all(v=='infinity'or v>=ns['order']for v in ns['residual_orders'].values());assert ns['series']['r']['coefficients']['0']=='-1'
 put('mathematical-contract-checks-v1.json',dict(schema='Theory419IndependentRuntimeContractChecks-v1',status='PASS',cases=cases,checks=dict(complex_conjugate_enclosures_overlap=True,signed_filler_integral_linearity=True,recorder_exact_resume=True,forged_reachable_history_rejected=True,original_Cech_precision_reduction=True,CM11_orientation_and_horizontal_nonconstant_guard=True,NS_negative_sign_and_formal_precision=True),authority='Independent public-path consistency and changed-input checks; upstream global mathematical proofs still require their independent reviews.',automatic_promotions=0));print('PASS 7 family consistency checks,5 new public invocations')
if __name__=='__main__':main()
