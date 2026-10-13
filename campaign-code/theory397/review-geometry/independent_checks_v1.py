"""Independent receiver-local checks; does not execute or mutate the primary probes."""
from sage.all import *
from pathlib import Path
from itertools import product
import json, hashlib, gzip

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).parent
def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(a):return [[str(v) for v in r] for r in a.rows()]
out=dict(schema='Theory397IndependentGeometryChecks-v1',automatic_promotions=0)

# Check the polynomial and each compact fixed-point chart independently.
K=QuadraticField(-1,'ii');ii=K.gen()
R=PolynomialRing(K,'X,Y,U,V');X,Y,U,V=R.gens()
F=V**2-Y*prod(X-j*Y for j in range(5))+U**6
assert F(4*Y-X,Y,ii*U,-ii*V)==-F
charts=[matrix(K,[[ii,0],[0,-ii]]),matrix(K,[[-ii,0],[0,ii]]),matrix(K,[[ii,-4*ii],[0,-ii]])]
assert all(a.det()==1 and a.trace()==0 and (a-1).det()!=0 and a*a==-1 for a in charts)
# g-fixed: Y!=0 gives one point, Y=0 and X!=0 gives one, U!=0 gives two.
# g^2-fixed: five affine branch roots plus those same three boundary points.
traces=[22,4-2,8-2,4-2]
mult=[sum(traces[j]*(ii**(-k*j)) for j in range(4))/4 for k in range(4)]
assert mult==[8,4,6,4]
G=matrix(QQ,6,lambda r,c: 2 if r==c==0 else 1 if r==0 or c==0 or r!=c else -2)
A=matrix(QQ,6,lambda r,c:int(r==c==0 or r>0 and c>0 and r+c==6))
assert G.det()==-81 and A.T*G*A==G and (A-1).rank()==2
assert 22-int(mult[0])+6-2==18
out['literal_K3']=dict(compact_equation_multiplier=-1,local_tangent_matrices=list(map(enc,charts)),fixed_points_g=4,fixed_points_g2=8,H2_eigen_multiplicities_1_i_minus1_minusi=list(map(int,mult)),NS_lower_bound=18,algebraic_projector_rank=12,compact_chart_exhaustion='Y != 0; Y=0,X != 0; X=Y=0,U != 0. Weighted-projective scaling retained.')

# Separate enumeration of rational matrix support orbits, without importing primary code.
def homdim(m,typem,n,typen):
 units=lambda q:[i for i in range(q) if gcd(i,q)==1]
 candidates=set(product(units(m),units(n)));answer=0;orbits=[]
 while candidates:
  a,b=next(iter(candidates));orb={(a*g%m,b*g%n) for g in units(lcm(m,n))}
  candidates-=orb;ok=all((x in typem)==(y in typen) for x,y in orb)
  answer+=len(orb)*ok;orbits.append(dict(size=len(orb),Hodge_compatible=ok))
 return dict(dimension=answer,orbits=orbits)
hs=[homdim(4,{1},n,set(phi)) for n,phi in [(3,[1]),(5,[1,2]),(15,[1,2,4,7])]]
assert [x['dimension'] for x in hs]==[0,0,0]
assert homdim(4,{1},4,{1})['dimension']==2
assert homdim(5,{1,2},5,{1,2})['dimension']==4
assert homdim(5,{1,2},15,{1,2,4,7})['dimension']==0
out['Hodge_Hom']=dict(original_Gaussian_to_CM3_CM5_CM15=hs,positive_Gaussian_self_dimension=2,changed_J5_lower_factor_dimension=4,changed_J5_primitive15_dimension=0)

# Independent Mumford arithmetic: polynomial Euclidean composition and reduction,
# without Sage's Jacobian group arithmetic used by the primary probe.
P=PolynomialRing(GF(3),'x');x=P.gen()
def add(D,E,f,g):
 u1,v1=D;u2,v2=E
 d0,a,b=u1.xgcd(u2);d,c,e=d0.xgcd(v1+v2)
 u=(u1*u2)//(d*d)
 v=((c*a*u1*v2+c*b*u2*v1+e*(v1*v2+f))//d)%u
 u=u.monic()
 while u.degree()>g:
  uu=((f-v*v)//u).monic();v=(-v)%uu;u=uu
 assert (f-v*v)%u==0
 return u,v
def mul(n,D,f,g):
 ans=(P(1),P(0));cur=D
 while n:
  if n%2:ans=add(ans,cur,f,g)
  cur=add(cur,cur,f,g);n//=2
 return ans
point_rows=[]
for r,n in [(11,67),(13,106)]:
 f=x**r-1;g=(r-1)//2;D=(x-2,P(1));zero=(P(1),P(0))
 assert mul(n,D,f,g)==zero
 assert all(mul(n//q,D,f,g)!=zero for q in prime_divisors(n))
 doubled=mul(2,D,f,g)
 point_rows.append(dict(r=r,point_order=n,double_Mumford=list(map(str,doubled)),correct_theta_multiplier=g-1))
M=matrix(ZZ,read('campaign-code/theory393/geometry/tate-chow-quotient-v1.json')['CM11_2adic_marking']['integral_zeta'])
assert M**11==1 and M!=1
D=11*identity_matrix(ZZ,10)-(2*identity_matrix(ZZ,10)-M-M.inverse())
assert D.change_ring(GF(2)).det()==1
assert gcd(4,67)==1 and gcd(5,53)==1
out['Chow_detector_correction']=dict(point_orders=point_rows,D_integral=enc(D),D_mod2_determinant=1,J11_theta_multiplier=4,C13_theta_multiplier=5,wrong_primary_multipliers=[5,6],repair='Theta detects the67part; the F243 divisor D detects all2torsion after restriction. Source CH0 injectivity supplies the upper bounds and additivity over F3.')

# A[2] zero-cycle: summing every vector of (F2)^(2g) gives zero for g>=1.
twosum=[]
for g in [1,2,5,10]:
 count=2**(2*g);coordinate_count=2**(2*g-1)
 assert coordinate_count%2==0
 twosum.append(dict(dimension=g,degree=count,each_coordinate_occurrences=coordinate_count,Albanese_sum=0))
out['finitefield_multiplication2_Chow_inverse']=dict(torsion_sums=twosum,argument='Proper finite-field abelian CH0^0 -> A(Fq) injectivity kills [A[2]]-2^(2g)[0]. The difference correspondence is the push of this zero-cycle times A under (t,x)->(x,x+t), hence zero in CH^g(AxA), not merely as a numerical action.',coefficients='Z[1/2], and hence Z5; odd-characteristic finite field',char0_transfer_claimed=False)

# Reconstruct the one-dimensional root retraction from serialized outputs.
q=read('campaign-code/theory397/root/quotient-retract-v1.json')
old=read('campaign-code/theory396/root/subdivision-quotient-v1.json')
b=matrix(QQ,old['quotient_boundary']);bc=matrix(QQ,3,3,lambda i,j:int(i==(j+1)%3)-int(i==j))
I=list(map(lambda a:matrix(QQ,a),q['quotient_embedding_1d']))
p=list(map(lambda a:matrix(QQ,a),q['quotient_retractions_1d']))
h=matrix(QQ,q['quotient_homotopy_1d'])
assert p[0]*b==bc*p[1] and b*I[1]==I[0]*bc
assert b*h==1-I[0]*p[0] and h*b==1-I[1]*p[1]
assert all(p[k]*I[k]==1 for k in [0,1])
# Euler characteristic computes top rank after truncating a product of circles.
coarse_euler=81-324+486-324
quotient_euler=256-1024+1536-1024
assert 1-4+6-coarse_euler==84 and 1-4+6-quotient_euler==259
out['quotient']=dict(one_dimensional_SDR=True,H3_original=84,H3_quotient=259,extra_top=175,geometric_strict_DGA_comparison=False)

# Retain the primary seal and exact input versions inspected.
out['input_pins']=[pin(p) for p in ['campaign-code/theory397/geometry/seal-v1.json','campaign-code/theory397/geometry/per-test-results-v1.json','campaign-code/theory397/geometry/finitefield-chow-v1.json','campaign-code/theory397/root/quotient-retract-v1.json']]
out['status']='PASS with required theta-detector correction'
HERE.joinpath('independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'])
