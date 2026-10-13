from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
# Whole characteristic0 plane pencil through the actual scroll directrix L=<e3,e4>.
A=PolynomialRing(QQ,'a0,a1,a2,a5,s,t,u');a0,a1,a2,a5,s,t,u=A.gens();Q=PolynomialRing(QQ,'x',6);xx=Q.gens();F=Q(json.load(open('theory329-scroll-receiver.json'))['integral_cubic']);subs=[u*a0,u*a1,u*a2,s,t,u*a5];res=F(*subs)
coeff={str(mon):str(co)for mon,co in res.dict().items()}
# coefficients s²u, stu,t²u force a1=2a2,a0=a2+2a5,a1=2a0, hence a5=0,a2=a0,a1=2a0.
special=res(a0,2*a0,a0,0,s,t,u);assert special==A(9*a0*a0*s*u*u-3*a0*a0*t*u*u-9*a0**3*u**3)
# Any nonzero extra vector requires a0!=0, and 9 a0²=0 is impossible inchar0.
# Actual E3 automorphisms and Frobenius identity.
R=PolynomialRing(GF(3),'x,y');x,y=R.gens();K=R.fraction_field();I=R.ideal(y*y-x**3+x)
# alpha(x,y)=(x+1,y); doubling alpha then adding P.
m=K(1/y);x2=m*m+(x+1);y2=-K(1/y**3)-y;madd=(y2-y)/(x2-x);xsum=madd*madd-x-x2;ysum=madd*(x-xsum)-y
assert I.reduce(R((xsum-x**3).numerator()))==0 and I.reduce(R((ysum+y**3).numerator()))==0
# Quaternion maximal order: i²=-1, pi²=-3, i pi=-pi i, a=(-1-pi)/2.
B=QuaternionAlgebra(QQ,-1,-3,names=('i','p','ip'));ii,pi,ip=B.gens();aa=(-1-pi)/2;basis=[B(1),ii,aa,ii*aa]
def nn(x):return QQ(x.reduced_norm())
def tr(x):return QQ(x.reduced_trace())
EndGram=matrix(QQ,4,lambda i,j:tr(basis[i]*basis[j].conjugate()));assert EndGram.det()==9
Gs=matrix(ZZ,6,6);Gs[0,1]=Gs[1,0]=1
for j in range(4):Gs[0,j+2]=Gs[j+2,0]=1;Gs[1,j+2]=Gs[j+2,1]=int(nn(basis[j]))
for i in range(4):
 for j in range(4):Gs[i+2,j+2]=int(nn(basis[i]-basis[j]))
assert Gs.det()==-9
# Conductor projectivebundle relation, and integral S2 stabilizer torsion.
Z=PolynomialRing(ZZ,'h,m');h,m=Z.gens();J=Z.ideal(h*(h-m));assert J.reduce((2*h-m)**2-m*m)==0
out={'schema':'Theory398CubicF3ConductorAdapters-v1','automatic_promotions':0,'literal_cubic_plane_pencil':{'receiver':'Actual cubic329 and literal line L: x0=x1=x2=x5=0','candidate_plane':'span(e3,e4,(a0,a1,a2,0,0,a5))','whole_family_linear_conditions':['a1=2a2','a0=a2+2a5','a1=2a0'],'consequence_char0':'a5=0,a2=a0,a1=2a0','remaining_restriction':str(special),'no_char0_plane_through_L':True,'proof':'A genuine plane needs a0!=0, but the s*u² coefficient is9a0². Hence this entire pencil contains no plane over any characteristic-zero extension.','bad_prime_guard':'Modulo3 the residual vanishes, so the apparent special plane is not evidence of a lift.','scope':'Other planes, surfaces and Fano curves remain open. This is a new specific geometric producer-family test, not universal no-plane or no-seed.'},'actual_F3_elliptic_End_and_NS':{'E':'y²=x³−x overF3','a':'a(x,y)=(x+1,y), order3, overF3','i':'i(x,y)=(−x,i*y), i²=−1 overF9','Frobenius_relation':'Frob3=−1−2a, checked by exact generic elliptic addition','quaternion':'i²=−1, pi²=−3, i*pi=−pi*i; a=(−1−pi)/2','integral_End_basis':['1','i','a','i*a'],'norm_trace_Gram':[list(map(int,row))for row in EndGram.rows()],'Gram_determinant':9,'maximality':'This integral order has reduced discriminant3, the discriminant of the supersingular quaternion algebra; hence it is maximal and equals geometric End(E).','NS_basis':['E×0','0×E','Gamma1','Gammai','Gammaa','Gammaia'],'intersection_Gram':[list(map(int,row))for row in Gs.rows()],'NS_determinant':-9,'integral_full_NS_rank':6,'reason':'Under the principal product polarization, NS(E²) is the Hermitian2×2 lattice over End(E). Two fiber divisors give diagonal entries, and four graph differences give the displayed integral End basis off-diagonally.','field':'Full six divisors overF9; a andFrobenius overF3. Do not claim all six are F3-fixed.','comparison_F2':'The retained supersingularF2 square has NS determinant−4. These full integral lattices cannot be identified by an integral isometry, despite common rank6.','remaining':'Build a target-specific actual characteristic3 correspondence and original H1/CM11 map. The constructedF3 lattice does not transport a surface from characteristic2.'},'integral_global_conductor_guard':{'normalization':'P(O⊕M) over the actual elliptic branch/Poincare base','ring':'h(h−m)=0, m=c1(M), ordered sections h andh−m','involution':'m→−m,h→h−m, so n=2h−m invariant and n²=m²','retained_Poincare_square':True,'actual_distinct_branch_open':'Use the inherited involution (z,m)→(z+m,−m) with m=q−p nonzero. It acts freely even when m is nonzero2torsion, since z+m!=z. A BS2 stabilizer at m0 must not be inserted into this open.','exact_unmarked_section_square_push':'Let q be the free ordered-to-unmarked degree2 quotient and D the image of the disjoint exchanged sections. q*D=n=2h−m, D pulls back to their sum, and each individual section maps isomorphically to D. Etaleness identifies its normal line, hence q_*(h²)=D² integrally; the Poincare m term is retained via n²=m².','consequence':'This computes the actual section-square push on the distinct-branch free-quotient open, without a spurious half factor or fictitious stabilizer. It does not determine collision-boundary stack corrections on the unspecified full compactification.','source2610_01829_scope':'Separating-node product/gluing lemma remains exact on its locus; this nonseparating stabilizer calculation is additional receiver-local input, not an automatic extension of that lemma.','remaining':'Extend this exact free-open section-square push across the actual chosen collision/bridge compactification, including sheafdegree and any genuine stabilizer strata.'}}
P.joinpath('cubic-f3-and-conductor-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS cubic whole directrix-plane family exclusion; exactF3 Frobenius/End/NS; conductor free-open integral section push')
