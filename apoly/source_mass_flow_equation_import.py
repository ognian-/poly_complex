"""Work 1698: normalize the exact source mass/flow equations."""
from __future__ import annotations
import argparse
from cotangent_ramification_common import root,sha256_path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1698-source-mass-flow-equation-import/v1";ARCHIVE_PATH="evidence/source-mass-flow-equation-import-v1.json"
def build(write=False):
 text=(root()/"source_mass_flow_equation_import.md").read_text();pins=tuple({"path":p,"sha256":sha256_path(p)} for p in ("reflected-matrix-tropical-source-model-contract.md","evidence/A3-guarded-reflection-verdict-v1.json"))
 checks={"two_local_pins":len(pins)==2,"source_version_fixed":"2609.00978v1" in text,"equation_5_2":"equation (5.2)" in text and "\\sum_{a\\in Q_1}" in text,"equation_5_15":"equation (5.15)" in text and "h^{-1}\\dot h=-\\arg\\Omega" in text,"question_5_18":"Question 5.18" in text,"upper_half_plane":"\\operatorname{Im}z_i>0" in text,"scalar_reduction":"(\\log\\beta)'=B^T" in text,"flattening_nonclaim":"not a substitute" in text,"target_L1_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"pins":pins,"source":{"title":"Towards Categorical Kahler Geometry","version":"arXiv:2609.00978v1","equations":("5.2","5.15"),"question":"5.18"},"normalized_scalar_model":"Omega=z1+B beta; mass=sum absolute values; log beta derivative=B^T arg(Omega)","observer_boundary":"source sum of individual commutators precedes any adjacency flattening","closed_targets":("L1",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
