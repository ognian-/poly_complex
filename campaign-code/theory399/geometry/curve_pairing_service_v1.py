"""Exact numerical detectors of actual Frobenius-polynomial curve pushforwards."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,argparse,sys
DATA_SHA='8cb14eb124857fdabc41e42d2513674c5bc0329ba5083b0e9e43bd0ca3d4d3c6'
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def forbidden(x):raise ValueError('nonfinite constant')
def trim(p):
 while p and p[-1]==0:p.pop()
 return p
def rem(a,b):
 a=list(a)
 while len(a)>=len(b) and a:
  c=a[-1]/b[-1];n=len(a)-len(b)
  for j in range(len(b)):a[n+j]-=c*b[j]
  trim(a)
 return a
def det(A):
 A=[list(map(Q,r))for r in A];d=Q(1)
 for i in range(len(A)):
  j=next((j for j in range(i,len(A))if A[j][i]),None)
  if j is None:return Q(0)
  if i!=j:A[i],A[j]=A[j],A[i];d=-d
  p=A[i][i];d*=p
  for j in range(i+1,len(A)):
   q=A[j][i]/p
   for k in range(i+1,len(A)):A[j][k]-=q*A[i][k]
 return d
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','component','coefficients','base_field'}:raise ValueError('exact schema fields required')
 if z['schema']!='Theory399FrobeniusCurveRequest-v1' or z['base_field']!='F3' or z['component']not in ['J7','J11']:raise ValueError('receiver or field guard')
 a=z['coefficients']
 if type(a)is not list or not 1<=len(a)<=5 or any(type(v)is not int or abs(v)>8 for v in a) or a[-1]==0:raise ValueError('canonical 1..5 integer coefficients bounded by8 required')
 p=Path(__file__).with_name('curve-pairing-data-v1.json');raw=p.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DATA_SHA:raise ValueError('pinned tensor data changed')
 data=json.loads(raw)['rows'][z['component']];w=list(map(Q,data['Frobenius_polynomial_low_to_high']));b=list(map(Q,a));c=w[:]
 while b:c,b=b,rem(c,b)
 if len(c)!=1:raise ValueError('endomorphism is not an isogeny on the declared Jacobian')
 n=len(w)-1;A=[]
 for j in range(n):
  r=rem([Q(0)]*j+list(map(Q,a)),w);A.append(r+[Q(0)]*(n-len(r)))
 degree=det(list(zip(*A)))
 if degree.denominator!=1 or degree<=0:raise ValueError('positive integral degree guard')
 v=[]
 for T in data['tensor']:
  x=sum((Q(T[i][j])*a[i]*a[j]for i in range(len(a))for j in range(len(a))),Q(0))
  if x.denominator!=1:raise ValueError('integral numerical pairing guard')
  v.append(int(x))
 full=[0]*40;off=data['output_block_offset'];full[off:off+len(v)]=[2*x for x in v]
 return {'schema':'Theory399FrobeniusCurveWitness-v1','status':'checked-instance','component':z['component'],'coefficients':a,'base_field':'F3','isogeny_degree':int(degree),'Jacobian_divisor_pairings':v,'quotient40_norm_divisor_pairings':full,'cycle_recipe':'phi_* i_component_* (sum a_j Frob3^j)_* [C_component], with proper multiplicity','authority':'Exact numerical detector evaluation on a written actual geometric recipe.','integral_NS_saturation':False,'Chow_class_equality_claim':False,'physical_state_map':False,'native_composable':False,'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  with Path(a.input).open('rb')as f:raw=f.read(2049)
  if len(raw)>2048:raise ValueError('request exceeds2048bytes')
  z=json.loads(raw,object_pairs_hook=unique,parse_constant=forbidden);print(json.dumps(evaluate(z),sort_keys=True));return 0
 except(ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError)as e:
  print(json.dumps({'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));return 2
if __name__=='__main__':sys.exit(main())
