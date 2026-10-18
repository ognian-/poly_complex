"""Prepare/adopt433 logical-segment closure. Legacy ledger is never a write target.
Default preparation is owned staging. Root installation writes admitted evidence,
then atomically adopts the reviewed append plan, then runs the full canonical
segment-aware closure checker. It does not claim clean/pushed completion.
"""
from common_v1 import *
from campaign_config_v3 import *
import argparse,importlib.util,sys
from fractions import Fraction
LD='campaign-code/theory424/ledger-engineering/'
sys.path.insert(0,str(ROOT/LD))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def final_batch_boundary():
 """Pure scope metadata: final campaign closure never completes the enclosing goal."""
 need(CAMPAIGN==433 and SUCCESSOR==434 and AUTHORIZED_BATCH==[428,429,430,431,432,433], 'Explicit final authorized batch required')
 need(SUCCESSOR not in AUTHORIZED_BATCH, 'Unopened434 requires new authorization')
 return dict(authorized_campaigns=list(AUTHORIZED_BATCH), completed_campaigns=list(AUTHORIZED_BATCH),
  completed_campaigns_in_batch=list(AUTHORIZED_BATCH), remaining_authorized_campaigns=[],
  campaign_index=None, successor_campaign=SUCCESSOR, successor_authorized_in_current_batch=False,
  successor_requires_new_authorization=True, successor_opened=False, campaign_opened=False,
  successor_after_batch=SUCCESSOR, successor_after_batch_opened=False,
  successor_after_batch_requires_new_authorization=True,
  campaign_goal_status='unopened-requires-new-authorization', campaign_scope_achieved=False,
  completed_campaign_scope='Theory433', completed_campaign_scope_achieved=True,
  goal_complete=False, goal_scope_achieved=False, enclosing_goal_still_active=True,
  enclosing_goal_completion_requires_aggregate_review=True,
  enclosing_goal_completion_requires_verified_clean_remote=True)

def validate_admission(s,path):
 a=s.read(path);need(a.get('schema')=='Theory433CompactClosureAdmission-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root'and a.get('automatic_promotions')==0,'Explicit root closure admission required')
 need(a['implementation']==pin(OWN+'close_segmented_v3.py'),'Closure helper changed')
 for k in ['opening_scope','continuity_assembly','selected_records','publication','public_execution_review','effort','local_debt_lifecycle','new_configuration','new_manual','root_publication_admission','root_continuity_admission','current_completed_scoped_operands']:
  s.observe(a[k])
 need(a['new_whole_binding_closures']==0 and a['all_original_parents_pending']is True,'This adapter cannot close mathematical parent/binding predicates')
 need(type(a.get('successor_headers'))is dict,'Explicit successor current headers required')
 need(type(a.get('successor_addenda',[]))is list,'Successor addenda must be exact pin list')
 for evidence in a.get('successor_addenda',[]):s.observe(evidence)
 for key in ['paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','goal_continuation']:need(key in a['successor_headers'],'Missing successor header: '+key)
 need(set(a['successor_headers'])<=set(['paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','goal_continuation']),'Unexpected successor header field')
 return a

def prepare(admission_path,version):
 require_calibrated()
 s=Store();a=validate_admission(s,admission_path);scope=s.checked(a['opening_scope']);assembly=s.checked(a['continuity_assembly']);need(assembly['status']=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED'and not assembly['blockers'],'Continuity incomplete');oi=s.checked(assembly['input_manifest']);need(oi['root_selection']==a['selected_records'],'Selected producer mismatch')
 covref=assembly['outputs']['complete-receiver-coverage'];coverage=s.checked(covref);selected=s.checked(a['selected_records']);need(selected.get('root_adjudicated')is True,'Selection unadmitted');records=selected['records'];need(len(records)==EXPECTED['records'] and len({r['id']for r in records})==EXPECTED['records'],'Missing exact current record catalogue')
 public=s.checked(a['public_execution_review']);need(public.get('status')in ['PASS','PASS-WITH-EXPLICIT-GUARDS'],'Public execution review not passed');need(public['current_configuration']==a['new_configuration']and public['current_manual']==a['new_manual'],'Public execution snapshot differs')
 continuity=s.checked(a['root_continuity_admission']);need(continuity.get('root_adjudicated')is True and continuity.get('adjudicated_by')=='root'and continuity.get('automatic_promotions')==0 and continuity['assembly']==a['continuity_assembly'],'Missing exact root substantive continuity admission')
 need(continuity['all_2272_receiver_passes_substantive']is True and continuity['all_original_predicates_preserved']is True,'Substantive receiver review not admitted')
 effort=s.checked(a['effort']);need(a.get('actual_effort_reconciled')is True and effort.get('status')=='PASS' and Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))>=Fraction(1,4),'Final actual protected effort not admitted/reconciled')
 completed=s.checked(a['current_completed_scoped_operands']);old_completed=s.checked(scope['completed_scoped_operand_metadata']);need(completed['rows'][:len(old_completed['rows'])]==old_completed['rows'],'Completed scoped operand prefix changed')
 life=s.checked(a['local_debt_lifecycle']);oldlife=s.checked(scope['local_debt_lifecycle']);need(life['completed_bindings']==oldlife['completed_bindings'],'Unadmitted whole-binding closure')
 snapshot=L.LedgerSnapshot(ROOT);snapshot.verify_prefix(scope['opening_prefix'],scope['opening_event_count']);need(snapshot.manifest['logical']['events']==scope['opening_event_count'],'Unexpected postopening events; explicit reconciliation required')
 canonical,cache,_=C.load_canonical();old_events=list(snapshot.iter_events());items=canonical.project(old_events);canonical.validate_scope(old_events,scope)
 pending={cid for cid,v in items.items()if v['status']!='closed'};need(pending==set(scope['carried_commitment_ids'])and len(pending)==63,'Pending parent set changed')
 byparent=defaultdict(list)
 for i,r in enumerate(coverage['rows']):byparent[r['commitment_id']].append(i)
 need(set(byparent)==pending and len(coverage['rows'])==2272,'Receiver coverage mismatch')
 start=len(old_events);events=[dict(schema='ResearchCommitmentEvent-v1',sequence=start+1,event='change',scope_id=scope['scope_id'],reason=a['change_reason'],evidence=[a['publication'],covref,a['root_continuity_admission']],changes=dict(lines=sorted({line for cid in pending for line in items[cid]['lines']}),inputs=['Theory433-root-reviewed-current-producers-and-guards'],commitment_ids=sorted(pending)),automatic_promotions=0)]
 adjudications=[]
 for cid in scope['carried_commitment_ids']:
  item=items[cid];rs=[r for r in records if cid in r['parents']];ev=[dict(**covref,json_pointer='/rows/'+str(i))for i in byparent[cid]]
  result=dict(original_question=item['question'],status='partial',current_scoped_record_ids=[r['id']for r in rs],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
  nxt=dict(current_complete_successor_portfolio=assembly['outputs']['successor-test-portfolio'],current_discovery_handoff=assembly['outputs']['complete-discovery-handoff'],current_source_consumer_probes=assembly['outputs']['source-consumer-probes'],original_next_action_retained=item['next_action'],current_receiver_feedback=ev,current_qualified_producers=[dict(id=r['id'],record=ref(a['selected_records'],'/records/'+str(records.index(r))))for r in rs],local_debt_lifecycle=a['local_debt_lifecycle'])
  # Avoid duplicating recursively growing historical next_action bytes.
  nxt['original_next_action_retained']=dict(exact_opening_scope=a['opening_scope'],commitment_id=cid,question_resolution=scope.get('question_resolution'),historical_current_view_preserved=True)
  events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=start+len(events)+1,event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=item['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published'if rs else'candidate',records=[r['id']for r in rs],full_receiver_coverage=covref),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=item['watch_lines'],watch_inputs=item['watch_inputs'],additional='Any changed producer, source, guard, or previously missing original interface requires a fresh pass.'),original_completion_test=item['completion_test'],full_parent_closed=False,automatic_promotions=0))
  adjudications.append(dict(commitment_id=cid,question=item['question'],completion_test=item['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
 suffix=b''.join(L.encode(e)for e in events);plan=L.prepare_append(snapshot,suffix);new_events=old_events+events
 evidence_cache=cache.EvidenceCache(canonical)
 with evidence_cache.installed():
  canonical.project(new_events,ROOT)
  for role in ['prospective_search','source_mechanisms']:
   need(type(a[role])is list and a[role],'Missing actual closure evidence lane: '+role)
   for p in a[role]:canonical.check_ref(ROOT,p);s.observe(p)
  for p in [a['publication'],covref,a['root_continuity_admission']]:canonical.check_ref(ROOT,p)
  evidence_cache.finish()
 plan.snapshot.finish();outputs={}
 def put(path,value,raw=False):
  b=value if raw else canonical_bytes(value);need(len(b)<CAP,'Physical output100MB');outputs[path]=b;return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
 def canonical_bytes(v):return (json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
 adjudication=put('theory433-commitment-adjudication-v1.json',dict(schema='Theory433CommitmentAdjudication-v1',adjudicated_by='root',rows=adjudications,coverage=covref,all_original_parents_pending=True,inherited_parent_count=63,automatic_promotions=0))
 portfolio=assembly['outputs']['successor-test-portfolio'];successor=copy.deepcopy(scope);successor.update(scope_id='after-theory433-complete-scope-v1',campaign='Theory434',opening_event_count=len(new_events),opening_prefix=plan.snapshot.prefix(),successor_campaign=SUCCESSOR,successor_opened=False,campaign_index=None,completed_campaigns_in_batch=[428,429,430,431,432,433],successor_authorized_in_current_batch=False,successor_requires_new_authorization=True,goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=False,enclosing_goal_still_active=True,enclosing_goal_completion_requires_aggregate_review=True,execution_status='Complete Theory434 successor frozen and unopened; new user authorization is required to open it. The Theory433 campaign scope is complete. The enclosing428-433 goal still requires aggregate review and a verified clean pushed remote.',current_manual=a['new_manual'],current_search_configuration=a['new_configuration'],current_accepted_discovery_backlog=pin('theory433-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,root_theory433_successor_test_portfolio=portfolio,current_execution_test_portfolio=portfolio,current_execution_test_portfolio_format='exact-reference-successor-view',current_execution_test_materializer=pin(OWN+'materialize_successor_v1.py'),local_debt_lifecycle=a['local_debt_lifecycle'],actual_theory433_complete_receiver_review=covref,complete_theory433_record_catalog=[pin('atlas-deltas/theory433/reviewed-records-v1.json')],historical_theory433_opening_headers=dict(counts=scope.get('counts'),assignments=scope.get('assignments'),current_context_projection=scope.get('current_context_projection')),primary_frontier=a['successor_primary_frontier'])
 successor['complete_current_inputs']=dict(root_input_versions=pin(D+'root/input-versions-v1.json'),portfolio=portfolio,source_followups=assembly['outputs']['source-followups'],source_consumer_probes=assembly['outputs']['source-consumer-probes'],current_coverage=covref,local_debt_lifecycle=a['local_debt_lifecycle'],complete_binding_handoff=assembly['outputs']['complete-binding-supplement'],complete_receiver_routing=assembly['outputs']['literal-routing-repair'],complete_literal_variants=assembly['outputs']['literal-variant-adjudications'],new_discovery_handoff=assembly['outputs']['complete-discovery-handoff'],mandatory_discussion_consumer_results=assembly['outputs']['discussion-consumer-results'],current_qualifications=s.checked(a['new_configuration'])['reviewed_frontier']['current_receiver_qualifications'],qualification_continuity=assembly['outputs']['qualification-continuity'],current_completed_scoped_operands=a['current_completed_scoped_operands'],root_publication_admission=a['root_publication_admission'],root_continuity_admission=a['root_continuity_admission'])
 successor['historical_theory433_superseded_current_inputs']={k:copy.deepcopy(scope.get(k))for k in ['current_guard_qualification','current_input_authority_qualification','current_qualified_record_manifest','current_source_context','current_public_execution_completion','current_public_execution_input_qualification','current_opening_count_field_bridge','family_next_test_qualifications']}
 successor['current_guard_qualification']=oi['root_qualification'];successor['current_input_authority_qualification']=a['root_continuity_admission'];successor['current_qualified_record_manifest']=s.checked(a['new_configuration'])['reviewed_frontier']['current_receiver_qualifications'];successor['current_source_context']=pin('theory433-source-context-manifest-v1.json');successor['current_public_execution_completion']=dict(final_public_validation=a['public_execution_review'],earlier_remaining_text_is_historical=True);successor['current_public_execution_input_qualification']=a['public_execution_review'];successor['current_opening_count_field_bridge']=dict(schema='Theory433CurrentCountsDirect-v1',assembly=a['continuity_assembly'],no_legacy_count_alias_mapping_required=True);successor['family_next_test_qualifications']=oi['root_test_adjudication']
 successor['completed_scoped_operand_metadata']=a['current_completed_scoped_operands']
 successor['theory433_root_input_versions']=pin(D+'root/input-versions-v1.json');successor['counts']=copy.deepcopy(assembly['counts']);successor['counts']['qualifications']=len(s.checked(s.checked(a['new_configuration'])['reviewed_frontier']['current_receiver_qualifications'])['qualifications']);successor['actual_final_successor_counts']=copy.deepcopy(successor['counts']);successor['campaign_opened']=False;successor['historical_theory433_campaign_headers']={k:copy.deepcopy(scope.get(k))for k in ['prospective_research_contract','prospective_campaign_contract','campaign_goal','mathematical_scope','primary_frontier','paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims']};successor['prospective_research_contract']=None;successor['prospective_campaign_contract']=None;successor['campaign_goal']='Pending new authorization: advance the complete Theory434 successor after a fresh opening. The enclosing428-433 goal still requires aggregate review and verified clean remote status.';successor['mathematical_scope']=a['successor_primary_frontier'];successor['campaign_goal_status']='unopened-requires-new-authorization';successor['complete_successor_freeze_pending']=False;successor['consumed_theory432_mandatory_successor_addenda']=copy.deepcopy(scope.get('mandatory_successor_addenda',[]));successor['mandatory_successor_addenda']=copy.deepcopy(a.get('successor_addenda',scope.get('mandatory_successor_addenda',[])));successor['mandatory_successor_addenda_must_be_materialized']=bool(successor['mandatory_successor_addenda']);successor['assignments']=[];successor['assignment_resolution']='Use every explicit materialized successor test and complete literal/source/discovery/discussion projection. Exact selected-record family accounting is recorded separately; no historical assignment narrows the scope.'
 successor.update(copy.deepcopy(a['successor_headers']))
 successor.update(final_batch_boundary())
 successor['current_context_projection']=dict(original_complete_context_inventory=scope['current_context_projection']['original_complete_context_inventory'],current_receiver_coverage=covref,all5353_contexts_preserved=True,active5067_completed286=True)
 addon=put(D+'root/question-continuity-addenda-v1.json',dict(schema='AppendOnlyQuestionAddenda-v1',campaign=CAMPAIGN,original_complete_scope=scope['inherited_complete_scope'],prior_addenda=scope.get('question_addenda',[]),rows=[dict(commitment_id=r['commitment_id'],additions=dict(root_theory433_result=ref(adjudication,'/rows/'+str(i)+'/result'),root_theory433_next_action=ref(adjudication,'/rows/'+str(i)+'/next_action'),actual_theory433_receiver_passes=ref(adjudication,'/rows/'+str(i)+'/evidence')))for i,r in enumerate(adjudications)],root_adjudicated=True,automatic_promotions=0))
 successor['question_addenda']=[*scope.get('question_addenda',[]),addon];successor.pop('closure_evidence',None);need(len(canonical_bytes(successor))<1_000_000,'Compact successor exceeds reviewed1MB scope boundary');canonical.validate_scope(new_events,successor);plan.snapshot.verify_prefix(successor['opening_prefix'],successor['opening_event_count'])
 sr=put('planning/after-theory433/scope-v1.json',successor);executed=copy.deepcopy(scope);executed.update(campaign_scope_achieved=True,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True);executed['closure_evidence']=dict(prospective_search=a['prospective_search'],source_mechanisms=a['source_mechanisms'],atlas_publication=[a['publication'],covref,a['root_continuity_admission']],successor_scope=[sr]);official_predicates=canonical.closure_check(new_events,executed,None);ex=put(D+'executed-scope-v1.json',executed)
 conservation=put(D+'root/continuity-conservation-v1.json',dict(schema='Theory433LogicalContinuityConservation-v1',status='PREPARED-NOT-INSTALLED',root_admission=pin(admission_path),opening_manifest=snapshot.manifest_ref,closing_manifest=plan.manifest_ref,legacy_immutable=pin(L.LEGACY),opening_events=start,closing_events=len(new_events),change_events=1,partial_attempts=63,inherited_parents=63,inherited_bindings=2272,inherited_facets=557,inherited_contexts=5353,completed_local_bindings=158,active_contexts=5067,completed_contexts=286,successor=sr,executed_scope=ex,canonical_coverage_predicates=official_predicates,all_original_parents_pending=True,new_whole_binding_closures=0,automatic_promotions=0,campaign_scope_achieved=True,goal_scope_achieved=False,goal_complete=False,successor_opened=False,successor_requires_new_authorization=True,enclosing_goal_completion_requires_aggregate_review=True,enclosing_goal_completion_requires_verified_clean_remote=True))
 staged=[]
 for dest,b in {**outputs,**plan.outputs}.items():
  sp=write_owned(OWN+f'closure-v{version}/'+dest,b,True);staged.append(dict(destination=dest,staged=sp,expected=dict(path=dest,bytes=len(b),sha256=sha256(b).hexdigest()),ledger_output=dest in plan.outputs))
 s.finish();snapshot.finish();plan.snapshot.finish()
 manifest=dict(schema='Theory433StagedLogicalClosure-v1',root_admission=pin(admission_path),implementation=pin(OWN+'close_segmented_v3.py'),dependencies=[pin(LD+'segmented_ledger_v1.py'),pin(LD+'research_commitments_segmented_v1.py')],inputs=list(s.pins.values()),outputs=staged,base_manifest=snapshot.manifest_ref,closing_manifest=plan.manifest_ref,expected_alias_sha256=sha256(plan.expected_alias).hexdigest(),new_alias=plan.alias.decode(),suffix_sha256=sha256(suffix).hexdigest(),successor=sr,executed_scope=ex,conservation=conservation,official_predicates=official_predicates,automatic_promotions=0,actual_root_evidence_check_still_required=True,clean_push_or_goal_completion_inferred=False)
 return write_owned(OWN+f'closure-stage-v{version}.json',manifest)

def install(stage_path,installation_admission,root_only=False):
 require_calibrated()
 need(root_only,'Root-only installation required');s=Store();m=s.read(stage_path)
 need(m.get('schema')=='Theory433StagedLogicalClosure-v1'and m.get('automatic_promotions')==0,'Invalid logical closure stage')
 ia=s.read(installation_admission)
 need(ia.get('schema')=='Theory433ClosureInstallationAdmission-v1'and ia.get('root_adjudicated')is True and ia.get('adjudicated_by')=='root'and ia.get('automatic_promotions')==0,'Explicit root closure installation admission required')
 need(ia.get('stage')==pin(stage_path)and ia.get('root_closure_admission')==m['root_admission']and ia.get('implementation')==pin(OWN+'close_segmented_v3.py'),'Root closure installation digest binding differs')
 need(pin(m['root_admission']['path'])==m['root_admission'],'Root closure admission changed');validate_admission(s,m['root_admission']['path']);need(m['implementation']==pin(OWN+'close_segmented_v3.py'),'Closure helper changed')
 fixed={'theory433-commitment-adjudication-v1.json',D+'root/question-continuity-addenda-v1.json','planning/after-theory433/scope-v1.json',D+'executed-scope-v1.json',D+'root/continuity-conservation-v1.json'}
 destinations=[r['destination']for r in m['outputs']];need(len(destinations)==len(set(destinations)),'Duplicate closure output')
 need({r['destination']for r in m['outputs']if not r['ledger_output']}==fixed,'Nonledger closure output set differs')
 for row in m['outputs']:
  need(set(row)=={'destination','staged','expected','ledger_output'},'Unexpected closure output fields')
  need(type(row['ledger_output'])is bool,'Invalid ledger role')
  need(row['staged']['path'].startswith(OWN+'closure-v')and row['staged']['path'].endswith('/'+row['destination']),'Staged address outside closure tree')
 for p in m['dependencies']:need(pin(p['path'])==p,'Reviewed ledger helper changed')
 for p in m['inputs']:s.observe(p)
 suffix=None
 for row in m['outputs']:
  need(pin(row['staged']['path'])==row['staged'],'Closure staged bytes changed');raw=(ROOT/row['staged']['path']).read_bytes();need(dict(path=row['destination'],bytes=len(raw),sha256=sha256(raw).hexdigest())==row['expected'],'Destination pin mismatch')
  if row['ledger_output']and row['destination'].endswith('.jsonl'):need(suffix is None,'Multiple logical append segments');suffix=raw
  target,_=location(row['destination']);need(not target.exists()or target.read_bytes()==raw,'Immutable closure output conflict')
 need(suffix is not None and sha256(suffix).hexdigest()==m['suffix_sha256'],'Logical suffix missing');s.finish()
 with L.root_lock(ROOT)as lock:
  current=L.LedgerSnapshot(ROOT)
  if current.manifest_ref==m['closing_manifest']:current.finish();result=dict(status='ALREADY-INSTALLED',manifest=current.manifest_ref)
  else:
   need(current.manifest_ref==m['base_manifest'],'Ledger head changed before closure');plan=L.prepare_append(current,suffix);need(plan.manifest_ref==m['closing_manifest']and plan.alias.decode()==m['new_alias'],'Rebuilt append plan differs')
   need({r['destination']:(ROOT/r['staged']['path']).read_bytes()for r in m['outputs']if r['ledger_output']}==plan.outputs,'Ledger output set differs from rebuilt reviewed transport')
   for row in m['outputs']:
    if row['ledger_output']:continue
    L.atomic_write(ROOT,row['destination'],(ROOT/row['staged']['path']).read_bytes(),immutable=True)
   result=L.install(plan,lock)
 actual=L.LedgerSnapshot(ROOT,m['closing_manifest']);check=C.run(actual,'closure',m['executed_scope']['path']);need(check['status']=='PASS'and check['attempted']==63,'Actual canonical closure failed')
 return dict(status='INSTALLED-CANONICAL-CLOSURE-PASS',ledger=result,canonical_closure=check,successor=m['successor'],clean_push_or_goal_completion_inferred=False,automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True);a=sub.add_parser('prepare');a.add_argument('--admission',required=True);a.add_argument('--version',type=int,required=True);b=sub.add_parser('install');b.add_argument('--stage',required=True);b.add_argument('--root-only',action='store_true');b.add_argument('--installation-admission',required=True);x=p.parse_args();print(json.dumps(prepare(x.admission,x.version)if x.command=='prepare'else install(x.stage,x.installation_admission,x.root_only),indent=2))
