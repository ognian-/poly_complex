"""Independent upper witness and an intermediate-object hostile correction."""
from pathlib import Path
from itertools import product
from sage.all import QQ,matrix,vector,PolynomialRing
import json
D=Path(__file__).parent;ROOT=D.resolve().parents[2]
def read(p):return json.loads((ROOT/p).read_bytes())
s=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
old=read('campaign-code/theory395/integral-history/work2-new-chamber-v1.json');wall=read('campaign-code/theory396/integral-history/work2-next-wall-v1.json');new=read('campaign-code/theory396/integral-history/work2-postwall-release-v1.json')['results'][0]
R=PolynomialRing(QQ,'t');t=R.gen();u=vector(R,[R(x)/w[i]for i,x in enumerate(wall['full324'])]);newu=vector(QQ,[QQ(x)/w[i]for i,x in enumerate(new['full324_minimizer'])]);tt=QQ(new['t']);v=newu-vector(QQ,[x(tt)for x in u]);j=new['removed'];act=dict(old['active_bounds']);assert j==167 and v[j]*act[j]<0
v/=abs(v[j]);assert B*v==0 and all(v[i]==0 for i in act if i!=j) and act[j]*v[j]==-1
derivative=2*u*v;endpoint=QQ(wall['global_interval'][1]);assert derivative(endpoint)==0 and derivative[1]<0
# Independently reconstruct the multiplier Farkas implication: summing free
# equality gradients with v and the one inward inequality gives 2u.v>=0.
assert derivative==derivative[1]*(t-endpoint)
vs=list(product(range(3),repeat=4));zero=(0,0,0,0);e=(1,0,0,0)
def image(m,v,w,n):return tuple((m*w[i])//3-(m*v[i])//3+m*n[i]for i in range(4))
hostiles=[]
for m in [2,3,6,7,9]:
 solutions=[]
 for ww in vs:
  if any(m*x%3 for x in ww):continue
  nums=tuple(e[i]-(m*ww[i])//3 for i in range(4))
  if all(x%m==0 for x in nums):solutions.append({'object':list(ww),'winding':[x//m for x in nums]})
 if m==3:
  assert solutions==[{'object':list(e),'winding':list(zero)}]
  assert image(3,zero,e,zero)==e and image(3,e,zero,zero)==tuple(-x for x in e)
  assert not any(tuple(m*x%3 for x in ww)==e for ww in vs)
 else:assert not solutions
 hostiles.append({'power':m,'target_loop_factor_winding':list(e),'all_intermediate_object_lifts':solutions,'corrected_failure':'factor target identity through object e0, absent from object image'if m==3 else'original loop factor has no lift even allowing all intermediate objects'})
out={'schema':'Theory396IndependentWallUpperAndGroupoidCorrection-v1','automatic_promotions':0,'wall_upper':{'type':'exact rational necessary-condition / separating feasible direction','released_coordinate':j,'normalized_scaled_direction':list(map(str,v)),'all_equality_rows_annihilated':True,'other_active_coordinate_entries_zero':True,'inward_entry':str(v[j]),'directional_derivative':str(derivative),'slope':str(derivative[1]),'unique_zero':str(endpoint),'conclusion':'For any putative KKT multipliers on the retained branch, the weighted sum of free gradient equations and the coordinate167 inward inequality requires 2u(t).v>=0. This fails for every t>endpoint. Together with the endpoint feasibility certificate this proves the genuine maximal multiplier wall; no optimizer recomputation or numerical LP is used.'},'groupoid':{'finding':'Original m=3 no-lift witness fails when intermediate source objects are allowed; broader non-Conduche conclusion has a different exact object obstruction.','all_cases':hostiles,'original_identity_inclusion_unchanged':True}}
(D/'wall-upper-and-groupoid-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS exact all-multiplier upper witness and corrected 81-object power controls')
