import json,gzip
from pathlib import Path
from hashlib import sha256
from theory360_live_search_current_v2 import AtlasObjectBoundSearch
R=Path(__file__).resolve().parents[2];O=R/'campaign-code/theory361/compact-leads-search';O.mkdir(exist_ok=True)
def pin(p):return dict(path=str(p.relative_to(R)),sha256=sha256(p.read_bytes()).hexdigest())
def write(p,d):assert not p.exists();p.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
qs=[dict(id='cm-elliptic-cube',query='Fermat cubic threefold elliptic product rational domination correspondence degree resolution',prospective=pin(R/'campaign-code/theory361/period-frontier/cm-product-map-prospective-v1.json')),dict(id='elliptic-cone',query='Fermat cubic threefold cone elliptic curve ruled surface cylinder correspondence integral intermediate Jacobian',prospective=pin(R/'campaign-code/theory361/elliptic-cone-prospective-v1.json'))]
write(O/'freeze.json',dict(schema='Theory361CompactProducerSearchFreeze-v1',questions=qs,configuration=pin(R/'search-current.json'),automatic_promotions=0))
c=json.loads((R/'search-current.json').read_text());api=AtlasObjectBoundSearch(use_catalogue=False,config=c['data']);rows=[]
try:
 for q in qs:
  d=api.source.query(q['query'],limit=5);assert d['literature_candidates']['native_checker_calls']==0;p=O/(q['id']+'.json.gz');assert not p.exists();p.write_bytes(gzip.compress(json.dumps(d,sort_keys=True).encode(),mtime=0));rows.append(dict(id=q['id'],query=q['query'],raw=pin(p),native_checker_calls=0));print(q['id'],flush=True)
finally:api.close()
write(O/'retrieval.json',dict(schema='Theory361CompactProducerRetrieval-v1',backend=c['backend'],rows=rows,automatic_promotions=0))
