"""Small disjoint mechanism-targeted frame, frozen before individual review."""
import gzip,json,sqlite3
from theory257_adjudication import ROOT,SourceReader,install,json_data,file_sha

def build():
    prior='adjudication/theory261/operational-records-v1.jsonl.gz'
    excluded={r['id'] for r in map(json.loads,gzip.open(ROOT/prior,'rt'))}
    db=ROOT.parent/'wiring-assist/batch-006-search.sqlite'
    con=sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True)
    themes={'filtered':('filteredspc','hensel','hpl','kernel stable'),
            'comparison':('representability','coend','kan extension','comparison square'),
            'hodge':('atiyah','semistable','higher chow','higher-chow'),
            'completion':('roos','derived limit','condensed','completion')}
    candidates={k:[] for k in themes}
    for rid,col,text,src in con.execute('select doc_id,collection,text,source_json from docs order by doc_id'):
        if rid in excluded or col not in ('grammar','residual_signatures','higher_cells'):continue
        for theme,words in themes.items():
            if any(w in text.lower() for w in words):
                candidates[theme].append((rid,col,src))
    con.close();seen=set();selected=[];reader=SourceReader()
    for theme,rows in candidates.items():
        # Six distinct mechanism-bearing occurrences per theme. No random
        # inference or global coverage/recall claim is made from this frame.
        for rid,col,src in rows:
            if rid in seen:continue
            row={'record_id':rid,'collection':col,'source_address':json.loads(src)}
            payload,locator=reader.hydrate(row)
            selected.append({**row,'theme':theme,'payload':payload,'source_locator':locator})
            seen.add(rid)
            if sum(r['theme']==theme for r in selected)==6:break
    assert len(selected)==24 and not seen&excluded
    output={'schema':'Theory262TargetedFrame-v1','prior_count':len(excluded),'selected_count':24,
      'disjoint':True,'selection':'first six eligible source IDs per theme, lexical candidate selection only',
      'eligible_counts':{k:len(v) for k,v in candidates.items()},'records':selected,
      'source_pins':reader.pins,'prior_registry':{'path':prior,'sha256':file_sha(ROOT/prior)},
      'review_status':'not adjudicated at freeze','automatic_promotions':0}
    install('adjudication/theory262/targeted-frame.json',json_data(output))
    for r in selected:print(r['theme'],r['record_id'],json.dumps(r['payload'])[:2300])

if __name__=='__main__':build()
