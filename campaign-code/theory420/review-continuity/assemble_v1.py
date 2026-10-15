"""Reference-preserving Theory420 continuity assembly. Root alone admits outputs.
Version 3 preserves complete opening coverage separately from pending successor routing.
Exact input versions are mandatory. No global publication, ledger or Git writes.
"""
from common_v1 import *
import common_v1 as common
from copy import deepcopy
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--precedence',required=True);ap.add_argument('--math',required=True);ap.add_argument('--version',type=int,required=True);ap.add_argument('--extra-question',action='append',default=[]);ap.add_argument('--extra-source',action='append',default=[]);ap.add_argument('--prepublication',action='store_true');ap.add_argument('--qualification',default=D+'root/receiver-qualifications-v1.json');ap.add_argument('--effort',default=P+'effort-preparation-v1.json');ap.add_argument('--review',action='append',default=[]);ap.add_argument('--closure-review',required=True);ap.add_argument('--binding-admission');ap.add_argument('--validate-inputs',action='store_true');ap.add_argument('--preview',action='store_true');a=ap.parse_args();assert a.version>0
I,IN,S,B,T,ctx,V,ctxby,op=opening();sel=read(a.selected);C=sel['records'];cp=pin(a.selected);assert [c['ordinal']for c in C]==list(range(1,90));assert all(c['root_adjudicated']and not c['full_parent_closed']for c in C);by={c['ordinal']:c for c in C};pre=read(a.precedence);assert pre['root_adjudicated'];mp=pin(a.math);precedence=pin(a.precedence);sem=mp;ver='-v'+str(a.version)
reviews=[]
for q in sel.get('fresh_reviews',sel.get('fresh_independent_reviews',[]))+a.review:
 if pin(q)not in reviews:reviews.append(pin(q))
cr=read(a.closure_review);assert cr['selected_records']==cp and cr['independent_of_primary']
admission=read(a.binding_admission)if a.binding_admission else None
closedrows=admission['completed_bindings']if admission else []
closed={pair(r):r for r in closedrows};assert len(closed)==len(closedrows) and set(closed)<=op
assert cr['accepted_bindings']==closedrows
if a.prepublication:assert not admission and cr.get('literal_decision_pending') and not cr.get('final_review')
else:assert cr.get('status')=='PASS-ADVISORY' and not cr.get('literal_decision_pending',False)
if admission:
 assert admission['root_adjudicated'] and admission['selected_records']==cp and admission['independent_review']==pin(a.closure_review)
 assert admission['opening_operative_view']==S['operative_binding_view'] and not admission['full_parent_closed']
closurecount=len(closed);pending=op-set(closed);pendingfacets=len({f for _,f in pending});completedcontexts=sum(len(ctxby[k])for k in closed)
if a.validate_inputs:print(json.dumps(dict(status='INPUTS-VALID',selected=cp,records=len(C),pending=len(op),precedence=precedence)));raise SystemExit
outputs={}
def out(stem,j,gz=False):
 j.setdefault('automatic_promotions',0)
 if a.prepublication:
  j.update(publication_phase='prepublication',final_decision=False,literal_admission_candidates=3)
  if 'status'in j:j['status']='PREPUBLICATION-NOT-ADOPTABLE'
  stem='prepublication-'+stem
 if a.preview:
  b=canonical(j);b=gzip.compress(b,mtime=0)if gz else b;s=P+stem+ver+'.json'+('.gz'if gz else'');assert len(b)<100000000;p=dict(path=s,bytes=len(b),sha256=sha256(b).hexdigest());common._pins[s]=p;common._cache[s]=j
 else:p=save(stem+ver,j,gz)
 outputs[stem]=p;return p
def selected(n,f=None):return ref(cp,'/records/'+str(n-1)+('/'+f if f else''))
def qual(ns):return dict(current_root_selected=cp,current_semantic_final_qualification=None if a.prepublication else pin(a.qualification),operative_runtime_role_map=pin(RUNTIME_ROLE_MAP),current_root_records=[selected(n)for n in ns],operative_producer_precedence=precedence,current_family_quotient=pin(P+'mathematical-family-quotient-v1.json'),mathematical_argument_catalog=pin(P+'family-quotient-v1.json'),independent_reviews=reviews,mandatory_current_corrections=[pin(D+'root/receiver-qualifications-v1.json'),pin(D+'root/current-residual-qualification-v1.json'),pin(P+'completed-operand-precedence-v1.json')],completed_same_operands_supersede_stale_missing_prose_globally=True,original_predicate_and_unprovided_original_interface_retained=True)
idx={pair(b):i for i,b in enumerate(B)};roleby={n:r for r,ns in I['role_test_ordinals'].items()for n in ns};prim={};views=defaultdict(list);roleviews={};rolecounts={}
for role,fs in LITERAL_FILES.items():
 l=read(I['roles'][role])['literal_binding_obligations'];must=set(l['mandatory_literal_binding_indices']);owned=set(l['owned_literal_binding_indices']);seen=set()
 for f,key in fs:
  for r,rr in rows(f,key):
   k=pair(r);i=idx[k];assert i in must and i not in seen;seen.add(i);assert r.get('all_context_indices',ctxby[k])==ctxby[k];views[k].append(dict(role=role,actual_pass=rr));roleviews[role,k]=rr
   if i in owned:assert k not in prim;prim[k]=(role,rr)
 assert seen==must;rolecounts[role]=dict(mandatory=len(must),owned=len(owned),watched=len(must-owned))
assert set(prim)=={pair(b)for b in B}
join=pin(P+'current-crosslane-donor-joins-v1.json');joinidx={pair(r):i for i,r in enumerate(read(join)['rows'])}
# Each original pending predicate is tested against the same current qualified producers.
# A producer result is not cast to its consumer interface; the complete literal stays visible.
whole=[];bindings=[];routing=[];variants=[]
for oldi,(b,t)in enumerate(zip(B,T)):
 k=pair(b)
 if k not in op:continue
 ns=t['current_changed_producer_test_ordinals'];assert ns and all(n in by for n in ns)
 boundary=[dict(ordinal=n,actual_receiver=selected(n,'actual_receiver'),completed_input=selected(n,'statement'),remaining_original_interface=selected(n,'remaining_operand'),next_producer_probe=selected(n,'next_exact_test'))for n in ns]
 comparison=dict(exact_literal_question=ref(IN['complete_binding_handoff'],'/rows/'+str(oldi)+'/original_question'),exact_literal_completion=ref(IN['complete_binding_handoff'],'/rows/'+str(oldi)+'/original_completion_test'),historical_owner_pass=prim[k][1],all_actual_current_primary_passes=views[k],actual_peer_donor_join=ref(join,'/rows/'+str(joinidx[k]))if k in joinidx else None,changed_receiver_boundaries=boundary,current_operative_qualification=qual(ns),argument='Read each literal source/target map, field, coefficient, state, clock, marking and variance requirement against the actual current producer. A completed scoped operand is an input; its consumer remains pending wherever the exact original comparison is absent. Shared-family argument has zero independent execution credit.',no_independent_experiment_per_binding=True)
 whole.append(dict(commitment_id=k[0],facet_id=k[1],opening_index=oldi,exact_original_predicate=ref(IN['complete_binding_handoff'],'/rows/'+str(oldi)),current_comparison=comparison,decision='ADMITTED-EXACT-LITERAL-COMPLETE'if k in closed else'PENDING-ORIGINAL-INTERFACE',full_literal_completion_supported=k in closed,public_source_execution_closure_candidate=b['facet_id']=='t403-discussion-source-execution-and-retrieval',automatic_promotions=0))
 r={f:deepcopy(b[f])for f in ['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer','question_display_kind','completion_display_kind','query_sha256']if f in b}
 r.update(current_array_index=len(bindings),inherited_array_index=oldi,execution_owner=prim[k][0],all_context_indices=ctxby[k],historical_binding=ref(IN['complete_binding_handoff'],'/rows/'+str(oldi)),current_changed_producer_test_ordinals=ns,actual_primary_receiver_pass=prim[k][1],all_current_receiver_views=views[k],receiver_local_comparison=comparison,current_completed_scoped_inputs=[selected(n,'statement')for n in ns],exact_current_missing_interfaces=[selected(n,'remaining_operand')for n in ns],original_required_producer_is_historical_and_current_completed_inputs_take_precedence=True,facet_closed=k in closed,broader_parent_closed=False,full_parent_closed=False,root_substantive_attempt_adjudication_required=True,prospective_attempt_accepted=False,current_qualified_producers=[selected(n)for n in ns],automatic_promotions=0,independent_execution_credit=0)
 if k in closed:
  r.update(exact_current_missing_interfaces=[],full_literal_completion_supported=True,exact_local_completion=ref(a.binding_admission,'/completed_bindings/'+str(closedrows.index(closed[k]))),independent_literal_review=pin(a.closure_review),remaining_broader_parent_interfaces=[selected(n,'remaining_operand')for n in ns],current_binding_status='completed-exact-literal-input',successor_pending=False)
 else:r.update(full_literal_completion_supported=False,current_binding_status='pending-original-interface',successor_pending=True)
 bindings.append(r)
 if k not in closed:
  rr=deepcopy(t);rr.update(current_array_index=len(routing),full_coverage_array_index=r['current_array_index'],inherited_array_index=oldi,all_context_indices=ctxby[k],current_operative_qualification=qual(ns));routing.append(rr)
assert len(bindings)==len(op) and len(routing)==len(pending)
coverageidx={pair(r):i for i,r in enumerate(bindings)}
wp=out('whole-binding-review',dict(schema='Theory420IndependentWholeBindingReview-v1',status='PASS-ADVISORY',rows=whole,exact_selected=cp,all_pending_predicates_reviewed_as_consumer_interfaces=True,new_whole_binding_closures=closurecount,no_predetermined_mathematical_closure_quota=True,semantic_review=sem,public_completion_candidate_requires_actual_evidence=True),True)
bp=out('complete-binding-supplement',dict(schema='Theory420CompleteBindingSupplement-v1',rows=bindings,bindings=len(bindings),facets=len({f for _,f in op}),opening_investigation_bindings=len(op),opening_investigation_facets=len({f for _,f in op}),opening_investigation_contexts=sum(len(ctxby[k])for k in op),pending_bindings=len(pending),pending_facets=pendingfacets,successor_active_contexts=5067-completedcontexts,successor_completed_contexts=286+completedcontexts,count_header_semantics='bindings and facets count all opening investigations; pending_bindings and pending_facets count the successor partition. Completed rows remain in coverage with facet_closed=true and are excluded from pending routing and residuals.',parents=63,source_actions=46,current_selected=cp,source_action_count=46,root_adjudicated=False,root_adoption_required=True,all_historical_context_inventory=IN['complete_context_inventory'],inherited_complete_binding_history=IN['complete_binding_handoff'],excluded_inherited_completed_routed_rows=0,new_admitted_completed_rows=closurecount,completed_input_count=158+closurecount,current_qualification=precedence,independent_whole_binding_review=wp),True)
rp=out('literal-routing-repair',dict(schema='Theory420LiteralRouting-v1',rows=routing,full_inherited_routing=IN['complete_receiver_routing'],pending_bindings=len(pending),historical_completed_rows_preserved_by_reference=True),True)
pendingbindings=[]
for i,t in enumerate(routing):
 z=deepcopy(bindings[coverageidx[pair(t)]]);z.update(current_array_index=i,full_coverage_array_index=coverageidx[pair(t)],full_current_coverage=ref(bp,'/rows/'+str(coverageidx[pair(t)])));pendingbindings.append(z)
pendingbp=out('successor-pending-binding-handoff',dict(schema='Theory420SuccessorPendingBindingHandoff-v1',rows=pendingbindings,bindings=len(pendingbindings),facets=pendingfacets,parents=63,all_opening_investigations=bp,pending_receiver_routing=rp,exact_completed_bindings=pin(a.binding_admission)if admission else None,completed_inputs_preserved_separately=True,current_selected=cp,root_adjudicated=False,root_adoption_required=True),True)
for i,v in enumerate(V):
 ns=sorted({n for b,t in zip(B,T)if b['facet_id']==v['facet_id']and b['original_question']==v.get('literal_question')and b['original_completion_test']==v.get('literal_completion_test')for n in t['current_changed_producer_test_ordinals']})
 z={k:deepcopy(v[k])for k in ['facet_id','literal_question','literal_completion_test','inherited_completed_literal_clauses','exact_remaining_literal_clauses','complete_literal_question_answered']if k in v};z.update(inherited_full_variant=ref(IN['complete_literal_variants'],'/rows/'+str(i)),current_operative_qualification=qual(ns),exact_original_predicate_unchanged=True,independent_whole_binding_review=wp,current_exact_local_completion=all(pair(b)in closed for b in B if b['facet_id']==v['facet_id'])and any(b['facet_id']==v['facet_id']for b in B));variants.append(z)
vp=out('literal-variant-adjudications',dict(schema='Theory420LiteralVariants-v1',rows=variants,original_predicates_unchanged=True,variant_count=601))
# Receiver-local source passes retain every original identity and exact application.
scviews=defaultdict(list)
for f in SOURCE_FILES:
 for r,rr in rows(f):scviews[(*skey(r),r['consumer_test_ordinal'])].append(rr)
oldsource=read(IN['source_consumer_probes'])['rows'];expected={(*skey(r),r['consumer_test_ordinal'])for r in oldsource};assert set(scviews)==expected and len(expected)==1131
updates=deepcopy(read(P+'source-identity-applications-v1.json')['rows']);sf=pin(P+'source-followups-prepared-v1.json');src=read(sf);alias=read(P+'source-identity-applications-v1.json')['aliases']
for ex in a.extra_source:
 j=read(ex)
 if 'source_id'in j and 'consumer_test_ordinals'in j:
  sid=alias.get(str(j['source_id']),j['source_id']);updates.append(dict(source_id=sid,source_kind='literal'if type(sid)is int else'supplemental',consumer_test_ordinals=j['consumer_test_ordinals'],primary_application=ref(ex),full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
 for key in ['rows','sources']:
  if key not in j:continue
  for r,rr in rows(ex,key):
   sid=r.get('source_id',r.get('id'));sid=alias.get(str(sid),sid);ns=r.get('consumer_test_ordinals',[]);assert ns
   updates.append(dict(source_id=sid,source_kind='literal'if type(sid)is int else'supplemental',consumer_test_ordinals=ns,primary_application=rr,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
up=out('current-source-update-universe',dict(schema='Theory420SourceUpdateUniverse-v1',rows=updates,aliases=alias,identity_adjudication=pin(P+'source-identity-applications-v1.json')))
source_rows=[];sourceidx={}
for i,r in enumerate(oldsource):
 k=(*skey(r),r['consumer_test_ordinal']);n=k[2];sourceidx[k]=len(source_rows)
 source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,full_inherited_source_consumer=ref(IN['source_consumer_probes'],'/rows/'+str(i)),primary_source_consumer_pass=scviews[k][0],all_primary_source_consumer_views=scviews[k],receiver_local_statement=dict(actual_current_arguments=scviews[k],qualified_current_producer=selected(n)),remaining_marked_source_receiver_input=dict(exact_original_source_predicate=ref(IN['source_consumer_probes'],'/rows/'+str(i)),actual_primary_residual=scviews[k],qualified_donor_residual=selected(n,'remaining_operand')),next_receiver_probe=by[n]['next_exact_test'],current_operative_qualification=qual([n]),source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
for i,r in enumerate(updates):
 for n in r['consumer_test_ordinals']:
  k=r['source_kind'],r['source_id'],n
  if k in sourceidx:source_rows[sourceidx[k]].setdefault('current_source_mechanism_updates',[]).append(ref(up,'/rows/'+str(i)))
  else:
   sourceidx[k]=len(source_rows);source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,current_source_mechanism_updates=[ref(up,'/rows/'+str(i))],receiver_local_statement=selected(n,'statement'),remaining_marked_source_receiver_input=selected(n,'remaining_operand'),next_receiver_probe=by[n]['next_exact_test'],original_source_predicate_closed=False,source_specific_original_question_preserved=True,current_operative_qualification=qual([n]),independent_execution_credit=0,automatic_promotions=0))
scp=out('source-consumer-probes',dict(schema='Theory420SourceConsumerProbes-v1',rows=source_rows,inherited_consumer_pairs=1131,new_consumer_pairs=len(source_rows)-1131,current_consumer_pairs=len(source_rows),canonical_source_followups=sf,current_source_updates=up))
sa=[];ss=[]
for kind,key in [('literal','source_actions'),('supplemental','additional_source_followups')]:
 for i,r in enumerate(src[key]):
  sid=i if kind=='literal'else r['id'];inds=[j for j,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)];assert inds,(sid,kind)
  z=dict(source_id=sid,source_action_ordinal=sid if kind=='literal'else None,original_literal_record=ref(sf,'/'+key+'/'+str(i)),current_consumer_probes=[ref(scp,'/rows/'+str(j))for j in inds],all_original_consumer_questions_retained=True,source_action_closed=False,automatic_promotions=0);(sa if kind=='literal'else ss).append(z)
sap=out('source-action-addenda',dict(schema='Theory420SourceActionAddenda-v1',rows=sa,supplemental_source_actions=ss,literal_action_count=46,inherited_supplemental_count=127,supplemental_count=len(ss),source_consumer_probes=scp,current_source_update_universe=up,new_source_append_only=True))
# Final source followup records link all current applications, including late Witt reuse.
source_final=deepcopy(src);source_final.update(current_source_addenda=sap,current_source_update_universe=up,initial_identity_registration=sf);sf=out('source-followups',source_final)
# Preserve all current inherited discovery identities, multiple views and exact questions.
dviews=defaultdict(list)
for f in DISCOVERY_FILES:
 for r,rr in rows(f):dviews[r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal']].append(rr)
HD=read(IN['new_discovery_handoff']);expected={(d['id'],n)for d in HD['questions']for n in d['tests']};assert set(dviews)==expected and len(expected)==5474
disc=[];IC=[];newinv=[]
for qi,d in enumerate(HD['questions']):
 ns=deepcopy(d['tests']);cons={}
 for n in ns:
  k=d['id'],n;eq=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n));ix=len(IC)
  IC.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,historical_question=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)),exact_inherited_consumer_question=eq,primary_substantive_consumer_pass=dviews[k][0],all_primary_consumer_views=dviews[k],actual_current_result=dict(primary_arguments=dviews[k],qualified_producer=selected(n)),remaining_consumer_operand=dict(exact_original_question=eq,actual_current_consumer_residuals=dviews[k],qualified_donor_residual=selected(n,'remaining_operand')),next_exact_test=by[n]['next_exact_test'],current_operative_qualification=qual([n]),original_consumer_interface_supplied=False,all_inherited_question_components_preserved=True,independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0))
  cons[str(n)]=dict(exact_inherited_consumer_question=eq,actual_current_consumer_passes=dviews[k],current_qualified_donor=selected(n),current_missing_original_interface=selected(n,'remaining_operand'),current_qualified_next_test=selected(n,'next_exact_test'),completed_same_operands_are_inputs=True,completed_operand_precedence=pin(P+'completed-operand-precedence-v1.json'))
 disc.append(dict(id=d['id'],tests=ns,historical_discovery=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer=cons,next_exact_test='Use each exact inherited consumer question and its current receiver-local argument; consume completed operands under current qualifications and construct or test the named missing original interface.',current_operative_qualification=qual(ns),all_historical_questions_and_guards_preserved=True,new_discovery_credit=0))
icp=out('inherited-discovery-consumer-results',dict(schema='Theory420InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=1004,consumer_pairs=5474,current_selected=cp,duplicate_views=sum(len(v)-1 for v in dviews.values()),all_inherited_consumers_preserved=True),True)
fam=read(P+'integral-family-consumer-routing-v1.json')['families']
residual_correction=read(P+'current-residual-qualification-proposal-v1.json')['rows'][0]
def current_question_text(text):
 return text.replace(residual_correction['old_clause'],residual_correction['new_clause'])
def addquestion(r,rr,lane):
 ns=r.get('consumer_test_ordinals',r.get('tests',r.get('declared_primary_consumer_test_ordinals')));ns=ns or fam[r['family']];ns=sorted(set(ns));assert ns and all(n in by for n in ns)
 did=r['id'];question=r.get('next_exact_test',r.get('question',r.get('proposal')));assert question
 d=next((d for d in disc if d['id']==did),None)
 if d is None:
  d=dict(id=did,tests=[],origin='new-'+lane,full_primary_discovery=rr,original_question_preserved=r.get('question',question),full_new_question_and_guards=deepcopy(r),declared_primary_next_questions_by_consumer={},new_discovery_credit=1);disc.append(d);newinv.append(dict(id=did,lane=lane,primary=rr))
 else:d.setdefault('current_question_addenda',[]).append(rr)
 d['tests']=sorted(set(d['tests'])|set(ns));d.setdefault('next_exact_test',current_question_text(question));d['original_question_and_guards_are_historical_primary_evidence']=True
 for n in ns:
  if str(n)in d['declared_primary_next_questions_by_consumer']:
   d['declared_primary_next_questions_by_consumer'][str(n)].setdefault('current_question_addenda',[]).append(rr)
  else:d['declared_primary_next_questions_by_consumer'][str(n)]=dict(full_original_new_question=rr,current_qualified_discovery_question=selected(n,'next_exact_test'),original_primary_question=question,current_qualified_next_test=selected(n,'next_exact_test'),current_receiver=selected(n,'actual_receiver'),consumer_map_not_inferred=True)
 d['current_operative_qualification']=qual(d['tests'])
 for n in ns:
  if str(n) in r.get('declared_primary_next_questions_by_consumer',{}):d['declared_primary_next_questions_by_consumer'][str(n)]['exact_new_primary_consumer_question']=deepcopy(r['declared_primary_next_questions_by_consumer'][str(n)]);d['declared_primary_next_questions_by_consumer'][str(n)]['exact_new_primary_question_is_historical_not_current_task']=True
for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/new-discovery-questions-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 for r,rr in rows(D+tail,key):addquestion(r,rr,tail.split('/')[0])
for ex in a.extra_question:
 j=read(ex)
 for key in ['questions','discoveries']:
  if key in j:
   for r,rr in rows(ex,key):addquestion(r,rr,'root-reviewed-addendum')
for j in read(D+'runtime/new-discoveries-v1.json').get('new_current_consumer_joins',[]):
 d=next(d for d in disc if d['id']==j['discovery_id']);assert j['consumer_test_ordinal']in d['tests'];d.setdefault('actual_current_receiver_joins',[]).append(ref(D+'runtime/new-discoveries-v1.json','/new_current_consumer_joins/'+str(read(D+'runtime/new-discoveries-v1.json')['new_current_consumer_joins'].index(j))))
discussion_views=defaultdict(list)
for f in DISCUSSION_FILES:
 for r,rr in rows(f):discussion_views[discussion_id(r),r['consumer_test_ordinal']].append(rr)
discussion=read(IN['discussion_supplement'])['commitments'];expected_discussion={(q['persistent_question_id'],n)for q in discussion for n in q['consumer_test_ordinals']}
assert set(discussion_views)==expected_discussion and len(expected_discussion)==54
DQ=[]
for qi,q in enumerate(discussion):
 rr=ref(IN['discussion_supplement'],'/commitments/'+str(qi));r=deepcopy(q);r['id']=q['persistent_question_id'];r['next_exact_test']=q['success_predicate'];addquestion(r,rr,'mandatory-adopted-discussion')
 for n in q['consumer_test_ordinals']:
  DQ.append(dict(persistent_question_id=q['persistent_question_id'],consumer_test_ordinal=n,full_original_question=rr,actual_current_consumer_passes=discussion_views[q['persistent_question_id'],n],current_qualified_producer=selected(n),full_original_success_predicate=q['success_predicate'],persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
dqp=out('discussion-consumer-results',dict(schema='Theory420CompleteDiscussionConsumers-v1',rows=DQ,exact_question_count=5,exact_consumer_count=54,mandatory_question_ids=sorted({q['persistent_question_id']for q in discussion}),all_original_predicates_retained=True,all_sustained_until_exact_completion=True))
for d in disc:
 if d['id'].endswith('-geometry-cubic-successor'):
  d['next_exact_test']=residual_correction['new_clause']
  d['completed_local_operand_precedence']=pin(P+'completed-operand-precedence-v1.json')
  d['current_question_qualification']=pin(D+'root/current-residual-qualification-v1.json')
for d in disc:d.update(parents=sorted({p for n in d['tests']for p in by[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
assert len({d['id']for d in disc})==len(disc)
dp=out('complete-discovery-handoff',dict(schema='Theory420CompleteDiscoveryConsumerHandoff-v1',questions=disc,inherited_accepted_discoveries_consumed=IN['new_discovery_handoff'],inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,all_current_scoped_residuals_also_mandatory=True,new_inventory=newinv))
# Parent coverage and precise residual handoff use actual source/target scopes.
parents=[];targets={}
for qi,q in enumerate(S['questions']):
 cid=q['commitment_id'];indices=[i for i,b in enumerate(bindings)if b['commitment_id']==cid];ns=sorted({n for i in indices for n in bindings[i]['current_changed_producer_test_ordinals']});assert indices
 parents.append(dict(commitment_id=cid,original_question=q['question'],original_completion_test=q['completion_test'],full_original_parent=ref(D+'root/execution-scope-v1.json','/questions/'+str(qi)),current_scoped_producers=[selected(n)for n in ns],actual_literal_receiver_passes=[ref(bp,'/rows/'+str(i))for i in indices],current_remaining_interfaces=[selected(n,'remaining_operand')for n in ns],current_operative_qualification=qual(ns),status='pending',full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
pp=out('parent-substantive-passes',dict(schema='Theory420FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,semantic_review=sem))
for c in C:
 n=c['ordinal'];inds=[i for i,t in enumerate(routing)if n in t['current_changed_producer_test_ordinals']];matched=[dict(commitment_id=routing[i]['commitment_id'],facet_id=routing[i]['facet_id'],current_receiver_pass=ref(bp,'/rows/'+str(coverageidx[pair(routing[i])])))for i in inds]
 targets[c['id']]=dict(record_id=c['id'],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],existing_bindings=[x for x in matched if x['commitment_id']in c['parents']],cross_line_guard_bindings=matched,parent_question_guards=[dict(commitment_id=p,original_parent=ref(pp,'/parents/'+str(next(i for i,q in enumerate(parents)if q['commitment_id']==p))))for p in c['parents']],new_pending_records=[],full_parent_closed=False,exact_original_interfaces_retained=True,current_operative_qualification=qual([n]))
res=out('residual-decisions-advisory',dict(schema='Theory420AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,root_adjudicated=False,root_adjudication_required=True,original_broad_parents_pending=True))
hand=out('residual-handoff-advisory',dict(schema='Theory420AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=k,**{a:b for a,b in v.items()if a!='record_id'})for k,v in targets.items()],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True))
life=read(S['local_debt_lifecycle']);completed=deepcopy(life['completed_bindings']);assert len(completed)==158;completed+=deepcopy(closedrows)
lp=out('local-debt-lifecycle-advisory',dict(schema='Theory420AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=420,completed_bindings=completed,new_exact_local_discharges=deepcopy(closedrows),current_precise_facet_discharges=deepcopy(closedrows),new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['original_completion_test'],current_pass=ref(pp,'/parents/'+str(i)))for i,q in enumerate(parents)],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=closurecount,binding_completion_admission=pin(a.binding_admission)if admission else None))
oldport=read(IN['successor_test_portfolio']);tests=[]
for c,t in zip(C,oldport['tests']):
 n=c['ordinal'];inds=[i for i,r in enumerate(routing)if n in r['current_changed_producer_test_ordinals']]
 tests.append(dict(ordinal=n,id='t421-'+c['id'].removeprefix('t420-'),predecessor_test_ids=[t['id']],inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']],next_exact_test=c['next_exact_test'],actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=ref(IN['successor_test_portfolio'],'/tests/'+str(n-1)),opening_execution_test=ref(D+'root/execution-test-portfolio-v1.json','/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(t.get('inherited_hostile_controls',[])),current_qualified_guards=c['guards'],current_operative_qualification=qual([n]),historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c['source_action_ordinals'],missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-interface-or-next-construction'),success_criteria=['Read and preserve every exact original completion predicate.','Use current proved operands to construct or probe the exact missing interface.','Consume every retained source and discovery consumer question.'],bounded_success='A substantive changed receiver construction or prospective source/guard probe; scheduling or repeated propagation earns no execution credit.',completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,complete_literal_binding_obligations=[ref(rp,'/rows/'+str(i))for i in inds],inherited_completed_literal_inputs_ref=ref(lp,'/completed_bindings'),historical_ordinal_mapping_is_not_ontology=True,additional_discovery_questions=[dict(id=d['id'],question=ref(dp,'/questions/'+str(i)),next_exact_test=d['next_exact_test'])for i,d in enumerate(disc)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=ref(icp,'/rows/'+str(i)),exact_inherited_consumer_question=r['exact_inherited_consumer_question'])for i,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=ref(scp,'/rows/'+str(i)))for i,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],mandatory_discussion_consumer_followups=[ref(dqp,'/rows/'+str(i)) for i,r in enumerate(DQ) if r['consumer_test_ordinal']==n],mandatory_current_receiver_qualifications=IN['mandatory_current_receiver_qualifications'],mandatory_typed_result_consumer_annotations=deepcopy(t.get('mandatory_typed_result_consumer_annotations',[])),required_current_qualification_refs=reviews,automatic_promotions=0))
port=out('successor-test-portfolio',dict(schema='Theory420AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=89,parents=63,facets=pendingfacets,bindings=len(pending),literal_source_actions=46,supplemental_sources=len(ss),inherited_supplemental_sources=127,historical_contexts=5353,active_contexts=5067-completedcontexts,completed_contexts=286+completedcontexts,inherited_completed_inputs=158,completed_inputs=158+closurecount,consumed_new_clauses=89,consumed_inherited_clauses=89),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited89_test_consumption=IN['successor_test_portfolio'],source_followups=sf,complete_binding_handoff=pendingbp,complete_opening_binding_coverage=bp,complete_receiver_routing=rp,complete_literal_variants=vp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='Complete original frontier with all literal interfaces, source applications and accepted discoveries; actual completed clauses are inputs, not repeated tasks.',strongest_successor_frontier={str(c['ordinal']):c['next_exact_test']for c in C},all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=dp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,blind_orthogonal_dispositions=pin(P+'blind-orthogonal-dispositions-v1.json'),mandatory_discussion_question_ids=sorted({q['persistent_question_id']for q in discussion}),mandatory_discussion_supplement=IN['discussion_supplement'],mandatory_discussion_consumer_results=dqp,inherited_typed_result_consumer_annotations=pin('campaign-code/theory415/review-continuity/typed-result-consumer-annotations-v1.json'),completed_literal_inputs=completed,recurrent_search_and_trajectory_literal_obligations=[ref(rp,'/rows/'+str(i))for i,r in enumerate(routing)if r['execution_owner']=='root-runtime'],recurrent_runtime_successor_required=True,successor_campaign=421,successor_opened=False,root_adoption_required=True,root_adjudicated=False))
preserve=out('successor-preservation',dict(schema='Theory420AdvisoryCompletePreservation-v1',binding_supplement=bp,successor_pending_binding_handoff=pendingbp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sf,original_scope=pin(D+'root/execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canonical(completed)).hexdigest(),inherited_completed_count=158,new_completed_bindings=closurecount,all_historical_contexts=IN['complete_context_inventory'],all63_parents_pending=True,all557_opening_facets_preserved=True,all2272_opening_bindings_investigated=True,all89_inherited_tests_consumed=True,all_inherited_discussion_questions_preserved=True,new_current_records=89,successor_tests=89,original46_sources_and127_supplement_prefix_exact=True,new_supplemental_sources=len(ss)-127,inherited_discovery_count=1004,inherited_discovery_consumer_pairs=5474,current_discovery_questions=len(disc),current_discovery_consumer_pairs=sum(len(d['tests'])for d in disc),independent_binding_experiment_claims=0,successor_campaign=421,successor_opened=False))
counts=dict(literal=46,inherited_supplemental=127,new_supplemental=len(ss)-127,total_supplemental=len(ss),inherited_consumer_pairs=1131,new_consumer_pairs=len(source_rows)-1131,current_consumer_pairs=len(source_rows))
validation=out('validation',dict(schema='Theory420ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,opening_investigations=len(bindings),opening_facets=len({f for _,f in op}),bindings=len(pending),facets=pendingfacets,parents=63,completed_inputs=158+closurecount,historical_contexts=5353,active_contexts=5067-completedcontexts,completed_contexts=286+completedcontexts,whole_binding_closures=closurecount,new_whole_binding_closures=closurecount,pending_bindings=len(pending),pending_facets=pendingfacets,literal_variants=601,successor_tests=89,source_counts=counts,discovery_counts=dict(inherited_groups=1004,inherited_pairs=5474,current_groups=len(disc),current_pairs=sum(len(d['tests'])for d in disc)),role_literal_coverage=rolecounts,total_peer_only_joins=94,total_multiple_actual_role_view_bindings=len(read(join)['rows']),exact_peer_only_owned_join_audit=pin(P+'exact-peer-only-owned-joins-v1.json'),count_semantics_qualification=pin(P+'count-semantics-qualification-v1.json'),semantic_review=sem,mathematical_authority='Exact reference conservation and qualified receiver-interface review; root alone admits proofs and literal closures. No independent experiment per repeated row.'))
local=pin(a.closure_review)

roles=dict(validation=validation,complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sf,source_action_addenda=sap,successor_preservation=preserve)
packet=dict(schema='Theory420ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',root_selected=cp,root_mathematical_adjudication=mp,current_producer_precedence=precedence,root_adjudicated=False,root_adoption_required=True,semantic_final_qualification=None if a.prepublication else pin(a.qualification),binding_completion_admission=pin(a.binding_admission)if admission else None,new_whole_binding_closures=closurecount,new_exact_local_discharges=closurecount,broad_parent_closures=0,all_current_binding_investigations=2272,all_historical_contexts=5353,opening_active_contexts=5067,opening_completed_inputs=158,successor_pending_bindings=len(pending),successor_pending_facets=pendingfacets,successor_completed_inputs=158+closurecount,successor_active_contexts=5067-completedcontexts,successor_completed_contexts=286+completedcontexts,successor_tests=89,current_discovery_questions=len(disc),current_discovery_consumer_pairs=sum(len(d['tests'])for d in disc),appended_new_discovery_questions=len(newinv),mandatory_discussion_consumers=dqp,mandatory_discussion_question_count=5,mandatory_discussion_consumer_count=54,inherited_discovery_groups=1004,inherited_discovery_consumer_pairs=5474,source_counts=counts,operative_reviews=reviews,local_binding_review=local,exact_peer_only_owned_join_audit=pin(P+'exact-peer-only-owned-joins-v1.json'),count_semantics_qualification=pin(P+'count-semantics-qualification-v1.json'),independent_whole_binding_review=wp,literal_variant_adjudications=vp,literal_routing_repair=rp,successor_pending_binding_handoff=pendingbp,new_discovery_handoff=dp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,current_source_updates=up,current_crosslane_donor_joins=join,source_identity_merge_audit=pin(P+'source-identity-applications-v1.json'),semantic_review=sem,effort=pin(a.effort),effort_estimate=read(a.effort),blind_orthogonal_dispositions=pin(P+'blind-orthogonal-dispositions-v1.json'),current_family_quotient=pin(P+'mathematical-family-quotient-v1.json'),mathematical_argument_catalog=pin(P+'family-quotient-v1.json'),native_ports=0,operative_runtime_role_map=pin(RUNTIME_ROLE_MAP),native_admission_not_inferred=True,independent_binding_experiment_claims=0,public_service_completion_candidate_remains_evidence_gated=not bool(closed),**roles)
p=out('advisory-packet',packet)
print(json.dumps(dict(status='PREPUBLICATION-NOT-ADOPTABLE'if a.prepublication else'PASS-ADVISORY',packet=p,source_counts=counts,discovery_groups=len(disc),discovery_pairs=sum(len(d['tests'])for d in disc),outputs=len(outputs)),indent=2))
