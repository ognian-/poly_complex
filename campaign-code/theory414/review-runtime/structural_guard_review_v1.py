"""Independent dependency, consumer, malformed-input and admission boundaries."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=ROOT/'campaign-code/theory414/runtime'
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def verify(r):
 actual=pin(ROOT/r['path']);assert all(actual[k]==r[k]for k in ['bytes','sha256']),r['path']
ss=read(R/'candidate-service-contract-proposals-v1.json')['services']
def refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys() and isinstance(x['path'],str):yield x
  for v in x.values():yield from refs(v)
 elif isinstance(x,list):
  for v in x:yield from refs(v)
closure=[]
for s in ss:
 m=read(ROOT/s['dependency_manifest']['path']);names={r['path']for r in m['dependencies']};embedded=[];external=[]
 for r in m['dependencies']:
  verify(r)
  if not r['path'].endswith('.json'):continue
  for rr in refs(read(ROOT/r['path'])):
   p=ROOT/rr['path']
   if p.is_file() and p.resolve().is_relative_to(ROOT):
    verify(rr);name=str(p.relative_to(ROOT));assert name in names,(s['family'],name);embedded.append(name)
   else:external.append(rr['path'])
 closure.append(dict(family=s['family'],declared_dependencies=len(names),embedded_local_pins=len(set(embedded)),external_provenance_pins=sorted(set(external))))
tau=next(s for s in ss if s['family']=='tau-monodromy')
tm=read(ROOT/tau['dependency_manifest']['path'])
ancestor='campaign-code/theory413/root/marking/opposite-tau-sheets-output-v1.json'
assert ancestor in {x['path'] for x in tm['dependencies']}
assert 'campaign-code/theory412/analytic/regularized_normalizer_v1.py' in {x['path']for x in read(R/'normalizer-dependencies-v1.json')['dependencies']}

# Actual mutation of our ancestor copy, keeping its original pin, must refuse.
copy_path=D/'requests'/'tau-ancestor-copy-v1.json';copy_path.write_bytes((ROOT/ancestor).read_bytes())
copy_ref=pin(copy_path);m=copy.deepcopy(tm)
m['dependencies']=[copy_ref if r['path']==ancestor else r for r in m['dependencies']]
mp=dump(D/'requests'/'tau-copied-dependencies-v1.json',m)
oldbytes=copy_path.read_bytes();copy_path.write_bytes(b'['+oldbytes[1:])
request=ROOT/tau['positive']['path']
code='import sys;sys.path.insert(0,'+repr(str(R))+');from strict_adapter_v1 import main;raise SystemExit(main('+repr(mp['path'])+','+repr(mp['sha256'])+'))'
p=subprocess.run([sys.executable,'-B','-c',code,'--input',str(request)],cwd=ROOT,capture_output=True,text=True)
out=json.loads(p.stdout);assert p.returncode==2 and 'changed dependency' in out['reason']
mutation=dump(D/'responses'/'tau-ancestor-copy-mutation-rejection-v1.json',dict(exit_code=p.returncode,output=out,manifest=mp,actual_mutated_file=pin(copy_path),pre_mutation_pin=copy_ref))

# Duplicate receiver keys must not be collapsed before the actual strict adapter.
raw='{"schema":"'+tau['input_schema']+'","receiver":"Original-a-family-branch-tau-integral-rank10","loops":[],"receiver":"full-NS18"}'
rp=D/'requests'/'tau-duplicate-receiver-v1.json';rp.write_text(raw)
p=subprocess.run([sys.executable,'-B',tau['implementation']['path'],'--input',str(rp)],cwd=ROOT,capture_output=True,text=True)
out=json.loads(p.stdout);assert p.returncode==2 and 'duplicate JSON key' in out['reason']
duplicate=dump(D/'responses'/'tau-duplicate-receiver-rejection-v1.json',dict(exit_code=p.returncode,output=out,request=pin(rp)))

# Real loader must refuse an unadmitted candidate against inherited admission.
cfg=read(ROOT/'theory413-search-current-v1.json');cfg['checked_source_services']['manifest']=pin(R/'proposed-service-registry-v1.json')
cp=D/'requests'/'unadmitted-candidate-config-v1.json';dump(cp,cfg)
sys.path.insert(0,str(ROOT/'apoly'));import checked_source_service_qualified as backend
try:backend.load(cp)
except ValueError as e:admission=dict(status='REFUSED',reason=str(e),config=pin(cp),public_configuration_mutated=False)
else:raise AssertionError('Unadmitted candidate unexpectedly loaded')
assert 'mismatched service identity' in admission['reason']

op=ROOT/'campaign-code/theory414/root/opening/root-runtime-portfolio-v1.json';opening=read(op)
lit=read(R/'runtime-literal-coverage-v1.json')['rows']
assert {x['current_binding_index']for x in lit}==set(opening['literal_binding_obligations']['mandatory_literal_binding_indices']) and len(lit)==23
assert all(x['whole_binding_closed'] is False and x['full_parent_closed'] is False and x['original_predicates_preserved'] is True for x in lit)
disc=read(R/'discovery-consumer-passes-v1.json')['rows']
assert {(x['discovery_id'],x['consumer_test_ordinal'])for x in disc}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in opening['complete_current_discovery_consumers']}
assert len(disc)==8 and all(x['full_parent_closed'] is False and x['original_question_closed'] is False for x in disc)
src=read(R/'source-consumer-passes-v1.json')['rows'];source_ref=opening['complete_inputs']['source_consumer_probes'];verify(source_ref)
inherited=read(ROOT/source_ref['path'])
prior=inherited['rows'] if 'rows'in inherited else inherited['probes']
expected={(x['source_id'],x['consumer_test_ordinal'])for x in prior if x['consumer_test_ordinal']==87}
assert {(x['source_id'],x['consumer_test_ordinal'])for x in src}==expected and len(src)==4
assert all(x['original_source_predicate_closed'] is False and x['fresh_source_body_read'] is False and x['independent_execution_credit']==0 for x in src)
for x in lit+disc+src:
 for rr in refs(x):
  if (ROOT/rr['path']).is_file() and (ROOT/rr['path']).resolve().is_relative_to(ROOT):verify(rr)
suite=read(R/'frozen-suite-v1.json');evaluation=read(R/'trajectory/evaluation-v1.json')
for case in suite['cases']:
 if case['kind']=='whole-lineage':
  assert case['state_before']['visible_contracts']==[i for i,s in enumerate(ss)if s['family']!=case['family']]
 if case['kind']=='temporal':assert case['state_before']['visible_contracts']==[]
for policy,result in evaluation['policy_results'].items():
 assert result['actual_checker_calls']==result['allocated_checker_budget']==32
 for outcome in result['outcomes']:
  assert outcome['checker_calls']==outcome['allocated_checker_budget']
  if outcome['execution']:
   import gzip
   ref=outcome['execution']['stdout'];verify(ref);body=gzip.decompress((ROOT/ref['path']).read_bytes())
   assert sha256(body).hexdigest()==outcome['execution']['raw_stdout_sha256']
   response=json.loads(body);assert response['automatic_promotions']==0
   if outcome['terminal_class']=='invalid':assert response['status']=='GUARD_REJECTED'
   else:assert response.get('native_composable')is False
result=dict(schema='Theory414IndependentStructuralRuntimeReview-v1',status='PASS',automatic_promotions=0,dependency_closure=closure,ancestral_tau_operand_guard=mutation,duplicate_receiver_guard=duplicate,unadmitted_candidate_loader=admission,opening_portfolio=pin(op),consumer_coverage=dict(literal_bindings=23,discovery_consumers=8,source_consumers=4,whole_binding_closures=0,source_execution_credit=0),read_consistency=dict(entrypoint_compiled_from_verified_bytes=True,declared_dependencies_pre_post_checked=True,adapter_itself_assumed_pinned_for_direct_calls=True,public_backend_pins_adapter=True,atomic_transitive_snapshot=False,ABA_history_guarantee=False))
dump(D/'structural-guard-review-v1.json',result);print('PASS dependency closure, changed ancestor, duplicate key, admission rejection, complete23/8/4 consumers')
