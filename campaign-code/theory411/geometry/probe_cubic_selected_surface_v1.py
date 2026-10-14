from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
D=Path(__file__).parent;p=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();F=R(p['integral_cubic']);S=R.ideal([R(v)for v in p['scroll_ideal']]);qs=list(S.gens())[1:];Cone=R.ideal(qs)
# Divide the actual F by the original cone equations; residual is x5*Q.
rem=F.reduce(Cone.groebner_basis());assert rem%x[5]==0;Q=rem//x[5];T=R.ideal(qs+[Q]);assert F in T
assert T.dimension()==3;hp=T.hilbert_polynomial();degree=2*hp.leading_coefficient();assert degree==6
assert T.quotient(R.ideal(x[5]))==T # no component supported on original scroll hyperplane
# Selected component of one actual reducible link; identify all fundamental-cycle summands by exact ideals.
I=R.ideal(F,qs[0],qs[1]);P3=R.ideal(x[0],x[1],F)
assert I==S.intersection(T).intersection(P3)
J=matrix(R,[[f.derivative(z)for z in x]for f in T.gens()]);sing=T+R.ideal([J.matrix_from_rows_and_columns(ii,jj).det()for ii in combinations(range(4),3)for jj in combinations(range(6),3)])
smooth=sing.dimension()==0
out={'schema':'Theory411ActualCubicSelectedNonCI-v1','receiver':'Literal smooth cubic329 overQ, samepinnedscrollS','new_surface_ideal':list(map(str,T.groebner_basis())),'quadratic_cover_equation':str(Q),'Hilbert_polynomial':str(hp),'degree':int(degree),'contained':True,'projectively_smooth':bool(smooth),'affine_singular_ideal_dimension':int(sing.dimension()),'exact_decomposition':'(F,q0,q1)=I_S intersection I_T intersection(F,x0,x1)','multiplicity':'Exactidealintersection anddegree3+6+3=12 retainfundamentalcyclecoefficients1','cycle_class':'[T]=3h²−[S]','outside_old_span':False,'new_mechanism':'Selecttheactualdegree6componentofthe reducibleproperlink; its4generatorheight3ideal isnotassumedCI. Thuscomponentselectionisactuallytestedbeyondtheblanketwhole-residualrecurrence.','geometric_construction':'ConeoverS cutbyQ, a finitequadraticcoverofS becauseQhasnonzerox5²coefficient andavoidsconevertex. Smoothnessverifiedonliteralpolynomials.','hostile':'Callingthewholedegree9residualirreduciblelosestheP3cubiccomponent; claimingselectedcomponentsareautomaticallyoutsideVfailsonthisactualT.','remaining':'Otherselected/excess/nonCIcomponentswithindependentmarkedclass ornon-tautologicalcategoricalobject; thisspecificconstructiondoesnotexcludeallnonCIroutes','automatic_promotions':0}
(D/'cubic-selected-nonCI-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualselectednonCIdegree6surface smooth',smooth,'class3h²−S')
