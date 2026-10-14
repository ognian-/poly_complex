from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open(D/'q8-periodicity-v1.json.gz','rt'));g=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=g['quotient_multiplication'];G=p['actual_elements'];e=p['identity'];NN=[g for g in G if g!=e];u={tuple(r[:4]):r[4]for r in p['normalized_bar_degree4_sparse']};chars=json.load(open('campaign-code/theory410/integral-history/q8-cup-lifts-v1.json'))['degree2_rows'];rows=[]
for row in chars:
 ch=dict(zip(G,row['character']));beta=lambda a,b:(ch[a]+ch[b]-ch[mul[a][b]])//2
 def h(t):return ch[t[0]]*u.get(t[1:],0)
 for t in product(NN,repeat=6):
  val=h(t[1:])+sum((-1)**(j+1)*h(t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:])for j in range(5))+h(t[:-1]);assert val==2*beta(t[0],t[1])*u.get(t[2:],0)
 rows.append({'character':row['character'],'six_cochain':'beta(g1,g2)*u(g3,g4,g5,g6)','actual_integral_double_filler':'chi(g1)*u(g2,g3,g4,g5)','checks':7**6})
out={'schema':'Theory411ActualQ8DegreeSixKernelFillers-v1','normalized_u':'q8-periodicity-v1.json.gz','rows':rows,'new_scope':'The formerly conditional u-dependent double-fillers are now actual finite normalized cochains on the retained quotient, inflated along the original G_Q8→Q8 map. They remain the filtration kernel, not quotient-row lifts.','remaining':'Actual quotient C2 lifts with kernel-valued doubles, original section/cell oriented comparison, full120 and weight11.','automatic_promotions':0};(D/'q8-kernel-six-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual235298 degree6 doublefiller identities')
