"""Full length-two p=2 Witt complex on F4[e]/e^10, relative to W(F4)."""
from pathlib import Path
import json
from sage.all import GF,PolynomialRing,matrix,ZZ
D=Path(__file__).parent;F=GF(4,'a');aa=F.gen();P=PolynomialRing(F,'e');R=P.quotient(P.gen()**10,'e');e=R.gen()
# Coefficients in W2(F4)=Z4[A]/(A²+A+1); maps A to Teich(a).
def ca(a,b):return ((a[0]+b[0])%4,(a[1]+b[1])%4)
def cm(a,b):return ((a[0]*b[0]-a[1]*b[1])%4,(a[0]*b[1]+a[1]*b[0]-a[1]*b[1])%4)
def cs(n,a):return(n*a[0]%4,n*a[1]%4)
z=(0,0);one=(1,0);ac=(0,1)
# Ring basis t^0..t^9, v*t^0..v*t^4. Form basis t^0..t^9 dt,t^0..t^4 dv.
modR=[4]*5+[2]*10;modO=[4]*4+[2]*11
def norm(x,mods):return tuple((a%q,b%q)for(a,b),q in zip(x,mods))
def base(i,coef=one):r=[z]*15;r[i]=coef;return norm(r,modR)
def plus(x,y,mods=modR):return norm([ca(a,b)for a,b in zip(x,y)],mods)
def scale(x,n,mods=modR):return norm([cs(n,a)for a in x],mods)
def prod(x,y,form=False):
 out=[z]*15
 for i,a in enumerate(x):
  for j,b in enumerate(y):
   c=cm(a,b)
   if c==z:continue
   if i<10 and j<10:
    k=i+j
    if k<10:out[k]=ca(out[k],c)
   elif i<10 and j>=10:
    k=i+j-10
    if k<5:out[10+k]=ca(out[10+k],c)
   elif i>=10 and j<10:
    if not form:
     k=i-10+j
     if k<5:out[10+k]=ca(out[10+k],c)
   elif form:
    k=i+j-20
    if k<4:out[k]=ca(out[k],cs(2,c))
 return norm(out,modO if form else modR)
def deriv(x):
 out=[z]*15
 for i in range(1,10):out[i-1]=ca(out[i-1],cs(i,x[i]))
 for i in range(5):out[10+i]=x[10+i]
 return norm(out,modO)
ZERO=base(0,z);ONE=base(0);T=base(1);V=base(10)
def pw(x,n):
 out=ONE
 for _ in range(n):out=prod(out,x)
 return out
def res(x,form=False):return sum((F(a%2)+F(b%2)*aa)*e**i for i,(a,b)in enumerate(x[:10]))
def frob(x,form=False):
 if not form:return res(x)**2
 return sum((F(a%2)+F(b%2)*aa)**2*e**(2*i+1)for i,(a,b)in enumerate(x[:10]))+sum((F(a%2)+F(b%2)*aa)**2*e**(2*i)for i,(a,b)in enumerate(x[10:]))
def cc(c):
 p=c.polynomial();return(int(p[0]),int(p[1]))
def versch(r,form=False):
 out=[z]*15
 for j,c in enumerate(r.list()):
  root=c**2
  if form:
   if j%2 and (j-1)//2<4:out[(j-1)//2]=ca(out[(j-1)//2],cs(2,cc(root)))
  elif j%2:out[10+j//2]=ca(out[10+j//2],cc(root))
  else:out[j//2]=ca(out[j//2],cs(2,cc(root)))
 return norm(out,modO if form else modR)
def dr(r):return R(r.lift().derivative())
# Check defining coefficient and differential relations, module associativity and complete generator Witt identities.
rb=[base(i,c)for i in range(15)for c in[one,ac]];ob=[norm(base(i,c),modO)for i in range(15)for c in[one,ac]]
count=0
for x in rb:
 assert res(deriv(x),True)==dr(res(x))
 assert frob(deriv(x),True)*2==dr(frob(x))
 for y in rb:
  assert deriv(prod(x,y))==plus(prod(x,deriv(y),True),prod(y,deriv(x),True),modO)
  for w in ob[:6]:assert prod(prod(x,y),w,True)==prod(x,prod(y,w,True),True)
  count+=1
low=[c*e**i for i in range(10)for c in[F.one(),aa]]
for a in low:
 assert frob(versch(a))==2*a
 assert frob(deriv(versch(a)),True)==dr(a)
 assert versch(dr(a),True)==scale(deriv(versch(a)),2,modO)
 for x in rb:
  assert versch(a*frob(x))==prod(versch(a),x)
 for w in ob:
  assert versch(a*frob(w,True),True)==prod(versch(a),w,True)
# Exact Witt coordinates of ring coefficients, to construct the actual Teichmuller critical unit.
wa=lambda x,y:(x[0]+y[0],x[1]+y[1]+x[0]*y[0]);wm=lambda x,y:(x[0]*y[0],x[0]**2*y[1]+y[0]**2*x[1])
def wpower(x,n):
 a=(R.one(),R.zero())
 for _ in range(n):a=wm(a,x)
 return a
def wr(x):
 a=(R.zero(),R.zero())
 for i,(c,d)in enumerate(x):
  mon=wpower((e,R.zero()),i if i<10 else i-10)
  if i>=10:mon=wm(mon,(R.zero(),e))
  for n,b in[(c,(R.one(),R.zero())),(d,(R(aa),R.zero()))]:
   for _ in range(n):a=wa(a,wm(b,mon))
 return a
u=1+e+aa*e**2+e**4;U=plus(plus(plus(ONE,T),base(2,ac)),base(4));a,b=wr(U);assert a==u
U=plus(U,versch(b));assert wr(U)==(u,0)
v=plus(U,scale(ONE,-1));Ui=ZERO
for n in range(20):Ui=plus(Ui,scale(pw(v,n),(-1)**n))
assert prod(U,Ui)==ONE
omega=prod(Ui,deriv(U),True);assert res(omega,True)==dr(u)/u and frob(omega,True)==dr(u)/u
# Exactness obstruction at length1: derivative image has only even e exponents.
w1=res(omega,True);odd=[(i,str(c))for i,c in enumerate(w1.list())if i%2 and c];assert odd
# Full additive de Rham differential as a 30x30 integral presentation, then H1=coker(d).
rels=matrix.diagonal(ZZ,[m for q in modO for m in[q,q]]);dm=matrix(ZZ,30,30,lambda i,j:deriv(rb[j])[i//2][i%2]);sn=dm.augment(rels).smith_form()[0];h1=[abs(int(a))for a in sn.diagonal()if abs(a)>1]
o=dict(schema='Theory393FullWitt2Complex-v1',tests=[48],base='W2(F4); relative differential equals absolute differential here because finite etale constants have zero differential',coefficient_presentation='W2(F4)[t,v]/(t^10,2t^5,t^5v,2v,v^2), t=[e],v=V(e)',one_form_presentation='Generated dt,dv; 2dv=0, vdt=0, vdv=2dt, t^5dv=0,2t^4dt=0; all degree>=2 forms zero.',coefficient_additive_moduli=modR,form_additive_moduli=modO,differential_matrix=list(map(list,dm.rows())),H1_additive_smith=h1,critical_unit=[[int(a),int(b)]for a,b in U],critical_dlog=[[int(a),int(b)]for a,b in omega],restriction=str(w1),nonexact_odd_restriction=odd,F_dlog_equals_restriction=True,checks=count,full_Witt_relations_checked=True,filtration='The operative filtration is computed in witt-multiplicative-filtration-v1.json: Fil^mOmega0=I_m and Fil^mOmega1=sum_(i+j>=m)I_i dI_j, with higher forms zero. The earlier shifted e-adic expression is not used or claimed equal to this filtration or to Nygaard.',hostile='The ordinary-Kahler presentation without vdv=2dt fails the Witt projection formula V(e F(dv))=V(e)dv. Substitution F=d_absolute_Frobenius would incorrectly give F(dv)=0 instead of de.',authority='Explicit finite presented Witt-complex candidate with full axioms and initial-presentation proof in derivations; root independent adjudication required.',automatic_promotions=0)
(D/'full-witt2-complex-v1.json').write_text(json.dumps(o,indent=2,sort_keys=True,default=int)+'\n');print('full Witt2 checked',count,'H1',h1,'restriction',w1)
