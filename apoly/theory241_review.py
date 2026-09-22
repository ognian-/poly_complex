#!/usr/bin/env python3
"""Authority, hostile-control, and source-scope review for Theory 241."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory241-governance-computation-panel.json", "theory241-blind-computation-panel.json",
    "theory241-integral-comparison-computation-panel.json", "theory241-higher-cycle-computation-panel.json",
    "theory241-globalization-computation-panel.json", "theory241-categorical-projection-computation-panel.json",
    "theory241-ivhs-computation-panel.json", "theory241-walker-derivative-computation-panel.json",
    "theory241-corpus-computation-panel.json", "theory241-search-computation-panel.json",
    "theory241-adjudication-computation-panel.json", "theory241-halo-computation-panel.json",
    "theory241-trajectories-computation-panel.json", "theory241-policy-computation-panel.json",
    "theory241-lean-computation-panel.json", "theory241-reconstruction-computation-panel.json",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    integral = load("theory241-integral-comparison.json")
    higher = load("theory241-higher-cycle.json")
    globalize = load("theory241-globalization.json")
    categorical = load("theory241-categorical-projection.json")
    ivhs = load("theory241-ivhs.json")
    walker = load("theory241-walker-derivative.json")
    corpus = load("theory241-corpus.json")
    adjudication = load("theory241-adjudication.json")
    hostiles = [
        {"id":"GRAM-IS-PRIMITIVITY", "mutation":"infer ambient integral primitivity from a nonzero determinant", "rejection":"not determined" in integral["ambient_saturation_guard"]["status"]},
        {"id":"ODD-SATURATION", "mutation":"allow an odd-primary saturation quotient", "rejection":integral["ambient_saturation_guard"]["only_possible_primes"] == [2]},
        {"id":"ONE-ROOT-MIXED", "mutation":"claim one-root coordinate ratios span the double augmentation", "rejection":higher["finite_exact_test"]["intersection_rank"] == 0},
        {"id":"BOUNDARY-IS-CLEAN", "mutation":"call a nonzero localization boundary a clean extendable normal function", "rejection":"singular" in higher["uniformizer_boundary_construction"]["branch"]},
        {"id":"T-REMOVES-DECK", "mutation":"use t=r^8 to assert integral deck descent of the anti-cycle", "rejection":"descend" in " ".join(higher["remaining_after_construction"])},
        {"id":"PROJECTOR-IS-GENERATOR", "mutation":"extract an invariant labelled cycle from an invariant Casimir", "rejection":"does not manufacture" in globalize["canonical_rank49_projector"]["guard"]},
        {"id":"FULL-MODULI-RETURN", "mutation":"transport the primitive class to a general full-moduli octic", "rejection":"rejected_target" in globalize["quantifier_correction"]},
        {"id":"FIRST-IVHS-INTEGRATES", "mutation":"promote the three tangent directions to actual difference-cycle arcs", "rejection":"cannot decide" in ivhs["first_order_theorem"]},
        {"id":"PLUS-IS-MINUS", "mutation":"apply the quadric complete-intersection theorem to the anti-class", "rejection":"difference" in ivhs["geometric_explanation"]["difference_ambiguity"]},
        {"id":"ONE-ACTION-HIRANO", "mutation":"collapse Hirano's two actions into one weight-eight base action", "rejection":"two actions" in categorical["two_action_clarification"]["bridge"]},
        {"id":"ORLOV-OBJECT-ASSUMED", "mutation":"treat the plane Koszul image as source-computed", "rejection":"uniform objectwise" in categorical["codimension_two_GRR"]["remaining"]},
        {"id":"STATIC-WALKER", "mutation":"read the collision tangent as a nonzero static central class", "rejection":"central object difference is zero" in walker["receiver"]["not_static"]},
        {"id":"PV-CENTRAL", "mutation":"apply isolated PV to the singular-line central cone", "rejection":"not used" in walker["receiver"]["PV_guard"]},
        {"id":"SELECTED-IS-UNIVERSAL", "mutation":"promote the rank-49 packet to all Hodge classes", "rejection":"arbitrary" in load("theory241-halo.json")["clients"]["classic_Hodge"]["remaining"]},
    ]
    authority = {
        "finite_exact": ["Smith profile", "divisor-space no-go", "incidence arithmetic", "IVHS rank", "Walker determinant", "Casimir action"],
        "kernel_checked": ["twelve finite arithmetic and authority declarations"],
        "source_composed": ["uniformizer specialization", "ordered flag-Hilbert cycle", "two-action Hirano SOD", "relative Walker receiver"],
        "conditional": ["ambient primitivity", "coarse descent", "second-response integrability", "relative sheaf projector", "Walker-classical comparison"],
        "proposal": ["semiregular object spread", "formal jet comparison", "polync transverse specialization", "return macro"],
        "not_claimed": ["arbitrary Hodge-locus coverage", "classical Hodge conjecture", "all smooth projective varieties"],
    }
    result = seal({
        "schema":"Theory241-authority-hostile-review-v1",
        "panels":[{"path":p,"digest":x["digest"],"sha256":file_digest(p)} for p,x in panels.items()],
        "hostile_controls":hostiles, "authority_ledger":authority,
        "adjudication_counts":adjudication["disposition_counts"],
        "review_verdict":"four selected interfaces advance substantially, the Walker tangent is newly exact, and the arbitrary-Hodge-class quantifier remains open",
        "historical_work_replays":0, "hard_discharges":0, "automatic_promotions":0,
    })
    checks = {
        "all_panels_valid":all(valid_digest(x) for x in panels.values()),
        "all_panels_green":all(x["failures"] == 0 for x in panels.values()),
        "sixteen_panels":len(panels) == 16,
        "fourteen_hostiles":len(hostiles) == 14,
        "all_hostiles_rejected":all(x["rejection"] for x in hostiles),
        "six_authority_classes":len(authority) == 6,
        "validated_candidates":adjudication["disposition_counts"]["validated-bridge"] > 0,
        "no_replays":result["historical_work_replays"] == 0,
        "no_hard_discharges":result["hard_discharges"] == 0,
        "zero_promotions":result["automatic_promotions"] == 0,
    }
    panel=finalize_panel({"schema":"Theory241-review-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory241-review.json",result)
        write_json(ROOT/"theory241-review-computation-panel.json",panel)
        (ROOT/"theory241-review.md").write_text(
            "# Theory 241 authority and hostile review\n\nSixteen green panels and fourteen hostile "
            "mutations were reviewed. Selected higher-Chow, proper-return, filtered-lattice, categorical "
            "projection, and Walker-tangent results survive, while descent, second response, relative "
            "comparison, and the arbitrary-class quantifier remain explicit.\n")
    return panel,result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"panels":len(result["panels"]),"hostiles":len(result["hostile_controls"])},indent=2))
    raise SystemExit(bool(panel["failures"]))
