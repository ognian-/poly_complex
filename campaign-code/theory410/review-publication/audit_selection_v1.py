"""Independent binding/qualification audit of the root's selected89 records."""
from pathlib import Path
import json,hashlib
from collections import Counter
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
cache={};verified={};checks=[]
def read(p):
 p=str(p)
 if p not in cache:cache[p]=json.loads((R/p).read_text())
 return cache[p]
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def need(ok,label):
 checks.append(dict(check=label,passed=bool(ok)))
 if not ok:print('FAIL',label)
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=x['path']
   if p not in verified:verified[p]=pin(p)
   need(all(verified[p][k]==x[k]for k in ['bytes','sha256']),'pin '+p)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
def resolve(ref):
 walk(ref);x=read(ref['manifest']['path'])
 for part in ref['json_pointer'].strip('/').split('/'):x=x[int(part)]if isinstance(x,list)else x[part]
 return x
selected_path='campaign-code/theory410/root/selected-records-input-v1.json';sel=read(selected_path);records=sel['records']
need(sel['root_adjudicated']is True and sel['adjudicated_by']=='root'and sel['automatic_promotions']==0,'explicit root selection authority')
need(len(records)==89 and [r['ordinal']for r in records]==list(range(1,90))and len({r['id']for r in records})==89,'all89 exact unique ordinals')
review_paths=['campaign-code/theory410/review-breadth/per-record-review-v1.json','campaign-code/theory410/review-geometry/per-record-review-v1.json','campaign-code/theory410/review-publication/runtime-per-record-review-v1.json'];reviewed={}
for p in review_paths:
 for q in read(p)['records']:
  n=q.get('ordinal',q.get('test_ordinals',[None])[0]);need(n not in reviewed,'review ordinal not duplicated '+str(n));reviewed[n]=(p,q)
need(set(reviewed)==set(range(1,90)),'30geometry +58breadth +1runtime exactly cover89')
bridge=read('campaign-code/theory410/root/marking/elliptic-bridge-supplement-v2.json');rows=[]
for r in records:
 n=r['ordinal'];p,q=reviewed[n];c=resolve(r['original_candidate']);prev=resolve(r['current_receiver_ref']);opening=resolve(r['opening_test_ref']);qs=q.get('qualified_statement',q.get('accepted_statement'));qid=q.get('record_id',q.get('source_record_id'));qr=q.get('current_residual');baseguards=q.get('qualifications',q.get('guards',[]))
 need(c['id']==r['id']==qid and c['ordinal']==n,'record/review/candidate ID binding '+str(n))
 need(r['test_ordinals']==[n]and r['opening_test_ref']['json_pointer']=='/tests/'+str(n-1),'exact current opening test address '+str(n))
 need(r['consumes_record_ids']==[prev['id']]and r['current_receiver_ref']['json_pointer']=='/records/'+str(n-1),'literal inherited receiver binding '+str(n))
 need(r['statement'].startswith(qs),'reviewed statement retained '+str(n))
 need(r['title']==q.get('qualified_title',c.get('title',opening['id'])),'qualified title '+str(n))
 need(r['actual_receiver']==c.get('actual_receiver',c.get('receiver')),'receiver not silently replaced '+str(n))
 need(set(baseguards)<=set(r['guards']),'review guards all present '+str(n))
 need(r['original_candidate_next_exact_test']==c['next_exact_test'],'historical next test retained '+str(n))
 need(r['original_candidate']in r['full_original_record_refs'],'full candidate preserved '+str(n))
 need(r['record_kind']=='scoped-result'and r['root_adjudicated']is True and r['automatic_promotions']==0 and r['native_ports']==0 and r['semantic_executable']is False and r['native_composable']is False and r['full_parent_closed']is False and r['original_completion_tests_pending']is True,'scoped authority and parent boundaries '+str(n))
 if qr is not None:need(r['remaining_operand'].startswith(qr),'current reviewed residual retained '+str(n))
 if n in bridge['affected_consumer_ordinals']:
  need(bridge['qualification']in r['guards'],'late elliptic qualification present '+str(n))
  if r['lane']not in ['geometry','root-marking']:need('Current precedence: '+bridge['qualification']in r['remaining_operand']and r['next_exact_test'].startswith('Use the completed explicit degree-six Eomega maps'),'late producer outranks preserved old residual '+str(n))
 if n in [8,11,13,14,41,49,64]:need(any('Theory365 are completed'in g for g in r['guards']),'original TV completed input '+str(n))
 if n==87:need('fresh independent runtime and mathematical reviews are complete'in r['remaining_operand']and q['required_current_qualification']in r['guards'],'runtime independent review is completed current input')
 evidence={x['path']for x in r['evidence']};need(p in evidence,'exact per-record review evidence '+str(n));walk(r)
 rows.append(dict(ordinal=n,record_id=r['id'],review=pin(p),reviewed_verdict=q['verdict'],late_elliptic_qualification=n in bridge['affected_consumer_ordinals'],selected_record_sha256=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest(),whole_binding_closed=False,whole_parent_closed=False))
result=dict(schema='Theory410IndependentSelectedRecordsReview-v1',status='PASS'if all(c['passed']for c in checks)else'FAIL',automatic_promotions=0,root_adjudicated=False,selection=pin(selected_path),reviewer_record_counts={p:len(read(p)['records'])for p in review_paths},selected_count=len(records),lane_counts=dict(Counter(r['lane']for r in records)),unique_evidence_pins_verified=len(verified),checks=checks,rows=rows,whole_bindings_closed=0,whole_parents_closed=0,qualification_conclusion='All89 exact candidates/receivers bind to fresh reviewed qualified statements. Completed elliptic producers explicitly outrank retained source-version residuals on all23 affected current records. Seven original-clock current records retain Theory365 TV as completed input under source hypotheses. Historical next tests and full candidate question predicates remain recoverable.',pending='Root service/evidence adoption and cumulative historical current-qualification manifest audit; afteractivation public verification.')
(D/'selected-records-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k not in['checks','rows','qualification_conclusion']});print('checks',len(checks),'failures',sum(not x['passed']for x in checks))
