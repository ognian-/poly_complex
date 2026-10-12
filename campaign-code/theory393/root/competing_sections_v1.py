"""Actual positive gasket sections: uniqueness obstructs competing retained choices."""
from pathlib import Path
import sys,json
from sage.all import QQ,matrix
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'campaign-code/theory392/root'))
from quotient_metric_sections_v1 import source,solve,splitmetric,enc

def main():
 rows=[]
 for name in ['a','b','c']:
  z=source(name);T=matrix(QQ,z['feasible_section']);p=matrix(QQ,z['projection']);B=matrix(QQ,z['boundary']);b=matrix(QQ,z['small_boundary']);G=matrix(QQ,z['metric']);S,detail=solve(z);W=S-T
  assert p*W==0 and B*W==W*b
  midpoint=(S+T)/2
  assert p*midpoint==matrix.identity(QQ,p.nrows()) and B*midpoint==midpoint*b
  energy=lambda H,A:(A.transpose()*H*A).trace()
  H=splitmetric(z,matrix.identity(QQ,p.nrows()))
  assert T.transpose()*H*W==0
  if W:
   assert energy(G,S)<energy(G,T) and energy(H,T)<energy(H,S)
   assert energy(H,midpoint)==(energy(H,S)+energy(H,T))/2-energy(H,W)/4
  rows.append(dict(name=name,dimensions=list(T.dimensions()),distinct=bool(W),difference_rank=int(W.rank()),retained_section=enc(T),original_metric_minimizer=enc(S),difference=enc(W),original_energies=[str(energy(G,T)),str(energy(G,S))],split_energies=[str(energy(H,T)),str(energy(H,S))],split_difference_energy=str(energy(H,W)),original_positive_minimizer=detail,midpoint_feasible=True))
 assert any(r['distinct']for r in rows)
 out=dict(schema='Theory393CompetingPositiveSections-v1',automatic_promotions=0,rows=rows,theorem='For one fixed surjection and one convex set of positive chain sections, two distinct retained sections cannot both minimize the same positive-definite quadratic energy. The feasible midpoint lowers the common alleged minimum by trace((S-T)^t H(S-T))/4>0.',scope='Actual Theory180 gasket inputs retained in Theory391; original stored metric and constructed split metric both checked. This proves incompatibility of the specified competing choices, not nonexistence of compatible metrics for different arrows.',source_mechanism='Schur constrained projection; the current stored input metric is compared literally. No assertion that all these shear metrics are geometric Cayley-Menger tensors.')
 (D/'experiments/competing-sections-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print([(r['name'],r['difference_rank'],r['original_energies'])for r in rows],flush=True)
if __name__=='__main__':main()
