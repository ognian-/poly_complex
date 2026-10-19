"""Concrete advisory questions; names/consumer bindings never grant admission."""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse

def prepare(version):
 s=Store();scope=s.read(D+'root/execution-scope-v1.json');tests=materialize_tests(s.checked(scope['current_execution_test_portfolio']),s);out=OWN+f'question-proposals-v{version}/';index=[]
 geometry=s.read(D+'geometry/proposed-records-v1.json')['records'];gfamily={r['family_id']:r for r in geometry}
 integral=s.read(D+'integral-history/mathematical-family-records-v1.json')['records'];ifamily={r['family_id']:r for r in integral}
 ip=s.read(D+'integral-history/per-test-results-v1.json')['rows'];consumers=defaultdict(list)
 for t in ip:
  for family in t['own_mathematical_families']:consumers[family].append(t['ordinal'])
 gp=s.read(D+'geometry/per-test-passes-v1.json.gz')['rows'];gconsumers=defaultdict(list)
 for t in gp:
  for family in t['family_ids']:gconsumers[family].append(t['ordinal'])
 analytic=s.read(D+'analytic/proposed-records-v1.json')['records'];arecord={r['id']:r for r in analytic}
 for role,path,key in [('geometry',D+'geometry/new-persistent-questions-v1.json','rows'),('analytic',D+'analytic/new-discovery-questions-v1.json','questions'),('integral-history',D+'integral-history/new-discoveries-v1.json','questions')]:
  p=pin(path)
  for i,q in enumerate(s.checked(p)[key]):
   ident=q.get('id','t434-geometry-'+q.get('family_id','missing')+'-successor');record=None;family=q.get('family_id',q.get('parent_family'))
   if role=='geometry':
    record=gfamily.get(family);ns=record.get('consumer_test_ordinals',[])if record else gconsumers.get(family,[])
    if not ns and family=='octic':ns=[77,79,88]
    if not ns and family=='cm15':ns=[83,88,89]
   elif role=='integral-history':record=ifamily[family];ns=consumers[family]
   else:
    ns=q['consumer_test_ordinals'];record=arecord.get(ident.removesuffix('-successor'))
   need(ns,'No actual family test bindings: '+ident)
   original=[dict(ordinal=n,exact_inherited_test=ref(scope['current_execution_test_portfolio'],'/test_occurrences/'+str(n-1)),next_exact_test=tests[n-1]['next_exact_test'],remaining_operand=tests[n-1].get('remaining_operand'))for n in ns]
   generic=q['question'].startswith('Exactrootrecordresidual')
   question=q['question']if not generic else 'Address the retained original receiver questions for '+family+': '+' | '.join(dict.fromkeys(t['next_exact_test']for t in original))
   obligations=[question]
   if record and record.get('next_exact_test')and record['next_exact_test']not in obligations:obligations.append(record['next_exact_test'])
   predicate=dict(exact_question=question,receiver_local_construction_obligations=obligations,retain_original_completion_predicates=[t['exact_inherited_test']for t in original],guard_requirements=record.get('guards',record.get('guard',[]))if record else ['Root exact receiver, branch, marking, coefficient and effectivity qualifications must be supplied'],criterion='Root-adjudicated receiver-local proof or construction addresses every named obligation; bounded examples retain the residual and do not close the broader parent.')
   row=dict(schema='Theory434DiscoveryQuestionProposal-v1',id=ident,consumer_test_ordinals=ns,tests=ns,question=question,completion_test=predicate,original_question=ref(p,'/'+key+'/'+str(i)),original_next_tests=original,own_family_record_id=record.get('id')if record else None,root_shared_result_reconciliation_required=generic or family in ['octic','cm15'],question_closed=False,full_parent_closed=False,root_adjudicated=False,adjudicated_by=None,automatic_promotions=0)
   pp=write_owned(out+'discoveries/'+ident+'.json',row);index.append(dict(id=ident,proposal=pp,consumer_test_ordinals=ns,root_shared_result_reconciliation_required=row['root_shared_result_reconciliation_required']))
 normalized=s.read(OWN+'paper-templates-v1/paper-facet-root-review-template.json');source=[]
 for r in normalized['rows']:
  if r['kind']!='source-triage':continue
  ident='t434-receiver-followup-'+r['commitment_id'].removeprefix('wave46-triage-')
  actions=r.get('concrete_followup_questions')or[r['next_action']]
  row=dict(schema='Theory434SourceReceiverQuestionProposal-v1',id=ident,source_triage_commitment_id=r['commitment_id'],source_triage_facet_id=r['facet_id'],original_source_assessment=r['original_advisory'],original_source_facet_question=r['question_addressed'],source_statement_location=r['source_statement_location'],source_hypotheses=r['source_hypotheses'],actual_receiver=r['actual_receiver'],receiver_guards=r['receiver_guards_addressed'],question=actions[0]if len(actions)==1 else actions,completion_test=dict(required_constructions=actions,exact_receiver=r['actual_receiver'],source_hypotheses=r['source_hypotheses'],guard_checks=r['receiver_guards_addressed'],criterion='Construct or independently reconstruct the stated receiver-local test under every applicable source hypothesis; retain bounded failures and original completion predicates separately.'),next_action=r['next_action'],reopening_conditions=r['reopening_conditions'],source_assessment_evidence=r['evidence'],consumer_test_ordinals=None,consumer_binding_requires_root=True,canonical_registration_proposed=False,root_adjudicated=False,broader_parent_closed=False,automatic_promotions=0)
  pp=write_owned(out+'source-followups/'+ident+'.json',row);source.append(dict(id=ident,source_triage_commitment_id=r['commitment_id'],facet_id=r['facet_id'],proposal=pp))
 need(len(index)==34 and len(source)==195,'Expected34 discovery and195 triage receiver proposals')
 result=dict(schema='Theory434QuestionProposalIndex-v1',discoveries=index,source_receiver_followups=source,discovery_count=len(index),source_receiver_followup_count=len(source),canonical_registrations=0,root_adjudication_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'proposal-index.json',result)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
