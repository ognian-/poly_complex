from pathlib import Path
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
import json
B=Path('campaign-code/theory381/integral-history');O=Path('campaign-code/theory381/review-integral');d=json.loads((B/'receiver-probes-v1.json').read_text());r=json.loads((B/'recorder-initialized-obstruction-v1.json').read_text())
def encode(w,m):return m**len(w)+sum(x*m**i for i,x in enumerate(w))
def decode(s,m):
 w=[]
 while s>1:w.append(s%m);s//=m
 assert s==1;return w
for t in r['actual_initialized_triples']:
 s,h=t['initialized'];w=decode(s,2);assert w==t['word'];n=len(w);p=s%4;production=[s%2];out=[s//4+2**(n-2)*(encode(production,2)-1),4*h+p];assert out==t['output'];back=[4*(out[0]-2**(n-2)*(encode(production,2)-1))+p,(out[1]-p)//4];assert back==[s,h]
for t in r['actual_two_tail_state_collision']:
 s,h=t['initial'];assert encode(t['word'],2)==s;assert [s//4+2**(len(t['word'])-2)*(encode([s%2,s%2],2)-1),4*h+s%4]==t['output']
# All graph states under exactly one edge within each block and four crossedges.
law=Counter();left=list(combinations(range(3),2));right=list(combinations(range(3,6),2));cross=list(product(range(3),range(3,6)))
for a,b,C in product(left,right,combinations(cross,4)):
 adj=[[]for _ in range(6)]
 for u,v in (a,b)+C:adj[u].append(v);adj[v].append(u)
 nxt=[]
 for i,nb in enumerate(adj):
  signed=sum(1 if v<3 else -1 for v in nb);nxt.append(0 if signed>0 else 1 if signed<0 else int(i>=3))
 law[tuple(nxt)]+=1
assert sum(law.values())==1134 and len(law)==36
assert law==Counter({tuple(r['next']):r['count']for r in d['conditional_graph_fibre']['law']})
assert [h for h in range(27)if 9*h%27==9]==list(range(1,27,3));assert not [h for h in range(27)if 9*h%27==9 and h%9==2]
# Highest term of any nonzero combination has degree14..17, none divisible by13.
combos=0
for cs in product(range(13),repeat=4):
 if any(cs):assert max(j+14 for j,c in enumerate(cs)if c)%13;combos+=1
assert combos==28560
# Exact contact composition including det=-1 and non-unimodular admissible matrices.
def mm(M,N):return [[sum(M[i][k]*N[k][j]for k in range(2))for j in range(2)]for i in range(2)]
def lift(M,z):
 A,B=M[0];C,D=M[1];a,b,c=z;return (A*a+B*b,C*a+D*b,(A*D-B*C)*c+F(A*C*a*a+B*D*b*b,2)+B*C*a*b)
ms=[[[1,2],[0,1]],[[0,1],[1,0]],[[3,2],[2,2]]];checks=0
for M,N,z in product(ms,ms,product(range(-2,3),repeat=3)):
 assert lift(mm(M,N),z)==lift(M,lift(N,z));checks+=1
out=dict(schema='Theory381IndependentControls-v1',status='PASS',initialized_marker_step_inverse=3,history_collision=True,exact_graph_fibre=1134,coarse_outcomes=36,graph_law_equal=True,Artin_Schreier_nonzero_combinations=combos,Artin_Schreier_guard='For a rational Artin-Schreier coboundary with a polynomial right side, no finite poles are possible, so it is polynomial; its positive leading degree is divisible by13. The displayed reduced classes are independent.',retained_Z27_upper_count=9,retained_Z27_chosen_lower_lifts=0,contact_composition_checks=checks,automatic_promotions=0)
(O/'independent-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent controls')
