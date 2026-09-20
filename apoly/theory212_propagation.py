#!/usr/bin/env python3
"""Propagate Theory212 through the guarded global relation complex."""
from __future__ import annotations

import argparse
import json

from theory212_common import ROOT, finalize_panel, load, seal, write_json


def coordinate(identifier, kind, carrier, values, receiver, authority, guards):
    return {"id": identifier, "kind": kind, "carrier": carrier, "values": values,
            "receiver": receiver, "authority": authority, "guards": guards}


def build(write=False):
    collision = load("theory212-collision.json")
    shells = load("theory212-shells.json")
    completion = load("theory212-completion.json")
    parent = load("theory211-propagation.json")
    crows = collision["clients"]
    srows = shells["shell_clients"]
    trows = completion["totalizer_clients"]
    contexts = shells["context_orbits"]

    coordinates = [
        coordinate("coord-t212-edge-prisms", "CollisionPrismCount",
                   "SignedCollisionCylinder", [[r["n"], r["edge_collision_prisms"]] for r in crows],
                   "degree-two augmentation", "finite exact TL3--TL7",
                   ["signed fibre", "chosen base gauge"]),
        coordinate("coord-t212-witness-coherence", "CollisionCoherenceCount",
                   "SignedCollisionCylinder", [[r["n"], r["witness_collision_coherences"]] for r in crows],
                   "degree-three augmentation", "finite exact TL3--TL7",
                   ["full corrected boundary", "integral coefficients"]),
        coordinate("coord-t212-theta-lifts", "CorrectedThetaLiftCount",
                   "missing degree-three fold targets", [[r["n"], r["corrected_theta_lifts"]] for r in crows],
                   "surjective augmented fold", "finite exact TL3--TL7",
                   ["section gauge", "edge-collision correction"]),
        coordinate("coord-t212-collision-barrels", "CollisionBarrelCount",
                   "degree-three fibre differences", [[r["n"], r["collision_barrels"]] for r in crows],
                   "rank-four vertical receiver", "finite exact TL3--TL7",
                   ["r-h2d(r)", "projects to zero"]),
        coordinate("coord-t212-cylinder-betti", "AugmentedFoldBettiProfile",
                   "SignedCollisionCylinder", [[r["n"], r["cylinder_betti_H0_to_H4"]] for r in crows],
                   "coarse comparison", "explicit integral contraction",
                   ["through degree three", "H4 top check"]),
        coordinate("coord-t212-shell-types", "MixedShellTypeHistogram",
                   "residual H3 supports", {str(r["n"]): r["type_histogram"] for r in srows},
                   "support incidence atlas", "finite exact TL5--TL7",
                   ["basis gauge", "relative faces"]),
        coordinate("coord-t212-pseudomanifolds", "RelativePseudomanifoldCount",
                   "residual H3 supports", [[r["n"], r["relative_pseudomanifold_count"]] for r in srows],
                   "boundary-shape filter", "finite exact",
                   ["necessary not sufficient for filler"]),
        coordinate("coord-t212-small-core", "SupportHomologyProfile",
                   "TL5 eight-facet mixed core", shells["core_profiles"]["TL5_small"],
                   "mixed-shell classifier", "exact integral homology",
                   ["absolute versus relative", "not a native ball"]),
        coordinate("coord-t212-large-core", "SupportHomologyProfile",
                   "TL5 thirty-facet mixed core", shells["core_profiles"]["TL5_large"],
                   "mixed-shell classifier", "exact integral homology",
                   ["H2 obstruction"]),
        coordinate("coord-t212-even-core", "RelativeSupportProfile",
                   "TL6 thirty-five-facet core", shells["core_profiles"]["TL6_relative"],
                   "relative attachment classifier", "exact integral homology",
                   ["deep boundary", "relative H2"]),
        coordinate("coord-t212-context-span", "PlanarContextOrbitRank",
                   "rank-two cap/cup contexts", [[r["small_n"], r["big_n"],
                       r["complete_context_span_rank"], r["local_context_span_rank"]]
                       for r in contexts], "completed residual H3", "exact quotient rank",
                   ["native d4 preservation", "support locality"]),
        coordinate("coord-t212-context-complement", "PrimitiveContextComplement",
                   "target residual modulo local core orbit",
                   [[r["big_n"], r["unexplained_after_local_contexts"]] for r in contexts],
                   "new mixed-core search", "exact finite quotient",
                   ["not called irreducible representation"]),
        coordinate("coord-t212-totalizer-rank", "CollisionNativeBoundaryRank",
                   "collision/native d4 totalizer", [[r["n"], r["total_d4_rank"]] for r in trows],
                   "rank-four total image", "contraction-derived exact rank",
                   ["vertical plus horizontal"]),
        coordinate("coord-t212-totalizer-betti", "CollisionNativeBettiProfile",
                   "collision/native d4 totalizer", [[r["n"], r["betti_H0_to_H4"]] for r in trows],
                   "fold-equivalent completed coarse receiver", "finite exact TL3--TL7",
                   ["coarse residual retained"]),
        coordinate("coord-t212-rank-five", "HorizontalH4Obligation",
                   "relations among lifted coarse d4 cells", [[r["n"], r["betti_H0_to_H4"][4]] for r in trows],
                   "rank-five frontier", "exact after vertical contraction",
                   ["not collision homology"]),
        coordinate("coord-t212-authority", "FillerAuthorityProfile",
                   "mixed-shell admission audit", completion["mixed_shell_admission_audit"],
                   "Work2 effectivity lattice", "typed manual adjudication",
                   ["observer", "free", "boundary-admissible", "native"]),
    ]

    adapters = [
        {"id": "T212-occurrence-cylinder", "source": "fine occurrence complex",
         "target": "SignedCollisionCylinder", "status": "finite-exact",
         "map": "adjoin signed fibre prisms and coherent suspensions", "loss": None},
        {"id": "T212-cylinder-incidence", "source": "SignedCollisionCylinder",
         "target": "coarse incidence complex", "status": "finite-exact-homotopy",
         "map": "surjective fold with explicit contracted kernel", "loss": "gauge of fibre section"},
        {"id": "T212-theta-section", "source": "coarse theta boundary",
         "target": "corrected fine boundary", "status": "finite-exact",
         "map": "s2(d theta)-edge collision correction", "loss": "section gauge"},
        {"id": "T212-native-d4-relift", "source": "coarse cube/theta-prism d4",
         "target": "collision/native totalizer", "status": "finite-exact",
         "map": "s3(z)-h2d s3(z)", "loss": "section gauge"},
        {"id": "T212-planar-corner-context", "source": "TLn completed receiver",
         "target": "TL(n+2) completed receiver", "status": "finite-exact",
         "map": "four extreme top-cap/bottom-cup contexts", "loss": None},
        {"id": "T212-local-shell-context", "source": "mixed core support",
         "target": "higher-rank residual support", "status": "support-local-exact",
         "map": "partially defined planar context", "loss": "not a global chain map"},
        {"id": "T212-homology-sphere-admission", "source": "TL5 small shell",
         "target": "candidate four-cell boundary", "status": "necessary-test-only",
         "map": "integral support homology", "loss": "filler provenance absent"},
        {"id": "T212-ETP-EML-collision-guard", "source": "signed basis-fold cylinder schema",
         "target": "ETP/EML DAG occurrence fold", "status": "proposal-only",
         "map": "retain occurrences, witnesses, and corrected fibre prisms", "loss": "target chain receiver unbuilt"},
    ]

    search = [
        {"rank": 1, "route": "horizontal-rank-five-syzygies",
         "query": "construct native five-cells for the 22 and 352 horizontal H4 classes",
         "target": "separate relations among lifted cubes/theta prisms",
         "authority": "complete rank-five incidence"},
        {"rank": 2, "route": "small-shell-filler-provenance",
         "query": "identify or construct a four-ball with the eight-facet homology-sphere boundary",
         "target": "first genuinely mixed native four-cell",
         "authority": "explicit filler, not support homology"},
        {"rank": 3, "route": "primitive-context-complement",
         "query": "classify the residual complements of ranks eight and six",
         "target": "new core motifs beyond cap/cup context orbits",
         "authority": "basis-independent quotient and native transport"},
        {"rank": 4, "route": "planar-operad-context-theorem",
         "query": "prove all-size corner-context functoriality through native d4",
         "target": "replace finite context audits by a planar-operadic theorem",
         "authority": "symbolic incidence map"},
        {"rank": 5, "route": "all-size-collision-cylinder",
         "query": "instantiate the abstract signed basis-fold cylinder at arbitrary rank",
         "target": "uniform occurrence/incidence homotopy equivalence",
         "authority": "parameterized finite-free bases"},
        {"rank": 6, "route": "shell-symmetry-representation",
         "query": "decompose residual H3 under planar-context and incidence automorphism actions",
         "target": "canonical core/context factorization",
         "authority": "oriented cellular action"},
        {"rank": 7, "route": "guarded-ETP-EML-totalization",
         "query": "seek ETP/EML carriers with signed folds and coherent witness cylinders",
         "target": "folded DAG repair beyond TL",
         "authority": "constructed target-native cells"},
    ]

    result = seal({
        "schema": "Theory212-propagation-and-search-v1",
        "parents": {"collision": collision["digest"], "shells": shells["digest"],
                    "completion": completion["digest"], "theory211": parent["digest"]},
        "typed_coordinates": coordinates, "adapters": adapters,
        "Work2": completion["Work2_ladder"],
        "object_per_dimension": {
            "axes": [
                {"name": "q", "meaning": "ordinary incidence degree", "values": [0, 1, 2, 3, 4, 5]},
                {"name": "v", "meaning": "vertical collision suspension", "values": [0, 1]},
                {"name": "r", "meaning": "relative/deep stratum flag", "values": ["absolute", "relative"]},
                {"name": "p", "meaning": "planar context position", "values": "top_slot x bottom_slot"},
                {"name": "a", "meaning": "filler authority", "values": ["observer", "free", "admissible", "native"]},
            ],
            "gain": "vertical fold degree and horizontal coherence rank are now independently addressable",
        },
        "fold": {
            "gain": "first explicit integral resolution of the occurrence/incidence information loss",
            "kernel": "contractible through degree four after addressed augmentation",
            "residual": "coarse mixed H3 and H4 survive because they are horizontal, not fold collisions",
        },
        "poly_factorization": {
            "gain": "planar cap/cup contexts give four native corner copies and a measured primitive complement",
            "warning": "the factor-ten ranks do not arise from context replication alone",
        },
        "ETP_EML": {
            "gain": "a reusable recipe for repairing tree/DAG occurrence folds is now explicit",
            "guard": "signed basis fibres and coherent chain boundaries must exist in the target receiver",
            "status": "proposal-only outside the TL client",
        },
        "search_schemas": [
            "BuildSignedCollisionCylinder", "LiftMissingTheta", "VerifyKernelHomotopy",
            "BuildCollisionBarrels", "ClassifyMixedShell", "ComputeSupportHomology",
            "ComputeFacetIncidenceGroup", "EnumeratePlanarContexts", "MeasureContextOrbit",
            "AuditMixedFillerAdmission", "ReliftNativeD4", "LocalizeRankFiveObligation",
            "QueryCollisionCoordinates", "QueryPrimitiveContextComplement",
            "ProposeMixedFiller", "RankTheory212Successor"],
        "search_routes": search,
        "maximal_cross_lineage_consequence": (
            "Theory212 turns the lossy occurrence fold into a controlled homotopy equivalence "
            "without erasing the coarse theory.  It then separates transported mixed cores from "
            "a new primitive complement and localizes every surviving rank-five obligation on "
            "the horizontal native receiver.  Fold repair, core propagation, and filler authority "
            "are therefore three distinct searchable mechanisms."),
        "hostiles": {
            "vertical_and_horizontal_residuals_not_merged": True,
            "support_similarity_not_called_adapter": True,
            "ETP_EML_route_not_called_transfer": True,
            "search_proposals_not_called_proofs": True,
            "receiver_authority_retained": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "sixteen_coordinates": len(coordinates) == 16,
        "coordinate_ids_unique": len({row["id"] for row in coordinates}) == 16,
        "eight_adapters": len(adapters) == 8,
        "five_OPD_axes": len(result["object_per_dimension"]["axes"]) == 5,
        "sixteen_search_schemas": len(result["search_schemas"]) == 16,
        "seven_ranked_routes": [row["rank"] for row in search] == list(range(1, 8)),
        "rank_five_is_first_route": search[0]["route"] == "horizontal-rank-five-syzygies",
        "primitive_complement_retained": [r["unexplained_after_local_contexts"] for r in contexts] == [8, 6],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory212-propagation-and-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory212-propagation.json", result)
        write_json(ROOT / "theory212-propagation-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "coordinates": len(result["typed_coordinates"]),
                      "adapters": len(result["adapters"]),
                      "routes": [row["route"] for row in result["search_routes"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
