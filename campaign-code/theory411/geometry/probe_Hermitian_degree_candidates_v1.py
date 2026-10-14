from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;prev=json.load(open(D/'Hermitian-Galois-component-Gram-output-v1.json'));assert prev['real_Rosati_Gram']==[['15','-6','-6'],['-6','15','-6'],['-6','-6','15']]
K=QuadraticField(-3,'p');p=K.gen();rows=[]
for b in range(-8,9):
 c=-6+b*p;G=matrix(K,[[15,c,c.conjugate()],[c.conjugate(),15,c],[c,c.conjugate(),15]])
 assert G.det()==1323-27*b*b
 positive=abs(b)<7;odd=ZZ(G.det())%2==1
 rows.append({'b':b,'Hermitian_determinant':int(G.det()),'positive':positive,'odd_degree_compatible':bool(odd),'eligible':bool(positive and odd)})
F=GF(3);assert [int(r)for r in F if r**3+r==0]==[0]
vals=sorted(set(r['Hermitian_determinant']for r in rows if r['eligible']));assert vals==[351,891,1215,1323]
out={'schema':'Theory411TwistedIsogenyExactDegreeBound-v1','actual_map':'Theory410 f:J7→Res_F27/F3(Eprime), Eprime:y²=x³+x','new_reduction':'Eachcomponentpsi_i isdefinedoverF27. End0_F27(Eprime)=Q(pi3), pi3²=−3, sincepi27=−3pi3hasdistinctcomplexeigenvalues. Everyoffdiagonalcompositionisthereforequadratic, notanunknownarbitraryquaternion.','integral_end_order':'End_F3(Eprime)=Z[pi3]; onlylargerorderisO_Qsqrt−3, whichwouldsupplyanorder3automorphism. Anyoriginfixingautomorphismofthischar3modelhastranslationrwithr³+r=0; overF3onlyr=0, rulingthatout. End_F27=End_F3aspi27centralizeragreeswithpi3.','matrix':'[[15,c,barc],[barc,15,c],[c,barc,15]], c=−6+b*pi3,b inZ; GaloiscyclicsymmetryusesallEnd_F27definedoverF3.','eigenvalues':['3','21+3b','21−3b'],'degree_formula':'deg(f)=det(G)=1323−27b²','candidate_degrees':vals,'candidate_abs_b':[0,2,4,6],'checks':rows,'hostile':'The scalarrealGram determinant1323 selects b=0 only; scalartracecalculationdoesnotestablishthat. Positivityrejectsabsb>=7; inheritedodddegree rejectsbodd.','remaining':'Computeoneorientedpi3component b, e.g aFrobenius-weightedcorrespondencetrace oractualprime-to3torsion; expandedhalfmap,delta7andoriginalNS/state remain','automatic_promotions':0}
(D/'Hermitian-degree-candidates-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualisogenydegree in',vals,'quadraticcirculantpolarization; bunknown')
