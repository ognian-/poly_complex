from sage.all import *
from pathlib import Path
from itertools import permutations,product
import json,time
D=Path(__file__).parent;start=time.monotonic();out={}
# Independent tensor Gram as one Kronecker form; geometric normalization is
# a separately reviewed written input, not supplied by this linear algebra.
K=CyclotomicField(8);ii=K.gen()**2;ww=ii*(K.gen()+K.gen()**-1);alpha=ww-2;abar=-ww-2
J=8*block_matrix(K,[[zero_matrix(K,2),identity_matrix(K,2)],[-identity_matrix(K,2),zero_matrix(K,2)]])
S=matrix(K,[[0,-QQ(1)/2],[-QQ(1)/2,0]])
form=-J.tensor_product(J).tensor_product(S)
vectors=[]
for co in [[QQ(1)/2,QQ(1)/2],[-ii/2,ii/2]]:
 v=vector(K,32)
 for i,j,k in [(1,2,1),(0,3,0),(2,1,1),(3,0,0)]:v[(i*4+j)*2+k]=(alpha if i<2 else -abar)*co[k]
 vectors.append(v)
G=matrix(K,[[v*form*w for w in vectors] for v in vectors]);assert G==192*identity_matrix(K,2)
assert 64*G==12288*identity_matrix(K,2)
candidates=[];j=matrix(QQ,[[0,-1],[1,0]])
for e,h in product([-1,1],repeat=2):
 M=8*matrix(QQ,[[e,-h],[h,e]]);assert M.transpose()*M==128*identity_matrix(QQ,2)
 assert M*j==j*M
 assert M.inverse()==matrix(QQ,[[e,h],[-h,e]])/16
 candidates.append([list(map(int,row)) for row in M])
out['octic']=dict(source_gram=[[192,0],[0,192]],target_gram=[[12288,0],[0,12288]],four_candidates=candidates,
  target_formula='v0=(epsilon C0-eta C1)/16; v1=(eta C0+epsilon C1)/16',
  dependencies='Actual geometric norm ratio2, degree16 elliptic map, graph degree6, selected four characters, surface Gram and degree64 transfer reviewed separately',
  remaining='Two oriented signs, full24 integral/Pham comparison and bad-fiber/Chow passage')
# Audit saved relative factors by exact multiplication; expensive author
# factorization/irreducibility is reviewed, not claimed reconstructed.
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators']
data=cat[49]['coefficient_field'];P=PolynomialRing(QQ,'w');w=P.gen();f=P(data['g_polynomial']);F=NumberField(f,'g');g=F.gen();T=PolynomialRing(F,'T')
rec=json.load(open('campaign-code/theory420/root/remaining-pencil-relative-output-v2.json'))
factors=[T([F(c) for c in row['coefficients']]) for row in rec['relative_factors']]
assert prod(factors)==T(f) and [a.degree() for a in factors]==[1,1,2,6,6]
out['relative_pencil']=dict(exact_product_identity=True,degrees=[1,1,2,6,6],review_depth='Factor product independently checked; irreducibility and outward retained-embedding selector reviewed from author code and receipt, not refactored',no_new_intersection_certificate=True)
# Independently enumerate actual genus2 special-fiber branch automorphisms.
k=GF(81,'a');P=PolynomialRing(k,'x');x=P.gen();pts=[(r,k(1)) for r in (x**5-1).roots(multiplicities=False)]+[(k(1),k(0))]
def point(v):return (v[0]/v[1],k(1)) if v[1] else (k(1),k(0))
base=pts[:3];group=[]
for images in permutations(pts,3):
 rows=[]
 for (u,v),(a,b) in zip(base,images):rows.append([b*u,b*v,-a*u,-a*v])
 ker=matrix(k,rows).right_kernel();assert ker.dimension()==1
 M=matrix(k,2,2,ker.basis()[0])
 if M.det() and {point(M*vector(k,p)) for p in pts}==set(pts):group.append(M)
assert len(group)==5
has3=[M for M in group if not M.is_scalar() and (M**3).is_scalar()];assert not has3
out['special_fiber_A5']=dict(reduced_automorphism_count=5,order3_count=0,method='Solve linear PGL conditions on all120 ordered images of three branch points over F81',boundary='J7/C11 counts reviewed from source algorithm and receipts, not independently rerun; arbitrary nonpolarized Jacobian endomorphisms are not excluded')
# Relative conductor group identities at arbitrary symbolic parameters.
R=PolynomialRing(QQ,names=('s','l','m','n'));s,l,m,n=R.gens();law=lambda a,b:a+b+s*a*b
assert law(law(l,m),n)==law(l,law(m,n))
assert (1+s*law(l,m))==(1+s*l)*(1+s*m)
out['conductor']=dict(symbolic_associativity=True,relative_unit_norm='a(a+s b)',smooth_kernel='Spec Q[s,l,1/(1+s l)]',boundary='a(a+s b)=0',extension_not_split=True)
out.update(schema='Theory420IndependentFiniteReview-v1',automatic_promotions=0,seconds=time.monotonic()-start)
(D/'finite-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
