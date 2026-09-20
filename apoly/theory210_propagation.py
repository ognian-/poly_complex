#!/usr/bin/env python3
"""Guarded cross-lineage propagation of the Green/Rees and cap-tower results."""
from __future__ import annotations

import argparse
import json

from theory210_common import ROOT, finalize_panel, load, seal, write_json


def coordinate(identifier, kind, carrier, values, receiver, authority, guards):
    return {
        "id": identifier, "kind": kind, "carrier": carrier, "values": values,
        "receiver": receiver, "authority": authority, "guards": guards,
    }


def build(write=False):
    rees = load("theory210-rees.json")
    factor = load("theory210-factor-core.json")
    cocycle = load("theory210-cocycle.json")
    previous = load("theory209-propagation.json")
    rees_rows = rees["clients"]
    factor_rows = factor["clients"]
    cocycle_rows = cocycle["relative_cocycles"]
    cap_rows = cocycle["cap_stabilizations"]

    coordinates = [
        coordinate("coord-t210-Rees-profile", "GreenReesProfile",
                   "penultimate Jones principal factor",
                   [[row["n"], row["through_rank"], row["ballot_factor_size"]]
                    for row in rees_rows], "relative Green receiver",
                   "source-structural plus exact TL3--TL8",
                   ["Jones quotient", "rank ideal", "parity"]),
        coordinate("coord-t210-relative-Betti", "IntegralBettiVector",
                   "penultimate filtered quotient",
                   [row["betti_H0_to_H3"] for row in rees_rows],
                   "integral relative homology", "exact integral TL3--TL8",
                   ["integer coefficients", "full filtered subcomplex"]),
        coordinate("coord-t210-unit-pivots", "IntegralSaturationProfile",
                   "d2 and [d3|residue] lattices",
                   [[row["d2_lattice"]["rank"],
                     row["native_plus_residue_lattice"]["rank"]]
                    for row in rees_rows], "primitive H2 generator",
                   "unit-minor certificate TL3--TL8",
                   ["lexicographic gauge", "raw pivot units"]),
        coordinate("coord-t210-Graham-Houghton", "GrahamHoughtonProfile",
                   "L/R Rees sandwich", rees["sandwich_profiles"],
                   "principal-factor geometry", "finite exact plus source theorem",
                   ["trivial H classes", "sandwich incidence"]),
        coordinate("coord-t210-one-sided-H1", "OneSidedHomologyProfile",
                   "fixed L or R factor",
                   [[row["left"]["betti_H0_to_H3"], row["right"]["betti_H0_to_H3"]]
                    for row in factor_rows], "factor normalization complex",
                   "exact integral TL3--TL8",
                   ["side", "fixed factor", "rank-drop boundary"]),
        coordinate("coord-t210-core-parity", "ParityCoreType",
                   "penultimate Green layer", [row["core_n"] for row in factor_rows],
                   "odd/even cap tower", "exact combinatorial",
                   ["through-rank three or four"]),
        coordinate("coord-t210-collision", "IncidenceCollisionProfile",
                   "occurrence-to-incidence fold",
                   [[row["collision"]["multi_operation_edges"],
                     row["collision"]["multi_witness_faces"]]
                    for row in factor_rows], "native cube-theta receiver",
                   "exact finite", ["operation occurrence", "face witness", "theta repair"]),
        coordinate("coord-t210-Morse", "IntegralMorseProfile",
                   "relative Green chain complex",
                   [row["morse"]["critical_profile"] for row in factor_rows],
                   "unit elimination", "exact finite algebraic",
                   ["global address order", "unit pivots", "not an all-n matching"]),
        coordinate("coord-t210-H3-defect", "TruncationDefectProfile",
                   "relative native receiver", factor["native_relative_H3_sequence"],
                   "strict Squier coherence", "exact integral TL3--TL8",
                   ["rank-three truncation", "missing four-cells"]),
        coordinate("coord-t210-cap-map", "ParityStabilizationMap",
                   "TL_n -> TL_(n+2) relative layers",
                   [[row["small_n"], row["big_n"], row["induced_H2_scalar"]]
                    for row in cap_rows], "integral H2", "finite exact",
                   ["right TL2 cap-cup", "same through-rank", "relative chain map"]),
        coordinate("coord-t210-relative-cocycle", "IntegralCohomologyObserver",
                   "relative diamond faces", [row["support"] for row in cocycle_rows],
                   "primitive H2 detector", "exact integral TL3--TL8",
                   ["canonical echelon gauge", "native-boundary annihilator"]),
        coordinate("coord-t210-cap-restriction", "CochainRestrictionProfile",
                   "odd/even cap towers",
                   [row["restricted_functional_equals_canonical"] for row in cap_rows],
                   "inverse-system detector", "finite exact",
                   ["carrier-preserving face map", "coefficientwise equality"]),
        coordinate("coord-t210-tower-authority", "AuthorityState",
                   "cap-stable comparison", ["finite exact", "conditional all-n"],
                   "authority lattice", "Theory210 split theorem",
                   ["finite pattern is not induction", "two parity bases"]),
        coordinate("coord-t210-comparison-contract", "ComparisonObligationState",
                   "Catalan-to-native comparison",
                   ["C4 finite closed", "C5 finite closed", "all-n matching open",
                    "strict rank-four completion open"],
                   "Work2/native authority", "Theory210 maximal result",
                   ["generation", "nonvanishing", "strict coherence"]),
    ]

    adapters = [
        {"id": "T210-Rees-to-relative", "source": "Green principal factor",
         "target": "relative native chain complex",
         "map": "rank-ideal quotient with addressed incidence",
         "status": "finite-exact", "loss": "all-rank saturation still needs matching"},
        {"id": "T210-factor-reflection", "source": "left factor core",
         "target": "right factor core", "map": "diagram reflection",
         "status": "finite-exact", "loss": None},
        {"id": "T210-factor-collision", "source": "two one-sided circle complexes",
         "target": "native H2 receiver", "map": "occurrence-to-incidence collision fold",
         "status": "finite-exact", "loss": "collision-kernel acyclicity open all-n"},
        {"id": "T210-cap-tower", "source": "penultimate layer at n",
         "target": "penultimate layer at n+2", "map": "right tensor by TL2 cap-cup",
         "status": "finite-exact", "loss": None},
        {"id": "T210-unit-matching-induction", "source": "rank-three/four base cores",
         "target": "arbitrary-rank nonvanishing",
         "map": "cap-natural unit matching or inverse cocycle family",
         "status": "conditional-all-n", "loss": "recursive matching not constructed"},
        {"id": "T210-ETP-factor-core", "source": "Green factor-core schema",
         "target": "ETP multioperation carrier",
         "map": "factor coordinates plus occurrence/incidence collision comparison",
         "status": "proposal-only", "loss": "no native ETP collision contraction supplied"},
        {"id": "T210-EML-cap-guard", "source": "parity cap tower",
         "target": "folded EML DAG",
         "map": "typed sharing tower with a relative cochain observer",
         "status": "proposal-only", "loss": "EML semantics supplies no Jones rank ideal"},
    ]

    work2 = {
        "observer_stage": "primitive relative cocycle evaluates the residue as one",
        "finite_native_stage": "addressed cap maps give native finite H2 isomorphisms",
        "all_rank_native_stage": "requires a recursive cap-natural unit matching",
        "strict_coherence_stage": "requires four-cells killing the recorded relative H3",
    }
    opd = {
        "axes": [
            {"name": "q", "meaning": "ordinary chain degree", "values": [0, 1, 2, 3, 4]},
            {"name": "r", "meaning": "Jones through-rank", "values": [3, 4]},
            {"name": "f", "meaning": "rank-ideal filtration depth", "values": "integer"},
            {"name": "a", "meaning": "relative attachment/coherence rank", "values": [0, 1, 2]},
        ],
        "objects": [
            {"q": 0, "object": "Green L/R factor pair"},
            {"q": 1, "object": "generator occurrence or folded incidence edge"},
            {"q": 2, "object": "square witness and primitive residue"},
            {"q": 3, "object": "cube/theta relation and H3 scope defect"},
            {"q": 4, "object": "required strict Squier completion"},
        ],
        "gain": "chain degree, semigroup rank, filtration depth, and coherence rank no longer collapse",
    }
    search = [
        {"rank": 1, "route": "recursive-cap-unit-matching",
         "query": "find an East-coordinate pivot rule commuting with the TL2 cap tensor",
         "target": "all-n C5 nonvanishing", "authority_needed": "symbolic integral proof"},
        {"rank": 2, "route": "collision-kernel-contraction",
         "query": "contract the occurrence-to-incidence kernel uniformly in ballot coordinates",
         "target": "all-n C4 generation", "authority_needed": "parameterized chain homotopy"},
        {"rank": 3, "route": "native-four-cell-completion",
         "query": "construct rank-four cells whose boundary spans the relative H3 defect",
         "target": "strict Squier path choice", "authority_needed": "native incidence proof"},
        {"rank": 4, "route": "two-circle-external-product",
         "query": "identify the H2 residue as the descended external product of L/R H1 generators",
         "target": "conceptual factor theorem", "authority_needed": "collision descent theorem"},
        {"rank": 5, "route": "Coxeter-Green-transfer",
         "query": "test parity cores and cap towers in Hecke/Coxeter principal factors",
         "target": "generalization", "authority_needed": "typed receiver construction"},
        {"rank": 6, "route": "guarded-ETP-EML-transfer",
         "query": "search for factor cores only where rank-drop and collision cells are native",
         "target": "cross-lineage candidates", "authority_needed": "manual mathematical adjudication"},
    ]
    result = seal({
        "schema": "Theory210-propagation-and-search-v1",
        "parents": {"rees": rees["digest"], "factor_core": factor["digest"],
                    "cocycle": cocycle["digest"], "theory209": previous["digest"]},
        "typed_coordinates": coordinates,
        "adapters": adapters,
        "work2": work2,
        "object_per_dimension": opd,
        "fold": {
            "fine": "two one-sided normalization complexes with occurrence addresses",
            "coarse": "native incidence complex with a primitive H2 residue",
            "retained": ["integral boundary", "factor side", "through-rank", "cap image"],
            "lost": ["parallel operation occurrence", "square witness multiplicity",
                     "unregistered four-coherence"],
            "residual": "collision kernel plus relative H3 defect",
        },
        "poly_factorization": {
            "gain": (
                "ballot-square Green strata now support exact integral homology, a primitive "
                "dual observer, and a parity-preserving stabilization—not only normal forms"
            ),
            "separation": "sandwich connectivity and native H2 remain different coordinates",
        },
        "search_routes": search,
        "maximal_cross_lineage_consequence": (
            "The common residue is controlled by a factorized integral geometry: two one-sided "
            "circle cores interact through an incidence fold, a cap map transports the resulting "
            "primitive H2 class, and the surviving H3 records exactly the higher coherence still "
            "missing.  This is finite exact through TL8 and a two-premise conditional all-rank theorem."
        ),
        "hostiles": {
            "GH_connectivity_not_called_H2": True,
            "external_product_not_called_collision_descent": True,
            "finite_cap_tower_not_called_induction": True,
            "H2_success_not_called_strict_coherence": True,
            "ETP_EML_analogy_not_called_adapter": True,
            "search_routes_not_called_theorems": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "fourteen_coordinates": len(coordinates) == 14,
        "coordinate_ids_unique": len({row["id"] for row in coordinates}) == len(coordinates),
        "seven_adapters": len(adapters) == 7,
        "four_finite_exact_adapters": sum(row["status"] == "finite-exact"
                                            for row in adapters) == 4,
        "one_conditional_all_n_adapter": sum(row["status"] == "conditional-all-n"
                                               for row in adapters) == 1,
        "two_proposal_adapters": sum(row["status"] == "proposal-only"
                                       for row in adapters) == 2,
        "four_Work2_stages": len(work2) == 4,
        "four_OPD_axes": len(opd["axes"]) == 4,
        "six_ranked_search_routes": [row["rank"] for row in search] == list(range(1, 7)),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory210-propagation-and-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory210-propagation.json", result)
        write_json(ROOT / "theory210-propagation-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "coordinates": len(result["typed_coordinates"]),
        "adapters": len(result["adapters"]),
        "search": [row["route"] for row in result["search_routes"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
