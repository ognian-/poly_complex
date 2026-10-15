"""Bounded Theory417 services; exact request syntax and pre/post dependency pins."""
from pathlib import Path
from hashlib import sha256
import argparse,json,math
from common417_v1 import ROOT,need,checked,module

def bounded(path,limit):
 with Path(path).open('rb')as f:raw=f.read(limit+1)
 need(len(raw)<=limit,'input byte budget');return raw

def strict(raw):
 def pairs(rows):
  d={}
  for k,v in rows:need(k not in d,'duplicate JSON key');d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))

def shape(x,depth=0):
 need(depth<=12,'JSON nesting budget')
 if type(x)is str:need(len(x)<=256,'scalar text budget')
 elif type(x)is int:need(x.bit_length()<=512,'integer bit budget')
 elif type(x)is float:need(math.isfinite(x),'nonfinite number')
 elif type(x)is dict:
  for k,v in x.items():shape(k,depth+1);shape(v,depth+1)
 elif type(x)is list:
  need(len(x)<=512,'array width budget')
  for v in x:shape(v,depth+1)

def run(manifest_path,manifest_sha,input_path):
 raw=bounded(ROOT/manifest_path,3000000);need(sha256(raw).hexdigest()==manifest_sha,'changed dependency manifest');spec=strict(raw)
 request=strict(bounded(input_path,spec['max_input_bytes']));shape(request)
 need(type(request)is dict and request.get('schema')==spec['input_schema'],'exact request schema')
 for r in spec['dependencies']:checked(r)
 producer=module(next(r for r in spec['dependencies']if r['path']==spec['entrypoint']),'theory417_detached_'+spec['family'])
 out=getattr(producer,spec['function'])(request)
 for r in spec['dependencies']:checked(r)
 need(type(out)is dict and out.get('schema')==spec['output_schema'] and type(out.get('automatic_promotions'))is int and out['automatic_promotions']==0,'response authority contract')
 out['native_composable']=False
 out['runtime_cost_accounting']={'producer_calls':1,'dependency_checks':2*len(spec['dependencies']),'cost_boundary':'Actual producer invocation and pre/post file checks; numerical primitive work remains producer-specific and is not equated with callback count.'}
 return out

def main(manifest_path,manifest_sha):
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:print(json.dumps(run(manifest_path,manifest_sha,a.input),sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,RecursionError,AssertionError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0)));return 2
