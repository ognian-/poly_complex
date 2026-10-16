"""Actual saturated eight-cycle observation; inverse is conditional uniqueness."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from math import ceil,floor
import importlib.util,json,sys
ROOT=Path(__file__).resolve().parents[3]
PINS={
 'campaign-code/theory426/root/c49_period_coordinates_v1.py':'86cbcd1c1be93617eeb44b2c1135818c2d47b640355ff4432bf88e73d45ac2c9',
 'campaign-code/theory427/root/expanded-prym-lattice-output-v1.json':'802ae606447e2791bc42622ce9fa7e94bdfb68a606c775039be41892c4df80ca',
 'campaign-code/theory427/root/prym-even-B54-output-v1.json':'439b1529c9ff95979341ab4a42a57d9d363e0d727006d16b572b67456953cf62'}
RECEIVER='actual-C49-saturated-eight-geometric-cycles-three-periods'
def need(v,s):
 if not v:raise ValueError(s)
def dependencies():
 for p,h in PINS.items():need(sha256((ROOT/p).read_bytes()).hexdigest()==h,'Changed pinned dependency')
 p=ROOT/next(iter(PINS));spec=importlib.util.spec_from_file_location('interval426',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 _,periods=m.dependencies()
 data=json.loads((ROOT/list(PINS)[1]).read_text())
 periods.append(m.box(json.loads((ROOT/list(PINS)[2]).read_text())['primitive_period_rational_box']))
 return m,data,periods
def inverse(A):
 n=len(A);B=[list(map(Q,row))+[Q(int(i==j))for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  p=next((i for i in range(j,n)if B[i][j]),None);need(p is not None,'Singular observer');B[j],B[p]=B[p],B[j]
  v=B[j][j];B[j]=[x/v for x in B[j]]
  for i in range(n):
   if i!=j:
    v=B[i][j];B[i]=[a-v*b for a,b in zip(B[i],B[j])]
 return[row[n:]for row in B]
def ints(xs,n,cap=1000000):
 need(type(xs)is list and len(xs)==n and all(type(x)is int and abs(x)<=cap for x in xs),'Bounded integer vector required');return xs
def forward(cs,m,data,periods):
 ints(cs,8)
 S=[list(map(Q,row))for row in data['saturated_basis']]
 O=[list(map(Q,row))for row in data['observer_on_saturation']]
 obs=[sum(a*b for a,b in zip(row,cs))for row in O]
 geo=[sum(cs[i]*S[i][j]for i in range(8))for j in range(98)]
 need(all(x.denominator==1 for x in geo),'Nonintegral geometric coordinate')
 vals=[]
 for k,I in enumerate(periods):
  a,b=obs[2+2*k:4+2*k]
  v=(m.scalar(a-b/2),m.mul(m.scalar(b/2),m.SQRT3))
  vals.append(m.unbox(m.cmul(v,I)))
 push=[6*x for x in obs[:2]];need(all(x.denominator==1 for x in push),'Nonintegral pushforward')
 return dict(coefficients=cs,saturated_basis_labels=data['saturated_basis_labels'],geometric98=list(map(int,geo)),elliptic_pushforward=list(map(int,push)),period_boxes=vals,normalized_character_coordinates=list(map(str,obs)),native_composable=False)
def run(r):
 need(type(r)is dict and r.get('schema')=='Theory427ExpandedObserverRequest-v1'and r.get('receiver')==RECEIVER,'Wrong schema or actual receiver')
 m,data,periods=dependencies();mode=r.get('mode')
 if mode=='forward':
  need(set(r)=={'schema','receiver','mode','coefficients'},'Exact forward fields required')
  result=forward(r['coefficients'],m,data,periods);status='CHECKED-INSTANCE'
 elif mode=='inverse':
  need(set(r)=={'schema','receiver','mode','elliptic_pushforward','period_boxes'},'Exact inverse fields required')
  push=ints(r['elliptic_pushforward'],2,60000000)
  boxes=r['period_boxes'];need(type(boxes)is list and len(boxes)==3,'Exactly three complex period boxes required')
  given=list(map(m.box,boxes));obs=[m.scalar(Q(x,6))for x in push]
  for b,I in zip(given,periods):
   x,y=m.cdiv(b,I);v=m.div(m.mul(m.scalar(2),y),m.SQRT3);u=m.add(x,m.div(v,m.scalar(2)));obs.extend([u,v])
  inv=inverse(data['observer_on_saturation']);cs=[];enclosures=[]
  for row in inv:
   v=m.scalar(0)
   for a,b in zip(row,obs):v=m.add(v,m.mul(m.scalar(a),b))
   lo,hi=ceil(v[0]),floor(v[1]);need(lo==hi,'No unique integral coefficient in supplied intervals');cs.append(lo);enclosures.append(list(map(str,v)))
  result=forward(cs,m,data,periods);need(result['elliptic_pushforward']==push,'Wrong exact elliptic pushforward')
  for a,b in zip(given,map(m.box,result['period_boxes'])):
   need(all(max(x[0],y[0])<=min(x[1],y[1])for x,y in zip(a,b)),'Disjoint candidate period intervals')
  result.update(coefficient_enclosures=enclosures,existence_certified=False,interval_consistency_only=True,conditional_statement='If caller boxes enclose the three actual named periods of a class in this exact saturated eight-lattice, this is its unique integral class. Caller enclosure provenance and original marking are not established here.')
  status='UNIQUE-CONDITIONAL-CANDIDATE'
 else:raise ValueError('Forward or inverse required')
 return dict(schema='Theory427ExpandedObserverResponse-v1',status=status,receiver=RECEIVER,result=result,automatic_promotions=0,scope='Actual rank-eight geometric sublattice only; no full98 period operator, original marking or algebraic-cycle producer.')
def parse(raw):
 def pairs(xs):
  d={}
  for k,v in xs:need(k not in d,'Duplicate JSON field');d[k]=v
  return d
 need(len(raw)<=24000,'Input byte cap24000')
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
if __name__=='__main__':
 try:
  p=Path(sys.argv[1]);raw=p.read_bytes();out=run(parse(raw));need(p.read_bytes()==raw,'Caller changed');print(json.dumps(out,indent=2))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OSError) as e:
  print(json.dumps(dict(status='GUARDED-REFUSAL',reason=str(e),automatic_promotions=0)));sys.exit(2)
