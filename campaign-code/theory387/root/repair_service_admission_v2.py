"""Versioned metadata repair; no implementation or mathematical result changes."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys
R=Path(__file__).resolve().parents[3];B='campaign-code/theory387/root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 z=(R/p).read_bytes();return dict(path=p,bytes=len(z),sha256=sha256(z).hexdigest())
def put(p,x,raw=False):
 z=x.encode() if raw else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();assert len(z)<100_000_000
 f=R/p
 if f.exists():assert f.read_bytes()==z,p
 else:f.write_bytes(z)
 return pin(p)
old=B+'checked-service-admission-v1.json';a=read(old);assert a['schema']=='RootCheckedServiceAdmission-v1';a.update(schema='CheckedSourceServiceAdmission-v1',previous_unloadable_admission=pin(old),repair='Use the exact schema required by the unchanged qualified public dispatcher. All134 decision IDs, hashes, receiver guards and service bytes are unchanged.',dispatcher=pin('apoly/checked_source_service_qualified.py'))
assert a['decisions']==read(old)['decisions']
admission=put(B+'checked-service-admission-v2.json',a)
p='theory387-search-current-v1.json';c=read(p);c.update(schema='Theory387CurrentSearch-v2',documentation_revision='theory387-v2',immutable_configuration='theory387-search-current-v2.json',immutable_manual='theory387-search-manual-v2.md',manual='theory387-search-manual-v2.md',previous_documentation_configuration=pin(p),documentation_change='Correct the checked-service admission schema for actual public dispatch. Mathematics, all134 service contracts, reviewed library, atlas, grammar, coordinates and native runtime are unchanged.',status='Theory387 reviewed frontier; v2 repairs public checked-service admission metadata; actual validation/closure recorded separately.')
c['historical_theory387_v1_service_admission']=c['checked_source_services']['admission'];c['checked_source_services']['admission']=admission
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('theory387-search-current-v1.json','theory387-search-current-v2.json')
cfg=put('theory387-search-current-v2.json',c)
manual=(R/'theory387-search-manual-v1.md').read_text().replace('theory387-search-current-v1.json','theory387-search-current-v2.json')
manual+='\nThe v2 deployment corrects the service-admission schema used by public dispatch. The earlier configuration and failed deployment receipts remain historical evidence; mathematical claims, service implementations and native rules are unchanged.\n'
man=put('theory387-search-manual-v2.md',manual,raw=True)
# Verify the literal public loader before moving aliases; listing executes no checker.
sys.path.insert(0,str(R/'apoly'));import checked_source_service_qualified as runtime
services,_,_,quals=runtime.load(str(R/cfg['path']))
assert len(services)==134 and services==read('atlas-deltas/theory387/checked-source-services-v1.json')['services'] and set(quals)=={'t384-angular','t385-angular'}
repair=put('theory387-search-deployment-repair-v1.json',dict(schema='Theory387SearchDeploymentRepair-v1',status='ROOT-ADMITTED-PUBLIC-LOADER-CHECKED',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,initial_publication=pin('theory387-scoped-math-publication-v1.json'),old_configuration=pin(p),old_manual=pin('theory387-search-manual-v1.md'),old_admission=pin(old),new_configuration=cfg,new_manual=man,new_admission=admission,failure=pin('campaign-code/theory387/review-runtime/manual-validation/failed-public-deployment-v1.json'),actual_loader_contracts=134,old109_prefix_unchanged=True,new_service_implementations=0,new_math_records=0,new_native_rules=0,new_native_interfaces=0,decision='Repair only the misspelled literal admission schema. The unchanged public loader now verifies all134 decisions and required current receiver qualifications. Literal recipes and actual executions still require independent postrepair validation.'))
# Current successor metadata changes; every mathematical question/context stays literal.
p='planning/after-theory387/scope-v1.json';s=read(p);prior=copy.deepcopy(s)
s.update(scope_id='after-theory387-complete-scope-v2',previous_publication_scope=pin(p),historical_theory387_v1_current_manual=s['current_manual'],historical_theory387_v1_current_search_configuration=s['current_search_configuration'],current_manual=man,current_search_configuration=cfg,current_search_deployment_repair=repair,historical_inherited_complete_scope_rule=s.get('complete_scope_rule'),complete_scope_rule='Execute all57 current successor tests and every literal commitment/source followup:63 broad parents,556 operative facets,2290 live bindings,46 source actions,5307 contexts and94 completed whole inputs. Consume all63 Theory387 clauses as inputs. Historical counts remain evidence; operative_binding_view and actual_theory387_successor_freeze govern current coverage.')
assert s['questions']==prior['questions'] and s['opening_prefix']==prior['opening_prefix'] and s['operative_binding_view']==prior['operative_binding_view']
z=(json.dumps(s,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode();assert len(z)<100_000_000
q=R/'planning/after-theory387/scope-v2.json'
if q.exists():assert q.read_bytes()==z
else:q.write_bytes(z)
put(B+'current-scope-deployment-qualification-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,historical_scope=pin(p),current_scope=pin('planning/after-theory387/scope-v2.json'),deployment_repair=repair,all_mathematical_questions_unchanged=True,all_contexts_unchanged=True,all_operative_and_completed_bindings_unchanged=True,ledger_prefix_unchanged=True,successor_opened=False,current_counts=dict(parents=63,facets=556,bindings=2290,source_actions=46,contexts=5307,completed_inputs=94,tests=57),decision='Select the v2 manual/configuration and qualify stale inherited operational counts without rewriting a historical question or its evidence. The v1 publication scope remains immutable.'))
print('REPAIR READY: explicit public loader134 PASS; immutable successor v2 preserves every question')
