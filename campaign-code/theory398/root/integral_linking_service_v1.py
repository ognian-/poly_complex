"""Strict separately-callable actual quotient/linking cycle evaluator; no native admission."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
import json,gzip,argparse
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
OPS='campaign-code/theory398/root/integral-linking-operators-v1.json.gz';OPS_SHA='5a030834bad05af50b7ea7ac2e8ebf1ac1bf514a1101d70fdce13a90b166cea0'
OLD='campaign-code/theory397/root/quotient-sdr-operators-v1.json.gz';OLD_SHA='44fb98989883774375db624aae88d85d52b0d02e2ce572981046b5a4e14abd47'
def need(v,m):
 if not v:raise ValueError(m)
def read(p,h):
 b=(R/p).read_bytes();need(sha256(b).hexdigest()==h,'Pinned operator bytes changed');return json.loads(gzip.decompress(b))
def column(A,j):return {i:F(v)for i,k,v in A['entries']if k==j and F(v)}
def mv(A,x):
 y={}
 for i,j,v in A['entries']:
  if j in x:y[i]=y.get(i,F(0))+F(v)*x[j]
 return {i:v for i,v in y.items()if v}
def evaluate(z):
 need(type(z)is dict and set(z)=={'schema','word','splitting','coefficients'},'Exact input fields required')
 need(z['schema']=='Theory398LinkingCycleRequest-v1','Wrong schema')
 w=z['word'];need(type(w)is list and len(w)==4 and all(type(a)is int and 0<=a<=3 for a in w) and 3 in w,'Four literal letters0..3 with at least one extra letter3 required')
 need(z['splitting']in('integral398','retained-rational397'),'Unrecognized retained splitting')
 need(z['coefficients']==('Z'if z['splitting']=='integral398'else'Q'),'Requested coefficient ring does not match declared coordinate output')
 A=read(OPS,OPS_SHA);old=read(OLD,OLD_SHA);words=[t for t in product(range(4),repeat=4)if 3 in t];j=words.index(tuple(w));x=column(A['extra_columns'],j)
 if z['splitting']=='retained-rational397':
  bridge=column(A['old_projector_bridge'],j);coarse={i:v for i,v in bridge.items()if i<324};add=mv(old['inclusions'][3],coarse)
  for i,v in add.items():x[i]=x.get(i,F(0))+v
  x={i:v for i,v in x.items()if v}
 need(not mv(old['quotient_boundaries'][2],x),'Actual quotient boundary failed')
 extra=mv(A['extra_coordinates'],x);need(extra=={j:F(1)},'Retained extra coordinate failed')
 coarse=mv(A['retractions'][3],x)
 need(z['splitting']!='integral398' or not coarse,'Integral cycle unexpectedly changed original coarse marks')
 return dict(schema='Theory398LinkingCycleWitness-v1',word=w,splitting=z['splitting'],coefficients=z['coefficients'],cycle_degree=3,coordinate_dimension=1024,cycle=[[i,str(v)]for i,v in sorted(x.items())],coarse_component=[[i,str(v)]for i,v in sorted(coarse.items())],extra_coordinate=j,boundary_zero_exact=True,puncture=[str(F(1,4)if a==3 else F(2*a+1,2))for a in w],parent_cube=[0 if a==3 else a for a in w],orientation='outward small-sphere boundary for dx0 wedge dx1 wedge dx2 wedge dx3',operator_pin=dict(path=OPS,sha256=OPS_SHA),automatic_promotions=0,native_composable=False,geometry_authority='Written retained CW/tether comparison; this service evaluates exact cellular cycles, not a singular-chain or algebraic-cycle construction.',guards=['The old rational complement can add original coarse cycles; it is not the pure new linking generator.','The changed integral square-zero cup does not descend the original fine Serre diagonal.'])
def request(w,s='integral398'):return dict(schema='Theory398LinkingCycleRequest-v1',word=w,splitting=s,coefficients='Z'if s=='integral398'else'Q')
def probe():
 positives=[request([3,0,0,0]),request([3,2,1,3]),request([3,3,3,3],'retained-rational397')];out=[evaluate(x)for x in positives]
 hostile=[request([0,1,2,0]),request([True,0,0,3]),{**positives[0],'coefficients':'F5'},{**positives[0],'splitting':'canonical'},{**positives[0],'extra':0}];rejections=[]
 for x in hostile:
  try:evaluate(x)
  except ValueError as e:rejections.append(str(e))
  else:raise AssertionError('Hostile accepted')
 O=D/'service-inputs';O.mkdir(exist_ok=True)
 for i,x in enumerate(positives): (O/f'linking-positive-{i}-v1.json').write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
 (O/'linking-hostile-v1.json').write_text(json.dumps(hostile[0],sort_keys=True,indent=2)+'\n')
 (D/'integral-linking-service-probe-v1.json').write_text(json.dumps(dict(schema='Theory398LinkingServiceProbe-v1',positive_inputs=positives,outputs=out,hostiles=hostile,rejections=rejections,automatic_promotions=0),sort_keys=True,indent=2)+'\n');print('PASS3changed cycle requests and5schema/coefficient/splitting hostiles')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 if a.input:print(json.dumps(evaluate(json.loads(Path(a.input).read_bytes())),sort_keys=True,indent=2))
 else:probe()
