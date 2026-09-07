"""Work 1689: seal the seven-target matrix observer verdict."""
from __future__ import annotations
import argparse,json
from cotangent_ramification_common import root,sha256_path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1689-matrix-observer-boundary-verdict/v1";ARCHIVE_PATH="evidence/matrix-observer-boundary-verdict-v1.json"
SOURCES=("evidence/four-orientation-source-incidence-atlas-v1.json","evidence/four-orientation-flattened-curvature-v1.json","evidence/cross-arm-Gram-residual-theorem-v1.json","evidence/fork-spectral-projector-atlas-v1.json","evidence/framed-phase-eigenline-obstruction-v1.json","evidence/vertex-idempotent-pinching-theorem-v1.json")
def build(write=False):
 data=tuple(json.loads((root()/p).read_text()) for p in SOURCES);pins=tuple({"path":p,"sha256":sha256_path(p)} for p in SOURCES);closed=set().union(*(set(x.get("closed_targets",())) for x in data));closed.add("M7")
 checks={"six_native_sources":len(data)==6,"all_sources_pass":all(x["failures"]==0 for x in data),"seven_targets_closed":closed=={f"M{i}" for i in range(1,8)},"four_orientations_retained":len(data[0]["charts"])==4,"source_flat_split_exact":all(x["reconstructs"] for x in data[2]["panels"]),"phase_guard_retained":"diagonal unitary" in data[4]["gauge_boundary"],"higher_rank_boundary_retained":data[5]["guard"]=="simple loop-free scalar quiver","no_L_or_T_target_preclosed":all(not x.startswith(("L","T")) for x in closed)}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"pins":pins,"theorem":"source incidence and flattened matrix curvature form a lossless Pierce split; live forks add spectral and framed-eigenline information","closed_targets":tuple(sorted(closed)),"strict_boundaries":("framed-phase-is-tree-gauge","parallel-or-higher-rank-needs-finer-idempotents","static-observer-theorem-is-not-Lyapunov-theorem"),"next_gate":"BGP/root/derived reflection atlas"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
