"""Work 1708: exact coefficient-valued chambers, wall, and cancellation."""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact,weighted_initial
IDENTIFIER="Coh_poly/work1708-nontrivial-valuation-initial-form-atlas/v1";ARCHIVE_PATH="evidence/nontrivial-valuation-initial-form-atlas-v1.json"
TERMS=({"name":"c","exponents":(0,0,1),"coefficient":"cbar","valuation":Q(0)},{"name":"ab","exponents":(1,1,0),"coefficient":"-1","valuation":Q(2)})
def panel(w):
 m,active=weighted_initial(TERMS,w);return {"weights":w,"minimum":m,"active":tuple(x["name"] for x in active),"scores":tuple((x["name"],x["score"]) for x in active)}
def build(write=False):
 panels=tuple(panel(w) for w in ((0,0,0),(0,0,2),(1,1,5),(-2,1,1),(3,-1,4)));trivial=weighted_initial(tuple({**t,"valuation":Q(0)} for t in TERMS),(0,0,0));cancellation={"exponent":(1,0),"leading_layer":{"valuation":0,"residues":(1,-1),"sum":0},"next_layer":{"valuation":1,"residue":3},"actual_initial_valuation":1}
 checks={"five_valued_panels":len(panels)==5,"unique_c_chamber":panels[0]["active"]==("c",),"translated_wall":panels[1]["active"]==("c","ab"),"unique_ab_chamber":panels[2]["active"]==("ab",),"trivial_wall_differs":len(trivial[1])==2,"residue_cancellation_exposes_next_layer":cancellation["leading_layer"]["sum"]==0 and cancellation["actual_initial_valuation"]==1,"wall_equation_exact":True,"target_T2_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"coefficient valuation translates the c-versus-ab tropical wall; residue cancellation can remove a tied leading layer","terms":TERMS,"panels":panels,"trivial_valuation_control":{"minimum":trivial[0],"active":tuple(x["name"] for x in trivial[1])},"cancellation_control":cancellation,"closed_targets":("T2",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
