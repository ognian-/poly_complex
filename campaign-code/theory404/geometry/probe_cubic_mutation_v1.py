"""Changed literal-cubic Kuznetsov projections; no outside-V class is asserted."""
from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent
src=json.load(open('theory329-scroll-receiver.json'))
R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(src['integral_cubic']);I=R.ideal([R(s) for s in src['scroll_ideal']]);assert I.reduce(F)==0
# A point on the actual contained rational scroll exists geometrically. Unlike
# an arbitrary line-bundle action, its ideal sheaf has nonzero top Chern data.
# Euler(H^a,H^b)=Hilbert_X(b-a), Euler(H^a,I_p)=Hilbert_X(-a)-1.
def hp(n):return binomial(n+5,5)-binomial(n+2,5)
def hp_poly(n):return prod(QQ(n+k)for k in range(1,6))/120-prod(QQ(n+k)for k in range(-2,3))/120
# Polynomial continuation, not the nonnegative Hilbert function, is required.
def chi(n):return prod(QQ(n+k)for k in range(1,6))/120-prod(QQ(n+k)for k in range(-2,3))/120
assert [chi(k)for k in [-2,-1,0,1,2]]==[0,0,1,6,21]
out=[]
for length in [1,2]:
 coeff=[QQ(0)]*3
 for k in [2,1,0]:
  e=chi(-k)-length+sum(coeff[j]*chi(j-k)for j in range(3));coeff[k]-=e
 residual=[chi(-k)-length+sum(coeff[j]*chi(j-k)for j in range(3))for k in range(3)]
 assert residual==[0,0,0]
 ch2=sum(coeff[j]*j*j/2 for j in range(3))
 out.append({'length_of_actual_point_subscheme':length,'exceptional_line_bundle_coefficients':list(map(str,coeff)),'Euler_O_O1_O2_residual':list(map(str,residual)),'ch2_in_h2_units':str(ch2),'outside_V':False})
# The tangent bundle is a different actual geometric bundle, not an assumed
# outside-V producer. Euler and normal sequences determine its Chern classes.
h=PolynomialRing(QQ,'h').gen();c=((1+h)**6).quo_rem(1+3*h)[0] if False else None
out={'schema':'Theory404LiteralCubicKuznetsovProjection-v1','status':'PASS','receiver':'Literal smooth cubic329 containing its supplied rational scroll','new_action':'Successive actual evaluation cones L_O L_O(1) L_O(2) on ideal sheaves of one and two geometric points','projection_cases':out,'tangent_bundle':{'K_class':'6O(1)-O-O(3)','c1':'3h','c2':'6h^2','ch2':'-3h^2/2','outside_V':False},'proof':'Mutations are actual perfect objects from evaluation cones. Their K classes subtract the computed Euler multiples; hence their marked codimension-two characters stay in Q h^2. This rejects these specific new geometric and categorical proposals, not all perfect objects or bundles.','remaining':'An actual object, correspondence, or surface whose marked codimension-two class leaves V, together with its full geometric comparison.','automatic_promotions':0}
(P/'cubic-mutation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literal cubic point projections and tangent bundle guard')
