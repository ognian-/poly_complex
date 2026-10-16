"""Optional written-record reranker. Explicit pinned configuration; full guards.

This is a candidate research helper, not the public default and not a native
constructor. Field overlap is not mathematical or semantic relevance.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,re,sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
FIELDS=('title','actual_receiver','statement','construction')
def query(configuration,question,limit):
 if type(question)is not str or not question.strip()or len(question)>4096:raise ValueError('nonempty query at most4096 characters required')
 if type(limit)is not int or not 1<=limit<=16:raise ValueError('integer limit1..16 required')
 owner=QualifiedReviewedFrontier(configuration)
 try:
  terms=set(re.findall('[a-z0-9]+',question.casefold()));matches=[]
  for raw in owner._records:
   row=owner.current_view(raw);exact=question in [row['id'],*row['parents']]
   words=set(re.findall('[a-z0-9]+',' '.join(str(row.get(k,''))for k in FIELDS).casefold()));overlap=sorted(terms&words)
   if not exact and not overlap:continue
   frozen=canonical(row);guard=canonical(row['guards'])
   shown=json.loads(frozen)
   if canonical(shown)!=frozen or canonical(shown['guards'])!=guard:raise ValueError('display changed qualified record or guard')
   matches.append(dict(id=row['id'],score=1000*exact+len(overlap),exact_address=exact,shared_terms=overlap,record=shown,qualified_record_sha256=sha256(frozen).hexdigest(),guards_sha256=sha256(guard).hexdigest()))
  matches.sort(key=lambda x:(-x['score'],x['id']));owner.verify()
  return dict(schema='Theory422OptionalCoreFieldQuery-v1',query=question,ranking_fields=FIELDS,ranking='exact address then core literal overlap, deterministic id ties',library_records=len(owner._records),eligible_records=len(matches),matches=matches[:limit],guards_preserved=True,native_execution=False,Source_instances=0,native_checker_calls=0,automatic_promotions=0,atlas_mutations=0,limitation='Informed optional ranking candidate. Repeated statements and historical id ties remain; no general semantic relevance improvement or missing constructor is implied.')
 finally:owner.close()
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--config',required=True);p.add_argument('question');p.add_argument('--limit',type=int,default=5);a=p.parse_args()
 try:
  cfg=Path(a.config).resolve();before=cfg.read_bytes();o=query(json.loads(before),a.question,a.limit)
  if cfg.read_bytes()!=before:raise ValueError('configuration changed during query')
  o['configuration']=dict(path=str(cfg),bytes=len(before),sha256=sha256(before).hexdigest());print(json.dumps(o,ensure_ascii=False,sort_keys=True,indent=2))
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
