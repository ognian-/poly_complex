import json,pathlib,copy,subprocess
p=pathlib.Path(__file__).parent
base=dict(schema='Theory391SharedGamma-v1',a='5/17',b='13/7',c='17/9',streams={'X':['A','B'],'Y':['A','C']},declare_independent=False,input_law='independent-unit-rate-Gamma-A-B-C')
cases=[]
for i in range(6):
 d=copy.deepcopy(base)
 if i==1:d.update(a='7/31',b='19/11',c='23/13')
 if i==2:d['declare_independent']=True
 if i==3:d['a']='-1/2'
 if i==4:d['b']='1'
 if i==5:d['input_law']='original-physical-history'
 ip=p/f'law-contract-{i}-input-v1.json'
 ip.write_text(json.dumps(d,indent=2)+'\n')
 r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(p/'joint_gamma_v1.py'),str(ip)],capture_output=True,text=True)
 (p/f'law-contract-{i}-output-v1.json').write_text(r.stdout)
 assert r.returncode==(0 if i<2 else 2)
 cases.append({'case':i,'expected':'accepted' if i<2 else 'rejected','exit_code':r.returncode,'mathematical_family':'three-Gamma-shared-numerator'})
(p/'trajectory-probe-v1.json').write_text(json.dumps(dict(frozen_ranker='deterministic literal typed-shape/stream compatibility; score1 compatible else0, stablelexical ties',learned_model=None,learned_arm='abstain',readiness=False,cases=cases,effective_independent_families=1,temporal_holdout='current391 held out from fitting; no fitting performed',whole_lineage_holdout='entire shared-Gamma lineage heldout; no trainingexamples',checker_budget_per_contract=1,symbolic_and_ranked_same_decisions=True,ranking_gain_claimed=False,partial='numeric marginal enclosure remains useful even when physical-access claim is rejected',automatic_promotions=0),indent=2)+'\n')
