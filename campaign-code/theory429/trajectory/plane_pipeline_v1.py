"""Two exact receiver-typed child checkers; no learning or atlas promotion."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pairs(xs):
 out={}
 for k,v in xs:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out
def guards():
 raws={}
 for p in json.loads((D/'implementation-pins-v1.json').read_bytes())['dependencies']:
  f=(ROOT/p['path']).resolve()
  if not f.is_relative_to(ROOT):raise ValueError('outside dependency')
  b=f.read_bytes()
  if len(b)!=p['bytes'] or sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed child dependency')
  raws[p['path']]=b
 return raws
def load(name,path):
 sp=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def execute(x):
 before=guards()
 if type(x)is not dict or set(x)!={'schema','receiver','marked64_coefficients','s','t','action_kind','word','checker_budget','claim'}:raise ValueError('exact typed pipeline request')
 if x['schema']!='Theory429PlanePipeline-v1' or x['receiver']!='native-octic-primitive-original64' or x['claim']!='construct-and-transport-declared-plane-class':raise ValueError('exact input receiver and scoped claim')
 if type(x['checker_budget'])is not int or x['checker_budget']<2 or x['checker_budget']>4:raise ValueError('two-child bounded checker budget')
 a=load('plane_inverse429','campaign-code/theory429/geometry/octic_plane_service_v1.py')
 b=load('plane_actions429','campaign-code/theory429/root/octic_actions_service_v1.py')
 q1=dict(schema='Theory429OcticPlaneRequest-v1',receiver=x['receiver'],marked64_coefficients=x['marked64_coefficients'],s=x['s'],t=x['t'])
 first=a.run(q1)
 if first['status']!='PASS':raise ValueError('inverse child refused')
 weights=['0']*512
 for row in first['cycle']:
  r,q,e=row['root_exponents'];weights[64*r+8*q+e]=row['coefficient']
 q2=dict(schema='Theory429OcticActionsRequest-v1',receiver=b.RECEIVER,weights=weights,kind=x['action_kind'],word=x['word'],claim='evaluate-plane-class-action-and-cup')
 second=b.execute(q2)
 if second['status']!='PASS':raise ValueError('action child refused')
 if guards()!=before:raise ValueError('persistent dependency change')
 return dict(schema='Theory429PlanePipelineOutput-v1',status='PASS',output=second,children=[dict(request=q1,result=first),dict(request=q2,result=second)],checker_calls=2,input_primitive_ambient_correction=first['input_primitive_ambient_correction'],mathematical_family='actual-octic-moving-plane-class',effective_training_samples=0,native_execution=False,automatic_promotions=0,atlas_mutations=0)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request')
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>20000:raise ValueError('request cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0,atlas_mutations=0)
 print(json.dumps(out,sort_keys=True))
