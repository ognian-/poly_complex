"""Strict pinned wrapper for parameterized434 integral constructors."""
from pathlib import Path
import json,sys,hashlib,importlib.util,os
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def load(p):
 if p.stat().st_size>32768:raise ValueError('request cap32768')
 def pairs(kv):
  d={}
  for k,v in kv:
   if k in d:raise ValueError('duplicate JSON key')
   d[k]=v
  return d
 return json.loads(p.read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
def deps():
 pins=json.loads((D/'integral-service-inputs-v1.json').read_text())['dependencies']
 for p in pins:
  b=(ROOT/p['path']).read_bytes()
  if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
 return pins
def evaluate(req):
 pins=deps();os.chdir(ROOT);folder=ROOT/'campaign-code/theory434/integral-history';sys.path.insert(0,str(folder));p=folder/'public_checker_v1.py';s=importlib.util.spec_from_file_location('integral434',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
 out=m.evaluate(req);deps();out['dependencies']=pins;out['writes_frozen_artifacts']=False;return out
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request required')
  print(json.dumps(evaluate(load(Path(sys.argv[1]))),indent=2))
 except(ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='REFUSED',reason=str(e),automatic_promotions=0)));sys.exit(2)
