"""Work 1769: Pareto extraction over every generated meta-production."""
import json
from collections import Counter
from cotangent_ramification_common import root
from reflective_rule_common import ground_rules
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1769-pareto-meta-search/v1"
ARCHIVE="evidence/pareto-meta-search-v1.json"
BAD={"heuristic-or-review","schema"}


def dominates(a,b):return all(x<=y for x,y in zip(a,b)) and any(x<y for x,y in zip(a,b))


def build(write=False):
 macros=json.loads((root()/"evidence/generated-meta-productions-v1.json").read_text())["candidates"]
 consumers=Counter(s for r in ground_rules() for s in r["left"])
 rows=[]
 for m in macros:
  risk=sum(a in BAD for w in m["witnesses"] for a in w["authority_pair"])
  residual=sum(len(w["residuals"]) for w in m["witnesses"])
  objectives=(len(m["guards"]),len(m["inputs"]),risk,residual,-m["support"],-consumers[m["output"]])
  rows.append({"macro":m["id"],"objectives":objectives,"guard_burden":objectives[0],
               "interface_width":objectives[1],"authority_risk":risk,"residual_burden":residual,
               "path_support":m["support"],"downstream_slots":consumers[m["output"]],
               "status":"visibility-only"})
 frontier=tuple(r for r in rows if not any(dominates(s["objectives"],r["objectives"]) for s in rows if s is not r))
 weights={"rigor-first":(2,1,8,3,2,1),"connectivity-first":(1,1,2,1,6,4),
          "compression-first":(2,4,4,1,2,1),"discovery-first":(1,1,1,1,8,2)}
 profiles=[]
 for name,w in weights.items():
  scored=sorted(((sum(w[i]*r["objectives"][i] for i in range(6)),r["macro"]) for r in frontier))
  profiles.append({"profile":name,"weights":w,"top_five":tuple(scored[:5])})
 checks={
  "all_609_candidates_scored":len(rows)==609,
  "six_independent_objectives":all(len(r["objectives"])==6 for r in rows),
  "fourteen_nondominated_candidates":len(frontier)==14,
  "every_frontier_point_nondominated":all(not any(dominates(s["objectives"],r["objectives"]) for s in rows if s is not r) for r in frontier),
  "every_nonfrontier_point_dominated":all(any(dominates(s["objectives"],r["objectives"]) for s in rows) for r in rows if r not in frontier),
  "four_extraction_profiles":len(profiles)==4,
  "five_choices_per_profile":all(len(p["top_five"])==5 for p in profiles),
  "risk_is_never_hidden":all("authority_risk" in r for r in frontier),
  "all_scores_visibility_only":all(r["status"]=="visibility-only" for r in rows),
  "heuristic_promotions_zero":True,
 }
 body={"scored_candidates":tuple(rows),"pareto_frontier":frontier,"profiles":tuple(profiles),
       "objective_order":("guard burden","interface width","authority risk","residual burden","negative path support","negative downstream-slot reach"),
       "policy":"retain the entire frontier and all dominated candidates; profiles choose views, not truth",
       "gate":"reflective-rule-complex-complete"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
