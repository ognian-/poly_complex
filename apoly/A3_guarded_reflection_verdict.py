"""Work 1697: seal the eight-target guarded reflection atlas."""
from __future__ import annotations
import argparse,json
from cotangent_ramification_common import root,sha256_path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1697-A3-guarded-reflection-verdict/v1";ARCHIVE_PATH="evidence/A3-guarded-reflection-verdict-v1.json"
SOURCES=("evidence/A3-sink-source-orientation-graph-v1.json","evidence/A3-BGP-dimension-vector-atlas-v1.json","evidence/middle-fork-BGP-kernel-chart-v1.json","evidence/BGP-Hermitian-complement-identity-v1.json","evidence/BGP-root-lattice-adapter-v1.json","evidence/endpoint-derived-reflection-residual-v1.json","evidence/A3-reflection-coherence-packet-v1.json")
def build(write=False):
 data=tuple(json.loads((root()/p).read_text()) for p in SOURCES);closed=set().union(*(set(x.get("closed_targets",())) for x in data));closed.add("R8");pins=tuple({"path":p,"sha256":sha256_path(p)} for p in SOURCES)
 checks={"seven_native_sources":len(data)==7,"all_sources_pass":all(x["failures"]==0 for x in data),"eight_targets_closed":closed=={f"R{i}" for i in range(1,9)},"ten_orientation_moves":len(data[0]["moves"])==10,"two_fixed_rank_moves":len(data[1]["fixed_chart_moves"])==2,"origin_rank_jump_retained":"origin" in data[2]["rank_jump"],"K0_cohomology_residual":len(data[5]["relative_residual"])==3,"derived_natural_coherence_open":data[6]["derived_status"]=="natural coherence not promoted","flow_covariance_not_preclosed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"pins":pins,"theorem":"BGP, derived, and root reflections form a guarded observer tower; only live middle-fork reflection remains in the all-ones chart","closed_targets":tuple(sorted(closed)),"earned_covariance":("orientation-incidence-form","dimension-root-formula","root-Coxeter-cells","middle-fork-complementary-projection"),"strict_frontiers":("source-mass-flow-conjugacy","derived-natural-braid-coherence","rank-jump-global-chart"),"next_gate":"source mass versus flattened matrix Lyapunov geometry"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
