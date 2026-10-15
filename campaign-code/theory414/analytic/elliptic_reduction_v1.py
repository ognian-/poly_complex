"""Exact polynomial second-kind reduction on the actual fixed Eplus."""
from sage.all import QQ,PolynomialRing
from pathlib import Path
import json,sys,re,hashlib
P=PolynomialRing(QQ,'U');U=P.gen();Q=QQ(4)/3*U**3+9*U**2-6*U+1
def rat(x):
 if type(x)is not str or len(x)>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical rational string required')
 a=QQ(x)
 if str(a)!=x:raise ValueError('canonical reduced rational required')
 return a
def unique(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','coefficients'} or req['schema']!='Theory414EplusPolynomialDifferential-v1' or req['receiver']!='fixed-Eplus-V2=4/3U3+9U2-6U+1':raise ValueError('strict actual Eplus polynomial request required')
 cs=req['coefficients']
 if type(cs)is not list or not 1<=len(cs)<=65:raise ValueError('one to65 polynomial coefficients required')
 cs=list(map(rat,cs))
 if len(cs)>1 and cs[-1]==0:raise ValueError('trailing zero coefficient rejected')
 inp=P(cs);f=inp;primitive=P(0);steps=[]
 while f.degree()>=2:
  n=f.degree()-2;co=f.leading_coefficient()/(QQ(4)*n/3+2);h=co*U**n
  df=h.derivative()*Q+h*Q.derivative()/2
  steps.append(dict(power=int(n),coefficient=str(co)));primitive+=h;f-=df
 assert inp==f+primitive.derivative()*Q+primitive*Q.derivative()/2
 a=f[0];b=f[1]
 return dict(schema='Theory414EplusPolynomialReductionOutput-v1',status='PASS',request=req,omega_coefficient=str(a),eta_coefficient=str(b),primitive_polynomial_coefficients=[str(primitive[i])for i in range(max(0,primitive.degree())+1)],identity='P(U)dU/V=a omega+b eta+d(R(U)V); omega=dU/V, eta=U dU/V.',division_steps=steps,exact_polynomial_identity=True,meromorphically_exact=(a==0 and b==0),exactness_justification='The actual cup(omega,eta)=3 is nonzero, so these two classes are independent. Every polynomial differential has zero residues at infinity. Its globalmeromorphic exactness is equivalent to a=b=0, with the displayed primitive when exact.',period_transport='Each of the completed two Eplus cycles has period a omega_j+b eta_j. The completed degree8 pullback and2x20labels transport this exact equality; no new cyclemarking is inferred.',scope='Fixed actual Eplus polynomial numerators degree<=64 overQ. Rational finite-pole forms, familymonodromy, original134/cup/residue comparison and cycleequations remain outside thiscontract.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  p=Path(sys.argv[1])
  if p.stat().st_size>8192:raise ValueError('oversizedrequest')
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
