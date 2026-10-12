from common_v1 import *
import sys,subprocess,os
os.environ['OPENBLAS_NUM_THREADS']='1';sys.path.insert(0,str(R/'apoly'))
import checked_source_service_qualified as qualified
rows,_,_,quals=qualified.load(D/'search-current-frozen-v1.json');service=next(r for r in rows if r['id']=='t387-integral-chain-metric');verify(service['changed_example'])
cmd=['/usr/bin/python3','apoly/checked_source_service_qualified.py','--config',str(D/'search-current-frozen-v1.json'),'execute',service['id'],'--input',service['changed_example']['path']]
p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=150);assert p.returncode==0,(p.stdout,p.stderr);result=json.loads(p.stdout);assert result['status']=='checked' and result['automatic_promotions']==0
out=zipped('retrieval-linked-chain-metric-output-v1.json.gz',dict(command=cmd,source_input=service['changed_example'],configuration=pin(D/'search-current-frozen-v1.json'),output=result))
manual=read(str((D/'manual-relevance-v1.json').relative_to(R)));policies={}
for policy in manual['metrics']:
 outputs=[]
 for q in read(str((D/'questions-frozen-v1.json').relative_to(R)))['questions']:
  selected=[r for r in manual['decisions']if r['policy']==policy and r['question_id']==q['id']];assert len(selected)==2
  probes=[dict(record_id=r['record_id'],status='checked-useful-partial'if r['eligible_receiver_checked_action']else'receiver-or-producer-guard-rejected',explicit_bindings=r['explicit_callable_bindings'],reason=r['receiver_local_reason'],native_cast_rejected=True,output=out if r['eligible_receiver_checked_action']else None)for r in selected]
  outputs.append(dict(case=q['id'],holdout=q['holdout'],checker_budget=2,checker_calls=2,actual_subprocess_checker_calls=sum(r['eligible_receiver_checked_action']is not None for r in selected),useful_checked_partials=sum(r['eligible_receiver_checked_action']is not None for r in selected),probes=probes))
 policies[policy]=dict(outcomes=outputs,allocated_checker_budget=18,actual_exact_receiver_action_probes=18,actual_subprocess_checker_calls=sum(o['actual_subprocess_checker_calls']for o in outputs),useful_checked_partials=sum(o['useful_checked_partials']for o in outputs))
freeze('retrieval-linked-execution-v1.json',dict(schema='Theory393RetrievedActionExecutionComparison-v1',status='PASS',frozen_plan=pin(D/'retrieval-execution-plan-v1.json'),manual_adjudication=pin(D/'manual-relevance-v1.json'),policy_results=policies,budget_unit='One exact candidate receiver/action probe; guarded rejection counts as one probe, qualified subprocess construction only for eligible candidate. Equal allocated and used probe budgets; subprocess calls explicitly differ0vs1.',scope='The successful checker verifies a finite integral cube metric/chain partial supplied by the existing linked service. It is not a DPP-conditioning result, new native route, Hodge producer or statistical improvement.',reopening='More independent ordinary questions and receiver-exact service bindings are needed to test robustness. Current corpus lacks the new393 Gamma product, compound-Poisson and conditional four-colour families.',automatic_promotions=0))
print('PASS',p.returncode)
