from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy,gzip,json,subprocess,sys,time
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,z):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(z,indent=2,sort_keys=True,allow_nan=False)+'\n').encode();need(len(b)<100000000,'File budget');need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def rawsave(name,b):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists()or p.read_bytes()==b,'Immutable '+str(p));p.write_bytes(b);return pin(p)
def read(name):return json.loads((D/name).read_bytes())
def runcli(command,timeout=120):
 t=time.monotonic();p=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=timeout)
 return dict(command=command,exit_code=p.returncode,stdout=json.loads(p.stdout)if p.stdout else None,stderr=p.stderr,seconds=time.monotonic()-t)
CFG='theory401-search-current-v1.json';MANUAL='theory401-search-manual-v1.md'
