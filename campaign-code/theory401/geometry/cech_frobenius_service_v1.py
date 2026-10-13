"""Bounded exact rational evaluation of the proved original C11 Frobenius series."""
import json,sys,math
from fractions import Fraction as Q
SCHEMA='Theory401OriginalCechFrobeniusRequest-v1'
def reject(s): return {'status':'guard-rejected','reason':s,'automatic_promotions':0,'native_ports':0}
def run(req):
 if type(req) is not dict or set(req)!={'schema','receiver','precision'}:return reject('Exact schema,receiver,precision keys required')
 if req['schema']!=SCHEMA or req['receiver']!='C11-Z3-original-Theory396-Cech':return reject('Only the fixed original C11/Z3 marked receiver is implemented')
 p=req['precision']
 if type(p) is not int or not 4<=p<=64:return reject('Precision must be an integer in4..64')
 N=p+32;L=0
 while 3**L<30*(N+2):L+=1
 bound=N+1-2*L-2
 assert bound>=p+3
 weights=[1,2,3,4,5,10,9,8,7,6];scales=[Q(1)]*5+[Q(9,2),Q(7,2),Q(5,2),Q(3,2),Q(1,2)];out=[];mod=3**p
 def residue(v):
  if v.denominator%3==0:raise ArithmeticError('Certified integral coefficient guard failed')
  return (v.numerator%mod)*pow(v.denominator,-1,mod)%mod
 for j,w in enumerate(weights):
  r=3*w%11;s=Q(0)
  for n in range(N):
   a=3*w+11*n;m=2*n+1;v=Q(3**(n+1)*(-1)**n*math.comb(2*n,n),4**n)
   for k in range(1,m+1):v*=Q(2*a-11*(2*k-1),11*(2*k-1))
   for k in range((a-r)//11):v*=Q(2*(r+11*k),2*(r+11*k)+11)
   s+=v
  i=weights.index(r);value=s*scales[j]/scales[i];out.append({'column':j,'row':i,'F_residue':residue(value),'V_reverse_residue':residue(3/value)})
 F=[[0]*10 for _ in range(10)];V=[[0]*10 for _ in range(10)]
 for r in out:F[r['row']][r['column']]=r['F_residue'];V[r['column']][r['row']]=r['V_reverse_residue']
 J=[[0]*10 for _ in range(10)]
 for i in range(5):J[i][i+5]=-2;J[i+5][i]=2
 for i in range(10):
  for j in range(10):
   assert (sum(F[k][i]*J[k][l]*F[l][j]for k in range(10)for l in range(10))-3*J[i][j])%mod==0
   assert (sum(F[i][k]*V[k][j]for k in range(10))-3*int(i==j))%mod==0
 return {'status':'checked','receiver':req['receiver'],'precision':p,'modulus':str(mod),'series_terms':N,'F_tail_valuation_at_least':bound,'V_tail_valuation_at_least':bound-1,'sparse_entries':out,'cup_and_FV_checked':True,'authority':'Finite certified residues of the written actual all-precision Frobenius construction; no physical-state/derived-fibre adapter or native composition','automatic_promotions':0,'native_ports':0}
def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('Duplicate JSON key')
  d[k]=v
 return d
if __name__=='__main__':
 try:
  if len(sys.argv)>2:raise ValueError('One request file or stdin only')
  if len(sys.argv)==2:
   with open(sys.argv[1],'rb')as f:b=f.read(2049)
  else:b=sys.stdin.buffer.read(2049)
  if len(b)>2048:raise ValueError('Request exceeds2048bytes')
  req=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
  result=run(req)
 except (ValueError,TypeError,KeyError,UnicodeError,ArithmeticError)as e:result=reject(str(e))
 print(json.dumps(result,sort_keys=True))
