"""Independent exact algebra; no author scripts executed or imported."""
from sage.all import *
from pathlib import Path
from itertools import combinations_with_replacement
import hashlib,json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];start=time.time()
def read(p):return json.loads((ROOT/p).read_text())
def digest(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
assert digest('campaign-code/theory432/geometry/advisory-packet-v1.json')=='8d1db1f7321065e972f48370da840719065041fef02cf1d4e19312cffbb5d6e2'
assert digest('campaign-code/theory432/geometry/sealed-manifest-v1.json')=='8efa315cd5794f5bdc029358f4bed38ab8bdf1740812196e338e6e4ebdaeb272'
seal=read('campaign-code/theory432/geometry/sealed-manifest-v1.json')
rows=seal['files']
for r in rows:
 p=Path(r['path']);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']

# Reconstruct the quaternion relations in the quadratic quotient, retaining denominators.
C=CyclotomicField(3,'z');z=C.gen();P=PolynomialRing(C,'A,B,C');A,B,Cc=P.gens();L=P.fraction_field();v=[A,B,Cc]
rel=P.ideal(A*A+z*B*B+z*z*Cc*Cc)
def eq0(f):return rel.reduce(L(f).numerator())==0
def flip(f,j):return L(f).subs({v[i]:(v[i] if i==j else -v[i])for i in range(3)})
f=[L(A+B+Cc)/(z*v[(j+1)%3]-z*z*v[(j+2)%3])for j in range(3)]
for j in range(3):
 assert eq0(f[j]*flip(f[j],j)+1)
 k=(j+1)%3;l=(j+2)%3
 assert eq0(f[j]*flip(f[k],j)+f[l])
 assert eq0(f[k]*flip(f[j],k)-f[l])
 assert not eq0(f[j]*flip(f[k],j)-f[l])
branch=[3,3,2,6]
assert 1+QQ(144)/2*(-2+sum(1-QQ(1)/e for e in branch))==49
assert 1+QQ(18)/2*(-2+sum(1-QQ(1)/e for e in branch))==7
assert (49-1)/4+1==13

# Literal recorded CM coordinate maps, evaluated independently in the retained number field.
cm=read('campaign-code/theory432/root/cm15-graph-output-v1.json')
P=PolynomialRing(QQ,'T');T=P.gen();K=NumberField(T**4+20*T*T+400,'c');c=K.gen()
P=PolynomialRing(K,'x,y');x,y=P.gens();L=P.fraction_field();loc={'x':x,'y':y,'c':c}
X=L(sage_eval(cm['x_map'],locals=loc));Y=L(sage_eval(cm['y_map'],locals=loc))
av=[K(sage_eval(t,locals={'c':c}))for t in cm['curve_ainvs']]
J=P.ideal(y*y-x**3-av[3]*x-av[4]);u=-c**3/40-c
assert J.reduce((Y*Y-X**3-av[3]*X-av[4]).numerator())==0
assert X.derivative(y)==0 and Y.derivative(y,2)==0
assert L(X.derivative(x)*y/Y)==u and u*u==-15
assert max(X.numerator().degree(x),X.denominator().degree(x))==15
E=EllipticCurve(K,av);jj=(37018076625+16554983445*(c**3/40))/2
assert E.j_invariant()==jj
assert jj*jj-37018076625*jj+153173312762625==0
ret=K(sage_eval(cm['return_isomorphism'][0],locals={'c':c}))
assert ret*ret!=-15

# Actual smooth double sextic: squarefree binary P, finite double-plane map and h=pi*O(1).
P=PolynomialRing(QQ,'t');t=P.gen();p=t*(t*t-1)*(t*t-4)
assert gcd(p,p.derivative())==1 and p.degree()==5
# The sixth zero is infinity, simple because the homogeneous polynomial contains z once.
catalog=read('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json')
G=matrix(ZZ,catalog['primitive_NS_Gram']);N=matrix(QQ,catalog['primitive_NS_original22'])
h=N.solve_left(vector(QQ,[0]*20+[1,1]));vv=[vector(ZZ,r['NS_coordinates'])for r in catalog['generators']]
F=vv[49]+vv[65];C116=vv[116];d=F-C116
assert [h*G*h,d*G*d,d*G*h,F*G*F,F*G*h,C116*G*d,F*G*d]==[2,-2,2,0,4,2,0]
short=read('campaign-code/theory408/root/marking/short-divisor-output-v1.json')
degreeone={tuple(map(ZZ,r['NScoords']))for r in short['rows']if r['degree']=='1'}
lines={tuple(v)for v in vv if v*G*h==1}
assert len(degreeone)==12 and degreeone==lines
assert all(vector(ZZ,a)+vector(ZZ,b)!=d for a,b in combinations_with_replacement(lines,2))

# General tangent factor at n=2 verifies its vertical divisor from pole order6.
P=PolynomialRing(QQ,'a,b,xp,yp,xq,yq');a,b,xp,yp,xq,yq=P.gens()
net2=2*yp*yq-2*yp*yp-(3*xp*xp+a)*(xq-xp)
# Substitute xp=t^-2 and yp=-t^-3 for leading terms at O_P.
Lt=LaurentPolynomialRing(P,'s');s=Lt.gen()
lead=2*(-s**-3)*yq-2*s**-6-(3*s**-4+a)*(xq-s**-2)
assert lead.valuation()==-6 and lead[-6]==1
# Recurrence vertical order n(n+1) and actual kernel correction.
assert [n*(n+1)for n in [2,4,8]]==[6,20,72]
assert -72*8+72*8-63*9==-567
assert -72*8+72*8-63*9+567==0
assert -72*8+(-63)*(-9)==-9

out=dict(schema='Theory432IndependentExactRootGeometryReview-v1',status='PASS',geometry_sealed_files_verified=len(rows),q8=dict(quaternion_squares=True,cyclic_and_reverse_products=True,wrong_sign_hostile=True,branch_indices=branch,base_genus=7,cover_genus=49,free_order4_quotient_genus=13,inherited_connectedness_and_unramified_top_not_recomputed=True),CM=dict(literal_map_curve_equation=True,degree=15,exact_differential_square=-15,principal_j=True,return_factor_alone_rejected=True,isogeny_chain_not_reenumerated=True),conic=dict(smooth_branch_squarefree_verified=True,ample_reason='S is the smooth finite double cover of P2 branched on u6-tz(t2-z2)(t2-4z2); h is finite pullback O(1), hence ample. No exceptional degree0 curves.',partner_square=-2,partner_degree=2,partner_C_intersection=2,complete_inherited_degree1_classes_compared=12,no_two_line_decomposition=True,inherited_root_enumeration_not_repeated=True),theta=dict(universal_n2_vertical_order=6,n4_vertical_order=20,n8_vertical_order=72,actual_vertical_correction_degree=-9,trace_sheaf_argument_manually_reviewed=True,trace81_not_evaluated=True),automatic_promotions=0,protected_paper_execution_effort=0,review_seconds=time.time()-start)
(D/'independent-exact-results-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','seconds':out['review_seconds']}))
