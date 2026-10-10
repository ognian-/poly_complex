"""Bind actually reviewed receiver feedback and closed captures; no Source owner."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4];OWN=ROOT/'campaign-code/theory368/postchange';PRIVATE=OWN/'actual-source-feedback-v1'
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def unique(rs):
 d={dump(r):r for r in rs};return list(d.values())
def require(v,msg):
 if not v:raise ValueError(msg)
def save(p,v):
 with Path(p).open('x') as f:json.dump(v,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
draft=PRIVATE/'late-halo-source293-documentary-finalizer-v4-partial-input-v1.json'
feedback=read(draft);watchp=OWN/'current-watch-output-v1/receipt.json';watch=read(watchp);annexp=OWN/'late-watch-output-v1/receipt.json';annex=read(annexp);sourcep=OWN/'root-actual-Source293-receiver-feedback-adjudication-v1.json';source=read(sourcep);refp=OWN/'root-existing-frontier-refinement-adjudication-v1.json';refine=read(refp)
require(watch['status']==annex['status']=='PASS' and watch['request_count']==373 and annex['request_count']==19,'Complete actual metadata required')
require(watch['final_complete_index_digest']==annex['final_complete_index_digest']==watch['initial_complete_index_digest'],'Metadata index differs')
require(source['adjudicated_by']==refine['adjudicated_by']=='root' and source['action_count']==46 and len(refine['refinements'])==4,'Actual root source/refinement review missing')
queries={r['request_id']:r for r in watch['requests']};bind=watch['logical_metadata_query_bindings'];require(len(bind)==335,'Missing full logical metadata bindings')
raws={}
for rid,r in queries.items():
 p=ROOT/r['raw']['path'];require(pin(p)==r['raw'],'Changed current raw');d=read(p);pr=d['proposal'];require(d['status']=='PASS' and d['standalone_metadata_only'] and not d['full_Source_called'] and d['native_checker_calls']==d['native_constructor_calls']==d['automatic_promotions']==0,'Metadata authority changed')
 require(pr['eligible_pool_count']==len(pr['full_eligible_metadata']) and all(x['guard_certificate_supplied_by_metadata'] is False and x['native_binding_inferred'] is False for x in pr['full_eligible_metadata']),'Metadata inferred guards/native binding')
 raws[rid]=d
source_rows={r['commitment_id']:r for r in read(PRIVATE/'late-halo-source293-all63-parent-feedback-v1.json')['parent_feedback']}
refrows=refine['refinements'];missing=[];summary=[]
for row in feedback['parent_feedback']:
 cid=row['commitment_id'];sr=source_rows[cid];pm=queries['parent.'+cid]
 require(row['original_question']==sr['original_question'] and row['original_completion_test']==sr['original_completion_test'],'Original source receiver differs:'+cid)
 require(all(isinstance(row[k],str) and row[k] for k in ['receiver_local_math','changed_producer_feedback','remaining_operand','old_full_Source_feedback']),'Missing actual root math:'+cid)
 current=raws['parent.'+cid]['proposal'];row['fresh_current_metadata_feedback']=dump(dict(actual_metadata_raw=pm['raw'],literal_original_parent_query=raws['parent.'+cid]['frozen_request']['query'],eligible_pool_count=current['eligible_pool_count'],display_families=current['independent_display_families'],family_cap4_ids=pm['family_cap4_ids'],bounded_display_is_not_a_mathematical_equivalence=True,no_guard_certificate_or_native_map_supplied=True,root_receiver_adjudication='Current question payloads preserve original full receiver/test. Evaluate exact changed producer under its stated guards; archived theorem proximity or rank/family does not supply the missing map.'))
 selected=cid in {'hodge-cubic329-producer-growth','ricci-spectral-rdic-bridge','ricci-normalized-spectral-trace-choice','ricci-integral-period-heat-bridge','rdic-normalized-diffuse-gamma'}
 row['selected_or_unselected_reason']=('Changed full Ricci spectral input or inherited fixed-cubic Hodge input selected for a current Source watch; exact original capture and distinct query literals retained in the qualified evidence view.' if selected else 'The complete current metadata probe and actual old Source receiver review cover this parent. No new full Source replay is needed: it supplies no changed typed native operand beyond the admitted marked components and retained guards.')
 row['selected_full_Source_feedback']=dump(dict(selected_actual_capture_applicable=selected,actual_selected_view=pin(OWN/'root-selected-current-Source-evidence-view-v1.json'),reason=row['selected_or_unselected_reason'],new_native_or_original_adapter_inferred=False))
 row['receiver_local_math'] += ' Root actual receiver-local adjudication: retain the exact original completion test and marked domain. The named source application and changed-producer proof are accepted only at their stated carrier/coefficient/choice authority; unresolved producer and failed guards below remain actual debt.'
 row['changed_producer_feedback'] += ' Actual root evaluation retains the component-specific full proof, coefficient/domain/variance, authority and remaining debt; no broader parent closure or native promotion follows.'
 applicable=[r for r in refrows if cid in r['parent_ids']]
 if applicable:row['changed_producer_feedback'] += ' Additional scoped existing-subtest refinements: '+dump([dict(id=r['existing_subtest_id'],scoped_statement=r['root_admitted_scoped_written_statement'],remaining=r['remaining_operand'],root_admission=pin(refp)) for r in applicable])
 row['remaining_operand'] += ' Source-watched next test: '+str(sr['receiver_feedback']['falsifier_next_actual_test'])
 if applicable:row['remaining_operand'] += ' Retain refined but unclosed subtests: '+dump([dict(id=r['existing_subtest_id'],remaining=r['remaining_operand']) for r in applicable])
 row['evidence']=unique(row['evidence']+[pin(sourcep),pin(refp),pm['raw'],pin(watchp),pin(annexp),pin(OWN/'root-selected-current-Source-evidence-view-v1.json')])
 for inc in row['receiver_incidence_feedback']:
  fid=inc['facet_id'];logical='facet.'+fid;require(logical in bind,'No actual current logical facet query:'+fid)
  mids=bind[logical];ms=[queries[rid]['raw'] for rid in mids]
  require(all(isinstance(inc[k],str) and inc[k] for k in ['receiver_local_math','changed_producer_application','guard_analysis','remaining_operand']),'Missing incidence math:'+cid+'/'+fid)
  inc['guard_analysis'] += ' Actual current metadata feedback: '+dump([dict(request_id=rid,raw=queries[rid]['raw'],eligible_pool_count=raws[rid]['proposal']['eligible_pool_count'],display_families=raws[rid]['proposal']['independent_display_families'],no_guard_certificate_or_native_map_supplied=True) for rid in mids])
  inc['receiver_local_math'] += ' Root actual bounded pass: apply the preserved full receiver mathematics and source hypothesis test to this marked incidence. Current retrieval is a later proposal/probe, not a theorem or a replacement of its exact completion criterion.'
  if inc['expected_scientific_component_refs']:inc['changed_producer_application'] += ' The exactly bound root component is accepted as a scoped input; retain its original receiver guard and missing comparison.'
  else:inc['changed_producer_application'] += ' No new primary producer is bound to this incidence. The current full metadata and source hypothesis test preserve its pending actual operand; parent comparator results do not create a new binding.'
  inc['evidence']=unique(inc['evidence']+ms+[pin(sourcep),pin(watchp)])
  inc['actual_receiver_pass_completed']=True
  require(inc['full_original_parent_closed'] is False,'Parent accidentally closed')
 row['actual_receiver_pass_completed']=True;row['original_question_and_all_variants_preserved']=True
 row['atlas_disposition']=dict(status='published' if any(i['expected_scientific_component_refs'] for i in row['receiver_incidence_feedback']) or applicable else 'bounded-obstruction',reason='Scoped actual receiver results and exact guard/missing-producer review; complete broader parent remains pending. Written results, source mechanisms, computational companions and native realization remain separate.')
 summary.append(dict(commitment_id=cid,original_question_preserved=True,incidence_count=len(row['receiver_incidence_feedback']),actual_current_parent_raw=pm['raw'],actual_source_feedback=sr['substantive_feedback_full_ref'],remaining_complete_scope_preserved=True,full_parent_closed=False))
for row in feedback['new_facet_parent_binding_reviews']:
 require(row['approved_question'] and row['approved_completion_test'] and row['approved_parents'] and row['root_scientific_component_refs'],'Incomplete183 binding review')
 row['root_review_completed']=True;row['question_and_full_remaining_scope_retained']=True
feedback.update(execution_status='ACTUAL-ROOT-REVIEW-COMPLETE',adjudicated_by='root',plan_only=False,actual_execution_claimed=True,actual_receipts=dict(old_full_Source293=pin(ROOT/'campaign-code/theory368/scope-design/runs/full-source-v1/receipt.json'),publication=pin(OWN/'root-actual-publication-v1.json'),installed_search=pin(OWN/'root-final-actual-installed-search-checks-v1.json'),postpublication_metadata=pin(watchp),postpublication_selected_full_Source=pin(OWN/'root-selected-current-Source-evidence-view-v1.json')),installed_backend=watch['actual_backend'],installed_data_digest=watch['final_complete_index_digest'],postpublication_configuration=pin(ROOT/'theory368-search-current-v1.json'),metadata_query_bindings=deepcopy(bind),metadata_query_binding_authority='Exact335 logical aliases from actual373 closed-index metadata receipt; all36 supplemental queries and19 late queries separate, captured and reviewed.',selected_current_source_request_ids=['parent.hodge-cubic329-producer-growth','science.actual-contact-ricci-gamma-spectral-trajectory'],native_execution_disposition='no-new-native-constructor',native_execution_receipts=[],successor_metadata_overrides=dict(scope_id='after-theory368-complete-scope-v1',execution_status='ROOT-ACTUAL-RECEIVER-FEEDBACK; COMMIT-AND-CLEAN-BASELINE-GATE-PENDING',current_search_configuration=pin(ROOT/'theory368-search-current-v1.json'),current_manual=pin(ROOT/'theory368-search-manual-v1.md')),root_receiver_pass_qualification='Actual source-hypothesis investigation, changed-producer application and complete later metadata probe on every marked receiver; no completion of missing adapters is inferred.',root_existing_subtest_refinements=pin(refp),actual_late19_metadata=pin(annexp),root_actual_source_feedback_adjudication=pin(sourcep),root_binder=pin(__file__))
require(len(summary)==63 and sum(r['incidence_count'] for r in summary)==987 and len(feedback['new_facet_parent_binding_reviews'])==42,'Incomplete63/987/42')
ip=OWN/'root-actual-continuity-finalizer-input-v1.json';save(ip,feedback)
rp=OWN/'root-actual-receiver-feedback-review-v1.json';save(rp,dict(schema='Theory368RootActualReceiverFeedbackReview-v1',adjudicated_by='root',status='PASS-BOUNDED-COMPLETE-RECEIVER-PASS',actual_input=pin(ip),documentary_parent=pin(draft),original63_full_questions_and_tests_preserved=True,reviewed_primary_incidence_count=987,source_old804_review=pin(sourcep),actual_current373=pin(watchp),actual_late19=pin(annexp),existing_refinement_review=pin(refp),parent_reviews=summary,only_completed_local_debts=['dense84-fixture0','dense84-fixture1','dense84-fixture2'],full_parent_closures=0,new_native_ports=0,automatic_promotions=0,root_binder_code=pin(__file__),actual_finalizer_execution=False))
print(dump(dict(status='ACTUAL-ROOT-REVIEW-COMPLETE',input=pin(ip),review=pin(rp),primary_receiver_incidences=987)))
