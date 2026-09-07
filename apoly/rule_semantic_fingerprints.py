"""Work 1764: exact and coarse fingerprints for grammar retrieval."""
import hashlib,json
from collections import defaultdict
from reflective_rule_common import ground_rules,authority_class
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1764-rule-semantic-fingerprints/v1"
ARCHIVE="evidence/rule-semantic-fingerprints-v1.json"


def hash_tuple(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def exact_key(r):return (r["left"],r["right"],r["guards"],r["rank_effect"],r["residual"],authority_class(r["status"]),r["evidence"])
def coarse_key(r):return (r["arity"],r["right"],authority_class(r["status"]),bool(r["residual"]),len(r["guards"]))


def build(write=False):
 rules=ground_rules();rows=[];groups=defaultdict(list)
 for r in rules:
  exact=exact_key(r);coarse=coarse_key(r)
  row={"rule":r["id"],"exact_fingerprint":hash_tuple(exact),"coarse_fingerprint":hash_tuple(coarse),
       "coarse_coordinates":coarse,"ordered_inputs":r["left"],"guard_set":r["guards"],
       "rank_effect":r["rank_effect"],"residual_present":bool(r["residual"]),
       "authority_class":authority_class(r["status"])}
  rows.append(row);groups[row["coarse_fingerprint"]].append(row)
 collisions=tuple({"fingerprint":key,"rules":tuple(x["rule"] for x in group),
                   "different_interfaces":len({x["ordered_inputs"] for x in group})>1}
                  for key,group in sorted(groups.items()) if len(group)>1)
 checks={
  "559_fingerprinted_rules":len(rows)==559,
  "all_exact_fingerprints_unique":len({r["exact_fingerprint"] for r in rows})==559,
  "545_coarse_fingerprints":len(groups)==545,
  "ten_coarse_collision_buckets":len(collisions)==10,
  "twenty_four_rules_in_collisions":sum(len(c["rules"]) for c in collisions)==24,
  "largest_collision_has_five":max(len(c["rules"]) for c in collisions)==5,
  "nine_collisions_have_interface_difference":sum(c["different_interfaces"] for c in collisions)==9,
  "same_interface_collision_still_exactly_distinct":sum(not c["different_interfaces"] for c in collisions)==1,
  "authority_in_fingerprint":all(r["authority_class"] for r in rows),
  "guards_and_rank_retained_exactly":all(r["guard_set"] and r["rank_effect"] for r in rows),
  "coarse_match_not_equality":len(collisions)>0,
 }
 body={"fingerprints":tuple(rows),"coarse_collisions":collisions,
       "exact_coordinates":"ordered boundary, output, full guards, rank effect, residual, authority, evidence",
       "coarse_coordinates":"arity, output, authority class, residual bit, guard count",
       "use":"coarse fingerprints retrieve neighbours; exact fingerprints deduplicate records; neither proves denotational equality",
       "hostile_lesson":"24 distinct rules collide coarsely, so matching fingerprints cannot be a promotion criterion"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
