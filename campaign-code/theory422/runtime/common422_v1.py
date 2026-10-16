from pathlib import Path
from hashlib import sha256
import json,gzip,importlib.util
ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
def path(p):
 p=Path(p);return p if p.is_absolute() else ROOT/p
def read(p):
 p=path(p);b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 p=path(p).resolve();b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(r):
 b=path(r['path']).read_bytes()
 if len(b)!=r['bytes'] or sha256(b).hexdigest()!=r['sha256']:raise ValueError('changed dependency '+r['path'])
 return b
def put(p,x):
 p=path(D/p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n');return pin(p)
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 checked(r['manifest']);x=read(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):x=x[int(k)] if type(x)is list else x[k.replace('~1','/').replace('~0','~')]
 return x
def module(p,name):
 s=importlib.util.spec_from_file_location(name,path(p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
