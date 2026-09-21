#!/usr/bin/env python3
"""Manual adjudication of every Theory230 foundry candidate."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


DECISIONS = {
    "NormalizedDBRelativeMixed": ("admit-scoped", "canonical normalized relative mixed complex on the even postcohomology algebra only"),
    "DBDegreeOneTransgression": ("admit-theorem", "B(r)=1|r and bB(r)=B^2(r)=0 in normalized chains"),
    "NonzeroDBHH1": ("admit-theorem", "the Tate Euler detector kills boundaries and takes omega_r to 2r"),
    "DBHN0NoGo": ("admit-theorem", "the first negative-cyclic lift equation is obstructed; SBI gives the same separator"),
    "DBHarmonicHN1Repair": ("admit-theorem", "the canonical nonzero HN1 transgression replaces the false degree-zero lift"),
    "FullDBChainComparison": ("retain-blocked", "a source degree-one companion and a fully Koszul Guccione retract are absent"),
    "BetaCorrection": ("admit-source-scoped", "the Hodge-defect Beta factor is source-native in its commuting nilpotent scope"),
    "FilteredDefectCocycle": ("admit-theorem", "Gamma cancellation proves the formal correction 2-cocycle coefficientwise"),
    "FilteredCoherentConvolution": ("admit-scoped", "coherence is exact once the source-scoped correction and filtered client hypotheses hold"),
    "FullNormalizerGroup": ("admit-theorem", "the 32-element multiplication and inverse tables were independently enumerated"),
    "FullNormalizerActionGroupoid": ("admit-theorem", "the 8-object 256-arrow transformation groupoid preserves ambient incidence"),
    "NormalizerH1Module": ("admit-theorem", "the integral graph H1 action and its character/Smith witnesses are exact"),
    "H1MinimalIsotropyReceiver": ("admit-theorem", "quotient by the true order-two H1 kernel gives a faithful rank-128 receiver"),
    "D8HeckeNoGo": ("admit-theorem", "rank-64 D8 coefficients erase residual C2 isotropy detected on H1"),
    "WeilNormalizerSpan": ("admit-conditional", "finite Frobenius and tame semidirect controls are exact, but no isotropy-to-Galois-inertia map exists"),
    "NewtonLabelledReceiver": ("admit-schema", "external labels are necessary and give a pointwise selector; no genuine B(G,mu) attachment is supplied"),
    "ParahoricNewtonComparison": ("retain-blocked", "sheaf-function, enriched Satake, local-global trace, Weil, and label interfaces remain"),
    "OrlovEulerProjectionSchema": ("admit-theorem", "I-EG^-1B is the exact numerical right-orthogonal projector once Euler data are supplied"),
    "Rank343OrlovProjection": ("retain-blocked", "the two actual 512-entry Euler rows are absent"),
    "Rank343SameObjectCycles": ("retain-blocked", "Euler rows and the projected CH2 cycle-class matrix are absent"),
    "CY2401SameObjectControl": ("admit-source-scoped", "the Calabi-Yau identity-projector control remains source-scoped and non-universal"),
    "ContragredientActionGroupoid": ("admit-theorem", "the strict finite duality transports every arrow by inverse transpose and squares to identity"),
    "PeriodicSODContragredientShadow": ("admit-source-scoped", "the source periodic-SOD duality is a valid target for the exact finite shadow"),
    "ContragredientSchoberTransport": ("retain-blocked", "natural transformations, braid cocycle, and the 24-address receiver remain"),
    "FiniteFreeCechDescent": ("admit-theorem", "the nonsplit quadratic degreewise equalizer is exact"),
    "BoundedPerfectCechDescent": ("admit-theorem", "finite sums, shifts, cones, and retracts extend the exact calculation"),
    "UnboundedFiniteTorDescent": ("admit-source-scoped", "the pinned theorem supplies the honest unbounded completeness guard"),
    "FiniteTorSolidSenPacket": ("admit-scoped", "the finite-etale Kummer leg has Tor dimension zero while the Sen residual and tower debt remain"),
    "UnrestrictedUnboundedComparison": ("reject-control", "the source direct-sum example disproves unrestricted tensor preservation"),
    "SignedRadonRetraction": ("admit-source-scoped", "the sign-normalized retract is source-native in the stated microlocal category"),
    "CategoricalRetractProjector": ("admit-theorem", "P=Ur is formally idempotent; sign erasure has rank-one defect"),
    "KernelVisibleNativeRepairSchema": ("admit-schema", "seven bounded clients support an anti-unified search schema, not a universal ontology"),
    "NativeRepairRequest": ("retain-proposal", "a typed missing-input request is useful search output but has no mathematical authority"),
}


def build(write=False):
    search = load("theory230-search.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        decision, reason = DECISIONS[candidate["output"]]
        decisions.append({
            "candidate_id": candidate["candidate_id"], "output": candidate["output"],
            "expression": candidate["expression"], "missing": candidate["missing"],
            "residuals": candidate["residuals"], "search_authority": candidate["authority"],
            "decision": decision, "reason": reason, "benchmark_hard_discharge": False,
        })
    false_identifications = [
        ("HC0 survival implies an HN0 lift", "the Euler-detected Connes boundary is nonzero"),
        ("the HN1 transgression is a full DB chain comparison", "the source companion and Koszul retract are absent"),
        ("the Beta coefficient alone is a global filtered equivalence", "the source Hodge and nilpotence scope remains"),
        ("full arrow-faithful and H1-minimal normalizer receivers are identical", "their ranks are 256 and 128"),
        ("the D8 quotient receives ambient H1", "residual C2 has trace and primitive Smith defects"),
        ("apartment isotropy is tame Galois inertia", "the groups occupy different typed interfaces"),
        ("a Newton cutoff is an internal convolution idempotent", "the chamber action is transitive and the source cutoff is pointwise"),
        ("rank 343 determines the two Orlov mutations", "the Euler rows are independent missing data"),
        ("finite contragredient duality proves schober pseudonaturality", "categorical natural transformations and cocycles are absent"),
        ("bounded-perfect descent implies unrestricted unbounded exchange", "the direct-sum counterexample separates them"),
        ("finite-Tor base change proves tower tensor-limit exchange", "it preserves completeness but does not supply that comparison"),
        ("a signed Radon retract is a global categorical equivalence", "a retract projector is deliberately weaker"),
    ]
    rejected = [{"claim": claim, "decision": "reject", "separator": separator}
                for claim, separator in false_identifications]
    result = seal({
        "schema": "Theory230-manual-adjudication-v1", "search_digest": search["digest"],
        "decisions": decisions, "false_identifications": rejected,
        "summary": {
            "search_candidates": len(decisions),
            "admitted": sum(row["decision"].startswith("admit") for row in decisions),
            "blocked_or_proposal": sum(row["decision"].startswith("retain") for row in decisions),
            "rejected_controls": sum(row["decision"] == "reject-control" for row in decisions),
            "false_identifications_rejected": len(rejected),
            "hard_discharges": 0, "automatic_promotions": 0,
        },
        "manual_rule": "exact receiver identity, hypotheses, native realization, and authority outrank search score",
    })
    outputs = {row["output"] for row in decisions}
    checks = {
        "search_valid": valid_digest(search),
        "all_candidates_once": len(decisions) == len(search["retained_candidates"]) == len(outputs),
        "thirty_three_decisions": len(decisions) == 33,
        "all_decision_templates_used": outputs == set(DECISIONS),
        "missing_inputs_not_unconditionally_admitted": all(not row["missing"] or row["decision"] in {"retain-blocked", "admit-conditional"} for row in decisions),
        "twelve_false_identifications_rejected": len(rejected) == 12 and all(row["decision"] == "reject" for row in rejected),
        "unrestricted_control_rejected": next(row for row in decisions if row["output"] == "UnrestrictedUnboundedComparison")["decision"] == "reject-control",
        "anti_unification_only_schema": next(row for row in decisions if row["output"] == "KernelVisibleNativeRepairSchema")["decision"] == "admit-schema",
        "zero_hard_discharges": result["summary"]["hard_discharges"] == 0,
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-adjudication.json", result)
        write_json(ROOT / "theory230-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
