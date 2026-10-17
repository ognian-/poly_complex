"""Two exact children sharing the actual DGR curve-map receiver."""
from pathlib import Path
import json,sys,hashlib,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def unique(items):
 d={}
 for k,v in items:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def guard():
 for p in json.loads((D/'implementation-pins-v1.json').read_text())['dependencies']:
  b=(ROOT/p['path']).read_bytes()
  if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed child dependency')
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def execute(x):
 guard()
 if type(x)is not dict or set(x)!={'schema','receiver','profile','map_pair','sixth_root_branch','checker_budget'}:raise ValueError('exact request fields')
 if x['schema']!='Theory431DGRPipelineInput-v1'or x['receiver']!='actual-DGR-genus4-curve-four-retained-fibers':raise ValueError('literal DGR curve receiver required')
 if type(x['checker_budget'])is not int or x['checker_budget']not in [1,2]:raise ValueError('one or two exact checker calls')
 firstmod=load('dgr_flex431','campaign-code/theory431/root/dgr_flex_service_v1.py')
 q1={k:x[k]for k in ['receiver','profile','map_pair']};q1['schema']='Theory431DGRFlexInput-v1';first=firstmod.execute(q1)
 if first['status']!='PASS':return dict(status='REFUSED',children=[dict(request=q1,result=first)],checker_calls=1,automatic_promotions=0)
 children=[dict(request=q1,result=first)]
 if x['checker_budget']==1 or x['sixth_root_branch']!='principal-algebraic':
  guard();return dict(schema='Theory431DGRPipelineOutput-v1',status='REFINE',children=children,partial_construction=first,
   missing_operand='Second checker budget and retained principal-algebraic sixth-root branch are both required.',checker_calls=1,
   original_marking_supplied=False,training_samples=0,automatic_promotions=0,native_composable=False)
 sys.path.insert(0,str(ROOT/'campaign-code/theory431/analytic'))
 secondmod=load('dgr_trace431','campaign-code/theory431/analytic/cm_trace_v1.py')
 from service_common_v1 import check_inputs
 check_inputs()
 profile={'oneone':'one-one','twofive':'two-five','exceptional':'exceptional','zeroone':'zero-one'}[first['profile']]
 q2=dict(schema='Theory431CMTraceRequest-v1',receiver='actual-DGR-xi6-f3-degree3-Ek-cross-trace',profile=profile,map_pair=first['map_pair'],differential='dX/(2Y)',sixth_root_branch=x['sixth_root_branch'])
 second=secondmod.evaluate(q2);check_inputs()
 assert second['status']=='PASS'and second['h']==first['h']and second['g']==first['g']and second['target_k']==first['k']
 assert [m['root_index']for m in second['maps']]==[m['index']for m in first['maps']]
 children.append(dict(request=q2,result=second));guard()
 return dict(schema='Theory431DGRPipelineOutput-v1',status='PASS',children=children,output=second,checker_calls=2,
  receiver_comparison='Same exact four h,g fibers, SageQQbar quartic root ordering, map pair, target k and dX/(2Y); equations and traces independently reconstructed.',
  original_marking_supplied=False,mathematical_family='actual-DGR-elliptic-flex-and-Prym-transfer',training_samples=0,
  native_composable=False,automatic_promotions=0,atlas_mutations=0)
if __name__=='__main__':
 try:
  assert len(sys.argv)==2;p=Path(sys.argv[1]);assert p.stat().st_size<=4096
  x=json.loads(p.read_text(),object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite')));out=execute(x)
 except(ValueError,TypeError,KeyError,OSError,AssertionError,ZeroDivisionError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0,atlas_mutations=0)
 print(json.dumps(out,indent=2))
