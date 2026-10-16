from pathlib import Path
from hashlib import sha256
import json,gzip,datetime
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory424/runtime';T=D.parent/'trajectory'
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def put(p,x):
 p=Path(p);p=p if p.is_absolute() else D/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
def ref(p,s):return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
def checked(p):
 assert pin(p['path'])==p,p['path']
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
