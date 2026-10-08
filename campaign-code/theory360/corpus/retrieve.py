"""Actual current baseline source/adjudication queries, no native constructors."""
from pathlib import Path
import sys,json,gzip,time,hashlib,datetime
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'apoly'))
from theory359_live_search_current_v2 import AtlasObjectBoundSearch
f=json.loads((D/'questions-before-retrieval.json').read_text())
api=AtlasObjectBoundSearch(use_catalogue=False).source
rows=[]
for i,q in enumerate(f['questions']):
    row={'commitment_id':q['commitment_id'],'queries':[]}
    for kind in ['original_query','short_context_query']:
        start=time.monotonic(); status='retrieved'
        try:
            result=api.query(q[kind],limit=3)
            assert result['literature_candidates']['native_checker_calls']==0
            assert result['literature_candidates']['automatic_promotions']==0
        except Exception as e:
            result={'exception_type':type(e).__name__,'message':str(e)};status='guard-rejected'
        path=D/'raw'/f'{i:02d}-{q["commitment_id"]}-{kind}.json.gz'
        raw=json.dumps(result,sort_keys=True,separators=(',',':')).encode()
        path.write_bytes(gzip.compress(raw,mtime=0))
        src=result.get('literature_candidates',{})
        libraries=[]
        for lib in src.get('libraries',[]):
            libraries.append({'library':lib['library'],'mechanisms':[{k:c[k] for k in ['mechanism_id','paper_id','operation','inputs','outputs','guards','cheap_test','anchors','source_pins','source_provenance','authority'] if k in c} for c in lib['mechanisms']['matches']], 'paper_leads':[{k:p[k] for k in ['paper_id','base_id','title','lead_kind','source_reading','reading_refs','guards'] if k in p} for p in lib['paper_leads']['matches']]})
        row['queries'].append(dict(kind=kind,question=q[kind],status=status,elapsed_seconds=round(time.monotonic()-start,3),raw_receipt=dict(path=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size),native_checker_calls=src.get('native_checker_calls',0),automatic_promotions=0,libraries=libraries,binding_ids=[r.get('binding_id',r.get('id')) for r in result.get('current_manual_receiver_bindings',{}).get('matches',[])],retained_exact_question_context_present=bool(result.get('retained_question_context')),error=result if status!='retrieved' else None))
    rows.append(row)
    packet=dict(schema='Theory360ActualCurrentCorpusRetrieval-v1',question_freeze_sha256=hashlib.sha256((D/'questions-before-retrieval.json').read_bytes()).hexdigest(),backend='theory359_live_search_current_v2.AtlasObjectBoundSearch.source.query',completed_question_count=len(rows),query_count=sum(len(r['queries'])for r in rows),automatic_promotions=0,native_checker_calls=0,rows=rows)
    (D/'retrieval-progress.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
    print(i+1,q['commitment_id'],','.join(x['status']for x in row['queries']),flush=True)
(D/'retrieval.json').write_bytes((D/'retrieval-progress.json').read_bytes())
print('done',len(rows),flush=True)
