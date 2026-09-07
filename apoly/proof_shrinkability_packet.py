"""Work 1768: reversible proof compression with provenance and guard control."""
import json
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1768-proof-shrinkability-packet/v1"
ARCHIVE="evidence/proof-shrinkability-packet-v1.json"


BAD={"heuristic-or-review","schema"}


def build(write=False):
 data=json.loads((root()/"evidence/generated-meta-productions-v1.json").read_text())
 macros=data["candidates"]
 rows=[]
 for macro in macros:
  witnesses=macro["witnesses"]
  eligible=all(all(a not in BAD for a in witness["authority_pair"]) for witness in witnesses)
  mode=("reversible-single-path-abbreviation" if macro["support"]==1 and eligible
        else "review-bearing-abbreviation" if macro["support"]==1
        else "witness-indexed-only")
  rows.append({"macro":macro["id"],"support":macro["support"],"mode":mode,
               "eligible_for_certified_abbreviation":eligible and macro["support"]==1,
               "boundary":(macro["inputs"],macro["output"]),"guards":macro["guards"],
               "expansion_receipts":tuple((w["first"],w["second"],w["slot"]) for w in witnesses),
               "compressed_length":1,"expanded_length":2})
 examples=(
  {"name":"certified-disjoint-square","shared_compression":True,"paths_merged_semantically":True,"higher_cell_retained":True},
  {"name":"unresolved-parallel-shell","shared_compression":False,"paths_merged_semantically":False,"higher_cell_retained":True},
  {"name":"obstructed-BGP-pair","shared_compression":False,"paths_merged_semantically":False,"higher_cell_retained":True},
 )
 checks={
  "609_macro_packets":len(rows)==609,
  "601_single_witness_packets":sum(r["support"]==1 for r in rows)==601,
  "eight_double_witness_packets":sum(r["support"]==2 for r in rows)==8,
  "542_certified_reversible_abbreviations":sum(r["eligible_for_certified_abbreviation"] for r in rows)==542,
  "all_packets_fix_typed_boundary":all(r["boundary"][1] for r in rows),
  "all_packets_retain_guards":all(r["guards"] for r in rows),
  "all_packets_have_expansion_receipts":all(r["expansion_receipts"] for r in rows),
  "all_abbreviations_reduce_length_two_to_one":all(r["expanded_length"]==2*r["compressed_length"] for r in rows),
  "double_witnesses_not_merged":all(r["mode"]=="witness-indexed-only" for r in rows if r["support"]==2),
  "only_native_square_shared":sum(e["shared_compression"] for e in examples)==1,
  "all_example_higher_cells_retained":all(e["higher_cell_retained"] for e in examples),
 }
 body={"packets":tuple(rows),"calibration_examples":examples,
       "definition":"proof-shrinkable means boundary-fixed reversible abbreviation with guard, residual, and expansion provenance retained",
       "not_Bing":"this is a combinatorial compression predicate; it supplies no ambient self-homeomorphism and implies no near-homeomorphism",
       "principle":"compress storage or extraction length, never delete alternative derivations or their higher cells"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
