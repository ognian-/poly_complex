"""Complete inherited views plus separately indexed new leads; no ontology inference."""
from common_v1 import *
import argparse

def prepare(version,proposal_index=None):
 s=Store();scope=s.read(D+'root/execution-scope-v1.json');inputs=scope['complete_current_inputs'];old=s.checked(inputs['new_discovery_handoff']);questions=[]
 for i,q in enumerate(old['questions']):
  row=dict(id=q['id'],tests=q['tests'],historical_discovery=ref(inputs['new_discovery_handoff'],'/questions/'+str(i)),question_closed=q.get('question_closed',False),full_parent_closed=False,broader_parent_closed=False,mandatory_successor_consumers=True,original_predicate_and_all_hypotheses_retained=True,automatic_promotions=0)
  for key in ['scoped_completion','reopening_conditions','latest_reopening','discovery_state_history']:
   if key in q:row[key]=copy.deepcopy(q[key])
  questions.append(row)
 new=[]
 for role,path,key in [('geometry',D+'geometry/new-persistent-questions-v1.json','rows'),('analytic',D+'analytic/new-discovery-questions-v1.json','questions'),('integral-history',D+'integral-history/new-discoveries-v1.json','questions')]:
  p=pin(path)
  for i,q in enumerate(s.checked(p)[key]):
   new.append(dict(role=role,exact_new_question=ref(p,'/'+key+'/'+str(i)),id=q.get('id'),consumer_test_ordinals=q.get('consumer_test_ordinals',q.get('tests')),question=q['question'],completion_test=q.get('completion_test'),reopening=q.get('reopening',q.get('watch')),missing_explicit_fields=[k for k in ['id','consumer_test_ordinals','completion_test']if not q.get(k)],root_identity_and_consumer_admission_required=True,automatic_promotions=0))
 inventory=s.checked(scope['wave46_registration']['inventory']);facets=[dict(facet_id=f['facet_id'],commitment_id=f['commitment_id'],kind=f['kind'],exact_paper_facet=ref(scope['wave46_registration']['inventory'],'/facets/'+str(i)),full_original_question_and_completion_retained=True,root_followup_decision_required=True,automatic_promotions=0)for i,f in enumerate(inventory['facets'])]
 admitted_proposals=[];source_proposals=[]
 if proposal_index:
  proposals=s.read(proposal_index);seen={q['id']for q in questions}
  for entry in proposals['discoveries']:
   q=s.checked(entry['proposal']);need(q['id']not in seen,'Repeated discovery proposal identity');seen.add(q['id']);admitted_proposals.append(entry['proposal'])
   questions.append(dict(id=q['id'],tests=q['tests'],question=q['question'],completion_test=q['completion_test'],exact_discovery_question=ref(entry['proposal']),root_proposal_requires_admission=True,question_closed=False,full_parent_closed=False,mandatory_successor_consumers=True,automatic_promotions=0))
  source_proposals=proposals['source_receiver_followups']
 out=OWN+f'handoff-templates-v{version}/';discovery=write_owned(out+'complete-inherited-discovery-handoff.json',dict(schema='Theory434InheritedDiscoveryHandoffTemplate-v1',questions=questions,new_question_candidates=new,new_question_proposals=admitted_proposals,all_inherited_questions_preserved=True,all_original_completion_predicates_preserved=True,template_only=True,root_adjudicated=False,automatic_promotions=0))
 sources=dict(s.checked(inputs['source_followups']),schema='Theory434SourceFollowupsTemplate-v1',exact_inherited_sources=inputs['source_followups'],new_paper_facet_questions=facets,source_receiver_question_proposals=source_proposals,source_identity_admission_required=True,template_only=True,root_adjudicated=False,automatic_promotions=0)
 source=write_owned(out+'complete-source-followups-template.json',sources)
 report=dict(schema='Theory434HandoffTemplateReview-v1',complete_inherited_discovery_handoff=discovery,complete_source_followups=source,inherited_questions=len(old['questions']),inherited_consumer_pairs=sum(len(q['tests'])for q in old['questions']),proposed_current_questions=len(questions),proposed_current_consumer_pairs=sum(len(q['tests'])for q in questions),inherited_completed_local_questions=sum(q['question_closed']for q in questions),new_research_question_candidates=len(new),new_paper_facets=len(facets),source_receiver_question_proposals=len(source_proposals),all_seven_addenda=scope['mandatory_successor_addenda'],no_recursive_historical_copying=True,new_leads_not_merged_into_generic_parent=True,root_missing_fields=[dict(exact_question=r['exact_new_question'],missing=r['missing_explicit_fields'])for r in new if r['missing_explicit_fields']]if not proposal_index else[],automatic_promotions=0)
 s.finish();return write_owned(out+'handoff-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--proposal-index');a=p.parse_args();print(json.dumps(prepare(a.version,a.proposal_index),indent=2))
