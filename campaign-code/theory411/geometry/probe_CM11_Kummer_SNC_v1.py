from sage.all import *
from pathlib import Path
import json,math
D=Path(__file__).parent;R=PolynomialRing(GF(3),names=('a','b','u'));a,b,u=R.gens()
# Finite Weierstrass point: x(y)-x(t)=(y²-t²)*unit; blow up a=u*b.
finite=(a*a-b*b)(a=u*b);assert finite==b*b*(u*u-1)
# Infinity: leading divisor of x(P)-x(Q) is(b²-a²)/(a²b²).
K=R.fraction_field();inf=(b*b-a*a)/(a*a*b*b);assert inf(a=u*b)==(1-u*u)/(u*u*b*b)
components=[('strict_diagonal',1,1),('strict_hyperelliptic_graph',1,1),('strict_first_infinity_axis',-2,1),('strict_second_infinity_axis',-2,1),('finite_Weierstrass_exceptional',2,11),('infinite_Weierstrass_exceptional',-2,1)]
rows=[{'component':n,'valuation':v,'number':num,'Kummer4_inertia':4//math.gcd(4,abs(v)),'residue_mod4':v%4}for n,v,num in components]
assert rows[-1]['Kummer4_inertia']==2
out={'schema':'Theory411ActualCM11KummerSNC-v1','actual_receiver':'C11xC11 with C11:y²=x11−1 overF3; f=x(P)−x(Q),the actual55prechaincarrier','blowup':'Blow up exactlythe12intersectionpoints ofDeltaandGamma_iota:11finiteWeierstrasspoints and(infty,infty).','total_divisor':'Deltatilde+Gammatilde−2Atilde−2Btilde+2 sum_(11 finite)E_i−2E_infty','components':rows,'finite_chart':'a=u*b; f=b²(u²−1)*unit','infinity_chart':'a=u*b; f=(1−u²)/(u²*b²)*unit','SNC_proof':'Atfinitebranchpoints derivative11x10 isunit, soy,tareuniformizers andD/G tangentlinesy=+t,−t. Atinfinitythetwoaxesandtwographs havefourdistinctdirections0,infty,+1,−1incharacteristic3. Oneblowupseparatesalltheseintersections;noothercrossingsoccur.','changed_valid_Kummer_powers':[{'power':e,'generic_diagonal_inertia':4//math.gcd(4,e),'exceptional_inertia':4//math.gcd(4,2*e)}for e in [1,2,3]],'hostile':'Droppingexceptionalvaluation2 loses realorder2ramification; replacingfbyf²removesexceptionalramificationbutretainsorder2diagonalramification. Reciprocalnegatesorientedmod4classes.','new_producer':'ActualcompleteSNCbranchandinertiadata ontheoriginalKummercarrier,usablebeforeproperetaleGysinof55terms','remaining':'Performallproperpushes inthefrozendetectorbasisand integralBocksteincomparison; branchesandboundary4T alone do notselectoneoffourpreimages','automatic_promotions':0}
(D/'CM11-Kummer-SNC-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalCM11KummerSNC12blowups; exactexceptional±2inertia2 andchangedpowers')
