from pathlib import Path
from hashlib import sha256
import gzip, json, importlib.util, subprocess, sys, time
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
CFG='theory406-search-current-v1.json'
MANUAL='theory406-search-manual-v1.md'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,obj):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n').encode();need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def rawsave(name,b):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def read(name):
 p=Path(name);p=p if p.is_absolute()else D/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def loadmodule(path,name):
 p=Path(path);p=p if p.is_absolute()else R/p;s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
