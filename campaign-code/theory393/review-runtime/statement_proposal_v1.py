"""Opt-in read-only statement proposal experiment over a pinned qualified corpus.

This does not change default retrieval, infer inputs, execute linked services,
promote a mathematical record, or remove any current receiver guard.
"""
import argparse,json,math,re,collections,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
STOP=set('a an and are as at be between by can defining determine does defining for from how i in into is it its of on or that the their this to two what when which while with without be retained actual exact original rational'.split())
def tokens(s):return set(re.findall(r'[a-z0-9]+',s.casefold()))-STOP
def features(row):return ' '.join(str(row.get(k,''))for k in ['statement','actual_receiver','receiver','source_interface','target_interface','name'])
def propose(owner,question,limit=4):
 owner.verify()
 if type(question)is not str or not question.strip() or len(question)>4096:raise ValueError('Nonempty question of at most4096 characters required')
 if type(limit)is not int or not 1<=limit<=16:raise ValueError('Literal display limit1..16 required')
 rows=[owner.current_view(r)for r in owner._records];terms=tokens(question);df=collections.Counter(t for row in rows for t in tokens(features(row)));N=len(rows)
 def score(row):return sum(math.log((N+1)/(df[t]+1))+1 for t in terms&tokens(features(row)))
 ranked=sorted(rows,key=lambda row:(-score(row),row['id']));owner.verify()
 return dict(schema='Theory393StatementProposal-v1',question=question,matches=[dict(id=row['id'],score=score(row),record=row)for row in ranked[:limit]],all_current_qualifications_retained=True,proposal_only=True,default_backend_changed=False,executable_binding_inferred=False,native_checker_calls=0,native_execution=False,automatic_promotions=0,atlas_mutated=False,scope='Frozen, untrained literal statement overlap with inverse document frequency. Full current records, guards and explicit callable links retained. Score is not a receiver proof or admission.')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('question');p.add_argument('--config',default=str(D/'search-current-frozen-v1.json'));p.add_argument('--limit',type=int,default=4);a=p.parse_args();owner=None
 try:
  owner=QualifiedReviewedFrontier(json.loads(Path(a.config).read_text()));result=propose(owner,a.question,a.limit);print(json.dumps(result,sort_keys=True));return 0
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)),file=sys.stderr);return 2
 finally:
  if owner is not None:owner.close()
if __name__=='__main__':raise SystemExit(main())
