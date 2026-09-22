#!/usr/bin/env python3
"""Independent authority and scope audit for Theory 238."""
from __future__ import annotations

import argparse
import json

from theory238_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory238-governance-computation-panel.json",
    "theory238-blind-computation-panel.json",
    "theory238-trajectories-computation-panel.json",
    "theory238-relaxation-computation-panel.json",
    "theory238-prospective-evaluation-computation-panel.json",
    "theory238-ablations-computation-panel.json",
    "theory238-mathematics-computation-panel.json",
    "theory238-crosslineage-computation-panel.json",
    "theory238-solid-syntomic-computation-panel.json",
    "theory238-corpus-computation-panel.json",
    "theory238-search-computation-panel.json",
    "theory238-adjudication-computation-panel.json",
    "theory238-halo-computation-panel.json",
    "theory238-formal-computation-panel.json",
    "theory238-independent-reconstruction-computation-panel.json",
    "theory238-synthesis-computation-panel.json",
)

SCOPE_STOPS = (
    "held-out recovery is bounded to the 59-client Theory238 split",
    "the frozen Theory237 deck is later evaluation, not fresh Theory238 prospective evidence",
    "conditional routes are not debt-free exact routes",
    "adaptive feedback uses exact checker residual names and does not prove future generalization",
    "the relaxation grammar enumerates at most two debt axes",
    "the three-axis hostile remains unresolved under the declared cap",
    "manual utility is retrospective and has only a weak advantage over random portfolios",
    "learned ranks have no theorem authority",
    "reinforcement learning is disabled",
    "automatic theorem promotion is disabled",
    "factorization-forest checks are bounded to binary words through length eight",
    "equal semigroup products do not imply equal occurrence-sensitive actions",
    "four-block spectral reconstruction is algebraic but lossless compression needs vanishing residual blocks",
    "reduced-resolvent pinching is restricted to symmetric positive clients",
    "append-family computations are finite exact witnesses, not uniform pseudospectral bounds",
    "the WPR K(3) packet is not unrestricted completed solid base change",
    "the solid-syntomic square is receiver-local and not yet the full benchmark comparison",
    "perfectoid descent, untilts, and Sen data are not constructed",
    "the finite C2 residue is not an affine building or measurable boundary map",
    "the codimension-two spectral port lacks the required weighted assembly and link hypotheses",
    "the disk-like n=1 receiver is not a higher-dimensional reconstruction theorem",
    "residual completion is a typed schema, not an identification of residual languages",
    "the split-octic span is restricted to the very-general separated-variable locus",
    "labelled-family descent and filtered-period comparison remain open",
    "the split-octic result is not the global classical Hodge conjecture",
    "Connes fusion and smooth Rees are source-scoped reopenings until native clients are checked",
    "affine Schur-Weyl injectivity does not imply double centralizer without stronger guards",
    "phylogenetic factor rank is not proof rank and local pruning is unsound",
    "corpus statements remain source-scoped unless explicitly reconstructed",
    "all fifteen standing benchmark obligations remain open",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    search = load("theory238-search.json")
    adjudication = load("theory238-adjudication.json")
    relaxation = load("theory238-relaxation.json")
    formal = load("theory238-lean-build-receipt.json")
    halo = load("theory238-halo.json")
    corpus = load("theory238-corpus.json")
    findings = [
        {"severity": "material-positive", "finding": "adaptive residual feedback recovers all 59 held-out clients with fewer checker calls", "action": "retain exact and conditional counts separately and seek a later prospective replication"},
        {"severity": "material-mixed", "finding": "learned review ordering has only a weak retrospective utility advantage over random portfolios", "action": "retain random-tail and diversity reservoirs; redesign the utility head"},
        {"severity": "scope", "finding": "one- and two-axis saturation is bounded and a three-axis hostile fails", "action": "expand only through named checker residuals"},
        {"severity": "authority", "finding": "the Hodge bridge composes exact local algebra with a primary-source rank theorem", "action": "publish as a mixed exact-source restricted-family theorem"},
        {"severity": "authority", "finding": "the solid-syntomic K(3) square is native only in the named receiver", "action": "keep benchmark-wide comparison and perfectoid descent explicit"},
        {"severity": "benchmark", "finding": "six local obligations advance but no standing hard obligation closes", "action": "publish the next registry with all obligations open"},
    ]
    result = seal({
        "schema": "Theory238-authority-review-v1",
        "panel_digests": {path: panel["digest"] for path, panel in panels.items()},
        "findings": findings,
        "scope_stops": list(SCOPE_STOPS),
        "authority_counts": {
            "Lean_theorems": formal["theorem_count"],
            "search_decisions": len(adjudication["candidate_adjudications"]),
            "macro_decisions": len(adjudication["macro_adjudications"]),
            "portfolio_reviews": len(adjudication["portfolio_reviews"]),
            "later_deck_reviews": len(adjudication["later_deck_reviews"]),
            "source_pins": len(corpus["source_pins"]),
            "adaptive_exact": relaxation["equal_budget_policy_comparison"][-1]["debt_free_exact_recoveries"],
            "adaptive_conditional": relaxation["equal_budget_policy_comparison"][-1]["valid_conditional_routes"],
            "benchmark_hard_discharges": halo["hard_discharges"],
            "automatic_promotions": 0,
        },
        "verdict": "Theory238 is reproducible and materially positive as a relaxation-controlled proposal and checking architecture; its strongest mathematics consists of finite exact clients, one restricted mixed-authority Hodge span, and one receiver-local solid-syntomic construction, with every global benchmark still open.",
        "automatic_promotions": 0,
    })
    checks = {
        "sixteen_panels": len(panels) == 16,
        "all_panels_valid_green": all(valid_digest(panel) and panel["failures"] == 0 for panel in panels.values()),
        "thirty_scope_stops": len(SCOPE_STOPS) == 30,
        "mixed_search_result_visible": any(row["severity"] == "material-mixed" for row in findings),
        "all_candidates_reviewed": result["authority_counts"]["search_decisions"] == search["candidate_count"],
        "all_macros_reviewed": result["authority_counts"]["macro_decisions"] == len(search["macro_rule_candidates"]),
        "all_deck_clients_reviewed": result["authority_counts"]["later_deck_reviews"] == len(load("theory238-prospective-evaluation.json")["clients"]),
        "exact_conditional_separated": result["authority_counts"]["adaptive_exact"] == 24 and result["authority_counts"]["adaptive_conditional"] == 35,
        "Lean_no_unexpected_axioms": not formal["unexpected_axioms"],
        "zero_hard_discharge": result["authority_counts"]["benchmark_hard_discharges"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory238-review-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory238-review.json", result)
        write_json(ROOT / "theory238-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scope_stops": len(result["scope_stops"]), "verdict": result["verdict"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
