"""Two separately callable exact children on the full plane-pairing receiver."""
from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate field')
  d[k]=v
 return d
def guard():
 out={}
 for p in json.loads((D/'implementation-pins-v1.json').read_bytes())['dependencies']:
  b=(ROOT/p['path']).read_bytes()
  if len(b)!=p['bytes'] or sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed child dependency')
  out[p['path']]=b
 return out
def load(name,p):
 s=importlib.util.spec_from_file_location(name,ROOT/p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def execute(x):
 before=guard()
 if type(x)is not dict or set(x)!={'schema','receiver','target_pairings','s','t','action_kind','word','checker_budget'}:raise ValueError('exact fields')
 if x['schema']!='Theory430PlanePipelineInput-v1' or x['receiver']!='ordered512-plane-generated-rational-class-module':raise ValueError('literal receiver')
 if type(x['checker_budget'])is not int or not 2<=x['checker_budget']<=4:raise ValueError('bounded two-child budget')
 a=load('inverse430','campaign-code/theory430/root/plane_pairing_inverse_v1.py')
 b=load('action429','campaign-code/theory429/root/octic_actions_service_v1.py')
 q1=dict(schema='Theory430PlanePairingInput-v1',receiver=x['receiver'],s=x['s'],t=x['t'],target_pairings=x['target_pairings'])
 first=a.execute(q1)
 if not first['primitive']:raise ValueError('primitive second-stage receiver; nonprimitive first-stage construction is separately available')
 weights=['0']*512
 for z in first['cycle_terms']:
  i,j,k=z['root_labels'];weights[64*i+8*j+k]=z['coefficient']
 q2=dict(schema='Theory429OcticActionsRequest-v1',receiver=b.RECEIVER,weights=weights,kind=x['action_kind'],word=x['word'],claim='evaluate-plane-class-action-and-cup')
 second=b.execute(q2)
 if first['self_intersection']!=second['self_intersection']:raise ValueError('cup mismatch')
 if guard()!=before:raise ValueError('dependency changed during call')
 return dict(schema='Theory430PlanePipelineOutput-v1',status='PASS',children=[dict(request=q1,result=first),dict(request=q2,result=second)],output=second,checker_calls=2,mathematical_family='actual-octic-moving-plane-class',training_samples=0,native_composable=False,automatic_promotions=0,atlas_mutations=0)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request')
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>131072:raise ValueError('input size')
  x=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')))
  out=execute(x)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0,atlas_mutations=0)
 print(json.dumps(out,sort_keys=True))
