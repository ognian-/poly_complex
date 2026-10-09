import json,gzip
from pathlib import Path
from hashlib import sha256
from theory360_live_search_current_v2 import AtlasObjectBoundSearch
R=Path(__file__).resolve().parents[2];O=R/'campaign-code/theory361/cone-cylinder-search';O.mkdir(exist_ok=True)
def pin(p):return dict(path=str(p.relative_to(R)),sha256=sha256(p.read_bytes()).hexdigest())
def write(p,d):assert not p.exists();p.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
query='elliptic cone cylinder Gysin self intersection blowup cubic threefold integral pairing mod3';c=json.loads((R/'search-current.json').read_text());write(O/'freeze.json',dict(schema='Theory361ConeCylinderSearchFreeze-v1',question=pin(R/'campaign-code/theory361/cone-cylinder-prospective-v1.json'),query=query,configuration=pin(R/'search-current.json'),automatic_promotions=0));api=AtlasObjectBoundSearch(use_catalogue=False,config=c['data'])
try:d=api.source.query(query,limit=5);assert d['literature_candidates']['native_checker_calls']==0
finally:api.close()
p=O/'retrieval.json.gz';assert not p.exists();p.write_bytes(gzip.compress(json.dumps(d,sort_keys=True).encode(),mtime=0));write(O/'receipt.json',dict(schema='Theory361ConeCylinderRetrieval-v1',query=query,raw=pin(p),native_checker_calls=0,automatic_promotions=0));print('Actual prospective cone-cylinder source query recorded')
