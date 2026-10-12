from pathlib import Path
import sys,json,time,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
questions=json.load(open(P/'literal-binding-questions-v1.json'));owner=QualifiedReviewedFrontier(json.load(open(ROOT/'search-current.json')));rows=[]
try:
 for i,r in enumerate(questions['rows']):
  start=time.time();out=owner.query(r['query'],3)
  rows.append(dict(binding_index=i,commitment_id=r['commitment_id'],facet_id=r['facet_id'],query_sha256=hashlib.sha256(r['query'].encode()).hexdigest(),matches=[{k:v for k,v in row.items()if k!='record'}for row in out['matches']],eligible_records=out['eligible_records'],full_order_sha256=hashlib.sha256(json.dumps(out['full_eligible_order']).encode()).hexdigest(),started=start,ended=time.time(),actual_backend='QualifiedReviewedFrontier',authority='prospective retrieval only; candidate does not establish a receiver map',automatic_promotions=0))
  if i%100==0:print(i,flush=True)
finally:owner.close()
(P/'literal-binding-search-results-v1.json').write_text(json.dumps(rows,indent=2))
