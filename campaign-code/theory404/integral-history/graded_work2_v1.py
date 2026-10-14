from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,gzip
D=Path(__file__).parent;vs=list(product(range(3),repeat=4));axes={k:list(combinations(range(4),k))for k in range(5)};cells={k:[(v,I)for v in vs for I in axes[k]]for k in range(4)};ix={k:{a:i for i,a in enumerate(cc)}for k,cc in cells.items()}
def bd(k):
 M=matrix.zero(ZZ,len(cells[k-1]),len(cells[k]))
 for a,(v,I)in enumerate(cells[k]):
  for q,i in enumerate(I):
   J=tuple(j for j in I if j!=i);w=list(v);w[i]=(w[i]+1)%3;M[ix[k-1][tuple(w),J],a]+=(-1)**q;M[ix[k-1][v,J],a]-=(-1)**q
 return M
b={k:bd(k)for k in[1,2,3]};M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];c0=b[1].T;lookup={tuple(row):i for i,row in enumerate(c0.rows())};P=matrix.zero(ZZ,324)
for j,row in enumerate(B.rows()):
 if tuple(row)in lookup:P[j,lookup[tuple(row)]]=1
 else:P[j,lookup[tuple(-row)]]=-1
assert P*P.T==identity_matrix(ZZ,324) and P*c0==B
d0=B;d1=b[2].T*P.T;d2=b[3].T;assert d1*d0==0 and d2*d1==0
W=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L0=B.T*W*B;L1=B*B.T*W+W.inverse()*d1.T*d1;L2=d1*W.inverse()*d1.T+d2.T*d2;assert L1*d0==d0*L0 and L2*d1==d1*L1
# Integral cut cocycles; ordered Serre cubical cup for constant-axis cut functions.
ones=[]
for i in range(4):ones.append(vector(ZZ,[int(I==(i,)and v[i]==2)for v,I in cells[1]]))
assert all(b[2].T*z==0 for z in ones)
cup=[]
for i,j in combinations(range(4),2):
 z=vector(ZZ,[int(I==(i,j)and v[i]==2 and v[j]==2)for v,I in cells[2]]);assert b[3].T*z==0;cup.append(z)
# Integration over each ordered coordinate torus at other coordinates0.
period=matrix(ZZ,6,486)
for q,I in enumerate(axes[2]):
 for a,(v,J)in enumerate(cells[2]):
  if J==I and all(v[k]==0 for k in range(4)if k not in I):period[q,a]=1
assert period*matrix(ZZ,cup).T==identity_matrix(ZZ,6)
ranks=[b[k].rank()for k in[1,2,3]];betti=[81-ranks[0],324-ranks[0]-ranks[1],486-ranks[1]-ranks[2],324-ranks[2]];assert betti==[1,4,6,84]
# Original marked degree3 classes survive as marked H3 in this explicit dual3skeleton.
# This is a dual finite complex, not the original physical cable's closed domain.
enc=lambda m:{'shape':list(m.dimensions()),'entries':[[int(i),int(j),str(v)]for (i,j),v in sorted(m.dict().items())]}
out={'schema':'Theory404ActualWork2GradedHeatExtension-v1','receiver':'Dual cubical3-skeleton on the actual81 puncture vertices and actual324 weighted Work2 graph edges','dual_edge_signed_permutation':enc(P),'d0':enc(d0),'d1':enc(d1),'d2':enc(d2),'degree1_metric':enc(W),'betti':betti,'original_L81_exact':True,'heat_chain_intertwining_degrees01':True,'six_integral_cup_periods':[[int(x)for x in row]for row in(period*matrix(ZZ,cup).T).rows()],'primitives':[list(map(int,z))for z in ones],'degree2_cups':[list(map(int,z))for z in cup],'guard_hostile':'Erasing d1,d2 reduces to a graph and destroys all six H2 cup classes; heat generators are chain-compatible but generally not derivations of cup at finite time.','original84_mark_guard':'The dual complex has H3rank84; an explicit original marked H3 identification still requires original attachment/diagonal comparison. Equal ranks alone do not identify original marks.','analytic_guard':'Finite weighted Hodge heat extends actual original L81. It does not identify the dynamic cable Laplacian, physical force, continuum domain, original full-state clock or native recorder.','automatic_promotions':0}
(D/'graded-work2-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True,default=int)+'\n').encode(),mtime=0));print('PASS actualL81 gradedheat; betti',betti,'six integral cups')
