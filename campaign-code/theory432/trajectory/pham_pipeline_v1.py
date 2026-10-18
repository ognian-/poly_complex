from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,hashlib,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def guard():
 for p in json.loads((D/'implementation-pins-v1.json').read_bytes())['dependencies']:
  b=(ROOT/p['path']).read_bytes()
  if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('Changed child dependency')
def load(name,p):
 s=importlib.util.spec_from_file_location(name,ROOT/p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def execute(x):
 guard()
 if type(x)is not dict or set(x)!={'schema','receiver','pham_input','checker_budget','coefficient_requirement'}:raise ValueError('Exact pipeline fields required')
 if x['schema']!='Theory432PhamPipelineInput-v1'or x['receiver']!='actual-central-octic-DS-Pham-fixed512':raise ValueError('Actual transported central octic receiver required')
 if type(x['checker_budget'])is not int or x['checker_budget']not in[1,2]:raise ValueError('One or two literal checker calls')
 if x['coefficient_requirement']not in ['signed','effective']:raise ValueError('Explicit coefficient requirement')
 m=load('pham432','campaign-code/theory432/root/pham_cycle_constructor_v1.py');a=m.execute(x['pham_input'])
 children=[dict(kind='full-Pham-inverse',result=a)]
 if x['checker_budget']==1 or (x['coefficient_requirement']=='effective'and any(F(t['coefficient'])<0 for t in a['cycle_terms'])):
  guard();return dict(schema='Theory432PhamPipelineOutput-v1',status='REFINE',partial_construction=a,children=children,checker_calls=1,missing_operand='Second checker budget or an effective representative is still required. A signed expression is retained; its negative coefficients do not prove that no effective representative exists.',automatic_promotions=0,native_composable=False)
 labels=list(product(range(8),repeat=3));w={tuple(t['root_labels']):F(t['coefficient'])for t in a['cycle_terms']}
 q=[sum((v*F(1-(-7)**sum(i==j for i,j in zip(b,c)),8)for b,v in w.items()),F(0))for c in labels]
 inp=dict(schema='Theory430PlanePairingInput-v1',receiver='ordered512-plane-generated-rational-class-module',s='0',t='0',target_pairings=list(map(str,q)))
 b=load('plane430','campaign-code/theory430/root/plane_pairing_inverse_v1.py').execute(inp)
 assert b['verified_output_pairings']==list(map(str,q)) and F(b['degree'])==F(a['degree'])
 children.append(dict(kind='plane-pairing-inverse',request=inp,result=b));guard()
 return dict(schema='Theory432PhamPipelineOutput-v1',status='PASS',output=a,children=children,checker_calls=2,receiver_adapter='Exact central-fiber root labels eta*zeta^b match the retained430 r,q,eta labels; actual coordinate isomorphism and source mark fixed.',coefficient_retention='Return the first integral/signed ideals; the second checker may use an equivalent rational representative.',original24_comparison=False,effective_independent_training_samples=0,training=False,native_composable=False,automatic_promotions=0,atlas_mutations=0)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('Request path required')
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>1100000:raise ValueError('Input bound')
  def unique(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('Duplicate field')
    d[k]=v
   return d
  o=json.loads(b,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite')));out=execute(o)
 except(ValueError,TypeError,KeyError,AssertionError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0,atlas_mutations=0)
 print(json.dumps(out,sort_keys=True))
