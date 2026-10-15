"""Actual AF corner records lose cross-corner coherence even within one grade."""
from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()));from phase_prefix_inclusions_v1 import stage
p,groups=stage(3);
def realval(x):
 a=AA(2)**(QQ(1)/3);b=AA(3)**(QQ(1)/3)
 return sum(sum(AA(c)*a**j for j,c in enumerate(co.list()))*b**i for i,co in enumerate(x.list()))
old=json.load(open('campaign-code/theory415/analytic/af-all-phases-output-v1.json'));chosen={i for row in old['rows']for i in row['prefix_indices']};R=RealBallField(180);rows=[]
for row in old['rows']:
 i=row['prefix_indices'][2];end=next(e for e,ids in groups.items()if i in ids);j=next(j for j in groups[end]if j not in chosen and p[j]['grade']==p[i]['grade'])
 wi,wj=realval(p[i]['weight']),realval(p[j]['weight']);h=(wi*wj).sqrt()/2;A=matrix(AA,[[wi,h],[h,wj]]);assert A.det()>0
 ev=A.eigenvalues();entropy=sum(R(v)*R(v).log()for v in ev)-R(wi)*R(wi).log()-R(wj)*R(wj).log();assert entropy.lower()>0
 rows.append({'phase':row['phase'],'retained_prefix':i,'discarded_same_endpoint_same_grade_prefix':j,'grade':p[i]['grade'],'reference_weights':[str(wi),str(wj)],'offdiagonal':str(h),'relative_entropy_lost':str(entropy),'positive_2by2_determinant':str(A.det())})
out={'schema':'Theory417ActualAFRetainedCoherence-v1','status':'PASS','actual_stage':3,'rows':rows,'construction':'Start with actual finite-stage PF diagonal sigma. In each named phase choose retainedq prefixi and discardedqperp prefixj at exactlythe same endpoint and samegrade. Add rho_ij=rho_ji=sqrt(sigma_i sigma_j)/2. Each2by2block stayspositive; trace and all diagonal probabilities stayfixed.','exact_comparison':'Original grade expectation fixesrho. Pinchingbyq,qperp returns exactlysigma. Hence recordingbothcornerstates, theirmasses, phase andgrade still loses positivequantumrelativeentropy. This is a cross-cornercoherence obstruction, not simply an omitted classical branch.','source_mechanism':'2609.15902 conditional-relativeentropy chainidentity, applied to the actual finiteAF pinching instrument.','chain_identity':'D(rho||sigma)=D(rho||Pq*rho)+D(Pq*rho||sigma); secondterm0 in these9examples. Forblockdiagonalrho thebinarymass+conditionalcornerchainrule isexact.','new_link':'Foldretainedbranches and operatoralgebraexpectation require offdiagonal construction data when the requestedreceiver isquantum. Fullcentral support and all45grade labels do not restore it.','remaining':['wholeunital originalAF-to-target expectation/sourceactioncomparison','originalPFclock','nativequantumhistory/coherence interface'],'automatic_promotions':0,'native_composable':False}
(D/'af-retained-coherence-output-v2.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS9 actual samegrade crosscornercoherence witnesses')
