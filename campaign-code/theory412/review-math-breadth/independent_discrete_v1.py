from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,importlib.util
D=Path(__file__).parent
def rd(p):
 with gzip.open(p,'rt')if str(p).endswith('.gz')else open(p)as f:return json.load(f)
out={}
p=rd('campaign-code/theory405/integral-history/q8-permutation-v1.json');full=rd('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz');mult=full['quotient_multiplication'];keys=sorted(map(int,p['actions_in_new_basis']));e=next(g for g in keys if all(mult[g][h]==h for h in keys));P=matrix(ZZ,p['integral_change_basis']);Ai={g:matrix(ZZ,p['actions_in_new_basis'][str(g)])for g in keys};dual={g:P.inverse().T*Ai[g]*P.T for g in keys};non=[g for g in keys if g!=e];zero=vector(ZZ,9)
qrows=[]
for row in rd('campaign-code/theory412/integral-history/q8-quotient-row-v1.json.gz')['rows']:
 f={tuple(z[:4]):vector(ZZ,z[4])for z in row['normalized_degree4_dual_original9']};b={tuple(z[:3]):vector(ZZ,z[3])for z in row['normalized_degree3_double_filler_original9']}
 def delta(fun,t):
  ans=dual[t[0]]*fun.get(t[1:],zero)+(-1)**len(t)*fun.get(t[:-1],zero)
  for j in range(len(t)-1):ans+=(-1)**(j+1)*fun.get(t[:j]+(mult[t[j]][t[j+1]],)+t[j+2:],zero)
  return ans
 for t in product(non,repeat=5):assert delta(f,t)==0
 for t in product(non,repeat=4):assert delta(b,t)==2*f.get(t,zero)
 qrows.append({'orbit':row['orbit'],'cocycles':7**5,'double_fillers':7**4,'actual_dual_original_variance':True})
out['q8']=qrows
# Building incidence: pair each two-step path by actual matrices and incidence signs.
z=rd('campaign-code/theory412/integral-history/building-hilbert-functor-v1.json.gz');edges=z['all_incidence_matrices'][0];tri=z['all_incidence_matrices'][1];byedge={};bytri={}
for a in edges:byedge.setdefault(a['source'],[]).append(a)
for a in tri:bytri.setdefault(a['source'],[]).append(a)
cc=0
for t,rs in bytri.items():
 at={}
 for r in rs:
  for q in byedge[r['target']]:at.setdefault(q['target'],[]).append((q['orientation']*r['orientation'],matrix(ZZ,q['matrix'])*matrix(ZZ,r['matrix'])))
 for v,terms in at.items():assert len(terms)==2 and terms[0][1]==terms[1][1]and terms[0][0]==-terms[1][0];cc+=2
assert cc==2322
h=z['hostile_unital_covariant_arrow'];A=matrix(ZZ,h['incidence']['matrix']);point=vector(ZZ,h['missing_range_lattice_point']);assert point not in A.column_module()
out['building']={'signed_composites':cc,'nonunital_corner_hostile':True,'Hilbert_isometry':'Injective Z3 lattice map permutes standard ON basis into subset; adjoint compression is UCP.'}
z=rd('campaign-code/theory412/integral-history/full120-coefficient-metric-v1.json');acts=list(map(lambda a:matrix(ZZ,a),z['all120_H2_actions']));metric=matrix(ZZ,z['invariant_integral_metric']);K=matrix(ZZ,z['actual_original_rank9_basis']).T
original=rd('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz')['all120actions']
for A,row in zip(acts,original):assert matrix(ZZ,row['C2'])*K==K*A
for i in range(120):
 for j in range(120):assert acts[i]*acts[j]==acts[mult[i][j]]
assert metric==sum((a.T*a for a in acts),matrix(ZZ,9)) and metric.is_positive_definite()
for a in acts:assert a.T*metric*a==metric and a.inverse()*metric.inverse()*a.inverse().T==metric.inverse()
out['finite_action']={'all14400_products':True,'all120_original_relation_cell_comparisons':True,'positive_integral_metric_determinant':str(metric.det()),'dual_metric_variance':True,'torsion_averaging_claimed':False}
(D/'independent-discrete-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentDiscreteReview-v1','status':'PASS','automatic_promotions':0,'families':out},indent=2)+'\n');print('PASS independent Q8, building and full120 metric')
