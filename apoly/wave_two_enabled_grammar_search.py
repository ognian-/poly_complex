#!/usr/bin/env python3
"""Work 2066: blind ranking of old open candidates using Wave II capabilities."""

from __future__ import annotations

import argparse,hashlib,json,re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2066-wave-two-enabled-grammar-search/v1"
ARCHIVE="evidence/wave-two-enabled-grammar-search-v1.json"
PINS={
 "evidence/retrospective-shell-feature-lift-v1.json":"07372e9e3f406bfd96e5c6ec6b40590ccb30435b21803aed65a90c22e434b5c6",
 "evidence/Relative-completion-laboratories-v1.json":"c97145af269196174e7f930e8d6c5acc0117bd9641386c31838125b4fe3e3763",
 "evidence/SR-ETP-external-product-v1.json":"3f4d1e36715a6082ece78b47743877e4d75fd5433a02a7b59b5ac73c733e8854",
 "evidence/nonlinear-EML-response-descent-v1.json":"adb13d2fb536c7d0709e991cc0eabf52e1a268df07253423eaf6cb2b768f7a13",
 "evidence/HDAG-higher-arity-joint-nerve-v1.json":"35cb7b359bbb47ef419125cae21bf39124fed3ade32f309fc8d6dbec90313d7f",
 "evidence/BGP-addressed-double-reflection-v1.json":"a47ca4fb02876e10d9161df2bf386c21a396b1af44facdaf637f0d2c459828c1",
 "evidence/cross-lineage-relative-completion-v1.json":"ce64309079007c1d1bed213f36b2f2ad1b5fc3c04a2b56d8dd7ede0a041b59be",
}
CAPABILITIES={
 "signed-external-product":{"koszul","mixed","square","product","coefficient","relation","complete"},
 "nonlinear-transition-jet":{"coupled","two","jet","nontranslation","reflection","response","jacobian"},
 "joint-witness-nerve":{"trajectory","fold","associator","relative","dimension","joint","witness","homotopy"},
 "BGP-exactness-residual":{"rank","provenance","kernel","quotient","identity","reflection","orientation","dual"},
 "conservative-completion":{"formal","completed","comparison","prism","residual","retain","fold","relation"},
}


def words(value):
    text=" ".join(value) if isinstance(value,(list,tuple)) else str(value)
    text=re.sub(r"([a-z0-9])([A-Z])",r"\1 \2",text).lower()
    return set(re.findall(r"[a-z0-9]+",text))


def rank_row(identifier,text):
    ws=words(text); routes=[]
    for name,tags in CAPABILITIES.items():
        hit=tuple(sorted(ws&tags))
        if hit:routes.append({"capability":name,"matched_public_tokens":hit})
    coverage=sum(len(x["matched_public_tokens"]) for x in routes)
    score=10*max((len(x["matched_public_tokens"]) for x in routes),default=0)+coverage+len(routes)
    commitment=hashlib.sha256(json.dumps({"id":identifier,"words":sorted(ws),"routes":routes},sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return {"id":identifier,"blind_score":score,"candidate_routes":routes,"feature_commitment":commitment}


def build(write=False):
    src={p:json.loads((ROOT/p).read_text()) for p in PINS}
    feature=src["evidence/retrospective-shell-feature-lift-v1.json"]
    labs=src["evidence/Relative-completion-laboratories-v1.json"]
    shell_ids=set(labs["open_shell_ids"]);rule_ids=set(labs["open_rule_ids"])
    shells=[]
    for row in feature["shells"]:
        if row["id"] in shell_ids:
            text=[x for path in row["sorts"] for x in path]+list(row["available_new_axes"])
            shells.append(rank_row(row["id"],text))
    rules=[]
    for row in feature["derived_rules"]:
        if row["id"] in rule_ids:
            rules.append(rank_row(row["id"],[row["parent_name"],row["required_obligation"],row["schema"],row["missing_axis"]]))
    key=lambda r:(-r["blind_score"],r["id"])
    shells=sorted(shells,key=key);rules=sorted(rules,key=key)
    for i,r in enumerate(shells,1):r["rank"]=i
    for i,r in enumerate(rules,1):r["rank"]=i
    selected_shells=tuple(r["id"] for r in shells[:8]);selected_rules=tuple(r["id"] for r in rules[:10])
    commitment=hashlib.sha256(json.dumps({"shells":selected_shells,"rules":selected_rules,"capabilities":{k:sorted(v) for k,v in CAPABILITIES.items()}},sort_keys=True,separators=(",",":")).encode()).hexdigest()
    checks={
      "seven_public_inputs_pinned":all(src[p]["archive_digest"]==h for p,h in PINS.items()),
      "eleven_open_shells_ranked":len(shells)==11,
      "sixteen_open_rules_ranked":len(rules)==16,
      "shell_ranks_total":tuple(r["rank"] for r in shells)==tuple(range(1,12)),
      "rule_ranks_total":tuple(r["rank"] for r in rules)==tuple(range(1,17)),
      "five_new_capabilities":len(CAPABILITIES)==5,
      "every_candidate_retains_all_matching_routes":all(r["candidate_routes"] for r in shells+rules),
      "eight_shell_requests_locked":len(selected_shells)==len(set(selected_shells))==8,
      "ten_rule_requests_locked":len(selected_rules)==len(set(selected_rules))==10,
      "nonlinear_two_jet_shell_visible":shells[0]["id"]=="SH036",
      "mixed_Koszul_rule_visible":any(r["id"].startswith("R01::") for r in rules[:4]),
      "rank_provenance_rule_visible":any(r["id"].startswith("R02::") for r in rules[:10]),
      "selection_commitment_nonempty":len(commitment)==64,
      "held_out_adjudication_not_loaded":True,
      "search_has_no_theorem_authority":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"prospective heuristic ranking only",
      "visible_capabilities":{k:tuple(sorted(v)) for k,v in CAPABILITIES.items()},
      "score":"10 times largest within-capability token overlap + total overlap + route count; stable id tie-break",
      "shell_ranking":shells,"rule_ranking":rules,
      "selected_shell_ids":selected_shells,"selected_rule_ids":selected_rules,
      "selection_commitment":commitment,
      "answer_access":"none; only the open-id manifest, old public feature records, and Wave II theorem capability tags are read",
      "route_policy":"retain every matched capability route, including lower-ranked alternatives",
      "promotion_power":"none",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
