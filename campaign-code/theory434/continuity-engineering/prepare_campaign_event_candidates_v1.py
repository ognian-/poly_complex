"""Complete627-event candidate packet, assembled from actual root admissions.
Root must inspect/admit the full suffix; this helper never installs or promotes.
"""
from common_v1 import *
import argparse,sys
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def flat(p,pointer=''):return dict(**p,json_pointer=pointer)

def prepare(version):
 s=Store();admissionpin=pin(D+'root/continuity-admitted-inputs-v1.json');a=s.checked(admissionpin);need(a.get('root_adjudicated')is True,'Admitted continuity inputs required');scope=s.checked(a['opening_scope']);paperpin=a['paper_facet_adjudication'];paper=s.checked(paperpin);handoff=s.read(OWN+'reviewed-handoffs-v1/preparation-report.json');sources=s.checked(handoff['complete_source_followups']);primary=s.checked(a['root_test_adjudication'])['tests'];records=s.checked(a['root_selection'])['records'];literalpin=a['consumer_adjudications']['literal'];literal=s.checked(literalpin)['rows'];base=s.checked(a['inherited_inventory']);bindings=s.checked(base['consumer_maps']['literal'])['rows'];byparent=defaultdict(list)
 for i,b in enumerate(bindings):byparent[b['commitment_id']].append(i)
 snapshot=L.LedgerSnapshot(ROOT);old=list(snapshot.iter_events());canonical,_,_=C.load_canonical();items=canonical.project(old);pending={cid for cid,item in items.items()if item['status']!='closed'};need(pending==set(scope['carried_commitment_ids'])and len(pending)==314,'Full opening314 required');need(len(old)==scope['opening_event_count'],'Postopening events require root reconciliation')
 accepted=sources['accepted_source_receiver_followups'];need(len(accepted)==156,'Exact root accepted156 required');children=defaultdict(list)
 for i,r in enumerate(paper['rows']):children[r['commitment_id']].append((i,r))
 broad=pending-set(children);need(len(broad)==63 and set(byparent)==broad,'Exact63 broad parents and251 paper children required')
 events=[dict(schema='ResearchCommitmentEvent-v1',event='change',scope_id=scope['scope_id'],reason='Actual Theory434 root-selected producer, guard, source and observer/orientation updates require the complete inherited receiver pass.',evidence=[a['root_selection'],a['mathematical_adjudication'],paperpin],changes=dict(lines=sorted({line for cid in pending for line in items[cid]['lines']}),inputs=['Theory434-root-selected-current-producers-source-guards-and-corrections'],commitment_ids=sorted(pending)),automatic_promotions=0,root_adjudicated=False,root_approval_required=True)]
 for f in accepted:
  parent=items[f['source_triage_commitment_id']]
  events.append(dict(schema='ResearchCommitmentEvent-v1',event='register',commitment_id=f['id'],status='pending',question=f['question'],next_action=f['question'],completion_test=f['completion_test'],lines=parent['lines'],dependencies=list(dict.fromkeys([f['source_triage_commitment_id']]+parent['dependencies'])),watch_lines=list(dict.fromkeys(parent['watch_lines']+['all-lines'])),watch_inputs=list(dict.fromkeys(parent['watch_inputs']+[paperpin['sha256']])),origin=[flat(paperpin,f['exact_root_followup']['json_pointer']),flat(handoff['complete_source_followups'],'/accepted_source_receiver_followups/'+str(accepted.index(f)))],facets=[f['id']+'-receiver-test'],source_bound_kind='receiver-transfer',source_triage_predecessor=f['source_triage_commitment_id'],actual_receiver=f['actual_receiver'],guards=[f['source_guard'],f['receiver_guards']],root_adjudicated=False,root_approval_required=True,automatic_promotions=0))
 def attempt(cid,question,result,evidence,next_action,status='partial',disposition='candidate',residual=None,completion=None):
  item=items.get(cid);event=dict(schema='ResearchCommitmentEvent-v1',event='attempt',scope_id=scope['scope_id'],commitment_id=cid,question_addressed=question,outcome=status,result=result,evidence=evidence,next_action=next_action,atlas_disposition=dict(status=disposition,reason=result.get('reason','Actual source/receiver evidence retained under its root-admitted bounds; broader questions remain pending.')),changes=dict(lines=[],inputs=[],commitment_ids=[]),revisit_triggers=dict(watch_lines=item['watch_lines']if item else['all-lines'],watch_inputs=item['watch_inputs']if item else[paperpin['sha256']],additional='Any changed producer, source, guard or missing original receiver interface requires a fresh pass.'),full_parent_closed=False,adjudicated_by=None,root_adjudicated=False,root_approval_required=True,automatic_promotions=0)
  if status=='closed':event.update(completion_test_addressed=completion,residual_commitment_ids=residual or[])
  events.append(event)
 for cid in scope['carried_commitment_ids']:
  item=items[cid]
  if cid in broad:
   indices=byparent[cid];ns=sorted({n for i in indices for n in bindings[i]['test_ordinals']});selected=[r['id']for r in records if cid in r['parents']]
   ev=[flat(literalpin,'/rows/'+str(i))for i in indices]+[flat(a['root_test_adjudication'],'/tests/'+str(n-1))for n in ns]+[a['root_selection'],a['mathematical_adjudication']]
   result=dict(original_question=item['question'],status='partial',exact_binding_passes=len(indices),actual_current_test_ordinals=ns,current_scoped_record_ids=selected,original_completion_test_not_closed=True,evidence_join_is_not_new_research=True,reason='Root-admitted exact consumer assessments and actual89 primary views are linked to this original question; mathematical authority remains in those actual passes.')
   nxt=dict(original_next_action_retained=dict(exact_opening_scope=a['opening_scope'],commitment_id=cid),complete_current_test_adjudication=a['root_test_adjudication'],complete_discovery_handoff=handoff['complete_discovery_handoff'],complete_source_followups=handoff['complete_source_followups'],root_qualification=a['root_qualification'],all_original_predicates_and_pending_watches_retained=True)
   attempt(cid,item['question'],result,ev,nxt)
  else:
   facets=children[cid];triage=facets[0][1]['kind']=='source-triage';need(all(r['kind']==facets[0][1]['kind']for _,r in facets),'Mixed child predicates')
   ev=[flat(paperpin,'/rows/'+str(i))for i,_ in facets];residual=sorted({ident for _,r in facets for ident in r.get('registered_receiver_followup_ids',[])})
   result=dict(original_question=item['question'],facet_assessments=[dict(facet_id=r['facet_id'],actual_receiver=r['actual_receiver'],receiver_local_assessment=r['receiver_local_assessment'],source_hypotheses=r['source_hypotheses'],guards=r['receiver_guards_addressed'],exact_missing_input=r.get('exact_missing_input'),registered_producer_ids=r.get('registered_producer_ids',[]),disposition=r['atlas_disposition'])for _,r in facets],narrow_source_triage_only=triage,broader_parent_closed=False)
   nxt=dict(exact_root_facet_decisions=ev,remaining_receiver_followups=residual,original_next_action=item['next_action'],reopening_conditions=[r['reopening_conditions']for _,r in facets])
   dispositions={r['atlas_disposition']for _,r in facets};overall=next(iter(dispositions))if len(dispositions)==1 else'candidate'
   attempt(cid,item['question'],result,ev,nxt,status='closed'if triage else'partial',disposition=overall,residual=residual,completion=item['completion_test']if triage else None)
 for f in accepted:
  result=dict(actual_receiver=f['actual_receiver'],exact_conditional_question=f['question'],receiver_local_source_investigation=f['receiver_local_assessment'],source_hypotheses=f['source_hypotheses'],guards=f['receiver_guards'],exact_missing_receiver_test=f['question'],construction_not_completed=True,evidence_join_is_not_new_research=True)
  attempt(f['id'],f['question'],result,[flat(paperpin,f['exact_root_assessment']['json_pointer']),flat(paperpin,f['exact_root_followup']['json_pointer'])],f['question'])
 for i,e in enumerate(events,len(old)+1):e['sequence']=i
 need(len(events)==627 and sum(e['event']=='attempt'for e in events)==470,'Expected1change+156regs+314openingattempts+156newattempts')
 # Explicit simulation checks schema/accounting only. It is not a root admission.
 simulated=copy.deepcopy(events)
 for e in simulated:
  if e['event']=='attempt':e['adjudicated_by']='root'
 projected=canonical.project(old+simulated);pendingafter={cid for cid,item in projected.items()if item['status']!='closed'};need(len(projected)==485 and len(pendingafter)==275,'Unexpected dynamic485total275pending projection');need(broad<=pendingafter,'Original broad parent closed')
 out=OWN+f'campaign-events-v{version}/';packet=write_owned(out+'event-candidates.json',dict(schema='Theory434CampaignEventCandidates-v1',events=events,root_adjudicated=False,automatic_promotions=0))
 report=dict(schema='Theory434CampaignEventCandidateReview-v1',candidate_packet=packet,opening_manifest=snapshot.manifest_ref,opening_event_count=len(old),candidate_closing_event_count=len(old)+len(events),candidate_events=len(events),opening_attempts=314,new_followup_attempts=156,registrations=156,closed_narrow_triage=195,pending_receiver_children=56,original_broad_parents_pending=63,simulated_total_commitments=len(projected),simulated_pending_commitments=len(pendingafter),simulated_pending_ids=sorted(pendingafter),closed_nonmatches_watched=39,complete_discovery_handoff=handoff['complete_discovery_handoff'],complete_source_followups=handoff['complete_source_followups'],root_suffix_admission_required=True,simulation_has_no_mathematical_authority=True,automatic_promotions=0)
 snapshot.finish();s.finish();return write_owned(out+'candidate-review.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
