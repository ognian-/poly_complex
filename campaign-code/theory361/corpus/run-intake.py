"""Theory361 bounded advisory retrieval: complete questions pinned first."""
from pathlib import Path
from hashlib import sha256
import gzip,json,shlex,time,sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def pin(p):
 p=Path(p); b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,x):
 p=OUT/name
 if p.exists():raise ValueError('append-only output already exists: '+str(p))
 p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 scope=json.loads((ROOT/'campaign-code/theory361/execution-scope.json').read_text())
 assert len(scope['questions'])==63
 variants=[]
 for q in scope['questions']:
  # Cid supplies a genuinely separate lexical context, while complete original
  # question/action/facets/source identities remain verbatim in the freeze.
  terms=q['commitment_id'].replace('-',' ').split()+q.get('source_ids',[])[:3]
  context=' '.join(dict.fromkeys(terms))
  assert len(set(shlex.split(q['question'])))<=32
  assert len(set(shlex.split(context)))<=32
  variants.append(dict(commitment_id=q['commitment_id'],original=q['question'],short_context=context,original_unique_shlex_tokens=len(set(shlex.split(q['question']))),short_unique_shlex_tokens=len(set(shlex.split(context)))))
 freeze=write('questions-before-proposals.json',dict(schema='Theory361CorpusFullQuestionFreeze-v1',automatic_promotions=0,scope=pin(ROOT/'campaign-code/theory361/execution-scope.json'),parent_scope=pin(ROOT/'planning/after-theory360/scope-v1.json'),manual=pin(ROOT/'search-manual.md'),configuration=pin(ROOT/'search-current.json'),blind_release=pin(ROOT/'campaign-code/theory361/blind/freeze-manifest.json'),questions=scope['questions'],variants=variants))
 write('question-freeze-manifest.json',dict(automatic_promotions=0,full_records=63,freeze=freeze,script=pin(Path(__file__)),source_reads_before_freeze=0,proposals_before_freeze=0))
 print('Pinned all63fullrecords before retrieval',flush=True)
 import theory360_live_search_current_v2 as backend
 cfg=json.loads((ROOT/'search-current.json').read_text())
 live=backend.AtlasObjectBoundSearch(given=(),use_catalogue=False,config=cfg['data'])
 started=time.time(); summaries=[]
 try:
  with (OUT/'queries-raw.jsonl.gz').open('xb') as raw:
   with gzip.GzipFile(fileobj=raw,mode='wb',mtime=0) as stream:
    for n,v in enumerate(variants):
     for kind in ['original','short_context']:
      t=time.time(); result=live.source.query(v[kind],limit=4)
      row=dict(commitment_id=v['commitment_id'],variant=kind,query=v[kind],elapsed_seconds=time.time()-t,backend=cfg['backend'],question_freeze=freeze,result=result,native_checker_calls=0,inferred_operands=0,automatic_promotions=0)
      stream.write((json.dumps(row,sort_keys=True)+'\n').encode());stream.flush()
      summaries.append({k:val for k,val in row.items() if k!='result'})
     print(n+1,v['commitment_id'],flush=True)
 finally:live.close()
 write('query-run-manifest.json',dict(schema='Theory361CorpusQueryReceipt-v1',automatic_promotions=0,native_checker_calls=0,inferred_operands=0,one_backend_instance=True,backend=cfg['backend'],configuration=pin(ROOT/'search-current.json'),question_freeze=freeze,raw=pin(OUT/'queries-raw.jsonl.gz'),queries=summaries,elapsed_seconds=time.time()-started))
