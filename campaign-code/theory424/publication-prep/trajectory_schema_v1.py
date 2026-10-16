"""Read-only validation of the actual424 routing traces, not predecessor receipts."""
import copy,json,posixpath
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter,defaultdict
D='campaign-code/theory424/'
def need(ok,why):
 if not ok:raise ValueError(why)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(p):
 need(type(p)is str and p and not PurePosixPath(p).is_absolute()and posixpath.normpath(p)==p and '..'not in PurePosixPath(p).parts,'Contained literal pin required');return p
def canonical_pin(r):return dict(path=canonical_path(r['path']),bytes=r['bytes'],sha256=r['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def compared_output(x,pin):return copy.deepcopy(x.get('output',x))
def current_validator():
 from pathlib import Path
 import importlib.util
 root=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
 path=root/D/'runtime/publication_validation_v1.py'
 spec=importlib.util.spec_from_file_location('theory424_publication_validation',path)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 return module

def validate(t,read,pin):
 mapping=read(D+'runtime/publication-role-map-v1.json');ref=mapping['trajectory_manifest']
 need(ref==pin(ref['path']),'Exact current trajectory manifest changed')
 manifest=read(ref['path']);pin_tree(manifest,pin)
 need(read(manifest['evaluation']['path'])==t,'Current role must name exact evaluation')
 return current_validator().validate(t,read,pin)
