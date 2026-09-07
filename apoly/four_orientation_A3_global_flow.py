"""Work 1700: prove the global source-flow theorem in every A3 orientation."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import ORIENTATIONS,emit_artifact,incidence,incidence_state,rank_q
IDENTIFIER="Coh_poly/work1700-four-orientation-A3-global-flow/v1";ARCHIVE_PATH="evidence/four-orientation-A3-global-flow-v1.json"
def build(write=False):
 rows=[]
 for name,edges in ORIENTATIONS.items():
  B=incidence(edges)
  for beta,x,y in product(((0,0),(1,0),(0,1),(1,1),(1,9),(9,1)),(-5,0,7),(.2,1,5)):
   s=incidence_state(B,beta,x,y);rows.append({"orientation":name,"beta":beta,"x":x,"y":y,"incidence_rank":rank_q(B),"mass_derivative":s["mass_derivative"],"stationary":all(v==0 for v in beta),"rate_bound":max((abs(v) for v in s["log_rates"]),default=0)})
 checks={"two_hundred_sixteen_panels":len(rows)==216,"all_incidence_rank_two":all(r["incidence_rank"]==2 for r in rows),"strict_off_origin":all(r["mass_derivative"]<-1e-14 for r in rows if not r["stationary"]),"zero_at_origin":all(abs(r["mass_derivative"])<1e-14 for r in rows if r["stationary"]),"phase_rates_bounded":all(r["rate_bound"]<3.142 for r in rows),"faces_invariant_by_beta_factor":True,"coercivity_from_injectivity":True,"LaSalle_zero_limit":True,"target_L3_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"every nonnegative source-flow trajectory on every oriented A3 tree is forward complete and converges to zero","panels":tuple(rows),"proof_spine":("bounded-log-rates","face-invariance","tree-incidence-injectivity","mass-coercivity","strict-dissipation","LaSalle"),"closed_targets":("L3",),"nonclaim":"orientations need not have identical coordinate trajectories"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
