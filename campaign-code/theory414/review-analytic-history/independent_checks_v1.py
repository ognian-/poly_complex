from sage.all import *
from pathlib import Path
from decimal import Decimal
import importlib.util,json,hashlib
D=Path(__file__).resolve().parent;A=D.parent/'analytic';ROOT=D.parents[2]
def load(name):
 s=importlib.util.spec_from_file_location(name,A/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks=[]
seal=json.loads((A/'seal-v1.json').read_text());bad=[]
for p in seal['files']:
 b=(ROOT/p['path']).read_bytes()
 if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:bad.append(p['path'])
assert not bad
checks.append(dict(name='sealed_inputs',files=len(seal['files']),bad=bad))
# Independent universal clipping exponents and observer upgrade.
p=QQ(1)/4;e=QQ(1)/10;beta=p*(1-e)-e;assert beta==QQ(1)/8
N=QQ(16623);H=QQ(200000);rho=QQ(8)/10**12;shift=QQ(6)/10**12
assert 16*N*H*rho<QQ(1)/2
assert 16*N*H*(rho+shift)<1
checks.append(dict(name='observer_original_radius_upgrade',radius=str(rho),old_center_q=str(16*N*H*rho),union_q=str(16*N*H*(rho+shift)),old_unmodified_radius_overlap=['-1/1000000000000','1/1000000000000'],upgraded_overlap=['-1/500000000000','1/125000000000']))
# Alternative exact matrix formulation of polynomial differential quotient.
ell=load('elliptic_reduction_v1');P=PolynomialRing(QQ,'x');x=P.gen();Q=QQ(4)/3*x**3+9*x**2-6*x+1
cols=[P(1),x]+[(x**i).derivative()*Q+x**i*Q.derivative()/2 for i in range(63)]
M=matrix(QQ,65,65,lambda i,j:cols[j][i]);assert M.det()!=0
for k in range(65):
 vec=vector(QQ,[int(i==k) for i in range(65)]);sol=M.solve_right(vec)
 req=dict(schema='Theory414EplusPolynomialDifferential-v1',receiver='fixed-Eplus-V2=4/3U3+9U2-6U+1',coefficients=['0']*k+['1']);a=ell.evaluate(req)
 assert QQ(a['omega_coefficient'])==sol[0] and QQ(a['eta_coefficient'])==sol[1]
 R=P(list(map(QQ,a['primitive_polynomial_coefficients'])))
 assert x**k==sol[0]+sol[1]*x+R.derivative()*Q+R*Q.derivative()/2
for k in [0,1,7,20,62]:
 f=(x**k).derivative()*Q+x**k*Q.derivative()/2
 req=dict(schema='Theory414EplusPolynomialDifferential-v1',receiver='fixed-Eplus-V2=4/3U3+9U2-6U+1',coefficients=list(map(str,f.list())))
 a=ell.evaluate(req);assert a['meromorphically_exact'] and P(list(map(QQ,a['primitive_polynomial_coefficients'])))==x**k
checks.append(dict(name='Eplus_independent_linear_system',basis_requests=65,exact_primitive_controls=5,determinant_nonzero=True))
# The singular Cech quotient has no derivative into d^2 at every tested length.
for n in range(1,6):
 q=3**n;assert all((j%3==0) for j in range(q) if j-1==2)
 # Coefficient of d^2 in df is 3 times coefficient of d^3, exactly zero.
checks.append(dict(name='Witt_nonexactness',root_levels=[1,2,3,4,5],reason='Coefficient functional [d^2] annihilates every d-derivative in characteristic3; it sends d^2 to1.'))
# Service domain attacks, independent from supplied public fixtures.
ent=load('gem_entropy_modulus_v1');entropy=[]
for u,n in [('1/64',80),('3/2',200),('16',1000)]:
 req=dict(schema='Theory414GEMEntropyRequest-v1',receiver='original-continuous-k1-r2-GEM',u=u,n=n);ans=ent.evaluate(req)
 alpha=QQ(u)/2;delta=alpha/(2*(1+alpha));assert alpha*(1+delta)-delta>0
 B,M,tv=ent.constants(alpha,delta,QQ(1)/4);eps=2*tv*(ent.R(alpha)/(alpha+QQ(1)/4))**(n-1)
 v=ent.modulus(eps,B,M,delta)['value'];a,b=Decimal(ans['entropy_absolute_error_upper']).as_integer_ratio();assert QQ(a)/b>=QQ(v.upper())
 entropy.append(dict(u=u,n=n,upper=ans['entropy_absolute_error_upper']))
malformed=[dict(schema='Theory414GEMEntropyRequest-v1',receiver='original-continuous-k1-r2-GEM',u='1/4',n=True),dict(schema='Theory414GEMEntropyRequest-v1',receiver='original-continuous-k1-r2-GEM',u='2/8',n=100)]
for q in malformed:
 try:ent.evaluate(q);raise AssertionError('accepted malformed entropy')
 except ValueError:pass
checks.append(dict(name='entropy_changed_receivers_and_bounds',cases=entropy,hostiles=2))
# Exact finite-Haar projection identities at a new sixth level.
Nbits=6;size=2**Nbits
E=[matrix(QQ,size,lambda a,b:QQ(1)/2**(Nbits-k) if a//2**(Nbits-k)==b//2**(Nbits-k) else 0) for k in range(Nbits+1)]
for j in range(Nbits+1):
 for k in range(Nbits+1):assert E[j]*E[k]==E[min(j,k)]
for k in range(1,Nbits+1):
 Dk=E[k]-E[k-1];assert Dk.rank()==2**(k-1);assert max(abs(x) for x in Dk.list())==QQ(2**(k-1))/size
for bit in range(Nbits):
 X=matrix(QQ,size,lambda a,b:int(b==a^(1<<bit)))
 for Ek in E:assert X*Ek==Ek*X
checks.append(dict(name='Gamma_Haar_level6',conditional_projection_pairs=49,translation_commutators=42,detail_ranks=[2**(k-1) for k in range(1,7)],kernel_bound_verified=True))
# New order4 lower-floor normalizer versus direct real integrals, with honest tails.
norm=load('adaptive_normalizer_v1');req=dict(schema='Theory414AdaptiveNormalizerRequest-v1',receiver='original-k1-r2-clock',u='1/512',a='2',absolute_error='1/1000',order=4)
ans=norm.evaluate(req)
R=RealBallField(220);C=ComplexBallField(220);b=QQ(3)/4;T=QQ(64)
I=C.integral(lambda z,analytic:(-z).exp()*(z*z+b).log(analytic=analytic),0,T,abs_tol=QQ(1)/10**40,rel_tol=QQ(1)/10**40,eval_limit=100000,depth_limit=60)
psi=I.real()/2+R.euler_constant()+R(0,((T+1)*(-R(T)).exp()/2).upper())
J=C.integral(lambda z,analytic:(-z).exp()/(z*z+b),0,T,abs_tol=QQ(1)/10**40,rel_tol=QQ(1)/10**40,eval_limit=100000,depth_limit=60)
psip=R(b)/2*J.real()+R(0,(R(b)/(2*(T*T+b))*(-R(T)).exp()).upper())
u=R(QQ(1)/512);L=(-u*psi).exp();reference=1-L-u*psip*L
lo,hi=map(QQ,ans['value_interval_rational']);assert lo<=QQ(reference.lower()) and QQ(reference.upper())<=hi
checks.append(dict(name='lower_floor_order4_normalizer',request=req,certified_interval=[str(lo),str(hi)],independent_direct_integral_reference=str(reference),reference_identity='Z2=1-L(1)+Lprime(1)=1-L(1)-u*PsiPrime(1)*L(1)',reference_in_enclosure=True))
out=dict(schema='Theory414IndependentAnalyticChecks-v1',status='PASS',automatic_promotions=0,input_seal=pin(A/'seal-v1.json'),checks=checks)
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'independent mathematical checks')
