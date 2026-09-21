#!/usr/bin/env python3
"""Manual mathematical adjudication of every Theory232 search candidate."""
from __future__ import annotations

import argparse
import json

from theory232_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


DECISIONS = {
    "ExplicitFermatPlanes": ("admit-theorem", "all 512 paired-coordinate planes satisfy the Fermat equation"),
    "FermatPlaneIntersectionKernel": ("admit-theorem", "transverse and excess-intersection calculations give 0,1,-6,43"),
    "ExplicitRank343Cycles": ("admit-theorem", "the 343 signed eight-plane combinations are honest codimension-two cycles"),
    "Rank343CycleGram": ("admit-theorem", "all 117649 entries match the exact Kronecker formula"),
    "Rank343CycleClassInjection": ("admit-theorem", "the nonzero determinant makes the cycle-class map injective on this span"),
    "MFCycleAddressAdapter": ("admit-scoped-adapter", "the two families share the exact root-address augmentation tensor and proportional Gram shape"),
    "MFCycleClassIdentification": ("retain-blocked", "no boundary-bulk-to-plane-cycle comparison has been proved"),
    "VeryGeneralRank343Cycles": ("retain-blocked", "flat spreading or a variational correspondence is absent"),
    "ClassicHodgeDischarge": ("retain-blocked", "a Fermat special-fibre theorem does not solve arbitrary classical Hodge"),
    "FiniteDBPathCdga": ("admit-theorem", "the endpoint-constrained interval algebra is an explicit cdga"),
    "DBIntervalContraction": ("admit-theorem", "evaluation, section, and eta satisfy the contraction and side identities exactly"),
    "DBPathCyclicComplex": ("admit-theorem", "constant paths induce normalized cyclic mixed maps"),
    "NativeDBSixGeneratorCompanion": ("admit-theorem", "the six named chains close under b and B in the even finite path model"),
    "RelativeGuccionePair": ("admit-source-scoped", "the r,1|r pair is relative and has the named low-degree small-model image"),
    "NativeDBHN1Transgression": ("admit-source-scoped", "the Euler detector sees the nonzero relative HN1 class"),
    "FullGeometricDBComparison": ("retain-blocked", "the blowup mixed-Hodge diagram and all-degree filtered retract remain absent"),
    "DBCycleMasseyBridge": ("retain-blocked", "the relevant Abel-Jacobi domain and full geometric DB comparison are missing"),
    "C2IsotropyRecovery": ("admit-theorem", "the common two-element stabilizer is exactly the global action kernel"),
    "EquivariantSheafCategory": ("admit-theorem", "the transitive action groupoid is Morita equivalent to Rep_Q(C2)"),
    "FiniteSheafFunctionReceiver": ("admit-theorem", "the two simple inertia characters separate the hidden isotropy"),
    "SphericalHeckeCorner": ("admit-theorem", "the eight double-coset indicators form an associative convolution algebra"),
    "WeilNewtonSheafShadow": ("admit-schema", "the external tensor product is exact while its geometric identifications stay guarded"),
    "ParahoricMotivicReceiver": ("retain-blocked", "the geometric finite-link restriction functor is missing"),
    "GeometricParahoricFunctionReceiver": ("retain-blocked", "geometric Weil descent and normalized sheaf-function are missing"),
    "ParahoricNewtonComparison": ("retain-blocked", "actual B(G,mu), Satake normalization, and stabilized trace remain"),
    "IndexedCutCategories": ("admit-theorem", "finite semisimple categories are explicitly assigned to every address"),
    "CategoricalFourCutTransport": ("admit-theorem", "rotation, duality, bidual, and cut natural maps are explicit"),
    "RationalDicyclicCocycle": ("admit-theorem", "the 48-by-48 sign table satisfies every cocycle identity and is rationally nontrivial"),
    "ProjectiveCutPseudofunctor": ("admit-theorem", "the sign cocycle supplies coherent scalar natural transformations"),
    "GeometricPerverseSchober": ("retain-blocked", "geometric SOD categories and spherical monads have not been attached"),
    "MicrolocalSchoberComparison": ("retain-blocked", "microlocal support and Radon comparison require the geometric schober"),
    "NativeDualizableNuclearCategory": ("admit-source-scoped", "the pinned solid-perfectoid theorem gives the named dualizable category"),
    "NuclearCategoryLimitExchange": ("admit-source-scoped", "dualizability makes category tensoring preserve all small limits"),
    "NuclearHyperdescentExchange": ("admit-source-scoped", "the theorem applies to the native quasi-pro-etale hypercover limit"),
    "NuclearObjectTowerExchange": ("retain-conditional", "an individual dualizable nuclear object has not been selected"),
    "SenSurjectivity": ("retain-blocked", "perfectoidness alone is insufficient and the needed extra hypothesis is unnamed"),
    "PerfectoidSenNoGo": ("admit-negative", "the pinned paper supplies a genuine nonsurjective perfectoid torsor"),
    "WitnessCompleteRealizationSchema": ("admit-schema", "five clients support the finite faithful-witness pattern without carrier identification"),
    "CentralC2CoefficientPattern": ("admit-analogy", "both clients expose coefficient-sensitive central C2 data, but no common object is claimed"),
    "TypedRealizationAdapterRequest": ("retain-proposal", "a typed missing-input request guides work but proves nothing"),
    "ExplicitMultiscaleCandidate": ("retain-proposal", "cross-scale composition remains heuristic until exact local adjudication"),
}


FALSE_IDENTIFICATIONS = (
    ("the 343 cycles live on a very-general octic", "they are constructed on the Fermat special fibre"),
    ("the cycle Gram identifies plane and matrix-factorization classes", "it only aligns addresses and normalized lattice shape"),
    ("independence in cohomology proves a basis for all primitive Hodge classes", "only the displayed 343-dimensional span is controlled"),
    ("the finite path algebra is the blowup mixed-Hodge diagram", "it is an identity-comparison residual model"),
    ("every product companion chain is relative", "alpha|beta and beta|alpha are ambient chains"),
    ("a low-degree Guccione image is an all-degree multiplicative retract", "the completed filtered retract is still missing"),
    ("finite groupoid sheaf-function is the parahoric sheaf-function theorem", "the geometric link and normalization are absent"),
    ("external Newton labels are B(G,mu)", "no Kottwitz data is attached"),
    ("rational splitting exists over Z[1/3]", "the projectors divide by two"),
    ("a semisimple indexed category is a perverse schober", "spherical and microlocal structure is absent"),
    ("the dicyclic cocycle changes the object permutation", "it changes coherence while K0 action stays fixed"),
    ("category dualizability makes every object dualizable", "these are distinct categorical levels"),
    ("perfectoid implies Sen-surjective", "the pinned counterexample disproves this"),
    ("the shared C2 wall identifies Hecke and schober carriers", "it is a guarded structural analogy only"),
    ("witness-complete means globally complete", "faithfulness is relative to a finite named observer family"),
    ("search completion promotes a theorem", "manual reconstruction and authority checks remain decisive"),
)


def build(write=False):
    search = load("theory232-search.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        decision, reason = DECISIONS[candidate["output"]]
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
        "schema": "Theory232-manual-adjudication-v1", "search_digest": search["digest"],
        "decisions": decisions, "false_identifications": rejected, "summary": summary,
        "manual_rule": "an explicit carrier plus a faithful witness matrix licenses only the scoped realization actually reconstructed",
    })
    outputs = {row["output"] for row in decisions}
    checks = {
        "search_digest_valid": valid_digest(search),
        "all_candidates_once": len(decisions) == len(outputs) == len(search["retained_candidates"]),
        "forty_one_decisions": len(decisions) == 41,
        "all_templates_used": outputs == set(DECISIONS),
        "missing_inputs_not_admitted_as_theorems": all(not row["missing"] or row["decision"].startswith("retain") for row in decisions),
        "sixteen_false_identifications": len(rejected) == 16,
        "search_outputs_proposal_only": all(row["decision"] == "retain-proposal" for row in decisions if row["output"] in {"TypedRealizationAdapterRequest", "ExplicitMultiscaleCandidate"}),
        "central_pattern_only_analogy": next(row for row in decisions if row["output"] == "CentralC2CoefficientPattern")["decision"] == "admit-analogy",
        "zero_hard_discharges": summary["hard_discharges"] == 0,
        "zero_automatic_promotions": summary["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-adjudication.json", result)
        write_json(ROOT / "theory232-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
