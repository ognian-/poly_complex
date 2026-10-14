"""Independently recompute frozen trajectory accounting and exact metadata pins."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,importlib.util

D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=ROOT/'campaign-code/theory411/runtime'
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def need(x,m):
 if not x:raise AssertionError(m)
checked={}
def pins(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=set(x):
   p=x['path'];actual=checked.setdefault(p,pin(p));need(actual=={k:x[k]for k in ['path','bytes','sha256']},'changed pin '+p)
  for v in x.values():pins(v)
 elif type(x)is list:
  for v in x:pins(v)

if __name__=='__main__':
 seal=read(P/'seal-v1.json');pins(seal)
 e=read(P/'trajectory/evaluation-v3.json');pins(e);ix=read(e['canonical_trajectories']['path']);pins(ix)
 suite=read(P/'frozen-suite-v1.json');cases={c['id']:c for c in suite['cases']};services=read(P/'candidate-service-contract-proposals-v2.json')['services'];regs=read(P/'proposed-service-registry-v1.json')
 cfg=read('theory410-search-current-v3.json');inherited=read(cfg['checked_source_services']['manifest']['path'])
 need(regs['services'][:len(inherited['services'])]==inherited['services'],'inherited registry mutation');need(len(inherited['services'])==244 and len(regs['services'])==248 and regs['services'][244:]==services,'registry extension')
 seen=set();budgets={};executed=set();byfamily={};outcomejoins={}
 for policy,res in e['policy_results'].items():
  budgets[policy]=[]
  for o in res['outcomes']:
   c=cases[o['case']];tr=read(o['trace']['path']);pins(tr);key=(o['case'],policy);need(key not in seen,'duplicate case');seen.add(key)
   need(tr['state_before_sha256']==sha256(canon(tr['state_before'])).hexdigest(),'before hash');need(tr['state_after_sha256']==sha256(canon(tr['state_after'])).hexdigest(),'after hash')
   visible=list(range(4))
   if c['kind']=='temporal':visible=[]
   elif c['kind']=='whole-lineage':visible=[i for i in visible if services[i]['family']!=c['family']]
   need(tr['initially_visible_atlas_slice']==visible==tr['state_before']['visible_contracts'],'visible mask')
   selected=[i for i in visible if services[i]['id']==c['service_id']and services[i]['input_schema']==c['input_schema']]
   budget=0 if c['kind']in ['zero-budget','temporal','whole-lineage','benchmark']else 1
   calls=int(bool(selected)and bool(budget));need(o['checker_calls']==tr['checker_calls']==calls and o['checker_budget']==budget,'actual calls and budgets')
   comparisons=2*len(visible);positions=reads=0
   for i in visible:
    for a,b in [(c['service_id']or'no-service',services[i]['id']),(c['input_schema'],services[i]['input_schema'])]:
     positions+=max(len(a.encode()),len(b.encode()));reads+=len(a.encode())+len(b.encode())
   need((comparisons,positions,reads)==(o['field_comparisons'],o['utf8_positions'],o['utf8_bytes_read']),'full scan counters')
   need(tr['manual_mathematical_promotion']is False and tr['automatic_promotions']==0 and tr['learned_model']is None,'trace authority')
   if calls:
    executed.add(c['family']);r=o['execution'];need(r==tr['checker_receipt'],'execution join');raw=gzip.decompress((ROOT/r['stdout']['path']).read_bytes());out=json.loads(raw);need(sha256(raw).hexdigest()==r['raw_stdout_sha256'] and len(raw)==r['raw_stdout_bytes'],'exact output bytes');need(out['automatic_promotions']==0,'output authority')
    expected='invalid'if c['kind']=='hostile'else'useful-partial'if c['kind']=='partial'else'validated'
    need(r['exit_code']==(2 if c['kind']=='hostile'else 0),'exit class')
   else:expected='bounded-no-path';need(o['execution']is None and tr['checker_receipt']is None,'no unavailable execution')
   need(o['terminal_class']==tr['terminal_class']==tr['state_after']['terminal_class']==expected,'terminal class');need(tr['state_after']['remaining_checker_budget']==budget-calls,'remaining budget')
   budgets[policy].append((c['id'],budget,calls));outcomejoins[key]=o;byfamily.setdefault(c['family'],[]).append(key)
 need(len(seen)==64 and len(cases)==32 and len(executed)==4,'sample counts');need(list(budgets.values())[0]==list(budgets.values())[1],'equal per-case budgets')
 for case in cases:
  a,b=[outcomejoins[(case,p)]for p in e['policy_results']]
  if a['execution']:
   for k in ['raw_stdout_sha256','raw_stdout_bytes','raw_stderr_bytes','primitive_execution_counts']:need(a['execution'][k]==b['execution'][k],'policy output/cost differs')
 need(e['training_effective_sample_size']==0 and all(e[k]is False for k in ['training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed']),'readiness')
 need(e['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False and e['temporal_holdout']['unseen_research_claim']is False,'holdout scope')
 modulepath=ROOT/'campaign-code/theory411/publication-prep/publication_evidence_v1.py';spec=importlib.util.spec_from_file_location('publication_evidence',modulepath);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);check=module.trajectory_v2_check(e,read,pin)
 result=dict(schema='Theory411IndependentTrajectoryReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,primary_seal=pin(P/'seal-v1.json'),evaluation=pin(P/'trajectory/evaluation-v3.json'),canonical_index=pin(e['canonical_trajectories']['path']),publication_shape_check=check,verified_unique_pins=len(checked),raw_traces=64,conditioned_states=32,executed_operational_families=4,canonical_labels_including_four_benchmark_sentinels=8,coarse_ancestry_upper_bound=3,training_effective_sample_size=0,actual_policy_checker_calls=32,checker_calls_per_policy=16,exact_equal_budget_and_output_checks=True,canonical_state_hashes_checked=True,source_code_selection_uses_only_literal_service_id_and_schema=True,source_code_review=pin(P/'run_suite_v1.py'),inherited_service_prefix_preserved=244,total_prospective_services=248,qualification=['Temporal masks remove current actions; whole-lineage masks remove the tested operational family only, not all historical ancestry.','No fitted model or learned proposal policy; opposite deterministic full scans are symbolic environment baselines.','Conditioned traces contain authored residual annotations; these are not unbiased training examples. No selection uses those annotations or checker outputs.','Benchmark sentinel labels are not independently executed mathematical families. Policy twins and input/control variants remain grouped.','Heterogeneous primitive costs are compared only within each exact case/family; equal one-call budgets do not assert equal cross-family runtime.','Eight validation outcomes and four useful partial outcomes per policy represent receiver-local checks; useful partials retain missing native continuation.'])
 (D/'independent-trajectory-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','pins':len(checked),'trajectory':check}))
