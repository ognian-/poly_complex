from sage.all import *
from pathlib import Path
from itertools import combinations_with_replacement,product
import json,time,importlib.util
D=Path(__file__).parent;start=time.monotonic();out={}
# Same-W is reconstructed on the actual v^2=(u^3+1)(u^3+9) function field.
K=NumberField(PolynomialRing(QQ,'c').gen()**3-3,'c');c=K.gen()
F=FunctionField(K,'u');u=F.gen();P=PolynomialRing(F,'v');v=P.gen();C=F.extension(v*v-(u**3+1)*(u**3+9),'v');v=C.gen();u=C(u)
T=u/c+c/u;Z=v*(u+c)/(c*c*u*u);x=(u**3+5+v)/2
assert Z*Z==(T+2)*(T**3-3*T+QQ(10)/3)
xb=4*(x-1)/(x-4)
S=QQ(3)/2*T**3+QQ(3)/2*T*Z-QQ(9)/2*T-QQ(3)/2*Z+5
N=(54*T*T*Z+54*T*Z+54*Z*Z-36*T-108*Z-72)/(9*T+18)
assert S==x+xb and N==x*xb
B=PolynomialRing(QQ,names=('n','tau','t','S','N'));n,tau,t,ss,nn=B.gens();J=B.ideal(n*n-nn,tau*tau-ss-2*n)
assert ((t*t-tau*t+n)*(t*t+tau*t+n)-(t**4-ss*t*t+nn)).reduce(J)==0
assert (t*(tau-t)-n).reduce(B.ideal(t*t-tau*t+n))==0
out['same_W']=dict(actual_function_field_trace_norm=True,exact_factor_and_reciprocal=True,missing='Global Cech cover, excluded T=-2/n*tau=0 charts, nonfree stalks and d2/semiregularity')
# Independent symbolic Jacobiator with a variable g proves the four samples.
B=PolynomialRing(ZZ,'g');g=B.gen();H=matrix(B,[[1,0],[0,-1]]);E=matrix(B,[[0,1],[0,0]]);F0=matrix(B,[[0,0],[1,0]]);T0=matrix(B,[[1,g],[0,1]]);P0=matrix(B,[[1,0],[0,0]])
def ad(A):return T0*A*T0.inverse()
def br(A,B):
 C0=A*B-B*ad(A);return C0-C0.trace()*P0
jac=br(H,br(E,F0))-br(E,br(H,F0))-br(H*E-E*H,F0)
assert jac==-2*g*E
out['moment']=dict(symbolic_Jacobiator='-2g E12',valid_for_every_nonzero_g_over_Z=True,higher_operations_not_constructed=True)
# The actual selected mixed equations at a fresh residue place; no full old GB replay.
Q=PolynomialRing(QQ,'z');z=Q.gen();K0=NumberField(z*z+z+1,'z');Q1=PolynomialRing(K0,'c');K1=K0.extension(Q1.gen()**3-3,'c')
R=PolynomialRing(K1,16,'X');X=R.gens();rec=json.load(open('campaign-code/theory420/geometry/mixed-minimal-output-v1.json'));eq=list(map(R,rec['equations']))
chosen_place=None
for pp in prime_range(107,400):
 if pp%3!=1:continue
 zr=[z for z in range(2,pp) if (z*z+z+1)%pp==0];cr=[c for c in range(pp) if c**3%pp==3]
 if zr and cr:chosen_place=(pp,zr[-1],cr[-1]);break
pp,zr,cr=chosen_place;k=GF(pp)
def red(a):return sum(sum(k(b)*k(zr)**j for j,b in enumerate(K0(v).list()))*k(cr)**i for i,v in enumerate(K1(a).list()))
mon3=[prod(X[i] for i in inds) for inds in combinations_with_replacement(range(16),3)]
idx={m.exponents()[0]:i for i,m in enumerate(mon3)}
rows=[q*x for q in eq[:8] for x in X]+eq[8:];A=matrix(k,len(rows),len(mon3),sparse=True)
for i,f in enumerate(rows):
 for e,a in f.dict().items():A[i,idx[e]]=red(a)
assert A.nrows()==384 and A.rank()==384
assert len(eq)==264 and len(eq[:8])==8
assert 8*binomial(17,2)+256*16-(binomial(19,4)-1024)==2332
out['mixed']=dict(fresh_prime=int(pp),z_residue=int(zr),c_residue=int(cr),selected_degree3_basis_rank=384,minimal_generators=[8,256],degree4_first_syzygies=2332,explicit_Koszul_independent=28,remaining_syzygies=2304,inherited='Characteristic-zero Hilbert function and saturated full ideal generation')
# Independent changed precision6 polynomial differential reduction versus the
# public adaptive formula, whose implementation is imported without __main__.
spec=importlib.util.spec_from_file_location('fv','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
R=PolynomialRing(QQ,'x');x=R.gen()
def reduce_diff(N,k,f):
 while k:
  S=(-2*inverse_mod(f.derivative(),f)*N/(2*k-1))%f
  N=(N-(S.derivative()*f-QQ(2*k-1)/2*S*f.derivative()))//f;k-=1
 while N.degree()>=f.degree()-1:
  j=N.degree()-f.degree()+1;coeff=N.leading_coefficient()/(j+QQ(f.degree())/2)
  N-=coeff*(j*x**(j-1)*f+x**j*f.derivative()/2) if j else coeff*f.derivative()/2
 return N
fv=[]
for genus in [2,3]:
 degree=2*genus+1;f=x**degree-1;M=matrix(QQ,2*genus);basis=matrix(QQ,2*genus)
 for i in range(genus):basis[i,i]=1
 for j in range(1,genus+1):basis[degree-j-1,genus+j-1]=QQ(degree-2*j)/2
 for i in range(2*genus):
  poly=sum((reduce_diff(3**(k+1)*binomial(QQ(-1)/2,k)*x**(3*i+2+degree*k),2*k+1,f) for k in range(18)),R(0))
  M[:,i]=vector(QQ,[poly[j] for j in range(2*genus)]).column()
 result=mod.compute(genus,6)
 assert (basis.inverse()*M*basis).change_ring(Zmod(729))==matrix(Zmod(729),result['F'])
 assert matrix(Zmod(729),mod.compute(genus,9)['F'])==matrix(Zmod(729),result['F'])
 fv.append(dict(genus=genus,independent_polynomial_modulus=729,adaptive_precision9_compatible=True))
bad=[]
for req in [dict(genus=2,precision=True),dict(genus=2,prime=5),dict(genus=3,basis='new-gauge')]:
 try:mod.compute(**req);raise AssertionError('hostile accepted')
 except ValueError:bad.append(req)
out['adaptive_FV']=dict(rows=fv,hostile_rejections=bad,tail='The proved k-2floor(log3(4k+1)) bound is >k/3 for k>=18, so N=max(18,3m) works for every positive m; implementation cap32 remains a resource guard.')
out.update(schema='Theory420IndependentGeometryChangedChecks-v1',automatic_promotions=0,seconds=time.monotonic()-start)
(D/'geometry-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
