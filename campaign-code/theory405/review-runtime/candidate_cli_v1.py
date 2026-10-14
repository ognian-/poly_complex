"""Strict bounded CLI adapters; no changes to mathematical producers."""
import argparse, importlib.util, json
from pathlib import Path
D=Path(__file__).resolve().parent;R=D.parents[2]
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pairs(p):
 d={}
 for k,v in p:need(k not in d,'duplicate key');d[k]=v
 return d
def main():
 p=argparse.ArgumentParser();p.add_argument('--family',choices=['cir','hermitian'],required=True);p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=4096,'input byte bound');d=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite number')))
  if a.family=='cir':
   need(type(d)is dict and d.get('schema')=='Theory405JointCIRRequest-v1','exact schema required');d=dict(d);del d['schema'];name='analytic/cir_joint_service_v1.py';schema='Theory405JointCIRResponse-v1'
  else:name='geometry/hermitian_half_service_v1.py';schema='Theory405HermitianHalfResponse-v1'
  source=R/'campaign-code/theory405'/name;s=importlib.util.spec_from_file_location('theory405_strict_adapter',source);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);out=m.run(d)
  if out['status']in ('rejected','REJECT'):print(json.dumps(dict(out,status='rejected')));return 2
  print(json.dumps(dict(out,schema=schema,automatic_promotions=0),sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,RecursionError,OSError)as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':raise SystemExit(main())
