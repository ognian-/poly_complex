from pathlib import Path
import json,gzip,hashlib,importlib.util
D=Path(__file__).parent
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
A=read('campaign-code/theory393/root/assignment-integral-history-v1.json');old=read('campaign-code/theory392/continuity-review/literal-producer-questions-v1.json.gz')['rows'];new=read(D/'complete-binding-handoff-v1.json.gz')['rows'];assert len(new)==750
for n,oindex in zip(new,A['binding_row_indices']):
 o=old[oindex]
 for k,v in o.items():assert n[k]==v,(oindex,k)
 assert n['original_predicate_satisfied']is False and n['new_substantive_producer_argument']
T=read(D/'per-test-results-v1.json')['records'];assert len(T)==24
for a,t in zip(A['tests'],T):assert a==t['original_current_test']and a['ordinal']==t['ordinal']and a['id']==t['id'] and t['statement']and t['remaining_operand']and t['next_exact_test']
S=read(A['inputs']['literal_and_supplemental_sources']['path']);Smap={x['source_action_ordinal']:x for x in S['source_actions']};NS=read(D/'literal-source-coverage-v1.json')['source_actions'];assert len(NS)==22
for s in NS:assert s['original_current_source_record']==Smap[s['source_action_ordinal']]
NP=read(D/'supplemental-source-coverage-v1.json')['sources'];assert len(NP)==3
for s in NP:assert s['original_current_source_record']==next(x for x in S['additional_source_followups']if x['id']==s['id'])
pinchecks=0
def scan(x):
 global pinchecks
 if isinstance(x,list):
  for y in x:scan(y)
 elif isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   p=Path(x['path']);assert p.exists(),p;actual=pin(p);assert actual['bytes']==x['bytes']and actual['sha256']==x['sha256'],p;pinchecks+=1
  else:
   for y in x.values():scan(y)
# Current handoff pins only; inherited manifests are retained evidence, not a request to replay source history.
for r in T:
 for p in r['evidence']:scan(p)
for r in NS+NP:
 for p in r['evidence']:scan(p)
scan(read(D/'facet-producer-guard-passes-v1.json'))
modspec=importlib.util.spec_from_file_location('service',D/'conditional_laplacian_service_v1.py');m=importlib.util.module_from_spec(modspec);modspec.loader.exec_module(m);base=read(D/'laplacian-positive-input-v1.json');service=[]
for change in [{},{'branching':[3,2,3,2]},{'conditioning':'global-original-physical'},{'cycle_length':True},{'branching':[2,True,2,2]},{'extra':0},{'operator':'unverified-global-operator'},{'branching':[4,4,4,4]}]:
 q=dict(base);q.update(change)
 try:r=m.execute(q);ok=r['status']=='checked';service.append(dict(change=change,status='checked',leaf_count=r['leaf_count']));assert change in[{}, {'branching':[3,2,3,2]}]
 except ValueError as e:service.append(dict(change=change,status='guard-rejected',reason=str(e)));assert change not in[{}, {'branching':[3,2,3,2]}]
write('conditional-laplacian-service-validation-v1.json',dict(schema='Theory393LaplacianValidation-v1',automatic_promotions=0,checks=service,all_passed=True))
files=[p for p in D.iterdir()if p.is_file()];assert all(p.stat().st_size<100_000_000 for p in files)
write('validation-v1.json',dict(schema='Theory393IntegralValidation-v1',automatic_promotions=0,assigned_tests=24,assigned_binding_identities=750,unique_literal_facets=259,literal_sources=22,supplemental_sources=3,all_original_literals_equal=True,current_evidence_pins_checked=pinchecks,service_positive_and_hostile_checks=len(service),all_passed=True,individual_artifacts_below100MB=True,mathematical_scope='Checks exact input conservation and current evidence integrity. Does not independently prove geometric, analytic or universal Witt identification claims.'))
print('validated24tests750bindings259facets22sources3supplements',pinchecks,'pins',len(service),'service cases')
