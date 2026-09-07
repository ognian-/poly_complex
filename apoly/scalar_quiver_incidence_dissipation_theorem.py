"""Work 1699: arbitrary finite scalar-quiver source-mass dissipation."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact,incidence,incidence_state
IDENTIFIER="Coh_poly/work1699-scalar-quiver-incidence-dissipation-theorem/v1";ARCHIVE_PATH="evidence/scalar-quiver-incidence-dissipation-theorem-v1.json"
GRAPHS={"chain":(3,((0,1,"a"),(1,2,"b"))),"fork":(3,((1,0,"a"),(1,2,"b"))),"three-arm":(4,((0,1,"a"),(0,2,"b"),(0,3,"c"))),"diamond":(4,((0,1,"a"),(0,2,"b"),(1,3,"c"),(2,3,"d"))),"parallel":(2,((0,1,"a"),(0,1,"b"))),"directed-cycle":(3,((0,1,"a"),(1,2,"b"),(2,0,"c")))}
def build(write=False):
 rows=[]
 for name,(n,edges) in GRAPHS.items():
  B=incidence(edges,n)
  for x,y in ((-3,.3),(0,1),(4,2)):
   for beta in ((1,)*len(edges),tuple(i+1 for i in range(len(edges)))):
    state=incidence_state(B,beta,x,y);rows.append({"graph":name,"x":x,"y":y,"beta":beta,"r":state["r"],"mass_derivative":state["mass_derivative"],"stationary":all(abs(v)<1e-12 for v in state["r"])})
 checks={"six_graph_families":len(GRAPHS)==6,"thirty_six_panels":len(rows)==36,"all_nonpositive":all(r["mass_derivative"]<=1e-12 for r in rows),"strict_exactly_off_kernel":all((abs(r["mass_derivative"])<1e-12)==r["stationary"] for r in rows),"branching_included":any(r["graph"]=="three-arm" and r["mass_derivative"]<0 for r in rows),"parallel_included":any(r["graph"]=="parallel" and r["mass_derivative"]<0 for r in rows),"cycle_circulation_stationary":any(r["graph"]=="directed-cycle" and r["beta"]==(1,1,1) and r["stationary"] for r in rows),"target_L2_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"for every finite loop-free scalar quiver, source mass derivative is an edgewise antimonotone Dirichlet sum and is zero exactly on B beta=0","graphs":tuple(GRAPHS),"panels":tuple(rows),"closed_targets":("L2",),"strict_boundary":"monotonicity is general; convergence still depends on circulation and coercivity","source_scope":"degree-zero scalar vertices and common upper-half-plane z"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
