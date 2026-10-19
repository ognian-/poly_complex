"""Advisory review templates from sealed actual434 passes. No root admission inferred."""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse
FILES={'geometry':'geometry/per-test-passes-v1.json.gz','analytic':'analytic/per-test-results-v1.json','integral-history':'integral-history/per-test-results-v1.json'}
ANALYTIC={'literal':'analytic/literal-results-v1.json.gz','source':'analytic/source-consumer-results-v1.json.gz','discovery':'analytic/discovery-consumer-results-v1.json.gz','discussion':'analytic/discussion-consumer-results-v1.json'}

def prepare(version,root_per_test=None):
 s=Store();scope=s.read(D+'root/execution-scope-v1.json');base=s.read(OWN+'inherited-v1/inventory-report.json');oldtests=materialize_tests(s.checked(scope['current_execution_test_portfolio']),s);pertest={};packets={};allpasses={}
 for role,file in FILES.items():
  p=pin(D+file);packets[role]=p;j=s.checked(p);key='tests'if 'tests'in j else'rows'
  for i,r in enumerate(j[key]):
   n=r['ordinal'];need(n not in pertest,'Unexpected duplicate research owner');rr=ref(p,'/'+key+'/'+str(i));pertest[n]=(role,r,rr)
   if role=='geometry':
    ps=r['changed_producer_passes'];statement=' '.join(p['result']for p in ps);remaining=' '.join(p['remaining']for p in ps);evidence=[e for p in ps for e in p['evidence']];actual=None
   else:
    statement=r.get('changed_result',r.get('current_mathematical_pass'));remaining=r['remaining_operand'];evidence=[p];actual=r.get('actual_receiver')
   # Actual receiver text must be supplied/qualified by root when the packet omits it.
   allpasses[n]=dict(ordinal=n,actual_pass=rr,actual_receiver=actual,current_statement=statement,remaining_operand=remaining,next_exact_test=r.get('next_exact_test',remaining if role=='geometry'else oldtests[n-1]['next_exact_test']),exact_original_next_test=oldtests[n-1]['next_exact_test'],substantive_evidence=evidence,actual_receiver_requires_root=actual is None,shared_root_view_required=n in [77,79,83,88,89],automatic_promotions=0)
 need(set(pertest)==set(range(1,90))-{87},'Expected actual88 research passes and root87 gap')
 rootviews={}
 if root_per_test:
  p=pin(root_per_test);packets['root']=p;j=s.checked(p);key='tests'if 'tests'in j else'rows'
  for i,r in enumerate(j[key]):
   n=r['ordinal'];need(n in [77,79,83,87,88,89]and n not in rootviews,'Unexpected/duplicate shared root ordinal');rr=ref(p,'/'+key+'/'+str(i));rootviews[n]=(r,rr)
   if n==87:
    pertest[n]=('root',r,rr);allpasses[n]=dict(ordinal=n,actual_pass=rr,actual_receiver=r.get('actual_receiver'),current_statement=r.get('current_statement',r.get('changed_result',r.get('current_mathematical_pass'))),remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test'],substantive_evidence=[p],automatic_promotions=0)
   else:
    geometrypass=allpasses[n]['actual_pass'];allpasses[n]=dict(ordinal=n,actual_pass=rr,actual_receiver=r.get('actual_receiver'),current_statement=r.get('current_statement',r.get('changed_result',r.get('current_mathematical_pass'))),remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test'],shared_geometry_pass=geometrypass,substantive_evidence=[p],automatic_promotions=0)
 # Preserve explicit analytic consumer assessments, which are stronger than test joins.
 analytic={}
 for kind,file in ANALYTIC.items():
  p=pin(D+file);j=s.checked(p);idx={}
  for i,r in enumerate(j['rows']):
   if kind=='literal':k=pair(r)
   elif kind=='source':k=(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
   elif kind=='discovery':k=(r.get('discovery_id',r.get('question_id',r.get('id'))),r['consumer_test_ordinal'])
   else:k=(r.get('persistent_question_id',r.get('identity')),r['consumer_test_ordinal'])
   need(k not in idx,'Duplicate analytic assessment');idx[k]=(r,ref(p,'/rows/'+str(i)))
  analytic[kind]=idx
 out=OWN+f'actual-templates-v{version}/';outputs={};deficits={};coverage={}
 for kind,mp in base['consumer_maps'].items():
  rows=[];specific=0;bounded=0;missing=0
  for i,old in enumerate(s.checked(mp)['rows']):
   original=s.resolve(old['exact_inherited_row'])if 'exact_inherited_row'in old else s.resolve(old['exact_inherited_question'])
   if kind=='literal':k=pair(original)
   elif kind=='source':k=(original['source_kind'],original['source_id'],original['consumer_test_ordinal'])
   elif kind=='discovery':k=(old['discovery_id'],old['test_ordinals'][0])
   else:k=(original['persistent_question_id'],original['consumer_test_ordinal'])
   actual=[];ev=[]
   if k in analytic[kind]:
    r,rr=analytic[kind][k];actual.append(dict(kind='explicit-current-consumer-assessment',assessment=rr));ev.append(rr['manifest']);specific+=1
   for n in old['test_ordinals']:
    if n in rootviews:
     rootrow,rootref=rootviews[n];actual.append(dict(kind='actual-root-shared-or-trajectory-pass',ordinal=n,exact_pass=rootref,current_statement=rootrow.get('current_statement',rootrow.get('changed_result',rootrow.get('current_mathematical_pass'))),remaining_operand=rootrow['remaining_operand'],next_exact_test=rootrow['next_exact_test']));ev.append(rootref['manifest'])
    if n not in pertest:actual.append(dict(kind='MISSING-ROOT-TEST',ordinal=n));missing+=1;continue
    role,r,rr=pertest[n]
    if role=='root':continue
    if role=='analytic'and k in analytic[kind]:continue
    if role=='geometry':
     actual.append(dict(kind='actual-changed-family-pass-needs-consumer-pertinence-review',ordinal=n,exact_pass=rr,changed_producer_passes=r['changed_producer_passes']))
     ev.extend(e for p in r['changed_producer_passes']for e in p['evidence'])
    else:
     actual.append(dict(kind='actual-original-line-pass-needs-consumer-pertinence-review',ordinal=n,exact_pass=rr,actual_receiver=r.get('actual_receiver'),current_mathematical_pass=r.get('current_mathematical_pass',r.get('changed_result')),family_records=r.get('family_records',r.get('substantive_current_pass',[])),remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test']))
     ev.append(rr['manifest'])
    bounded+=1
   dedup={p['path']:p for p in ev}
   rows.append(dict(inherited_consumer=ref(mp,'/rows/'+str(i)),exact_original_consumer=old.get('exact_inherited_row',old.get('exact_inherited_question')),receiver_local_assessment=actual,evidence=list(dedup.values()),root_pertinence_review_required=True,full_parent_closed=False,automatic_promotions=0))
  outputs[kind]=write_owned(out+kind+'-consumer-review-template.json.gz',dict(schema='Theory434ConsumerRootReviewTemplate-v1',kind=kind,root_adjudicated=False,adjudicated_by=None,rows=rows,template_only=True,automatic_promotions=0))
  coverage[kind]=dict(exact_consumers=len(rows),explicit_analytic_consumer_assessments=specific,bounded_other_role_passes=bounded,missing_root_test_views=missing)
 primary=[allpasses.get(n,dict(ordinal=n,actual_pass=None,actual_receiver=None,current_statement=None,remaining_operand=None,next_exact_test=None,missing_root_trajectory=True,automatic_promotions=0))for n in range(1,90)]
 outputs['primary89']=write_owned(out+'primary89-root-review-template.json',dict(schema='Theory434Primary89RootReviewTemplate-v1',root_adjudicated=False,adjudicated_by=None,tests=primary,template_only=True,automatic_promotions=0))
 outputs['per_test_packets']=packets
 report=dict(schema='Theory434ActualTemplatePreparation-v1',outputs=outputs,coverage=coverage,missing_root_primary_ordinals=[]if 87 in rootviews else[87],shared_root_results_must_be_integrated=[n for n in [77,79,83,88,89]if n not in rootviews],geometry_actual_receiver_text_requires_root=True,no_generated_join_admitted_as_mathematical_pass=True,automatic_promotions=0)
 s.finish();return write_owned(out+'preparation-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--root-per-test');a=p.parse_args();print(json.dumps(prepare(a.version,a.root_per_test),indent=2))
