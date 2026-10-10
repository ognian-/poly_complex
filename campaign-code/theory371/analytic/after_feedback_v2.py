"""Fresh post-proof queries; unchanged current library is125, no promotion."""
import gzip,hashlib,json,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory371/analytic';sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
questions=[
 ('diagonal-reset','t370-analytic-normal-fullG-rank7-cp-pair diagonal Schur fixed algebra conditional entropy reset'),
 ('unitary-extension','Toeplitz Gram unitary extension retained choice finite Fourier high degree moment completion'),
 ('physical-Mellin','t370-original-clock-uniform-atomic-tail-inverse-Mellin-producer positive shape floor Gamma normalization schedule'),
 ('normal-state-domain','t370-analytic-normal-original81-rank7-and-composed-fullG-pair smooth Sobolev core reference expectation'),
 ('path-preserving-observer','bounded path degree polynomial group operator compression orbit norm retained history'),
 ('dominated-state-question','Araki relative entropy density dominated reference pinching index ancillary log bound')]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
pool={};pins=[]
for lib in ['september-2026','october-2026-high-value']:
 rows=[]
 for p in sorted((R/'literature'/lib/'mechanisms').glob('*.jsonl')):
  pins.append(pin(p))
  for n,line in enumerate(p.read_text().splitlines(),1):
   if line.strip():
    d=json.loads(line);words=set(re.findall('[a-z0-9]{3,}',json.dumps(d,ensure_ascii=False).casefold()));rows.append((str(p.relative_to(R)),n,d,words))
 pool[lib]=rows
owner=ReviewedFrontier(json.loads((R/'search-current.json').read_text()));out=[]
try:
 for address,q in questions:
  terms=set(re.findall('[a-z0-9]{3,}',q.casefold()));source=[]
  for lib,rows in pool.items():
   h=[(len(terms&w),p,n,d) for p,n,d,w in rows if terms&w];h.sort(key=lambda x:(-x[0],x[1],x[2]))
   source.append(dict(library=lib,eligible_order=[dict(score=s,path=p,line=n,id=d.get('mechanism_id')) for s,p,n,d in h],
                      proposals=[dict(score=s,path=p,line=n,full_record=d) for s,p,n,d in h[:3]],
                      mechanism_authority='source-scoped advisory',automatic_promotions=0))
  out.append(dict(address=address,question=q,reviewed_query=owner.query(q,limit=4),corpus_queries=source,
                  proposal_interpretation='New proof/probe feedback changes guards and asks for missing actual receivers; literal overlap alone has no authority.',automatic_promotions=0))
 owner.verify()
finally:owner.close()
obj=dict(schema='Theory371AnalyticAfterProofProposalFeedbackFreeze-v2',questions=out,current_library_records=125,
   source_corpus_counts={k:len(v) for k,v in pool.items()},current_configuration=pin(R/'search-current.json'),
   proof=pin(O/'proofs-v1.md'),exact_checks=pin(O/'exact-checks-v1.json'),mechanism_file_pins=pins,
   Source_instances=0,native_checker_calls=0,automatic_promotions=0,first_origin_claim=False)
with gzip.open(O/'after-feedback-queries-v2.json.gz','wt') as f:json.dump(obj,f,ensure_ascii=False,sort_keys=True,indent=2)
print(json.dumps(dict(status='PASS',queries=6,source_queries=12,sha256=hashlib.sha256((O/'after-feedback-queries-v2.json.gz').read_bytes()).hexdigest())))
