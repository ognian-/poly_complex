"""Strict, invocation-local readers and owned staging; no atlas authority."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import copy,gzip,json,os,re
ROOT=Path(__file__).resolve().parents[3]
OWN='campaign-code/theory431/publication-engineering/'
D='campaign-code/theory431/'
CAP=100_000_000

def need(ok,why):
 if not ok: raise ValueError(why)
def canonical(value):
 return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def parse(raw):
 def pairs(rows):
  d={}
  for k,v in rows: need(k not in d,'Duplicate JSON field: '+k);d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:need(False,'Nonfinite JSON'))
def location(path):
 p=Path(path)
 if p.is_absolute():
  need(p.is_relative_to(ROOT),'External inputs require a repository witness: '+path);p=p.relative_to(ROOT)
 need(str(p)==str(path) or Path(path).is_absolute(),'Noncanonical path')
 need('..' not in p.parts,'Escaping path');target=ROOT/p
 need(target.resolve()==target and not target.is_symlink(),'Symlink path: '+str(path))
 return target,str(p)
def pin(path):
 target,p=location(path);raw=target.read_bytes();need(len(raw)<CAP,'Physical file reaches100MB')
 return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def ref(p,pointer=''):
 return dict(manifest=p if type(p)is dict else pin(p),json_pointer=pointer,full_record_preserved=True)
def pair(row):return row['commitment_id'],row['facet_id']
def norm_pin(p):
 need(type(p)is dict and {'path','bytes','sha256'}<=set(p),'Pin required')
 need(type(p['bytes'])is int and 0<=p['bytes']<CAP and type(p['sha256'])is str and re.fullmatch('[0-9a-f]{64}',p['sha256'])is not None,'Invalid physical pin')
 target,path=location(p['path']);return dict(path=path,bytes=p['bytes'],sha256=p['sha256'])
class Store:
 def __init__(self):self.pins={};self.cache={};self.stats={}
 def observe(self,p):
  p=norm_pin(p);path=p['path'];target=ROOT/path
  state=(target.stat().st_ino,target.stat().st_size,target.stat().st_mtime_ns,target.stat().st_ctime_ns)
  need(path not in self.pins or self.pins[path]==p,'Conflicting pin: '+path)
  need(path not in self.stats or self.stats[path]==state,'Changed input: '+path)
  if path not in self.pins:
   raw=target.read_bytes();need(len(raw)==p['bytes']and sha256(raw).hexdigest()==p['sha256'],'Changed exact input: '+path)
   self.pins[path]=p;self.stats[path]=state
  return p
 def checked(self,p):
  p=self.observe(p);path=p['path']
  if path not in self.cache:
   raw=(ROOT/path).read_bytes();need(len(raw)==p['bytes']and sha256(raw).hexdigest()==p['sha256'],'Input changed before parsing: '+path)
   self.cache[path]=parse(gzip.decompress(raw)if path.endswith('.gz')else raw)
  return self.cache[path]
 def read(self,path):return self.checked(pin(path))
 def resolve(self,r):
  need(type(r)is dict and 'manifest'in r and 'json_pointer'in r,'Scoped reference required')
  obj=self.checked(r['manifest']);pointer=r['json_pointer'];need(type(pointer)is str and(pointer==''or pointer.startswith('/')),'Invalid pointer')
  for token in pointer.split('/')[1:]:
   need(re.search(r'~(?![01])',token)is None,'Invalid JSON pointer escape')
   key=token.replace('~1','/').replace('~0','~')
   if type(obj)is list:
    need(re.fullmatch('0|[1-9][0-9]*',key)is not None,'Noncanonical list pointer');obj=obj[int(key)]
   else:need(type(obj)is dict and key in obj,'Missing pointer');obj=obj[key]
  return obj
 def finish(self):
  for path,p in self.pins.items():
   target=ROOT/path;s=target.stat();need((s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)==self.stats[path],'Input changed during invocation: '+path)
   need(pin(path)==p,'Input digest changed: '+path)
def write_owned(path,value,raw=False):
 need(path.startswith(OWN),'Write outside owned staging');target,_=location(path)
 b=value if raw else canonical(value)
 if path.endswith('.gz') and not raw:b=gzip.compress(b,mtime=0)
 need(type(b)is bytes and len(b)<CAP,'Invalid/oversize output')
 target.parent.mkdir(parents=True,exist_ok=True)
 need(not target.exists()or target.read_bytes()==b,'Immutable output conflict: '+path)
 if not target.exists():target.write_bytes(b)
 return pin(path)
def rows(store,p,key='rows'):
 q=norm_pin(p)if type(p)is dict else pin(p)
 return [(v,ref(q,'/'+key+'/'+str(i)))for i,v in enumerate(store.checked(q)[key])]
