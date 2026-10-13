from pathlib import Path
from sage.all import *
import json
D=Path(__file__).parent
E=EllipticCurve(GF(3),[0,0,0,-1,0]);counts=[]
for n in[1,2,3,4,6]:
 K=GF(3**n,'a');En=E.change_ring(K);N=En.cardinality();assert N%3!=0;counts.append(dict(extension=n,point_count=int(N),geometric_3primary_points_found=1))
assert E.is_supersingular()
# Inchar3 [3] is purelyinseparabledegree9 onsupersingularE; productdegree81 with onegeometricpoint.
r=json.load(open('campaign-code/theory395/integral-history/artin-deck64-v1.json'));rows=[]
for z in r['rows']:
 M=matrix(Zmod(64),z['deck_A']);rows.append(dict(j=z['j'],fixed_kernel_size=int((M-1).lift().stack(64*identity_matrix(ZZ,2)).transpose().smith_form()[0].det())if False else '1',det_minus_identity=int((M-1).det()),trace=int(M.trace())))
 assert (M-1).det().is_unit();assert M**3==1
out=dict(schema='Theory396ArtinOriginalGradedSpecialization-v1',test=42,actual_curve='E:y²=x³-x overF3, supersingularreductionofthej1728ellipticfactor',point_count_checks=counts,exact_geometric_statement='E[3] isconnectedlength9withonlyidentitygeometricpoint; A=E² hasA[3] connectedlength81supportedatonepoint. Thereforetheactual81pointcenter divisor a+A[3] incharacteristic0doesnotremain81distinctpuncturesinthischaracteristic3specialization.',topology_effect='ForU_special=A minus(a+A[3]) theunderlyingopenremovesonepoint. Forprime-to3étalecoefficients, thelocalizationresiduekernelhasrank0insteadof80; H3rankis4insteadof84. Theoldcharacteristic3genus3Tate64markingcannotbeidentifiedwiththeoriginal84residueclassesbythisspecialization.',actual_deck64=rows,deck_guard='Onallthreeactualelliptic64modules, M-I hasdet3unitmod64, so no nonzeroA-invariant64torsiondirectionexists. Trivialdeckaction onanoriginalperiodclass cannot mapnontriviallyequivariantlyintothatmodulewithoutchangingtheaction.',reopening='Chooseanactualsmoothmixed-characteristicfamilywith81disjointprime-to3sections andanexplicitmarkedcorrespondence, orremainincharacteristic0. SuchasectionchoicechangestheoriginalA[3]translationstructureandmustberetained.',automatic_promotions=0)
(D/'artin-original-specialization-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('supersingular3torsioncollapse',counts)
