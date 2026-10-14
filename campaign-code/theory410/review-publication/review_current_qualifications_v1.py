"""Independent exact historical-row and pure current-view projection check."""
from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'));sys.path.insert(0,str(R/'campaign-code/theory410/publication-engineering'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
from assemble_authorized_inputs_v4 import validate_cumulative_qualification

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,msg):
 if not ok:raise ValueError(msg)
path='campaign-code/theory410/root/reviewed-record-receiver-qualifications-v1.json';doc=read(path);qs=doc['qualifications'];oldpath='campaign-code/theory409/root/reviewed-record-receiver-qualifications-v1.json';old=read(oldpath)['qualifications'];by={q['record_id']:q for q in qs};prior={q['record_id']:q for q in old};adpath='campaign-code/theory410/root/historical-qualification-admission-v1.json';ad=read(adpath);changed={i for i in prior if prior[i]!=by[i]};added=set(by)-set(prior);unchanged=set(prior)-changed
need(len(by)==len(qs)==38 and len(changed)==6 and len(added)==12 and len(unchanged)==20,'38 distinct qualifications and exact revision partition');need(doc['root_adjudicated']is True and doc['adjudicated_by']=='root'and doc['automatic_promotions']==0,'Root manifest authority')
owner=QualifiedReviewedFrontier.__new__(QualifiedReviewedFrontier);owner._qualifications=by
sp=importlib.util.spec_from_file_location('previous_qualified_reader',D/'reviewed_frontier_qualified_before_v1.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);previous=m.QualifiedReviewedFrontier.__new__(m.QualifiedReviewedFrontier);previous._qualifications=prior
cache={};rows=[]
for q in qs:
 i=q['record_id'];need(q['root_adjudicated']is True and q['adjudicated_by']=='root'and q['automatic_promotions']==0 and q['native_execution']is False,'Qualification authority '+i)
 if i in changed:need(validate_cumulative_qualification(prior[i],q),'Immediate-prior object/hash and mathematical fields '+i)
 if i in changed|added:
  need(q==next(x for x in ad['qualifications']if x['record_id']==i),'Root adopted exact row '+i)
 ref=q.get('historical_record_manifest')
 if ref is None:
  # Older rows are found by exact ID in their pinned historical frontier libraries.
  cfg=read('theory409-search-current-v1.json');libs=read(cfg['reviewed_frontier']['manifest']['path'])['libraries']
  found=[]
  for lib in libs:
   p=lib['records']['path']
   if p not in cache:cache[p]=read(p)['records']
   found.extend((lib['records'],r)for r in cache[p]if r['id']==i)
  need(len(found)==1,'Unique historical row '+i);ref,r=found[0]
 else:
  p=ref['path'];need(pin(p)==ref,'Historical record manifest pin '+i)
  if p not in cache:cache[p]=read(p)['records']
  matches=[r for r in cache[p]if r['id']==i];need(len(matches)==1,'Unique historical row '+i);r=matches[0]
 raw=canonical(r);need(sha256(raw).hexdigest()==q['historical_record_sha256'],'Original mathematical bytes '+i);view=owner.current_view(r)
 if i in unchanged:need(view==previous.current_view(r),'Untouched20 current projections retain entire behavior '+i)
 else:
  need(view['remaining_operand']==q.get('current_remaining_operand',q.get('retained_residual'))and view['next_exact_test']==q['current_next_exact_test'],'Explicit current residual/next projection '+i)
  need(view['historical_remaining_operand']==r.get('remaining_operand')and view['historical_next_exact_test']==r.get('next_exact_test'),'Historical original fields retained '+i)
  for k in ['status','record_kind','automatic_promotions','native_ports','semantic_executable','full_parent_closed','original_completion_tests_pending']:need(view.get(k)==r.get(k),'Authority/completion unchanged '+i+' '+k)
 need(canonical(r)==raw,'Projection did not mutate source '+i)
 rows.append(dict(record_id=i,kind='amended-existing'if i in changed else'new-current-qualification'if i in added else'unchanged-current-qualification',historical_record=ref,current_remaining_operand=view.get('remaining_operand'),current_next_exact_test=view.get('next_exact_test'),historical_math_bytes_unchanged=True,authority_and_completion_preserved=True))
result=dict(schema='Theory410IndependentCurrentQualificationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,manifest=pin(path),previous_manifest=pin(oldpath),root_admission=pin(adpath),backend=pin('apoly/reviewed_frontier_qualified.py'),total_current_ids=38,amended_existing_ids=6,new_ids=12,unchanged_ids=20,all_original_fields_and_authority_preserved=True,pure_current_projection_checked=True,full_public_configuration_execution_pending=True,rows=rows,scope='Historical record digests, root-adopted exact current qualification objects, second-generation preservation and actual pure view projections. No mathematical proof replay or active-alias mutation.')
(D/'current-qualification-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS all38 qualified historical records')
