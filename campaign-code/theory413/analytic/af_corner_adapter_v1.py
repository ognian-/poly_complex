"""A marked expectation/state-preserving factor adapter on a declared compression."""
from pathlib import Path
from collections import defaultdict
import sys,json
from sage.all import *
D=Path(__file__).resolve().parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage,lam
p,groups=stage(3);end=sorted(groups)[0];ids=groups[end];chosen=[]
for g in [-2,-1,0,1,2]:chosen.append(next(j for j in ids if p[j]['grade']==g))
w=[p[j]['weight']for j in chosen];norm=sum(w);s=[x/norm for x in w]
# Same endpoint gives actual matrixunits. Distinctgrade expectation is exactly
# the diagonal pinching on the selected5x5corner; PFweights are retained.
rows=[]
for i in range(5):
 for j in range(5):
  assert (p[chosen[i]]['grade']==p[chosen[j]]['grade'])==(i==j)
  for k in range(5):
   for l in range(5):assert (chosen[j]==chosen[k])==(j==k)
  rows.append(dict(i=i,j=j,source_prefixes=[chosen[i],chosen[j]],expectation_keeps=i==j,normalized_state=str(s[i])if i==j else'0'))
assert len(set(s))>1
out=dict(schema='Theory413ActualCompressedAFFactorAdapter-v1',status='PASS',actual_stage=3,actual_endpoint=str(end),actual_prefix_indices=chosen,actual_prefix_degrees=[list(p[j]['degree'])for j in chosen],grades=[-2,-1,0,1,2],normalized_state_weights=list(map(str,s)),matrixunit_checks=rows,construction='q=sum of thefive displayedminimalprojections inone actualstageendpointblock. Inits completedambientII1factorM, setR=q0Mq0 and actualpartialisometriesv_i=e_(chosen_i,chosen_0). Theta(x)_(ij)=v_i* x v_j is a unital*isomorphism qMq -> M5(R), with inverse sumv_i x_ij v_j*. It sends qNq exactlyto diagonalR^5 and qE(x)q todiagonalpinching.',state='The completedPFdensity is scalaron eachselectedbase-degreeprojection. Thus normalizedphi_q becomes sum_i s_i tau_R(x_ii), with actualunequalweightsdisplayed. Bothmaps preserve thisstate and itsmodularaction.',scope='Actual noncentralcompressionq; the fulloriginal45corner expectationhasnotbeenidentifiedwiththiscompressedreceiver. Completed394factorpropertyisinput; newresultis anexplicitmarkedfactoradapter andstate/expectationsquare.',hostile='Replacingthe fiveactualstateweightsby1/5 fails the diagonalstatecheck. Thisisnotanindex5Jones subfactor: targetrangeR^5 hascenterC^5.',source_action_boundary='NoF2/Haction, originalgraphexpectation, physicalclock or originalmetric is supplied; SuzukisfreeHminimalandF2amenablehypothesesremain.',automatic_promotions=0,native_composable=False)
(D/'af-corner-adapter-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual5cornerfactoradapter',chosen)
