"""Compact exact425 continuity, staged only. Missing runtime/review/admission blocks final.
No predecessor payload is rewritten. The materializer is an explicit compatibility
boundary: legacy consumers cannot treat a referenced portfolio as a .tests file.
"""
from pathlib import Path as _BootstrapPath
from hashlib import sha256 as _bootstrap_sha256
_BOOTSTRAP_ROOT=_BootstrapPath(__file__).resolve().parents[3]
_BOOTSTRAP_PINS={'campaign-code/theory425/publication-engineering/common_v1.py': 'd3ec9f0f3d87816c9f98013a3d5a6290b224b0fa2ada1fb89f5ff5b1deb5de66'}
for _path,_digest in _BOOTSTRAP_PINS.items():
 if _bootstrap_sha256((_BOOTSTRAP_ROOT/_path).read_bytes()).hexdigest()!=_digest:raise ValueError('Changed publication dependency: '+_path)
from common_v1 import *
import argparse,importlib.util

def source_key(r):
 sid=r.get('source_id',r.get('id'));kind=r.get('source_kind','literal'if type(sid)is int else'supplemental')
 if kind=='literal':sid=int(sid)
 return kind,sid,r['consumer_test_ordinal']
def disc_key(r):return r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal']
def discussion_key(s,r):
 if 'persistent_question_id'in r:return r['persistent_question_id'],r['consumer_test_ordinal']
 for k in ['exact_inherited_discussion','exact_original_discussion_consumer','full_original_discussion_consumer','full_inherited_discussion','full_inherited_consumer']:
  if k in r:return discussion_key(s,s.resolve(r[k]))
 raise ValueError('No exact discussion identity: '+str(list(r)))
def materialized_opening(s,I):
 p=ROOT/D/'opening-engineering/materialize_tests_v1.py';sp=importlib.util.spec_from_file_location('materializer425',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
 return m.materialize_tests(s.checked(I['execution_view']))
def proposed_records(s,inputs,I):
 out={}
 for role,data in inputs['roles'].items():
  if data['records']is None:continue
  assigned=set(I['role_test_ordinals'][role]);records=s.checked(data['records'])['records']
  for i,r in enumerate(records):
   n=r['ordinal']
   if n not in assigned:continue
   need(n not in out,'Duplicate test producer');out[n]=(r,ref(data['records'],'/records/'+str(i)))
 return out

def assemble(input_path,version,final=False):
 s=Store();inp=s.read(input_path);I=s.checked(inp['opening_inventory']);IN=I['complete_inputs'];counts=I['counts'];scope=s.checked(inp['opening_scope']);bridge=s.checked(inp['count_bridge'])
 need(bridge['opening_count_fields']==counts,'Opening count bridge changed')
 for key,value in bridge['publication_to_opening_field_map'].items():need(bridge['publication_capture_counts'][key]==counts[value],'Invalid count mapping')
 B=s.checked(IN['complete_binding_handoff'])['rows'];T=s.checked(IN['complete_receiver_routing'])['rows'];V=s.checked(IN['complete_literal_variants'])['rows'];context=s.checked(IN['complete_context_inventory'])['contexts']
 need(len(B)==len(T)==counts['pending_bindings'] and all(pair(b)==pair(t)for b,t in zip(B,T)),'Binding/routing mismatch')
 need(len(V)==counts['literal_variants'] and len(context)==counts['historical_contexts'],'Historical dimensions changed')
 old_portfolio=s.checked(I['successor_portfolio']);old_tests=materialized_opening(s,I);need([t['ordinal']for t in old_tests]==list(range(1,90)),'Opening test coverage changed')
 candidates=proposed_records(s,inp,I);missing=[n for n in range(1,90)if n not in candidates];blocked=[]
 if missing:blocked.append(dict(kind='missing-current-records',ordinals=missing))
 selected_ref=inp.get('root_selection');selected=None
 if selected_ref:
  selected=s.checked(selected_ref);need(selected.get('root_adjudicated')is True and selected.get('automatic_promotions')==0,'Root selection not admitted')
  by={r['ordinal']:r for r in selected['records']};need(sorted(by)==list(range(1,90))and len(selected['records'])==89,'Complete89 selected records required')
  need(all(r.get('root_adjudicated')is True and not r.get('full_parent_closed')and r.get('automatic_promotions')==0 for r in by.values()),'Invalid selected authority')
 else:blocked.append(dict(kind='missing-root-selection'));by={n:r for n,(r,_)in candidates.items()}
 if not inp.get('root_qualification'):blocked.append(dict(kind='missing-root-qualification'))
 else:s.checked(inp['root_qualification'])
 if not inp.get('root_mathematical_adjudication'):blocked.append(dict(kind='missing-root-mathematical-adjudication'))
 if not inp.get('independent_reviews'):blocked.append(dict(kind='missing-independent-review-pins'))
 for p in inp.get('independent_reviews',[]):s.checked(p)
 if not inp.get('root_source_identity_adjudication'):blocked.append(dict(kind='missing-root-source-identity-adjudication'))
 else:
  source_identity=s.checked(inp['root_source_identity_adjudication']);need(source_identity.get('root_adjudicated')is True and source_identity.get('automatic_promotions')==0 and source_identity['aliases']==inp.get('new_source_identity_aliases',{}),'Source alias admission differs')
 for role,data in inp['roles'].items():
  if data.get('seal'):
   seal=s.checked(data['seal'])
   for p in seal['files']:s.observe(p)
 index={pair(b):i for i,b in enumerate(B)};ctxby=defaultdict(list)
 for i,c in enumerate(context):ctxby[pair(c)].append(i)
 need(sum(len(ctxby[pair(b)])for b in B)==counts['active_contexts'],'Active context count changed')
 rolecounts={};lv=defaultdict(list);dv=defaultdict(list);sv=defaultdict(list);uv=defaultdict(list);owners={};qviews={}
 for role,data in inp['roles'].items():
  rv=s.checked(I['role_views'][role]);L=rv['literal_bindings'];must=set(L['mandatory_literal_binding_indices']);owned=set(L['owned_literal_binding_indices']);got=set()
  for kind,target,keyfn in [('literal',lv,pair),('discovery',dv,disc_key),('source',sv,source_key),('discussion',uv,lambda r:discussion_key(s,r))]:
   p=data.get(kind)
   if p is None:
    blocked.append(dict(kind='missing-role-pass',role=role,lane=kind));continue
   key='watched_producer_passes'if kind=='literal'and role.startswith('root-')and role!='root-runtime'else'rows'
   seen=set()
   for r,rr in rows(s,p,key):
    k=keyfn(r);need(k not in seen,'Duplicate '+kind+' role key: '+role+str(k));seen.add(k);target[k].append(dict(role=role,actual_pass=rr))
    if kind=='literal':
     need(k in index,'Unknown literal binding');i=index[k];got.add(i)
     need(i in must,'Literal role row outside mandatory set');need(r.get('all_context_indices',ctxby[k])==ctxby[k],'Literal contexts changed')
     if i in owned:need(k not in owners,'Duplicate historical owner');owners[k]=dict(role=role,actual_pass=rr)
   if kind=='discovery':need({(r['discovery_id'],r['consumer_test_ordinal'])for r in rv['discovery_consumers']}<=seen,'Mandatory role discovery consumer missing: '+role)
  if data.get('literal'):need(got==must,'Mandatory literal role set differs: '+role)
  rolecounts[role]=dict(mandatory=len(must),owned=len(owned),actual=len(got))
  if data.get('qualification'):qviews[role]=data['qualification'];s.checked(data['qualification'])
 original_sources=s.checked(IN['source_consumer_probes'])['rows'];source_expected={source_key(r)for r in original_sources};need(len(source_expected)==counts['source_consumer_pairs'],'Opening source identity mismatch')
 original_disc=s.checked(IN['new_discovery_handoff'])['questions'];disc_expected={(q['id'],n)for q in original_disc for n in q['tests']};need(len(disc_expected)==counts['discovery_consumer_pairs'],'Opening discovery identity mismatch')
 original_discussion=s.checked(IN['mandatory_discussion_consumer_results'])['rows'];discussion_expected={discussion_key(s,r)for r in original_discussion};need(len(discussion_expected)==counts['discussion_consumers'],'Opening discussion identity mismatch')
 for label,expected,actual in [('literal',set(index),set(lv)),('source',source_expected,set(sv)),('discovery',disc_expected,set(dv)),('discussion',discussion_expected,set(uv))]:
  absent=expected-actual
  if absent:blocked.append(dict(kind='missing-'+label+'-consumers',count=len(absent),keys=[list(k)for k in sorted(absent,key=str)]))
  need(actual<=expected,'Unexpected inherited '+label+' consumer must be explicitly appended')
 missing_owners=set(index)-set(owners)
 if missing_owners:blocked.append(dict(kind='missing-historical-owner-passes',count=len(missing_owners),keys=[list(k)for k in sorted(missing_owners)]))
 for k in missing_owners:owners[k]=dict(missing_historical_owner=True,publication_blocked=True)
 prefix=OWN+'assembled-v'+str(version)+'/'
 outputs={}
 def out(name,value,gz=False):
  value.update(automatic_promotions=0,root_adjudicated=False,root_adoption_required=True)
  p=write_owned(prefix+name+'.json'+('.gz'if gz else''),value);outputs[name]=p;return p
 def producer(n):
  if selected_ref:return ref(selected_ref,'/records/'+str(n-1))
  return candidates[n][1]if n in candidates else dict(missing_current_producer=n,publication_blocked=True)
 def qualification(ns):return dict(current_root_selected=selected_ref,current_receiver_qualification=inp.get('root_qualification'),current_root_records=[producer(n)for n in ns],independent_reviews=inp.get('independent_reviews',[]),completed_same_operands_supersede_stale_missing_prose_globally=True,original_predicate_and_unprovided_original_interface_retained=True)
 producer_index=out('current-producer-index',dict(schema='Theory425CurrentProducerIndex-v1',rows=[dict(ordinal=n,current_record=producer(n),exact_original_test=ref(I['successor_portfolio'],'/tests/'+str(n-1)),actual_receiver=by.get(n,{}).get('actual_receiver'),remaining_operand=by.get(n,{}).get('remaining_operand'),next_exact_test=by.get(n,{}).get('next_exact_test'),whole_parent_closed=False)for n in range(1,90)],missing_ordinals=missing))
 coverage=[];routing=[]
 for i,(b,t)in enumerate(zip(B,T)):
  k=pair(b);ns=t['current_changed_producer_test_ordinals'];need(ns and all(n in range(1,90)for n in ns),'Invalid watched producer')
  r=dict(binding_index=b.get('binding_index',i),current_array_index=i,commitment_id=k[0],facet_id=k[1],all_context_indices=ctxby[k],historical_binding=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),exact_original_question=ref(IN['complete_binding_handoff'],'/rows/'+str(i)+'/original_question'),exact_original_completion=ref(IN['complete_binding_handoff'],'/rows/'+str(i)+'/original_completion_test'),actual_primary_receiver_pass=owners[k],all_current_receiver_views=lv[k],current_changed_producer_test_ordinals=ns,current_qualified_producers=[producer(n)for n in ns],current_completed_scoped_inputs=[dict(producer=producer(n),field='statement')for n in ns],exact_current_missing_interfaces=[dict(producer=producer(n),field='remaining_operand')for n in ns],current_operative_qualification=qualification(ns),facet_closed=False,full_parent_closed=False,successor_pending=True,independent_execution_credit=0)
  coverage.append(r);routing.append(dict(commitment_id=k[0],facet_id=k[1],current_array_index=i,inherited_full_routing=ref(IN['complete_receiver_routing'],'/rows/'+str(i)),current_changed_producer_test_ordinals=ns,all_context_indices=ctxby[k],current_operative_qualification=qualification(ns)))
 bp=out('complete-binding-supplement',dict(schema='Theory425CompleteBindingSupplement-v1',rows=coverage,bindings=len(B),facets=counts['pending_facets'],parents=counts['parents'],opening_investigation_bindings=len(B),opening_investigation_contexts=counts['active_contexts'],pending_bindings=len(B),pending_facets=counts['pending_facets'],source_actions=counts['literal_sources'],completed_input_count=counts['completed_bindings'],successor_active_contexts=counts['active_contexts'],successor_completed_contexts=counts['completed_contexts'],all_original_predicates_preserved=True,new_whole_binding_closures=0,current_selected=selected_ref,role_counts=rolecounts),True)
 rp=out('literal-routing-repair',dict(schema='Theory425LiteralRouting-v1',rows=routing,pending_bindings=len(B),inherited_complete_routing=IN['complete_receiver_routing']),True)
 vp=out('literal-variant-adjudications',dict(schema='Theory425LiteralVariantReferences-v1',rows=[dict(inherited_full_variant=ref(IN['complete_literal_variants'],'/rows/'+str(i)),facet_id=v['facet_id'],exact_original_predicate_unchanged=True,full_original_variant_closed=False)for i,v in enumerate(V)],variant_count=len(V)))
 # All current joins are actual selected-record references; no author packet is edited.
 joins=out('complete-current-producer-joins',dict(schema='Theory425CompleteCurrentProducerJoins-v1',rows=[dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],all_primary_passes=lv[pair(b)],current_producers=[producer(n)for n in t['current_changed_producer_test_ordinals']],final_qualification=inp.get('root_qualification'),historical_pending_peer_status_superseded_only_for_exact_current_records=True,original_consumer_interface_not_inferred=True)for b,t in zip(B,T)]),True)
 def consumer_rows(old,expected_kind):
  output=[]
  mapping,keyfn={'source':(sv,source_key),'discovery':(dv,disc_key),'discussion':(uv,lambda r:discussion_key(s,r))}[expected_kind]
  oldref=IN[{'source':'source_consumer_probes','discovery':'new_discovery_handoff','discussion':'mandatory_discussion_consumer_results'}[expected_kind]]
  for i,r in enumerate(old):
   k=keyfn(r);n=r['consumer_test_ordinal'];q=dict(consumer_test_ordinal=n,all_actual_current_consumer_passes=mapping[k],current_qualified_donor=producer(n),current_operative_qualification=qualification([n]),original_consumer_interface_supplied=False,full_parent_closed=False,independent_execution_credit=0)
   if expected_kind=='source':q.update(source_kind=k[0],source_id=k[1],full_inherited_source_consumer=ref(oldref,'/rows/'+str(i)))
   elif expected_kind=='discussion':q.update(persistent_question_id=k[0],full_original_discussion_consumer=ref(oldref,'/rows/'+str(i)))
   output.append(q)
  return output
 source_rows=consumer_rows(original_sources,'source');sourceidx={source_key(r):i for i,r in enumerate(source_rows)}
 oldsrc=s.checked(IN['source_followups']);sourceids={('literal',r['source_action_ordinal'])for r in oldsrc['source_actions']}|{('supplemental',r['id'])for r in oldsrc['additional_source_followups']};newsrc=[];updates=[];notes=[]
 for p in inp['extras']['source']:
  j=s.checked(p);key='questions'if'questions'in j else'rows'if'rows'in j else'sources'
  for r,rr in rows(s,p,key):
   sid=r.get('source_id',r.get('id'));sid=inp.get('new_source_identity_aliases',{}).get(str(sid),sid);ns=r.get('consumer_test_ordinals',[])
   if not ns:notes.append(dict(exact_source_activity=rr,reason='No explicit consumer ordinals; retained evidence only, no inferred implementation/application credit.'));continue
   need(ns and len(set(ns))==len(ns)and set(ns)<=set(range(1,90)),'Invalid source update consumers')
   kind='literal'if type(sid)is int else'supplemental';identity=(kind,sid)
   if identity not in sourceids:
    need(kind=='supplemental','Unknown literal source');sourceids.add(identity);newsrc.append(dict(id=sid,source_id=sid,source_kind=kind,consumer_test_ordinals=ns,full_primary_application_refs=[rr],source_action_closed=False,new_paper_body_credit=0,automatic_promotions=0))
   update=dict(source_kind=kind,source_id=sid,consumer_test_ordinals=ns,primary_application=rr,reading_or_duplicate_propagation_execution_credit=0);updates.append(update)
   for n in ns:
    k=kind,sid,n
    if k not in sourceidx:
     sourceidx[k]=len(source_rows);source_rows.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,all_actual_current_consumer_passes=[],current_qualified_donor=producer(n),current_operative_qualification=qualification([n]),original_consumer_interface_supplied=False,full_parent_closed=False,independent_execution_credit=0))
    source_rows[sourceidx[k]].setdefault('current_source_mechanism_updates',[]).append(rr)
 sp=out('source-consumer-probes',dict(schema='Theory425SourceConsumers-v1',rows=source_rows,inherited_consumer_pairs=len(original_sources),current_consumer_pairs=len(source_rows)))
 sourcefollow=dict(oldsrc);sourcefollow['additional_source_followups']=oldsrc['additional_source_followups']+newsrc;sourcefollow.update(schema='Theory425SourceFollowups-v1',inherited_exact_source_records=IN['source_followups'],current_source_consumer_probes=sp,current_source_updates=updates,source_activity_without_consumer_projection=notes,additional_source_count=len(sourcefollow['additional_source_followups']),new_sources_appended=[r['id']for r in newsrc],original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True)
 sf=out('source-followups',sourcefollow)
 discovery_rows=[];questions=[]
 for qi,q in enumerate(original_disc):
  cons={}
  for n in q['tests']:
   k=q['id'],n;ix=len(discovery_rows);oldq=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n))
   discovery_rows.append(dict(discovery_id=q['id'],consumer_test_ordinal=n,exact_inherited_consumer_question=oldq,all_actual_current_consumer_passes=dv[k],current_qualified_producer=producer(n),current_operative_qualification=qualification([n]),original_consumer_interface_supplied=False,independent_execution_credit=0,whole_parent_closed=False))
   cons[str(n)]=dict(exact_inherited_consumer_question=oldq,actual_current_consumer_passes=dv[k],current_qualified_donor=producer(n),current_missing_original_interface=dict(producer=producer(n),field='remaining_operand'),current_qualified_next_test=dict(producer=producer(n),field='next_exact_test'),completed_same_operands_are_inputs=True)
  questions.append(dict(id=q['id'],tests=q['tests'],historical_discovery=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer=cons,mandatory_successor_consumers=True,question_closed=False,automatic_promotions=0))
 oldids={q['id']for q in questions};newids=[]
 for p in inp['extras']['discovery']:
  for q,qr in rows(s,p,'questions'):
   ident=q['id'];ns=q.get('consumer_test_ordinals',q.get('tests',[]));need(ident not in oldids and ns and set(ns)<=set(range(1,90)),'New discovery identity/consumer invalid');oldids.add(ident);newids.append(ident)
   questions.append(dict(id=ident,tests=ns,exact_discovery_question=qr,declared_primary_next_questions_by_consumer={str(n):dict(full_original_question=qr,current_qualified_donor=producer(n),next_exact_test=q.get('next_exact_test',q.get('question')),original_guards=q.get('guards',[]),current_unfinished_operand=q.get('remaining',q.get('question',q.get('next_exact_test'))))for n in ns},mandatory_successor_consumers=True,question_closed=False,full_parent_closed=False,automatic_promotions=0))
 dp=out('inherited-discovery-consumer-results',dict(schema='Theory425CurrentDiscoveryConsumerPasses-v1',rows=discovery_rows,inherited_consumer_pairs=len(discovery_rows)),True)
 dh=out('complete-discovery-handoff',dict(schema='Theory425CompleteDiscoveryHandoff-v1',questions=questions,inherited_discoveries=len(original_disc),new_discovery_ids=newids,all_inherited_questions_preserved=True,current_consumer_pairs=sum(len(q['tests'])for q in questions),inherited_consumer_passes=dp))
 up=out('discussion-consumer-results',dict(schema='Theory425DiscussionConsumers-v1',rows=consumer_rows(original_discussion,'discussion'),original_supplement=IN['mandatory_discussion_supplement']))
 qp=out('qualification-continuity',dict(schema='Theory425CompactQualificationContinuity-v1',inherited_all_qualifications=IN['qualifications'],inherited_count=counts['qualifications'],current_role_views=qviews,current_producer_index=producer_index,current_receiver_qualification=inp.get('root_qualification'),new_current_receiver_views=89,original_evidence_not_rewritten=True))
 # Full original tests are kept by reference. Only current fields are overlayed.
 occurrences=[]
 for n,t in enumerate(old_tests,1):
  source_indices=[i for i,r in enumerate(source_rows)if r['consumer_test_ordinal']==n];discovery_indices=[i for i,q in enumerate(questions)if n in q['tests']];literal_indices=[i for i,tg in enumerate(T)if n in tg['current_changed_producer_test_ordinals']]
  occurrences.append(dict(ordinal=n,id='t426-'+str(n),exact_inherited_test=ref(I['successor_portfolio'],'/tests/'+str(n-1)),overrides=dict(ordinal=n,id='t426-'+str(n),consumes_record_ids=[by[n]['id']]if n in by else[],current_record=producer(n),test=by.get(n,{}).get('next_exact_test'),current_completed_scoped_input=by.get(n,{}).get('statement'),current_remaining_original_operand=by.get(n,{}).get('remaining_operand'),operative_qualification=qualification([n]),next_exact_test=by.get(n,{}).get('next_exact_test'),actual_receiver=by.get(n,{}).get('actual_receiver'),current_exact_residuals=[by.get(n,{}).get('remaining_operand')],current_operative_qualification=qualification([n]),current_qualified_guards=by.get(n,{}).get('guards',[]),current_scoped_input_ref=producer(n),mandatory_current_receiver_qualifications=inp.get('root_qualification'),required_current_qualification_refs=[p for p in [inp.get('root_qualification'),*inp.get('independent_reviews',[])]if p is not None],missing_registered_producer=dict(exact_required_input=by.get(n,{}).get('remaining_operand'),qualified_current_producer=producer(n),original_required_producer_preserved_by_inherited_test=True),additional_discovery_questions=[dict(id=questions[i]['id'],next_exact_test=ref(dh,'/questions/'+str(i)+'/declared_primary_next_questions_by_consumer/'+str(n)))for i in discovery_indices],inherited_discovery_consumer_followups=[dict(discovery_id=questions[i]['id'],current_result=ref(dh,'/questions/'+str(i)+'/declared_primary_next_questions_by_consumer/'+str(n)))for i in discovery_indices],complete_literal_binding_obligations=[ref(rp,'/rows/'+str(i))for i in literal_indices],source_specific_consumer_followups=[dict(source_kind=source_rows[i]['source_kind'],source_id=source_rows[i]['source_id'],current_result=ref(sp,'/rows/'+str(i)))for i in source_indices],complete_discovery_followups=[ref(dh,'/questions/'+str(i)+'/declared_primary_next_questions_by_consumer/'+str(n))for i in discovery_indices],full_parent_closed=False)))
 portfolio=out('successor-test-portfolio',dict(schema='Theory425ReferencedSuccessorPortfolio-v1',campaign=426,successor_campaign=426,successor_opened=False,goal_complete=False,inherited_complete_portfolio=I['successor_portfolio'],completed_literal_inputs=old_portfolio['completed_literal_inputs'],complete_context_inventory=IN['complete_context_inventory'],original_complete_opening_scope=inp['opening_scope'],mandatory_recurrent_lanes=old_portfolio['mandatory_recurrent_lanes'],protected_paper_implementation_budget=old_portfolio['protected_paper_implementation_budget'],recurrent_runtime_successor_required=old_portfolio['recurrent_runtime_successor_required'],mandatory_discussion_question_ids=old_portfolio['mandatory_discussion_question_ids'],mathematical_scope=old_portfolio['mathematical_scope'],test_occurrences=occurrences,materializer=pin(OWN+'materialize_successor_v1.py'),complete_binding_handoff=bp,complete_receiver_routing=rp,complete_literal_variants=vp,new_discovery_handoff=dh,source_followups=sf,source_consumer_probes=sp,mandatory_discussion_consumer_results=up,mandatory_discussion_supplement=IN['mandatory_discussion_supplement'],current_qualifications=qp,all_original_test_payloads_preserved=True,legacy_dot_tests_supported=False,administrative_materialization_execution_credit=0))
 evidence=out('complete-receiver-coverage',dict(schema='Theory425CompleteReceiverCoverage-v1',rows=coverage,counts=counts,source_actions=counts['literal_sources'],active_contexts=counts['active_contexts'],completed_input_contexts=counts['completed_contexts'],source_consumer_probes=sp,discovery_handoff=dh,discussion_consumer_results=up,current_selected=selected_ref,current_producer_joins=joins,qualifications=qp,independent_mathematics_not_inferred=True),True)
 report=dict(schema='Theory425CompactContinuityAssembly-v1',status='BLOCKED-NOT-PUBLISHABLE'if blocked else'COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED',input_manifest=pin(input_path),opening_inventory=inp['opening_inventory'],counts=dict(counts,current_records=len(candidates),current_source_identities=len(sourceids),current_source_consumer_pairs=len(source_rows),current_discoveries=len(questions),current_discovery_consumer_pairs=sum(len(q['tests'])for q in questions)),outputs=outputs,blockers=blocked,role_counts=rolecounts,mathematical_authority='Administrative coverage and exact-reference assembly only; fresh mathematical review and root adjudication remain separate.',no_original_parent_closed=True,no_legacy_physical_append=True,successor_opened=False,goal_complete=False,automatic_promotions=0)
 report_ref=write_owned(prefix+'assembly-report.json',report);s.finish()
 if final:need(not blocked,'Final assembly blocked: '+str(blocked))
 return report_ref
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--inputs',required=True);p.add_argument('--version',type=int,required=True);p.add_argument('--final',action='store_true');a=p.parse_args();print(json.dumps(assemble(a.inputs,a.version,a.final),indent=2))
