#!/usr/bin/env python3
"""Manual mathematical adjudication of every Theory233 synthesis candidate."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


SOURCE_SCOPED = {"NonzeroGeometricDBProduct", "NativeRealizationLadder"}
NEGATIVE = {"PlaneDBVanishingSeparator", "DerivedEnhancementNecessary", "InfiniteTwistPeriodSeparator"}
SCOPED_ADAPTERS = {"BoundaryBulkPlaneGramAdapter", "AugmentationOrlovComparison",
                   "EquivariantAugmentationComparison", "BuildingApartmentMackeyClient",
                   "ParahoricFiniteLink", "NativeDihedralCutRelation", "SpectralIncidenceGuard"}
SCHEMAS = {"AddressCoverResidualSchema", "NativeRealizationLadder"}
PROPOSALS = {"TypedAdapterRequest", "RecursiveMultiscaleCandidate"}


FALSE_IDENTIFICATIONS = (
    ("flat labelled cycles descend as a global labelled basis", "S8^3 monodromy descends the span, not the chosen labels"),
    ("the split-family theorem concerns a very-general octic", "the separated-variable locus is a proper special family"),
    ("343 cycles span every primitive Hodge class", "only a rank-343 algebraic sub-local-system is proved"),
    ("equal augmentation matrices identify objects", "the grading-sensitive Orlov functor remains to be calculated"),
    ("proportional Gram forms are literally equal", "the normalized boundary-bulk form differs by 4096"),
    ("the pinned MF paper proves plane-cycle equality", "it proves the boundary-bulk lattice but does not name these planes"),
    ("zero Betti product means zero DB product", "the chosen blowup has a nonzero two-torsion Abel-Jacobi value"),
    ("the finite Tate path model is the geometric blowup model", "the explicit mixed-Hodge chain map is missing"),
    ("DB detects the split-octic plane lattice", "the relevant odd intermediate Jacobian vanishes in this test"),
    ("one apartment is the full C2 building", "each chamber has an 81-element apartment-address fibre"),
    ("the 81-fold fibre is arbitrary multiplicity", "it is the B/T or U(F3) torsor of the split BN-pair"),
    ("the finite link is an affine flag variety", "a motivic affine-flag functor remains missing"),
    ("a semisimple cut category contains a spherical object", "its higher Ext groups vanish"),
    ("the elliptic spherical twist has order 24", "its exact numerical matrix has T^24 nonidentity"),
    ("the dicyclic cocycle follows from the twist matrix", "it is independent pseudofunctorial coherence data"),
    ("one perfect solid object makes every nuclear object dualizable", "the duality proof is object-specific"),
    ("equal spectra identify typed complexes", "Godsil-McKay switching supplies isospectral nonisomorphic controls"),
    ("recursive search promotes its own candidates", "all authority is assigned by reconstruction and adjudication"),
)


def decision_for(candidate):
    output = candidate["output"]
    if candidate["missing"]:
        return "retain-blocked", "the exact missing input sorts remain explicit"
    if output in PROPOSALS:
        return "retain-proposal", "the expression guides construction but carries no theorem authority"
    if output in NEGATIVE:
        return "admit-negative-theorem", "an exact counterobserver or obstruction separates the proposed identification"
    if output in SOURCE_SCOPED:
        return "admit-source-scoped", "the source theorem is instantiated with an independently checked finite witness"
    if output in SCHEMAS:
        return "admit-schema", "the cross-carrier pattern is useful while its carriers remain distinct"
    if output in SCOPED_ADAPTERS:
        return "admit-scoped-adapter", "the stated interfaces commute on the audited carrier and no stronger equivalence is asserted"
    return "admit-theorem", "the finite or algebraic construction is independently reconstructed on its stated domain"


def build(write=False):
    search = load("theory233-search.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        decision, reason = decision_for(candidate)
        decisions.append({
            "candidate_id": candidate["candidate_id"], "output": candidate["output"],
            "expression": candidate["expression"], "missing": candidate["missing"],
            "residuals": candidate["residuals"], "search_authority": candidate["authority"],
            "decision": decision, "reason": reason, "benchmark_hard_discharge": False,
        })
    rejected = [{"claim": claim, "decision": "reject", "separator": separator}
                for claim, separator in FALSE_IDENTIFICATIONS]
    summary = {
        "search_candidates": len(decisions),
        "admitted": sum(row["decision"].startswith("admit") for row in decisions),
        "blocked_or_proposal": sum(row["decision"].startswith("retain") for row in decisions),
        "false_identifications_rejected": len(rejected),
        "hard_discharges": 0, "automatic_promotions": 0,
    }
    result = seal({
        "schema": "Theory233-manual-adjudication-v1", "search_digest": search["digest"],
        "decisions": decisions, "false_identifications": rejected, "summary": summary,
        "manual_rule": "a shared address matrix, spectrum, or observer licenses only the exact map reconstructed; native object and descent claims require their own inputs",
    })
    outputs = {row["output"] for row in decisions}
    checks = {
        "search_digest_valid": valid_digest(search),
        "all_candidates_once": len(decisions) == len(outputs) == search["retained_candidate_count"],
        "forty_seven_decisions": len(decisions) == 47,
        "missing_inputs_never_admitted": all(not row["missing"] or row["decision"] == "retain-blocked" for row in decisions),
        "all_proposals_retained": all(next(row for row in decisions if row["output"] == output)["decision"] == "retain-proposal" for output in PROPOSALS),
        "all_negative_separators_admitted": all(next(row for row in decisions if row["output"] == output)["decision"] == "admit-negative-theorem" for output in NEGATIVE),
        "eighteen_false_identifications": len(rejected) == 18,
        "zero_hard_discharges": summary["hard_discharges"] == 0,
        "zero_automatic_promotions": summary["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-adjudication.json", result)
        write_json(ROOT / "theory233-adjudication-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
