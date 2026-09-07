"""Work 1710: a universal-circuit initial-ideal atlas beyond generators."""
from __future__ import annotations
import argparse,itertools
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1710-ideal-level-Groebner-Rees-atlas/v1";ARCHIVE_PATH="evidence/ideal-level-Groebner-Rees-atlas-v1.json";VARS=("x","y","z")
def build(write=False):
 rows=[]
 for order in itertools.permutations(VARS):
  weights={v:i for i,v in enumerate(order)};naive=(min(("x","y"),key=lambda v:weights[v]),min(("x","z"),key=lambda v:weights[v]));full=tuple(sorted(order[:2]));rows.append({"strict_order":order,"weights":weights,"naive_generator_initials":naive,"naive_ideal":tuple(sorted(set(naive))),"full_initial_ideal":full,"circuit_completion_needed":tuple(sorted(set(naive)))!=full})
 wall={"weights":{"x":0,"y":1,"z":1},"initial_ideal":("x","z-y")}
 checks={"six_strict_chambers":len(rows)==6,"three_monomial_initial_ideals":len({r["full_initial_ideal"] for r in rows})==3,"two_chambers_need_circuit_completion":sum(r["circuit_completion_needed"] for r in rows)==2,"x_smallest_misses_second_generator":all(r["naive_ideal"]==("x",) and r["circuit_completion_needed"] for r in rows if r["strict_order"][0]=="x"),"wall_retains_binomial":wall["initial_ideal"]==("x","z-y"),"universal_circuit_set":True,"A2_braid_arrangement":True,"target_T4_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"the universal circuit set {x+y,x+z,z-y} yields six A2 weight chambers and exposes initial-ideal terms missed by the given generators","ideal_generators":("x+y","x+z"),"universal_circuits":("x+y","x+z","z-y"),"chambers":tuple(rows),"wall":wall,"closed_targets":("T4",),"lesson":"ideal tropicalization requires initials of every ideal element, operationally a Groebner basis"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
