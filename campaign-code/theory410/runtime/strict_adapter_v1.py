"""Detached bounded adapters. No root admission or mathematical promotion.

Request and entrypoint are parsed/executed from the bytes checked here.
Transitive dependencies are checked before and after execution. Historical
imports may reread paths, so this is not an atomic multi-file snapshot.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,types
ROOT=Path(__file__).resolve().parents[3]
def need(ok,message):
 if not ok:raise ValueError(message)
def bounded(path,limit):
 with path.open('rb') as f:raw=f.read(limit+1)
 need(len(raw)<=limit,'byte budget exceeded');return raw
def strict(raw):
 def pairs(items):
  out={}
  for k,v in items:
   need(k not in out,'duplicate JSON key');out[k]=v
  return out
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
def verified(ref):
 p=Path(ref['path']);need(not p.is_absolute() and '..' not in p.parts,'relative contained dependency required')
 p=ROOT/p;need(p.resolve()==p and not p.is_symlink(),'symlinked dependency')
 raw=bounded(p,ref['bytes']);need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'changed dependency '+ref['path']);return raw
def main(manifest_path,manifest_sha):
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  raw=bounded(ROOT/manifest_path,20000);need(sha256(raw).hexdigest()==manifest_sha,'changed dependency manifest')
  spec=strict(raw);request=strict(bounded(Path(args.input),spec['max_input_bytes']))
  need(type(request)is dict and request.get('schema')==spec['input_schema'],'exact request schema required')
  buffers={r['path']:verified(r) for r in spec['dependencies']}
  module=types.ModuleType('theory410_detached_'+spec['family']);module.__file__=str(ROOT/spec['entrypoint'])
  exec(compile(buffers[spec['entrypoint']],module.__file__,'exec'),module.__dict__)
  result=getattr(module,spec['function'])(request)
  for ref in spec['dependencies']:verified(ref)
  need(type(result)is dict and result.get('schema')==spec['output_schema'] and type(result.get('automatic_promotions'))is int and result['automatic_promotions']==0,'wrong response schema or promotion boundary')
  result['native_composable']=False
  print(json.dumps(result,sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,RecursionError)as error:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(error),automatic_promotions=0),sort_keys=True));return 2
