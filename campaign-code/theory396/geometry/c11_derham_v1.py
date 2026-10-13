from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;F=GF(3);I=identity_matrix(F,5);O=zero_matrix(F,5);J=block_matrix(F,[[O,I],[-I,O]])
Fr=zero_matrix(F,10)
# basisomega0..4,eta1..5; actualCechreductionof h_j³.
Fr[5+2,5+0]=-1;Fr[4,5+1]=-1;Fr[1,5+2]=-1;Fr[5+0,5+3]=1;Fr[5+3,5+4]=1
V=J.inverse()*Fr.transpose()*J
assert Fr.rank()==V.rank()==5 and Fr*V==0 and V*Fr==0
Q=PolynomialRing(F,'x');x=Q.gen();f=x**11-1
H=matrix(F,5,lambda i,j:f[3*(i+1)-(j+1)]if 3*(i+1)-(j+1)>=0 else 0)
assert V.matrix_from_rows_and_columns(range(5),range(5))==H
# CompleteCechdhidentityincluding thetwoj wherepolynomialpiecevanishes.
forms=[]
for j in range(1,6):
 a=F(11)/F(2)-F(j)
 assert a==F(1-j)
 forms.append({'j':j,'h':'y/x^%d'%j,'alpha_U_coefficient':int(a),'alpha_U_x_power':10-j,'alpha_V_coefficient':int(-F(j)),'alpha_V_x_power':-j-1})
# Integralpairingresidue -2 is3adicunit; mixedetaetavanishbynoresidue.
Cup=block_matrix(ZZ,[[zero_matrix(ZZ,5),-2*identity_matrix(ZZ,5)],[2*identity_matrix(ZZ,5),zero_matrix(ZZ,5)]])
assert Cup.det()==2**10 and Cup.change_ring(F)==J
out={'schema':'Theory396C11ActualDeRham-v1','automatic_promotions':0,'actual_curve':'C11:y²=x11−1 overF3','cover':['U=C minusinfinity','V=C minus thetwopointsoverx=0'],'holomorphic_basis':['omega_i=x^i dx/y, i=0..4'],'complementary_Cech_basis':forms,'cocycle_convention':'alpha_U−alpha_V=d h_j; alpha_U=(11/2−j)x^(10−j)dx/y, alpha_V=−j x^(−j−1)dx/y. Uregularpolynomialforms andVregularformsatinfinity. h_j=y/x^j give thefullH1(O)basis.','cup_proof':'res_infinity(h_j*omega_i)=−2delta_(i,j−1), usingx=t^-2; eta_i eta_j residuesvanishbecausei+j ranges2..10, whiletheresidueexponentwouldrequirei+j=11or0.','cup_matrix_over_Z3':[list(map(int,r))for r in Cup.rows()],'Frobenius_mod3':[list(map(int,r))for r in Fr.rows()],'Verschiebung_mod3':[list(map(int,r))for r in V.rows()],'actual_F_reduction':['Feta1=−eta3','Feta2=−omega4','Feta3=−omega1','Feta4=eta1','Feta5=eta4','Fomega_i=0'],'F_reduction_derivation':'h_j³=y*x^(11−3j)−y/x^(3j). TermsregularonUorV areCechcoboundaries; subtractingtheirdifferentialsproduces thetwoholomorphicterms atj2,3.','semilinearity':'F is3powersemilinear,V inverse3powersemilinear; allmatrixentriesF3 soordinarymatrixiterationvalidonthesechosenforms.','F_ranks':[int((Fr**k).rank())for k in range(1,7)],'V_ranks':[int((V**k).rank())for k in range(1,7)],'FV_VF':0,'full_level1_Dieudonne_and_cup_supplied':True,'full_integral_crystalline_W_FV_supplied':False,'hostile':'Tenmeromorphicforms x^i dx/y are notsilentlyan integralbasisatp3: thei6,9localprimitivewoulddivideby3. ActualCechlifts avoidthoseinvaliddivisions.','original_CM15_Betti_identification':False,'remaining':'Lifttheactual10CechclassesandF,VtosufficientW3precision orfullcrystallinecohomology, thenbindoriginalBetti/higherproductmaps. Keep the95algebraicsurfacechar3collapse separate.'}
P.joinpath('c11-derham-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualfullC11deRhamF,V,cup; ranks',[int((Fr**k).rank())for k in range(1,6)])
