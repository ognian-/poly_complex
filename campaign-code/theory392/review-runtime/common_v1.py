from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
T=D/'trajectory'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def h(x):return sha256(canonical(x)).hexdigest()
def freeze(p,x):
 p=Path(p);p=p if p.is_absolute()else D/p;b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode();p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==b,('frozen collision',str(p))
 else:p.write_bytes(b)
 return pin(p)
def zipped(p,x):
 p=Path(p);p=p if p.is_absolute()else D/p;b=gzip.compress(canonical(x),mtime=0)
 if p.exists():assert p.read_bytes()==b,('frozen collision',str(p))
 else:p.write_bytes(b)
 return pin(p)
def verify(p):assert pin(p['path'])==p,('changed dependency',p['path'])
