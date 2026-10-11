"""Reconstruct source score ties, whole graph fibre and characteristic controls."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import json
O=Path('campaign-code/theory382/review-integral');B=Path('campaign-code/theory382/integral-history')
p=json.loads((B/'receiver-probes-v1.json').read_text())
def dp(values):
    I=None;O=0;C=set();D=set()
    for index,a in enumerate(values,1):
        prior=I
        if prior is not None and prior>=O-4:C=C|{index}
        else:C=D|{index}
        I=max(O+a-4,prior+a if prior is not None else O+a-4)
        if I>=O:D=C.copy()
        O=max(O,I)
    return I,O,sorted(D)
scores=[dp(z['word']) for z in p['source_score_state_collision']]
assert scores==[(-2,0,[1,2,3,4]),(-2,0,[])]
edges=list(combinations(range(6),2));law=Counter();total=0
for chosen in combinations(edges,7):
    if sum(a<3 and b<3 for a,b in chosen)!=1 or sum(a>=3 and b>=3 for a,b in chosen)!=1:continue
    adjacency=[[0]*6 for _ in range(6)]
    for a,b in chosen:adjacency[a][b]=adjacency[b][a]=1
    old=[1]*3+[-1]*3;new=[]
    for i in range(6):
        score=sum(adjacency[i][j]*old[j] for j in range(6));colour=1 if score>0 else -1 if score<0 else old[i];new.append(0 if colour==1 else 1)
    law[tuple(new)]+=1;total+=1
assert total==1134 and len(law)==49
assert law==Counter({tuple(x['next']):x['count'] for x in p['graph_common_event']['law']})
degs=[18,19,20,21]
assert all(max(d for c,d in zip(cs,degs) if c)%17 for cs in product(range(17),repeat=4) if any(cs))
out=dict(schema='Theory382IndependentSourceControls-v1',status='PASS',score_collision=scores,fine_graph_count=total,next_outcomes=len(law),Artin_Schreier_nonzero_combinations=17**4-1,Artin_Schreier_extension_degree=17**4,incoming_d2='coker(3:Z->Z)=Z/3, whereas ker is zero; this is a hostile indexing example, not identification of the original spectral sequence.',automatic_promotions=0)
(O/'source-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent source controls')
