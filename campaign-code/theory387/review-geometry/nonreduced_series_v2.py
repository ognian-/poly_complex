"""Bounded exact implicit-series checker on F4[e]/e^n, with literal target guards."""
from sage.all import *
from pathlib import Path
import json,sys

def execute(d):
 required={'schema','nilpotency','order','constant','forcing'}
 if type(d)is not dict or set(d)!=required or d['schema']!='Theory387NonreducedSeriesInput-v1':raise ValueError('Exact input schema required')
 n,N,c=d['nilpotency'],d['order'],d['constant']
 if any(type(v)is not int for v in(n,N,c))or not 2<=n<=5 or not 1<=N<=40 or c not in(0,1):raise ValueError('Require literal n2..5,order1..40,constant0or1')
 f=d['forcing']
 if type(f)is not list or any(type(r)is not list or len(r)!=3 or any(type(v)is not int for v in r)or not 1<=r[0]<=N or not 0<=r[1]<n or not 0<=r[2]<=3 for r in f):raise ValueError('Forcing triples [Xdegree,epsilondegree,F4code]')
 if len({tuple(r[:2])for r in f})!=len(f):raise ValueError('Duplicate forcing address')
 A=PolynomialRing(GF(2),'a');F=GF(4,'a',modulus=A.gen()**2+A.gen()+1);a=F.gen();T=PolynomialRing(F,'e');B=T.quotient(T.gen()**n,'e');e=B.gen();S=PowerSeriesRing(B,'X',default_prec=N+1);X=S.gen()
 code=lambda j:F(j%2)+F(j//2)*a
 forcing=sum(code(v)*e**j*X**i for i,j,v in f)+O(X**(N+1));Y=S(c)
 derivative=F(1)+F(3)*F(c)**2
 if derivative==0:
  residual=forcing-(Y+Y**3)
  # First coefficient obstruction is decisive when nonzero.
  return dict(status='guard-rejected',reason='Nonunit derivative at declared constant; no implicit inversion',derivative='0',first_forcing_coefficient=str(residual[1]),linear_obstruction=bool(residual[1]),automatic_promotions=0)
 for k in range(1,N+1):Y+=((forcing-Y-Y**3)[k]/B(derivative))*X**k
 assert (Y+Y**3-forcing).valuation()>=N+1
 return dict(status='checked',coefficient_ring=f'F2[a,e]/(a^2+a+1,e^{n})',order=N,coefficients=[str(Y[i])for i in range(N+1)],residual_zero_through=N,unique_lift=True,derivative_unit=True,native_EML_operation=False,crystalline_identification=False,automatic_promotions=0)

def reject_duplicates(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('Duplicate JSON key: '+k)
  d[k]=v
 return d
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('Require one input file')
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>10000:raise ValueError('Input exceeds10000 bytes')
  out=execute(json.loads(raw,object_pairs_hook=reject_duplicates))
  print(json.dumps(out,indent=2));sys.exit(0 if out['status']=='checked' else 2)
 except (ValueError,TypeError,AssertionError,IndexError,OSError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
