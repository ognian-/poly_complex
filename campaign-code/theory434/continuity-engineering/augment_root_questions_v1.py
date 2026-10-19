"""Bind admitted root/source residuals to exact consumers; proposals remain advisory."""
from common_v1 import *
import argparse

def prepare(version):
 s=Store();old=s.read(OWN+'question-proposals-v1/proposal-index.json');selectedpin=pin(D+'root/selected-records-v1.json');selected=s.checked(selectedpin);need(selected.get('root_adjudicated')is True,'Root selection required');rows=copy.deepcopy(old['discoveries']);out=OWN+f'question-proposals-v{version}/';new=[]
 for i,r in enumerate(selected['records']):
  if any(r['id'].startswith('t434-'+role+'-')for role in ['geometry','analytic','integral']):continue
  ns=r.get('consumed_test_ordinals',r.get('consumer_test_ordinals'));need(ns,'Explicit root record consumers required');ident=r['id']+'-successor';question=r['next_exact_test'];original=ref(selectedpin,'/records/'+str(i))
  q=dict(schema='Theory434RootQuestionProposal-v1',id=ident,question=question,completion_test=dict(exact_question=question,actual_receiver=r['actual_receiver'],required_remaining_operand=r['remaining_operand'],guard_requirements=r['guards'],criterion='Root-adjudicated receiver-local construction or proof addresses the named next test and original unprovided interface; bounded instances retain every residual.'),tests=ns,consumer_test_ordinals=ns,actual_receiver=r['actual_receiver'],original_receiver=r.get('original_receiver'),exact_current_root_record=original,parents=r['parents'],guards=r['guards'],remaining_operand=r['remaining_operand'],next_action=question,question_closed=False,full_parent_closed=False,root_adjudicated=False,automatic_promotions=0)
  p=write_owned(out+'discoveries/'+ident+'.json',q);entry=dict(id=ident,proposal=p,consumer_test_ordinals=ns,root_shared_result_reconciliation_required=False);rows.append(entry);new.append(entry)
 need(len(new)==6 and len(rows)==40 and len({r['id']for r in rows})==40,'Expected34+rootnew6 distinct questions')
 bindings=[dict(ordinal=n,new_question_proposals=[dict(id=r['id'],proposal=r['proposal'])for r in rows if n in r['consumer_test_ordinals']])for n in range(1,90)]
 bindingpin=write_owned(out+'new-question-consumer-bindings.json',dict(schema='Theory434NewQuestionConsumerBindings-v1',tests=bindings,question_count=len(rows),current_root_selection=selectedpin,root_adjudicated=False,automatic_promotions=0))
 report=dict(old,discoveries=rows,discovery_count=len(rows),original_research_questions=34,root_new_questions=6,new_question_consumer_bindings=bindingpin,root_current_selection=selectedpin,root_adjudication_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'proposal-index.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
