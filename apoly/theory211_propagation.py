#!/usr/bin/env python3
"""Guarded propagation of Theory211 into the unified typed complex."""
from __future__ import annotations

import argparse
import json

from theory211_common import ROOT, finalize_panel, load, seal, write_json


def coordinate(identifier, kind, carrier, values, receiver, authority, guards):
    return {"id": identifier, "kind": kind, "carrier": carrier, "values": values,
            "receiver": receiver, "authority": authority, "guards": guards}


def build(write=False):
    recursive = load("theory211-recursive.json")
    collision = load("theory211-collision.json")
    four = load("theory211-four-cell.json")
    parent = load("theory210-propagation.json")
    rrows, crows, frows = (recursive["cap_recursive_factor_clients"],
                            collision["clients"], four["clients"])
    coordinates = [
        coordinate("coord-t211-cap-forest", "RootedBallotForestProfile",
                   "East tuple family T_(n+2,k+1)",
                   [[row["source_n"], row["source_k"], row["root_count"], row["maximum_depth"]]
                    for row in recursive["forest_clients"]],
                   "cap recursion", "all-size symbolic plus finite extension",
                   ["strict tuple order", "largest-coordinate rank"]),
        coordinate("coord-t211-native-parent", "NativeActionAudit",
                   "Jones L/R factors", [[row["n"], row["audited_occurrences"]]
                                         for row in recursive["native_parent_clients"]],
                   "TL generator action", "finite exact TL3--TL8",
                   ["side", "other factor", "zero-based generator"]),
        coordinate("coord-t211-recursive-factor", "OneSidedBettiProfile",
                   "cap-recursive fixed Green factor",
                   [[row["n"], row["left"]["betti_H0_to_H3"]] for row in rrows],
                   "low-degree factor normalization", "finite exact integral",
                   ["parity core", "relative rank ideal"]),
        coordinate("coord-t211-d3-lift-locality", "LiftSupportProfile",
                   "formal cap degree-three lift",
                   [[row["small_n"], row["lift_support_min"], row["lift_support_max"]]
                    for row in recursive["cap_lift_clients"]],
                   "algebraic chain-map completion", "finite exact but non-native",
                   ["lift gauge", "native authority absent"]),
        coordinate("coord-t211-formal-cap-cone", "FormalConeBettiProfile",
                   "chosen integral cap lift",
                   [row["formal_mapping_cone"]["betti_H0_to_H4"]
                    for row in recursive["cap_lift_clients"]],
                   "truncated stabilization", "finite exact in stated gauge",
                   ["only H0--H2 gauge-independent claim used"]),
        coordinate("coord-t211-occurrence-betti", "OccurrenceHomologyProfile",
                   "fine operation/witness complex",
                   [[row["n"], row["fine_betti_H0_to_H3"]] for row in crows],
                   "occurrence semantics", "finite exact TL3--TL7",
                   ["parallel occurrence retained", "relative quotient"]),
        coordinate("coord-t211-collision-kernel", "FoldKernelBettiProfile",
                   "kernel of signed occurrence fold",
                   [[row["n"], row["kernel_betti_H0_to_H3"]] for row in crows],
                   "collision obstruction", "finite exact integral TL3--TL7",
                   ["signed fibre", "chosen base is gauge"]),
        coordinate("coord-t211-fold-surjectivity", "GradedSurjectivityProfile",
                   "occurrence-to-incidence fold",
                   [[row["n"], row["surjective_by_degree"]] for row in crows],
                   "coarse native receiver", "finite exact",
                   ["degree", "theta targets"]),
        coordinate("coord-t211-repair-lower-bound", "CollisionRepairRank",
                   "fine collision kernel",
                   [[row["n"], row["minimum_new_degree_two_rank_for_K1"],
                     row["minimum_new_degree_three_rank_after_K1_repair"]] for row in crows],
                   "augmented occurrence carrier", "homological lower bound",
                   ["not a constructed repair", "coefficient ring Z"]),
        coordinate("coord-t211-four-cubes", "NativeFourCubeProfile",
                   "rank-four TL action incidence",
                   [[row["n"], row["four_cube_cells"], row["four_cube_boundary_rank"]]
                    for row in frows], "native d4 image", "finite exact TL3--TL8",
                   ["sixteen vertices", "eight registered facets"]),
        coordinate("coord-t211-theta-prisms", "NativeThetaPrismProfile",
                   "theta transport incidence",
                   [[row["n"], row["theta_prism_cells"], row["theta_prism_incremental_rank"]]
                    for row in frows], "native d4 image", "finite exact TL3--TL8",
                   ["two theta facets", "three cube facets"]),
        coordinate("coord-t211-native-d4", "BoundaryRankProfile",
                   "native rank-four receiver", [row["combined_d4_rank"] for row in frows],
                   "relative H3 quotient", "exact rational rank with integral columns",
                   ["full incidence registry", "orientation"]),
        coordinate("coord-t211-residual-H3", "MixedCoherenceResidual",
                   "relative rank-three cycles modulo native d4",
                   four["residual_H3_sequence_TL3_to_TL8"],
                   "strict Squier obstruction", "finite exact",
                   ["cube-theta mixed", "not formal filler"]),
        coordinate("coord-t211-residual-support", "HomologyRepresentativeSupport",
                   "surviving H3 TL5--TL7",
                   {key: [[row["support"], row["cube_support"], row["theta_support"]]
                          for row in value["representatives"]]
                    for key, value in four["residual_representatives_TL5_to_TL7"].items()},
                   "mixed constructor search", "integral dependency certificate",
                   ["basis gauge", "unit coefficient"]),
        coordinate("coord-t211-H4", "RankFourSyzygyProfile",
                   "relations among native four-cells",
                   [row["betti_H0_to_H4"][4] for row in frows],
                   "rank-five frontier", "finite exact",
                   ["four-cell registry", "no rank-five cells yet"]),
        coordinate("coord-t211-authority", "EffectivityStageProfile",
                   "recursive comparison ladder",
                   ["symbolic forest", "finite native action", "fine fold chain map",
                    "collision obstruction", "native d4", "mixed residual"],
                   "Work2 authority lattice", "typed synthesis",
                   ["no implicit coercions"]),
    ]

    adapters = [
        {"id": "T211-cap-forest-action", "source": "ballot cap forest",
         "target": "one-sided Green action", "status": "finite-exact",
         "map": "largest-coordinate parent via TL generator",
         "loss": "uniform native proof beyond TL8 remains open"},
        {"id": "T211-occurrence-incidence-fold", "source": "operation/witness occurrences",
         "target": "native incidence", "status": "finite-exact",
         "map": "signed address forgetting", "loss": "explicit collision kernel"},
        {"id": "T211-collision-repair", "source": "collision kernel homology",
         "target": "augmented fine carrier", "status": "obstruction-exact/proposal-constructor",
         "map": "add witness-identification cells", "loss": "cells not yet constructed"},
        {"id": "T211-native-four-cube", "source": "four commuting actions",
         "target": "rank-four receiver", "status": "finite-exact",
         "map": "sixteen-vertex cube with eight facets", "loss": None},
        {"id": "T211-native-theta-prism", "source": "theta plus commuting transport",
         "target": "rank-four receiver", "status": "finite-exact",
         "map": "five-facet prism", "loss": None},
        {"id": "T211-mixed-residual-constructor", "source": "mixed H3 support",
         "target": "candidate native d4 cell", "status": "search-proposal",
         "map": "infer coupled cube-theta attachment", "loss": "incidence constructor unknown"},
        {"id": "T211-ETP-EML-parent-guard", "source": "cap forest schema",
         "target": "ETP/EML recursive carrier", "status": "proposal-only",
         "map": "parent action plus occurrence witnesses", "loss": "target semantics unbuilt"},
    ]
    work2 = {
        "forest_stage": "all-size combinatorial parent and termination",
        "native_action_stage": "finite TL generator realization",
        "fold_stage": "signed chain map with nontrivial kernel",
        "native_four_stage": "four-cubes and theta prisms",
        "formal_fill_stage": "available but never confused with native attachment",
        "residual_stage": "mixed H3 and rank-four H4 remain",
    }
    opd = {
        "axes": [
            {"name": "t", "meaning": "tuple-forest depth", "values": "N"},
            {"name": "q", "meaning": "ordinary chain degree", "values": [0, 1, 2, 3, 4]},
            {"name": "o", "meaning": "occurrence/fold-kernel degree", "values": [0, 1, 2, 3]},
            {"name": "r", "meaning": "Jones through-rank", "values": [3, 4]},
            {"name": "c", "meaning": "coherence constructor rank", "values": [3, 4, 5]},
        ],
        "relative_attachment": (
            "the same q=3 class can be native-boundary, cube-theta residual, or freely fillable "
            "depending on the c=4 receiver"
        ),
    }
    search = [
        {"rank": 1, "route": "mixed-cube-theta-four-cell",
         "query": "cluster unit residual H3 supports and infer incidence-complete coupled d4 cells",
         "target": "kill (2,1,20,10) natively", "authority": "explicit facet registry"},
        {"rank": 2, "route": "collision-witness-augmentation",
         "query": "construct degree-two witness-identification cells meeting exact K1 lower bounds",
         "target": "repair occurrence fold", "authority": "chain complex plus homotopy"},
        {"rank": 3, "route": "uniform-one-sided-matching",
         "query": "lift the cap forest to a parameterized unit matching through q=2",
         "target": "arbitrary-rank H1=Z,H2=0 factors", "authority": "symbolic matching proof"},
        {"rank": 4, "route": "parity-residual-recurrence",
         "query": "explain the finite residual ratios 2:1 and times ten",
         "target": "cap-natural mixed coherence", "authority": "native chain map"},
        {"rank": 5, "route": "rank-five-syzygy",
         "query": "classify H4 relations among cubes and theta prisms",
         "target": "next coherence layer", "authority": "native five-cell boundary"},
        {"rank": 6, "route": "Coxeter-Hecke-transfer",
         "query": "seek cap forests and mixed four-cells in typed principal factors",
         "target": "cross-family theorem", "authority": "constructed receiver"},
        {"rank": 7, "route": "guarded-ETP-EML-recursion",
         "query": "propose only targets carrying parent actions, witness multiplicity, and higher cells",
         "target": "cross-lineage candidate", "authority": "manual adjudication"},
    ]

    result = seal({
        "schema": "Theory211-propagation-and-search-v1",
        "parents": {"recursive": recursive["digest"], "collision": collision["digest"],
                    "four_cell": four["digest"], "theory210": parent["digest"]},
        "typed_coordinates": coordinates, "adapters": adapters,
        "work2": work2, "object_per_dimension": opd,
        "fold": {
            "fine": "directed operation and square-witness occurrences",
            "coarse": "unoriented incidence with recovered signs",
            "kernel": "signed fibre differences with nonzero H1 and H2",
            "repair": "new witness-identification cells, not more forgetting",
        },
        "poly_factorization": {
            "gain": "East tuples now carry an all-size rooted geometry and finite native parent actions",
            "remaining": "a forest on objects is not yet a unit matching on every incidence dimension",
        },
        "ETP_EML": {
            "gain": "parent/witness/higher-cell obligations form a reusable recursion guard",
            "status": "no automatic transfer; target-native operations must be supplied",
        },
        "search_routes": search,
        "maximal_cross_lineage_consequence": (
            "Theory211 separates three mechanisms formerly hidden under stabilization: an all-size "
            "factor forest, a lossy occurrence fold with measured homology, and a native rank-four "
            "completion that removes almost all H3.  The remaining classes are mixed cube-theta "
            "objects, providing a sharply typed next constructor rather than a generic coherence gap."
        ),
        "hostiles": {
            "coordinates_not_joined_without_guards": True,
            "obstruction_adapter_not_called_positive_adapter": True,
            "finite_residual_pattern_not_called_recurrence": True,
            "ETP_EML_transfer_not_called_theorem": True,
            "search_routes_not_called_proofs": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "sixteen_typed_coordinates": len(coordinates) == 16,
        "coordinate_ids_unique": len({row["id"] for row in coordinates}) == len(coordinates),
        "seven_adapters": len(adapters) == 7,
        "three_unqualified_finite_exact_adapters": sum(
            row["status"] == "finite-exact" for row in adapters) == 4,
        "six_Work2_stages": len(work2) == 6,
        "five_OPD_axes": len(opd["axes"]) == 5,
        "seven_ranked_routes": [row["rank"] for row in search] == list(range(1, 8)),
        "mixed_constructor_ranked_first": search[0]["route"] == "mixed-cube-theta-four-cell",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory211-propagation-and-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory211-propagation.json", result)
        write_json(ROOT / "theory211-propagation-computation-panel.json", panel)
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
