from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;J=matrix(QQ,[[0,1],[-1,0]]);Q=block_diagonal_matrix([3*J,-3*J,J]);F0=matrix(QQ,[[0,-3],[1,0]]);F1=matrix(QQ,[[0,-3],[1,-3]]);F=block_diagonal_matrix([F0,F1,F1]);rows=[]
for aa,bb,cc,dd in product(range(3),repeat=4):
 T=matrix(ZZ,[[aa,bb],[cc,dd]]);Tm=T.change_ring(GF(3));N=F0.change_ring(GF(3))
 if Tm.det()!=1 or Tm*N!=N*Tm:continue
 B=identity_matrix(QQ,6);B[:2,:2]=identity_matrix(QQ,2)/3;B[2:4,:2]=T/3;G=B.T*Q*B;FF=B.inverse()*F*B;VV=3*FF.inverse()
 if not all(v in ZZ for v in G.list()+FF.list()+VV.list()):continue
 assert G.det()==1 and FF.T*G*FF==3*G
 inc=B.inverse()[:,:2];push=3*B[:2,:];assert push*inc==3*identity_matrix(QQ,2) and inc.T*G==J*push;assert FF*inc==inc*F0 and F0*push==push*FF
 an=6-block_matrix([[FF,VV]]).change_ring(GF(3)).rank();rows.append({'antiisometry_mod3':list(map(list,T.rows())),'a_number':int(an),'F':list(map(list,FF.rows())),'q0_pull_model':list(map(list,inc.rows())),'q0_push_model':list(map(list,push.rows())),'polarized_degree3_adjoint':True})
assert len(rows)==6 and all(z['a_number']==2 for z in rows)
out={'schema':'Theory409AS3MarkedGluingAmbiguity-v1','rows':rows,'new_exact_result':'Thereare sixF,V-compatiblemod3anti-isometriesbetween theactualabstractdiscriminanttypes representedbythecanonicalmodel: matrices[[a,0],[b,a]], a=±1,b∈F3. Everyliftedoverlatticeis integralprincipallyquasipolarizedwitha2 andrationalFpolynomialofAS3. Explicitdegree3pull/pushmodelmatrices satisfyR I=3Id, I R=3e0, F-intertwiningandpolarizationadjoint.','actual_receiver_guard':'Thesearesixmarkedmodelscompatiblewithknownactualinvariants, notsixdistinctisomorphismclassesnor anidentificationwiththeactualq0crystallinemarking. ThemodelsdemonstrateexactlywhatF,V,a2,index9andpolarizationtypesleaveunselected.','hostile':'Theantiisometry[[1,1],[0,1]]hasdet1butdoesnotcommutewithN andfailsintegralFstability; symplecticdiscriminantgluingaloneisinsufficient.','source_comparison':'Theheight4a1Hermitiansourcecannotselectamongheight6a2markedmodels; actualq0periodsorcrystallinebasiscomparisonsarerequired.','remaining':'Actualq0pull/pushinoriginalmarkedbasesandthechosenantiisometry, Hodgeandcharacteristiczero/familycomparison.','automatic_promotions':0};(D/'as3-gluing-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS sixAS3markedFstableglues anddegree3adjointmodelmaps')
