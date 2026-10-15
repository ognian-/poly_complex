"""Independent exact9-state construction and changed Hermitian delayed control."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def mm(a,b):return [[sum(x*y for x,y in zip(row,col))for col in zip(*b)]for row in a]
def inv(a):
 n=len(a);m=[row[:]+[Q(i==j)for j in range(n)]for i,row in enumerate(a)]
 for j in range(n):
  k=next(k for k in range(j,n)if m[k][j]);m[j],m[k]=m[k],m[j];d=m[j][j];m[j]=[v/d for v in m[j]]
  for i in range(n):
   if i!=j:
    c=m[i][j];m[i]=[x-c*y for x,y in zip(m[i],m[j])]
 return [r[n:]for r in m]
def network(v):
 m=[[Q(0)for j in range(9)]for i in range(9)]
 for x in range(3):
  for y in range(3):
   i=3*x+y
   for u in range(3):
    if u!=x:m[i][i]+=v[0];m[i][3*u+y]-=v[0]
    if u!=y:m[i][i]+=v[1];m[i][3*x+u]-=v[1]
 return m
def pair(a,b):
 Li,Le=network(a),network(b);M=[[Li[i][j]+Le[i][j]+Q(1,9)for j in range(9)]for i in range(9)]
 B=mm(mm(Li,inv(M)),Le)
 assert all(sum(r)==0 for r in B)and all(B[i][j]==B[j][i]for i in range(9)for j in range(9))
 formula=(a[0]*b[1]-b[0]*a[1])**2/(3*(a[0]+b[0])*(a[1]+b[1])*sum(a+b))
 assert B[0][4]==formula
 return B,Le,formula
B,Le,positive=pair([Q(3),Q(5)],[Q(2),Q(7)]);assert positive==Q(121,3060)>0
C,Lc,zero=pair([Q(3),Q(15,2)],[Q(2),Q(5)]);assert zero==0 and C==[[Q(3,5)*v for v in r]for r in Lc]
assert all(C[i][j]<=0 for i in range(9)for j in range(9)if i!=j)
# Changed specified Hermitian marking y=3, with unequal factor resistances.
r=[Q(2),Q(18),Q(5),Q(45)];assert r[1]==9*r[0]and r[3]==9*r[2]
a=[1/v for v in r];_,_,hermitian_obstruction=pair(a[:2],[Q(1),Q(1)]);assert hermitian_obstruction>0
# Generic variational lower comparison extends the earlier delayed theorem.
gap=Q(3)*min(a)/(1+min(a));assert gap==Q(3,46)
t=Q(70);S=sum((gap*t)**k/Q(factorial(k))for k in range(11));assert S>80
out=dict(schema='Theory415IndependentProductBidomainReview-v1',status='PASS',primary_derivation=pin('campaign-code/theory415/root/bidomain-metric/derivation-v1.md'),primary_probe=pin('campaign-code/theory415/root/bidomain-metric/probe-output-v1.json'),review_script=pin(str(Path(__file__).relative_to(R))),changed_pair=dict(a=['3','5'],b=['2','7'],exact_9_by_9_mixed_entry=str(positive),non_Markov=True),changed_proportional_pair=dict(a=['3','15/2'],b=['2','5'],ratio='3/2',exact_B_equals_three_fifths_Le=True,offdiagonal_nonpositive=True),changed_Hermitian_pair=dict(y='3',resistances=list(map(str,r)),exact_axes01_quotient_entry=str(hermitian_obstruction),uniform_extracellular=True,all_time_Markov=False),changed_delayed_control=dict(vertices=81,variational_gap=str(gap),sufficient_time=str(t),exp_lower=str(S),strict_entropy_factor_upper=str(80/S),positive_heat_entry_floor=str((1-80/S)/81),actual81_matrix_exponential_computed=False),claimed_domain='Positive axis-constant conductances on C3^d; inverse-period corollary uses specified tau=iy marking and uniform extracellular graph.',original_noncommuting_matrix_replaced=False,original_optimizer_preserved=False,original_geometric_state_map_supplied=False,protected_source_credit=0,independent_family_execution_credit=0,new_whole_closures=0,automatic_promotions=0)
(O/'bidomain-metric-review-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out,indent=2))
