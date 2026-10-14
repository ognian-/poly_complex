#!/usr/bin/env python3
"""Pin the complete constructor dependency closure before importing producers."""
from pathlib import Path
import argparse,hashlib,importlib.util,json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
MANIFEST_SHA='2ac7f4fcca435cbdb166ce60f5c1637401e5854332a22fd5c67eaafa522c86cb'
def verify():
 raw=(D/'compact-transitive-pins-v1.json').read_bytes()
 if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:raise ValueError('Changed reviewed transitive pin manifest')
 for row in json.loads(raw)['dependencies']:
  b=(ROOT/row['path']).read_bytes()
  if len(b)!=row['bytes'] or hashlib.sha256(b).hexdigest()!=row['sha256']:raise ValueError('Changed transitive dependency before import: '+row['path'])
def run_file(path):
 verify()
 p=ROOT/'campaign-code/theory407/root/marking/compact_original_service_v1.py'
 spec=importlib.util.spec_from_file_location('reviewed_original134',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 raw=Path(path).read_bytes();mod.need(len(raw)<=65536,'Input byte bound exceeded')
 req=json.loads(raw,object_pairs_hook=mod.base.pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
 return mod.run(req)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  out=run_file(args.input);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked' else 2)
 except (ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,RecursionError,OSError) as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
