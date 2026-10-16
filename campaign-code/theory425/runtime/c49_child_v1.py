"""CLI adapter for the sealed old-loop arithmetic checker."""
from pathlib import Path
import importlib.util,json,sys
P=Path(__file__).resolve().parents[1]/'root/c49_old_loop_service_v1.py'
spec=importlib.util.spec_from_file_location('t425_old6',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def unique(pairs):
 out={}
 for k,v in pairs:
  if k in out: raise ValueError('Duplicate field')
  out[k]=v
 return out
if __name__=='__main__':
 try:
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>100000: raise ValueError('Input cap')
  value=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite constant')))
  print(json.dumps(m.evaluate(value)))
 except (ValueError,TypeError,KeyError,OSError) as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
