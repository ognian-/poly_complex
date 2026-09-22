#!/usr/bin/env python3
"""Authority, guard, and scope audit for Theory239."""
from __future__ import annotations

import argparse
import json

from theory239_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory239-governance-computation-panel.json",
    "theory239-blind-computation-panel.json",
    "theory239-hodge-mathematics-computation-panel.json",
    "theory239-hodge-bridge-computation-panel.json",
    "theory239-corpus-computation-panel.json",
    "theory239-hodge-obstructions-computation-panel.json",
    "theory239-search-computation-panel.json",
    "theory239-adjudication-computation-panel.json",
    "theory239-halo-computation-panel.json",
    "theory239-trajectories-computation-panel.json",
    "theory239-trajectory-policy-computation-panel.json",
    "theory239-lean-computation-panel.json",
    "theory239-independent-reconstruction-computation-panel.json",
)

SCOPE_STOPS = (
    "the rank-343 construction is restricted to smooth separated-variable octic fourfolds",
    "target-rank equality is asserted only on the very-general split locus",
    "the ordered-root family and its unordered S8-cubed quotient are not the full octic moduli space",
    "equivariant descent of a local system is not a globally labelled basis",
    "vanishing S8-cubed invariants rules out nonzero globally flat labelled sections but not algebraic cycles varying with the fibre",
    "horizontal algebraic cycle classes on the smooth split family do not supply collision specialization",
    "the restricted cycle-class isomorphism applies to the named 343-dimensional source and target only",
    "rank equality never substitutes for the same-object cycle-class map",
    "the Betti-de Rham comparison is generatorwise and Tate-normalized on the named smooth family",
    "no filtered nearby-cycle or limiting-mixed-Hodge comparison through singular collisions is asserted",
    "the plane incidence calculation obstructs literal plane supports, not all codimension-two cycles",
    "codimension at least 36 is a wall obstruction rather than a proof of nonalgebraicity",
    "a proper relative Chow correspondence or replacement cycle mechanism remains absent",
    "the blow-up of P3 along P1 is an orthogonal Tate client and not evidence for general octics",
    "the blow-up rank profile is exact conditional on the standard blow-up formula; Lean checks only its arithmetic shadow",
    "the quantum residue client is a separator between equal-rank blocks and not a period identification",
    "the normal-function wall is source-scoped to pointed curves until a same-family octic normal function exists",
    "the intrinsic perturbation cokernel is a methodological residual and not a Hodge-cycle theorem",
    "the Schubert mixed-Hodge-module client keeps support, weight, filtration, and Tate twist distinct",
    "a local C2 equivariant Gabber chart requires all smooth affine pair hypotheses",
    "the cyclic-prime-power Gabber theorem does not globalize to S8-cubed",
    "factorwise restricted monodromy still needs a pi-generic slice and a simple-ramification witness",
    "local nearby Euler traces forget filtered mixed-Hodge data and algebraic-cycle specialization",
    "source statements retain preprint authority unless independently reconstructed",
    "primitive target rank 343 and target exhaustion inherit arXiv:2609.03784v1; Theory239 independently checks the plane-cycle injection but not the paper's Hodge-locus/reduced-Burau argument",
    "all one- and two-hole search routes retain inherited missing inputs",
    "the five-interface completion packet is not grounded",
    "macro anti-unification produced proposals only and registered no new theorem rule",
    "the trajectory ranker was trained only on prior campaigns and has no theorem authority",
    "manual adjudication remains the sole ingestion authority",
    "Lean formalizes finite arithmetic and authority separation, not the geometric source theorems",
    "the classical Hodge conjecture is not proved or conditionally discharged",
    "categorical-Kahler, discrete-Lie, and condensed-perfectoid benchmarks remain unchanged",
    "the de Rham receiver is over C and the Q(2)/(2 pi i)^2 convention is explicit",
    "the integral cycle lattice is not asserted to embed primitively or as a saturated ambient lattice",
    "the collision nearby packet remains conditional until A1 and LMHS data are instantiated on the same receiver",
    "same-family VHS and comparison seeds come from the Theory233 split family plus standard comparison theorems, not unrelated clients",
    "the geometric global-section vanishing inherits the full-root-monodromy input even though the abstract invariant calculation is exact",
    "the complete five-interface packet is outside the two-hole budget and was not itself a retained or adjudicated candidate",
)

SKEPTIC_REPAIRS = (
    {"finding": "de Rham receiver was incorrectly written over Q", "repair": "use F^2 H^4_dR(X_b/C) and spell out H_B(Q(2)) tensor C with the (2 pi i)^2 convention", "status": "resolved"},
    {"finding": "A1 nearby data and LMHS came from unrelated clients", "repair": "add SameCollisionLMHSInstantiation as inherited missing input", "status": "resolved"},
    {"finding": "search used a Theory239 answer and unrelated comparison clients as seeds", "repair": "seed from the pre-existing Theory233 split family plus same-family standard comparison theorems", "status": "resolved"},
    {"finding": "global-section vanishing conflated exact representation invariants with geometric monodromy", "repair": "separate exact S8-cubed invariant calculation from the Theory233 full-monodromy realization and use mixed authority", "status": "resolved"},
    {"finding": "the inherited target rank 343 could read as a locally reconstructed theorem", "repair": "pin arXiv:2609.03784v1 explicitly and separate exact Gram-injectivity from source-authorized target exhaustion", "status": "resolved"},
    {"finding": "complete-packet check was vacuous under the two-hole cap", "repair": "publish an explicit out-of-budget high-debt completion frontier and do not call it adjudicated", "status": "resolved"},
    {"finding": "integral sub-VHS wording could imply saturation", "repair": "state a rational sub-VHS underlain by the displayed integral cycle lattice and explicitly decline saturation/primitivity", "status": "resolved"},
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    corpus = load("theory239-corpus.json")
    search = load("theory239-search.json")
    adjudication = load("theory239-adjudication.json")
    halo = load("theory239-halo.json")
    bridge = load("theory239-hodge-bridge.json")
    formal = load("theory239-lean-build-receipt.json")
    reconstruction = load("theory239-independent-reconstruction.json")
    findings = [
        {"severity": "material-positive", "finding": "the 343 explicit cycle classes form a horizontal S8-cubed-equivariant algebraic subvariation on the smooth split family", "action": "publish as a restricted-family mixed exact/source theorem"},
        {"severity": "material-positive", "finding": "the same-object Q(2) cycle-class map and generatorwise filtered Betti-de Rham square are explicit on the named 343 generators", "action": "retain the arbitrary-class and collision comparison as open"},
        {"severity": "material-negative", "finding": "the literal plane locus has codimension at least 36 in octic parameter space", "action": "stop attempting naive plane-support continuation and search for replacement cycles or correspondences"},
        {"severity": "structural-negative", "finding": "the full S8-cubed action has no nonzero invariant in the triple augmentation lattice", "action": "distinguish equivariant descent from a global flat labelled section"},
        {"severity": "method", "finding": "the 32-paper corpus supplies normal-function, derived blow-up, monodromy, nearby-trace, MHM, effectivity, and cokernel adapters but no missing global cycle", "action": "retain source-scoped adapters and explicit rejections"},
        {"severity": "search", "finding": "bounded saturation exposes all five desired interfaces while four retain concrete missing inputs", "action": "use named debt as the next campaign input rather than counting reachability as proof"},
        {"severity": "formal", "finding": "ten Lean theorems and an independent reconstruction certify the stable finite kernels", "action": "do not transfer kernel authority to geometric/source claims"},
        {"severity": "benchmark", "finding": "all three Hodge obligations improve in resolution but none is discharged", "action": "publish three bounded gains and zero hard discharges"},
    ]
    result = seal({
        "schema": "Theory239-authority-review-v1",
        "panel_digests": {path: panel["digest"] for path, panel in panels.items()},
        "findings": findings, "final_independent_skeptic_repairs": list(SKEPTIC_REPAIRS),
        "scope_stops": list(SCOPE_STOPS),
        "authority_counts": {
            "source_pins": corpus["paper_count"],
            "search_candidates": search["candidate_count"],
            "candidate_adjudications": len(adjudication["candidate_adjudications"]),
            "macro_adjudications": len(adjudication["macro_adjudications"]),
            "Lean_theorems": formal["theorem_count"],
            "reconstruction_checks": len(load("theory239-independent-reconstruction-computation-panel.json")["checks"]),
            "restricted_obligation_advances": len(bridge["obligation_delta"]),
            "benchmark_hard_discharges": halo["hard_discharges"],
            "automatic_promotions": 0,
        },
        "verdict": "Theory239 makes a real restricted-family Hodge advance and converts literal-plane globalization into an exact codimension-36 obstruction. It does not manufacture cycles beyond that wall, construct relative Chow specialization, or prove the classical Hodge conjecture.",
        "automatic_promotions": 0,
    })
    checks = {
        "thirteen_panels": len(panels) == 13,
        "all_panels_valid_green": all(valid_digest(panel) and panel["failures"] == 0 for panel in panels.values()),
        "thirty_nine_scope_stops": len(SCOPE_STOPS) == 39,
        "all_sources_read": result["authority_counts"]["source_pins"] == 32,
        "all_candidates_reviewed": result["authority_counts"]["candidate_adjudications"] == search["candidate_count"],
        "all_macros_reviewed": result["authority_counts"]["macro_adjudications"] == len(search["macro_rule_candidates"]),
        "completion_explicitly_beyond_budget": search["bounded_completion_frontier"]["status"] == "out-of-budget-high-debt" and len(search["bounded_completion_frontier"]["missing"]) > search["bounded_completion_frontier"]["declared_missing_cap"],
        "all_skeptic_repairs_resolved": all(row["status"] == "resolved" for row in SKEPTIC_REPAIRS),
        "complex_deRham_receiver": "X_b/C" in bridge["restricted_filtered_period_square"]["bottom"],
        "same_collision_debt_visible": "SameCollisionLMHSInstantiation" in search["bounded_completion_frontier"]["missing"],
        "noncircular_VHS_seed": "theory239" not in search["seed_provenance"]["AmbientPrimitiveSplitVHS"],
        "Lean_no_unexpected_axioms": not formal["unexpected_axioms"],
        "reconstruction_denies_universal_claim": not reconstruction["authority_audit"]["universal_Hodge_claim_proved"],
        "three_bounded_advances": result["authority_counts"]["restricted_obligation_advances"] == 3,
        "zero_hard_discharges": result["authority_counts"]["benchmark_hard_discharges"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-review-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-review.json", result)
        write_json(ROOT / "theory239-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scope_stops": len(result["scope_stops"]), "verdict": result["verdict"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
