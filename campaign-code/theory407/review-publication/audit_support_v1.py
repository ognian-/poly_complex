"""Independent read-only evidence helpers; all writes stay in this advisory lane."""
from pathlib import Path
from hashlib import sha256
import gzip,json
ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory407/';H=D+'root/';OUT=D+'review-publication/'
cache={};checked={}
def pin(path):
 p=Path(path);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(path),bytes=len(b),sha256=sha256(b).hexdigest())
def check(ref):
 key=(ref['path'],ref['sha256'],ref['bytes'])
 if key not in checked:
  assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
  checked[key]=True
def read(path):
 if isinstance(path,dict):check(path);path=path['path']
 if path not in cache:
  b=(ROOT/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
def refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():yield x
  for v in x.values():yield from refs(v)
 elif isinstance(x,list):
  for v in x:yield from refs(v)
def resolve(ref):
 x=read(ref['manifest'])
 for k in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else []:
  x=x[int(k)] if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def freeze(name,value):
 b=(json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode();p=ROOT/OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
 assert not p.exists()or p.read_bytes()==b,'Frozen '+str(p)
 p.write_bytes(b)
