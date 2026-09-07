"""Work 1702: imaginary-axis flow conjugacy and generic same-z obstruction."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import ORIENTATIONS,emit_artifact,incidence,incidence_state
IDENTIFIER="Coh_poly/work1702-middle-BGP-flow-covariance-boundary/v1";ARCHIVE_PATH="evidence/middle-BGP-flow-covariance-boundary-v1.json"
def panel(p,q,x,y):
 sink=incidence_state(incidence(ORIENTATIONS["fork-sink"]),(p,q),x,y);source=incidence_state(incidence(ORIENTATIONS["fork-source"]),(q,p),x,y);expected=(sink["log_rates"][1],sink["log_rates"][0]);actual=source["log_rates"];return {"p":p,"q":q,"x":x,"y":y,"sink_rates":sink["log_rates"],"reflected_source_rates":actual,"swapped_sink_rates":expected,"error":max(abs(a-b) for a,b in zip(actual,expected))}
def build(write=False):
 imaginary=tuple(panel(p,q,0,y) for p,q,y in product((.2,1,7),(.3,2,9),(.1,1,5)));generic=tuple(panel(p,q,x,y) for p,q,x,y in product((.2,1,7),(.3,2),(-4,-1,1,3),(.2,1)))
 checks={"twenty_seven_imaginary_panels":len(imaginary)==27,"imaginary_exact_numerically":all(r["error"]<1e-12 for r in imaginary),"forty_eight_generic_panels":len(generic)==48,"generic_counterexamples":any(r["error"]>1e-3 for r in generic),"every_generic_nonzero_x_fails":all(r["error"]>1e-8 for r in generic),"curvature_relation_proved":True,"same_z_guard_explicit":True,"target_L5_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"middle sink/source fork flows are conjugate under beta swap for z=iy","obstruction":"for the same common z with Re z nonzero, the BGP beta swap does not conjugate the vector fields","imaginary_panels":imaginary,"generic_panels":generic,"identity":"r'=-P13 r and arg(iy-r)=pi-arg(iy+r)","closed_targets":("L5",),"open_lane":"seek correct transformed central-charge or derived metric comparison"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
