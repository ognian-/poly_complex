"""Work 1706: seal the nine-target source/matrix Lyapunov verdict."""
from __future__ import annotations
import argparse,json
from cotangent_ramification_common import root,sha256_path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1706-reflection-matrix-Lyapunov-verdict/v1";ARCHIVE_PATH="evidence/reflection-matrix-Lyapunov-verdict-v1.json"
SOURCES=("evidence/source-mass-flow-equation-import-v1.json","evidence/scalar-quiver-incidence-dissipation-theorem-v1.json","evidence/four-orientation-A3-global-flow-v1.json","evidence/oriented-forest-source-flow-theorem-v1.json","evidence/middle-BGP-flow-covariance-boundary-v1.json","evidence/flattened-fork-metric-tangent-obstruction-v1.json","evidence/A3-flattened-spectral-mass-theorem-v1.json","evidence/scalar-flow-stationary-cone-theorem-v1.json")
def build(write=False):
 data=tuple(json.loads((root()/p).read_text()) for p in SOURCES);closed=set().union(*(set(x.get("closed_targets",())) for x in data));closed.add("L9")
 checks={"eight_native_sources":len(data)==8,"all_sources_pass":all(x["failures"]==0 for x in data),"nine_targets_closed":closed=={f"L{i}" for i in range(1,10)},"arbitrary_scalar_monotonicity":"every finite loop-free scalar quiver" in data[1]["theorem"],"forest_global_convergence":"every finite oriented scalar forest" in data[3]["theorem"],"imaginary_BGP_covariance":"z=iy" in data[4]["theorem"],"generic_covariance_obstructed":"Re z nonzero" in data[4]["obstruction"],"diagonal_flat_flow_obstructed":"off-diagonal tangent" in data[5]["obstruction"],"flat_observer_positive":data[6]["failures"]==0,"stationary_cone_exact":"ker(B)" in data[7]["theorem"],"ambient_question_open":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"pins":tuple({"path":p,"sha256":sha256_path(p)} for p in SOURCES),"theorem":"source mass dissipates on every scalar quiver and scalar forest flows converge; A3 flat spectral mass co-dissipates and imaginary-axis middle reflection conjugates","closed_targets":tuple(sorted(closed)),"Question_5_18_gain":"all scalar branching quivers for monotonicity; all scalar forests for global convergence","strict_frontiers":("cyclic-global-convergence-beyond-partial-shifts","higher-vertex-rank","unequal-central-parameters","complexes-and-general-Hermitian-metrics","generic-central-charge-reflection-covariance","autonomous-flattened-matrix-flow"),"next_gate":"valued tropical foundation"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
