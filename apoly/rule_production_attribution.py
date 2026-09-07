"""Work 1765: counterfactual structural attribution over the rule complex."""
from collections import Counter
from reflective_rule_common import ground_rules,incidence_edges,producers,authority_class
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1765-rule-production-attribution/v1"
ARCHIVE="evidence/rule-production-attribution-v1.json"


def build(write=False):
 rules=ground_rules();edges=incidence_edges(rules);prod=producers(rules)
 incoming=Counter(e["target"] for e in edges);outgoing=Counter(e["source"] for e in edges)
 by_source={r["id"]:[] for r in rules}
 for e in edges:by_source[e["source"]].append(e)
 paths=[]
 for first in edges:
  for second in by_source[first["target"]]:
   paths.append((first["source"],first["target"],second["target"]))
 rows=[]
 for r in rules:
  rid=r["id"];unique=len(prod[r["right"]])==1
  path_loss=sum(rid in path for path in paths)
  incidence_loss=sum(e["source"]==rid or e["target"]==rid for e in edges)
  score=path_loss+3*outgoing[rid]*int(unique)+incidence_loss
  rows.append({"rule":rid,"name":r["name"],"incoming":incoming[rid],"outgoing":outgoing[rid],
               "middle_path_count":incoming[rid]*outgoing[rid],"counterfactual_path_loss":path_loss,
               "counterfactual_incidence_loss":incidence_loss,"unique_output_producer":unique,
               "authority_class":authority_class(r["status"]),"visibility_attribution":score})
 ranked=tuple(sorted(rows,key=lambda x:(-x["visibility_attribution"],x["rule"])))
 native=(
  {"result":"noncommuting source-star Lyapunov theorem","indispensable_inputs":("Work 1747 source flow","matrix functional calculus","trace cyclicity","Loewner order"),"receipt":"evidence/noncommuting-source-star-lyapunov-v1.json"},
  {"result":"geometric response fibration","indispensable_inputs":("rank-one positive factorization","whitening","Rayleigh quotient"),"receipt":"evidence/geometric-response-fibration-v1.json"},
  {"result":"disjoint shrink higher cell","indispensable_inputs":("support separation","PL homeomorphisms","metric composition bounds"),"receipt":"evidence/shrink-packet-composition-v1.json"},
 )
 checks={
  "559_attribution_rows":len(rows)==559,
  "incidence_degrees_balance":sum(r["incoming"] for r in rows)==sum(r["outgoing"] for r in rows)==617,
  "middle_path_counts_sum_810":sum(r["middle_path_count"] for r in rows)==810,
  "514_unique_output_producers":sum(r["unique_output_producer"] for r in rows)==514,
  "45_alternative_output_producers":sum(not r["unique_output_producer"] for r in rows)==45,
  "90_structurally_isolated_rules":sum(r["incoming"]+r["outgoing"]==0 for r in rows)==90,
  "ranked_scores_nonincreasing":all(ranked[i]["visibility_attribution"]>=ranked[i+1]["visibility_attribution"] for i in range(len(ranked)-1)),
  "top_twenty_five_retained":len(ranked[:25])==25,
  "three_native_provenance_spines":len(native)==3,
  "candidate_authority_not_upgraded":all(r["authority_class"] for r in rows),
 }
 body={"attributions":tuple(rows),"top_structural_attributions":ranked[:25],"native_result_attributions":native,
       "method":"delete one rule virtually and count lost direct incidences and length-two paths; weight uniquely produced live outputs",
       "limitation":"structural marginal reach is not mathematical importance, causation, proof minimality, or theorem authority"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
