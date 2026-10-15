from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory417/analytic/projective-forward-output-v1.json'));K=QuadraticField(2,'r',embedding=AA(2).sqrt());r=K.gen();G=matrix(K,[[K(x)for x in row]for row in old['G']]);rows=[]
for n in [1,2,3,4,8,16]:
 A=G**n;defect=identity_matrix(K,7)-A.T*A
 assert defect.is_symmetric();roots=defect.change_ring(AA).eigenvalues();assert min(roots)>=0
 rows.append({'n':n,'cancellation_word':'g^(-n)g^n','actual_compression':'I7','product_compressions':'(G^T)^n G^n','defect_rank':defect.rank(),'minimum_eigenvalue':str(RealBallField(100)(min(roots))),'trace':str(defect.trace())})
assert rows[0]['defect_rank']==3 and rows[1]['defect_rank']==6 and rows[2]['defect_rank']==7
# All later cancellations lose everynonzero retainedvector, since n3 defectpositive and Gcontraction.
D3=identity_matrix(K,7)-(G**3).T*G**3;assert D3.det()!=0
out={'schema':'Theory418ProjectiveReturnMemory-v1','status':'PASS','receiver':'sameactual seven depth1projectivecylinders and sameg; unitary fullboundaryrepresentation','rows':rows,'alln_ge3':'I-(G^n)*G^n >= I-(G³)*G³ >0 since ||G||<=1. Thus every nonzero retainedvector loses norm on every roundtrip lengthn>=3, although actualgroupcancellation isidentity.','new_result':'No nonzero subspace of the seven retainedlabels has exact inverseword multiplication for allpowers; even discarding the initialrank3loss subspace does not repair the action.','hostile':'Forwardsemigroup equality P rho(g)^n P=G^n cannot be promoted to mixedwordaction, even on the4dim initialisometricspace.','remaining':['explicitmemoryspace carrying mixedsourcewords','actualshear/fullgroup anddepth6comparison','PFstate/physicalclock'],'automatic_promotions':0,'native_composable':False}
(D/'boundary-return-defect-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS roundtripn3 positive definite loss; noglobalretainedsubspace')
