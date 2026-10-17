"""Exact-reference continuation; mathematical families and test consumers are distinct.
All writes are owned advisory staging. Structural completeness never adjudicates a claim.
"""
from common_v1 import *
from campaign_config_v1 import *
from materialize_successor_v1 import materialize_tests
from discovery_state_v1 import state_decisions,carry_state
from supplement_v1 import join_supplement
import argparse

def source_key(r):
 sid=r.get('source_id',r.get('id',r.get('identity')));kind=r.get('source_kind','literal'if type(sid)is int else'supplemental')
 return kind,int(sid)if kind=='literal'else sid,r['consumer_test_ordinal']
def discovery_key(r):return r.get('discovery_id',r.get('question_id',r.get('id',r.get('identity')))),r['consumer_test_ordinal']
def consumers(r):return r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[]))
def array(s,p,keys=('rows',)):
 j=s.checked(p)
 for k in keys:
  if k in j:return [(v,ref(p,'/'+k+'/'+str(i)))for i,v in enumerate(j[k])]
 raise ValueError('Missing rows in '+str(p))
def inherited_routing(r,s,depth=0):
 need(depth<64,'Routing cycle/depth');old=r.get('inherited_full_routing');out=inherited_routing(s.resolve(old),s,depth+1)if old else {};out.update(r);return out

def assemble(input_path,version,final=False):
 s=Store();inp=s.read(input_path);scope=s.checked(inp['opening_scope']);IN=scope['complete_current_inputs'];counts=scope['counts'];blocked=[]
 oldportfolio=s.checked(scope['current_execution_test_portfolio']);oldtests=materialize_tests(oldportfolio,s);need([t['ordinal']for t in oldtests]==list(range(1,90)),'Missing89 inherited tests')
 B=s.checked(IN['complete_binding_handoff'])['rows'];T=s.checked(IN['complete_receiver_routing'])['rows'];V=s.checked(IN['complete_literal_variants'])['rows']
 contextpin=scope['current_context_projection']['original_complete_context_inventory'];context=s.checked(contextpin)['contexts']
 need(len(B)==len(T)==2272 and all(pair(b)==pair(t)for b,t in zip(B,T)),'Binding/routing mismatch');need(len(V)==601 and len(context)==5353,'Original dimensions changed')
 support=s.checked(inp['historical_support_qualification']);need(support['historical_record_id']=='t426-geometry-support','Unexpected historical support qualification');supporttests=set(support['impacted_test_ordinals']);support_literal={pair(s.resolve(w['exact_current_binding'])):ref(inp['historical_support_qualification'],'/impacted_literal_watchers/'+str(i))for i,w in enumerate(support['impacted_literal_watchers'])};need(len(support_literal)==463,'Historical support literal watcher loss')
 ctx=defaultdict(list)
 for i,c in enumerate(context):ctx[pair(c)].append(i)
 need(sum(len(ctx[pair(b)])for b in B)==5067,'Active context loss')
 candidates={};pertests={};views={};passmaps={k:defaultdict(list)for k in ['literal','source','discovery','discussion']};owners={};rolecounts={}
 for role,data in inp['roles'].items():
  view=s.checked(data['view']);views[role]=view
  if data.get('seal'):
   for p in s.checked(data['seal'])['files']:s.observe(p)
  for r,rr in array(s,data['records'],('records',)):
   need(r['id']not in candidates,'Duplicate distinct record ID');candidates[r['id']]=(r,rr)
  tests=array(s,data['per_test'],('tests','rows'));need({r['ordinal']for r,_ in tests}==set(view['ordinals']),'Role test loss: '+role)
  for r,rr in tests:need(r['ordinal']not in pertests,'Duplicate per-test owner');pertests[r['ordinal']]=(role,r,rr)
  expected={pair(r)for r in view['literal_obligations']};got=set()
  for kind in passmaps:
   for r,rr in array(s,data[kind]):
    key=pair(r)if kind=='literal'else source_key(r)if kind=='source'else discovery_key(r)if kind=='discovery'else(r.get('persistent_question_id',r.get('identity')),r['consumer_test_ordinal'])
    need(not any(x['role']==role for x in passmaps[kind][key]),'Duplicate role consumer');passmaps[kind][key].append(dict(role=role,actual_pass=rr))
    if kind=='literal':
     got.add(key);need(key in expected,'Unexpected literal role consumer')
     owner=r.get('execution_owner')
     if owner==role or role=='root'and owner in ['root-runtime','root-marking','root-octic']:
      need(key not in owners,'Duplicate inherited execution owner');owners[key]=dict(role=role,actual_pass=rr)
  need(got==expected,'Missing literal role consumer: '+role)
  rolecounts[role]=dict(actual_test_views=len(tests),distinct_mathematical_records=len(s.checked(data['records'])['records']),literal_consumer_passes=len(got))
 need(set(pertests)==set(range(1,90)),'Incomplete89 test pass partition');need(len(candidates)==inp.get('expected_record_count')==EXPECTED['records'],'Distinct proposed records differ from exact campaign configuration')
 selected_ref=inp.get('root_selection');selected=s.checked(selected_ref)if selected_ref else None
 if selected:
  need(selected.get('root_adjudicated')is True and selected.get('automatic_promotions')==0,'Unadmitted selected records')
  records=selected['records'];need({r['id']for r in records}==set(candidates)and len(records)==len(candidates),'Selected distinct records differ')
  need(all(r.get('root_adjudicated')is True and not r.get('full_parent_closed')and r.get('automatic_promotions')==0 for r in records),'Selected authority differs')
  recordrefs={r['id']:ref(selected_ref,'/records/'+str(i))for i,r in enumerate(records)}
 else:blocked.append('root_selection');records=[r for r,_ in candidates.values()];recordrefs={k:v[1]for k,v in candidates.items()}
 bytest=defaultdict(list)
 for r in records:
  ns=consumers(r);need(ns and len(ns)==len(set(ns))and set(ns)<=set(range(1,90)),'Invalid distinct-record consumers: '+r['id'])
  for n in ns:bytest[n].append(r)
 for key in ['root_qualification','root_mathematical_adjudication','root_test_adjudication','root_source_identity_adjudication','current_completed_scoped_operands']:
  if not inp.get(key):blocked.append(key)
  else:s.observe(inp[key])
 completed_pin=inp.get('current_completed_scoped_operands')or scope['completed_scoped_operand_metadata']
 completed=s.checked(completed_pin);old_completed=s.checked(scope['completed_scoped_operand_metadata']);need(completed['rows'][:len(old_completed['rows'])]==old_completed['rows'],'Completed scoped operand prefix changed')
 root_test_overrides={}
 if inp.get('root_test_adjudication'):
  ta=s.checked(inp['root_test_adjudication']);need(ta.get('root_adjudicated')is True and ta.get('automatic_promotions')==0,'Test overrides require root admission')
  for i,t in enumerate(ta.get('test_overrides',[])):
   need(type(t)is dict and type(t.get('ordinal'))is int and 1<=t['ordinal']<=89 and t['ordinal']not in root_test_overrides,'Invalid root test override ordinal')
   need(set(t)<=set(['ordinal','actual_receiver','remaining_operand','next_exact_test','current_statement','current_guards','peer_evidence']),'Unexpected root test override field')
   for key in ['actual_receiver','remaining_operand','next_exact_test','current_statement']:
    if key in t:need(type(t[key])is str and t[key].strip(),'Invalid root current test field')
   if 'current_guards'in t:need(type(t['current_guards'])is list and t['current_guards']and all(type(g)is str and g.strip()for g in t['current_guards']),'Invalid current guards')
   for p in t.get('peer_evidence',[]):s.observe(p)
   root_test_overrides[t['ordinal']]=(t,ref(inp['root_test_adjudication'],'/test_overrides/'+str(i)))
 if not inp.get('independent_reviews'):blocked.append('independent_reviews')
 for p in inp.get('independent_reviews',[]):s.observe(p)
 if inp.get('root_source_identity_adjudication'):
  a=s.checked(inp['root_source_identity_adjudication']);need(a.get('root_adjudicated')is True and a.get('automatic_promotions')==0 and a['aliases']==inp.get('new_source_identity_aliases',{}),'Source alias admission differs')
 # Mandatory late426 question is a true inherited question, with root87's actual pass.
 oldquestions=[(q,ref(IN['new_discovery_handoff'],'/questions/'+str(i)))for i,q in enumerate(s.checked(IN['new_discovery_handoff'])['questions'])]
 for ap in scope.get('mandatory_successor_addenda',[]):
  for q,qr in (array(s,ap,('new_discovery_questions','questions')) if any(k in s.checked(ap)for k in ['new_discovery_questions','questions'])else[]):
   ident=q.get('id',q.get('question_id'));ns=q.get('consumer_test_ordinals',q.get('tests'));oldquestions.append((dict(q,id=ident,tests=ns),qr))
   for n in ns:
    key=(ident,n)
    if key not in passmaps['discovery']:passmaps['discovery'][key].append(dict(role=pertests[n][0],actual_pass=pertests[n][2],mandatory_addendum=qr,structural_join_only=True))
 need(len(oldquestions)==counts['current_discoveries'] and len({q['id']for q,_ in oldquestions})==len(oldquestions),'Inherited late discovery missing/duplicated')
 supplement=join_supplement(s,oldquestions,passmaps,pertests);need(len(oldquestions)==counts['current_discoveries']+1,'Exact accepted supplement missing')
 expected={'literal':{pair(b)for b in B},'source':{source_key(r)for r in s.checked(IN['source_consumer_probes'])['rows']},'discovery':{(q['id'],n)for q,_ in oldquestions for n in q['tests']},'discussion':{(r['persistent_question_id'],r['consumer_test_ordinal'])for r in s.checked(IN['mandatory_discussion_consumer_results'])['rows']}}
 for kind,wanted in expected.items():need(set(passmaps[kind])==wanted,'Incomplete or unknown '+kind+' consumer keys')
 need(set(owners)==expected['literal'],'Inherited literal execution owners incomplete')
 prefix=OWN+f'assembled-v{version}/';outputs={}
 def out(name,obj,gz=False):
  obj.update(automatic_promotions=0,root_adjudicated=False,root_adoption_required=True);p=write_owned(prefix+name+'.json'+('.gz'if gz else''),obj);outputs[name]=p;return p
 def producers(n):return [recordrefs[r['id']]for r in bytest[n]]
 def qual(ns):return dict(current_root_selected=selected_ref,current_receiver_qualification=inp.get('root_qualification'),current_root_records=[r for n in ns for r in producers(n)],independent_reviews=inp.get('independent_reviews',[]),original_predicate_and_unprovided_original_interface_retained=True,current_test_overrides=[root_test_overrides[n][1]for n in ns if n in root_test_overrides],historical_support_receiver_qualification=inp['historical_support_qualification']if set(ns)&supporttests else None)
 tests=[]
 for n in range(1,90):
  role,row,rr=pertests[n];rs=bytest[n]
  remaining=row.get('remaining_operand') or ' '.join(dict.fromkeys(r['remaining_operand']for r in rs)) or oldtests[n-1].get('remaining_operand',oldtests[n-1].get('next_exact_test'))
  nxt=row.get('next_exact_test') or ' '.join(dict.fromkeys(r['next_exact_test']for r in rs)) or oldtests[n-1].get('next_exact_test')
  tests.append(dict(ordinal=n,current_statement=row.get('changed_result',row.get('current_mathematical_pass'))or' '.join(dict.fromkeys(r['statement']for r in rs)),exact_actual_test_pass=rr,role=role,current_qualified_producers=producers(n),actual_receiver=row.get('actual_receiver',oldtests[n-1].get('actual_receiver')),remaining_operand=remaining,next_exact_test=nxt,all_inherited_uncompleted_facets_still_required=True,original_remaining_facets=ref(scope['current_execution_test_portfolio'],'/test_occurrences/'+str(n-1)),current_operative_qualification=qual([n]),whole_parent_closed=False,independent_execution_credit=0))
 for n,(override,override_ref)in root_test_overrides.items():
  t=tests[n-1]
  for key in ['actual_receiver','remaining_operand','next_exact_test','current_statement']:
   if key in override:t[key]=override[key]
  if 'current_guards'in override:t['current_guards']=copy.deepcopy(override['current_guards'])
  t['current_root_test_override']=override_ref
  t['root_peer_evidence']=override.get('peer_evidence',[])
 testpin=out('current-test-handoff',dict(schema='Theory430DistinctFamilyTestHandoff-v1',tests=tests,distinct_mathematical_records=len(records),test_views=89,no_one_record_per_test_inference=True))
 producer_index=out('current-producer-index',dict(schema='Theory430CurrentProducerIndex-v1',rows=tests,distinct_record_count=len(records)))
 coverage=[];routing=[]
 for i,(b,t)in enumerate(zip(B,T)):
  k=pair(b);ns=t['current_changed_producer_test_ordinals']
  coverage.append(dict(binding_index=b['binding_index'],current_array_index=i,commitment_id=k[0],facet_id=k[1],all_context_indices=ctx[k],historical_binding=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),exact_original_question=b['exact_original_question'],exact_original_completion=b['exact_original_completion'],actual_primary_receiver_pass=owners[k],all_current_receiver_views=passmaps['literal'][k],current_changed_producer_test_ordinals=ns,current_qualified_producers=[r for n in ns for r in producers(n)],current_test_handoffs=[ref(testpin,'/tests/'+str(n-1))for n in ns],current_operative_qualification=qual(ns),facet_closed=False,full_parent_closed=False,successor_pending=True,independent_execution_credit=0))
  routing.append(dict(commitment_id=k[0],facet_id=k[1],current_array_index=i,inherited_full_routing=ref(IN['complete_receiver_routing'],'/rows/'+str(i)),current_changed_producer_test_ordinals=ns,all_context_indices=ctx[k],current_operative_qualification=qual(ns)))
 for row in coverage:
  if pair(row) in support_literal:row['mandatory_support_receiver_qualification']=support_literal[pair(row)]
 cov=out('complete-receiver-coverage',dict(schema='Theory430CompleteReceiverCoverage-v1',rows=coverage,all_original_predicates_preserved=True,new_whole_binding_closures=0),True)
 bp=out('complete-binding-supplement',dict(schema='Theory430CompleteBindingSupplement-v1',rows=coverage,pending_bindings=2272,pending_facets=557,parents=63,completed_input_count=158,successor_active_contexts=5067,successor_completed_contexts=286,all_original_predicates_preserved=True,new_whole_binding_closures=0,role_counts=rolecounts),True)
 rp=out('literal-routing-repair',dict(schema='Theory430LiteralRouting-v1',rows=routing),True)
 vp=out('literal-variant-adjudications',dict(schema='Theory430LiteralVariantReferences-v1',rows=[dict(inherited_full_variant=ref(IN['complete_literal_variants'],'/rows/'+str(i)),facet_id=v['facet_id'],exact_original_predicate_unchanged=True,full_original_variant_closed=False)for i,v in enumerate(V)],variant_count=601))
 def consumer_row(kind,key,n,oldref):return dict(consumer_test_ordinal=n,full_inherited_consumer=oldref,all_actual_current_consumer_passes=passmaps[kind][key],current_qualified_donors=producers(n),current_test_handoff=ref(testpin,'/tests/'+str(n-1)),current_operative_qualification=qual([n]),original_consumer_interface_supplied=False,full_parent_closed=False,independent_execution_credit=0)
 inherited_source_addenda=[]
 for ap in scope.get('mandatory_successor_addenda',[]):
  for r,rr in (array(s,ap,('source_adapter_followups',)) if 'source_adapter_followups' in s.checked(ap) else []):
   inherited_source_addenda.append(dict(full_inherited_source_adapter_followup=rr,source_action=r['source_action'],consumer_test_ordinals=r['consumer_test_ordinals'],current_test_handoffs=[ref(testpin,'/tests/'+str(n-1))for n in r['consumer_test_ordinals']],original_consumer_interface_retained=True,independent_execution_credit=0))
 source_rows=[]
 for r,rr in array(s,IN['source_consumer_probes']):
  k=source_key(r);source_rows.append(dict(consumer_row('source',k,k[2],rr),source_kind=k[0],source_id=k[1]))
 oldsrc=s.checked(IN['source_followups']);sourceids={('literal',r['source_action_ordinal'])for r in oldsrc['source_actions']}|{('supplemental',r['id'])for r in oldsrc['additional_source_followups']};sourceindex={source_key(r):r for r in source_rows};newsrc=[];updates=[];notes=[]
 for p in inp['extras']['source']:
  for r,rr in array(s,p,('rows','questions','sources')):
   sid=r.get('source_id',r.get('id',r.get('identity')));sid=inp.get('new_source_identity_aliases',{}).get(str(sid),sid);ns=r.get('consumer_test_ordinals',r.get('tests',[]))
   if not ns:notes.append(dict(exact_source_activity=rr,reason='No explicit consumers; evidence only, zero inferred implementation/application credit.'));continue
   need(ns and len(ns)==len(set(ns))and set(ns)<=set(range(1,90)),'Invalid source update consumers');kind='literal'if type(sid)is int else'supplemental';identity=(kind,sid)
   if identity not in sourceids:need(kind=='supplemental'and type(sid)is str and sid,'Invalid new source');sourceids.add(identity);newsrc.append(dict(id=sid,source_id=sid,source_kind=kind,consumer_test_ordinals=ns,full_primary_application_refs=[rr],source_action_closed=False,new_paper_body_credit=0,automatic_promotions=0))
   updates.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinals=ns,primary_application=rr,reading_or_duplicate_propagation_execution_credit=0))
   for n in ns:
    k=(kind,sid,n)
    if k not in sourceindex:
     v=dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,current_qualified_donors=producers(n),current_test_handoff=ref(testpin,'/tests/'+str(n-1)),all_actual_current_consumer_passes=[],original_consumer_interface_supplied=False,full_parent_closed=False,independent_execution_credit=0);sourceindex[k]=v;source_rows.append(v)
    sourceindex[k].setdefault('current_source_mechanism_updates',[]).append(rr)
 # Preserve all15 record corrections and178 watched consumers as exact qualification.
 cable=s.checked(inp['cable_qualification']);need(len(cable['affected_records'])==15 and len(cable['source_consumer_watchers'])==178,'Cable correction coverage differs')
 for i,w in enumerate(cable['source_consumer_watchers']):
  k=source_key(s.resolve(w['source_consumer']));need(k in sourceindex,'Cable source watcher lost');sourceindex[k].setdefault('mandatory_current_qualifications',[]).append(ref(inp['cable_qualification'],'/source_consumer_watchers/'+str(i)))
 for i,w in enumerate(support['impacted_consumer_watchers']['current_source_consumers']):
  k=source_key(w);need(k in sourceindex,'Support source watcher lost');sourceindex[k].setdefault('mandatory_support_receiver_qualifications',[]).append(ref(inp['historical_support_qualification'],'/impacted_consumer_watchers/current_source_consumers/'+str(i)))
 sp=out('source-consumer-probes',dict(schema='Theory430SourceConsumers-v1',rows=source_rows,inherited_consumer_pairs=counts['source_consumer_pairs'],current_consumer_pairs=len(source_rows),mandatory_cable_qualification=inp['cable_qualification']))
 sf=out('source-followups',dict(oldsrc,schema='Theory430SourceFollowups-v1',additional_source_followups=oldsrc['additional_source_followups']+newsrc,inherited_exact_source_records=IN['source_followups'],current_source_consumer_probes=sp,current_source_updates=updates,source_activity_without_consumer_projection=notes,additional_source_count=len(oldsrc['additional_source_followups'])+len(newsrc),new_sources_appended=[r['id']for r in newsrc],original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,mandatory_inherited_source_adapter_followups=inherited_source_addenda,mandatory_cable_qualification=inp['cable_qualification']))
 questions=[];discovery_rows=[];discovery_decisions=state_decisions(s,inp.get('root_discovery_state_admission'),oldquestions)
 for q,qr in oldquestions:
  cons={}
  for n in q['tests']:
   key=q['id'],n;discovery_rows.append(dict(consumer_row('discovery',key,n,qr),discovery_id=q['id']));cons[str(n)]=dict(full_original_question=qr,actual_current_consumer_passes=passmaps['discovery'][key],current_qualified_donors=producers(n),current_test_handoff=ref(testpin,'/tests/'+str(n-1)),original_interface_retained=True)
  questions.append(dict(id=q['id'],tests=q['tests'],historical_discovery=qr,declared_primary_next_questions_by_consumer=cons,automatic_promotions=0,**carry_state(q,qr,discovery_decisions.get(q['id']))))
 seen={q['id']for q in questions};newids=[]
 for p in inp['extras']['discovery']:
  for q,qr in array(s,p,('questions',)):
   ident=q['id'];ns=q.get('consumer_test_ordinals',q.get('tests',[]));need(ident not in seen and ns and len(ns)==len(set(ns))and set(ns)<=set(range(1,90)),'Invalid new discovery');seen.add(ident);newids.append(ident)
   questions.append(dict(id=ident,tests=ns,exact_discovery_question=qr,declared_primary_next_questions_by_consumer={str(n):dict(full_original_question=qr,current_qualified_donors=producers(n),next_exact_test=q.get('next_exact_test',q.get('question')),original_guards=q.get('guards',[]))for n in ns},mandatory_successor_consumers=True,question_closed=False,full_parent_closed=False,automatic_promotions=0))
 dp=out('inherited-discovery-consumer-results',dict(schema='Theory430DiscoveryConsumers-v1',rows=discovery_rows,inherited_consumer_pairs=counts['discovery_consumer_pairs'],prospective_supplement_consumers=7,total_executed_consumers=len(discovery_rows)),True)
 lifecycle=dict(historical_question_total=len(questions),completed_scoped_questions=sum(q['question_closed']is True for q in questions),active_pending_questions=sum(q['question_closed']is False for q in questions),completed_question_consumers=sum(len(q['tests'])for q in questions if q['question_closed']),active_pending_question_consumers=sum(len(q['tests'])for q in questions if not q['question_closed']),exact_current_state_admission=inp.get('root_discovery_state_admission'),historical_consumers_retained=True,whole_parent_or_binding_closures=0)
 dh=out('complete-discovery-handoff',dict(schema='Theory430CompleteDiscoveryHandoff-v1',questions=questions,inherited_discoveries=counts['current_discoveries'],accepted_prospective_supplement=supplement,new_discovery_ids=newids,all_inherited_questions_preserved=True,current_consumer_pairs=sum(len(q['tests'])for q in questions),inherited_consumer_passes=dp,discovery_lifecycle=lifecycle))
 dr=[]
 for r,rr in array(s,IN['mandatory_discussion_consumer_results']):
  k=r['persistent_question_id'],r['consumer_test_ordinal'];dr.append(dict(consumer_row('discussion',k,k[1],rr),persistent_question_id=k[0]))
 up=out('discussion-consumer-results',dict(schema='Theory430DiscussionConsumers-v1',rows=dr))
 qp=out('qualification-continuity',dict(schema='Theory430QualificationContinuity-v1',inherited_all_qualifications=IN['current_qualifications'],inherited_count=counts['qualifications'],current_producer_index=producer_index,current_receiver_qualification=inp.get('root_qualification'),mandatory_cable_qualification=inp['cable_qualification'],mandatory_support_receiver_qualification=inp['historical_support_qualification'],original_evidence_not_rewritten=True))
 occurrences=[]
 for n,t in enumerate(tests,1):
  overrides={k:t[k]for k in ['actual_receiver','next_exact_test','remaining_operand','current_statement']};overrides.update(completed_scoped_operands=completed_pin,changed_result=t['current_statement'],current_exact_test_pass=t['exact_actual_test_pass'],current_qualified_producers=t['current_qualified_producers'],current_root_test_handoff=ref(testpin,'/tests/'+str(n-1)),complete_binding_handoff=bp,current_source_consumer_probes=sp,current_discovery_handoff=dh,current_operative_qualification=qual([n]),full_original_test_and_completion_preserved=True,original_remaining_facets=t['original_remaining_facets'],full_parent_closed=False,automatic_promotions=0)
  if 'current_guards'in t:overrides.update(historical_inherited_guards={k:copy.deepcopy(oldtests[n-1][k])for k in ['guards','inherited_guards','current_guards']if k in oldtests[n-1]},guards=t['current_guards'],inherited_guards=t['current_guards'],current_guards=t['current_guards'])
  if 'current_root_test_override'in t:overrides.update(current_root_test_override=t['current_root_test_override'],root_peer_evidence=t['root_peer_evidence'])
  occurrences.append(dict(ordinal=n,exact_inherited_test=ref(scope['current_execution_test_portfolio'],'/test_occurrences/'+str(n-1)),overrides=overrides))
 portfolio=out('successor-test-portfolio',dict(schema='Theory430ReferencedSuccessorPortfolio-v1',test_occurrences=occurrences,test_count=89,distinct_mathematical_record_count=len(records),inherited_complete_portfolio=scope['current_execution_test_portfolio'],complete_original_context_inventory=contextpin,completed_scoped_operands=completed_pin,local_debt_lifecycle=IN['local_debt_lifecycle'],all_inherited_uncompleted_facets_still_required=True,current_sources=sf,current_discoveries=dh,mandatory_cable_qualification=inp['cable_qualification'],recurring_lanes=scope['required_lanes']))
 full=materialize_tests(s.checked(portfolio),s);need(len(full)==89,'Successor materializer failed')
 currentcounts=dict(counts,current_records=len(records),current_discoveries=len(questions),current_discovery_consumer_pairs=sum(len(q['tests'])for q in questions),current_source_consumer_pairs=len(source_rows),current_source_identities=len(sourceids),source_consumer_pairs=len(source_rows),source_identities=len(sourceids),supplemental_sources=len(sourceids)-46,discovery_groups=len(questions),discovery_consumer_pairs=sum(len(q['tests'])for q in questions))
 currentcounts.update({k:lifecycle[k]for k in ['historical_question_total','completed_scoped_questions','active_pending_questions','completed_question_consumers','active_pending_question_consumers']})
 if inp.get('current_reviewed_record_qualifications'):currentcounts['qualifications']=len(s.checked(inp['current_reviewed_record_qualifications'])['qualifications'])
 report=dict(schema='Theory430ContinuityAssembly-v1',status='BLOCKED-MISSING-ROOT-ADMISSIONS'if blocked else'COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED',input_manifest=pin(input_path),implementation=pin(OWN+'assemble_continuity_v1.py'),dependencies=[pin(OWN+'common_v1.py'),pin(OWN+'materialize_successor_v1.py')],opening_scope=inp['opening_scope'],outputs=outputs,counts=currentcounts,role_counts=rolecounts,accepted_prospective_supplement=supplement,blockers=blocked,structural_coverage_only=True,substantive_root_receiver_review_required=True,scoped_record_count=len(records),canonical_family_cluster_count=selected.get('canonical_family_clusters')if selected else None,mathematical_family_count=selected.get('mathematical_family_clusters')if selected else None,software_family_count=selected.get('software_family_clusters')if selected else None,test_view_count=89,legacy_ledger_not_written=True,automatic_promotions=0)
 if final:need(not blocked,'Final assembly missing admissions: '+str(blocked))
 s.finish();return write_owned(prefix+'assembly-report.json',report)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--inputs',required=True);p.add_argument('--version',type=int,required=True);p.add_argument('--final',action='store_true');a=p.parse_args();print(json.dumps(assemble(a.inputs,a.version,a.final),indent=2))
