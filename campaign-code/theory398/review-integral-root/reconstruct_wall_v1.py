"""Receiver-local rational validation of the new Work2 chamber and phase."""
import json,gzip
from pathlib import Path
from sage.all import QQ,matrix,vector,PolynomialRing,ceil,floor
D=Path(__file__).resolve().parent;R=D.parents[2]
def load(p):
 p=R/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz' else p.read_bytes())
j=load('campaign-code/theory398/integral-history/work2-next-wall-v1.json')
P=PolynomialRing(QQ,'t');t=P.gen();lo,hi=map(QQ,j['global_interval'])
marks=matrix(QQ,load('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])
A=marks.transpose();ind=list(A.transpose().pivots());Ar=A.matrix_from_rows(ind)
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
x=vector(P,[P(z)for z in j['full324']]);u=vector(P,[x[i]/w[i]for i in range(324)]);rad=P(j['radius'])
active=[(i,1 if u[i]==rad else -1)for i in range(324)if u[i] in [rad,-rad]]
free=[i for i in range(324)if i not in {a for a,_ in active}]
previous=load('campaign-code/theory397/integral-history/work2-next-wall-v1.json')
assert A*x==A*vector(P,[P(z)for z in previous['full324']])
assert all(abs(q(e))<=rad(e) for q in u for e in [lo,hi])
for endpoint,lam in zip([lo,hi],j['endpoint_multipliers']):
 grad=2*vector(QQ,[q(endpoint)for q in u])+B.transpose()*vector(QQ,lam)
 assert all(grad[i]==0 for i in free)
 assert all(sign*grad[i]<=0 for i,sign in active)
old=load('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz')
winner=old['all_secondary_results'][old['winner_indices'][0]];n=vector(QQ,winner['integer_periods'])
period=A*x+n;E=u*u
orig=load('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz')
p0=vector(QQ,orig['periods']);r0=QQ(orig['feasible_radius'])
gaps={r['index']:r for r in j['all80_energy_gaps']}
assert len(gaps)==80
for row in old['all_secondary_results']:
 if row['index']==winner['index']:continue
 uv=vector(QQ,row['scaled_minimizer']);lam=vector(QQ,row['equality_multipliers'])
 grad=2*uv+B.transpose()*lam;mus=[-sg*grad[i]for i,sg in row['active_bounds']]
 lower=QQ(row['energy'])-sum(lam[k]*(period[i]-p0[i])for k,i in enumerate(ind))-sum(mus)*(rad-r0)
 gap=lower-E
 assert gap==P(gaps[row['index']]['gap']) and min(gap(lo),gap(hi))>0
 assert gap.degree()<=2 and gap[2]<=0
for row in j['all162_exclusions']:
 y=vector(QQ,row['dual']);assert sum(abs(v)*ww for v,ww in zip(y*A,w))<=1
 gap=y*(period-vector(QQ,row['integer_periods']))-rad
 assert gap==P(row['gap']) and min(gap(lo),gap(hi))>0
glob=load('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz')
for i,box in enumerate(glob['integer_boxes']):
 bound=sum(abs(A[i,j])*w[j]for j in range(324))/18
 assert set(range(ceil(min(period[i](lo),period[i](hi))-bound),floor(max(period[i](lo),period[i](hi))+bound)+1)).issubset(box)
# Primary dual must certify the same minimax radius.
y=vector(QQ,j['phase_polyhedron']['primary_dual'])
assert sum(abs(v)*ww for v,ww in zip(y*A,w))==1 and y*(period-n)==rad
assert hi<QQ(j['next_primal_boundary'])
changed=load('campaign-code/theory398/integral-history/work2-independent-phase-v1.json')
p=changed['phase'];xx=vector(QQ,p['full324_minimizer']);pp=vector(QQ,p['full85_periods']);rr=QQ(p['radius']);uu=vector(QQ,[xx[i]/w[i]for i in range(324)])
assert A*xx==pp-n and max(map(abs,uu))<=rr and y*(pp-n)==rr
lm=vector(QQ,p['multipliers']);gradient=2*uu+B.transpose()*lm
assert all(gradient[i]==0 for i in range(324)if abs(uu[i])<rr)
assert all(uu[i]*gradient[i]<=0 for i in range(324)if abs(uu[i])==rr)
assert len(changed['all80gaps'])==80 and all(QQ(q)>0 for q in changed['all80gaps'])
assert len(changed['all162gaps'])==162 and all(QQ(q)>0 for q in changed['all162gaps'])
out=dict(schema='Theory398IndependentWork2WallReview-v1',automatic_promotions=0,literal_mark_matrix_reconstructed=True,exact_endpoint_KKT=True,all80_competing_energy_bounds_recomputed=True,all162_primary_exclusions_recomputed=True,all85_sector_boxes=True,global_243_sector_cover=True,changed_phase_KKT_and_primary_dual=True,interval=list(map(str,[lo,hi])),review_limit='The endpoint feasibility and positive interval are independently checked. Maximality beyond the dual endpoint additionally consumes the saved exact PPL optimization; no independent dual infeasibility ray is printed.',whole_parent_closed=False)
(D/'work2-wall-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Work2 endpoint KKT, full 243-sector certificate, independent phase',flush=True)
