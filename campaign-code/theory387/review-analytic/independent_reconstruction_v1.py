"""Independent exact/spectral reconstruction; does not call primary analytic checkers."""
from pathlib import Path
from sage.all import *
import json,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];R=RealIntervalField(384)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
report={'schema':'Theory387IndependentAnalyticReconstruction-v1','automatic_promotions':0,'formal_verification':False}
# Spectral-projector matrix logarithms, independent of the primary Mercator expansion.
def entropy_triangle(weights,e):
 sig=vector(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);rho=diagonal_matrix(sig)
 for (i,j),w in zip([(0,1),(1,2),(0,2)],weights):rho[i,j]=rho[j,i]=QQ(e)*w
 eig=rho.charpoly().roots(AA,multiplicities=False);assert len(eig)==3 and min(eig)>0
 siglog=sum(R(s)*R(s).log()for s in sig);D=sum(R(l)*R(l).log()for l in eig)-siglog;cross=R(0)
 for l in eig:
  proj=identity_matrix(AA,3)
  for m in eig:
   if l!=m:proj=proj*(rho.change_ring(AA)-m*identity_matrix(AA,3))/(l-m)
  cross+=R(sum(AA(sig[i])*proj[i,i]for i in range(3)))*R(l).log()
 J=siglog-cross;assert D.lower()>0
 return {'weights':list(map(str,weights)),'amplitude':str(e),'charpoly':str(rho.charpoly()),'D':enc(D),'J':enc(J),'ratio':enc(1+J/D)}
report['triangles']=[entropy_triangle([1,2,1],QQ(1)/576),entropy_triangle([1,2,-1],QQ(1)/576),entropy_triangle([3,1,2],QQ(1)/768)]
assert R(*map(QQ,report['triangles'][0]['ratio'])).upper()<2
# Literal object tensor from the complex phases, not the saved root matrix.
K=QuadraticField(-1,'ii');ii=K.gen();v=vector(K,[-1,-ii,1])/(64-ii)
H=identity_matrix(QQ,3)+matrix(QQ,3,3,lambda i,j:QQ((v[i]*v[j].conjugate()+v[j]*v[i].conjugate())/2))
assert H.inverse()[0,2]==QQ(1)/4099
s,p,q=var('s p q');Ys=vector([s*p,s*q,s*(1-p-q)]);Jac=matrix([[f.diff(x)for x in [s,p,q]]for f in Ys]);assert Jac.det().simplify_full()==s*s
report['literal_metric']={'H':[[str(z)for z in row]for row in H.rows()],'determinant':str(H.det()),'cross_inverse':str(H.inverse()[0,2]),'mass_Jacobian':str(Jac.det().simplify_full()),'source_cross_carre':0,'target_cross_carre':enc(9/(4*R.pi()**2*4099)),'event_mass':'12/49','density_theta':27,'native_source_map':False}
# General exact determinant of the fixed-support chart; independent rational proof.
F=PolynomialRing(QQ,'s1,s2,s3,c1,c2');s1,s2,s3,c1,c2=F.gens();QF=F.fraction_field()
def row(c):return [QF(si-s3)/((1+c*si)*(1+c*s3))for si in [s1,s2]]
V=matrix(QF,[row(c1),row(c2)]);formula=QF((s1-s3)*(s2-s3)*(s1-s2)*(c2-c1))/prod(1+c*si for c in [c1,c2]for si in [s1,s2,s3]);assert V.det()==formula
report['fixed_support_KSD']={'two_row_determinant':str(formula.factor()),'general_guard':'three distinct positive supports and two distinct positive dampings; retained positive true law Laplace factors','conclusion':'strictly positive Hessian and unique weight minimum on the fixed-support simplex; no unrestricted or moving-support identifiability','Cauchy_Binet':'det(2 V^T diag(L(c)^2) V)=4 sum_{i<j} L(ci)^2 L(cj)^2 det(Vij)^2'}
# Uniform Witt laws derived as universal polynomials over Z, then evaluated mod3.
U=PolynomialRing(QQ,'x0,x1,x2,y0,y1,y2');x=U.gens()[:3];y=U.gens()[3:];laws={}
for opname in ['add','mul']:
 out=[]
 for j in range(3):
  gx=sum(3**i*x[i]**(3**(j-i))for i in range(j+1));gy=sum(3**i*y[i]**(3**(j-i))for i in range(j+1));num=(gx+gy if opname=='add'else gx*gy)-sum(3**i*out[i]**(3**(j-i))for i in range(j));out.append(U(num/3**j));assert all(a.denominator()==1 for a in out[-1].coefficients())
 laws[opname]=out
laws_mod={k:[f.change_ring(GF(3))for f in v]for k,v in laws.items()}
W=PolynomialRing(GF(3),'T');T=W.gen()
def op(a,b,k='add'):return tuple(W(f(*(list(a)+list(b))))for f in laws_mod[k])
one=(W(1),W(0),W(0));eta=(1+T,W(0),W(0));zero=(W(0),)*3

def pw(a,n):
 b=one
 for _ in range(n):b=op(b,a,'mul')
 return b
Z=PolynomialRing(ZZ,'z');z=Z.gen();checks=[]
for c in [2,5,7,8]:
 quotient,rem=(1+z**c+z**(2*c)).quo_rem(1+z+z*z);assert not rem
 xi=op(op(one,eta),pw(eta,2));xic=op(op(one,pw(eta,c)),pw(eta,2*c));qw=zero
 for j,a in enumerate(quotient.list()):
  for _ in range(abs(a)):qw=op(qw,tuple(sign(a)*u for u in pw(eta,j)))
 assert op(xi,qw,'mul')==xic
 phi=lambda v:tuple(u**3 for u in v)
 assert op(phi(xi),phi(qw),'mul')==phi(xic)
 checks.append({'c':c,'xi':list(map(str,xi)),'q':list(map(str,qw)),'phi_q_power3':list(map(str,pw(phi(qw),3)))})
report['universal_Witt']={'integral_universal_laws':{k:list(map(str,v))for k,v in laws.items()},'one_plus_one':list(map(str,op(one,one))),'cyclotomic_cases':checks,'transition_reason':'Universal coordinate j uses only coordinates <=j; deletion commutes with both operations and coordinate Frobenius. Pro-solid ML proof is a separate written argument.'}
# Curvature and positive Harnack/subordinator bound, independently parameterized.
C=QQ(3724)/3721;der=QQ(54)/3721+QQ(27)/2;assert der<14
assert 6*der+18*(QQ(9)/61)**2<85
psi=(-R(1)).exp()*R(QQ(7)/4).log()/2;etaD=(-3*R.pi()**2*R(C)-150).exp()/8*(1-(-R(QQ(21)/4)).exp())*(1-(1-32*psi).exp())
assert etaD.lower()>R('1.0838e-79').upper()
report['Doeblin']={'Christoffel_derivative_upper':str(der),'Ricci_entry_upper':str(6*der+18*(QQ(9)/61)**2),'Ricci_safe_lower':'-100 g','Psi1_lower':enc(psi),'eta_q7over4_tau32':enc(etaD),'receiver':'actual epsilon^3=1/64 metric, original clock, finite crossed fixed algebra retained'}
# Stop probability and Gamma recurrence; no prescribed words treated as randomness.
a=R(QQ(1)/64);p0=(-R(2)).exp()/2;J=128;eta=R(QQ(1)/2**20);M=R(2)**128;dx=2/(M*eta);bad=J*(R(3)/2*eta+2/M+(a/eta+R(1)/2)*dx+R(2)**(-250))+(1-p0)**J
report['Gamma']={'rejection_envelope_max_at':'x=2a','ideal_Mellin_identity':'Gamma(1+a+s)/Gamma(1+a)/(1+s/a)=Gamma(a+s)/Gamma(a), Re(s)>-a','finite_coupling_bad_independent_128_128_cut20':enc(bad),'external_product_law_required':True}
# Scalar log-critical lower bound: divergence is integral v^(2-p), not integrated-time UI.
report['entropy']={'mass_tail_p11over4_L20':enc(R(20)**(-R(QQ(7)/4))/R(QQ(7)/4)),'entropy_tail_p11over4_L20':enc(R(20)**(-R(QQ(3)/4))/R(QQ(3)/4)),'production_lower_bound':'c integral_L^infinity v^(2-p)dv diverges for 2<p<=3','single_time_infinity_is_not_UI_failure':True}
(P/'independent-reconstruction-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','sections':list(report),'automatic_promotions':0}))
