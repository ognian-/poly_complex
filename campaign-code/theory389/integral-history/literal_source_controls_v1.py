from pathlib import Path
from itertools import product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as Q
import json
D=Path(__file__).parent
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('\nws=')],ns);schedule=ns['schedule'];states=defaultdict(list)
for w in product([-1,3],repeat=8):
 r=schedule(w)[-1];states[(r['I'],r['O'])].append((w,r))
witness=None
for key,ss in states.items():
 for (a,ra),(b,rb)in combinations(ss,2):
  for tail in[(3,3),(-1,3,3)]:
   aa=schedule(a+tail)[-1];bb=schedule(b+tail)[-1]
   if aa['accepted']!=bb['accepted']:
    witness={'common_numeric_state':key,'prefixes':[a,b],'tail':tail,'full_before':[ra,rb],'full_after':[aa,bb]};break
  if witness:break
 if witness:break
assert witness
inside=[list(combinations(range(3*b,3*b+3),2))for b in(0,1)];cross=list(product(range(3),range(3,6)));law=defaultdict(Counter)
for ii,jj in product(combinations(inside[0],2),combinations(inside[1],2)):
 for cs in combinations(cross,6):
  deg=[[0,0]for _ in range(6)]
  for i,j in list(ii)+list(jj)+list(cs):deg[i][j//3]+=1;deg[j][i//3]+=1
  nxt=tuple(0 if a>b else 1 if b>a else i//3 for i,(a,b)in enumerate(deg));law[tuple(deg[0])][nxt]+=1
assert sum(sum(c.values())for c in law.values())==756
fine=[{'vertex0_degree_profile':p,'count':sum(c.values()),'next_vertex0_probability1':str(Q(sum(v for k,v in c.items()if k[0]==1),sum(c.values())))}for p,c in sorted(law.items())];assert len(set(r['next_vertex0_probability1']for r in fine))>1
# N=3sourceJacobianchart actualfactorizeddensity; sameeventcomparescorrectly.
weighted=Q(1,2)*Q(27,32);uniform=Q(1,2)*Q(3,4);assert weighted==Q(27,64)and weighted!=uniform
out={'schema':'Theory389LiteralChangedSourceControls-v1','Thompson_retained_status':{'eight_score_words':256,'witness':witness,'proof':'LiteralI/Oandcandidate/acceptedrecurrencefromsource2609.12290v2; equalnumericstateafter8positions hasdifferentfutureacceptances, sofullretainedsetsare needed.'},'fine_graph_conditional':{'source_graph_event':'6labelledverticesin2colourclassesof3, exactly2withinedgesineachclassand6crossedges','count':756,'fine_fibres':fine,'coarse_guard':'Allgraphs havesameblockedgecounts, butfineprofileconditionalnextlaws differ. No native376graphintertwiner supplied.'},'source_Jacobian_same_event':{'source':'2609.24500v1 Appendix B','N':3,'density_unnormalized':'(1−a1²)^2(1−a2²) on(-1,1)^3','normalizing_integral':'128/45','event':'a1>0,a2<1/2','weighted_probability':str(weighted),'uniform_probability':str(uniform),'operator_guard':'Thisisactualsourcecoefficientcubechart. ItisnotautomaticallyphysicalFermat/RDICinitiallaw anddoesnotmultiplythe20/81recorder eventwithoutanindependenceproducer.'},'Borel_changed_residue':{'group':'B(F5)=C5 semidirectC4 withgeneratoractionu->−u','order':20,'abelianization':'C4','integral_H2':0,'argument':'LHSfor1->C5->B->C4->1: H2(C4,Z)=0,H2(C5,Z)=0,H1(C4,Z/5with−1action)=0 since−2invertiblemod5; henceH2=0. Abelianization killsC5becausecommutator−2generatesit.','mod2_H2':'Z/2 byUCTTor(H1=C4,Z/2), whereasH2(Z)tensorZ/2=0','SL2_guard':'A changedfullfiniteBorelguard, nottheoriginalwholeSL2filteredcomplex or itsincomingdifferential.'},'automatic_promotions':0}
(D/'literal-changed-source-controls-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Thompson256,graph756,sourceJacobian27/64,B(F5)Tor')
