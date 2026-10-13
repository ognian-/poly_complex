"""Pinned, append-only advisory continuity artifacts; no authority mutation."""
from pathlib import Path
import json,gzip,hashlib,datetime
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def canonical(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):
  actual=pin(p['path']);assert all(actual[k]==p[k] for k in ('bytes','sha256')),p['path'];p=p['path']
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
_pointer_pins={}
def ptr(p,s):
 key=str(p)
 if key not in _pointer_pins:_pointer_pins[key]=pin(p)
 return dict(manifest=_pointer_pins[key],json_pointer=s,full_record_preserved=True)
def save(name,x):
 p=OUT/name;assert p.resolve().is_relative_to(OUT);b=canonical(x)
 if p.suffix=='.gz':b=gzip.compress(b,mtime=0)
 assert len(b)<100000000,'individual decimal 100MB cap: '+name
 assert not p.exists() or p.read_bytes()==b,'append-only output differs: '+name
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);return pin(p)
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
