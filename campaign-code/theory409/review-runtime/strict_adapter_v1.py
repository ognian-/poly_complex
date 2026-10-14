"""Detached bounded review adapter, pending root admission.

The input and entrypoint source are executed from verified byte buffers. All
transitive repository dependencies are pinned before and checked after the call.
This is not a generic cache or atomic multi-file live snapshot: imports by the
historical implementation still read their own paths during the call.
"""
from pathlib import Path
from hashlib import sha256
import argparse, json, types
ROOT=Path(__file__).resolve().parents[3]
def need(ok,message):
 if not ok:raise ValueError(message)
def read_bounded(p,limit):
 with p.open('rb')as stream:b=stream.read(limit+1)
 need(len(b)<=limit,'input or dependency byte bound exceeded')
 return b
def strict(raw):
 def pairs(xs):
  d={}
  for k,v in xs:
   need(k not in d,'duplicate JSON key');d[k]=v
  return d
 def bad(x):raise ValueError('nonfinite JSON constant')
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=bad)
def verified(ref):
 p=ROOT/ref['path'];need(not Path(ref['path']).is_absolute()and p.resolve().is_relative_to(ROOT),'contained repository dependency required')
 b=read_bounded(p,ref['bytes']);need(len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],'changed dependency '+ref['path']);return b
def main(family,manifest_path,manifest_sha,input_schema,output_schema,limit,entrypoint):
 parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);a=parser.parse_args()
 try:
  req=strict(read_bounded(Path(a.input),limit));need(type(req)is dict and req.get('schema')==input_schema,'wrong supplied receiver schema')
  raw=read_bounded(ROOT/manifest_path,16384);need(sha256(raw).hexdigest()==manifest_sha,'changed dependency manifest')
  deps=json.loads(raw)['dependencies'];buffers={r['path']:verified(r)for r in deps}
  module=types.ModuleType('theory409_review_'+family);module.__file__=str(ROOT/entrypoint)
  exec(compile(buffers[entrypoint],str(ROOT/entrypoint),'exec'),module.__dict__)
  result=(module.evaluate if family=='mellin'else module.execute)(req)
  for ref in deps:verified(ref)
  need(type(result)is dict and result.get('schema')==output_schema and type(result.get('automatic_promotions'))is int and result['automatic_promotions']==0,'wrong response schema or promotion boundary')
  result['native_composable']=False
  print(json.dumps(result,sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,RecursionError)as exc:
  print(json.dumps({'status':'GUARD_REJECTED','reason':str(exc),'automatic_promotions':0},sort_keys=True));return 2
