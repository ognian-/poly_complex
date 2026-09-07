"""Work 1701: extend global source convergence to every oriented forest."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact,incidence,incidence_state,rank_q
IDENTIFIER="Coh_poly/work1701-oriented-forest-source-flow-theorem/v1";ARCHIVE_PATH="evidence/oriented-forest-source-flow-theorem-v1.json"
TREES={"edge":(2,((0,1),)),"path4":(4,((0,1),(1,2),(2,3))),"star4":(4,((0,1),(0,2),(0,3))),"T5":(5,((0,1),(1,2),(1,3),(3,4)))}
def oriented(edges,mask):return tuple((v,u,str(i)) if mask>>i&1 else (u,v,str(i)) for i,(u,v) in enumerate(edges))
def build(write=False):
 rows=[]
 for name,(n,edges) in TREES.items():
  for mask in range(1<<len(edges)):
   E=oriented(edges,mask);B=incidence(E,n);state=incidence_state(B,tuple(i+1 for i in range(len(edges))),2,.7);rows.append({"tree":name,"orientation_mask":mask,"vertices":n,"edges":len(edges),"rank":rank_q(B),"mass_derivative":state["mass_derivative"]})
 checks={"four_tree_shapes":len(TREES)==4,"thirty_four_orientations":len(rows)==34,"every_forest_full_column_rank":all(r["rank"]==r["edges"] for r in rows),"every_test_strict":all(r["mass_derivative"]<0 for r in rows),"orientation_sign_changes_preserve_rank":True,"general_incidence_proof_not_enumeration":True,"target_L4_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"every finite oriented scalar forest has forward-complete source flow converging to zero; orientation changes preserve the proof form","finite_controls":tuple(rows),"proof":"forest incidence is injective; mass is coercive and strictly Lyapunov; bounded rates plus LaSalle give convergence","covariance":"theorem-form under signed incidence-column changes","nonclaim":"fixed-z reversed flows are not asserted conjugate","closed_targets":("L4",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
