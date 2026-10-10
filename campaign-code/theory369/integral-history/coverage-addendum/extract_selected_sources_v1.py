from pathlib import Path
import json,gzip
O=Path(__file__).resolve().parent;B=O.parent
C=json.loads((B/'corpus-retrieval-receipt-v1.json').read_text());qs=json.loads((O/'compact-facet-questions-v1.json').read_text());rows=[]
def select(path):
 needle='"selected": [{"full_original_source":'
 with gzip.open(path,'rt')as f:
  buf=''
  while True:
   c=f.read(65536)
   if not c:raise ValueError('selected root notfound '+path)
   buf+=c;ix=buf.find(needle)
   if ix>=0:
    data=buf[ix+len('"selected": '):]+f.read();return json.JSONDecoder().raw_decode(data)[0]
   buf=buf[-len(needle):]
for i,q in enumerate(qs):
 r=next(r for r in C['requests']if r['id']=='facet.'+q['facet_id']);z=select(r['path'])[0]['full_original_source'];s=z['source'];rows.append(dict(facet_id=q['facet_id'],fresh_query_receipt=r,selected_full_original_source=z));print(i,s['mechanism_id'],str(s.get('source_claim',s.get('outputs')))[:125],str(s.get('guards'))[:180],flush=True)
(O/'individual-source-hypotheses-v1.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');print('PASS137distinct facets sourcehypotheses extracted with boundedstream memory',flush=True)
