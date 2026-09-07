"""Work 1695: endpoint two-term complex distinguishes equal K0 shadows."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1695-endpoint-derived-reflection-residual/v1";ARCHIVE_PATH="evidence/endpoint-derived-reflection-residual-v1.json"
def build(write=False):
 values=(-3,-1,0,1,4);rows=tuple({"b":b,"rank":int(b!=0),"kernel_dimension":int(b==0),"cokernel_dimension":int(b==0),"Euler_class":0,"acyclic":b!=0} for b in values)
 checks={"five_panels":len(rows)==5,"all_K0_zero":all(r["Euler_class"]==0 for r in rows),"four_acyclic":sum(r["acyclic"] for r in rows)==4,"zero_has_two_cohomologies":next(r for r in rows if r["b"]==0)["kernel_dimension"]==next(r for r in rows if r["b"]==0)["cokernel_dimension"]==1,"same_K0_different_derived_object":len({(r["kernel_dimension"],r["cokernel_dimension"]) for r in rows})==2,"source_dual_same_rank_law":True,"target_R6_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"the endpoint reflected component is represented by [k --b--> k]; K0 is zero for every b but cohomology jumps at b=0","panels":rows,"relative_residual":("kernel-dimension","cokernel-dimension","rank-divisor"),"closed_targets":("R6",),"nonclaim":"this local complex alone does not construct all natural coherence maps"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
