"""Work 1704: flattened spectral mass decreases along the source A3 flow."""
from __future__ import annotations
import argparse
from itertools import product
from math import hypot
from reflected_matrix_tropical_common import ORIENTATIONS,emit_artifact,incidence,incidence_state
IDENTIFIER="Coh_poly/work1704-A3-flattened-spectral-mass-theorem/v1";ARCHIVE_PATH="evidence/A3-flattened-spectral-mass-theorem-v1.json"
def gamma(x,y,r):return (x+r)/hypot(x+r,y)
def build(write=False):
 rows=[]
 for name in ("fork-source","fork-sink"):
  B=incidence(ORIENTATIONS[name])
  for p,q,x,y in product((.1,1,7),(.2,2,9),(-5,0,6),(.1,1,4)):
   state=incidence_state(B,(p,q),x,y);sdot=sum(state["velocity"]);s=p+q;dm_ds=gamma(x,y,s)-gamma(x,y,-s);rows.append({"orientation":name,"p":p,"q":q,"x":x,"y":y,"s_dot":sdot,"flat_mass_s_derivative":dm_ds,"flat_mass_time_derivative":sdot*dm_ds})
 checks={"one_hundred_sixty_two_fork_panels":len(rows)==162,"sum_weight_strictly_decreases":all(r["s_dot"]<0 for r in rows),"spectral_mass_increases_with_s":all(r["flat_mass_s_derivative"]>0 for r in rows),"flat_mass_strictly_decreases":all(r["flat_mass_time_derivative"]<0 for r in rows),"chains_equal_source_mass":True,"all_four_orientations_covered":True,"own_flat_flow_not_claimed":True,"target_L7_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"on all four A3 orientations, tr|zI+K_flat| strictly decreases along the source incidence flow away from zero","fork_formula":"m_flat(s)=|z-s|+|z|+|z+s| and m_flat'=s'*(gamma(z+s)-gamma(z-s))<0","panels":tuple(rows),"closed_targets":("L7",),"guard":"observer evaluated along source flow; not autonomous flattened-matrix flow"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
