#!/usr/bin/env python3
"""Manual mathematical adjudication of every Theory228 search proposal."""
from __future__ import annotations

import argparse
import json

from theory228_common import ROOT, finalize_panel, load, seal, write_json


DECISIONS = {
    "ObserverFamilySufficientStatistic": ("admit-bounded-schema", "finite factorization theorem checked; observer family and escape residual must remain explicit"),
    "ValuativeSufficientStatistic": ("admit-source-scoped", "Golay pilot exact and universal valuative theorem source-scoped; no extension to nonvaluative observers"),
    "PerfectoidSenCounterobserver": ("admit-mixed-separator", "cusp cokernel is exact and source supplies perfectoid preservation; this is a negative guard, not descent"),
    "KaroubiHarmonicPacket": ("admit-mixed-kernel", "finite projector/Green identities exact for n=2..8; general relative cyclic decomposition source-scoped"),
    "AbsoluteHodgeKaroubiFoldPacket": ("retain-conditional", "the DB-to-relative-cyclic comparison and nonzero harmonic-image proof are absent"),
    "CutAddressedPlanarPacket": ("admit-bounded-obstruction", "exhaustive length-four cut completion is exact; no unbounded trace or presentation theorem"),
    "CyclicSchoberTransportPacket": ("retain-conditional", "stabilization suggests the correct missing carrier but categorification and choice-independence debts remain"),
    "CompanionDualityPacket": ("admit-source-scoped", "F3 orthogonal-complement pilots are exact; general companion-product bijection remains source-scoped"),
    "HyperspecialResiduePacket": ("admit-finite-exact", "W(3,3)=Sp4(F3) spherical residue data are exact; affine-building inclusion is not globalization"),
    "W33ParahoricPacket": ("retain-abductive", "requires a full-normalizer Hecke lift and coefficient-compatible link registration"),
    "StableGeometricTracePacket": ("admit-source-scoped", "Newton-stratum stable geometric formula retained with all hypotheses; spectral passage not claimed"),
    "ParahoricNewtonPacket": ("retain-abductive", "normalizer-Hecke and Satake-trace maps are both missing; measurable globalization remains farther downstream"),
    "PrimitiveHodgeMFLattice": ("admit-source-scoped", "rank-343 fixture is exact and source theorem gives the named family; not an arbitrary classical cycle producer"),
    "HigherCodimensionCyclePacket": ("retain-blocked", "the search correctly stops at the missing classical Chow-cycle producer"),
    "FilteredConvolutionComparison": ("admit-source-scoped", "beta correction and nilpotent pilot are exact within Hodge-Tate/Kummer scope only"),
    "HIIFormalDegreePacket": ("admit-source-dependency", "paired G2 papers yield a guarded dependency route, not a native numerical formal-degree computation"),
}


NEGATIVES = (
    ("G2EqualsDiscreteLieBenchmark", "reject-identification", "p-adic endoscopy supplies neither an equivariant chain map nor a measurable building boundary map"),
    ("FormalDegreeEqualsRDICTraceRank", "reject-identification", "normalised representation-theoretic formal degree and von Neumann trace rank have different carriers and measures"),
    ("StableGeometricTraceEqualsSpectralAutomorphy", "reject-identification", "the cited Newton-stratum result deliberately stops at the geometric stable side"),
    ("MatroidCondensedEqualsCondensedMathematics", "reject-terminology", "condensed cyclic-flat incidence is unrelated to condensed/solid mathematics"),
    ("EtaleCharacteristicCycleProducesComplexHodgeCycle", "reject-identification", "singular-support/characteristic-cycle comparison is not a Chow-to-Hodge cycle producer"),
)


def build(write=False):
    search = load("theory228-search.json")
    halo = load("theory228-halo.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        status, reason = DECISIONS[candidate["output"]]
        decisions.append({
            "candidate_id": candidate["candidate_id"], "output": candidate["output"],
            "search_status": candidate["status"], "decision": status, "reason": reason,
            "missing": candidate["missing"], "residuals": candidate["residuals"],
            "atlas_admissible": status.startswith("admit-"),
            "standing_hard_discharge": False,
        })
    negative = [{"proposal": name, "decision": status, "reason": reason,
                 "atlas_admissible": False} for name, status, reason in NEGATIVES]
    masks = [{"masked_rule": row["masked_rule"], "target": row["target"],
              "decision": "visibility-calibration-only",
              "reason": "alternative route confirms grammar connectivity, not independent theorem discovery"}
             for row in search["masked_recovery"]]
    admitted = [row for row in decisions if row["atlas_admissible"]]
    conditional = [row for row in decisions if row["decision"].startswith("retain-")]
    result = seal({
        "schema": "Theory228-manual-adjudication-v1",
        "parents": {"search": search["digest"], "halo": halo["digest"],
                    "observer": load("theory228-observer-relative.json")["digest"],
                    "Hodge_Karoubi": load("theory228-hodge-karoubi.json")["digest"]},
        "candidate_adjudications": decisions,
        "negative_identification_adjudications": negative,
        "masked_recovery_adjudications": masks,
        "summary": {"search_candidates": len(decisions), "admitted_scoped_addresses": len(admitted),
                    "conditional_or_blocked": len(conditional), "rejected_identifications": len(negative)},
        "mathematical_promotions": {
            "framework_theorem": "ObserverRelativeQuotientCertificate: exactness/losslessness is indexed by an observer family and an escape counterobserver can separate the same quotient",
            "new_conditional_bridge": "AbsoluteHodgeKaroubiFoldPacket",
            "new_exact_separators": ["PerfectoidSenCounterobserver", "CyclicCutTransportObstruction"],
            "source_scoped_families": ["ValuativeSufficientStatistic", "CompanionDualityPacket",
                                       "StableGeometricTracePacket", "PrimitiveHodgeMFLattice",
                                       "FilteredConvolutionComparison", "HIIFormalDegreePacket"],
        },
        "promotion_firewall": {
            "search_can_promote": False, "literature_can_promote": False,
            "manual_adjudication_can_change_authority": True,
            "standing_benchmark_discharge_requires_native_test": True,
        },
        "hard_discharges": [], "automatic_promotions": 0,
    })
    checks = {
        "all_sixteen_candidates_adjudicated": len(decisions) == search["retained_candidate_count"] == 16,
        "candidate_ids_unique": len({row["candidate_id"] for row in decisions}) == 16,
        "every_output_has_decision": {row["output"] for row in decisions} == set(DECISIONS),
        "five_false_identifications_rejected": len(negative) == 5 and all(row["decision"].startswith("reject-") for row in negative),
        "three_masks_classified": len(masks) == 3,
        "db_karoubi_not_promoted": next(row for row in decisions if row["output"] == "AbsoluteHodgeKaroubiFoldPacket")["decision"] == "retain-conditional",
        "hodge_cycle_remains_blocked": next(row for row in decisions if row["output"] == "HigherCodimensionCyclePacket")["decision"] == "retain-blocked",
        "all_benchmark_obligations_open": halo["open_hard_obligations"] == 15,
        "no_hard_discharges": not result["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-adjudication.json", result)
        write_json(ROOT / "theory228-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
