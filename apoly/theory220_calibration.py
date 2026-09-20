#!/usr/bin/env python3
"""Masked-link recall and hostile precision controls for structural search."""
from __future__ import annotations

import argparse
import json

from theory154_atlas import fast_materialize
from theory220_common import ROOT, finalize_panel, load, seal, write_json
from theory220_interfaces import PARENT_ATLAS, index_atlas


RULES = {
    "PairingPlanarToAnnular": (("PlanarTangleAction", "TraceCompatibility"), "AnnularTubeControl"),
    "StandardInvariantToTube": (("StandardInvariant", "TubeTrace"), "TubeCompletion"),
    "PrincipalGraphTrace": (("PrincipalGraph", "TraceSpectralMeasure"), "StandardInvariant"),
    "CycleClass": (("AlgebraicCycle", "SmoothProjectiveTarget"), "SelectedHodgeClass"),
    "KeelPicardResponse": (("CycleRelation", "SelectedChowCycle"), "ResponseJet"),
    "SameObjectKahler": (("KahlerResponse", "SameObjectComparison"), "KahlerResidual"),
    "BassSerreTraceRank": (("ActionGroupoid", "VonNeumannDimension"), "L2BettiProfile"),
    "BuildingHornDefect": (("BuildingHorn", "CartanDefect"), "FormalFiller"),
    "TraceDeterminant": (("TraceSpectralMeasure", "DeterminantClassCertificate"), "DeterminantMoment"),
    "RegistryFill": (("RegistryStabilityTower", "SeparatorLifetime"), "NativeFillerCertificate"),
    "MarkovSpectralObserver": (("PositiveNormalTrace", "PlanarTangleAction"), "TraceSpectralMeasure"),
    "BenchmarkConditioning": (("BenchmarkHalo", "ResultCondition"), "RecursiveConstructionRoute"),
}


POSITIVES = (
    ("PairingPlanarToAnnular", ("t219-client-planar", "t219-client-planar"), "theory219-planar.json"),
    ("StandardInvariantToTube", ("t200-planar-standard-invariant", "t215-client-subfactor"), "theory215-subfactor-pilot.json"),
    ("PrincipalGraphTrace", ("t215-client-tlj", "t215-client-tlj"), "theory215-tlj-spectral.json"),
    ("CycleClass", ("t192-divisor-cycle", "t192-Mbar08-chamber"), "theory192-scoped-hodge-cycle-client.json"),
    ("KeelPicardResponse", ("t192-Keel-kernel", "t192-boundary-divisor"), "theory192-scoped-hodge-cycle-client.json"),
    ("SameObjectKahler", ("t192-Kahler-same-object", "t192-Kahler-same-object"), "theory192-same-object-adapter.json"),
    ("BassSerreTraceRank", ("t199-bass-serre-l2", "t199-group-von-neumann-rank"), "theory199-psl2z-bass-serre-l2.json"),
    ("BuildingHornDefect", ("t199-a2-overlap-horn", "t199-cartan-defect"), "theory199-superrigidity-filler-separation.json"),
    ("TraceDeterminant", ("t219-client-nonatomic", "t200-determinant-class"), "theory219-nonatomic.json"),
    ("RegistryFill", ("t219-client-stability", "t219-client-stability"), "theory219-stability.json"),
    ("MarkovSpectralObserver", ("t215-coordinate-markovkernelprofile", "t200-temperley-lieb"), "theory215-jones-dual-observer.json"),
    ("BenchmarkConditioning", ("t187-blind-halo", "t187-conditioned-halo"), "theory187-closure-benchmark-halo-validation.json"),
)


HOSTILES = (
    ("CycleClass", ("t215-coordinate-fussdegreeoneatom", "t192-Mbar08-chamber"), "scalar atom is not an algebraic cycle"),
    ("CycleClass", ("t192-divisor-cycle", "t199-p-adic-building"), "a building is not a smooth projective target"),
    ("TraceDeterminant", ("t218-coordinate-spectralpacketa", "t199-developability"), "developability is not determinant class"),
    ("TraceDeterminant", ("t219-client-planar", "t200-determinant-class"), "loop trace is not a trace spectral measure"),
    ("StandardInvariantToTube", ("t219-client-planar", "t219-client-tube"), "pairing action and finite tube do not supply a standard invariant"),
    ("PrincipalGraphTrace", ("t200-principal-graph-shadow", "t219-client-planar"), "planar loop data is not a principal-graph spectral measure"),
    ("BassSerreTraceRank", ("t219-client-tube", "t199-group-von-neumann-rank"), "finite annular groupoid is not the Bass-Serre action groupoid"),
    ("BuildingHornDefect", ("t192-H11-sector", "t199-cartan-defect"), "Hodge sector is not a building horn"),
    ("SameObjectKahler", ("t192-Picard-response", "t192-Kahler-same-object"), "a response jet is not a Kahler response object"),
    ("RegistryFill", ("t219-client-stability", "t215-coordinate-fussdegreeoneatom"), "an L2 atom is not a separator lifetime"),
    ("MarkovSpectralObserver", ("t215-coordinate-fussdegreeoneatom", "t200-temperley-lieb"), "an L2 dimension is not a positive normal trace"),
    ("BenchmarkConditioning", ("t187-blind-halo", "t219-client-pareto"), "a Pareto portfolio is not a result condition"),
)


def accepts(rule_name, identifiers, index):
    expected, output = RULES[rule_name]
    rows = [index[identifier] for identifier in identifiers]
    accepted = all(sort in row["ports"] for sort, row in zip(expected, rows))
    return {
        "rule": rule_name, "inputs": list(identifiers), "expected_sorts": list(expected),
        "actual_ports": [list(row["ports"]) for row in rows], "output_sort": output,
        "accepted": accepted,
    }


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed, _by_port, _overlay = index_atlas(atlas)
    index = {row["id"]: row for row in typed}
    positive_rows = []
    for rule, identifiers, evidence in POSITIVES:
        row = accepts(rule, identifiers, index)
        row.update({"masked_relation": f"{rule}:{'|'.join(identifiers)}",
                    "evidence": evidence, "expected": "recover",
                    "status": "masked-known-link"})
        positive_rows.append(row)
    hostile_rows = []
    for rule, identifiers, reason in HOSTILES:
        row = accepts(rule, identifiers, index)
        row.update({"reason": reason, "expected": "reject", "status": "hostile-control"})
        hostile_rows.append(row)
    tp = sum(row["accepted"] for row in positive_rows)
    fn = len(positive_rows) - tp
    fp = sum(row["accepted"] for row in hostile_rows)
    tn = len(hostile_rows) - fp
    result = seal({
        "schema": "Theory220-structural-search-calibration-v1",
        "parent": load("theory220-interfaces.json")["digest"],
        "method": "mask known atlas links, retain endpoint contracts and grammar; test exact sort recovery",
        "masked_known_links": positive_rows,
        "hostile_controls": hostile_rows,
        "confusion_matrix": {"true_positive": tp, "false_negative": fn,
                             "false_positive": fp, "true_negative": tn},
        "calibration_recall": f"{tp}/{len(positive_rows)}",
        "calibration_precision": f"{tp}/{tp + fp}",
        "scope_guard": (
            "This is a balanced local benchmark-halo calibration, not a global precision or recall estimate."),
        "authority": "structural proposal recovery checked against named pre-existing evidence",
        "automatic_promotions": 0,
    })
    checks = {
        "twelve_masked_links": len(positive_rows) == 12,
        "all_masked_links_recovered": tp == 12 and fn == 0,
        "twelve_hostiles": len(hostile_rows) == 12,
        "all_hostiles_rejected": fp == 0 and tn == 12,
        "every_positive_has_evidence": all((ROOT / row["evidence"]).exists()
                                            for row in positive_rows),
        "local_scope_not_globalized": "not a global" in result["scope_guard"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-structural-search-calibration-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-calibration.json", result)
        write_json(ROOT / "theory220-calibration-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "matrix": result["confusion_matrix"],
                      "recall": result["calibration_recall"],
                      "precision": result["calibration_precision"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
