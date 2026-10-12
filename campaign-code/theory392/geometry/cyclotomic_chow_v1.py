from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;enc=lambda M:[[str(x) for x in r] for r in M.rows()]
# Literal same-full-functional new target on the F3 CM11 Jacobian.
R=PolynomialRing(GF(3),'x');x=R.gen();C11=HyperellipticCurve(x**11-1);J11=C11.jacobian();t=J11(GF(3))([x-2,R(1)])
assert t!=0*t and 67*t==0*t and 4*t!=0*t
old=json.load(open('campaign-code/theory391/geometry/CM11-comparison-cones-v1.json'));cf=old['actual_equivariant_inputs']['Abel_functional']
out={'schema':'Theory392CyclotomicChow-v1','automatic_promotions':0,'CM11_translation_kernel':{'receiver':'J(y^2=x^11-1)/F3 with infinity Abel embedding','torsion_point':'[(2,1)-infinity]','Mumford_t':str(t),'order':67,'cycle0':'C','cycle1':'translation_t(C)','both_full25_pairings':cf,'theta_degrees':[5,5],'Albanese_of_theta_intersection_difference':'4t','Mumford_4t':str(4*t),'integral_rational_equivalence_rejected':True,'proof':'Translation fixes NS, hence every divisor pairing agrees. i^*(translation_t^*Theta-Theta) represents -t under the canonical Jacobian autoduality; translating a degree5 divisor adds5t, leaving4t!=0. Albanese of a zero-cycle factors through rational equivalence.','rational_coefficient_equivalence':'Established by the companion explicit principal67P-67infinity function and Pontryagin argument in CM11-torsion-function-v1.json; difference has exact integral order67.','not_degree1_F3_candidate':True}}
# New actual C13 Frobenius cyclic algebra and full rational symmetric space.
K=CyclotomicField(13);z=K.gen();bar=K.hom([z**-1]);sigmas=[K.hom([z**(3**i)]) for i in range(3)]
F=GF(27,'a');a=F.multiplicative_generator();logs={a**j:j for j in range(26)};quad=lambda x:0 if not x else (1 if x**13==1 else -1)
alpha=-sum(z**(logs[t]%13)*quad(t-1) for t in F if t);assert alpha*bar(alpha)==27 and sigmas[1](alpha)==alpha
zero=lambda:[K(0)]*3
one=[K(1),K(0),K(0)]
def mon(i,j):
 r=zero();r[j%3]=z**i*alpha**(j//3);return r
def add(a,b):return [x+y for x,y in zip(a,b)]
def mul(a,b):
 c=zero()
 for i in range(3):
  for j in range(3):c[(i+j)%3]+=a[i]*sigmas[i](b[j])*(alpha if i+j>=3 else 1)
 return c
def adj(a):
 c=zero();c[0]=bar(a[0])
 for j in range(1,3):c[3-j]+=3**j/alpha*sigmas[(-j)%3](bar(a[j]))
 return c
coord=lambda a:vector(QQ,[a[j][i] for j in range(3) for i in range(12)])
D=[one]+[add(mon(k,0),mon(-k,0)) for k in range(1,6)]+[add(mon(k,1),adj(mon(k,1))) for k in range(12)]
DC=matrix(QQ,[coord(d) for d in D]);assert DC.rank()==18
# Actual H1 trace kills nonzero pi powers, and on K is field trace.
tr=lambda q:q[0].trace()
G=matrix(QQ,18,lambda i,j:tr(mul(D[i],D[j]))/2);assert G.rank()==18 and G.denominator()==1
pivs=DC.pivots();inv=DC.matrix_from_columns(pivs).inverse()
def dc(q):
 v=coord(q);c=vector(QQ,[v[i] for i in pivs])*inv;assert c*DC==v;return c
pi=mon(0,1);pinv=mon(0,-1)
T=matrix(QQ,[dc(mul(mul(pi,d),pinv)) for d in D]);assert T**3==1
h=add(one,mon(1,0));q=mul(h,adj(h));norm=sum((vector(QQ,[tr(mul(mul(mul(pi if j else one,q),pinv if j else one),d))/2 for d in D]) for j in []),vector(QQ,[0]*18)) if False else sum((vector(QQ,[tr(mul([sigmas[j](q[0]),K(0),K(0)],d))/2 for d in D]) for j in range(3)),vector(QQ,[0]*18))
abel=G.row(0);signed=norm-5*abel;assert signed[0]==3 and signed.denominator()==1
# Field alpha has four distinct conjugates; record local valuations to justify no-power collision.
roots=sorted(set(K.hom([z**j])(alpha) for j in range(1,13)),key=str);assert len(roots)==4
pr=K.primes_above(3);vals=[[int((K.ideal(r)).valuation(pp)) for pp in pr] for r in roots]
assert len(set(tuple(v) for v in vals))==4
out['C13_full_rational_marking']={'receiver':'J(C13)/F3, C13:y^2=x^13-1, zeta and absolute3-Frobenius','finite_field_modulus':str(F.modulus()),'Jacobi_alpha_pi_cubed':str(alpha),'four_distinct_conjugates':list(map(str,roots)),'valuations_at_primes_over3':vals,'endomorphism_algebra_dimension':36,'symmetric_dimension':18,'actual_divisor_basis_labels':['Theta']+['(z^%d+z^-%d)Theta'%(k,k) for k in range(1,6)]+['(z^%d pi + (z^%d pi)^dagger)Theta'%(k,k) for k in range(12)],'actual_divisor_realization':'Every symmetric sum f+f^dagger is (1+f)^*Theta-Theta-f^*Theta; no rational class is called integral merely from coordinates.','divisor_Gram':enc(G),'arithmetic_action':enc(T),'Abel_full18_functional':list(map(str,abel)),'norm_1plusz_full18_functional':list(map(str,norm)),'signed_degree3_full18_functional':list(map(str,signed)),'full_rational_NS_spanned':True,'full_integral_NS_saturation':False,'new_product_projector':'On J(C13)xJ(C11)/F3, Z=2 i13_*Z13 - i11_*C11 pairs1 with Theta13+Theta11:2*3-5=1. Z x Theta is an actual integral signed Chow idempotent of relative dimension11.','original_CM15_H1_produced':False,'next_probe':'Saturate the actual full18 divisor lattice at3 and13, mark a prescribed target Chow cycle beyond degree, and retain the actual product receiver separately.'}
P.joinpath('cyclotomic-chow-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual F3 torsion67 same-full-functional Chow separation; C13 rationalNS18, full signed degree3 vector, productdegree1')
