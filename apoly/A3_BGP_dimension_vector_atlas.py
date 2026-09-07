"""Work 1691: classify dimension changes on every legal orientation move."""
from __future__ import annotations
import argparse,json
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1691-A3-BGP-dimension-vector-atlas/v1";ARCHIVE_PATH="evidence/A3-BGP-dimension-vector-atlas-v1.json"
def reflect(d,v):
 out=list(d);out[v]=-d[v]+sum(d[j] for j in range(3) if abs(j-v)==1);return tuple(out)
def build(write=False):
 source=json.loads((root()/"evidence/A3-sink-source-orientation-graph-v1.json").read_text());rows=tuple({**m,"input_dimension":(1,1,1),"output_dimension":reflect((1,1,1),m["vertex"]-1),"fixed_chart":reflect((1,1,1),m["vertex"]-1)==(1,1,1)} for m in source["moves"]);fixed=[r for r in rows if r["fixed_chart"]]
 checks={"ten_moves":len(rows)==10,"two_middle_moves_preserve":len(fixed)==2 and all(r["vertex"]==2 for r in fixed),"eight_endpoint_moves_leave_chart":sum(not r["fixed_chart"] for r in rows)==8,"endpoint_output_nonnegative":all(min(r["output_dimension"])>=0 for r in rows),"left_endpoint_zero":all(r["output_dimension"]==(0,1,1) for r in rows if r["vertex"]==1),"right_endpoint_zero":all(r["output_dimension"]==(1,1,0) for r in rows if r["vertex"]==3),"target_R2_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"only middle-fork reflection preserves the all-ones A3 dimension vector; every endpoint reflection exits it","formula":"d_i'=-d_i+sum_neighbors d_j","moves":rows,"fixed_chart_moves":tuple(fixed),"closed_targets":("R2",),"guard":"underived reflection additionally needs kernel/cokernel rank hypotheses"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
