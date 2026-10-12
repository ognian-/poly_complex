"""Local append-only continuity evidence helpers; no atlas/ledger writes."""
from pathlib import Path
import datetime,gzip,hashlib,json,functools
P=Path(__file__).resolve().parent
ROOT=P.parents[2]
def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def digest(x): return hashlib.sha256(canonical(x)).hexdigest()
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(p):
    b=(ROOT/p).read_bytes()
    return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
@functools.lru_cache(maxsize=None)
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p
    b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ptr(p,s): return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
def save(name,x):
    p=P/name;b=canonical(x)+b'\n'
    if name.endswith('.gz'):b=gzip.compress(b,mtime=0)
    if p.exists():assert p.read_bytes()==b,('append-only conflict',name)
    else:p.write_bytes(b)
    return pin(p)
