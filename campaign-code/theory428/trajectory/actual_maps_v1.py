"""Bounded typed composition of the actual C49 maps; never an atlas mutation."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import sys

D=Path(__file__).resolve().parent
R=D.parents[2]
ACTIONS={'project':('C49-homology98','C49-homology98','algebraic-envelope-projector',9604),
         'push':('C49-homology98','E0-homology2','elliptic-push',196),
         'transfer':('E0-homology2','C49-homology98','elliptic-transfer',196)}
RECEIVER='actual-C49-positive-complex-integral98-Theory424'

def pairs(items):
 out={}
 for k,v in items:
  if k in out:raise ValueError('Duplicate key')
  out[k]=v
 return out

def dependencies():
 spec=json.loads((D/'implementation-pins-v1.json').read_bytes());raws={}
 for ref in spec['dependencies']:
  p=(R/ref['path']).resolve()
  if not p.is_relative_to(R):raise ValueError('Outside repository')
  b=p.read_bytes()
  if len(b)!=ref['bytes'] or sha256(b).hexdigest()!=ref['sha256']:raise ValueError('Changed typed action dependency')
  raws[ref['path']]=b
 return raws

def execute(q):
 before=dependencies()
 if type(q)is not dict or set(q)!={'schema','receiver','input_vector','nodes','output','budget','claim'}:raise ValueError('Exact graph request required')
 if q['schema']!='Theory428ActualMapGraph-v1' or q['receiver']!=RECEIVER or q['claim']!='evaluate-actual-map-composition':raise ValueError('Exact receiver and scoped claim required')
 budget=q['budget']
 if type(budget)is not dict or set(budget)!={'checker_calls','primitive_operations'} or any(type(x)is not int or x<0 for x in budget.values()):raise ValueError('Integer budget required')
 nodes=q['nodes']
 if type(nodes)is not list or not 1<=len(nodes)<=4:raise ValueError('One to four declared nodes required')
 domains={};ops=0;seen=set()
 for n in nodes:
  if type(n)is not dict or set(n)!={'id','action','source'}:raise ValueError('Exact node keys required')
  ident=n['id'];action=n['action'];src=n['source']
  if type(ident)is not int or not 0<=ident<4 or ident in seen or type(action)is not str or action not in ACTIONS:raise ValueError('Unique bounded node and known action required')
  if src=='input' and type(src)is str:domain='C49-homology98'
  elif type(src)is int and src in seen:domain=domains[src]
  else:raise ValueError('Source must be input or a preceding node; cycles refused')
  expected,codomain,_,cost=ACTIONS[action]
  if domain!=expected:raise ValueError('Typed homology domain mismatch')
  domains[ident]=codomain;seen.add(ident);ops+=cost
 if type(q['output'])is not int or q['output']not in seen:raise ValueError('Declared output node required')
 if len(nodes)>budget['checker_calls'] or ops>budget['primitive_operations']:raise ValueError('Checker or primitive budget exhausted')
 path=R/'campaign-code/theory428/root/c49_geometric_maps_service_v1.py'
 spec=importlib.util.spec_from_file_location('current428_exact_geometric_maps',path)
 service=importlib.util.module_from_spec(spec);spec.loader.exec_module(service)
 vector=q['input_vector']
 if type(vector)is not list or len(vector)!=98:raise ValueError('Actual input98 required')
 for x in vector:service.fraction(x)
 values={};traces=[]
 for n in nodes:
  src=n['source'];v=vector if type(src)is str else values[src]['vector']
  request=dict(schema='Theory428C49GeometricMapRequest-v1',receiver=RECEIVER,operation=ACTIONS[n['action']][2],vector=v,claim='evaluate-declared-geometric-map')
  result=service.execute(request)
  if result['status']!='PASS':raise ValueError('Child refused')
  values[n['id']]=result
  traces.append(dict(node=n,request=request,result=result))
 if dependencies()!=before:raise ValueError('Persistent dependency mutation during graph')
 return dict(schema='Theory428ActualMapGraphResult-v1',status='PASS',receiver=RECEIVER,
             output=values[q['output']],trace=traces,checker_calls=len(nodes),primitive_operations=ops,
             mathematical_family='actual-C49-geometric-maps',new_independent_training_examples=0,
             original_in_house_marking=False,existence_certified=False,native_execution=False,automatic_promotions=0)

def main():
 try:
  if len(sys.argv)!=2:raise ValueError('One graph request required')
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>30000:raise ValueError('Request cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite')))
  answer=execute(q)
 except (ValueError,KeyError,TypeError,OSError,ZeroDivisionError)as e:
  answer=dict(status='REFUSED',reason=str(e),automatic_promotions=0,atlas_mutations=0)
 print(json.dumps(answer,sort_keys=True,allow_nan=False))
if __name__=='__main__':main()
