"""New current-backend original and short question retrieval; compact advisory payload."""
from pathlib import Path
import sys,json,hashlib,datetime,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from theory358_live_search_current import AtlasObjectBoundSearch
f=json.loads((D/'questions-before-retrieval.json').read_text())
api=AtlasObjectBoundSearch(use_catalogue=False).source
rows=[]
def compact(result):
 src=result['literature_candidates'];out={'authority':src['authority'],'automatic_promotions':src['automatic_promotions'],'native_checker_calls':src['native_checker_calls'],'libraries':[],'current_manual_receiver_bindings':result.get('current_manual_receiver_bindings')}
 for lib in src['libraries']:
  cards=[]
  for c in lib['mechanisms']['matches']:
   cards.append({k:c[k] for k in ['mechanism_id','paper_id','operation','inputs','outputs','guards','cheap_test','anchors','source_pins','source_provenance','authority'] if k in c})
  leads=[]
  for p in lib['paper_leads']['matches']:
   leads.append({k:p[k] for k in ['paper_id','base_id','title','lead_kind','source_reading','reading_refs','guards'] if k in p})
  out['libraries'].append(dict(library=lib['library'],mechanisms=cards,paper_leads=leads))
 out['original_slots']=src.get('original_slots')
 return out
for i,q in enumerate(f['questions']):
 row={'commitment_id':q['commitment_id'],'queries':[]}
 for kind in ['original_query','short_context_query']:
  t=time.monotonic()
  try:
   result=api.query(q[kind],limit=3)
   data=compact(result);status='retrieved'
  except Exception as e:
   data={'exception_type':type(e).__name__,'message':str(e)};status='guard-rejected'
  row['queries'].append(dict(kind=kind,question=q[kind],status=status,result=data,elapsed_seconds=round(time.monotonic()-t,3)))
 rows.append(row)
 print(i+1,q['commitment_id'],','.join(x['status']for x in row['queries']),flush=True)
 (D/'retrieval-progress.json').write_text(json.dumps(dict(schema='Theory359NewCurrentCorpusRetrieval-v1',question_freeze_sha256=hashlib.sha256((D/'questions-before-retrieval.json').read_bytes()).hexdigest(),backend='theory358_live_search_current.AtlasObjectBoundSearch.source.query',per_query_limit=3,completed_question_count=len(rows),automatic_promotions=0,rows=rows),indent=2,sort_keys=True)+'\n')
(D/'retrieval.json').write_bytes((D/'retrieval-progress.json').read_bytes())
print('done',len(rows),flush=True)
