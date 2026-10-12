from pathlib import Path
import json,sys,time,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
old=json.load(open(ROOT/'campaign-code/theory385/analytic/actual-guard-probe-groups-v1.json'));facets=json.load(open(ROOT/'campaign-code/theory385/analytic/actual-facet-probes-v1.json'));questions=[]
for i,g in enumerate(old):
 f=[x['facet_id']for x in facets if x['family_index']==i]
 query=' '.join(f[:2])+' '+g['exact_remaining_operand']+' Which exact receiver producer or guard is supplied by the currently reviewed atlas?'
 questions.append(dict(group=i,question=query[:4096],all_facet_ids=f,old_group=g['probe_id'],remaining_operand=g['exact_remaining_operand'],chronology='Fresh question after new primary producers, before binding-local application/adjudication',automatic_promotions=0))
raw=(ROOT/'search-current.json').read_bytes();(P/'binding-search-configuration-v1.json').write_bytes(raw);(P/'binding-questions-frozen-v1.json').write_text(json.dumps(dict(frozen_time=time.time(),configuration_sha256=hashlib.sha256(raw).hexdigest(),questions=questions,automatic_promotions=0),indent=2)+'\n')
owner=ReviewedFrontier(json.loads(raw));out=[]
try:
 for q in questions:
  t=time.time();r=owner.query(q['question'],3);out.append(dict(group=q['group'],question=q['question'],start=t,end=time.time(),library_records=r['library_records'],eligible_records=r['eligible_records'],matches=[{k:v for k,v in m.items() if k!='record'} for m in r['matches']],full_eligible_order_sha256=hashlib.sha256(json.dumps(r['full_eligible_order']).encode()).hexdigest(),native_checker_calls=0,receiver_scope_binding=False,automatic_promotions=0));print(q['group'],round(time.time()-t,3),flush=True)
finally:owner.close()
(P/'binding-search-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
