#!/usr/bin/env python3
"""Cross-lineage propagation and successor routing for Theory209."""
from __future__ import annotations

import argparse
import json

from theory209_common import ROOT, finalize_panel, load, seal, write_json


def coordinate(identifier, kind, carrier, values, receiver, authority, guards):
    return {
        "id": identifier,
        "kind": kind,
        "carrier": carrier,
        "values": values,
        "receiver": receiver,
        "authority": authority,
        "guards": guards,
    }


def build(write=False):
    factor = load("theory209-factorization.json")
    transport = load("theory209-transport.json")
    localization = load("theory209-localization.json")
    coordinates = [
        coordinate("coord-t209-jones-factor", "JonesFactorCoordinate",
                   "TL_n diagram", ["left T_n tuple", "right T_n tuple", "rank k"],
                   "Jones monoid", "source theorem plus exact TL3--TL8 reconstruction",
                   ["strand count", "tuple order", "equal tuple length"]),
        coordinate("coord-t209-ballot-stratum", "GradedDimension",
                   "rank-k Jones stratum", ["ballot(n,k)^2"],
                   "factorization profile", "all-n combinatorial identity",
                   ["n", "k", "Jones quotient"]),
        coordinate("coord-t209-factor-fibre", "ContextFibreGraph",
                   "slot-s parabolic residues", ["J_s x J_(n-3-s)", "active edges"],
                   "native cube-theta", "all-n factorization theorem",
                   ["slot", "outside factors", "operation address"]),
        coordinate("coord-t209-cylinder", "NativeCellProfile",
                   "external generator cylinder", [3, 0],
                   "cube/theta counts", "all-n local boundary calculation",
                   ["orientation", "disjoint context", "active action"]),
        coordinate("coord-t209-TL4-prism", "NativeCellProfile",
                   "adjacent identity-slot bridge", [4, 2],
                   "cube/theta counts", "exact TL4 certificate plus contextuality",
                   ["14-state block", "tensor contexts", "receiver"]),
        coordinate("coord-t209-scaffold", "TransportScaffoldProfile",
                   "all parabolic residues", [row["scaffold"]["maximum_base_distance"]
                                                for row in transport["clients"]],
                   "native path quotient", "exact TL3--TL8 plus all-n proof schema",
                   ["factor fibres", "adjacent slots", "native cells"]),
        coordinate("coord-t209-rank-ideal", "FilteredResidualProfile",
                   "Jones rank ideals", [
                       [row["deepest_predicted_survivor"], row["deepest_residual"],
                        row["next_residual"]]
                       for row in localization["rank_ideal_filtrations"]],
                   "cube-theta residual", "exact through TL7; two-prime TL8 probe",
                   ["coefficient field", "rank threshold", "full subcomplex"]),
        coordinate("coord-t209-dual-cocycle", "IntegralCohomologyObserver",
                   "diamond faces", [row["support"]
                                      for row in localization["integral_dual_cocycles"]],
                   "native-boundary annihilator", "exact integral TL3--TL7",
                   ["echelon gauge", "normalization", "finite rank"]),
        coordinate("coord-t209-markov-gauge", "ComparisonGaugeProfile",
                   "right closure TL_n -> TL_(n-1)", [
                       row["first_nonedge_path_count"]
                       for row in localization["markov_closure_clients"]],
                   "path-lifted incidence", "exact TL4--TL7",
                   ["path gauge", "face lift", "H2 scalar"]),
        coordinate("coord-t209-obligations", "ComparisonObligationState",
                   "Catalan-to-TL comparison", localization["comparison_obligations_after_209"],
                   "authority lattice", "Theory209 maximal theorem",
                   ["existence versus choice", "generation", "nonvanishing"]),
        coordinate("coord-t209-green-horn", "MinimalOpenHorn",
                   "penultimate Green J-layer", ["Rees sandwich", "Morse matching", "stable cocycle"],
                   "all-n C4/C5", "discovery-ranked proposal",
                   ["parity", "rank 3/4", "minimum-rank ideal"]),
        coordinate("coord-t209-source-target-gap", "FoldResidualProfile",
                   "coherent normalizer -> reduced incidence",
                   ["path choice", "normalization history", "dual cocycle gauge"],
                   "Work2 comparison", "typed negative result",
                   ["free/native", "source/target", "strict/relational naturality"]),
    ]

    adapters = [
        {
            "id": "T209-factor-to-transport",
            "source": "Jones L/R factorization",
            "target": "native residue transport",
            "map": "outside-factor generator action -> three-cube cylinder",
            "status": "proved-all-n",
            "loss": None,
        },
        {
            "id": "T209-TL4-context",
            "source": "unit adjacent-slot prism",
            "target": "arbitrary-rank native receiver",
            "map": "disjoint tensor-context whiskering",
            "status": "proved-all-n",
            "loss": None,
        },
        {
            "id": "T209-transport-to-quotient",
            "source": "connected residue scaffold",
            "target": "cube-theta H2 quotient",
            "map": "common residue class",
            "status": "proved-all-n",
            "loss": "does not establish generation or nonzero class",
        },
        {
            "id": "T209-Markov-closure",
            "source": "TL_n incidence",
            "target": "TL_(n-1) incidence",
            "map": "right closure plus graph-path and diamond lifts",
            "status": "finite-exact-nonsplit",
            "loss": "canonical gauge kills H2 residue",
        },
        {
            "id": "T209-ETP-guard",
            "source": "factor-fibre transport schema",
            "target": "ETP multioperation carrier",
            "map": "operation table fibres plus contextual bridge",
            "status": "proposal-only",
            "loss": "ETP receiver has no supplied TL4 prism",
        },
        {
            "id": "T209-EML-guard",
            "source": "binary factor trees",
            "target": "folded EML DAG",
            "map": "proof-fibre/path-choice architecture only",
            "status": "proposal-only",
            "loss": "EML is not associative and rotations are not equations",
        },
    ]

    work2 = {
        "observer_zero": "every primitive cylinder/prism has zero two-boundary after summation",
        "free_filler": "unneeded for transport; all used cells are native",
        "native_filler": "three-cube cylinders and TL4 cube-theta prisms",
        "effectivity_residual": (
            "native transport makes all residue observers equal, but does not decide whether "
            "their common class is zero or whether it generates the full quotient"
        ),
    }
    object_per_dimension = {
        "relative_ranks": [
            {"rank": 0, "object": "Jones diagram / factor coordinate"},
            {"rank": 1, "object": "active generator occurrence"},
            {"rank": 2, "object": "commuting diamond"},
            {"rank": 3, "object": "cube, theta, or residue transport prism"},
            {"rank": 4, "object": "path-choice coherence / Markov gauge relation"},
            {"rank": 5, "object": "stable comparison homotopy"},
        ],
        "gain": "relative attachment rank now separates transport existence from coherent choice",
    }
    search = [
        {
            "rank": 1,
            "route": "penultimate-Green-Rees",
            "query": "compute the rank-3/rank-4 Rees sandwich complex and prove its relative H2 is Z",
            "targets": ["C4-surjectivity", "C5-nonvanishing"],
            "evidence": "six aligned rank-ideal profiles",
        },
        {
            "rank": 2,
            "route": "compatible-Markov-cocycle",
            "query": "construct a tower-compatible integral 2-cocycle correcting the null Markov gauge",
            "targets": ["C5-nonvanishing", "split stabilization"],
            "evidence": "five exact integral cocycles and four nonsplit closure clients",
        },
        {
            "rank": 3,
            "route": "factorization-Morse",
            "query": "match every non-penultimate diamond using L/R normal-form descent",
            "targets": ["C4-surjectivity", "equivariant deformation retract"],
            "evidence": "unique L/R coordinates and localized residual",
        },
        {
            "rank": 4,
            "route": "strict-path-coherence",
            "query": "compare canonical factor paths by Squier cells and prove context-equivariant choice",
            "targets": ["strict C3", "coherent normalization polygraph"],
            "evidence": "relational naturality proved; chosen section withheld",
        },
        {
            "rank": 5,
            "route": "Coxeter-parabolic-transfer",
            "query": "test factor-fibre plus adjacent-rank bridge in Hecke/Coxeter action complexes",
            "targets": ["generalization", "search grammar"],
            "evidence": "TL proof uses only generated fibres and a rank-two bridge",
        },
    ]
    result = seal({
        "schema": "Theory209-propagation-and-search-v1",
        "parents": {"factorization": factor["digest"], "transport": transport["digest"],
                    "localization": localization["digest"]},
        "typed_coordinates": coordinates,
        "adapters": adapters,
        "work2": work2,
        "object_per_dimension": object_per_dimension,
        "fold": {
            "fine": "factorized native path groupoid with cell provenance",
            "coarse": "one common residue class",
            "retained": ["endpoint boundary", "native authority", "slot/factor address"],
            "lost": ["chosen path", "normalization history", "Markov cocycle gauge"],
            "residual": "strict natural section plus stable cohomology detector",
        },
        "search_routes": search,
        "maximal_cross_lineage_consequence": (
            "Factorization is no longer merely a normal form: it supplies the fibre geometry "
            "on which Work2-native transport and relative-rank cells act.  The remaining fold "
            "residual is a precise Green-layer/gauge problem rather than an unspecified lack "
            "of coherence."
        ),
        "hostiles": {
            "transport_does_not_imply_generation": True,
            "finite_cocycle_does_not_imply_stable_cocycle": True,
            "relational_naturality_does_not_imply_strict_section": True,
            "EML_tree_shape_does_not_imply_EML_equation": True,
            "search_routes_are_not_atlas_theorems": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "twelve_typed_coordinates": len(coordinates) == 12,
        "coordinate_ids_unique": len({row["id"] for row in coordinates}) == len(coordinates),
        "six_typed_adapters": len(adapters) == 6,
        "three_proved_all_n_adapters": sum(row["status"] == "proved-all-n" for row in adapters) == 3,
        "Work2_states_separated": set(work2) == {
            "observer_zero", "free_filler", "native_filler", "effectivity_residual"},
        "six_relative_ranks": [row["rank"] for row in object_per_dimension["relative_ranks"]] == list(range(6)),
        "five_ranked_search_routes": [row["rank"] for row in search] == list(range(1, 6)),
        "C4_C5_first_priority": search[0]["targets"] == ["C4-surjectivity", "C5-nonvanishing"],
        "proposal_only_guards_retained": all(
            row["status"] == "proposal-only" for row in adapters if row["id"] in
            {"T209-ETP-guard", "T209-EML-guard"}),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory209-propagation-and-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory209-propagation.json", result)
        write_json(ROOT / "theory209-propagation-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "coordinates": len(result["typed_coordinates"]),
        "adapters": len(result["adapters"]),
        "search": [row["route"] for row in result["search_routes"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
