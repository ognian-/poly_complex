#!/usr/bin/env python3
"""Exact finite Catalan-to-TL comparison and its all-n obstruction."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon
from theory207_common import serial_chain
from theory207_parabolic import action_data, diamond_data
from theory207_stabilization import (
    certificate_digest, higher_boundaries, parse_chain,
)
from theory208_catalan import rotation_client
from theory208_common import ROOT, digest, finalize_panel, load, seal, write_json


def reconstruct_star_certificates(n, residue_client, expected_client):
    """Reconstruct the exact parent echelon certificates, retaining their chains."""
    action = action_data(n)
    diamonds = diamond_data(action)
    cubes, thetas = higher_boundaries(action, diamonds)
    residue_cycles = [parse_chain(row["fundamental_cycle"])
                      for row in residue_client["residues"]]
    basis = IntegralEchelon()
    for index, column in enumerate(cubes):
        basis.add(column, f"cube:{index}")
    for index, column in enumerate(thetas):
        basis.add(column, f"theta:{index}")
    independent, _ = basis.add(residue_cycles[0], "residue:0")
    if not independent:
        raise ValueError("base residue unexpectedly native")
    rows = []
    for index, cycle in enumerate(residue_cycles):
        if index == 0:
            provenance = {"residue:0": Fraction(1)}
        else:
            remainder, provenance = basis.reduce(
                cycle, {f"candidate:{index}": Fraction(1)})
            if remainder:
                raise ValueError(f"untransported finite residue TL{n}:{index}")
        serialized = serial_chain(provenance)
        parent = expected_client["transport_certificates"][index]
        rows.append({
            "residue": index,
            "provenance": serialized,
            "support": len(serialized),
            "certificate_digest": certificate_digest(provenance),
            "parent_certificate_digest": parent["certificate_digest"],
            "parent_digest_agrees": certificate_digest(provenance) ==
                parent["certificate_digest"],
            "transport_scalar": -provenance.get("residue:0", Fraction(-1))
                if index else Fraction(1),
        })
    return rows


def finite_comparison(n, address_client, residue_client, target_client):
    rotation, _trees, edges = rotation_client(n)
    tree_to_residue = {row["tree_index"]: row["residue"]
                       for row in address_client["rows"]}
    stars = reconstruct_star_certificates(n, residue_client, target_client)
    edge_certificates = []
    for edge_index, (left_tree, right_tree) in enumerate(edges):
        left, right = tree_to_residue[left_tree], tree_to_residue[right_tree]
        left_star, right_star = stars[left], stars[right]
        edge_certificates.append({
            "edge": edge_index,
            "tree_endpoints": [left_tree, right_tree],
            "residue_endpoints": [left, right],
            "composition": [
                {"certificate": left_star["certificate_digest"], "orientation": 1},
                {"certificate": right_star["certificate_digest"], "orientation": -1},
            ],
            "support_upper_bound": left_star["support"] + right_star["support"],
            "certificate_digest": digest({
                "left": left_star["certificate_digest"],
                "right": right_star["certificate_digest"],
                "signs": [1, -1],
            }),
            "boundary_statement": f"residue:{left}-residue:{right}",
        })
    source_rank = rotation["signed_incidence_cokernel_rank"]
    target_rank = target_client["cube_theta_residual"]
    base_nonzero = (target_client["parabolic_completion_rank"] ==
                    target_client["cube_theta_boundary_rank"] + 1)
    all_edges_realized = len(edge_certificates) == len(edges) and all(
        stars[left["residue_endpoints"][0]]["transport_scalar"] ==
        stars[left["residue_endpoints"][1]]["transport_scalar"]
        for left in edge_certificates)
    induced_nonzero = base_nonzero
    induced_isomorphism = source_rank == target_rank == 1 and induced_nonzero
    return {
        "n": n,
        "source": {
            "vertices": rotation["residue_vertices"],
            "edges": rotation["rotation_edges"],
            "incidence_rank": rotation["signed_incidence_rank"],
            "cokernel_rank": source_rank,
        },
        "target": {
            "diamonds": target_client["diamonds"],
            "native_boundary_rank": target_client["cube_theta_boundary_rank"],
            "residual_rank": target_rank,
            "base_residue_nonzero": base_nonzero,
        },
        "star_certificates": stars,
        "rotation_edge_certificates": edge_certificates,
        "all_parent_certificate_digests_reconstructed": all(
            row["parent_digest_agrees"] for row in stars),
        "all_rotation_edges_realized_by_composite_parent_certificates": all_edges_realized,
        "induced_map_nonzero": induced_nonzero,
        "induced_map_isomorphism": induced_isomorphism,
        "comparison_authority": "exact finite rational incidence and reconstructed provenance",
    }


def build(write=False):
    catalan = load("theory208-catalan.json")
    parabolic = load("theory207-parabolic.json")
    stabilization = load("theory207-stabilization.json")
    cocycle = load("theory208-cocycle.json")
    comparisons = []
    for address, residue, target in zip(
            catalan["finite_address_identifications"],
            parabolic["clients"], stabilization["clients"]):
        comparisons.append(finite_comparison(target["n"], address, residue, target))

    obligations = [
        {
            "id": "C1-address-map",
            "statement": "map every Catalan tree to its outside-factor parabolic residue",
            "finite_3_8": "constructed", "all_n": "combinatorial schema constructed",
            "first_loss": None,
        },
        {
            "id": "C2-edge-lift",
            "statement": "lift every contextual rotation to a native cube/theta 3-chain",
            "finite_3_8": "composite exact certificate", "all_n": "open",
            "first_loss": "normalization rotation -> reduced higher-incidence chain",
        },
        {
            "id": "C3-chain-map",
            "statement": "the edge lifts respect signed boundaries and contexts",
            "finite_3_8": "boundary consequence of exact star certificates",
            "all_n": "open factorization-natural coherence",
            "first_loss": "context whiskering and overlap compatibility",
        },
        {
            "id": "C4-surjectivity",
            "statement": "addressed residues generate the whole reduced residual quotient",
            "finite_3_8": "rank-one target plus nonzero image", "all_n": "open",
            "first_loss": "arbitrary diamond syzygy -> parabolic normal form",
        },
        {
            "id": "C5-base-nonzero",
            "statement": "one parabolic sphere is nonzero modulo native cubes and thetas",
            "finite_3_8": "exact rank jump", "all_n": "open stable obstruction/retraction",
            "first_loss": "local dual obstruction -> arbitrary n",
        },
        {
            "id": "C6-native-authority",
            "statement": "comparison cells belong to the frozen target receiver",
            "finite_3_8": "composites of registered native columns",
            "all_n": "open", "first_loss": "source-native does not imply target-native",
        },
    ]
    hostile_controls = [
        {"shortcut": "Catalan count match", "rejection": "provides no edge lift or target generation"},
        {"shortcut": "freely adjoin every rotation filler", "rejection": "changes receiver authority"},
        {"shortcut": "zero loop pairing", "rejection": "is negative scalar evidence, not a chain map"},
        {"shortcut": "finite residual stability", "rejection": "does not prove C2--C5 for arbitrary n"},
        {"shortcut": "bar contractibility", "rejection": "contraction is native only in the free-ended bar"},
        {"shortcut": "normal-form theorem", "rejection": "does not identify polygraphic cells with cube/theta columns"},
    ]
    maximal = {
        "unconditional": (
            "For every n>=3 the Catalan residue-rotation source has cokernel Z, generated "
            "by any residue vertex."
        ),
        "conditional": (
            "If C2--C6 hold for TL_n, the induced Catalan-to-TL map is an isomorphism "
            "and the cube-theta residual has rank one."
        ),
        "finite_corollary": "C1--C6 and the isomorphism are exact for 3<=n<=8.",
        "not_proved": "unconditional residual-one for TL_n at arbitrary n",
    }
    result = seal({
        "schema": "Theory208-Catalan-TL-comparison-v1",
        "parents": {"catalan": catalan["digest"], "parabolic": parabolic["digest"],
                    "stabilization": stabilization["digest"], "cocycle": cocycle["digest"]},
        "finite_comparisons": comparisons,
        "comparison_obligations": obligations,
        "all_n_target": {
            "name": "factorization-natural equivariant deformation retract",
            "source": "coherent Jones/Kauffman normalization polygraph or augmented bar",
            "intermediate": "Catalan residue-rotation complex",
            "target": "addressed TL cube-plus-directed-theta receiver",
            "requirements": [row["id"] for row in obligations],
            "status": "open",
        },
        "maximal_theorem": maximal,
        "hostile_controls": hostile_controls,
        "n9_n10": {
            "Catalan_source_constructed": True,
            "TL_target_constructed": False,
            "reason": "stronger symbolic client tests induction data without claiming target rank",
        },
        "discovery": (
            "The two former opaque premises are facets of one comparison map: edge lifting "
            "is signed transport, and quotient surjectivity is parabolic generation."
        ),
        "automatic_promotions": 0,
    })
    checks = {
        "six_exact_finite_comparisons": [row["n"] for row in comparisons] == list(range(3, 9)),
        "all_parent_certificates_reconstructed": all(
            row["all_parent_certificate_digests_reconstructed"] for row in comparisons),
        "every_rotation_edge_has_composite": all(
            row["all_rotation_edges_realized_by_composite_parent_certificates"]
            for row in comparisons),
        "edge_counts_match_source": all(
            len(row["rotation_edge_certificates"]) == row["source"]["edges"]
            for row in comparisons),
        "all_finite_source_ranks_one": all(row["source"]["cokernel_rank"] == 1
                                            for row in comparisons),
        "all_finite_target_ranks_one": all(row["target"]["residual_rank"] == 1
                                            for row in comparisons),
        "all_base_residues_nonzero": all(row["target"]["base_residue_nonzero"]
                                          for row in comparisons),
        "all_finite_maps_are_isomorphisms": all(row["induced_map_isomorphism"]
                                                  for row in comparisons),
        "six_all_n_obligations": len(obligations) == 6,
        "edge_lift_remains_open_all_n": obligations[1]["all_n"] == "open",
        "target_generation_remains_open_all_n": obligations[3]["all_n"] == "open",
        "TL9_TL10_target_not_claimed": not result["n9_n10"]["TL_target_constructed"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory208-Catalan-TL-comparison-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory208-comparison.json", result)
        write_json(ROOT / "theory208-comparison-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "comparisons": [{"n": row["n"], "edges": row["source"]["edges"],
                         "isomorphism": row["induced_map_isomorphism"]}
                        for row in result["finite_comparisons"]],
        "all_n_status": result["all_n_target"]["status"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
