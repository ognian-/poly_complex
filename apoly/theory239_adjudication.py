#!/usr/bin/env python3
"""Manual authority ledger for every retained Theory239 Hodge search object."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory239_common import ROOT, finalize_panel, seal, write_json


# Every retained output is named here deliberately.  There is no generic
# admission path: if search changes, the coverage check fails and a human must
# classify the new object.
DECISIONS = {
    "BlowupChowProfile1221": (
        "admit-algebraic-exact",
        "The Chow blow-up formula gives the [1,2,2,1] profile for Bl_{P1}(P3); this is a named-object computation, not a universal Hodge claim.",
    ),
    "BlowupFilteredPeriodComparison": (
        "admit-mixed-exact-source",
        "The exact Tate summands and the source comparison squares establish the filtered comparison only for the named blow-up client.",
    ),
    "BlowupFullCycleClassIsomorphism": (
        "admit-mixed-exact-source",
        "The cycle-class matrix is the identity on the explicit blow-up summands over Q; the carrier remains Bl_{P1}(P3).",
    ),
    "BlowupHodgeProfile1221": (
        "admit-mixed-exact-source",
        "The compatible blow-up decomposition reconstructs the Tate Hodge profile [1,2,2,1] on the named client.",
    ),
    "C2TimesC2GabberFirewall": (
        "retain-abductive-hole",
        "Neither the local equivariant-Gabber hypotheses nor two compatible collision involutions have been constructed; the source theorem does not cover S8^3.",
    ),
    "CertifiedCompleteFiniteCandidateSet": (
        "retain-abductive-hole",
        "The tropical certificate is meaningful only after a sparse zero-dimensional cycle-candidate system is supplied, and even then certifies census rather than Hodge span.",
    ),
    "CertifiedNontrivialCycleCandidateSet": (
        "retain-abductive-hole",
        "A finite candidate census and a same-carrier cycle-class nontriviality checker are both absent; numerical completeness cannot substitute for homology.",
    ),
    "CharacterVersusFixedPointSeparator": (
        "retain-abductive-hole",
        "The proposed separator needs a genuine local-system lift and strong 2-representation; character agreement would still be incomplete.",
    ),
    "CheckedFamilyCycleMacro": (
        "retain-proposal",
        "Expansion checks the observed instances only; it gives no theorem that registers the anti-unified macro as a general rule.",
    ),
    "CollisionNearbyHodgePacket": (
        "retain-abductive-hole",
        "The A1 nearby data and semistable LMHS came from distinct clients; a same-collision common-receiver instantiation is still required before the packet exists.",
    ),
    "ConservativeEquivariantDescentAudit": (
        "retain-abductive-hole",
        "The rational VHS has not been lifted to the genuine equivariant object required by the secondary-character audit.",
    ),
    "ControlledWallCycleTransport": (
        "retain-abductive-hole",
        "A proper relative cycle correspondence is exactly the missing effective-cycle mechanism; the codimension computation does not manufacture it.",
    ),
    "ConventionFixedPlaneOrlovMap": (
        "retain-mixed-exact-source",
        "The convention-fixed plane-window map is accepted on its named object, but it is not yet a family-level Orlov--Chow comparison.",
    ),
    "CycleManufactureCokernelAudit": (
        "retain-abductive-hole",
        "The perturbation cokernel is an informative analogy until a cycle-manufacture family and a common receiver are constructed.",
    ),
    "EffectiveButNonmovableCycleSeparator": (
        "admit-source-backed-separator",
        "The source example refutes effectivity-implies-movability on its own carrier; it supplies a guard, not an octic cycle.",
    ),
    "EffectivityMovementAudit": (
        "retain-abductive-hole",
        "The audit correctly asks for a proper relative correspondence, which remains missing; no transport conclusion follows from effectivity alone.",
    ),
    "EqualRankQuantumResidueSeparator": (
        "admit-mixed-exact-source-separator",
        "Exact residue polynomials separate equal-rank source blocks, proving that rank agreement is only a prefilter and not an object identification.",
    ),
    "EquivariantTracePrefilter": (
        "retain-abductive-hole",
        "The trace prefilter lacks its genuine lift and strong 2-representation and, even if built, cannot prove descent or effectivity.",
    ),
    "ExpandedFamilyCycleMacroCheck": (
        "retain-proposal",
        "The expanded route checks known support but deliberately stops before rule registration or theorem authority.",
    ),
    "ExplicitFullMiddleHodgeSpan": (
        "admit-restricted-family-theorem",
        "The 343 primitive cycle classes plus h^2 span the source-computed rank-344 middle Hodge group only on the very-general separated-variable locus.",
    ),
    "ExplicitPrimitiveHodgeSpan": (
        "admit-restricted-family-theorem",
        "Exact independence and the source target rank identify the explicit rank-343 image with the primitive Hodge target only on the named very-general split fibre.",
    ),
    "FactorwiseFullS8RestrictedMonodromy": (
        "retain-abductive-hole",
        "The restricted-transposition theorem still needs an actual pi-generic coefficient slice and simple-ramification witness for the split-octic root cover.",
    ),
    "FamilyCycleComparisonMacro": (
        "retain-proposal",
        "Anti-unification exposes a useful family-cycle pattern but does not prove it beyond the finite supporting instances.",
    ),
    "FilteredIntrinsicSpanCokernel": (
        "retain-source-scoped",
        "The source cokernel is a valid obstruction coordinate on its A-hypergeometric receiver, not a cycle-class cokernel for octic fourfolds.",
    ),
    "FilteredRegulatorNormalFunction": (
        "retain-abductive-hole",
        "No admissible higher Chow cycle or integral filtered chain map has been supplied, so the regulator/normal-function bridge remains conditional.",
    ),
    "GenuineS8CubedCycleSystem": (
        "retain-abductive-hole",
        "Equivariant local-system descent is available, but the stronger genuine equivariant lift requested by this route has not been built.",
    ),
    "HodgeAbductiveResidualMap": (
        "retain-proposal",
        "The map accurately inventories missing interfaces, but an inventory of residuals is not a new mathematical implication.",
    ),
    "HodgeFrontierWithHostiles": (
        "retain-source-scoped-composite",
        "The composite packages verified clients and source hostiles without widening any receiver or discharging a benchmark obligation.",
    ),
    "HorizontalPrimitiveCycleSubVHS": (
        "admit-restricted-family-theorem",
        "Relative algebraic cycles, exact monodromy matrices, and smooth-proper compatibility give a horizontal rank-343 algebraic sub-VHS on the split family only.",
    ),
    "LiteralPlaneTransportObstruction": (
        "admit-negative-exact",
        "The codimension-36 incidence bound rules out generic transport of the same literal planes, while leaving other cycles and correspondences open.",
    ),
    "LocalEquivariantNisnevichPresentation": (
        "retain-abductive-hole",
        "A C2 collision can use the source theorem only after all affine, smooth-pair, field, and action hypotheses are supplied.",
    ),
    "LocalMovingCycleChart": (
        "retain-abductive-hole",
        "Both equivariant-Gabber hypotheses and a Gersten moving input are missing; a local chart would not by itself globalize.",
    ),
    "MonodromyEquivariantSpecializationSquare": (
        "retain-abductive-hole",
        "The nearby Hodge packet does not provide the missing relative Chow specialization or algebraic naturality square.",
    ),
    "NoNonzeroGlobalRationalSectionUnderFullS8CubedMonodromy": (
        "admit-negative-mixed-source",
        "The augmentation invariant calculation is exact; the geometric H^0 conclusion additionally uses the full S8^3 monodromy identification retained from Theory233 and does not erase the descended sub-local-system.",
    ),
    "NormalFunctionRankWall": (
        "retain-source-scoped",
        "The rank-g versus rank-(g-1) wall is a genuine source theorem for pointed curves; no same-family octic normal function is asserted.",
    ),
    "ObstructionResolvedHodgeFingerprint": (
        "retain-guarded-schema",
        "The nine typed fields are a comparison schema; matching a fingerprint proposes work and never identifies distinct carriers.",
    ),
    "OcticInfinitesimalWallDetector": (
        "retain-abductive-hole",
        "Porting the normal-function wall requires an octic Abel--Jacobi normal function on the same family, which is absent.",
    ),
    "OneDimensionalDescentStressTest": (
        "retain-abductive-hole",
        "The test cannot run honestly before the split-octic pi-generic slice and simple-ramification witness are constructed.",
    ),
    "OrthogonalBlowupHodgeClient": (
        "admit-mixed-exact-source",
        "All three Hodge obligations are realized on Bl_{P1}(P3), making it an orthogonal control rather than evidence for the universal benchmark.",
    ),
    "PlaneLocusCodimension36": (
        "admit-finite-exact",
        "The parameter and Grassmannian dimension count gives a codimension lower bound of 36 for octics containing a plane.",
    ),
    "RecursiveHodgeAdapterFrontier": (
        "retain-proposal",
        "Recursive search exposes a bounded-grammar frontier; it neither proves completeness nor fills the named adapter holes.",
    ),
    "RelativeBottChernComparisonCell": (
        "retain-source-scoped",
        "The relative Bott--Chern cell is accepted in the source blow-up setting and is not promoted to an arbitrary-family period theorem.",
    ),
    "RestrictedCycleClassMap": (
        "admit-restricted-family-theorem",
        "The executable Q(2) cycle-class map is same-fibre and same-generator on the rank-343 split-octic subspace; arbitrary rational Hodge classes remain outside scope.",
    ),
    "RestrictedFilteredPeriodComparison": (
        "admit-restricted-family-theorem",
        "Betti/de Rham comparison commutes generatorwise on the 343 relative cycles and descends equivariantly, but no singular-collision extension is claimed.",
    ),
    "SameObjectOrlovChowCycleClassDiagram": (
        "retain-abductive-hole",
        "A global Orlov family and convention-compatible family functor are missing; the object-level window cannot fill the diagram.",
    ),
    "SchubertFWTwistSeparator": (
        "retain-source-scoped-separator",
        "The source Schubert client separates weight and filtration data on its own mixed-Hodge-module carrier only.",
    ),
    "Theory239HodgeFrontierPacket": (
        "admit-guarded-composite",
        "The packet faithfully composes the restricted sub-VHS, period square, wall obstruction, and orthogonal control without adding a new universal conclusion.",
    ),
    "UnorderedRank343AlgebraicSubVHS": (
        "admit-restricted-family-theorem",
        "The exact S8^3 action descends the rank-343 algebraic sub-VHS to the unordered split base; it does not supply a global labelled frame.",
    ),
    "WeightGradedLocalCohomologyMHM": (
        "retain-source-scoped",
        "The mixed-Hodge-module calculation is admitted on the Schubert-support receiver and supplies no cycle manufacture on the octic family.",
    ),
}


MACRO_DECISIONS = {
    "T239-M01": "The meta-level residual recursion is useful on its three observed instances, but bounded support cannot authorize a new grammar rule.",
    "T239-M02": "The blow-up comparison chain is valid for the named Tate client; anti-unification does not make it a general blow-up theorem.",
    "T239-M03": "The primitive-to-full-span chain is valid on the restricted split locus; its two instances do not justify universal cycle-span registration.",
}


CROSS_CARRIER_OUTPUTS = {
    "CharacterVersusFixedPointSeparator",
    "CycleManufactureCokernelAudit",
    "EqualRankQuantumResidueSeparator",
    "FilteredIntrinsicSpanCokernel",
    "NormalFunctionRankWall",
    "ObstructionResolvedHodgeFingerprint",
    "SchubertFWTwistSeparator",
    "WeightGradedLocalCohomologyMHM",
}


def render(result):
    lines = [
        "# Theory 239 manual adjudication",
        "",
        "Every retained candidate and macro was reviewed against the same-object, coefficient/Tate, filtration, effectivity, monodromy, and authority guards. Search made no promotion.",
        "",
        "| ID | Output | Decision | Remaining debt |",
        "|---|---|---|---|",
    ]
    for row in result["candidate_adjudications"]:
        debt = ", ".join(row["missing"] + row["residuals"]) or "none"
        lines.append(f"| {row['candidate_id']} | `{row['output']}` | {row['manual_decision']} | {debt} |")
    lines.extend(["", "## Macro candidates", ""])
    for row in result["macro_adjudications"]:
        lines.append(f"- `{row['macro_id']}`: {row['manual_decision']}. {row['manual_reason']}")
    lines.extend([
        "",
        "## Boundary",
        "",
        "The restricted split-family theorems, exact negative obstructions, and orthogonal blow-up client are accepted at their stated authority. None proves the classical Hodge conjecture, none fills a missing effective-cycle correspondence, and none identifies cross-carrier objects. Hard benchmark discharges and automatic promotions are both zero.",
        "",
    ])
    return "\n".join(lines)


def build(write=False):
    search = json.loads((ROOT / "theory239-search.json").read_text())
    outputs = {row["output"] for row in search["retained_candidates"]}
    decisions = []
    for row in search["retained_candidates"]:
        decision, reason = DECISIONS[row["output"]]
        decisions.append({
            "candidate_id": row["candidate_id"],
            "output": row["output"],
            "status": row["status"],
            "authority_before": row["authority"],
            "authority_after_manual": row["authority"],
            "authority_ceiling": row["authority"],
            "missing": row["missing"],
            "residuals": row["residuals"],
            "manual_decision": decision,
            "manual_reason": reason,
            "reason": reason,
            "cross_carrier_identification": False,
            "benchmark_hard_discharge": False,
            "automatic_promotion": False,
        })

    macros = []
    for row in search["macro_rule_candidates"]:
        macro_id = row.get("macro_id", row.get("id"))
        macros.append({
            "macro_id": macro_id,
            "authority_before": row["authority"],
            "manual_decision": "retain-proposal-no-registration",
            "manual_reason": MACRO_DECISIONS[macro_id],
            "reason": MACRO_DECISIONS[macro_id],
            "automatic_registration": False,
            "automatic_promotion": False,
        })

    result = seal({
        "schema": "Theory239-complete-manual-adjudication-v1",
        "search_digest": search["digest"],
        "candidate_adjudications": decisions,
        "macro_adjudications": macros,
        "decision_counts": dict(Counter(row["manual_decision"] for row in decisions)),
        "authority_counts": dict(Counter(row["authority_after_manual"] for row in decisions)),
        "accepted_scoped_outputs": [row["output"] for row in decisions if row["manual_decision"].startswith("admit")],
        "remaining_interface_debt": [
            "RelativeChowSpecialization",
            "GlobalOrlovFamily",
            "AdmissibleHigherChowCycle",
            "ProperRelativeCycleCorrespondence",
            "new effective cycles beyond the codimension-36 literal-plane wall",
        ],
        "manual_boundary": "receiver-local mathematics adjudicates; search and source proximity only expose candidates",
        "benchmark_hard_discharges": 0,
        "automatic_promotions": 0,
        "automatic_macro_registrations": 0,
    })
    checks = {
        "search_has_49_candidates": search["candidate_count"] == 49 == len(search["retained_candidates"]),
        "explicit_decision_table_exactly_covers_outputs": outputs == set(DECISIONS) and len(DECISIONS) == 49,
        "all_candidates_reviewed_once": len(decisions) == len({row["candidate_id"] for row in decisions}) == 49,
        "all_three_macros_reviewed": len(macros) == 3 and {row["macro_id"] for row in macros} == set(MACRO_DECISIONS),
        "all_reasons_nonempty": all(row["manual_reason"] for row in decisions + macros),
        "authority_never_widened": all(row["authority_before"] == row["authority_after_manual"] for row in decisions),
        "holes_never_admitted": all(not row["manual_decision"].startswith("admit") for row in decisions if row["missing"]),
        "residuals_never_erased": all(row["residuals"] == source["residuals"] for row, source in zip(decisions, search["retained_candidates"])),
        "proposals_never_admitted": all(not row["manual_decision"].startswith("admit") for row in decisions if row["authority_before"] == "proposal"),
        "cross_carrier_candidates_not_identified": all(
            not row["cross_carrier_identification"] for row in decisions if row["output"] in CROSS_CARRIER_OUTPUTS
        ),
        "macro_registration_zero": all(not row["automatic_registration"] for row in macros),
        "hard_discharges_zero": result["benchmark_hard_discharges"] == 0 and all(not row["benchmark_hard_discharge"] for row in decisions),
        "automatic_promotions_zero": result["automatic_promotions"] == 0 and all(not row["automatic_promotion"] for row in decisions + macros),
    }
    panel = finalize_panel({
        "schema": "Theory239-adjudication-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory239-adjudication.json", result)
        write_json(ROOT / "theory239-adjudication-computation-panel.json", panel)
        (ROOT / "theory239-adjudication.md").write_text(render(result))
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "candidates": len(result["candidate_adjudications"]),
        "macros": len(result["macro_adjudications"]),
        "decision_counts": result["decision_counts"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
