"""Recompute actual trace, typed-output, mask, budget and family accounting."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse,copy,gzip,json,importlib.util
from independent_runtime_review_v1 import ROOT,D,P,read,pin,dump,need
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
checked={}
def pins(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():
   p=x['path'];actual=checked.setdefault(p,pin(p));need(actual=={k:x[k]for k in ['path','bytes','sha256']},'changed pin '+p)
  for v in x.values():pins(v)
 elif type(x)is list:
  for v in x:pins(v)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--role-map',required=True);args=ap.parse_args();rolemap=read(args.role_map);pins(read(P/'seal-v1.json'));pins(rolemap)
 e=read(rolemap['roles']['evaluation']['path']);pins(e);ix=read(e['canonical_trajectories']['path']);pins(ix)
 suite=read(P/'frozen-suite-v1.json');cases={c['id']:c for c in suite['cases']};services=read(rolemap['roles']['reviewed_contracts']['path'])['services'];frozen_services=read(suite['contracts']['path'])['services']
 # v2 contract metadata adds no execution changes; the frozen executable subset is identical.
 for a,b in zip(services,frozen_services):
  for k in ['id','family','implementation','dependencies','input_schema','output_schema','environment','arguments']:need(a[k]==b[k],'changed executable contract '+k)
 regs=read(P/'proposed-service-registry-v1.json');cfg=read('theory411-search-current-v1.json');old=read(cfg['checked_source_services']['manifest']['path']);need(len(old['services'])==248 and regs['services'][:248]==old['services'],'inherited prefix');need(regs['services'][248:]==services and len(regs['services'])==251,'extension')
 seen=set();budgets={};executed=set();outcomejoins={};alltraces=[];summaries={}
 for policy,res in e['policy_results'].items():
  budgets[policy]=[];counts=Counter();calls_total=0
  for o in res['outcomes']:
   c=cases[o['case']];tr=read(o['trace']['path']);pins(tr);key=(c['id'],policy);need(key not in seen,'duplicate');seen.add(key);alltraces.append(tr)
   need(tr['state_before_sha256']==sha256(canon(tr['state_before'])).hexdigest(),'before hash');need(tr['state_after_sha256']==sha256(canon(tr['state_after'])).hexdigest(),'after hash')
   visible=list(range(3))
   if c['kind']=='temporal':visible=[]
   elif c['kind']=='whole-lineage':visible=[i for i in visible if services[i]['family']!=c['family']]
   need(tr['initially_visible_atlas_slice']==visible==tr['state_before']['visible_contracts'],'visibility')
   selected=[i for i in visible if services[i]['id']==c['service_id']and services[i]['input_schema']==c['input_schema']]
   budget=0 if c['kind']in ['zero-budget','temporal','whole-lineage','benchmark']else 1;calls=int(bool(selected)and bool(budget));need(o['checker_calls']==tr['checker_calls']==calls and o['checker_budget']==budget,'allocation')
   comparisons=2*len(visible);positions=reads=0
   for i in visible:
    for a,b in [(c['service_id']or'no-service',services[i]['id']),(c['input_schema'],services[i]['input_schema'])]:positions+=max(len(a.encode()),len(b.encode()));reads+=len(a.encode())+len(b.encode())
   need((comparisons,positions,reads)==(o['field_comparisons'],o['utf8_positions'],o['utf8_bytes_read']),'full scan counters');need(tr['manual_mathematical_promotion']is False and tr['automatic_promotions']==0 and tr['learned_model']is None,'authority')
   svc=next((s for s in services if s['id']==c['service_id']),None)
   if svc:
    expected_target='native-tail-unsupplied'if c['kind']=='partial'else svc['output_schema'];need(tr['target_interface']==tr['state_before']['target_interface']==expected_target,'typed target')
   if calls:
    executed.add(c['family']);r=o['execution'];need(r==tr['checker_receipt'],'receipt join');raw=gzip.decompress((ROOT/r['stdout']['path']).read_bytes());out=json.loads(raw);need(sha256(raw).hexdigest()==r['raw_stdout_sha256']and len(raw)==r['raw_stdout_bytes'],'actual output');need(out['automatic_promotions']==0,'output promotion')
    expected='invalid'if c['kind']=='hostile'else'useful-partial'if c['kind']=='partial'else'validated';need(r['exit_code']==(2 if c['kind']=='hostile'else 0),'exit class')
    if c['kind']!='hostile':need(out['schema']==svc['output_schema'],'actual output type')
   else:expected='bounded-no-path';need(o['execution']is None and tr['checker_receipt']is None,'no unavailable call');need(tr['reopening'],'no-path reopening')
   need(o['terminal_class']==tr['terminal_class']==tr['state_after']['terminal_class']==expected,'terminal');need(tr['state_after']['remaining_checker_budget']==budget-calls,'remaining budget')
   counts[expected]+=1;calls_total+=calls;budgets[policy].append((c['id'],budget,calls));outcomejoins[key]=o
  need(calls_total==12 and dict(counts)=={'validated':6,'invalid':3,'useful-partial':3,'bounded-no-path':13},'policy outcomes');summaries[policy]=dict(actual_calls=calls_total,terminal_classes=dict(counts))
 need(len(seen)==50 and len(cases)==25 and len(executed)==3,'sample counts');need(list(budgets.values())[0]==list(budgets.values())[1],'equal budgets')
 for case in cases:
  a,b=[outcomejoins[(case,p)]for p in e['policy_results']]
  if a['execution']:
   for k in ['raw_stdout_sha256','raw_stdout_bytes','raw_stderr_bytes','primitive_execution_counts']:need(a['execution'][k]==b['execution'][k],'unequal output/cost')
 # Canonical package may store trace references; join exact current trace content or hashes.
 need(ix['raw_records']==50 and ix['canonical_typed_states']==25 and ix['executed_families']==3 and ix['training_effective_sample_size']==0,'canonical counts')
 need(e['training_effective_sample_size']==0 and all(e[k]is False for k in ['training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed']),'readiness');need(e['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False and e['temporal_holdout']['unseen_research_claim']is False,'holdout scope')
 modulepath=ROOT/'campaign-code/theory412/publication-prep/publication_evidence_v1.py';spec=importlib.util.spec_from_file_location('pub',modulepath);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);bridge=mod.trajectory_v2_check(e,read,pin)
 result=dict(schema='Theory412IndependentTrajectoryReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,primary_seal=pin(P/'seal-v1.json'),role_map=pin(args.role_map),evaluation=pin(rolemap['roles']['evaluation']['path']),canonical_index=pin(e['canonical_trajectories']['path']),publication_shape_check=bridge,verified_unique_pins=len(checked),raw_traces=50,conditioned_states=25,executed_operational_families=3,unexecuted_benchmark_labels=4,coarse_ancestry_upper_bound=3,training_effective_sample_size=0,actual_policy_checker_calls=24,checker_calls_per_policy=12,policy_summaries=summaries,exact_equal_budget_and_output_checks=True,canonical_state_hashes_checked=True,actual_output_types_checked=True,source_code_selection_uses_only_literal_service_id_and_schema=True,source_code_review=pin(P/'run_suite_v1.py'),inherited_service_prefix_preserved=248,total_prospective_services=251,qualifications=['Repaired targets and pre-execution residual metadata are retrospective corrections; no selections, calls, raw output or primitive cost changed. They are not prospective policy features.','Temporal masks remove the current services; operational-family masks are not an exhaustive hidden-ancestry holdout.','No model fitting or learned proposal. Opposite deterministic full scans audit the environment.','Conditioned authored cases and companion outputs are grouped; benchmark labels are not independently executed families.','Per-case budgets and within-family primitive counts agree; no common cross-family unit of work is asserted.','All useful partials retain a missing native continuation. Root admission and actual postactivation public validation remain separate.'])
 dump(D/'independent-trajectory-review-v1.json',result);print(json.dumps(dict(status='PASS',pins=len(checked),bridge=bridge)))
