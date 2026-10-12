from common_v1 import *
import runpy,json
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
ang=runpy.run_path(str(P/'angular_corner_v1.py'))['old']
rows=[]
for q in [8,9,10,11,12,13,14,15]:
 r=ang(dict(schema='Theory383FiniteAngular-v1',q=str(q),amplitude='1/1000'));rows.append(dict(q=q,status=r['status'],coefficient=r['entropy_defect_coefficient_upper'],gap=r['descent_gap_lower']))
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
ks=[jet(Q(c),Q(2),64,24)[1] for c in [1,2]]
# Origin in the triangle of the two damped feature vectors: exact cross products define weights.
competitors=[]
for nodes in [[Q(0),Q(1),Q(10)],[Q(0),Q(1,4),Q(2)],[Q(0),Q(1,2),Q(4)],[Q(0),Q(1),Q(4)]]:
 vs=[[ (ri(x)-k)*(-ri(c*x)).exp() for c,k in zip([1,2],ks)]for x in nodes]
 def cross(a,b):return a[0]*b[1]-a[1]*b[0]
 raw=[cross(vs[1],vs[2]),cross(vs[2],vs[0]),cross(vs[0],vs[1])];tot=sum(raw)
 if 0 in tot:continue
 weights=[v/tot for v in raw]
 if all(v.lower()>0 for v in weights):competitors.append(dict(nodes=list(map(str,nodes)),weights=list(map(enc,weights)),positive=True,formula='w=(cross(v1,v2),cross(v2,v0),cross(v0,v1))/sum, vj=(h1(xj),h2(xj)); exact algebra gives sum w v=0',target_is_original_continuous_law=False))
# Independent symbolic verification of finite Dirac commutator and Markov contrast.
from sage.all import matrix,SR,var
x,y,a,e,m=var('x y a e m');D=matrix(SR,[[0,a],[a,0]]);pi=matrix(SR,[[x,0],[0,y]]);assert D*pi-pi*D==matrix(SR,[[0,a*(y-x)],[a*(x-y),0]])
RCP=matrix(SR,[[SR(1)/2+e*m,SR(1)/2-e*m],[SR(1)/2-e*m,SR(1)/2+e*m]])
assert RCP*matrix(SR,2,1,[1,-1])==2*e*m*matrix(SR,2,1,[1,-1])
r=dict(angular_threshold_scan=rows,two_feature_atomic_competitors=competitors,finite_Dirac_commutator_verified=True,CP_roundtrip_contrast_verified=True,foxh_candidate_test=dict(proposal='constant-scale Gamma(alpha) Mellin finite-Gamma list',predicted_positive_moment_boundary='infinity',actual_original_u_positive_moment_boundary='1/2',conclusion='reject proposed list; general finite Fox-H remains pending'),automatic_promotions=0)
(P/'exact-primary-checks-v1.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(threshold=[(x['q'],x['status'])for x in rows],competitors=len(competitors))))
