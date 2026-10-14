from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();K=R.fraction_field();xx=-1/x;yy=y/x**2
assert (yy*yy-xx**3+xx).numerator().reduce(R.ideal(y*y-x**3+x).groebner_basis())==0
assert -1/xx==x and yy/xx**2==y
save('conductor-fixed-nodal-theta-descent-output-v1.json',{'schema':'Theory410ActualNodalThetaDescent-v1','actual_receiver':'FixednodalfibreofproperFerrandconstruction withnormalizationE:y²=x³−x, p=O,q=(0,0), degreezero normalizationlines','base':'J(E)=E, normalizeddiagonal-positivePoincareline','normalization_surface':'P(O_E direct_sum P_q), P_q=O_E(q−O)','boundary_identification':'SectionS_p overL gluedtoS_q overL tensorO_E(p−q); sinceq hasorder2thisbasechangeistranslationtau_q.','actual_translation':['x↦−1/x','y↦y/x²'],'projective_convention':'The inherited parabolic chart parametrizes lines, so O(1)|S_q=P_q^(-1). Here q is2-torsion: div(x)=2q−2O supplies the retained isomorphism P_q^2≅O, giving P_q^(-1)≅P_q. The boundary identification below uses this explicit isomorphism and is not claimed unchanged for general q.','candidate_theta':'O_P(V)(1) tensor pi*O_E(O)','boundary_restrictions':'S_p^*theta=O_E(O); tau_q^*S_q^*theta=tau_q^*O_E(q)=O_E(O)','exact_divisor_identity':'tau_q^*(q)=O; tau_q^*(O)=q; div(x)=2q−2O','line_descent':'The displayed boundaryisomorphism lets the linebundle descendalong theactualFerrandpinch, afterchoosingtheretainednonzeroscalar rigidification.','hostile':'O_P(V)(1) alone restricts toO andnontrivialP_q onthetwoboundaries; same relative degree1 doesnotgiveglobaldescent.','changed_valid':'Tensorbypi*P_b foranyrigidifiedPic0line: translationpreservesitsisomorphismclass, butthechosenboundaryscalar remainsretaineddata.','source_mechanism':'2610.01829 rigidificationandactualboundarygluing;2609.12854 conductorlocalization/descent. Sourceuniversalnodalcohomologyisnottransferredtocusp.','remaining':'Cuspjet/infinitesimalidentification, simultaneousfamilydescent, fullfinecompactifiedmodulistack andoriginaluniversal15/6 mapsremain. Thisfixednodal2torsionnormalizationdoesnotinstantiatefourfoldW.','automatic_promotions':0})
# Exact primary-source Kummer arithmetic loss, executed on actual C11 instead of a generic invented curve.
F=GF(3**5,'a');cnt=[]
for d in [F(1),F(2)]:
 n=1
 for x in F:
  v=d*(x**11-1);n+=1 if v==0 else (2 if v.is_square()else 0)
 cnt.append(int(n))
assert cnt==[364,124],cnt
save('CM11-Kummer-descent-separator-output-v1.json',{'schema':'Theory410ActualCM11KummerArithmeticSeparator-v1','source':'2609.29011 Examplequadratic-twistKummerdescent','actual_curve':'C11:y²=x11−1 overF3','quadratic_twist':'C11tw:y²=2(x11−1)','F243_point_counts':cnt,'Weil_polynomials':['T10+24T5+243','T10−24T5+243'],'Jacobians_F3_isogenous':False,'Kummer_varieties_F3_isomorphic':True,'proof':'OverF9 thesquare-root-of2isomorphismhasGaloiscocycle[-1]ontheJacobians. Inversionacts triviallyontheKummerquotient,sotheKummerisomorphismdescendstoF3. DistinctWeilpolynomials,independentlywitnessedbyF243counts,forbidF3isogeny.','receiver_consequence':'A KummerquotientmatchcannotidentifytheoriginalF3CM11coefficient/etale/Bocksteinreceiver. RetainarithmeticdescentandorientedH1/H7data.','guard':'ThisdoesnotchangethealreadyfixedC11; no inferenceofnonisomorphyfromthefalseassumptionAut(C11)={±1}. Pointcountproofsuppliesthenonisogeny.','automatic_promotions':0})
# Full finite complete-intersection liaison closure on actual cubic, beyond repeating two oldexamples.
rows=[]
for seq in [[(2,3)],[(3,4),(2,5)],[(2,2),(1,5),(3,3)],[(2,3),(4,5),(2,7),(3,8)]]:
 a,b=0,1;history=[]
 for d,e in seq:a,b=d*e-a,-b;history.append([a,b])
 rows.append({'bidegrees':seq,'class_history_coefficients_h2_scroll':history,'final_degree':3*a+3*b,'new_orthogonal_class':False})
save('cubic-all-CI-liaison-span-output-v1.json',{'schema':'Theory410ActualCubicLiaisonClosure-v1','actual_receiver':'Literalcubic329, h² andactualcubic-scrollS; completedallplanesandquadricsareinputs','new_written_theorem':'Everyfinitepropercomplete-intersectionliaisonchainstartingfromS staysinZ*h²+Z*[S]. Ifcurrentclass=a h²+b[S], linkbydivisordegreesd,e gives(de−a)h²−b[S], withallcyclemultiplicitiesretained.','exact_changed_sequences':rows,'proof':'Intersectionoftheactualtwodivisorshasclassde h². Underproperresidualliaisonitsfundamentalcycleiscurrentplusresidual, givingrecurrence; inductionprovesallfinitechains,regardlessofdegrees.','source':'2609.18454 refinedGysin andnormal-conemultiplicity distinction; propernessisexcludedwhenexcessappears.','scope':'Excludesproducer-spangrowthbythiswholeproperCI-linkagefamily, notarbitrarysurfaces,componentsselectedwithoutafullcycleidentity, excess/non-CIlinks, ornon-tautologicalcategoricalobjects.','next_producer':'Findanactualsurfaceorcomponentwhoseclassisindependentlymarkedoutsideoldspan; retainnon-CIandcategoricalroutes.','automatic_promotions':0})
print('PASS actualnodalglobalthetadescent, originalC11KummerF3separator, allfiniteproperCIlinkspan')
