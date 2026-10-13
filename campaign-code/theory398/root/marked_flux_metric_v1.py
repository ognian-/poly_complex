"""Exact literal Work2 flux/conditional-positivity probes; no smooth realization inferred."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ, matrix, vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[str(x) for x in r] for r in A.rows()]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 mp='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json';wp='campaign-code/theory397/root/work2-translation-metric-v1.json'
 M=matrix(QQ,json.loads((R/mp).read_bytes())['full_marked_comparison']['columns']);J=json.loads((R/wp).read_bytes());G=matrix(QQ,J['independent_weighted_chain_Gram']);K=matrix(QQ,J['period_energy_matrix'])
 W=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);B=M[:,:81];L=B.transpose()*W*B
 assert L.rank()==80 and L*vector(QQ,[1]*81)==0
 assert all(sum(v*v for v in row)==2 and sorted(v for v in row if v)==[-1,1] for row in B.rows())
 assert len(set(tuple(row)for row in B.rows()))==324
 assert L[:80,:80]==G[:80,:80]
 # Optimize ambient four periods, rather than silently fix their fluxes to zero.
 kbb=K[:80,:80];kbt=K[:80,80:];ktt=K[80:,80:]
 S=kbb-kbt*ktt.inverse()*kbt.transpose();assert S==G[:80,:80].inverse()
 ambient_min=-ktt.inverse()*kbt.transpose()
 negatives=[(i,j,str(L[i,j]))for i in range(81)for j in range(i+1,81)if L[i,j]<0]
 zeros=[(i,j)for i in range(81)for j in range(i+1,81)if L[i,j]==0]
 assert len(negatives)==324 and len(zeros)==2916 and all(L[i,j]<=0 for i in range(81)for j in range(81)if i!=j)
 # Retained mark convex rigidity: each row is a distinct vertex on one Euclidean sphere.
 # P>=0, P1=1 and PB=B imply sum_j Pij ||b_j-b_i||²=0, hence Pij=deltaij.
 witness=next((i,j)for i,j in zeros)
 # Positive weighted block average is selfadjoint in actual W, but loses boundary marks.
 pairs=[(0,1),(0,3),(1,2)]
 avg=[]
 for i,j in pairs:
  Q=matrix.identity(QQ,324);den=W[i,i]+W[j,j]
  for r in [i,j]:
   for c in [i,j]:Q[r,c]=W[c,c]/den
  assert Q*Q==Q and Q*vector(QQ,[1]*324)==vector(QQ,[1]*324)
  assert Q.transpose()*W==W*Q and Q*B!=B
  avg.append(dict(block=[i,j],weights=[str(W[i,i]/den),str(W[j,j]/den)],mark_defect_rank=int((Q*B-B).rank()),integral=False))
 out=dict(schema='Theory398MarkedFluxMetric-v1',automatic_promotions=0,inputs=[pin(mp),pin(wp)],
 actual_receiver='Literal original Work2 324 degree-three cells, 81 puncture-boundary columns and four ambient torus marks; coordinate order unchanged.',
 boundary_capacitance=enc(L),independent_flux_energy_after_optimizing_ambient=enc(S),optimal_ambient_period_map=enc(ambient_min),
 graph_edges=324,strict_negative_unordered_pairs=len(negatives),zero_unordered_pairs=len(zeros),zero_pair_witness=list(witness),
 all_rows_distinct_equal_squared_norm=2,positive_unital_all_boundary_mark_rigidity='If P has nonnegative entries, P1=1 and P B=B in the literal324 basis, then P=I. For each i sum_j Pij||b_j-b_i||²=0; every summand nonnegative and row patterns distinct.',
 weighted_positive_changed_blocks=avg,
 scalar_geometry_guard='A connected smooth scalar conductor with capacitary puncture traces and radial rho=c_i r^alpha_i near each puncture, alpha_i>2, has strictly negative off-diagonal Dirichlet-to-Neumann capacitance. Its matrix cannot equal this sparse L. Written variational/barrier proof required; arbitrary degenerate, disconnected, nonlocal or constrained-domain metrics are not excluded.',
 current_authority='Exact rational finite calculation plus elementary positive-matrix proof; analytic geometric statement separately written and reviewed.',native_composition=False,whole_parent_closed=False)
 (D/'marked-flux-metric-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS sparse capacitance324edges2916zeros; actual Schur energy;324distinct mark rows;3weighted hostiles',flush=True)
if __name__=='__main__':main()
