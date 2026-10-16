"""Informed field-ranking diagnostic on actual qualified421 records, read only."""
from common422_v1 import *
import sys,re,copy,time
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
start=time.time();config=read('theory421-search-current-v1.json')
owner=QualifiedReviewedFrontier(config)
rows=[owner.current_view(x) for x in owner._records]
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
core_fields=('title','actual_receiver','statement','construction')
def toks(x):return set(re.findall('[a-z0-9]+',x.casefold()))
def rank(q,focused):
 terms=toks(q);out=[]
 for r in rows:
  exact=q in [r['id'],*r['parents']]
  core=' '.join(str(r.get(k,''))for k in core_fields)
  overlap=terms&toks(core if focused else canonical(r).decode())
  if not exact and not overlap:continue
  out.append(dict(id=r['id'],score=1000*exact+len(overlap),overlap=sorted(overlap),core_overlap=sorted(terms&toks(core)),exact_address=exact,record_sha256=sha256(canonical(r)).hexdigest(),guards_sha256=sha256(canonical(r['guards'])).hexdigest(),record=r))
 return sorted(out,key=lambda x:(-x['score'],x['id']))
results=[]
for q in read(D/'prospective-protocol-v1.json')['queries']:
 original=owner.query(q,5);a=rank(q,False);b=rank(q,True)
 assert [x['id']for x in a]==original['full_eligible_order']
 rr=dict(query=q,actual_backend_equal=True)
 for name,rs in [('current-full-row',a),('core-fields',b)]:
  rr[name]=dict(eligible=len(rs),matches=rs[:5],core_overlap_total=sum(len(x['core_overlap'])for x in rs[:5]),zero_core_overlap_count=sum(not x['core_overlap']for x in rs[:5]))
 results.append(rr)
exact_id='t421-root-marking-89';assert rank(exact_id,True)[0]['id']==exact_id
owner.verify();owner.close()
out=dict(schema='Theory422SearchFieldDiagnostic-v1',prospective=pin(D/'prospective-protocol-v1.json'),configuration=pin('theory421-search-current-v1.json'),implementation=pin('apoly/reviewed_frontier_qualified.py'),records=len(rows),core_fields=core_fields,queries=results,exact_address_control=True,full_qualified_record_and_guards_preserved=True,Source_instances=0,native_checker_calls=0,automatic_promotions=0,atlas_mutations=0,seconds=time.time()-start,authority='Informed diagnostic candidate ranking; no public backend change and no relevance or learned-generalization theorem')
put('search-experiment-v2.json',out)
print(json.dumps({q['query']:{n:dict(ids=[x['id']for x in q[n]['matches']],core_overlap=q[n]['core_overlap_total'])for n in ['current-full-row','core-fields']}for q in results},indent=2))
