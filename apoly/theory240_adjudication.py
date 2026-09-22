#!/usr/bin/env python3
"""Complete receiver-local adjudication of Theory240 search candidates."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory240_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


VALIDATED = {
    "BoundaryLimitBifurcation": "localization degree and the extendable-limit theorem force two distinct branches",
    "CH2C1GluingInterface": "the double-locus motivic interface is correctly typed, without asserting a class exists",
    "CH3U1ToCH2Boundary": "localization lowers codimension and fixes the required CH^3(U,1) source",
    "CentralCohomologicalLift": "local invariant cycles supplies a central cohomological lift after semistable reduction",
    "CohomologyChowSeparator": "surjectivity in cohomology does not imply algebraicity",
    "Degree8SemistableModel": "the pinned quasi-homogeneous theorem applies after the recorded internal checks",
    "DominanceNoveltySeparator": "the exact Hilbert counts separate incidence dominance from primitive novelty",
    "ExceptionalPlaneCandidate": "the equations define 64 paired exceptional planes; no nonvanishing Chow claim is included",
    "ExceptionalVanishingGramComparison": "the 64-generator intersection table and 15 relations give exactly the generic rank-49 anti-plane Gram",
    "FixedFibreOrlovFirewall": "the fixed-fibre general-type SOD is not a relative equivalence",
    "GuardedRelativeOrlovPacket": "Hirano's source supplies the relative LG decomposition with two base-category complements",
    "LiteralPlaneWallCodimension36": "the Hilbert-incidence calculation obstructs literal-plane dominance",
    "ModulusAdmissibilityContract": "the source gives a conditional admissibility contract, not a cycle producer",
    "PrelogCompatibleRank49Candidate": "Q_plus and Q_minus have identical double-locus restrictions, yielding formal prelog compatibility",
    "QuasiHomogeneousCollision": "the corrected local germ has weights (4,1,1,1,1), degree eight, and Milnor number 2401",
    "RelativeTotalSpaceLGSOD": "the relative total-space factorization SOD is source-backed on its stated carrier",
    "RelativeChowSpecialization": "the weighted strict-transform trace and nondegenerate exceptional Gram identify the selected rational rank-49 specialization",
    "SameCollisionLMHSInstantiation": "the rank-49 sign packet is now realized in the same collision's finite-monodromy LMHS",
    "SelectedRank49LMHSPacket": "the rational deck-sign projector selects the exact rank-49 packet",
    "SameReceiverExceptionalVanishingIdentification": "standard cycle-class specialization on the constructed regular model links the explicit exceptional packet to the selected nearby class",
}

ANALOGY = {
    "NonlinearReplacementSupport": "the persistent-support construction is carrier-specific and currently only suggests an octic search shape",
    "OcticKElevatorTemplate": "the source's elevator changes dimension and is a template until a return correspondence exists",
    "Theory240AbductiveResidualMap": "this is an exact description of missing types but not a geometric construction",
    "Theory240HodgeFrontier": "this is a guarded synthesis packet, not a new comparison theorem",
    "RecursiveWallCompletionFrontier": "reachability is bounded by the frozen grammar and carries no truth authority",
}

REJECT = {
    "CheckedCollisionMacro": "registration is rejected while its primitive expansion still contains an absent Bloch precycle and unproved comparison maps",
    "ExpandedCollisionMacroCheck": "formal expansion exposes unresolved native inputs and therefore fails the macro-registration gate",
}


def build(write=False):
    search = load("theory240-search.json")
    decisions = []
    for row in search["retained_candidates"]:
        output = row["output"]
        if output in VALIDATED and not row["missing"] and not row["residuals"]:
            disposition, reason = "validated-scoped", VALIDATED[output]
        elif output in REJECT:
            disposition, reason = "bounded-reject", REJECT[output]
        elif output in ANALOGY:
            disposition, reason = "observer-level-analogy", ANALOGY[output]
        else:
            disposition = "conditional-with-named-debt"
            reason = ("the construction has the right exposed interfaces, but requires " +
                      ", ".join(row["missing"] + row["residuals"]))
        decisions.append({
            "candidate_id": row["candidate_id"], "output": output, "disposition": disposition,
            "reason": reason, "missing": row["missing"], "residuals": row["residuals"],
            "authority_before": row["authority"], "automatic_promotion": False,
            "next_falsifier": (row["missing"] + row["residuals"] + ["carrier mismatch"])[0],
        })
    counts = Counter(row["disposition"] for row in decisions)
    decisive = {
        "SameCollisionLMHSInstantiation": "filled for the selected rank-49 packet; not a universal Hodge result",
        "RelativeChowSpecialization": "filled on the selected rational rank-49 labelled sublattice; integral saturation and arbitrary classes remain",
        "GlobalOrlovFamily": "relative total-space LG SOD constructed; sheaf-side projector and classical ch2 comparison remain",
        "AdmissibleHigherChowCycle": "correct type and exceptional support identified; explicit Bloch functions and admissibility remain",
        "ProperRelativeCycleCorrespondence": "K-elevator and spread routes identified; degree-correct proper return remains absent",
    }
    result = seal({
        "schema": "Theory240-complete-manual-adjudication-v1",
        "search_digest": search["digest"], "candidate_count": len(decisions),
        "decisions": decisions, "disposition_counts": dict(counts),
        "decisive_input_status": decisive,
        "strongest_new_construction": "the explicit prelog-compatible rank-49 exceptional-plane packet",
        "strongest_falsifier": "a zero or wrong Gram for the Q_plus-Q_minus augmentation packet",
        "hard_discharges": [], "automatic_promotions": 0,
    })
    checks = {
        "search_valid": valid_digest(search),
        "all_candidates_adjudicated": len(decisions) == search["candidate_count"],
        "ids_unique": len({row["candidate_id"] for row in decisions}) == len(decisions),
        "four_dispositions": all(counts[k] > 0 for k in ("validated-scoped", "conditional-with-named-debt", "observer-level-analogy", "bounded-reject")),
        "every_conditional_names_debt": all(row["missing"] or row["residuals"] for row in decisions if row["disposition"] == "conditional-with-named-debt"),
        "five_inputs": len(decisive) == 5,
        "no_hard_discharge": result["hard_discharges"] == [],
        "zero_promotions": result["automatic_promotions"] == 0 and all(not row["automatic_promotion"] for row in decisions),
    }
    panel = finalize_panel({"schema": "Theory240-adjudication-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-adjudication.json", result)
        write_json(ROOT / "theory240-adjudication-computation-panel.json", panel)
        (ROOT / "theory240-adjudication.md").write_text(
            "# Theory 240 manual adjudication\n\n"
            f"All {len(decisions)} retained search candidates were classified receiver by receiver. "
            "The same-collision LMHS is filled for the selected packet; the four remaining decisive "
            "interfaces retain named native debt. No candidate was automatically promoted.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "candidates": result["candidate_count"],
                      "dispositions": result["disposition_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
