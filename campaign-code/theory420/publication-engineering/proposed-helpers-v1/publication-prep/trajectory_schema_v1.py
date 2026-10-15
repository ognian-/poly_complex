"""Validate the exact420 48-trace, 24-case symbolic experiment without recoding evidence."""
import json,posixpath,copy,re
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter,defaultdict

def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(path):
 need(type(path)is str and path,'Literal evidence path required')
 if PurePosixPath(path).is_absolute():
  need(path=='/home/ogi-agent/github/poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex','Unreviewed absolute source pin')
  return path
 need(posixpath.normpath(path)==path and '..'not in PurePosixPath(path).parts,'Noncanonical/escaped repository pin')
 return path
def canonical_pin(ref):return dict(path=canonical_path(ref['path']),bytes=ref['bytes'],sha256=ref['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def compared_output(response,pin):
 out=copy.deepcopy(response.get('output'))
 if type(out)is dict and 'dependencies'in out:
  for dep in out['dependencies']:
   path=dep.get('path','')
   if path.startswith('/tmp/poly-t420-source-snapshot-'):
    match=re.fullmatch(r'/tmp/poly-t420-source-snapshot-[^/]+/repository/(campaign-code/theory420/integral-history/signed-contraction-matrices-v1\.json\.gz)',path)
    need(match is not None,'Unreviewed temporary dependency projection')
    need(dep['sha256']==pin(match[1])['sha256'],'Snapshot dependency digest differs')
    dep['path']=match[1]
 return out
def validate(t,read,pin):
 need(t['schema']=='Theory420TrajectoryEvaluation-v1'and t['status']=='PASS','Current trajectory schema/status');zero(t,'evaluation');pin_tree(t,pin)
 need(t['training_effective_sample_size']==t['effective_sample_size']==t['independent_new_mathematical_families_claimed']==0,'No training/independent samples')
 need(t['learned_gain_claim']is False and t['readiness_gate']['RL']is False and t['readiness_gate']['supervised_ranking']is False,'No unadmitted learning gate')
 need(t['equal_producer_parameter_budgets']is True and t['cross_family_primitive_equivalence']is False,'Primitive comparison boundary')
 protocol=read(t['protocol']['path']);idx=read(t['canonical']['path']);zero(protocol,'protocol');zero(idx,'canonical');pin_tree(protocol,pin);pin_tree(idx,pin)
 need(protocol['schema']=='Theory420TrajectoryProspectiveProtocol-v1'and idx['schema']=='Theory420CanonicalTrajectories-v1','Exact current experiment')
 need(all(protocol[k]is False for k in ('training','reinforcement_learning','learned_proposal')),'Prospective authority')
 policies=protocol['policies'];need(set(policies)==set(t['policy_results'])=={'schema-first','lexical-contract-order'},'Two actual policies')
 cases=protocol['cases'];bycase={c['id']:c for c in cases};need(len(bycase)==len(cases)==t['distinct_operational_cases'],'Exact case identities')
 services=read(protocol['services']['path'])['services'];byservice={s['id']:s for s in services};need(len(byservice)==len(services)==6,'Six detached contracts')
 traces=idx['trajectories'];need(len(traces)==t['raw_traces']==len(cases)*len(policies),'Exact full trace count')
 seen=set();aggregates=defaultdict(Counter);by_pair={};families=set();partials={};outputs=defaultdict(list)
 for tr in traces:
  zero(tr,'trace');need(tr['schema']=='AtlasTrajectory-v1'and tr['campaign']=='Theory420','Trace identity');key=tr['policy'],tr['case_id'];need(key not in seen and key[0]in policies and key[1]in bycase,'Duplicate/unknown trace');seen.add(key);by_pair[key]=tr
  c=bycase[key[1]];need(tr['initial_state']==c['request']and tr['family_id']==c['lineage']and tr['goal']==c['goal']and tr['visible_mode']==c['mode'],'Literal prospective case changed')
  need(tr['bounded_by']==dict(configuration=protocol['configuration'],contract_manifest=protocol['services'],mode=c['mode'],checker_budget=c['checker_budget']),'Frozen boundaries differ')
  need(type(c['checker_budget'])is int and c['checker_budget']==protocol['checker_budget_per_case']==t['equal_checker_budget']==2,'Exact budget')
  visible=services if c['mode']=='current'else []if c['mode']=='temporal418'else[s for s in services if s['family']!=c['family']]
  ordered=sorted(visible,key=lambda s:(s['input_schema'],s['id'])if key[0]=='schema-first'else(s['id'],))
  proposed=[s['id']for s in ordered if s['input_schema']==c['request']['schema']]
  need(tr['typed_proposals']==proposed and len(tr['steps'])<=c['checker_budget'],'Visible typed proposals/budget')
  need(type(tr['reopening'])is str and bool(tr['reopening']),'No-path reopening required')
  previous=None
  for i,step in enumerate(tr['steps']):
   need(step['action']in proposed and step['checker_calls']==1,'Exact proposed action');s=byservice[step['action']]
   need(step['service_contract_sha256']==digest(s),'Original contract bytes/digest')
   request=c['request']if i==0 else dict(c['request'],budget=100000,checkpoint=previous['output']['checkpoint'])
   need(step['request']==request,'Literal current/continuation request changed')
   if i:need(c['id']=='quota-reachable-continuation'and previous['status']=='checked-partial','Only exact reachable quota continuation')
   response=read(step['response']['path']);zero(response,'response');need(step['deterministic_guard_result']==response['status'],'Guard/output disagreement')
   need(response['native_source_port']is False and response['atlas_mutated']is False and response['geometry_or_unsupplied_receiver_inferred']is False,'Detached response authority')
   if response.get('output')is not None:need(response['output'].get('native_composable')is False,'Detached child became native')
   outputs[key].append(response);previous=response;families.add(c['family'])
  if not proposed:need(not tr['steps']and tr['terminal']=='bounded-no-path'and tr['remaining']==c['goal'],'Exact typed absence')
  elif c['request']['receiver']=='different-geometric-receiver':need(len(tr['steps'])==1 and previous['status']=='guard-rejected'and tr['terminal']=='hostile-abstention','Hostile exact receiver rejection')
  elif c['goal']=='original-marked-Hodge-or-open-localization-class':need(len(tr['steps'])==1 and previous['status']in('checked','checked-partial')and tr['terminal']=='useful-partial'and tr['remaining']==c['goal'],'Partial must preserve missing geometric target')
  else:need(previous['status']=='checked'and tr['terminal']=='literal-target-checked'and tr['remaining']is None,'Bounded literal success')
  if c['id']=='quota-reachable-continuation':need(len(tr['steps'])==2,'Actual two-step continuation required')
  aggregates[key[0]][tr['terminal']]+=1;aggregates[key[0]]['calls']+=len(tr['steps'])
 for policy in policies:
  counts=dict(aggregates[policy]);calls=counts.pop('calls');actual=t['policy_results'][policy]
  need(counts==actual['terminal_classes']and calls==actual['actual_checker_calls']and counts['useful-partial']==actual['useful_partials'],'Actual aggregate mismatch');partials[policy]=counts['useful-partial']
 for c in cases:
  x,y=(by_pair[p,c['id']]for p in policies)
  need(x['terminal']==y['terminal']and x['remaining']==y['remaining']and len(x['steps'])==len(y['steps']),'Equal-budget outcome mismatch')
  need([s['request']for s in x['steps']]==[s['request']for s in y['steps']],'Equal producer requests')
  # Duration/environment fields can differ; compare actual mathematical outputs
  # and status while retaining every original full response by its byte pin.
  a,b=(outputs[p,c['id']]for p in policies)
  need([r['status']for r in a]==[r['status']for r in b]and[compared_output(r,pin)for r in a]==[compared_output(r,pin)for r in b],'Equal mathematical result mismatch')
 need(len(families)==t['coarse_executable_families']==6,'Actual operational family quotient')
 leak=t['leakage_audit'];need(leak['training_rows']==0 and leak['companion_receipts_collapsed']is True and leak['producer_conditioned_manual_cases']is True and leak['independent_generalization_claim']is False,'Leakage/conditioning boundary')
 need(t['temporal_holdout']==dict(training_through=418,new419_contracts_hidden=6,bounded_no_path_per_policy=6),'Temporal holdout')
 need(t['whole_lineage_holdout']==dict(lineages=['ns-one-long','original-cech-fv'],bounded_no_path_per_policy=2),'Whole-lineage holdout')
 need(t['hostile_abstention_per_policy']==6 and t['unknown_marking_abstention_per_policy']==1,'Hostile/unknown aggregate')
 return dict(canonical_trajectory_states=len(cases),symbolic_trajectory_traces=len(traces),actual_policy_checker_calls=sum(t['policy_results'][p]['actual_checker_calls']for p in policies),executed_mathematical_families=len(families),training_ESS=0,readiness_gate=False,useful_partials_by_policy=partials)
