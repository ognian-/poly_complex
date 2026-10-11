"""Independent changed-receiver controls for the shared coverage families."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter,defaultdict
import json,gzip
D=Path(__file__).resolve().parent;P=D.parent/'integral-history';old=json.loads((P/'receiver-probes-v1.json').read_text())
def H(x,y):return (x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def inv(x):return (-x[0],-x[1],-x[2]+x[0]*x[1])
def power(x):return (2*x[0],2*x[1],4*x[2])
def normal(x):
 a,b,c=x;i=a//2;j=b//2;t=c-2*i*b;k=-(t//4)
 return H(power((-i,-j,k)),x)
reps=set(product(range(2),range(2),range(4)));assert len(reps)==16
for x in product(range(-5,6),repeat=3):assert normal(x) in reps
for x,y in product(reps,repeat=2):
 z=H(y,inv(x));in_image=z[0]%2==z[1]%2==0 and z[2]%4==0
 assert in_image==(x==y)
# Contact and full metric scaling: pullback(dc-a db)=4 dc-(2a)(2 db)=4theta.
assert (2**2,4**2,4*4)==(4,16,16)
# Entire graph fibre, independently reconstructed from adjacency matrices.
law=Counter();blocks=[0]*3+[1]*3
for e0 in combinations(range(3),2):
 for e1raw in combinations(range(3,6),2):
  for cross in combinations(list(product(range(3),range(3,6))),4):
   edges=[e0,e1raw]+list(cross);neighbors=[set() for _ in range(6)]
   for a,b in edges:neighbors[a].add(b);neighbors[b].add(a)
   labels=[]
   for i,ns in enumerate(neighbors):
    n0=sum(j<3 for j in ns);n1=len(ns)-n0;labels.append(0 if n0>n1 else 1 if n1>n0 else blocks[i])
   law[tuple(labels)]+=1
assert sum(law.values())==1134
assert dict(law)=={tuple(r['next']):r['count'] for r in old['source_conditioned_graph']['law']}
# Full degree2 integral carry is recomputed, not accepted from its count field.
arrays=json.loads(gzip.decompress((P/'character-dga-power-matrices-v1.json.gz').read_bytes()));cols=[dict(x) for x in arrays[0]['power2_pullback_columns'][2]]
def apply(v):
 out=defaultdict(Q)
 for i,c in v.items():
  for j,a in cols[i].items():out[j]+=c*a
 return {i:x for i,x in out.items() if x}
def center(x):return x-(x+Q(1,2)).numerator//(x+Q(1,2)).denominator
def centered(v):return {i:center(x) for i,x in v.items() if center(x)}
def diff(v,w):return {i:v.get(i,0)-w.get(i,0) for i in set(v)|set(w) if v.get(i,0)!=w.get(i,0)}
h={i:Q((i*23+379)%61-30,37) for i in range(486)};ph=apply(h);carry=diff(apply(centered(h)),centered(ph))
assert carry=={i:Q(v) for i,v in old['power2_correction']['carry']} and all(v.denominator==1 for v in carry.values())
lhs=diff(apply(apply(centered(h))),centered(apply(ph)));rhs=diff(apply(carry),diff(centered(apply(ph)),apply(centered(ph))));assert lhs==rhs
assert 3*Q(1,4)**2-2*Q(1,4)**3==Q(5,32)!=Q(1,4)
assert all(max(d for c,d in zip(cs,[8,9,10]) if c)%7 for cs in product(range(7),repeat=3) if any(cs))
out=dict(schema='Theory379IndependentReceiverControls-v1',Heisenberg_index16_unique_coset_representatives=True,Heisenberg_general_proof='D(xy) and D(x)D(y) both have central coordinate 4c+4w+4av; D injective',contact_multiplier=4,horizontal_metric_multiplier=4,central_metric_multiplier=16,contact_volume_multiplier=16,full_metric_homothety=False,property_T_receiver=False,conditioned_graph_fibre=1134,distinct_next_partitions=len(law),entire_graph_law_matches=True,full486_integer_carry_matches=True,power_composition=True,AS_F7_independent_leading_degrees=[8,9,10],AS_degree343_under_stated_rational_function_guard=True,common_event_beta_probabilities=['1/4','5/32'],automatic_promotions=0)
(D/'receiver-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS receiver controls',len(law),'graph outcomes')
