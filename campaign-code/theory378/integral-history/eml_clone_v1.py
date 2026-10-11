"""Symbolic guarded recovery macros for subtraction-based Stachowiak operators."""
from pathlib import Path
import json
from fractions import Fraction as Q
O=Path(__file__).resolve().parent
# Formal semantics normalizer: f/finverse cancellation requires actual global inverse pair.
def F(x):return ('f',x)
def G(x):
 return x[1]if isinstance(x,tuple)and x[0]=='f' else ('g',x)
def sub(x,y):
 if x==y:return ('zero',)
 if y==('zero',):return x
 return ('sub',x,y)
def normalize(x):
 if not isinstance(x,tuple):return x
 t=x[0]
 if t=='zero':return x
 if t=='c':return F(('zero',))
 if t=='f':
  y=normalize(x[1]);return normalize(y[1])if isinstance(y,tuple)and y[0]=='g' else ('f',y)
 if t=='g':
  y=normalize(x[1]);return normalize(y[1])if isinstance(y,tuple)and y[0]=='f' else ('g',y)
 if t=='sub':
  a,b=normalize(x[1]),normalize(x[2])
  if a==b:return ('zero',)
  if b==('zero',):return a
  if isinstance(b,tuple)and b[0]=='sub'and a==b[1]:return b[2]
  return ('sub',a,b)
 if t=='S':return normalize(('sub',('f',x[1]),('g',x[2])))
 raise ValueError(t)
c=('c',);S=lambda x,y:('S',x,y);fm=lambda x:S(x,c)
z=S(c,fm(fm(c)));N=lambda x:S(z,fm(x));gm=lambda x:N(S(z,x));minus=lambda x,y:S(gm(x),fm(y))
x='x';y='y'
assert normalize(z)==('zero',)
assert normalize(fm(x))==F(x)
assert normalize(gm(x))==('g',x)
assert normalize(N(x))==('sub',F(('zero',)),x)
assert normalize(minus(x,y))==('sub',x,y)
# Exact genuinely nonaffine shifted cubic realization; no numerical inverse claims.
f=lambda q:q*q*q+q+1
# Values encountered are retained algebraic values, normal forms express inverse cancellation.
controls=[]
for r,s in [(Q(-3,2),Q(2,3)),(Q(0),Q(-5,7)),(Q(4,3),Q(7,5))]:
 u=f(r);v=f(s);controls.append(dict(r=str(r),s=str(s),x=str(u),y=str(v),c=1,computed_subtraction=str(u-v),inverse_x=str(r),f_global_derivative='3x^2+1>0'))
out=dict(schema='Theory378EMLCloneRecovery-v1',domain='f:R→R bijection, M(x,y)=x−y,c=f(0); everyprimitivecallglobal',macros={'f':fm(x),'zero':z,'reflection_c_minus_x':N(x),'inverse':gm(x),'subtraction':minus(x,y)},normal_forms={k:normalize(v)for k,v in {'f':fm(x),'zero':z,'reflection':N(x),'inverse':gm(x),'subtraction':minus(x,y)}.items()},conclusion='Termclone(S,c)=termclone(subtraction,f,f_inverse,c) onR; no elementary-generating sufficiency follows.',actual_nonlinear_controls=controls,partial_image_guard='For f:R→J proper, inverse and subtraction recovery requirex∈J and everyintermediate initsactualdomain; do notassertglobalcloneequality.',complex_branch_inverse_imported=False,automatic_promotions=0)
(O/'eml-clone-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(symbolic_identities=5,changed_nonlinear_controls=3,full_generating_claim=False)))
