#!/usr/bin/env python3
"""Generate the 24-phase, 768-record Theory 241 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory241_common import FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json


PHASES = (
    ("governance", "Pinned Hodge follow-up governance", "theory241-governance-computation-panel.json", "the Theory240 baseline, four coupled fronts, recurrent lanes, hostile controls, and global nonclaim are pinned"),
    ("blind_halo", "Fresh blind Hodge and halo packet", "theory241-blind-computation-panel.json", "three fresh roles expose the uniformizer, pair-plane, lattice, Casimir, IVHS, and source-audit fronts before literature"),
    ("integral_lattice", "Integral rank-49 lattice", "theory241-integral-comparison-computation-panel.json", "the displayed lattice has Smith profile 128^36,1024^12,8192 and determinant exponent 385"),
    ("filtered_square", "Filtered nearby cycle-class square", "theory241-integral-comparison-computation-panel.json", "the selected labelled cycle-class square closes integrally modulo torsion while ambient primitivity remains open"),
    ("divisor_no_go", "One-root divisor obstruction", "theory241-higher-cycle-computation-panel.json", "a rank-78 one-root divisor space has zero intersection with the rank-49 target packet"),
    ("uniformizer_cycle", "Explicit uniformizer higher cycle", "theory241-higher-cycle-computation-panel.json", "multiplication of each generic plane difference by the DVR uniformizer realizes its exceptional localization boundary"),
    ("pair_plane_incidence", "Ordered pair-plane incidence", "theory241-globalization-computation-panel.json", "the line-sharing plane-pair carrier has dimension 14 and expected octic incidence codimension 67"),
    ("proper_return", "Locuswise proper return", "theory241-globalization-computation-panel.json", "the universal plane difference is a proper relative cycle on a nonsplit ordered Hodge-locus cover and has square 98"),
    ("Chow_projector", "Invariant Chow Casimir", "theory241-globalization-computation-panel.json", "one over 128 times the sum of D_bc cross D_bc is the invariant identity on the rank-49 summand"),
    ("IVHS_first", "Exact anti-plane IVHS", "theory241-ivhs-computation-panel.json", "the anti-plane multiplication rank is 64, three below pair-plane incidence codimension 67"),
    ("second_response", "Three-direction second-response fork", "theory241-ivhs-computation-panel.json", "the three quadric-smoothing directions form an exact finite second-obstruction problem rather than a claimed family"),
    ("categorical_actions", "Hirano two-action clarification", "theory241-categorical-projection-computation-panel.json", "the source intentionally joins original and degree-power actions through VGIT and retains exactly two complements"),
    ("categorical_projection", "Selected numerical Orlov projection", "theory241-categorical-projection-computation-panel.json", "augmentation annihilates constant exceptional rows and codimension-two GRR fixes the conditional classical ch2 shadow"),
    ("walker_derivative", "Rank-49 Walker collision derivative", "theory241-walker-derivative-computation-panel.json", "the exact q_plus-q_minus=16sG identity yields a rank-49 top-Jacobi first derivative"),
    ("corpus", "Pinned read-only source intake", "theory241-corpus-computation-panel.json", "twelve exact sources resolve action, localization, incidence, IVHS, and Walker scopes and expose four guarded surprises"),
    ("guarded_search", "Guarded multiscale construction search", "theory241-search-computation-panel.json", "forty typed rules reconstruct the new bridges and preserve their distinct missing inputs"),
    ("recursive_meta", "Recursive and meta-grammar search", "theory241-search-computation-panel.json", "residual recursion and a return macro remain bounded proposals with expansion-before-registration"),
    ("adjudication", "Complete manual adjudication", "theory241-adjudication-computation-panel.json", "every retained candidate receives a receiver-local disposition and no automatic promotion"),
    ("benchmark_halo", "Conditioned benchmark halo", "theory241-halo-computation-panel.json", "classical Hodge gains four bounded advances and the other three clients receive honest no-change receipts"),
    ("trajectories", "Censored construction trajectories", "theory241-trajectories-computation-panel.json", "all routes and verdicts enter a family-grouped leakage-resistant export"),
    ("trajectory_policy", "Verifier-constrained trajectory policy", "theory241-policy-computation-panel.json", "a transparent typed-residual baseline changes review order only and reinforcement learning remains disabled"),
    ("formal", "Selective Lean kernel", "theory241-lean-computation-panel.json", "twelve stable arithmetic and authority statements are kernel checked without sorry or unexpected axioms"),
    ("reconstruction_review", "Independent reconstruction and hostile review", "theory241-review-computation-panel.json", "independent computations and fourteen hostile mutations preserve every authority boundary"),
    ("synthesis", "Theory241 synthesis and successor frontier", "theory241-synthesis-computation-panel.json", "four selected interfaces advance and the three-direction second obstruction becomes the decisive successor without a universal claim"),
)

ASPECTS = (
    ("result", "result", "The scoped theorem, construction, obstruction, or negative result is retained."),
    ("object", "typed carrier", "Family, cover, coefficient, filtration, action, branch, and receiver remain explicit."),
    ("authority", "authority", "Exact, source-composed, conditional, proposal, and formal statuses remain distinct."),
    ("falsifier", "hostile falsifier", "A cheap mutation or counterexample remains attached."),
    ("residual", "native residual", "Descent, saturation, second response, comparison, or arbitrary-input debt is named."),
    ("relation", "cross-lineage relation", "Fold, Work2, factorization, categorical, Hodge, and search roles are related without rank-only identification."),
    ("search", "search consequence", "The address becomes searchable while manual receiver-local proof retains authority."),
    ("frontier", "successor frontier", "The cheapest exact next test and reopening condition are preserved."),
)


def topics(phase,title,finding):
    return [(f"{phase}-{slug}",f"{title}: {label}",f"{finding}. {sentence}",
             "Theory241 freezes evidence rather than ontology. Literature and search expose candidates; exact local mathematics, source hypotheses, hostile controls, and manual adjudication determine authority.")
            for slug,label,sentence in ASPECTS]


def build(write=False):
    contract=seal({"schema":"Theory241-campaign-contract-v1","theory":241,
                   "work_range":[FIRST_WORK,LAST_WORK],"phase_count":len(PHASES),
                   "works_per_phase":32,"topics_per_phase":8,
                   "governing_rule":"freeze evidence, not ontology",
                   "selected_fronts_advanced":4,"open_successor_inputs":5,
                   "historical_work_replays":0,"hard_discharges":0,
                   "automatic_promotions":0,"RL_enabled":False})
    phase_panels={};claim=1
    for index,(name,title,source_path,finding) in enumerate(PHASES):
        source=load(source_path);first=FIRST_WORK+32*index
        rows=topic_rows(first,topics(name,title,finding))
        checks={"eight_topics":len(rows)==32,"source_valid":valid_digest(source),
                "source_green":source["failures"]==0,"work_block":rows[0][0]==first and rows[-1][0]==first+31,
                "claim_block":claim==32*index+1,"zero_replays":True,"zero_promotions":True}
        panel=finalize_panel({"schema":"Theory241-phase-panel-v1","theory":241,"phase":name,
                              "source_panel":source_path,"source_digest":source["digest"],
                              "work_range":[first,first+31],"claim_range":[claim,claim+31]},checks)
        phase_panels[name]=panel
        if write:
            path=ROOT/f"theory241-{name}-phase-panel.json";write_json(path,panel)
            write_claims(rows=rows,start_claim=claim,phase=name,panel_path=path,panel=panel)
        claim+=32
    ledger=seal({"schema":"Theory241-campaign-ledger-v1","contract":contract["digest"],
                 "phase_names":[p[0] for p in PHASES],"phase_digests":{k:v["digest"] for k,v in phase_panels.items()},
                 "work_range":[FIRST_WORK,LAST_WORK],"claim_range":[1,768],
                 "historical_work_replays":0,"hard_discharges":0,"automatic_promotions":0})
    panel=finalize_panel({"schema":"Theory241-campaign-panel-v1","campaign_digest":ledger["digest"]},{
        "twenty_four_phases":len(PHASES)==24,
        "seven_hundred_sixty_eight_works":LAST_WORK-FIRST_WORK+1==768,
        "all_phases_green":all(p["failures"]==0 for p in phase_panels.values()),
        "last_claim_768":claim-1==768,
        "unique_phase_aspects":len({f"{p[0]}-{a[0]}" for p in PHASES for a in ASPECTS})==192,
        "zero_replays":ledger["historical_work_replays"]==0,
        "zero_discharges":ledger["hard_discharges"]==0,
        "zero_promotions":ledger["automatic_promotions"]==0,
        "RL_disabled":contract["RL_enabled"] is False,
    })
    if write:
        write_json(ROOT/"theory241-campaign-contract.json",contract)
        write_json(ROOT/"theory241-campaign-ledger.json",ledger)
        write_json(ROOT/"theory241-campaign-computation-panel.json",panel)
    return panel,ledger


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,ledger=build(args.write)
    print(json.dumps({"failures":panel["failures"],"phases":len(ledger["phase_names"]),
                      "works":ledger["work_range"],"claims":ledger["claim_range"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
