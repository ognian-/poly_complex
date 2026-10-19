"""Integrate admitted source decisions and current root residuals into advisory views."""
from common_v1 import *
import argparse

def prepare(version):
 s=Store();opening=s.read(D+'root/execution-scope-v1.json');selectionpin=pin(D+'root/selected-records-v1.json');records=s.checked(selectionpin)['records'];rindex={r['id']:(r,i)for i,r in enumerate(records)};paperpin=pin(D+'root/paper-facet-adjudication-v1.json');paper=s.checked(paperpin);need(paper.get('root_adjudicated')is True,'Admitted paper decisions required');idx=s.read(OWN+'question-proposals-v2/proposal-index.json');questions=[];out=OWN+f'reviewed-handoffs-v{version}/'
 oldpin=opening['complete_current_inputs']['new_discovery_handoff'];old=s.checked(oldpin)
 for i,q in enumerate(old['questions']):
  row=dict(id=q['id'],tests=q['tests'],historical_discovery=ref(oldpin,'/questions/'+str(i)),question_closed=q.get('question_closed',False),full_parent_closed=False,broader_parent_closed=False,mandatory_successor_consumers=True,automatic_promotions=0)
  for key in ['scoped_completion','reopening_conditions','latest_reopening','discovery_state_history']:
   if key in q:row[key]=copy.deepcopy(q[key])
  questions.append(row)
 new=[]
 for entry in idx['discoveries']:
  proposal=s.checked(entry['proposal']);q=copy.deepcopy(proposal);shared=entry.get('root_shared_result_reconciliation_required',False)
  if shared:
   family=q['id'].removeprefix('t434-geometry-').removesuffix('-successor')
   producerids=['t434-root-octic-leading-Segre','t434-root-octic-normalcone-Cech']if 'octic'in family else['t434-root-C49-pure-Hurwitz-lattice']
   current=[rindex[p][0]for p in producerids]
   question=' | '.join(dict.fromkeys(r['next_exact_test']for r in current))
   if family in ['cm15','root-C49-rational-projectors-CM15-boundary']:question+=' Preserve the separate original CM15/CM-type target and marked comparison predicates; unmarked lattice transitivity does not supply them.'
   q.update(question=question,completion_test=dict(exact_question=question,remaining_operands=[r['remaining_operand']for r in current],guards=[r['guards']for r in current],criterion='Address every stated remaining operand on the actual receiver while retaining all original target and marking predicates.'),current_root_producers=[ref(selectionpin,'/records/'+str(rindex[p][1]))for p in producerids],superseded_advisory_placeholder=ref(entry['proposal']),completed_Segre_leading8_and_pure_Hurwitz_transitivity_are_inputs=True)
  pp=write_owned(out+'new-questions/'+q['id']+'.json',q);new.append(dict(id=q['id'],proposal=pp,tests=q['tests']))
  questions.append(dict(id=q['id'],tests=q['tests'],question=q['question'],completion_test=q['completion_test'],exact_discovery_question=ref(pp),question_closed=False,full_parent_closed=False,mandatory_successor_consumers=True,automatic_promotions=0))
 need(len(new)==40 and len(questions)==1665,'Expected1625+40 retained questions')
 discovery=write_owned(out+'complete-discovery-handoff.json',dict(schema='Theory434ReviewedDiscoveryHandoffCandidate-v1',questions=questions,new_question_proposals=new,inherited_questions=1625,new_questions=40,root_selection=selectionpin,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
 currentrows=[];watched=[];accepted=[];byfacet={r['facet_id']:r for r in paper['rows']}
 for i,r in enumerate(paper['rows']):
  currentrows.append(dict(facet_id=r['facet_id'],commitment_id=r['commitment_id'],kind=r['kind'],outcome=r['outcome'],exact_current_assessment=ref(paperpin,'/rows/'+str(i)),registered_receiver_followup_ids=r.get('registered_receiver_followup_ids',[]),reopening_conditions=r['reopening_conditions']))
  if r.get('triage_disposition')=='bounded-nonmatch':watched.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],exact_assessment=ref(paperpin,'/rows/'+str(i)),receiver_local_assessment=r['receiver_local_assessment'],reopening_conditions=r['reopening_conditions'],new_receiver_followup_registered=False))
 for i,f in enumerate(paper['source_followups']):
  a=byfacet[f['source_facet_id']];accepted.append(dict(f,actual_receiver=a['actual_receiver'],receiver_guards=a['receiver_guards_addressed'],source_statement_location=a['source_statement_location'],exact_root_followup=ref(paperpin,'/source_followups/'+str(i)),exact_root_assessment=ref(paperpin,'/rows/'+str(paper['rows'].index(a))),status='pending',canonical_registration_required=True,completion_test=dict(exact_question=f['question'],actual_receiver=a['actual_receiver'],source_hypotheses=f['source_hypotheses'],receiver_guards=a['receiver_guards_addressed'],criterion='Receiver-local construction or prospective test addresses this exact conditional question; source-scoped triage and bounded prerequisite estimates alone do not complete it.')))
 need(len(accepted)==156 and len(watched)==39,'Root156 accepted followups/39 bounded watched nonmatches required')
 oldsrcpin=opening['complete_current_inputs']['source_followups'];sources=dict(s.checked(oldsrcpin),schema='Theory434ReviewedSourceFollowupsCandidate-v1',exact_inherited_sources=oldsrcpin,current_paper_facet_assessments=paperpin,current_paper_facet_results=currentrows,accepted_source_receiver_followups=accepted,closed_triage_watched_nonmatches=watched,all_inherited_addenda=opening['mandatory_successor_addenda'],root_adoption_required=True,root_adjudicated=False,automatic_promotions=0)
 source=write_owned(out+'complete-source-followups.json',sources)
 decisions=write_owned(out+'source-followup-decisions-draft.json',dict(schema='Theory434CompleteSourceDiscoveryAdmissionDraft-v1',complete_discovery_handoff=discovery,complete_source_followups=source,root_paper_adjudication=paperpin,accepted_receiver_followups=156,closed_nonmatches_watched=39,root_adjudicated=False,adjudicated_by=None,automatic_promotions=0))
 report=dict(schema='Theory434ReviewedHandoffPreparation-v1',complete_discovery_handoff=discovery,complete_source_followups=source,source_followup_decisions_draft=decisions,new_questions=new,inherited_questions=1625,current_questions=len(questions),new_questions_count=40,accepted_canonical_receiver_followups=156,closed_nonmatches_watched=39,canonical_discovery_duplicates=0,all_seven_addenda_preserved=True,root_adoption_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'preparation-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
