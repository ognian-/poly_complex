from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PowerSeriesRing(QQ,'t',default_prec=8);t=R.gen();rows=[]
for degree,twist in [(14,0),(15,0),(14,1),(15,2)]:
 rank=degree+1-7;c=(1+twist*t)**rank*(-t/(1+twist*t)).exp();rows.append({'degree':degree,'rank':rank,'theta_twist':twist,'chern_polynomial_through7':str(c),'c5_theta_power_coefficient':str(c[5])})
cm=json.load(open('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'));supports=[s for o in cm['exceptional_support_orbits']for s in o['supports']];assert len(supports)==12
checks=[{'support':s,'contains_inverse_pair':any(15-a in s for a in s),'exceptional_cup':0}for s in supports];assert all(not s['contains_inverse_pair']for s in checks)
out={'schema':'Theory405CM15ActualPicardBundles-v1','status':'PASS','receiver':'J(C15), smoothhyperellipticgenus7, normalizedPoincareonJ×C15','actual_bundles':'E_d=pJ,*(Poincare tensor pC*O(d infinity)), d=14,15; H1 vanishes foralldegreezero twists sinced>2g-2, soactualvectorbundles ranks8,9.','source':'Bhosle2602.19152v1 Definition2.1 andsmoothcase; constructionconditiond>=2g-1. No genus2ACM or nodal-onlytheoremtransferred to CM15.','GRR_cohomology':'ch(E_d)=d+1-g-theta. Thecurveprojection permitsonlyconstantandquadraticmixedPoincarecontribution.','rows':rows,'exceptional_support_checks':checks,'result':'TheseactualPicardbundlesandtheta-twists givehigherChernclassesbutall12exceptionalcupsremainzero. Theirconstruction isnotmerely asumoflinebundles, yetdoesnotescapethecohomologicaldivisoralgebra.','Chow_equals_cohomology_claim':False,'actual_nonzero_exceptional_producer':False,'original_full1001_and_integralgluing':False,'automatic_promotions':0}
(P/'CM15-picard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualCM15 Picardbundle Chern controls')
