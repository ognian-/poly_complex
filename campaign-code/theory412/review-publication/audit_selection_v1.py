"""Fresh exact candidate/review/receiver bindings for the root's89 selected rows."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip,json
D=Path(__file__).resolve().parent;ROOT=D.parents[2];C='campaign-code/theory412/';cache={};verified={};checks=[]
def read(p):
 if p not in cache:
  b=(ROOT/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,label):
 checks.append(dict(check=label,passed=bool(ok)))
 if not ok:raise AssertionError(label)
def walk(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=set(x):
   p=x['path'];actual=verified[p] if p in verified else pin(p);verified[p]=actual;need(actual=={k:x[k]for k in ['path','bytes','sha256']},'pin '+p)
  for v in x.values():walk(v)
 elif type(x)is list:
  for v in x:walk(v)
def resolve(ref):
 walk(ref);x=read(ref['manifest']['path'])
 for s in ref['json_pointer'].strip('/').split('/'):x=x[int(s)]if type(x)is list else x[s]
 return x
if __name__=='__main__':
 selected=C+'root/selected-records-input-v1.json';sel=read(selected);rows=sel['records'];need(sel['root_adjudicated']is True and sel['adjudicated_by']=='root'and sel['automatic_promotions']==0,'root selected authority')
 need(len(rows)==89 and [r['ordinal']for r in rows]==list(range(1,90))and len({r['id']for r in rows})==89,'exact unique89 rows')
 reviewpaths=[C+d+'/per-record-review-v1.json'for d in ['review-math-breadth','review-math-geometry','review-runtime']];reviews={}
 for p in reviewpaths:
  rr=read(p)['records'];rr=list(rr.values())if type(rr)is dict else rr
  for q in rr:need(q['ordinal']not in reviews,'unique reviewed ordinal '+str(q['ordinal']));reviews[q['ordinal']]=(p,q)
 need(set(reviews)==set(range(1,90)),'58breadth30geometry1runtime covers89')
 precedence=read(C+'root/current-producer-precedence-v1.json');walk(precedence);summary=[]
 for r in rows:
  n=r['ordinal'];rp,q=reviews[n];c=resolve(r['original_candidate']);old=resolve(r['current_receiver_ref']);test=resolve(r['opening_test_ref'])
  qid=q.get('id',q.get('record_id',q.get('source_record_id')));need(qid==r['id']==c['id']and c['ordinal']==n,'candidate/review identity '+str(n))
  need(r['test_ordinals']==[n]and r['opening_test_ref']['json_pointer']=='/tests/'+str(n-1),'opening test address '+str(n))
  need(r['consumes_record_ids']==[old['id']]and r['current_receiver_ref']['json_pointer']=='/records/'+str(n-1),'inherited receiver address '+str(n))
  statement=q.get('qualified_statement',q.get('accepted_statement'));statement=statement.replace(', conditional on their separate fresh review.','; their separate fresh review is now completed.')
  need(r['statement'].startswith(statement),'reviewed statement retained '+str(n));need(bool(r['title']) and (not q.get('qualified_title') or r['title']==q['qualified_title']),'qualified title '+str(n))
  need(r['actual_receiver']==c.get('actual_receiver',c.get('receiver')),'actual receiver unchanged '+str(n))
  need(set(q.get('qualifications',q.get('guards',[])))<=set(r['guards']),'review guards retained '+str(n))
  need(r['original_candidate_next_exact_test']==c['next_exact_test']and r['original_candidate']in r['full_original_record_refs'],'historical candidate/test retained '+str(n))
  need(r['record_kind']=='scoped-result'and r['root_adjudicated']is True and r['adjudicated_by']=='root'and r['automatic_promotions']==0 and r['native_ports']==0 and r['semantic_executable']is False and r['native_composable']is False and r['full_parent_closed']is False and r['original_completion_tests_pending']is True,'authority and compound boundary '+str(n))
  debt=q.get('current_residual',c.get('remaining_operand'))
  if n!=87:need(r['remaining_operand'].startswith(debt),'current residual retained '+str(n))
  else:need('Current independent runtime review is completed' in r['remaining_operand']and 'root activation' in r['remaining_operand'],'runtime fresh review precedence')
  for item in precedence['qualifications']:
   if n in item['consumer_test_ordinals']:
    need(item['qualification']in r['guards']and item['completed_input']in r['statement']and item['remaining_boundary']in r['remaining_operand']and item['next_probe']in r['next_exact_test'],'actual current producer precedence '+str(n))
  need(rp in {p['path']for p in r['evidence']},'exact review evidence '+str(n));walk(r)
  summary.append(dict(ordinal=n,id=r['id'],independent_review=pin(rp),selected_record_sha256=sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),whole_binding_closed=False,whole_parent_closed=False))
 result=dict(schema='Theory412IndependentSelectedRecordsReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,selection=pin(selected),reviewer_record_counts={p:len(read(p)['records'])for p in reviewpaths},selected_count=89,lane_counts=dict(Counter(r['lane']for r in rows)),unique_evidence_pins_verified=len(verified),checks=checks,rows=summary,whole_bindings_closed=0,whole_parents_closed=0,qualification_conclusion='All89 candidate IDs and actual receivers bind to their fresh per-record reviews. Explicit current producer precedence retains completed412 inputs and their precise residual boundaries. Historical original candidates and full inherited receiver addresses remain intact. No scoped record closes a compound parent or adds native authority.',remaining='Exact all-binding partition and cumulative historical qualification/public command audits are separate required reviews.')
 target=D/'selected-records-review-v1.json';data=json.dumps(result,indent=2,sort_keys=True)+'\n';assert not target.exists() or target.read_text()==data;target.write_text(data);print(json.dumps(dict(status='PASS',records=89,pins=len(verified),checks=len(checks))))
