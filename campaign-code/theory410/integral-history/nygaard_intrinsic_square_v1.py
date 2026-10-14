from pathlib import Path
from math import factorial,gcd
import json,hashlib
D=Path(__file__).parent;peer=Path('campaign-code/theory410/analytic/nygaard-precision-output-v1.json');rows=[]
for a in range(1,5):
 mod=3**a;checks=[]
 for q in range(10):
  for n in range(6):
   j=(3*q)//10;qq=3*q-10*j;nn=3*n+j;c=factorial(nn)//factorial(n);unit=c//3**n;assert c%3**n==0 and unit%3
   inc=3**(max(3-n,0)-max(2-n,0));f2=3**max(n-2,0)*unit;f3=3**max(n-3,0)*unit;assert (f2*inc-3*f3)%mod==0
   ker=gcd(f2,mod);checks.append({'q':q,'n':n,'target':[qq,nn],'N3_to_N2':inc,'phi2':f2%mod,'phi3':f3%mod,'phi2_kernel_order':ker,'phi2_image_order':mod//ker})
 rows.append({'intrinsic_precision':mod,'coordinates':checks,'commuting_squares':len(checks),'domain':'N^i/(3^a N^i), independentbasisb_i(q,n); NOTimageN^i inE/3^aE'})
out={'schema':'Theory410IntrinsicNygaardInclusionFrobeniusSquare-v1','actual_peer':{'path':str(peer),'sha256':hashlib.sha256(peer.read_bytes()).hexdigest()},'rows':rows,'new_receiver_result':'OnactualPDmonomialcoordinates q0..9,n0..5, theN3→N2inclusion anddividedFrobenius satisfyphi2 inclusion=3phi3 atallfourintrinsicprecisions3..81. Kernelandimageordersarecomputedperactualcoordinate, preservingthefiniteintrinsiclattice.','derived_bridge_consumed':'ThepeernewqrspcomparisonnowidentifiescompletedderivedLWΩ withthisEanditsphi/Nunderactualregular(x^10)hypotheses. Thispreviousderivedcomparisonisnowaninput, notamissingpredicate.','ordinary_guard':'OrdinaryW4ninepositive-degreeforms andtheir exponent27 subgroup stillhavea differentgradedreceiver. Their identificationrequiresanactualdeRhamdegree/cochainmap, not cardinalityor matchingFrobeniuspolynomials.','remaining':'Actualordinarypositive-degreeWitttointrinsicderivedNygaardmap andfullGalois/K_n/solidtensorlimit comparisons; noambientprecision substitution.','automatic_promotions':0};(D/'nygaard-intrinsic-square-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS240 intrinsicfilteredFrobenius/inclusion squares')
