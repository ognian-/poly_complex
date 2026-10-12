"""Actual off-diagonal Work2 vertices and globally bounded anisotropic wall."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P,sections,cycles=(M[k]for k in('C','P','sections','cycles'));D=Path(__file__).resolve().parent
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])])
def cochain(a,b):return C.add((harm,1),(sections['boundary',0],-a),(sections['boundary',1],-b),(sections['boundary',40],a),(sections['boundary',41],b))
zero=[0]*85;s1=[0]*85;s1[0]=-1;s1[41]=1;s1[81:]=[-1]*4;s2=s1.copy();s2[41]=0;s2[40]=1
rows=[]
for a,b in[(Q(2,5),Q(7,20)),(Q(9,20),Q(2,5)),(Q(12,25),Q(23,50)),(Q(1,2),Q(9,20))]:
 for n in(zero,s1,s2):
  f=cochain(a,b);pp=[Q(C.evaluate(f,z))-v for z,v in zip(cycles,n)];r=M['exact_sector'](pp,[Q(1)]*324,True);rows.append(dict(a=str(a),b=str(b),integer_periods=n,radius=str(r['radius']),residual=M['enc'](r['primal']),dual=[str(x)for x in r['dual']]));print('offdiag',a,b,'sector',0 if n==zero else(1 if n==s1 else 2),r['radius'],flush=True)
weights=[Q(1)+Q(i%3,4)for i in range(324)];star_norms=[sum(abs(v)*weights[j]for j,v in z.items())for z in cycles[:81]];adj=C.add((cycles[0],1),(cycles[1],1));adj_norm=sum(abs(v)*weights[j]for j,v in adj.items());print('weighted norms',max(star_norms),adj_norm,flush=True)
wr=[]
# t/zero norm is 2t/adj_norm; nonzero bound=(1-t)/max_star_norm.
wall=adj_norm/(2*max(star_norms)+adj_norm)
for t,n in[(Q(2,5),zero),(wall,zero),(wall,s1),(Q(1,2),s1)]:
 f=cochain(t,t);pp=[Q(C.evaluate(f,z))-v for z,v in zip(cycles,n)];r=M['exact_sector'](pp,weights,True);wr.append(dict(t=str(t),integer_periods=n,radius=str(r['radius']),residual=M['enc'](r['primal']),dual=[str(x)for x in r['dual']]));print('weighted',t,r['radius'],'target',2*t/adj_norm if n==zero else(1-t)/max(star_norms),flush=True)
out=dict(schema='Theory384Work2Offdiagonal-v1',offdiagonal=rows,weights=[str(w)for w in weights],star_weighted_norms=[str(x)for x in star_norms],adjacent_weighted_norm=str(adj_norm),weighted_wall=str(wall),weighted_vertices=wr,all_original_periods=85,original_top_cells=324,primitive_coordinates=486,automatic_promotions=0)
(D/'work2-offdiagonal-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
