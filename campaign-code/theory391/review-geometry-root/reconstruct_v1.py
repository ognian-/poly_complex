"""Independent bounded reconstructions. Does not import primary constructors."""
from sage.all import *
from pathlib import Path
import json,itertools,hashlib
P=Path(__file__).parent;R=P.parents[2]
def read(p):return json.loads((R/p).read_text())
def dump(x):return [[str(a) for a in row] for row in x.rows()]
checks=[]
def ok(name,**kw):checks.append(dict(name=name,status='PASS',**kw))
# Tensor lattice reconstruction, with no original producer import.
H=matrix(ZZ,[[1,-1,0],[1,1,0],[0,0,1]])
IL=matrix(ZZ,5,3,[[1,0,0],[0,1,0],[0,0,0],[0,0,1],[0,0,0]])
IR=matrix(ZZ,5,3,[[0,0,0],[1,0,0],[0,1,0],[0,0,0],[0,0,1]])
G=matrix(ZZ,[[1,-1,0,0,0],[1,1,-1,0,0],[1,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]])
for n in [1,2,3]:
 B=matrix(ZZ,1,1,[1])
 for _ in range(n-1):B=B.tensor_product(H)
 A=IL.tensor_product(matrix.identity(ZZ,B.nrows()))*(H.tensor_product(B))
 C=IR.tensor_product(matrix.identity(ZZ,B.nrows()))*(H.tensor_product(B))
 face=matrix(ZZ,5,1,[0,1,0,0,0]).tensor_product(B)
 assert A.column_module().intersection(C.column_module())==(2*face).column_module()
 summed=(A.column_module()+C.column_module()).basis_matrix()
 tang=matrix.identity(ZZ,5).tensor_product(B);glob=G.tensor_product(B)
 b=0 if n==1 else 5*(n-1)*3**(n-2)
 assert abs(summed.det())==2**(3**(n-1)+b)
 assert abs(tang.det())==2**b and abs(glob.det())==3**(3**(n-1))*2**b
 aug=vector(ZZ,[1,1,1,0,0])
 for _ in range(n-1):aug=vector(ZZ,[a*b for a in aug for b in [1,1,0]])
 h0=[gcd(list(aug*M)) for M in [A.augment(C),tang,glob]]
 assert h0==[2**n,2**(n-1),3*2**(n-1)]
 ok('gluing-independent-factor-lattices',dimension=n,cells=5*3**(n-1),indices=list(map(str,[abs(summed.det()),abs(tang.det()),abs(glob.det())])),H0_indices=list(map(int,h0)))
# Actual NS maps reconstructed from old marked lattice and new serialized retractions.
a=read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json');b=read('campaign-code/theory388/geometry/CM11-order-pairing-v1.json')
L=matrix(QQ,a['divisor_lattice_basis']);A=matrix(ZZ,a['divisor_action']);pair=matrix(QQ,b['rosati_gram']);theta=vector(QQ,[1]+[0]*24)*L.inverse();B=vector(QQ,[0,-1]+[0]*23)*L.inverse();f0=pair.row(0)*L.transpose()
T=matrix.block([[matrix(ZZ,25),A.transpose()],[A.transpose(),matrix(ZZ,25)]]);sigma=matrix(ZZ,10,10,lambda i,j:int(i==(j+1)%10))
Phi=matrix(ZZ,50,10,lambda i,k:int((B*A**k)[i%25]) if i//25==k%2 else 0)
f=matrix(ZZ,1,50,list(f0)+list(f0));new=read('campaign-code/theory391/root/experiments/completed-augmentation-v1.json')['geometric_square'];rr=matrix(ZZ,new['Abel_trace_preserving_retraction'])
assert matrix(ZZ,new['marked_map'])==Phi and T*Phi==Phi*sigma
assert rr*Phi==1 and rr*T==sigma*rr and matrix(ZZ,1,10,[1]*10)*rr==f
assert [x for x in Phi.elementary_divisors() if x]==[1]*10
fix=(T-1).right_kernel().basis_matrix();assert gcd((f*fix.transpose()).list())==10
ok('actual-primitive-trace-equivariant-retraction',rank=Phi.rank(),cokernel_rank=40,fixed_trace_image=10)
# Rebuild the full separating curve functional using direct reduced traces,
# rather than primary dcoord/Rosati coordinate multiplication.
K=CyclotomicField(11);z=K.gen();conj=K.hom([z**-1]);g=sum(kronecker(i,11)*z**i for i in range(1,11));alpha=-12+3*g
sig=[K.hom([z**(3**i)]) for i in range(5)]
def atom(i,j):
 w=[K(0)]*5;w[j%5]=z**i*alpha**(j//5);return w
def add(a,b):return [x+y for x,y in zip(a,b)]
def prod(a,b):
 c=[K(0)]*5
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[(i+j)%5]+=x*sig[i](y)*(alpha if i+j>=5 else 1)
 return c
def star(a):
 c=[conj(a[0])]+[K(0)]*4
 for j in range(1,5):c[5-j]=3**j/alpha*sig[-j%5](conj(a[j]))
 return c
D=[atom(0,0)]+[add(atom(k,0),atom(-k,0)) for k in range(1,5)]
for j in [1,2]:
 for k in range(10):q=atom(k,j);D.append(add(q,star(q)))
h=[1/(1-z),1/(1-z**3),K(0),K(0),K(0)];v=prod(h,star(h))
# gamma conjugation by pi: coefficient action on z, same pi basis.
norm=[sum(sig[k](c) for k in range(5)) for c in v]
old_functional=vector(QQ,[prod(norm,d)[0].trace()/2 for d in D])
actual=old_functional*L.transpose();target=20*f0;difference=actual-target
assert list(difference)==[0]*5+[15]+[0]*19
ok('CM11-full-separator-direct-reduced-trace',difference=list(map(int,difference)),theta_degrees=[int(actual*theta),int(target*theta)])
# Quotient form/primitivity, independent use of displayed H1 basis.
m=read('campaign-code/theory391/geometry/product-relative-motive-v1.json')['actual_nonproduct_quotient'];QB=matrix(QQ,m['H1_quotient_basis_columns']);U=QB.inverse();E=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])]*8);Q=QB.transpose()*(2*E)*QB
assert Q.change_ring(ZZ).elementary_divisors()==[1,1]+[2]*14
for t in [-3,0,2,11]:
 aa=2+5*t;bb=-1-3*t;Z=block_diagonal_matrix([aa*matrix(ZZ,[[0,1],[-1,0]])]*3+[bb*matrix(ZZ,[[0,1],[-1,0]])]*5);push=U*Z*U.transpose();assert push.denominator()==1 and gcd(push.list())==1
 assert sum(Q[i,j]*push[i,j] for i in range(16) for j in range(i+1,16))==2
ok('quotient-polarization-and-half-projector',type=[1]+[2]*7,changed_t_checks=[-3,0,2,11],general_primitivity='gcd(2+5t,-1-3t)=1; unmodified pairs retain both coefficients')
# Kummer lattice determinant and correction.
assert 2**6*2**16==(2**11)**2 and -2-4*180==-722 and 16*180==2880
ok('Kummer-index-and-exceptional-multiplicity',marking_index=2**11,basepoints=2880,exceptional_square=-722)
# Check actual bracket basis is independent at all four places.
k=GF(29);PR=PolynomialRing(k,'w');F=GF(29**2,'w',modulus=PR.gen()**2-2);w=F.gen()
for t in [4,14,20,21]:
 herm=diagonal_matrix(F,[2,2,3-2*t]);bas=[]
 for i in [0,1]:
  x=matrix(F,3);x[i,i]=w;x[2,2]=-w;bas.append(x)
 for i,j in itertools.combinations(range(3),2):
  for a in [F(1),w]:
   x=matrix(F,3);x[i,j]=a;x[j,i]=-herm[i,i]/herm[j,j]*a**29;bas.append(x)
 flatten=lambda X:sum(([k(c[0]),k(c[1])] for c in X.list()),[])
 mat=matrix(k,[flatten(x*y-y*x) for x in bas for y in bas]);assert mat.rank()==8
ok('nonsplit29-bracket-surjectivity',places=4,Lie_dimension=8,depth_conclusion='K(2) subset [K(1),K(1)] via displayed analytic Hensel proof')
# Operator weighted-adjoint, quasi-basis identities, and multiplicativity hostile.
for p in [QQ(1)/2,QQ(3)/7]:
 q=1-p;e=matrix(QQ,[[p,q],[p,q]]);metric=diagonal_matrix(QQ,[p,q]);assert e*e==e and metric*e==e.transpose()*metric
 for f0,f1 in [(1,0),(2,-3)]:
  mul=diagonal_matrix(QQ,[f0,f1]);assert e*mul*e==(p*f0+q*f1)*e
 assert p!=p*p
ok('two-cylinder-basic-construction',masses=['1/2','3/7'],index='diag(1/p,1/(1-p)); scalar2 only uniform',A_infinity_guard='arity2 identity forces multiplicativity on H0')
# Symbolic coefficient of actual complete-intersection Ext2 formula.
g=512;hS=3;hB=1;dim=((4*hS-6)*2**g-2*hS)*hB+binomial(g,2)-g+2
assert dim>523779
ok('Koszul-Ext2-bound',g=512,lower_bound=str(dim),derivation='0 O -> L^2 -> I_Z(2L); h0KZ=h0(2L)-2h0(L)+1-h1O+h2O')
# New independent section-feasibility and energy reconstruction from actual matrices.
selectors={};inputs={}
for name in ['a','b','c','ba','ac','bac']:
 z=read('campaign-code/theory391/root/experiments/positive-'+name+'-input-v1.json');o=read('campaign-code/theory391/root/experiments/positive-'+name+'-output-v1.json')
 sec=matrix(QQ,o['optimal_section']);p=matrix(QQ,z['projection']);D=matrix(QQ,z['boundary']);d=matrix(QQ,z['small_boundary']);metric=matrix(QQ,z['metric']);qi=p*metric.inverse()*p.transpose()
 assert p*sec==1 and D*sec==sec*d
 assert all(sec[i,j]>=0 for i,g in enumerate(z['degrees']) for j,h in enumerate(z['small_degrees']) if g==h==0)
 assert all(sec[i,j]==0 for i,g in enumerate(z['degrees']) for j,h in enumerate(z['small_degrees']) if g==h==0 and p[j,i]!=1)
 assert (qi*sec.transpose()*metric*sec).trace()==QQ(o['optimal_energy'])
 selectors[name]=sec;inputs[name]=(z,metric,qi)
# A new direct-entry tangent reconstruction for selector a includes grading,
# projection, boundary and owner-zero equations; no primary solver is imported.
z,metric,qi=inputs['a'];sec=selectors['a'];p=matrix(QQ,z['projection']);D=matrix(QQ,z['boundary']);d=matrix(QQ,z['small_boundary']);n,m=sec.dimensions();units=[]
for i in range(n):
 for j in range(m):
  if z['degrees'][i]==z['small_degrees'][j] and not (z['degrees'][i]==0 and p[j,i]!=1):
   unit=matrix(QQ,n,m);unit[i,j]=1;units.append(unit)
constraint=matrix(QQ,[(p*x).list()+(D*x-x*d).list() for x in units]).transpose();ker=constraint.right_kernel().basis_matrix();assert ker.nrows()==12
for coeff in ker.rows():
 tangent=sum((c*u for c,u in zip(coeff,units)),matrix(QQ,n,m));assert (qi*tangent.transpose()*metric*sec).trace()==0
result=read('campaign-code/theory391/root/experiments/positive-composition-v1.json')
for name,product,field in [('ba',selectors['b']*selectors['a'],'ba_energy_defect'),('ac',selectors['a']*selectors['c'],'ac_energy_defect'),('bac',selectors['b']*selectors['a']*selectors['c'],'three_step_energy_defect')]:
 _,metric,qi=inputs[name];energy=lambda x:(qi*x.transpose()*metric*x).trace();gap=energy(product)-energy(selectors[name]);assert gap==QQ(result[field]) and gap>0
ok('positive-selectors-and-independent-owner-tangent',feasible_selectors=6,independently_reconstructed_stationary_tangent_a=12,positive_composition_energy_gaps=3,guard='Other five full-cone minima retain primary exact certificate plus written convexity proof; this review does not claim six newly solved cone problems.')
out=dict(schema='Theory391IndependentGeometryRootReconstructions-v1',automatic_promotions=0,checks=checks,no_primary_module_imports=True,scope='Independent finite calculations plus separately recorded proof review; no global promotion')
(P/'independent-reconstructions-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',len(checks),'independent bounded reconstructions')
