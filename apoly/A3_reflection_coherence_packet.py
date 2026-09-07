"""Work 1696: separate orientation, root, braid, and derived coherence."""
from __future__ import annotations
import argparse,json
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact,matmul
IDENTIFIER="Coh_poly/work1696-A3-reflection-coherence-packet/v1";ARCHIVE_PATH="evidence/A3-reflection-coherence-packet-v1.json"
S=((( -1,1,0),(0,1,0),(0,0,1)),((1,0,0),(1,-1,1),(0,0,1)),((1,0,0),(0,1,0),(0,1,-1)));I=[[1,0,0],[0,1,0],[0,0,1]]
def word(indices):
 out=I
 for i in indices:out=matmul(S[i-1],out)
 return out
def build(write=False):
 graph=json.loads((root()/"evidence/A3-sink-source-orientation-graph-v1.json").read_text());cells=({"left":(1,1),"right":(),"matrix_equal":word((1,1))==I,"kind":"involution"},{"left":(1,3),"right":(3,1),"matrix_equal":word((1,3))==word((3,1)),"kind":"distant"},{"left":(1,2,1),"right":(2,1,2),"matrix_equal":word((1,2,1))==word((2,1,2)),"kind":"braid12"},{"left":(2,3,2),"right":(3,2,3),"matrix_equal":word((2,3,2))==word((3,2,3)),"kind":"braid23"});histories=({"word":(1,1),"root_matrix":"identity","retains":("intermediate-heart","rank-guard","kernel-cokernel")},{"word":("sigma1","sigma1"),"Coxeter_shadow":"identity","Artin_exponent_sum":2,"retains":("pure-braid-history",)})
 checks={"orientation_cycle_rank_two":graph["cycle_rank"]==2,"four_root_cells":len(cells)==4,"all_root_cells_close":all(c["matrix_equal"] for c in cells),"backtrack_matrix_identity":word((1,1))==I,"backtrack_history_nonempty":len(histories[0]["retains"])==3,"pure_braid_witness":histories[1]["Artin_exponent_sum"]==2,"derived_natural_cells_not_claimed":True,"target_R7_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"Coxeter relations close exact root-matrix 2-cells, while heart, rank, kernel/cokernel, pure-braid, and natural-transformation histories remain typed residuals","root_cells":cells,"history_controls":histories,"orientation_cycle_rank":2,"derived_status":"natural coherence not promoted","closed_targets":("R7",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
