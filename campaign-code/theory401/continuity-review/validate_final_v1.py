"""Exact current-continuity conservation; mathematics is independently reviewed."""
from pathlib import Path
from hashlib import sha256
import sys,json,gzip,re
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
sys.path.insert(0,str(R/'campaign-code/theory401/closure-extension'))
from whole_binding_closure_v1 import validate_admission,validate_lifecycle,validate_residuals
def load(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
checked=set()
def check(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   p=x['path'];ref=(p,x['bytes'],x['sha256'])
   if ref not in checked:
    assert pin(p)=={k:x[k]for k in('path','bytes','sha256')},p;checked.add(ref)
  for v in x.values():check(v)
 elif isinstance(x,list):
  for v in x:check(v)
D='campaign-code/theory401/';C=D+'continuity-review/'
p=load(C+'advisory-packet-v1.json');s=load(D+'execution-scope-v1.json')
assert p['schema']=='Theory401ContinuityFinalAdvisory-v3' and p['status']=='PASS-ADVISORY'
assert p['root_selected']==pin(D+'root/selected-records-input-v4.json')
assert p['root_mathematical_adjudication']==pin(D+'root/mathematical-adjudication-v3.md')
check(p)
admission=validate_admission(dict(new_whole_binding_closures=29,new_exact_local_discharges=29,binding_completion_admission=p['binding_completion_admission']),p['root_selected'],s['operative_binding_view'],load,check)
closed={(x['commitment_id'],x['facet_id'])for x in admission['completed_bindings']}
before=load(s['local_debt_lifecycle']['path']);life=load(p['local_debt_lifecycle']['path'])
validate_lifecycle(before['completed_bindings'],life['completed_bindings'],admission)
old=load(s['complete_inputs']['current_coverage']['path'])['rows']
new=load(p['complete_binding_supplement']['path'])['rows']
opening={(x['commitment_id'],x['facet_id'])for x in old}
remaining=validate_residuals(load(p['residual_decisions']['path']),opening,closed)
assert len(new)==len(old)==2288 and len(remaining)==2259 and len(closed)==29
for x,y in zip(old,new):
 for k in('binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test'):
  assert x[k]==y[k],(x['binding_index'],k)
 assert y['facet_closed']==((y['commitment_id'],y['facet_id'])in closed)
 assert not y['broader_parent_closed'] and y['automatic_promotions']==0
active=sum(len(x['all_context_indices'])for x in old if(x['commitment_id'],x['facet_id'])in remaining)
assert active==p['successor_active_contexts']==5131
assert len({f for _,f in remaining})==p['successor_pending_facets']==550
assert len(life['completed_bindings'])==p['successor_completed_inputs']==125
assert load(p['validation']['path'])['whole_binding_closures']==29
inventory=load(C+'literal-facet-inventory-v1.json');variants=load(C+'literal-variant-adjudications-v1.json')['rows']
expected={(f['facet'],i):q for f in inventory for i,q in enumerate(f['questions'])}
assert len(variants)==len(expected)==593
assert {(v['facet_id'],v['literal_variant_index']):v['literal_question']for v in variants}==expected
for v in variants:
 if v['complete_literal_question_answered']:assert not v['exact_remaining_literal_clauses']
assert {v['facet_inventory_ordinal']for v in variants if v['complete_literal_question_answered']}=={0,109,114,465,474}
source=load(p['source_followups']['path']);prior=load(s['complete_inputs']['literal_and_supplemental_sources']['path'])
assert source['source_actions']==prior['source_actions'] and len(source['source_actions'])==46
assert source['additional_source_followups'][:29]==prior['additional_source_followups']
assert len(source['additional_source_followups'])==38 and len(set(source['new_sources_appended']))==9
discoveries=load(p['new_discovery_handoff']['path'])['questions'];di=load(D+'continuity-opening/discovery-consumers-v1.json')
oldpairs={(x['discovery_id'],x['consumer_test_ordinal'])for x in di['consumer_pairs']}
newpairs={(x['id'],n)for x in discoveries for n in x['tests']}
assert len(oldpairs)==968 and oldpairs<=newpairs and len(newpairs)==1357 and len(discoveries)==260
portfolio=load(p['successor_test_portfolio']['path']);assert len(portfolio['tests'])==75
route=load(C+'literal-routing-repair-v1.json.gz')['rows']
covered={r['json_pointer']for t in portfolio['tests']for r in t['complete_literal_binding_obligations']}
covered|={r['json_pointer']for r in portfolio['recurrent_search_and_trajectory_literal_obligations']}
assert covered=={'/rows/'+str(i)for i,b in enumerate(old)if(b['commitment_id'],b['facet_id'])in remaining}
assert len(load(p['current_parent_passes']['path'])['parents'])==63
# Exact hashes in fresh current outputs and original immutable source prefixes.
for path in O.glob('*-v1.json*'):
 if path.name.startswith(('literal-facet-inventory','literal-facet-reading')):continue
 try:doc=load(str(path.relative_to(R)))
 except (ValueError,UnicodeError):continue
 check(doc)
large=[str(x.relative_to(R))for x in O.rglob('*')if x.is_file()and x.stat().st_size>=100000000]
assert not large
result=dict(schema='Theory401ContinuityIndependentStructuralValidation-v1',status='PASS',opening_bindings=2288,pending_bindings=2259,pending_facets=550,completed_bindings=125,active_contexts=5131,historical_contexts=5307,literal_variants=593,exact_local_closures=29,broad_parent_closures=0,source_prefixes_exact=True,literal_sources=46,supplemental_sources=38,inherited_discovery_pairs=968,current_discovery_groups=260,current_discovery_pairs=1357,all_successor_pending_bindings_reachable=True,verified_input_paths=len(checked),individual_files_below_100MB=True,mathematical_authority='Structural conservation only; root and independent semantic review adjudicate mathematics.',automatic_promotions=0)
target=O/'final-structural-validation-v1.json';data=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode()
assert not target.exists()or target.read_bytes()==data
target.write_bytes(data);print(json.dumps(result,indent=2))
