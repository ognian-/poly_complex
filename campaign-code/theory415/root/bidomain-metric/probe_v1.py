from sage.all import *
from pathlib import Path
from hashlib import sha256
import sys,json,itertools
sys.path.insert(0,'apoly')
import theory345_overlap as graph
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
P=PolynomialRing(QQ,names=('a','b','c','d'));a,b,c,d=P.gens();F=P.fraction_field()
h=lambda x,y:F(x*y)/F(x+y)
defect=h(a+c,b+d)-h(a,b)-h(c,d)
formula=F((a*d-b*c)**2)/((a+b)*(c+d)*(a+b+c+d))
assert defect==formula
boundary=matrix(QQ,81,324)
for j in range(324):
 for i,x in graph.boundary(1,{j:1}).items():boundary[i,j]=x
axes=[matrix(QQ,81) for _ in range(4)]
for j in range(324):
 v=boundary.column(j);k=graph.decode_cell(1,j)[1][0];axes[k]+=v.column()*v.row()
assert sum(axes)==boundary*boundary.T
assert all(x*y==y*x for x in axes for y in axes)
pi=matrix(QQ,81,81,[QQ(1)/81]*81**2)
Q=matrix(QQ,81,9,lambda i,j:int(3*graph.VERTICES[i][0]+graph.VERTICES[i][1]==j))
assert Q.T*Q==9
pi2=matrix(QQ,9,9,[QQ(1)/9]*81)
two=[Q.T*axes[k]*Q/9 for k in range(2)]
assert all(axes[k]*Q==Q*two[k] for k in range(2))
assert all(axes[k]*Q==0 for k in range(2,4))
specs=[('isotropic',[2]*4,[1]*4,QQ(1)),
 ('Hermitian-y2',[1,QQ(1)/4,QQ(1)/2,QQ(1)/8],[1]*4,QQ(2)),
 ('square-Hermitian-unequal-factors',[1,1,QQ(1)/2,QQ(1)/2],[1]*4,QQ(1)),
 ('anisotropic-proportional-pair',[2,4,6,8],[1,2,3,4],None)]
cases=[]
for name,aa,bb,y in specs:
 aa=list(map(QQ,aa));bb=list(map(QQ,bb))
 li=sum(aa[k]*axes[k] for k in range(4));le=sum(bb[k]*axes[k] for k in range(4))
 B=li*(li+le+pi).inverse()*le
 assert B==B.T and B*vector(QQ,[1]*81)==0 and B.rank()==80
 assert li*le==le*li
 ratios=[aa[k]/bb[k] for k in range(4)];prop=len(set(ratios))==1
 positive=[(i,j,str(B[i,j])) for i in range(81) for j in range(i+1,81) if B[i,j]>0]
 assert bool(positive)==(not prop)
 if prop:assert B==ratios[0]/(1+ratios[0])*le
 L2i=aa[0]*two[0]+aa[1]*two[1];L2e=bb[0]*two[0]+bb[1]*two[1]
 B2=L2i*(L2i+L2e+pi2).inverse()*L2e
 assert B*Q==Q*B2
 exact=F(formula)(a=aa[0],b=bb[0],c=aa[1],d=bb[1])/3
 assert B2[0,4]==exact
 pair_witnesses=[]
 for i,j in itertools.combinations(range(4),2):
  z=(aa[i]*bb[j]-bb[i]*aa[j])**2/(3*(aa[i]+bb[i])*(aa[j]+bb[j])*(aa[i]+bb[i]+aa[j]+bb[j]))
  if z>0:pair_witnesses.append(dict(axes=[i,j],mixed_offdiagonal=str(z)))
 assert bool(pair_witnesses)==(not prop)
 metric=None
 if y is not None:
  rr=[1/x for x in aa];G=diagonal_matrix(QQ,[r/9 for r in rr]);J=block_diagonal_matrix([matrix(QQ,[[0,-y],[1/y,0]])]*2)
  assert J.T*G*J==G
  metric=dict(resistances=list(map(str,rr)),tau_imaginary_part=str(y),seam_metric=list(map(str,G.diagonal())),Hermitian=True)
 cases.append(dict(name=name,intracellular_axes=list(map(str,aa)),extracellular_axes=list(map(str,bb)),ratios=list(map(str,ratios)),all_time_coordinate_Markov=prop,positive_unordered_entries=len(positive),positive_witness=positive[0] if positive else None,pair_obstructions=pair_witnesses,quotient_axes01_mixed_entry=str(exact),exact_intertwiner=True,metric=metric))
out=dict(schema='Theory415ChangedAxisBidomainMetricCriterion-v1',status='PASS',automatic_promotions=0,actual_vertices=81,actual_edges=324,source='2609.18351v1 graph bidomain operator, main.tex285-347',symbolic_parallel_sum_defect=str(formula),two_axis_mixed_offdiagonal='(a_i*b_j-b_i*a_j)^2 / [3*(a_i+b_i)*(a_j+b_j)*(a_i+b_i+a_j+b_j)]',criterion='For positive axis-constant conductances on C3^d, -B is coordinate-Markov iff a_i/b_i is constant across axes.',Hermitian_intersection='Uniform extracellular conductance and diagonal inverse-period metric with tau=iy: all-time Markov and Hermitian hold together iff y=1 and all four resistances agree.',cases=cases,pins=[pin(__file__),pin(D/'prospective-v1.json'),pin(D/'source-window-v1.txt'),pin(D/'atlas-query-v1.json'),pin('apoly/theory345_overlap.py'),pin('campaign-code/theory415/integral-history/inverse-metric-v1.json')],original_noncommuting_bidomain_replaced=False,original_E_identified=False,old_optimum_preserved=False,new_source_body_credit=0)
(D/'probe-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS exact parallel-sum ratio identity; four81vertex cases; two-coordinate quotient; restricted Hermitian intersection')
