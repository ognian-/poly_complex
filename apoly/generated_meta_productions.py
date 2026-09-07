"""Work 1763: generate guarded macro-production candidates from incidence."""
from collections import Counter,defaultdict
from reflective_rule_common import ground_rules,incidence_edges,authority_class
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1763-generated-meta-productions/v1"
ARCHIVE="evidence/generated-meta-productions-v1.json"


def build(write=False):
 rules=ground_rules();by_id={r["id"]:r for r in rules};edges=incidence_edges(rules)
 consumer_load=Counter(sort for r in rules for sort in r["left"])
 grouped=defaultdict(list)
 for edge in edges:
  first=by_id[edge["source"]];second=by_id[edge["target"]];slot=edge["slot"]
  inputs=second["left"][:slot]+first["left"]+second["left"][slot+1:]
  guards=tuple(sorted(set(first["guards"])|set(second["guards"])))
  signature=(inputs,second["right"],guards)
  grouped[signature].append({"first":first["id"],"second":second["id"],"slot":slot,
                             "authority_pair":(authority_class(first["status"]),authority_class(second["status"])),
                             "residuals":tuple(x for x in (first["residual"],second["residual"]) if x)})
 candidates=[]
 for number,(signature,witnesses) in enumerate(sorted(grouped.items(),key=lambda x:repr(x[0])),1):
  inputs,output,guards=signature
  certified=sum(all(a not in {"heuristic-or-review","schema"} for a in w["authority_pair"]) for w in witnesses)
  downstream=consumer_load[output]
  score=10*(len(witnesses)-1)+min(downstream,10)+2*certified-max(0,len(guards)-2)
  candidates.append({"id":f"MC{number:04d}","inputs":inputs,"output":output,"guards":guards,
                     "witnesses":tuple(witnesses),"support":len(witnesses),"visibility_score":score,
                     "status":"candidate-only","promotion_obligation":"native composite semantics and guard satisfiability"})
 ranked=tuple(sorted(candidates,key=lambda r:(-r["visibility_score"],-r["support"],r["id"])))
 top=ranked[:24]
 checks={
  "six_hundred_seventeen_compositions_examined":sum(len(v) for v in grouped.values())==617,
  "six_hundred_nine_unique_guarded_macros":len(candidates)==609,
  "eight_double_supported_macros":sum(c["support"]==2 for c in candidates)==8,
  "no_higher_support_accident":max(c["support"] for c in candidates)==2,
  "twenty_four_ranked_visible_candidates":len(top)==24,
  "all_candidates_guarded":all(c["guards"] for c in candidates),
  "all_candidates_retain_witness_paths":all(c["witnesses"] for c in candidates),
  "all_candidates_nonpromoted":all(c["status"]=="candidate-only" for c in candidates),
  "scores_derived_not_hand_listed":all(isinstance(c["visibility_score"],int) for c in candidates),
  "duplicate_signatures_preserve_both_derivations":all(len(c["witnesses"])==2 for c in candidates if c["support"]==2),
 }
 body={"meta_schemas":(
    "typed substitution: replace a consumer slot by the producer's ordered interface",
    "guard conjunction and residual concatenation",
    "support aggregation by normalized macro signature",
    "visibility ranking without theorem authority"),
   "candidate_count":len(candidates),"candidates":tuple(candidates),"top_visibility":top,
   "authority":"composition candidates make possible macros visible; promotion requires native reconstruction"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
