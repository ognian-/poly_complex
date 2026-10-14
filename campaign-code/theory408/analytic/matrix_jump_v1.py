"""Advisory exact M81 lift of the literal original L81; no native promotion."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys,re,hashlib
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
SHA='92136ce4e31f030704db7bbb17f7b41a460f2216629a6ade56b7243b672d6277'
def load_L():
 if hashlib.sha256(P.read_bytes()).hexdigest()!=SHA:raise ValueError('literal L81 input digest mismatch')
 L=[[Q(x)for x in row]for row in json.loads(P.read_text())['boundary_capacitance']]
 if len(L)!=81 or any(len(row)!=81 for row in L):raise ValueError('literal L81 shape')
 if any(sum(row)!=0 for row in L)or any(L[i][j]!=L[j][i]or(i!=j and L[i][j]>0)for i in range(81)for j in range(81)):raise ValueError('literal L81 Markov symmetry')
 return L
def rational(v):
 if type(v)is not str or len(v)>64 or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',v):raise ValueError('canonical exact rational strings required')
 q=Q(v)
 if str(q)!=v or abs(q.numerator)>10**12 or q.denominator>10**12:raise ValueError('canonical rational bound exceeded')
 return q
def check(req):
 try:
  if type(req)is not dict or set(req)!={'schema','receiver','entries'}:raise ValueError('exact fields required')
  if req['schema']!='Theory408MatrixJumpRequest-v1' or req['receiver']!='original-L81-M81-in-geometric-BL2':raise ValueError('receiver must be M81 inside geometric B(L2), not L-infinity')
  es=req['entries']
  if type(es)is not list or len(es)>6561:raise ValueError('sparse81-square entry list required')
  X={};last=(-1,-1)
  for e in es:
   if type(e)is not list or len(e)!=3 or any(type(k)is not int or not 0<=k<81 for k in e[:2]):raise ValueError('entry indices must be integers0..80')
   i,j,v=e
   if (i,j)<=last:raise ValueError('entries must be strictly lexicographically sorted')
   q=rational(v)
   if q==0:raise ValueError('sparse entries must be nonzero')
   X[i,j]=q;last=(i,j)
  L=load_L();diag=[X.get((i,i),Q(0))for i in range(81)];Y={}
  for i in range(81):
   a=sum(L[i][j]*diag[j]for j in range(81))
   if a:Y[i,i]=a
  for (i,j),a in X.items():
   if i!=j:Y[i,j]=(L[i][i]+L[j][j])*a/2
  assert sum(Y.get((i,i),Q(0))for i in range(81))==0
  return {'schema':'Theory408MatrixJumpResponse-v1','status':'checked-instance','entries':[[i,j,str(a)]for(i,j),a in sorted(Y.items())],'automatic_promotions':0,'source_pin':{'path':str(P.relative_to(ROOT)),'sha256':SHA},'native_composable':False,'smooth_geometric_realization':False,'algebra':'M81 inside B(L2(mu)); no M81 embedding into commutative L-infinity(mu)'}
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:return {'schema':'Theory408MatrixJumpResponse-v1','status':'rejected','guard':str(e),'automatic_promotions':0}
if __name__=='__main__':
 if len(sys.argv)!=2:raise SystemExit('usage: matrix_jump_v1.py request.json')
 try:out=check(json.loads(Path(sys.argv[1]).read_text()))
 except(ValueError,OSError):out={'status':'rejected','guard':'invalid JSON or input file','automatic_promotions':0}
 print(json.dumps(out,indent=2));raise SystemExit(0 if out['status']=='checked-instance'else 2)
