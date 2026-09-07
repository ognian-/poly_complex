"""Work 1762: enumerate length-two derivation fibres and higher shells."""
from collections import defaultdict,Counter
from itertools import combinations
from reflective_rule_common import ground_rules,incidence_edges
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1762-derivation-fibre-complex/v1"
ARCHIVE="evidence/derivation-fibre-complex-v1.json"


def build(write=False):
 edges=incidence_edges(ground_rules());out=defaultdict(list)
 for e in edges:out[e["source"]].append(e)
 paths=[]
 for first in edges:
  for second in out[first["target"]]:
   paths.append({"start":first["source"],"middle":first["target"],"end":second["target"],
                 "slots":(first["slot"],second["slot"]),"sorts":(first["sort"],second["sort"])})
 fibres=defaultdict(list)
 for p in paths:fibres[(p["start"],p["end"])].append(p)
 parallel=tuple({"endpoints":key,"paths":tuple(value),"multiplicity":len(value)}
                for key,value in sorted(fibres.items()) if len(value)>1)
 shells=[]
 for fibre in parallel:
  for a,b in combinations(fibre["paths"],2):
   shells.append({"endpoints":fibre["endpoints"],"path_a":a,"path_b":b,
                  "kind":"different-middle" if a["middle"]!=b["middle"] else "same-middle-slots",
                  "filler":"unresolved-native-equality-obligation"})
 kinds=Counter(s["kind"] for s in shells)
 certified=({"name":"disjoint-support-shrink-square","source":"evidence/shrink-packet-composition-v1.json",
             "boundary":("shrink-left then shrink-right","shrink-right then shrink-left"),
             "status":"native-proof-backed-filler","paths_retained":True},)
 checks={
  "eight_hundred_ten_length_two_paths":len(paths)==810,
  "seven_hundred_thirty_seven_endpoint_fibres":len(fibres)==737,
  "seventy_two_parallel_fibres":len(parallel)==72,
  "one_hundred_forty_five_paths_in_parallel_fibres":sum(f["multiplicity"] for f in parallel)==145,
  "seventy_four_pair_shells":len(shells)==74,
  "fifty_nine_different_middle_shells":kinds["different-middle"]==59,
  "fifteen_same_middle_slot_shells":kinds["same-middle-slots"]==15,
  "one_triple_path_fibre":sum(f["multiplicity"]==3 for f in parallel)==1,
  "all_generated_shells_unresolved":all(s["filler"].startswith("unresolved") for s in shells),
  "one_external_native_filler":len(certified)==1 and certified[0]["paths_retained"],
 }
 body={"length_two_paths":tuple(paths),"parallel_fibres":parallel,"candidate_two_cells":tuple(shells),
       "certified_higher_cells":certified,
       "interpretation":"the map from derivations to ordered endpoint pairs is a finite fold; its fibres are alternative proof paths",
       "authority":"only the Work 1743 native commutation proof fills a cell; generated parallelism alone does not"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
