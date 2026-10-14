"""Pin all declared producer dependencies before import; strict JSON request boundary."""
from pathlib import Path
import argparse,json,hashlib,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
MANIFEST_SHA='a045be3c903f4172a4615f807e022a6c3d64929b73b6e3568dc5306d49bbb36d'
MANIFEST='integral-transitive-pins-v1.json'
IMPLEMENTATION='/home/ogi-agent/github/poly_complex/campaign-code/theory408/root/marking/integral_cycle_service_v1.py'
KIND='integral'
def pairs(rows):
 d={}
 for k,v in rows:
  if k in d:raise ValueError('Duplicate JSON field: '+k)
  d[k]=v
 return d
def verify():
 raw=(D/MANIFEST).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:raise ValueError('Changed reviewed manifest')
 for r in json.loads(raw)['dependencies']:
  b=(ROOT/r['path']).read_bytes()
  if len(b)!=r['bytes']or hashlib.sha256(b).hexdigest()!=r['sha256']:raise ValueError('Changed transitive producer before import: '+r['path'])
def run_file(path):
 verify()
 raw=Path(path).read_bytes()
 if len(raw)>16384:raise ValueError('Input byte bound exceeded')
 req=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
 spec=importlib.util.spec_from_file_location('t408_reviewed_'+KIND,ROOT/IMPLEMENTATION);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 return mod.run(req)if KIND=='integral'else mod.main(req)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  out=run_file(a.input);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked'else 2)
 except(ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,RecursionError,OSError)as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
