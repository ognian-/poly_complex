"""Changed literal source receivers and exact applicability controls."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
import json
D=Path(__file__).resolve().parent

def schedule(w):
 O=0;I=-10**9;C=set();A=set();rows=[]
 for i,a in enumerate(w,1):
  C=(C if I>=O-4 else A)|{i};newI=max(O+a-4,I+a);A=C.copy()if newI>=O else A;I=newI;O=max(O,I);rows.append(dict(position=i,value=a,I=I,O=O,candidate=sorted(C),accepted=sorted(A)))
 return rows
fibres={};collision=None
for w in product([3,-1],repeat=6):
 if w[-1]!=-1:continue
 rows=schedule(w);last=rows[-1];key=last['I'],last['O']
 if key in fibres and fibres[key]['rows'][-1]['accepted']!=last['accepted']:collision=[fibres[key],dict(word=w,rows=rows)];break
 fibres[key]=dict(word=w,rows=rows)
assert collision
# Full changed same-event graph fibre, no selected representative.
vertices=range(6);inside=[list(combinations(range(3*b,3*b+3),2))for b in(0,1)];cross=list(product(range(3),range(3,6)));law=Counter()
for e0,e1 in product(*inside):
 for cs in combinations(cross,5):
  es=[e0,e1]+list(cs);deg=[[0,0]for _ in vertices]
  for i,j in es:deg[i][j//3]+=1;deg[j][i//3]+=1
  nxt=tuple(0 if a>b else 1 if b>a else i//3 for i,(a,b)in enumerate(deg));law[nxt]+=1
assert sum(law.values())==1134 and len(law)>1
# Genuine changed field reduced Artin-Schreier classes.
degrees=[18,19,20,21];bad=[]
for c in product(range(17),repeat=4):
 if any(c):
  lead=max(d for a,d in zip(c,degrees)if a)
  if lead%17==0:bad.append(c)
assert not bad
out=dict(schema='Theory382ReceiverControls-v1',source_score_state_collision=collision,numerical_scores_not_position_dictionary=True,graph_common_event=dict(internal_edges=[1,1],cross_edges=5,full_fine_count=1134,law=[dict(next=k,count=v,denominator=1134)for k,v in sorted(law.items())],original_recorder_box_dictionary=False),Artin_Schreier=dict(characteristic=17,reduced_degrees=degrees,nonzero_combinations=17**4-1,extension_degree=17**4,proof='Every nonzero F17 combination has leading degree18..21 prime to17. A rational Artin-Schreier coboundary with no finite poles has polynomial leading degree divisible17; hence classes independent.',original_Milnor_square=False),incoming_d2=dict(E20='Z',E01='Z',d2='multiplication3',surviving_target_quotient='Z/3',wrong_kernel_substitution='0',actual_source_SL2_spectral_sequence_identified=False),source_cellular_functor_guard=dict(chain_projection='X3 exterior q sends many genuine positive-dimensional cells to0; it is a valid chain map but not automatically a rank-preserving signed-cover functor or elementary collapse sequence.'),prismatic_new_producer='Root Theory382 supersingular E/F3 odd projector and true Nygaard T^s lattice flags, with no stable rank1 lift and shared homotopy. This lane supplies applicability feedback only; root owns proof/review and final exact pins.',automatic_promotions=0)
(D/'receiver-probes-v1.json').write_text(json.dumps(out,indent=2));print('source DP collision',[(z['word'],z['rows'][-1])for z in collision],'graph outcomes',len(law),'AS',17**4-1)
