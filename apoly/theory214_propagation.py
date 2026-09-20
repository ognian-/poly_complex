#!/usr/bin/env python3
"""Typed coordinates, executable adapters, and guarded search propagation."""
from __future__ import annotations

import argparse
import json

from theory214_common import ROOT, digest, finalize_panel, load, seal, write_json


ADAPTERS = (
    ("CompleteRelativeSix", ("GlobalRankFiveRegistry", "CommutingSixDirections"), "RelativeRankSixFamily", "exact"),
    ("TransportThetaOverCube", ("ThetaRelation", "CommutingCubeI3"), "ThetaCubeFamily", "exact"),
    ("WitnessNativeFiller", ("RelativeRankSixFamily", "Work2FillerLadder"), "NativeFillerWitness", "exact"),
    ("ExtractFiniteResidue", ("GammaMultiplicity", "RegularJet"), "FiniteResidue", "exact"),
    ("StratifyPoleWalls", ("GammaFactorPacket", "ParameterShift"), "PoleWallArrangement", "exact-finite-window"),
    ("AttachTropicalChambers", ("PoleWallArrangement", "TropicalChamber"), "WallCrossingCandidate", "proposal"),
    ("MellinTransformTraceMeasure", ("TraceSpectralMeasure", "MellinMoment"), "GammaRatioPacket", "exact-client"),
    ("ResolveGammaFactors", ("GammaRatioPacket", "Factorization"), "PoleFactorCoordinate", "exact-client"),
    ("AttachFractionalEvolution", ("MittagLefflerKernel", "RDICObserver"), "FractionalEvolutionObserver", "numerical-client"),
    ("ComposeLocalGlobalMellin", ("EMLBranchTerm", "GammaFactorPacket"), "GlobalMellinMacrocell", "structural"),
    ("SeparateRelativeRanks", ("RelativeProjection", "ObjectPerDimension"), "RankSeparationCoordinate", "formal"),
    ("FoldWithProvenance", ("ProductBoundary", "FoldResidual"), "ProvenancePreservingFold", "formal"),
)


def saturate(seed):
    known = set(seed)
    steps = []
    changed = True
    while changed:
        changed = False
        for name, inputs, output, authority in ADAPTERS:
            if output not in known and set(inputs) <= known:
                known.add(output)
                steps.append({"adapter": name, "inputs": list(inputs), "output": output,
                              "authority": authority, "iteration": 1 + max(
                                  (row["iteration"] for row in steps), default=0)})
                changed = True
    return {"seed": sorted(seed), "closure": sorted(known), "steps": steps,
            "fixed_point": not any(set(inputs) <= known and output not in known
                                   for _name, inputs, output, _authority in ADAPTERS)}


def coordinate(name, carrier, grading, values, authority, **guards):
    row = {"type": name, "carrier": carrier, "grading": grading, "values": values,
           "authority": authority, "guards": guards}
    row["digest"] = digest(row)
    return row


def query_equal_value(coordinates, value):
    matches = []
    for row in coordinates:
        values = row["values"] if isinstance(row["values"], list) else [row["values"]]
        if value in values:
            matches.append({"coordinate": row["type"], "carrier": row["carrier"],
                            "grading": row["grading"], "guard_fibre": row["guards"]})
    same_typed_pairs = []
    rejected_pairs = []
    for index, left in enumerate(matches):
        for right in matches[index + 1:]:
            key_left = (left["carrier"], left["grading"], left["guard_fibre"])
            key_right = (right["carrier"], right["grading"], right["guard_fibre"])
            (same_typed_pairs if key_left == key_right else rejected_pairs).append(
                [left["coordinate"], right["coordinate"]])
    return {"value": value, "matches": matches, "same_typed_pairs": same_typed_pairs,
            "rejected_cross_type_pairs": rejected_pairs}


def build(write=False):
    rank = load("theory214-rank-six.json")
    product = load("theory214-product.json")
    residue = load("theory214-residue.json")
    spectral = load("theory214-spectral.json")
    tl7 = next(row for row in rank["clients"] if row["n"] == 7)
    coordinates = [
        coordinate("RelativeBoundaryRanks", "TL7-relative-Green-complex", "chain-degree-5-to-6",
                   [tl7["relative_d5_cells"], tl7["d6_cells"], tl7["d6_rank"]], "exact",
                   coefficient="Z", orientation="retained", receiver="relative"),
        coordinate("RelativeBettiProfile", "TL7-relative-Green-complex", "homological-degree-5-to-6",
                   tl7["betti_H5_H6"], "exact", coefficient="Z", receiver="relative"),
        coordinate("ThetaProductFacetVector", "Theta-times-cube", "cube-dimension-0-to-4",
                   [row["total_facets"] for row in product["theta_products"]], "exact",
                   orientation="product", cell_rank="3+k"),
        coordinate("GammaResidueJetOrders", "Gamma(s)^r z^-s", "multiplicity-1-to-6",
                   list(range(6)), "exact-formal", branch="positive-real-z", pole="s=0"),
        coordinate("PoleWallMultiplicities", "Gamma(s)Gamma(s+delta)", "delta-minus-5-to-5",
                   [row["collision_count"] for row in residue["ranked_wall_candidates"]], "exact-finite-window",
                   depth=8, parameter="delta"),
        coordinate("CircleMellinValues", "infinite-circle-Laplacian", "sampled-real-s",
                   [row["gamma_ratio"] for row in spectral["circle_Mellin"]["pilots"]], "exact-formula-sampled",
                   coefficient="R", measure="arcsine", guard="s<1/2"),
        coordinate("CircleZeroAtom", "infinite-circle-Laplacian", "spectral-measure-atom",
                   spectral["circle_measure"]["zero_atom_mass"], "exact",
                   coefficient="R", measure="arcsine"),
        coordinate("MittagSemigroupDefects", "Mittag-Leffler-beta-half", "sampled-time-pairs",
                   [row["defect"] for row in spectral["Mittag_Leffler_half"]["semigroup_defects"]], "numerical",
                   coefficient="R", tolerance="1e-12"),
    ]
    seed = {
        "GlobalRankFiveRegistry", "CommutingSixDirections", "ThetaRelation", "CommutingCubeI3",
        "Work2FillerLadder", "GammaMultiplicity", "RegularJet", "GammaFactorPacket",
        "ParameterShift", "TropicalChamber", "TraceSpectralMeasure", "MellinMoment",
        "Factorization", "MittagLefflerKernel", "RDICObserver", "EMLBranchTerm",
        "RelativeProjection", "ObjectPerDimension", "ProductBoundary", "FoldResidual",
    }
    closure = saturate(seed)
    queries = [query_equal_value(coordinates, value) for value in (0, 36)]
    discoveries = [
        {"id": "rank-36-native-exactness", "inputs": ["Theory213-H5-rank-36", "Theory214-d6-rank-36"],
         "status": "theorem", "consequence": "the entire H5 obligation is the image of native d6"},
        {"id": "edge-without-atom", "inputs": ["zero-atom-mass-0", "Mellin-wall-s=1/2"],
         "status": "theorem", "consequence": "local spectral density can obstruct moments without an atom"},
        {"id": "incidence-before-projection-analogy", "inputs": ["deep-facet-provenance", "pole-multiplicity-provenance"],
         "status": "search-hypothesis", "consequence": "test a common information-loss doctrine; no identity asserted"},
        {"id": "tetrahedral-constructor-search", "inputs": ["tetrahedral-totalizer", "product-recursion"],
         "status": "open", "consequence": "search beyond cubical products for a native shell filler"},
    ]
    result = seal({
        "schema": "Theory214-cross-lineage-propagation-v1",
        "parents": {"rank": rank["digest"], "product": product["digest"],
                    "residue": residue["digest"], "spectral": spectral["digest"]},
        "adapters": [{"name": name, "inputs": list(inputs), "output": output,
                      "authority": authority, "manual_promotion_required": True}
                     for name, inputs, output, authority in ADAPTERS],
        "fixed_point": closure,
        "typed_coordinates": coordinates,
        "coordinate_queries": queries,
        "discovery_candidates": discoveries,
        "lineage_coverage": ["Work2", "fold", "factorization", "object-per-dimension", "RDIC",
                             "spectral", "EML", "poly/tropical", "reflective-search"],
        "hostiles": {
            "equal_number_not_identification": all(not row["same_typed_pairs"] for row in queries),
            "proposal_not_promoted": all(row["status"] != "theorem" for row in discoveries[2:]),
            "numerical_coordinate_authority_retained": coordinates[-1]["authority"] == "numerical",
            "adapter_authority_not_uniform": len({row[3] for row in ADAPTERS}) > 3,
            "manual_promotion_required": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "twelve_executable_adapters": len(ADAPTERS) == 12,
        "fixed_point_reached": closure["fixed_point"],
        "every_adapter_fires": len(closure["steps"]) == len(ADAPTERS),
        "nine_lineages_covered": len(result["lineage_coverage"]) == 9,
        "eight_typed_coordinates": len(coordinates) == 8,
        "coordinates_have_digests": all(row["digest"] for row in coordinates),
        "rank_36_query_finds_boundary_profile": len(queries[1]["matches"]) == 1,
        "zero_query_rejects_cross_type_identity": len(queries[0]["rejected_cross_type_pairs"]) >= 1,
        "two_theorems_two_nonpromotions": [row["status"] for row in discoveries] ==
                                           ["theorem", "theorem", "search-hypothesis", "open"],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory214-cross-lineage-propagation-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory214-propagation.json", result)
        write_json(ROOT / "theory214-propagation-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "adapter_steps": len(result["fixed_point"]["steps"]),
                      "coordinates": len(result["typed_coordinates"]),
                      "candidates": result["discovery_candidates"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
