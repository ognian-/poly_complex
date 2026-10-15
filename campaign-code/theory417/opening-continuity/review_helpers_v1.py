#!/usr/bin/env python3
"""Independent actual-schema guards for417 opening helpers; no installation."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory417/publication-engineering'))
import prepare_opening_scope_v2 as opening
import verify_predecessor_v1 as predecessor
from opening_completeness_v1 import literal_role_views,discovery_role_views
from opening_count_partition_v1 import derive
from predecessor_invariants_v1 import verify_native,verify_coverage_qualification

def read(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
 p=OUT/name;b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(str(p.relative_to(ROOT)))
rejections=[]
def reject(label,fn):
 try:fn()
 except (AssertionError,ValueError,KeyError,FileNotFoundError):rejections.append(label)
 else:raise AssertionError('Hostile accepted: '+label)
def mutate_test(label,obj,change,fn):
 x=copy.deepcopy(obj);change(x);reject(label,lambda:fn(x))
inputs=['research-frontier-current.json','search-current.json','search-manual.md','discovery-frontier/commitments-v1.jsonl']
before={p:pin(p)for p in inputs}
actual=predecessor.verify();cap=read('campaign-code/theory417/publication-engineering/predecessor-input-pins-v1.json')
inv=read('campaign-code/theory417/opening-continuity/advisory-packet-v1.json');P=inv['complete_inputs']['complete_successor_portfolio'];portfolio=read(P['path']);tests=portfolio['tests'];roles=inv['role_test_ordinals']
B=portfolio['complete_binding_handoff'];RT=portfolio['complete_receiver_routing'];bindings=read(B['path'])['rows'];routing=read(RT['path'])['rows'];D=portfolio['new_discovery_handoff'];discoveries=read(D['path'])
C=inv['complete_inputs']['complete_context_inventory'];contexts=read(C['path'])['contexts'];V=inv['complete_inputs']['operative_partition'];view=read(V['path'])
assert derive(contexts,view)['active_contexts']==5070
for label,change in [
 ('partition-duplicate-pending',lambda x:x['operative_pairs'].append(x['operative_pairs'][0])),
 ('partition-overlap-completed',lambda x:x['completed_local_pairs'].append(x['operative_pairs'][0])),
 ('partition-lost-completed',lambda x:x['completed_local_pairs'].pop()),
 ('partition-string-pair',lambda x:x['operative_pairs'].__setitem__(0,'bad'))]:mutate_test(label,view,change,lambda x:derive(contexts,x))
assert opening.validate_routing(roles,tests)==roles
for label,change in [
 ('role-missing-test',lambda x:x['root-marking'].pop()),
 ('role-duplicate-test',lambda x:x['root-runtime'].append(87)),
 ('role-boolean-ordinal',lambda x:x['integral-history'].__setitem__(0,True)),
 ('role-outside-ordinal',lambda x:x['root-runtime'].__setitem__(0,90)),
 ('role-invalid-name',lambda x:x.update({'../bad':x.pop('root-runtime')}))]:mutate_test(label,roles,change,lambda x:opening.validate_routing(x,tests))
call_literal=lambda r:literal_role_views(roles,tests,bindings,r,B,RT,P)
literal=call_literal(routing)
assert {k:len(v['mandatory_literal_binding_indices'])for k,v in literal.items()}=={'analytic':1450,'geometry':1028,'integral-history':1815,'root-marking':13,'root-runtime':23}
assert sum(len(v['peer_only_owned_bindings'])for v in literal.values())==88
for label,change in [
 ('literal-lost-row',lambda x:x.pop()),
 ('literal-wrong-identity',lambda x:x[0].update(facet_id='changed')),
 ('literal-wrong-index',lambda x:x[0].update(current_array_index=1)),
 ('literal-unmapped-owner',lambda x:x[0].update(execution_owner='missing-role')),
 ('literal-no-producer',lambda x:x[0].update(current_changed_producer_test_ordinals=[])),
 ('literal-duplicate-producer',lambda x:x[0]['current_changed_producer_test_ordinals'].append(x[0]['current_changed_producer_test_ordinals'][0])),
 ('literal-boolean-producer',lambda x:x[0].update(current_changed_producer_test_ordinals=[True]))]:mutate_test(label,routing,change,call_literal)
call_disc=lambda d:discovery_role_views(roles,tests,d,D)
dviews=call_disc(discoveries);assert sum(map(len,dviews.values()))==4604
for label,change in [
 ('discovery-duplicate-identity',lambda x:x['questions'].append(x['questions'][0])),
 ('discovery-no-consumer',lambda x:x['questions'][0].update(declared_primary_next_questions_by_consumer={})),
 ('discovery-lost-identity',lambda x:x['questions'].pop()),
 ('discovery-zero-padded-ordinal',lambda x:x['questions'][0]['declared_primary_next_questions_by_consumer'].update({'01':'hostile'})),
 ('discovery-outside-consumer',lambda x:x['questions'][0]['declared_primary_next_questions_by_consumer'].update({'90':'hostile'}))]:mutate_test(label,discoveries,change,call_disc)
cfg=read(cap['roles']['configuration']['path']);native=verify_native(cfg,cap,predecessor.checked,predecessor.pin)
for label,change in [
 ('native-missing416component',lambda x:x.pop('native_recorder_continuation_extension')),
 ('native-aggregate-as-source',lambda x:x['runtime_revision'].update(native_rules=434)),
 ('native-automatic-promotion',lambda x:x['native_recorder_continuation_extension'].update(automatic_promotions=1)),
 ('native-cross-component-cast',lambda x:x['native_recorder_continuation_extension'].update(cross_component_casts=1)),
 ('native-renamed-interface',lambda x:x['native_recorder_continuation_extension'].update(interfaces=['changed'])),
 ('native-old-entrypoint',lambda x:x.update(entrypoint='apoly/current_atlas_search_415.py'))]:mutate_test(label,cfg,change,lambda x:verify_native(x,cap,predecessor.checked,predecessor.pin))
coverage=verify_coverage_qualification(cap['roles'],predecessor.checked)
qpath=cap['roles']['count_semantics_qualification']['path'];q=read(qpath);oldpath=q['coverage']['path'];newpath=q['qualified_coverage']['path'];base_docs={p:read(p)for p in [qpath,oldpath,newpath]}
def coverage_case(label,path,change):
 docs={k:copy.deepcopy(v)for k,v in base_docs.items()};change(docs[path]);reject(label,lambda:verify_coverage_qualification(cap['roles'],lambda r:docs.get(r['path'])if r['path']in docs else predecessor.checked(r)))
coverage_case('coverage-invent-old-zero',oldpath,lambda x:x.update(active_contexts=0))
coverage_case('coverage-wrong-current-count',newpath,lambda x:x.update(active_contexts=5071))
coverage_case('coverage-rewrite-row',newpath,lambda x:x['rows'][0].update(original_question='replacement'))
coverage_case('coverage-unadjudicated-qualification',qpath,lambda x:x.update(root_adjudicated=False))
coverage_case('coverage-drop-completed-header',newpath,lambda x:x.pop('completed_input_contexts'))
clients=[{'client_id':x}for x in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']]
assert len(opening.validate_blind_clients(clients))==4
reject('blind-duplicate-client',lambda:opening.validate_blind_clients(clients[:3]+clients[:1]))
reject('blind-missing-client',lambda:opening.validate_blind_clients(clients[:3]))
reject('blind-string-client-schema',lambda:opening.validate_blind_clients([x['client_id']for x in clients]))
assert before=={p:pin(p)for p in inputs},'Global inputs mutated during read-only review'
helper_files=['prepare_opening_scope_v2.py','predecessor_invariants_v1.py','verify_predecessor_v1.py','opening_completeness_v1.py','opening_count_partition_v1.py']
result=dict(schema='Theory417IndependentOpeningHelperReview-v1',status='PASS-ADVISORY',root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,actual_predecessor=actual,reviewed_helpers=[pin('campaign-code/theory417/publication-engineering/'+x)for x in helper_files],independent_complete_inventory=pin('campaign-code/theory417/opening-continuity/advisory-packet-v1.json'),actual_schema_hostile_rejections=rejections,hostile_controls_passed=len(rejections),actual_positive_roles={k:{field:len(v[field])for field in ['owned_literal_binding_indices','watched_literal_binding_indices','mandatory_literal_binding_indices','peer_only_owned_bindings']}for k,v in literal.items()},actual_discovery_role_counts={k:len(v)for k,v in dviews.items()},actual_native_union=native,coverage_qualification=coverage,global_input_pins_unchanged=before,review_limits=['No actual opening mutation performed. Root must adopt the genuine fresh blind packet and actual prospective contract.','Hostile in-memory projections are one input-validation family; no new mathematical or paper-execution credit.','Byte-exact predecessor pins plus independent complete source-consumer equality establish this frozen schema; these helpers are not generic validators for future unknown schemas.','Historical415 reconciliation/context-role references are historical provenance. Current416 selected-v2/precedence-v2/source-alias/current91peer joins and row-identical coverage-v2 govern actual current inputs.'],substantive_research_effort=0,paper_execution_credit=0,new_mathematical_credit=0)
a=save('opening-helper-review-v1.json',result)
seal=save('seal-v2.json',dict(schema='Theory417OpeningContinuitySeal-v2',advisory=pin('campaign-code/theory417/opening-continuity/advisory-packet-v1.json'),helper_review=a,previous_seal=pin('campaign-code/theory417/opening-continuity/seal-v1.json'),files=[pin(str(p.relative_to(ROOT)))for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v2.json'],root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mutation_rule='Sealed bytes immutable; revisions append new files.'))
print(json.dumps(dict(status='PASS-ADVISORY',hostile_controls=len(rejections),review=a,seal=seal),indent=2))
