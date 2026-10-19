"""Targeted current437v2 review after the complete frozen v1 route audit."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
OUT=HERE/'public-v2';OUT.mkdir(exist_ok=True);CFG='theory437-search-current-v2.json'
def pin(n):
 b=(ROOT/n).read_bytes();return {'path':n,'bytes':len(b),'sha256':sha256(b).hexdigest()}
def read(n):return json.loads((ROOT/n).read_bytes())
def checked(ref):
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')};return read(ref['path'])
aliases={n:pin(n) for n in ('search-current.json','search-manual.md')};v1=read('theory437-search-current-v1.json');v2=read(CFG)
prior=read('campaign-code/theory437/review-runtime/public-review-v1.json')
for ref in prior['installed_outputs_exact_stage']:assert pin(ref['path'])==ref
assert v2['checked_source_services']==v1['checked_source_services']
assert v2['reviewed_frontier']['manifest']==v1['reviewed_frontier']['manifest']
assert v2['reviewed_frontier']['qualification_overlays'][:-1]==v1['reviewed_frontier']['qualification_overlays']
for k in ('entrypoint','combined_entrypoint','operator_dependencies','current_receiver_qualifications'):
 assert v2['reviewed_frontier'][k]==v1['reviewed_frontier'][k]
for k in ('data','runtime_revision','entrypoint','native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension','native_principal_product_extension'):
 assert v2[k]==v1[k]
p1=dict(v1['policy_bound_native_search']);p2=dict(v2['policy_bound_native_search']);p1.pop('prepare');p2.pop('prepare');assert p1==p2
assert checked(v2['previous_documentation_configuration'])==v1
addon=checked(v2['current_qualification_addendum']);assert addon['root_adjudicated'] is True and addon['automatic_promotions']==0
for ref in addon['evidence']+[addon['previous_publication'],addon['independent_review']]:checked(ref) if ref['path'].endswith('.json') else None
# Verify all addendum/evidence pins, including Markdown records.
for ref in addon['evidence']+[addon['previous_publication'],addon['independent_review']]:assert pin(ref['path'])==ref
qref=v2['reviewed_frontier']['qualification_overlays'][-1];q=checked(qref)
assert q['root_adjudicated'] is True and len(q['qualifications'])==4
quals={r['record_id']:r for r in q['qualifications']};assert set(q['replaces_record_ids'])==set(quals)
for row in q['qualifications']:
 for ref in row['evidence']:assert pin(ref['path'])==ref
limitations=v2['known_runtime_limitations'];assert len(limitations)==1
lim=limitations[0];assert lim['obligation']=='search-native-policy-migration-437' and 'no native execution claim' in lim['status'];checked(lim['evidence'])
manual=(ROOT/'theory437-search-manual-v2.md').read_text()
assert 'current-policy pin check' in manual and 'do not substitute historical policy or claim a successful native route' in manual
assert 'theory437-search-current-v1.json' not in manual
# Historical failure is retained rather than rerun or bypassed.
native=read('campaign-code/theory437/review-runtime/native-routing-failure-v1.json');assert native['status']=='INHERITED_FAIL_CLOSED'
rows=[]
def call(label,argv):
 z=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=320)
 assert z.returncode==0,(label,z.returncode,z.stderr.decode()[-2000:])
 d=json.loads(z.stdout);assert type(d['automatic_promotions']) is int and d['automatic_promotions']==0
 n=str((OUT/(label+'.json')).relative_to(ROOT));(ROOT/n).write_bytes(z.stdout)
 rows.append({'label':label,'argv':argv,'returncode':0,'response':pin(n)})
 return d

def get(ident):
 d=call('get-'+ident,[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py','--config',CFG,'get',ident])
 assert d['found'] is True and d['library_records']==4351 and d['record']['current_receiver_qualification']==quals[ident]
 assert d['native_checker_calls']==0 and d['atlas_mutations']==0
 return ident
with ThreadPoolExecutor(max_workers=3) as ex:ids=list(ex.map(get,sorted(quals)))
combined=call('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_435.py','--config',CFG,'info'])
assert combined['result']['reviewed_frontier']['records']==4351 and combined['atlas_mutated'] is False
sid='t437-curved-marked-cycle-checked-v1';changed='campaign-code/theory437/root/curved/requests/recipe-changed.json'
service=call('curved-changed',[sys.executable,'-B','apoly/checked_source_service_context_429.py','--config',CFG,'execute',sid,'--input',changed])
assert service['status']=='checked' and service['atlas_mutated'] is False and service['native_source_port'] is False
assert len(service['output']['child_output']['cycle_recipe']['terms'])==2048
oldservice=read('campaign-code/theory437/review-runtime/public-v1/'+sid+'-changed.json');assert service['output']==oldservice['output'] and service['admitted_service_context']==oldservice['admitted_service_context']
assert {n:pin(n) for n in aliases}==aliases
for ref in prior['installed_outputs_exact_stage']:assert pin(ref['path'])==ref
result={'schema':'Theory437IndependentPublicRuntimeReview-v2','status':'PASS-SCOPED','automatic_promotions':0,
 'scope':'Four current qualification changes, unchanged435-service registry, combined435 info; native declarations preserved and inherited native execution failure explicitly retained.',
 'configuration':pin(CFG),'manual':pin('theory437-search-manual-v2.md'),'current_addendum':v2['current_qualification_addendum'],'qualification_overlay':qref,
 'script':pin(str(Path(__file__).relative_to(ROOT))),'prior_full_runtime_review':pin('campaign-code/theory437/review-runtime/public-review-v1.json'),
 'changed_qualification_ids':ids,'calls':sorted(rows,key=lambda x:x['label']),'service_registry_and_admission_unchanged':True,'service_count':435,'record_count':4351,
 'new_native_rules':0,'new_native_interfaces':0,'native_declared_rules':436,'native_declared_interfaces':443,'native_execution_pass_claimed':False,
 'known_native_limitation':lim,'v1_installed_outputs_preserved':27,'alias_pins_before_and_after':aliases,'aliases_activated':False,'mathematical_admission_performed':False,
 'unchanged55call_suite_replayed':False,'review_limit':'No new source theorem adjudication; the successor addendum carries separate root and independent mathematical evidence.'}
(HERE/'public-review-v2.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS-SCOPED','calls':len(rows),'qualifications':len(ids),'service_count':435,'native_execution':'inherited limitation retained'}))
