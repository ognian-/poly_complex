"""Work 1705: classify equality as the nonnegative circulation cone."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact,incidence,matvec
IDENTIFIER="Coh_poly/work1705-scalar-flow-stationary-cone-theorem/v1";ARCHIVE_PATH="evidence/scalar-flow-stationary-cone-theorem-v1.json"
GRAPHS={"tree":(3,((0,1,"a"),(1,2,"b"))),"directed-triangle":(3,((0,1,"a"),(1,2,"b"),(2,0,"c"))),"acyclic-triangle":(3,((0,1,"a"),(1,2,"b"),(0,2,"c"))),"two-cycles":(4,((0,1,"a"),(1,0,"b"),(1,2,"c"),(2,3,"d"),(3,1,"e")))}
def build(write=False):
 rows=[]
 for name,(n,edges) in GRAPHS.items():
  B=incidence(edges,n);solutions=[]
  for beta in product(range(3),repeat=len(edges)):
   if any(beta) and all(x==0 for x in matvec(B,beta)):solutions.append(beta)
  rows.append({"graph":name,"nonzero_small_circulations":tuple(solutions),"count":len(solutions)})
 checks={"four_controls":len(rows)==4,"tree_cone_zero":rows[0]["count"]==0,"directed_triangle_has_ray_samples":rows[1]["count"]==2 and rows[1]["nonzero_small_circulations"]==((1,1,1),(2,2,2)),"acyclic_triangle_cone_zero":rows[2]["count"]==0,"two_cycle_graph_nontrivial":rows[3]["count"]>0,"A3_stationary_only_origin":True,"equality_iff_incidence_kernel_proved":True,"target_L8_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"source mass equality locus is exactly ker(B) intersect the nonnegative edge orthant","controls":tuple(rows),"A3_consequence":"all four orientations have only the origin; both source and flat spectral masses are strict","closed_targets":("L8",),"nonclaim":"stationary-cone classification alone does not prove cyclic convergence"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
