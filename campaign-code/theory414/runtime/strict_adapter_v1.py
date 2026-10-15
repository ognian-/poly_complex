"""Bounded detached execution; transitive pins are pre/post checks, not atomic snapshots."""
from pathlib import Path
from hashlib import sha256
import argparse,json,types
ROOT=Path(__file__).resolve().parents[3]
def need(ok,message):
 if not ok:raise ValueError(message)
def bounded(path,limit):
 with path.open('rb')as f:raw=f.read(limit+1)
 need(len(raw)<=limit,'byte budget exceeded');return raw
def strict(raw):
 def pairs(items):
  out={}
  for k,v in items:need(k not in out,'duplicate JSON key');out[k]=v
  return out
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite JSON')))
def shape(x,depth=0,text_limit=128):
 need(depth<=12,'JSON nesting budget')
 if type(x)is str:need(len(x)<=text_limit,'scalar text budget')
 elif type(x)is int:need(x.bit_length()<=512,'integer bit budget')
 elif type(x)is dict:
  for k,v in x.items():shape(k,depth+1,text_limit);shape(v,depth+1,text_limit)
 elif type(x)is list:
  for v in x:shape(v,depth+1,text_limit)
def verified(ref):
 p=Path(ref['path']);need(not p.is_absolute()and'..'not in p.parts,'relative dependency required');p=ROOT/p
 need(p.resolve()==p and not p.is_symlink(),'symlinked dependency')
 raw=bounded(p,ref['bytes']);need(len(raw)==ref['bytes']and sha256(raw).hexdigest()==ref['sha256'],'changed dependency '+ref['path']);return raw
def main(manifest_path,manifest_sha):
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:
  raw=bounded(ROOT/manifest_path,1000000);need(sha256(raw).hexdigest()==manifest_sha,'changed dependency manifest');s=strict(raw)
  z=strict(bounded(Path(a.input),s['max_input_bytes']));shape(z,text_limit=s['max_scalar_text']);need(type(z)is dict and z.get('schema')==s['input_schema'],'exact request schema required')
  buffers={r['path']:verified(r)for r in s['dependencies']}
  m=types.ModuleType('theory414_detached_'+s['family']);m.__file__=str(ROOT/s['entrypoint']);exec(compile(buffers[s['entrypoint']],m.__file__,'exec'),m.__dict__)
  result=getattr(m,s['function'])(z)
  for r in s['dependencies']:verified(r)
  if type(result)is dict and result.get('status')=='guard-rejected':raise ValueError(result.get('reason','literal receiver guard'))
  if s['family']=='multiplication'and type(result)is dict and result.get('status')=='BUDGET_EXHAUSTED'and 'schema'not in result:result['schema']=s['output_schema']
  need(type(result)is dict and result.get('schema')==s['output_schema']and type(result.get('automatic_promotions'))is int and result['automatic_promotions']==0,'wrong response/authority')
  result['native_composable']=False;print(json.dumps(result,sort_keys=True,allow_nan=False));return 0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError,RecursionError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0),sort_keys=True));return 2
