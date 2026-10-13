from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent

def read(p):
    return json.loads((R/p).read_bytes())

def pin(p):
    p=Path(p)
    p=p if p.is_absolute() else R/p
    data=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(data),sha256=sha256(data).hexdigest())

def save(p,value):
    p=D/p
    p.parent.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
    if p.exists():
        assert p.read_bytes()==data,('immutable output differs',str(p))
    else:
        p.write_bytes(data)
    return pin(p)

def digest(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
