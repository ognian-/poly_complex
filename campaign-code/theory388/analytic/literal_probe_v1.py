"""Frozen literal receiver searches; no theorem is inferred from search outcomes."""
from pathlib import Path
import json,gzip,hashlib,sys,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
old=json.load(open(ROOT/'campaign-code/theory387/analytic/literal-binding-questions-v1.json'))['rows'];latest=json.load(open(ROOT/'campaign-code/theory387/root/complete-receiver-coverage-v1.json'))['rows'];L={(x['commitment_id'],x['facet_id']):x for x in latest};rows=[]
for r in old:
 z=L[(r['commitment_id'],r['facet_id'])];q=(r['facet_id']+' '+r['commitment_id']+' '+str(r['original_question'])+' '+z['current_residual']+' Need a literal marked source-to-target map preserving original guards, fixed state and generator domain; test the changed correlated source, interval port, entropy cutoff or fixed-Q observer without assuming transport.')[:4096];rows.append(dict(binding_index=r['binding_index'],commitment_id=r['commitment_id'],facet_id=r['facet_id'],original_question=r['original_question'],original_context=r['original_context'],original_operative_row=r['original_operative_row'],all_context_refs=r['all_context_refs'],current_family=r['current_family'],current_root_residual=z['current_residual'],current_root_argument=z['receiver_local_argument'],query=q,query_frozen_before_receiver_proposal=True))
(P/'literal-binding-questions-v1.json').write_text(json.dumps(dict(schema='Theory388LiteralQuestions-v1',utc=time.time(),rows=rows),indent=2)+'\n')
owner=QualifiedReviewedFrontier(json.load(open(ROOT/'search-current.json')));out=[]
try:
 for i,r in enumerate(rows):
  v=owner.query(r['query'],3);out.append(dict(binding_index=i,commitment_id=r['commitment_id'],facet_id=r['facet_id'],query_sha256=hashlib.sha256(r['query'].encode()).hexdigest(),matches=[{k:v for k,v in z.items()if k!='record'}for z in v['matches']],eligible_records=v['eligible_records'],full_order_sha256=hashlib.sha256(json.dumps(v['full_eligible_order']).encode()).hexdigest(),authority='retrieval only; missing producer remains exact input obligation'))
  if i%100==0:print(i,flush=True)
finally:owner.close()
with gzip.open(P/'literal-binding-search-results-v1.json.gz','wt')as f:json.dump(out,f)
print('actual950 searches',len(out),flush=True)
