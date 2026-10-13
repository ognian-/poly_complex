"""Additive read-only current-field ranking over fully qualified admitted rows.

No constructor/checker/learned policy is invoked. The public backend is unchanged.
"""
from pathlib import Path
from collections import Counter
import argparse,json,math,re,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
FIELDS={'id':4.0,'title':4.0,'statement':3.0,'actual_receiver':3.0,'remaining_operand':1.0,'next_exact_test':1.0,'guards':0.5,'parents':0.5}
def tokens(s,expanded=True):
 if not isinstance(s,str):s=json.dumps(s,ensure_ascii=False,sort_keys=True)
 if expanded:
  s=re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])',' ',s)
  s=re.sub(r'(?<=[a-zA-Z])(?=[0-9])|(?<=[0-9])(?=[a-zA-Z])',' ',s)
 return re.findall(r'[a-z0-9]+',s.casefold())
def ranking(rows,question,mode='bm25',limit=4):
 if type(question)is not str or not question.strip()or len(question)>4096:raise ValueError('Question must have 1..4096 characters')
 if type(limit)is not int or not 1<=limit<=16:raise ValueError('Limit must be integer 1..16')
 if mode not in ('full-overlap','current-weighted','bm25'):raise ValueError('Unknown deterministic ranker')
 if len({r['id']for r in rows})!=len(rows):raise ValueError('Duplicate qualified address')
 for r in rows:
  if type(r.get('automatic_promotions'))is not int or r['automatic_promotions']!=0 or r.get('native_ports')!=0 or r.get('semantic_executable')is not False or r.get('full_parent_closed')is not False or type(r.get('guards'))is not list or not r['guards']:raise ValueError('Qualified written authority or guards missing')
 terms=set(tokens(question,expanded=mode!='full-overlap')); docs=None
 if mode=='bm25':
  docs=[Counter(tokens(' '.join(json.dumps(r.get(f,''),ensure_ascii=False,sort_keys=True)for f in FIELDS)))for r in rows];df=Counter(t for doc in docs for t in doc);avg=sum(sum(d.values())for d in docs)/len(docs)if docs else 1
 result=[]
 for i,r in enumerate(rows):
  exact=question in [r['id'],*r['parents']]
  if mode=='full-overlap':
   overlap=terms&set(tokens(canonical(r).decode(),False));score=len(overlap)
  elif mode=='current-weighted':
   ts={f:set(tokens(r.get(f,'')))for f in FIELDS};overlap=set.union(set(),*(terms&v for v in ts.values()));score=sum(FIELDS[f]*len(terms&t)for f,t in ts.items())
  else:
   doc=docs[i];overlap=terms&doc.keys();length=sum(doc.values());score=sum(math.log(1+(len(rows)-df[t]+0.5)/(df[t]+0.5))*doc[t]*2.2/(doc[t]+1.2*(0.25+0.75*length/avg))for t in sorted(overlap))
  if exact or overlap:result.append(dict(id=r['id'],exact_address=exact,score=score,shared_terms=sorted(overlap),record=json.loads(canonical(r))))
 result.sort(key=lambda x:(not x['exact_address'],-x['score'],x['id']))
 return dict(schema='Theory401AdditiveQualifiedRanking-v1',query=question,mode=mode,library_records=len(rows),eligible_records=len(result),matches=result[:limit],full_eligible_order=[x['id']for x in result],ranking_fields=FIELDS if mode!='full-overlap'else'complete canonical current-qualified row',exact_record_or_parent_precedes_text=True,returned_guards_unchanged=True,automatic_promotions=0,native_checker_calls=0,native_input_inferred=False,receiver_scope_binding=False,atlas_mutations=0,authority='Deterministic retrieval only; ranking is not proof, checked construction or missing-producer discharge.',empty_result_bound='Frozen qualified library, literal query/tokenizer, selected deterministic score and display cap only.')
def main():
 p=argparse.ArgumentParser();p.add_argument('--config',required=True);p.add_argument('--question',required=True);p.add_argument('--mode',choices=['full-overlap','current-weighted','bm25'],default='bm25');p.add_argument('--limit',type=int,default=4);a=p.parse_args();owner=None
 try:
  owner=QualifiedReviewedFrontier(json.loads(Path(a.config).read_bytes()));rows=[owner.current_view(r)for r in owner._records];result=ranking(rows,a.question,a.mode,a.limit);owner.verify();print(json.dumps(result,indent=2,sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)),file=sys.stderr);return 2
 finally:
  if owner is not None:owner.close()
if __name__=='__main__':raise SystemExit(main())
