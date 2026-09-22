#!/usr/bin/env python3
"""Freeze the Theory 237 prospective deck before constructing its outcomes."""
from __future__ import annotations

import argparse
import json

from theory237_common import ROOT, file_digest, finalize_panel, load, seal, write_json


CLIENTS = (
    ("T237-P01", "AppendResolventCertificate", ("ResidueAutomaton", "ComplexProbe"), "spectral", "exact-small"),
    ("T237-P02", "StableImagePowerPacket", ("FiniteCommutativeMonoid", "PowerExponent"), "arithmetic", "finite-exact"),
    ("T237-P03", "DerivedKPiCorrectionSquare", ("DVRUniformizer", "ResidueModule"), "condensed", "algebraic-exact"),
    ("T237-P04", "CongruenceResidualChainMap", ("U_Z27_Action", "ReductionMod9"), "discrete-lie", "finite-exact"),
    ("T237-P05", "FlatEMLResponseLocalSystem", ("HigherDeckResponse", "BaseCycle"), "eml", "finite-exact"),
    ("T237-P06", "SpectralMultiplicityTransport", ("IntegralCirculantSpectrum", "FiniteCoverMap"), "spectral", "finite-exact"),
    ("T237-P07", "NativeStrictificationCertificate", ("StrictCDGAQuotient", "FlexibleReplacement"), "work2", "conditional"),
    ("T237-P08", "CycleClassMap", ("SplitOcticCyclePacket", "SelectedHodgeClass"), "hodge", "benchmark-open"),
    ("T237-P09", "FilteredPeriodComparison", ("BlowupRegulatorPacket", "MixedHodgeCDGA"), "hodge", "benchmark-open"),
    ("T237-P10", "OffDiagonalResponse", ("OperationalHigherDiagram", "ResponseJet"), "kahler", "benchmark-open"),
    ("T237-P11", "GeometricMorphism", ("SphericalFunctorMatrix", "NativeReceiver"), "kahler", "benchmark-open"),
    ("T237-P12", "FiniteFreeCondensedComparison", ("KPiTorPacket", "SolidFiniteFreeTheorem"), "condensed", "conditional"),
    ("T237-P13", "ParahoricCongruenceReceiver", ("CongruenceResidualChainMap", "AffineFlagSheafFunctor"), "discrete-lie", "conditional"),
    ("T237-P14", "PseudospectralFoldResidual", ("AppendResolventCertificate", "AutomatonFold"), "fold", "exact-small"),
    ("T237-P15", "MonoidProductDynamics", ("StableImagePowerPacket", "ProductMonoid"), "arithmetic", "finite-exact"),
    ("T237-P16", "PolicyNativeVeto", ("HierarchicalRouteProposal", "NativeRealizationGuard"), "reflective-search", "computational"),
)


def build(write=False):
    trajectory = load("theory237-trajectories.json")
    rows = [{"client_id": cid, "target_type": target, "input_types": list(inputs),
             "lineage": lineage, "expected_authority_ceiling": authority,
             "outcome": None, "manual_decision": None}
            for cid, target, inputs, lineage, authority in CLIENTS]
    result = seal({
        "schema": "Theory237-frozen-prospective-deck-v1",
        "freeze_boundary": "before Theory237 mathematical construction, corpus intake, policy evaluation, or adjudication",
        "baseline_commit": "d1413fefb45b55740f020444436f1e01fec59d48",
        "trajectory_digest": trajectory["digest"],
        "trajectory_file_sha256": file_digest("theory237-trajectories.json"),
        "clients": rows,
        "outcome_fields_frozen_null": True,
        "longitudinal_rule": "outcomes may be appended only in a later artifact; this deck is immutable",
        "automatic_promotions": 0,
    })
    checks = {
        "sixteen_clients": len(rows) == 16,
        "unique_ids": len({r["client_id"] for r in rows}) == len(rows),
        "all_outcomes_null": all(r["outcome"] is None and r["manual_decision"] is None for r in rows),
        "multiple_lineages": len({r["lineage"] for r in rows}) >= 8,
        "baseline_pinned": len(result["baseline_commit"]) == 40,
        "trajectory_pinned": len(result["trajectory_digest"]) == 64,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory237-deck-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory237-prospective-deck.json", result)
        write_json(ROOT / "theory237-prospective-deck-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "clients": len(result["clients"]), "digest": result["digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
