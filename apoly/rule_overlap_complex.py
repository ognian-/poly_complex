"""Work 1761: generate convergence and slot-critical overlaps."""
from itertools import combinations
from reflective_rule_common import ground_rules,producers
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1761-rule-overlap-complex/v1"
ARCHIVE="evidence/rule-overlap-complex-v1.json"


def build(write=False):
 rules=ground_rules();prod=producers(rules);by_id={r["id"]:r for r in rules}
 pairs=[]
 for sort,group in sorted(prod.items()):
  for left,right in combinations(group,2):
   if left["left"]==right["left"]:kind="parallel-interface"
   elif left["evidence"] and left["evidence"]==right["evidence"]:kind="shared-receipt"
   else:kind="output-only"
   pairs.append({"left_rule":left["id"],"right_rule":right["id"],"common_output":sort,
                 "kind":kind,"shared_input_sorts":tuple(sorted(set(left["left"])&set(right["left"]))),
                 "guard_union":tuple(sorted(set(left["guards"])|set(right["guards"]))),
                 "same_evidence":bool(left["evidence"]) and left["evidence"]==right["evidence"],
                 "filler_status":"unresolved-generated-shell"})
 slot=[]
 for consumer in rules:
  for i,sort in enumerate(consumer["left"]):
   for pair in combinations(prod.get(sort,()),2):
    slot.append({"producer_pair":(pair[0]["id"],pair[1]["id"]),"consumer":consumer["id"],
                 "slot":i,"sort":sort,"joint_guard_status":"requires-native-check"})
 kinds={k:sum(p["kind"]==k for p in pairs) for k in ("parallel-interface","shared-receipt","output-only")}
 checks={
  "forty_two_convergence_pairs":len(pairs)==42,
  "nineteen_multiply_produced_sorts":sum(len(v)>1 for v in prod.values())==19,
  "one_hundred_twenty_two_slot_overlaps":len(slot)==122,
  "thirty_seven_distinct_competing_pairs":len({s["producer_pair"] for s in slot})==37,
  "two_parallel_interface_pairs":kinds["parallel-interface"]==2,
  "two_shared_receipt_pairs":kinds["shared-receipt"]==2,
  "thirty_eight_output_only_pairs":kinds["output-only"]==38,
  "no_automatic_fillers":all(p["filler_status"].startswith("unresolved") for p in pairs),
  "all_slot_guards_deferred":all(s["joint_guard_status"]=="requires-native-check" for s in slot),
  "all_rule_ids_resolve":all(p["left_rule"] in by_id and p["right_rule"] in by_id for p in pairs),
 }
 body={"convergence_shells":tuple(pairs),"slot_critical_overlaps":tuple(slot),"kind_counts":kinds,
       "definition":"two productions overlap when they offer the same output sort; each shared consumer slot instantiates a critical overlap",
       "authority":"an overlap is a review obligation, never evidence that its two branches agree"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
