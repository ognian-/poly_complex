from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
services=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes())['services'];groups={'geometric-cycle':['principal','tau-monodromy','geometry-canonical'],'Gamma-analysis':['entropy','normalizer'],'elliptic-analysis':['elliptic'],'recorder':['multiplication'],'finite-probability':['fairbit']};by={f:g for g,fs in groups.items()for f in fs};plans=[]
for s in services:
 hidden=[x['id']for x in services if by[x['family']]==by[s['family']]];visible=[x['id']for x in services if x['id']not in hidden]
 plans.append(dict(service=s['id'],family=s['family'],coarse_ancestry=by[s['family']],source_interface=s['input_schema'],target_interface=s['output_schema'],hidden_contracts=hidden,visible_contracts=visible,checker_budget=1,pending_residual='No exact typed action is expected when its entire current coarse ancestry is hidden. Full historical ancestry outside this frozen candidate slice is not a generalization test.'))
freeze=dump('trajectory/coarse-ancestry-plan-v1.json',dict(schema='Theory414CoarseAncestryHoldoutPlan-v1',automatic_promotions=0,before_execution=True,groups=groups,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),plans=plans))
rows=[]
for policy in ['typed-forward-full-scan','typed-reverse-full-scan']:
 for p in plans:
  visible=[s for s in services if s['id']in p['visible_contracts']];order=visible if policy=='typed-forward-full-scan'else list(reversed(visible));matches=[s['id']for s in order if s['id']==p['service']and s['input_schema']==p['source_interface']];assert matches==[]
  rows.append(dict(policy=policy,plan=p,terminal_class='bounded-no-path',actual_checker_calls=0,allocated_checker_budget=1,scanned_contracts=len(order),reopening='Restore that ancestry or supply an actual new typed adapter. No global impossibility or trained-policy conclusion.'))
dump('trajectory/coarse-ancestry-evaluation-v1.json',dict(schema='Theory414CoarseAncestryHoldoutEvaluation-v1',status='PASS',automatic_promotions=0,frozen_plan=freeze,rows=rows,operational_families=8,coarse_ancestries=5,actual_checker_calls=0,allocated_checker_budget_per_policy=8,training_ESS=0,learned_model_used=False,full_historical_ancestry_generalization=False,scope='All current contracts in each coarse ancestry hidden together; literal typed scans abstain at equal checker budgets. Separate supplemental16 symbolic holdout records, not16 new mathematical samples.'))
print('PASS16 coarse ancestry holdouts')
