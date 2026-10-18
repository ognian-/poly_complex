from pathlib import Path
import json,gzip,hashlib,os,functools
D=Path(__file__).resolve().parent
R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=os.path.relpath(p,R),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
@functools.lru_cache(maxsize=128)
def read(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def resolve(ref):
 d=read(ref['manifest']['path'])
 for z in ref['json_pointer'].strip('/').split('/'):
  if not z:continue
  z=z.replace('~1','/').replace('~0','~');d=d[int(z)] if isinstance(d,list) else d[z]
 return d
ndefault=lambda x:int(x)
def write(n,o):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True)
 b=(json.dumps(o,ensure_ascii=False,indent=None if p.suffix=='.gz' else 2,default=ndefault)+'\n').encode()
 p.write_bytes(gzip.compress(b,mtime=0) if p.suffix=='.gz' else b)
