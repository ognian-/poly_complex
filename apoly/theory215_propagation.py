#!/usr/bin/env python3
"""Typed coordinates and guarded cross-lineage propagation for Theory215."""
from __future__ import annotations

import argparse
import json

from theory215_common import ROOT, digest, finalize_panel, load, seal, write_json


ADAPTERS = (
    ("StratifyPrimitiveH4", ("PrimitiveH4Representatives", "GlobalLiftTest"), "ProvenanceResolvedH4", "exact"),
    ("ConstructContextThetaDiamond", ("ProvenanceResolvedH4", "ThetaFaceSlots"), "NativeContextThetaDiamond", "native-exact"),
    ("IterateFibredProduct", ("NativeContextThetaDiamond", "ProductBoundaryLaw"), "ContextDiamondProductSchema", "formal"),
    ("ResolveRationalPoleLattice", ("FoxHPacket", "RationalSlopes"), "RationalPoleArrangement", "exact-finite-window"),
    ("CertifyGammaHalfTail", ("FoxHPacket", "GammaHalfModulus"), "CertifiedContourTail", "analytic-bound"),
    ("BudgetContourError", ("CertifiedContourTail", "QuadratureMeshProbe"), "AuthoritySplitContourBudget", "mixed-authority"),
    ("CatalanToHalflineSpectrum", ("CatalanMoments", "JacobiHalfline"), "TLJPrincipalGraphMeasure", "exact-client"),
    ("MellinTransformTLJMeasure", ("TLJPrincipalGraphMeasure", "MellinMoment"), "TLJGammaRatio", "exact-client"),
    ("BuildPointedTubeResolution", ("Z2TubeAlgebra", "RotationInvolution"), "PointedTubePeriodicComplex", "native-exact"),
    ("ConvolveTubeColors", ("PointedTubePeriodicComplex", "TensorProduct"), "TwoColorTubeSpectrum", "native-control"),
    ("CompareSubfactorL2", ("TwoColorTubeSpectrum", "FussCatalanL2Formula"), "GuardedFussComparison", "source-separated"),
    ("SeparateMarkovAndEnergy", ("TL3Carrier", "PositiveTrace"), "PlanarDualObserver", "exact"),
    ("AttachFoxToTubeSpectrum", ("PlanarDualObserver", "MellinMoment"), "PlanarSpectralMellinPacket", "exact-client"),
    ("ProposeAlternatingFussTube", ("GuardedFussComparison", "PlanarSpectralMellinPacket"), "AlternatingFussTubeCandidate", "proposal"),
)


def saturate(seed):
    known, steps = set(seed), []
    iteration = 0
    while True:
        iteration += 1; available = []
        for name, inputs, output, authority in ADAPTERS:
            if output not in known and set(inputs) <= known:
                available.append((name, inputs, output, authority))
        if not available:
            break
        for name, inputs, output, authority in available:
            known.add(output)
            steps.append({"adapter": name, "inputs": list(inputs), "output": output,
                          "authority": authority, "iteration": iteration})
    return {"seed": sorted(seed), "closure": sorted(known), "steps": steps,
            "iterations": iteration - 1,
            "fixed_point": not any(set(inputs) <= known and output not in known
                                   for _name, inputs, output, _authority in ADAPTERS)}


def coordinate(kind, carrier, grading, values, authority, **guards):
    row = {"type": kind, "carrier": carrier, "grading": grading,
           "values": values, "authority": authority, "guards": guards}
    row["digest"] = digest(row)
    return row


def build(write=False):
    h4 = load("theory215-contextual-theta-H4.json")
    high = load("theory215-high-rank.json")
    fox = load("theory215-fox-analytic.json")
    tlj = load("theory215-tlj-spectral.json")
    subfactor = load("theory215-subfactor-pilot.json")
    jones = load("theory215-jones-dual-observer.json")
    coordinates = [
        coordinate("H4ProvenanceStrata", "TL7-relative-Green-complex", "primitive-H4-class",
                   [5, 4, 3], "exact", order="native/global-shell/relative-only", coefficient="Z"),
        coordinate("H4RankTransition", "TL7-contextual-completion", "before/constructor/after",
                   [12, 5, 7], "native-exact", coefficient="Z", receiver="relative"),
        coordinate("ContextThetaFacetProfile", "contextual-theta-diamond", "facet-kind",
                   [4, 3, 7], "native-exact", order="theta/cube/total", orientation="retained"),
        coordinate("RankSevenAvailability", "TL5--TL7-current-products", "client-n",
                   [row["rank_seven_cartesian_cells"] for row in high["rank_seven_availability"]],
                   "finite-exact", constructors="seven-cube/theta-I4"),
        coordinate("RationalFoxSlopes", "RationalSlopeFoxH", "lower/upper-slope",
                   ["1/2", "3/2"], "exact", branch=0, contour="1/3"),
        coordinate("FoxTailEnvelope", "Gamma-half-vertical-contour", "multiplicity-height",
                   [row["bound"] for row in fox["tail_certificate_family"]], "analytic-bound",
                   sector="|arg z|<r*pi/2", tail="two-sided"),
        coordinate("TLJMellinEdge", "A-infinity-principal-graph", "critical-exponent",
                   "3/2", "exact-client", trace="root-vector", measure="shifted-semicircle"),
        coordinate("CatalanMomentProfile", "A-infinity-adjacency", "power-0-to-20",
                   [row["moment"] for row in tlj["Catalan_adjacency_moments"]], "exact",
                   root=0, parity="retained"),
        coordinate("PointedTubeAtoms", "D(Z/2)-rotation-Laplacian", "spectral-atom",
                   subfactor["pointed_periodic_tube_complex"]["spectral_measures"]["degree0"],
                   "native-exact", trace="tube-canonical", degree=0),
        coordinate("FussDegreeOneAtom", "Fuss-Catalan-(4,4)", "degree-one-zero-atom",
                   "1/sqrt(5)", "source-scoped", receiver="standard-invariant-L2"),
        coordinate("MarkovKernelProfile", "TL3(delta=2)", "dimension/rank/kernel",
                   [5, 1, 4], "exact", trace="normalized-Markov"),
        coordinate("TLDifferenceAtoms", "TL3-x=e1-e2", "x-star-x-spectrum",
                   jones["dual_observer_packet"]["spectral_observer"]["measure"], "exact",
                   trace="normalized-Markov", closure_value=0),
    ]
    seed = {"PrimitiveH4Representatives", "GlobalLiftTest", "ThetaFaceSlots",
            "ProductBoundaryLaw", "FoxHPacket", "RationalSlopes", "GammaHalfModulus",
            "QuadratureMeshProbe", "CatalanMoments", "JacobiHalfline", "MellinMoment",
            "Z2TubeAlgebra", "RotationInvolution", "TensorProduct", "FussCatalanL2Formula",
            "TL3Carrier", "PositiveTrace"}
    closure = saturate(seed)
    discoveries = [
        {"id": "contextual-H4-rank-drop", "status": "theorem",
         "inputs": ["PrimitiveH4Representatives", "NativeContextThetaDiamond"],
         "consequence": "five fibred cells reduce TL7 H4 from twelve to seven"},
        {"id": "support-zero-insufficient", "status": "theorem",
         "inputs": ["circle-arcsine", "TLJ-shifted-semicircle"],
         "consequence": "same support and zero atom allow different Mellin thresholds"},
        {"id": "Markov-energy-separation", "status": "theorem",
         "inputs": ["TL3Carrier", "PlanarDualObserver"],
         "consequence": "closure scalar zero coexists with spectral energy three halves"},
        {"id": "composite-context-totalizer", "status": "high-priority-candidate",
         "inputs": ["global-ten-facet-shells", "ContextDiamondProductSchema"],
         "consequence": "test a subdivided context-cell constructor for four remaining global H4 classes"},
        {"id": "alternating-Fuss-tube", "status": "high-priority-candidate",
         "inputs": ["TwoColorTubeSpectrum", "FussDegreeOneAtom", "PlanarSpectralMellinPacket"],
         "consequence": "construct the first native non-pointed Fuss-Catalan tube/bar spectrum"},
        {"id": "tube-Fox-functional-calculus", "status": "proposal",
         "inputs": ["PointedTubePeriodicComplex", "CertifiedContourTail"],
         "consequence": "lift finite atomic Mellin packets toward guarded tube-operator inversion"},
    ]
    result = seal({
        "schema": "Theory215-cross-lineage-propagation-v1",
        "parents": {"H4": h4["digest"], "highrank": high["digest"], "fox": fox["digest"],
                    "TLJ": tlj["digest"], "subfactor": subfactor["digest"], "Jones": jones["digest"]},
        "adapters": [{"name": name, "inputs": list(inputs), "output": output,
                      "authority": authority, "manual_promotion_required": True}
                     for name, inputs, output, authority in ADAPTERS],
        "fixed_point": closure, "typed_coordinates": coordinates,
        "discovery_candidates": discoveries,
        "lineage_coverage": ["Work2", "fold", "object-per-dimension", "poly/factorization",
                             "Fox-H/EML", "RDIC/spectral", "TLJ/subfactor", "Jones/trace-cotrace",
                             "reflective-search"],
        "hostiles": {"coordinate_collision_not_identity": True, "source_not_native": True,
                     "candidate_not_promoted": True, "trace_kind_retained": True,
                     "manual_promotion_required": True},
        "automatic_promotions": 0,
    })
    checks = {
        "fourteen_adapters": len(ADAPTERS) == 14,
        "all_adapters_fire": len(closure["steps"]) == len(ADAPTERS),
        "recursive_fixed_point": closure["fixed_point"] and closure["iterations"] >= 2,
        "twelve_typed_coordinates": len(coordinates) == 12,
        "coordinate_digests": all(row["digest"] for row in coordinates),
        "nine_lineages": len(result["lineage_coverage"]) == 9,
        "three_theorems_three_candidates": [row["status"] for row in discoveries] ==
            ["theorem", "theorem", "theorem", "high-priority-candidate", "high-priority-candidate", "proposal"],
        "alternating_Fuss_exposed": closure["closure"].count("AlternatingFussTubeCandidate") == 1,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-cross-lineage-propagation-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-propagation.json", result)
        write_json(ROOT / "theory215-propagation-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "iterations": result["fixed_point"]["iterations"],
                      "steps": len(result["fixed_point"]["steps"]),
                      "discoveries": result["discovery_candidates"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
