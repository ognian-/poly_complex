from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
out=[]
for hh,gg in [(1,1),(2,5),(1,-2),(0,1)]:
 h=QQ(hh);g=QQ(gg);Q=PolynomialRing(QQ,'r');r=Q.gen();roots=(4*g*g*r**4+16*h*g*r**3-12*g*r*r-3).roots(QQbar,multiplicities=False);rows=[]
 for rr in roots:
  b=4*rr/3;d=(4*(rr+h/g)).sqrt();e=(3*b*b+8/(3*g))/(2*d)if d else(b**3).sqrt();a=(QQ(9)*g/4)*(2*d*b-3*e)/6;c=-(QQ(9)*g/4)*d/6;rows.append((b,d,e,a,c))
 A=PolynomialRing(QQbar,'X');X=A.gen();K=A.fraction_field();P=PolynomialRing(K,'l');l=P.gen();f=QQ(9)*g/4*l**3-9*h*l**2-6*l;M=matrix(QQbar,4)
 for i,(bi,di,ei,ai,ci)in enumerate(rows):
  pol=(l+bi)**3-X**3*f
  for j,(bj,dj,ej,aj,cj)in enumerate(rows):
   if ci:
    v=-ai/ci;tr=3*cj/ci-(aj-cj*ai/ci)/ci*pol.derivative()(v)/pol(v)
   else:tr=(3*aj-cj*pol[2]/pol[3])/ai
   assert tr.numerator().degree()<=0 and tr.denominator().degree()<=0
   M[i,j]=QQbar(tr)
 print(h,g,M,flush=True);print('rank',M.rank(),'eigen',M.eigenvalues(),flush=True)
 out.append(dict(h=str(h),g=str(g),matrix=[[str(x)for x in row]for row in M.rows()],rank=M.rank(),diagonal3=all(M[i,i]==3 for i in range(4)),hermitian=M.conjugate_transpose()==M,eigenvalues=[str(x)for x in M.eigenvalues()],trace_square_identity=M*M==6*M))
(D/'cm-trace-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
