"""Independent selective reconstruction of changed Theory426 mathematical inputs."""
from sage.all import *
import sympy as S
import json
from pathlib import Path

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
rows=[]
# Full octic determinant and generic response, independently assembled.
P=PolynomialRing(QQ,'a');K=NumberField(P.gen()**4+2,'a');a=K.gen()
P=PolynomialRing(K,'z');E=K.extension(P.gen()**2-a*a*P.gen()-1,'z');z=E.gen();a=E(a)
P=PolynomialRing(E,names=['x%d'%i for i in range(6)]);x=P.gens()
f=[]
for i,j,k in [(2,0,3),(5,1,4)]:
 q=x[i]**2-a*x[j]*x[k]
 g=-sum(x[i]**(2*(3-n))*(a*x[j]*x[k])**n for n in range(4))
 f.extend([q,g])
U=x[0]**4+x[3]**4;V=x[1]**4+x[4]**4
f.extend([U+z*z*V,U-z*z*V])
assert sum(f[2*i]*f[2*i+1]for i in range(3))==sum(s*y**8 for s,y in zip([1,1,-1,1,1,-1],x))
red=lambda v:P({e:c for e,c in v.dict().items()if all(n<7 for n in e)})
A=red(matrix(P,[[g.derivative(y)for y in x]for g in f]).det())
assert len(A.dict())==36 and all(red(A*g)==0 for g in f)
pull=lambda v,j:P({e:c*z**(e[j]+1)for e,c in v.dict().items()})
cols=[A,pull(A,2),pull(A,0),pull(pull(A,2),0)]
Q=PolynomialRing(E,'k').fraction_field();k=Q.gen();w=a*a;h=2*z-w
qs=x[0]**4*x[1]**4;qt=x[3]**4*x[4]**4
terms=sorted(set(e for v in cols for q in [qs,qt]for e in red(q*v).dict()))
Ms=matrix(E,[[red(qs*v).dict().get(e,0)for v in cols]for e in terms])
Mt=matrix(E,[[red(qt*v).dict().get(e,0)for v in cols]for e in terms])
M=Ms.change_ring(Q)-(1+w*k)/(1-w*k)*Mt.change_ring(Q)
assert h*h==2 and M*vector(Q,[1,1-h,k*(2-h),-k*h])==0
mon=[(4,4,5,4,4,5),(5,4,3,5,4,5),(6,4,1,6,4,5)]
term_index={tuple(e):i for i,e in enumerate(terms)}
minor=M[[term_index[e]for e in mon],[0,1,2]].det()
assert minor==2**38*a*h*k*k/(k+w/2)**3
N=E.absolute_field('u');_,toN=N.structure()
for kval in [QQ(3),QQ(-2)/3]:
 T=Ms-(1+w*kval)/(1-w*kval)*Mt
 rational=matrix(QQ,[[list(toN(T[i,j]))[l]for j in range(4)]for i in range(T.nrows())for l in range(8)])
 assert rational.rank()==4
rows.append(dict(family='octic-full-tangent',status='PASS',generic_minor=str(minor),new_rational_parameters=['3','-2/3']))

# Actual target Bockstein certificate, reconstructed directly from saved integer entries.
old=json.loads((ROOT/'campaign-code/theory425/root/octic-target-integral-output-v1.json').read_text())
cert=json.loads((ROOT/'campaign-code/theory426/root/octic-target-bockstein-output-v1.json').read_text())
C=matrix(ZZ,256,512,{(i,j):v for i,j,v in old['constraints']['sparse']})
wc=vector(ZZ,cert['nonliftable_mod2_vector']);yc=vector(GF(2),cert['mod2_obstruction_functional'])
assert all(n%2==0 for n in C*wc)
assert yc*C.change_ring(GF(2))==0 and yc*vector(GF(2),C*wc/2)==1
shift=vector(ZZ,[i*i%11-5 for i in range(512)])
assert yc*vector(GF(2),C*(wc+2*shift)/2)==1
rows.append(dict(family='target-bockstein',status='PASS',new_representative='w+2*(i^2 mod11-5)'))

# Euler telescoper independent symbolic calculation.
t,u,a,b,c=S.symbols('t u a b c')
logdu=(b-1)/u-(c-b-1)/(1-u)-a*t/(1+t*u)
g=a*u*(1-u)/(1+t*u)
lhs=t*(1+t)*a*(a+1)*u*u/(1+t*u)**2-(c+(a+b+1)*t)*a*u/(1+t*u)+a*b
assert S.factor(lhs-S.diff(g,u)-g*logdu)==0
rows.append(dict(family='selected-octic-PF',status='PASS',Euler_telescoper=True))

# Recover the local physical normal form directly from momentum, without source AST import.
r,y=S.symbols('r y',positive=True);B=S.Function('B')(r);Cfun=S.Function('C')(r)
vel=S.Matrix([B/r,-(S.diff(B,r)*y+S.diff(Cfun,r))/r])
momentum=r*vel.jacobian([r,y])*vel-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in vel])-S.Matrix([0,r-1])
curl=S.expand(S.diff(momentum[1],r)-S.diff(momentum[0],y))
assert S.Poly(curl,y).degree()==1
F=S.solve(curl.coeff(y,1),S.diff(B,r,4))[0]
G=S.solve(curl.coeff(y,0),S.diff(Cfun,r,4))[0]
assert S.factor(S.diff(curl.coeff(y,1),S.diff(B,r,4)))==1
assert S.factor(S.diff(curl.coeff(y,0),S.diff(Cfun,r,4)))==1
old=json.loads((ROOT/'campaign-code/theory426/analytic/physical-local-output-v1.json').read_text())
locals={'r':r,'B':S.Function('B'),'C':S.Function('C'),'Derivative':S.Derivative}
assert S.simplify(F-S.sympify(old['B_fourth'],locals=locals))==0
assert S.simplify(G-S.sympify(old['C_fourth'],locals=locals))==0
rows.append(dict(family='physical-local',status='PASS',independent_momentum_curl=True,B_fourth=str(F),C_fourth=str(G)))

# Gamma residue, including a fresh noninteger and further pole.
R=RealBallField(224);CC=ComplexBallField(224)
aa=QQ(9)/4;n=4;s0=-aa-n;eps=QQ(1)/10**18
beta=CC(QQ(1)/2).hypergeometric([CC(aa),CC(1-(s0+eps))],[CC(aa+1)])*CC(2)**(-aa)/aa
scaled=(CC(aa+s0+eps).gamma()*beta/(CC(aa).gamma()*CC(s0+eps).gamma())*eps).real()
coef=-prod(aa+j for j in range(n+1))/factorial(n)*sum(binomial(n,j)/(aa+j)for j in range(n+1))
res=R(coef)*(R(aa)*R.pi()).sin()/R.pi()
assert abs(scaled-res).upper()<QQ(1)/10**12
rows.append(dict(family='Gamma-source',status='PASS',new_a='9/4',new_pole_n=4,residue=str(res),scaled_check=str(scaled)))

out=dict(schema='Theory426IndependentMathReconstruction-v1',status='PASS',rows=rows,automatic_promotions=0)
(D/'reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
