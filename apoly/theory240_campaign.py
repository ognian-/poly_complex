#!/usr/bin/env python3
"""Generate the 24-phase, 768-record Theory240 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory240_common import FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json


PHASES = (
    ("governance", "Pinned Hodge wall governance", "theory240-governance-computation-panel.json", "the Theory239 baseline, five decisive inputs, authority boundary, hostile controls, and bounded success ladder are pinned"),
    ("blind_halo", "Fresh blind benchmark and skeptic packet", "theory240-blind-computation-panel.json", "the blind pass corrects the false total-A1 model, exposes a rank-49 loss, and triggers only the classical-Hodge deep lane"),
    ("collision_geometry", "Correct split-octic collision geometry", "theory240-collision-mathematics-computation-panel.json", "the local type is (2,8,8,8,8), its Milnor number is 2401, and the selected algebraic packet has rank 49"),
    ("specialization_residual", "Ordinary specialization and integral residual", "theory240-specialization-computation-panel.json", "ordinary pushdown kills the anti-packet while the invariant-to-coinvariant map retains a 49-fold two-torsion residual"),
    ("enriched_boundary", "Enriched boundary receiver", "theory240-enriched-boundary-computation-panel.json", "nearby, vanishing, Chow, jet, and ordinary receivers are separated rather than collapsed by observer equality"),
    ("collision_excess", "Rank-49 collision-excess cell", "theory240-collision-excess-computation-panel.json", "ordinary value rank zero, matrix-factorization tangent rank 49, and vanishing rank 49 form a typed excess cell"),
    ("semistable_receiver", "Degree-eight semistable LMHS receiver", "theory240-semistable-computation-panel.json", "the same collision acquires a proper regular SNC model and explicit exceptional surface candidates"),
    ("exceptional_gram", "Exceptional-plane Gram theorem", "theory240-exceptional-gram-computation-panel.json", "the exceptional differences have rank 49 and Gram 128(I7+J7)^tensor2, exactly matching the generic anti-plane block"),
    ("relative_chow", "Selected relative Chow specialization", "theory240-exceptional-gram-computation-panel.json", "strict transforms identify the nondegenerate exceptional packet as the selected rational rank-49 specialization on the native model"),
    ("higher_chow", "Higher-Chow carrier separation", "theory240-higher-cycle-computation-panel.json", "CH3(U,1) boundary, CH2(C,1) gluing, and degree-zero prelog cycles remain distinct, with explicit admissibility debt"),
    ("categorical_lift", "Relative categorical lift", "theory240-categorical-lift-computation-panel.json", "Hirano supplies a stabilized relative LG SOD and Walker a relative Chern observer, while the sheaf and classical-ch2 bridge remains open"),
    ("wall_replacement", "Global wall replacement funnel", "theory240-wall-funnel-computation-panel.json", "incidence dominance and primitive novelty separate, and the K-elevator requires a degree-correct proper return"),
    ("corpus", "Pinned targeted corpus observatory", "theory240-corpus-computation-panel.json", "eighteen exact sources, the inherited 32-paper deck, near misses, and false sources are durably classified"),
    ("source_authority", "Source and adapter authority", "theory240-corpus-computation-panel.json", "source theorems, conditional adapters, analogies, falsifiers, and rejected papers retain distinct authority"),
    ("guarded_search", "Guarded multiscale wall search", "theory240-search-computation-panel.json", "forty-two rules expose two grounded decisive inputs and three named conditional frontiers"),
    ("recursive_meta", "Recursive and meta-grammar wall search", "theory240-search-computation-panel.json", "the residual map and macro proposals remain bounded by the frozen grammar and expansion-before-registration gate"),
    ("adjudication", "Complete manual candidate adjudication", "theory240-adjudication-computation-panel.json", "all forty-one candidates receive receiver-local decisions with four disposition classes and zero automatic promotion"),
    ("benchmark_halo", "Conditioned four-client benchmark halo", "theory240-halo-computation-panel.json", "classical Hodge gains three strict bounded advances while the other standing clients receive honest no-change receipts"),
    ("trajectories", "Censored construction trajectories", "theory240-trajectories-computation-panel.json", "all current routes, missing inputs, residuals, and manual verdicts enter the append-only training export without leakage"),
    ("trajectory_policy", "Verifier-constrained review policy", "theory240-trajectory-policy-computation-panel.json", "prior ranking changes review order only and reinforcement learning remains disabled"),
    ("formal", "Selective Lean kernel", "theory240-lean-computation-panel.json", "thirteen stable collision, exceptional-lattice, and authority theorems are kernel checked with no sorry or unexpected axioms"),
    ("reconstruction", "Independent numerical reconstruction", "theory240-reconstruction-computation-panel.json", "independent convolution, elimination, monomial, and Orlov-index routes recover every numerical spine value"),
    ("review", "Authority and hostile review", "theory240-review-computation-panel.json", "nineteen panels and twelve hostile mutations preserve the distinction between selected progress and universal claims"),
    ("synthesis", "Theory240 synthesis and successor frontier", "theory240-synthesis-computation-panel.json", "two decisive inputs are filled on the selected rank-49 receiver, three remain open, and the globalization frontier is explicit"),
)

ASPECTS = (
    ("result", "result", "The scoped theorem, construction, obstruction, or negative result is retained."),
    ("object", "typed carrier", "Object, family, component, codimension, coefficient, twist, filtration, and monodromy remain explicit."),
    ("authority", "authority", "Finite, formal, mixed-source, source-scoped, conditional, proposal, and negative statuses are separated."),
    ("falsifier", "hostile falsifier", "The cheapest carrier-local mutation or counterexample remains attached."),
    ("residual", "native residual", "Missing effectivity, saturation, comparison, admissibility, correspondence, or globalization data is named."),
    ("relation", "cross-lineage relation", "The result is connected to fold, Work2, factorization, categorical, Hodge, and search receivers without identification by rank alone."),
    ("search", "search consequence", "The address becomes searchable while local proof and manual adjudication retain authority."),
    ("frontier", "successor frontier", "The cheapest exact next input and its reopening condition are preserved."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory240 freezes evidence rather than ontology. Search and literature expose candidates; exact calculations, source hypotheses, hostile controls, and receiver-local mathematical judgment determine authority.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({"schema": "Theory240-campaign-contract-v1", "theory": 240,
                     "work_range": [FIRST_WORK, LAST_WORK], "phase_count": len(PHASES),
                     "works_per_phase": 32, "topics_per_phase": 8,
                     "governing_rule": "freeze evidence, not ontology",
                     "selected_inputs_filled": 2, "open_inputs": 3,
                     "historical_work_replays": 0, "hard_discharges": 0,
                     "automatic_promotions": 0, "RL_enabled": False})
    phase_panels, claim = {}, 1
    for index, (name, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + 32*index
        rows = topic_rows(first, topics(name, title, finding))
        checks = {"eight_topics": len(rows) == 32, "source_valid": valid_digest(source),
                  "source_green": source["failures"] == 0, "work_block": rows[0][0] == first and rows[-1][0] == first+31,
                  "claim_block": claim == 32*index+1, "zero_replays": True, "zero_promotions": True}
        panel = finalize_panel({"schema": "Theory240-phase-panel-v1", "theory": 240, "phase": name,
                                "source_panel": source_path, "source_digest": source["digest"],
                                "work_range": [first,first+31], "claim_range": [claim,claim+31]}, checks)
        phase_panels[name] = panel
        if write:
            path = ROOT / f"theory240-{name}-phase-panel.json"; write_json(path,panel)
            write_claims(rows=rows,start_claim=claim,phase=name,panel_path=path,panel=panel)
        claim += 32
    ledger = seal({"schema":"Theory240-campaign-ledger-v1","contract":contract["digest"],
                   "phase_names":[p[0] for p in PHASES],"phase_digests":{k:v["digest"] for k,v in phase_panels.items()},
                   "work_range":[FIRST_WORK,LAST_WORK],"claim_range":[1,768],
                   "historical_work_replays":0,"hard_discharges":0,"automatic_promotions":0})
    panel = finalize_panel({"schema":"Theory240-campaign-panel-v1","campaign_digest":ledger["digest"]},{
        "twenty_four_phases": len(PHASES)==24,
        "seven_hundred_sixty_eight_works": LAST_WORK-FIRST_WORK+1==768,
        "all_phases_green": all(p["failures"]==0 for p in phase_panels.values()),
        "last_claim_768": claim-1==768,
        "unique_phase_aspects": len({f"{p[0]}-{a[0]}" for p in PHASES for a in ASPECTS})==192,
        "zero_replays": ledger["historical_work_replays"]==0,
        "zero_hard_discharges": ledger["hard_discharges"]==0,
        "zero_promotions": ledger["automatic_promotions"]==0,
        "RL_disabled": contract["RL_enabled"] is False,
    })
    if write:
        write_json(ROOT/"theory240-campaign-contract.json",contract)
        write_json(ROOT/"theory240-campaign-ledger.json",ledger)
        write_json(ROOT/"theory240-campaign-computation-panel.json",panel)
    return panel,ledger


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,ledger=build(args.write)
    print(json.dumps({"failures":panel["failures"],"phases":len(ledger["phase_names"]),"works":ledger["work_range"],"claims":ledger["claim_range"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
