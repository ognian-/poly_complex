"""Parallel transport of the current gasket perturbations and metric rigidity."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory394/root'))
from gasket_perturbation_service_v1 import execute
def get(a,b):return execute(dict(schema='Theory394GasketPerturbationInput-v1',alpha=str(a),beta=str(b),receiver='declared-rational-perturbation-of-six-cell-gasket'))
def main():
 params=[(0,0),(1,0),(0,1),(1,1),(2,QQ(1)/2),(-1,-1)];data=[get(a,b)for a,b in params];rows=[]
 for j,x in enumerate(data):
  for k,y in enumerate(data):
   ix=matrix(QQ,x['perturbed_inclusion']);px=matrix(QQ,x['perturbed_projection']);iy=matrix(QQ,y['perturbed_inclusion']);py=matrix(QQ,y['perturbed_projection'])
   dx=matrix(QQ,x['effective_differential']);dy=matrix(QQ,y['effective_differential']);P=ix*px;Q=iy*py
   assert py*ix==px*iy==matrix.identity(QQ,4)
   assert P*Q*P==P and Q*P*Q==Q and (P*Q).trace()==4
   assert (dx==dy)==(params[j][0]*params[j][1]==params[k][0]*params[k][1])
   rows.append(dict(source=list(map(str,params[j])),target=list(map(str,params[k])),retained_transport='I4',chain_defect_rank=int((dy-dx).rank()),projection_difference_rank=int((P-Q).rank()),positive_common_orthogonal_metric_possible=(P==Q)))
 assert all(r['positive_common_orthogonal_metric_possible']==(r['source']==r['target'])for r in rows)
 out=dict(schema='Theory395PerturbationParallelMetric-v1',automatic_promotions=0,rows=rows,
  general_transport='For every alpha,beta and alpha_prime,beta_prime, p_prime i=I: p h=0, h i=0 and h²=0 kill every cross term in p(1-delta_prime h)(1-h delta)i. Transport has identity holonomy on the abstract retained vector bundle. It is a chain map precisely when alpha beta=alpha_prime beta_prime, because the effective retained differential differs only by-alpha beta.',
  stronger_metric_obstruction='No positive inner product on the common six-cell ambient space can make two distinct perturbed projections simultaneously orthogonal, even without the old B/Bt commutation constraint. They satisfy P Q P=P and Q P Q=Q. For orthogonal projections, ||Qv||=||v|| for v in imP follows, hence imP⊂imQ; equal rank gives P=Q. The converse for identicalP uses its split metric.',
  mathematical_scope='Actual current rational gasket perturbation family; abstract identity holonomy does not supply chain transport between different effective products, nor a common positive ambient metric. Original prescribed attachment diagram/Work2 metric still requires its actual arrows.',
  discovery='Flat transport, chain compatibility and common metric compatibility are independent tests: equal nonzero products supply the first two and still fail the third for distinct parameters.',
  source_application='Changed two-receiver application of the finite HPL formulas, not a replay of the previous single-projection original-B/Bt obstruction.',
  guard='These are declared changed differentials. No original geometric attachment, integral cycle map, polarization or simultaneous fixed-objective optimizer is inferred.')
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/perturbation-parallel-metric-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('36 pair comparisons: flat transport, product chain guard, stronger common-metric obstruction',flush=True)
if __name__=='__main__':main()
