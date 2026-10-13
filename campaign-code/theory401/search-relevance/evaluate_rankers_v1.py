from pathlib import Path
from hashlib import sha256
import json,gzip,copy
from current_field_ranker_v1 import ranking,canonical
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=R/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;raw=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw);return pin(p)
f=json.loads((D/'ranking-method-freeze-v1.json').read_bytes());assert pin(D/'current_field_ranker_v1.py')==f['implementation']
freeze=json.loads((R/'campaign-code/theory401/root/search-relevance-question-freeze-v1.json').read_bytes());capture=json.loads((D/'baseline-capture-v1.json').read_bytes());assert pin(capture['qualified_rows']['path'])==capture['qualified_rows'];rows=json.loads(gzip.decompress((R/capture['qualified_rows']['path']).read_bytes()))['records'];by={r['id']:r for r in rows}
family=['condensed','conditional-metric','memory','picard-arithmetic','boundary-analytic','hodge-geometry','work2','fold','gamma','integral-arithmetic'];results=[];outputs=[]
for i,q in enumerate(freeze['proposed_evaluation'],1):
 old=json.loads((D/f'baseline/query-{i:02}-v1.json').read_bytes());scores={}
 for mode in ('full-overlap','current-weighted','bm25'):
  out=ranking(rows,q['query'],mode,4)
  if mode=='full-overlap':assert out['full_eligible_order']==old['full_eligible_order']
  for match in out['matches']:assert canonical(match['record'])==canonical(by[match['id']])
  rank=out['full_eligible_order'].index(q['known_relevant_current_record'])+1 if q['known_relevant_current_record']in out['full_eligible_order']else None
  scores[mode]=dict(known_relevant_rank=rank,reciprocal_rank=1/rank if rank else 0,hit_at_4=bool(rank and rank<=4),hit_at_16=bool(rank and rank<=16),top_ids=[x['id']for x in out['matches']])
  outputs.append(save(f'evaluation/query-{i:02}-{mode}-v1.json',out))
 results.append(dict(index=i,query=q['query'],split=q['split'],lineage_family=family[i-1],known_relevant=q['known_relevant_current_record'],methods=scores))
 print(i,q['split'],{m:s['known_relevant_rank']for m,s in scores.items()},flush=True)
summary={}
for split in ('calibration','holdout','all'):
 selected=[x for x in results if split=='all'or x['split']==split];summary[split]={m:dict(known_relevant_hit_at_4=sum(x['methods'][m]['hit_at_4']for x in selected),known_relevant_hit_at_16=sum(x['methods'][m]['hit_at_16']for x in selected),mean_reciprocal_rank=sum(x['methods'][m]['reciprocal_rank']for x in selected)/len(selected),questions=len(selected))for m in ('full-overlap','current-weighted','bm25')}
controls=[]
for label,query,limit,mut in [('empty','',4,None),('bool-limit','Gamma',True,None),('long-query','x'*4097,4,None),('guardless','Gamma',4,'guards'),('authority','Gamma',4,'automatic_promotions'),('native','Gamma',4,'native_ports')]:
 fixture=copy.deepcopy(rows[:1])
 if mut is not None:fixture[0][mut]=[]if mut=='guards'else 1
 try:ranking(fixture,query,'bm25',limit)
 except ValueError as e:controls.append(dict(case=label,rejected=str(e)))
 else:raise AssertionError(label)
addresses=[]
for mode in ('full-overlap','current-weighted','bm25'):
 for query in [rows[-1]['id'],rows[-1]['parents'][0]]:
  out=ranking(rows,query,mode,16);order=out['full_eligible_order'];expected={r['id']for r in rows if query in [r['id'],*r['parents']]};assert set(order[:len(expected)])==expected;addresses.append(dict(mode=mode,query=query,exact_addresses=len(expected),all_exact_precede_nonexact=True))
receipt=save('evaluation-v1.json',dict(schema='Theory401SearchRelevanceEvaluation-v1',status='PASS',method_freeze=pin(D/'ranking-method-freeze-v1.json'),question_freeze=pin(R/'campaign-code/theory401/root/search-relevance-question-freeze-v1.json'),baseline=pin(D/'baseline-capture-v1.json'),summary=summary,questions=results,outputs=outputs,controls=controls,address_precedence_controls=addresses,all_returned_qualified_records_unchanged=True,original_ranking_reconstructed_exactly=True,no_tuning_after_freeze=True,training_performed=False,learned_model_used=False,automatic_promotions=0,native_checker_calls=0,atlas_mutations=0,scope='Known relevant rank on 10 frozen questions, five held-out and ten semantic families; not exhaustive relevance labels or benchmark solution evidence.'))
print(json.dumps(summary,indent=2));print(receipt)
