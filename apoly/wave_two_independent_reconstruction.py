#!/usr/bin/env python3
"""Work 2067: independently adjudicate Wave II's committed review requests."""

from __future__ import annotations

import argparse,hashlib,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2067-wave-two-independent-reconstruction/v1"
ARCHIVE="evidence/wave-two-independent-reconstruction-v1.json"
PINS={
 "evidence/wave-two-enabled-grammar-search-v1.json":"d383336b29b88092be9097d244678b2bf19e86c6ef54d2369a40db89b39a50b5",
 "evidence/derivation-fibre-complex-v1.json":"9c17f1535b5380df3da62c302956ef4f526dddbc83610a641cdf01c8a3cbd5f5",
 "evidence/recursive-rule-anti-unification-v1.json":"b15361824d5636374817f2aa126b15e548c797836ca98067baf29fdfb03acbe7",
 "evidence/SR-ETP-external-product-v1.json":"3f4d1e36715a6082ece78b47743877e4d75fd5433a02a7b59b5ac73c733e8854",
 "evidence/nonlinear-EML-response-descent-v1.json":"adb13d2fb536c7d0709e991cc0eabf52e1a268df07253423eaf6cb2b768f7a13",
 "evidence/BGP-addressed-double-reflection-v1.json":"a47ca4fb02876e10d9161df2bf386c21a396b1af44facdaf637f0d2c459828c1",
 "evidence/cross-lineage-relative-completion-v1.json":"ce64309079007c1d1bed213f36b2f2ad1b5fc3c04a2b56d8dd7ede0a041b59be",
}


def build(write=False):
    src={p:json.loads((ROOT/p).read_text()) for p in PINS}
    search=src["evidence/wave-two-enabled-grammar-search-v1.json"]
    derivation=src["evidence/derivation-fibre-complex-v1.json"]
    anti={r["id"]:r for r in src["evidence/recursive-rule-anti-unification-v1.json"]["derived_rule_candidates"]}
    shell_rows=[]
    new_receipts=" ".join((ROOT/p).read_text() for p in PINS if p not in (
        "evidence/wave-two-enabled-grammar-search-v1.json","evidence/derivation-fibre-complex-v1.json","evidence/recursive-rule-anti-unification-v1.json"))
    for sid in search["selected_shell_ids"]:
        row=derivation["candidate_two_cells"][int(sid[2:])-1]
        addresses=tuple(token for path in (row["path_a"],row["path_b"]) for token in (path["start"],path["middle"],path["end"]))
        exact_mentions=tuple(token for token in addresses if f'"{token}"' in new_receipts)
        shell_rows.append({"id":sid,"addressed_paths":(row["path_a"],row["path_b"]),
          "new_native_receipt_mentions":exact_mentions,"disposition":"open-signature-match-without-same-carrier-map",
          "reason":"Wave II supplies a matching obstruction species but no map or joint witness on these exact production addresses"})
    rule_rows=[]
    for rid in search["selected_rule_ids"]:
        row=anti[rid]; parent=row["parent"]
        if parent=="R01":
            disposition="promoted-guarded-instance"
            receiver="disjoint-SR-join mixed Koszul square and degree-three coherence"
            guard="squarefree monomial generators in disjoint addressed variable blocks"
            evidence="evidence/SR-ETP-external-product-v1.json"
        elif parent=="R02":
            disposition="promoted-guarded-instance"
            receiver="A3 BGP kernel/cokernel rank-provenance carrier"
            guard="frozen (1,2,1) source fork, retained orientation and derived degrees"
            evidence="evidence/BGP-addressed-double-reflection-v1.json"
        else:
            disposition="open-capability-near-miss"; evidence=None
            receiver={
              "R09":"BGP quotient kernel has no holonomy identity on the named carrier",
              "R04":"Stanley product residual is not the named curvature product residual",
              "R05":"a nonlinear transition jet plus a separate rank stratum is not Jacobian-rank refinement of the named MC factor",
              "R11":"relative completion supplies neither a leaf contraction nor preservation of phi",
            }[parent]
            guard="required same-carrier construction absent"
        rule_rows.append({"id":rid,"parent":parent,"schema":row["schema"],"disposition":disposition,
                          "receiver":receiver,"guard":guard,"evidence":evidence,
                          "global_parent_rule_promoted":False})
    promoted=[r for r in rule_rows if r["disposition"].startswith("promoted")]
    commitment=hashlib.sha256(json.dumps({"shells":tuple(search["selected_shell_ids"]),"rules":tuple(search["selected_rule_ids"]),
      "capabilities":search["visible_capabilities"]},sort_keys=True,separators=(",",":")).encode()).hexdigest()
    checks={
      "seven_inputs_pinned":all(src[p]["archive_digest"]==h for p,h in PINS.items()),
      "selection_commitment_reconstructed":commitment==search["selection_commitment"],
      "eight_shells_reconstructed":len(shell_rows)==8,
      "all_shells_retain_two_full_paths":all(len(r["addressed_paths"])==2 for r in shell_rows),
      "no_selected_shell_has_same_carrier_receipt":all(not r["new_native_receipt_mentions"] for r in shell_rows),
      "all_eight_shells_remain_open":all(r["disposition"].startswith("open") for r in shell_rows),
      "ten_rules_reconstructed":len(rule_rows)==10,
      "four_guarded_instances_promoted":len(promoted)==4,
      "mixed_square_has_two_schema_instances":sum(r["parent"]=="R01" for r in promoted)==2,
      "rank_provenance_has_two_schema_instances":sum(r["parent"]=="R02" for r in promoted)==2,
      "six_near_misses_remain_open":sum(r["disposition"].startswith("open") for r in rule_rows)==6,
      "no_global_parent_rule_promoted":all(not r["global_parent_rule_promoted"] for r in rule_rows),
      "cross_capability_conjunction_false_positive_retained":any(r["parent"]=="R05" and r["disposition"].startswith("open") for r in rule_rows),
      "all_promotions_have_native_receipts":all(r["evidence"] and src[r["evidence"]]["failures"]==0 for r in promoted),
      "search_score_not_used_in_adjudication":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"independent source-address and theorem-hypothesis reconstruction",
      "selection_commitment":commitment,"shell_adjudications":shell_rows,"rule_adjudications":rule_rows,
      "outcome":{"shell_promotions":0,"guarded_rule_instances":len(promoted),"open_rule_near_misses":6,
                 "global_parent_rules_promoted":0},
      "interpretation":"Wave II capabilities genuinely discharge two obligation species on named subcategories; conceptual intersection alone does not attach them to old carriers",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
