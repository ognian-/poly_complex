"""Actual native cochain observable under DPP and original Markov histories."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P
p=json.load(open(R/'campaign-code/theory426/integral-history/mixed-selector-output-v1.json'));atom=dict(p['changed_profiles'][1]['atom']);target=p['changed_profiles'][1]['actual85_periods'];axes=list(C.AXIS_SETS[3]);cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in axes]
def trans(c,g):
 return {C.cell_address(tuple((v[i]+g[i])%3 for i in range(4)),I):n for a,n in c.items()for v,I in [C.decode_cell(3,a)]}
orb=[trans(atom,g)for g in C.VERTICES];assert all([sum(n*c.get(a,0)for a,n in z.items())for z in cycles]==target for c in orb)
rows=[]
for group0 in [list(range(27)),list(range(0,81,3)),[0,1,2,5]]:
 groups=sorted([group0,[i for i in range(81)if i not in group0]],key=min);left,right=groups;weights={i:sum(P.TRANSITION[i][j]for j in left)for i in right};mass=sum(weights.values());assert mass>0
 post={i:Q(weights[i],mass)for i in right};dpp={i:Q(1,len(right))for i in right};chosen=None
 for a in range(324):
  dist1,dist2=defaultdict(Q),defaultdict(Q)
  for i in right:dist1[orb[i].get(a,0)]+=post[i];dist2[orb[i].get(a,0)]+=dpp[i]
  tv=sum(abs(dist1[k]-dist2[k])for k in set(dist1)|set(dist2))/2
  if tv:chosen=(a,dist1,dist2,tv);break
 if chosen is None:
  a=0;d1,d2=defaultdict(Q),defaultdict(Q)
  for i in right:d1[orb[i].get(a,0)]+=post[i];d2[orb[i].get(a,0)]+=dpp[i]
  tv=Q(0)
 else:a,d1,d2,tv=chosen
 joint1,joint2=defaultdict(Q),defaultdict(Q)
 for i in right:joint1[tuple(sorted(orb[i].items()))]+=post[i];joint2[tuple(sorted(orb[i].items()))]+=dpp[i]
 jointtv=sum(abs(joint1[k]-joint2[k])for k in set(joint1)|set(joint2))/2
 labeltv=sum(abs(post[i]-dpp[i])for i in right)/2
 print('partition',len(left),len(right),'TVlabel',labeltv,'TVjoint',jointtv,'TVcell',tv,flush=True)
 # Exactsource Schur complement for normalizedblock projection kernelK.
 S=[left[0]];K=lambda i,j:Q(1,len(left))if i in left and j in left else Q(1,len(right))if i in right and j in right else Q(0)
 sc=lambda i,j:K(i,j)-K(i,S[0])*K(S[0],j)/K(S[0],S[0]);assert K(S[0],S[0])>0;assert all(sc(i,j)==(Q(1,len(right))if i in right and j in right else 0)for i in range(81)for j in range(81))
 rows.append(dict(partition=groups,conditioned_vertices=S,source_kernel='K_ij=1/|block| in sameblock;zerootherwise; rank2orthogonalprojection',conditioned_kernel='zeroonleft,1/|right|onright;rank1',full_row_rank=True,native_cochain_cell=a,cochain_observable_values=[orb[i].get(a,0)for i in range(81)],actual_Markov_history=[0,1],Markov_observable_law={str(k):str(v)for k,v in d1.items()},conditional_DPP_observable_law={str(k):str(v)for k,v in d2.items()},total_variation=str(tv),joint_cochain_total_variation=str(jointtv),original81_label_total_variation=str(labeltv),all85marks_identical_on_every_atom=True))
# No fullG81-invariant law canstayinsideonefixednonzero balancedpunctureprofile.
cy=C.boundary(4,{0:1},C.COMPLETED);cochain={next(iter(cy)):1};profile=[sum(n*cochain.get(a,0)for a,n in z.items())for z in cycles[:81]];assert sum(profile)==0 and any(profile)
g=next(g for g in C.VERTICES if [sum(n*trans(cochain,g).get(a,0)for a,n in z.items())for z in cycles[:81]]!=profile)
out=dict(schema='Theory427ActualChoiceDPPObservable-v1',status='PASS',rows=rows,retained_choice='Actualmixedprofile(1,2,-1,3), all81zero punctures. UniformG81pushes to the completed27elementorbit with3identicalpreimages peratom.',new_shared_observable='One literal original324cell coefficient on translated integralcochains; Same85marks; compare full81label law, jointcochain law and individualcell law separately. A zero projectedTV doesnot prove equalityoforiginal81laws.',nonzero_puncture_fixed_fibre_obstruction=dict(cochain=cochain,profile=profile,changed_translation=list(g),proof='If a G81invariantprobabilityissupportedinthefixedperiodfibre p, equivarianceofperiodmapforcesg.p=p forallg. Translationistransitiveon81punctures, so pconstant;balancedrelationforcesp=0. Nonzeropuncturefamiliesneedmovingprofiles orstabilizers.'),source='2609.20556v1 conditionalDPP Schur complement and fullrowrankguard, applied to actualcochainobservable and originalMarkovhistory.',remaining='A couplingmayretainbothdifferentlaws; no sameeventlaw, integerpositiveprojection, physicalclock or PFstateidentity isclaimed. Weighted Work2winnerorbitsandmovingprofileentropy remain.',automatic_promotions=0)
(D/'choice-dpp-observable-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3actualconditionalcochainlawcomparisons',[r['total_variation']for r in rows])
