from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(ZZ,names=('s','u','v','w','z'));s,u,v,w,z=R.gens();law=lambda a,b:a+b+s*a*b
assert law(law(u,v),w)==law(u,law(v,w))
assert ((1+u*z)*(1+v*z)-(1+law(u,v)*z)).reduce([z*z-s*z])==0
K=R.fraction_field();inv=-K(u)/(1+s*u);assert law(K(u),inv)==0
# Arbitrary nonreduced base, a new length5 nilpotent receiver with nonzero s.
A=PolynomialRing(QQ,'e');e=A.gen();B=A.quotient(e**5,'e');e=B.gen();ss=e+e*e;uu=2+e**3;vv=3-e;ww=1+e**2
add=lambda a,b:a+b+ss*a*b
assert add(add(uu,vv),ww)==add(uu,add(vv,ww));neg=-uu/(1+ss*uu);assert add(uu,neg)==0
# Fixed-node rankone torsionfree family and obstruction over dual numbers.
P=PolynomialRing(ZZ,names=('x','y','a','b','t'));x,y,a,b,t=P.gens();A1=matrix(P,[[x,a],[b,y]]);B1=matrix(P,[[y,-a],[-b,x]]);assert A1*B1==(x*y-a*b)*identity_matrix(P,2);assert B1*A1==(x*y-a*b)*identity_matrix(P,2)
# Dual tangent(a,b)=(epsilon,epsilon) has no fixed-node secondorderlift:
# overeps³, everya=eps+Aeps²,b=eps+Beps² hasab=eps² !=0.
C=PolynomialRing(QQ,names=('A','B','e'));AA,BB,ee=C.gens();assert ((ee+AA*ee**2)*(ee+BB*ee**2)-ee**2).reduce([ee**3])==0
out=dict(schema='Theory422ConductorGroupAndNodeModule-v1',status='PASS',source='2609.17103v1 normalization exactsequence and arbitrarybasechange mechanism',conductor_group={'ring':'R[z]/(z²-sz)','unit_quotient':'(R[z]/(z²-sz))^*/R^* represented by SpecZ[s,u,(1+su)^-1]','representative':'1+uz','law':'u+v+suv','inverse':'-u/(1+su)','proof':'An elementa+bz isunit iff itsnorma(a+sb)isunit; hencea isunit andscalarquotientgivesu=b/a uniquely, under arbitrarybasechange. Multiplication andinverse arepolynomial/rationalidentities.','generic':'s invertible:lambda=1+su givesGm','special':'s=0 givesGa','smooth':'Open inA1 overZ[s], relative dimension1','changed_nonreduced_base':'Q[e]/e5,s=e+e²,u=2+e³,v=3-e,w=1+e²; exactassociativityandinverse checked','elliptic_guard':'This computes affine kernel in actual elliptic normalizationPicard sequence; global extension byPic0(E),Poincaretwist, theta andgerbe retain their own descent.'},node_module={'actual_local_receiver':'At eachordinarydoublepoint of retainedsameW support where normalizationpushforward is nonfree, completedmodule k[[x]]⊕k[[y]]','matrix':['[x,a;b,y]','[y,-a;-b,x]'],'factorization':'AB=BA=(xy-ab)I','fixed_curve_base':'ab=0','smoothed_curve_base':'ab=t forxy=t','first_order_directions':2,'second_order_obstruction':'a=b=e mod e² cannot lift overk[e]/e³ onfixednode:ab=e² moduloe³ irrespectiveof secondordercoefficients. Purea orpureb directions lift.','chart_guard':'Node module applies only after an actual completednode-coordinate/normalization identification. FullsameW contains sixnonfree stalks andeightdoublepoints; overlap identifications andambient resolutions stillneeded; no countmultiplied into globalExt.'},hostiles=['Replacing G_s byGm ats0 loses theadditive nilpotentgroup law.','Fibersalone do not determine nonreduced moduledeformations:both tangentaxes individuallylift buttheirsum isobstructed.','Localmatrixfactorization isnotglobalCechHom/d2 orsemiregularity.'],remaining='Actual sixnonfreeW completedcoordinateidentifications andoverlapchainmaps; fullglobalcompactifiedPicard/gerbedescent andall16directions.',automatic_promotions=0)
(D/'conductor-node-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS unitquotient allbasechange andnodefactorization/nonreducedobstruction')
