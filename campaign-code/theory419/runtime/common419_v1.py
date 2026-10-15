from pathlib import Path
from hashlib import sha256
import json,gzip
ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent

def need(c,m):
 if not c:raise ValueError(m)
def path(p):
 p=Path(p);return p if p.is_absolute()else ROOT/p
def read(p):
 p=path(p).resolve();b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=path(p).resolve();b=p.read_bytes()
 try:n=str(p.relative_to(ROOT))
 except ValueError:n=str(p)
 return dict(path=n,bytes=len(b),sha256=sha256(b).hexdigest())
def checked(r):
 b=path(r['path']).read_bytes();need(len(b)==r['bytes'] and sha256(b).hexdigest()==r['sha256'],'dependency pin changed: '+r['path']);return b
def put(p,x):
 p=path(D/p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n');return pin(p)
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 checked(r['manifest']);x=read(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):x=x[int(k)]if type(x)is list else x[k.replace('~1','/').replace('~0','~')]
 return x
