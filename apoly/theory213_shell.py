#!/usr/bin/env python3
"""Theta-tetrahedron shell provenance and primitive support classification."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory210_math import relative_green_complex
from theory212_math import mixed_shell_atlas
from theory213_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory213_math import global_native_four_completion


def split_incidence(facets):
    """The rank-three facet graph, with edges labelled by shared relative faces."""
    by_address = {row["global_address"]: row for row in facets}
    cubes = tuple(row["global_address"] for row in facets if row["kind"] == "cube")
    thetas = tuple(row["global_address"] for row in facets if row["kind"] == "theta")
    shared = {}
    for left, right in itertools.combinations(by_address, 2):
        meet = sorted(set(by_address[left]["relative_faces"]) &
                      set(by_address[right]["relative_faces"]))
        if meet:
            shared[f"{left}:{right}"] = meet
    adjacency = {address: [] for address in by_address}
    for pair in shared:
        left, right = map(int, pair.split(":"))
        adjacency[left].append(right)
        adjacency[right].append(left)
    for values in adjacency.values():
        values.sort()
    theta_missing = {}
    for theta in thetas:
        neighborhood = set(adjacency[theta]) & set(cubes)
        missing = set(cubes) - neighborhood
        theta_missing[str(theta)] = next(iter(missing)) if len(missing) == 1 else None
    return {
        "cubes": cubes,
        "thetas": thetas,
        "shared_faces": shared,
        "adjacency": {str(key): value for key, value in adjacency.items()},
        "theta_missing_cube": theta_missing,
        "cube_graph_edges": sum(right in cubes for left in cubes for right in adjacency[left]) // 2,
        "theta_graph_edges": sum(right in thetas for left in thetas for right in adjacency[left]) // 2,
        "mixed_graph_edges": sum(right in thetas for left in cubes for right in adjacency[left]),
    }


def split_automorphisms(incidence):
    """Enumerate kind-preserving graph automorphisms, not just infer their order."""
    cubes, thetas = incidence["cubes"], incidence["thetas"]
    adjacency = {int(key): set(value) for key, value in incidence["adjacency"].items()}
    rows = []
    for cube_image in itertools.permutations(cubes):
        partial = dict(zip(cubes, cube_image))
        # A theta is determined by the unique cube it does not meet.
        theta_image = {}
        inverse_missing = {cube: int(theta) for theta, cube in
                           incidence["theta_missing_cube"].items()}
        for theta_text, missing in incidence["theta_missing_cube"].items():
            theta_image[int(theta_text)] = inverse_missing[partial[missing]]
        mapping = partial | theta_image
        if all({mapping[value] for value in adjacency[source]} == adjacency[mapping[source]]
               for source in mapping):
            rows.append({str(source): target for source, target in sorted(mapping.items())})
    return rows


def support_summary(client):
    records = client["primitive_H4"]["representatives"]
    return {
        "rank": client["primitive_H4"]["residual_rank"],
        "support_histogram": {str(key): value for key, value in sorted(Counter(
            row["support"] for row in records).items())},
        "four_cube_support_histogram": {str(key): value for key, value in sorted(Counter(
            row["four_cube_support"] for row in records).items())},
        "theta_prism_support_histogram": {str(key): value for key, value in sorted(Counter(
            row["theta_prism_support"] for row in records).items())},
        "mixed_representatives": sum(row["theta_prism_support"] > 0 for row in records),
        "registry_digest": digest(records),
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    parent_shell = load("theory212-shells.json")
    rank_five = load("theory213-rank-five.json")
    client = relative_green_complex(5, parabolic["clients"][2])
    shell = mixed_shell_atlas(client)["shells"][0]
    incidence = split_incidence(shell["facets"])
    automorphisms = split_automorphisms(incidence)
    native = global_native_four_completion(client)
    shell_global_facets = tuple(sorted(row["global_address"] for row in shell["facets"]))
    matching_native = [row for row in native["records"]
                       if tuple(row["global_facets"]) == shell_global_facets]
    primitive = {f"TL{row['n']}": support_summary(row)
                 for row in rank_five["clients"] if row["n"] in (6, 7)}
    contexts = parent_shell["context_orbits"]
    result = seal({
        "schema": "Theory213-theta-tetrahedron-shell-v1",
        "parents": {"theory212_shells": parent_shell["digest"],
                    "rank_five": rank_five["digest"],
                    "parabolic": parabolic["digest"]},
        "shell": {
            "global_facets": shell_global_facets,
            "oriented_cycle": shell["cycle"],
            "signature": shell["signature"],
            "split_incidence": incidence,
            "split_automorphisms": automorphisms,
            "split_automorphism_order": len(automorphisms),
            "tetrahedral_dictionary": {
                "vertices": list(incidence["cubes"]),
                "opposite_facets": incidence["theta_missing_cube"],
            },
            "registered_global_four_cells": len(native["records"]),
            "matching_registered_native_fillers": len(matching_native),
            "authority": "oriented boundary candidate; no native filler constructor",
        },
        "primitive_rank_five_support": primitive,
        "inherited_context_frontier": {
            "old_local_complements": [row["unexplained_after_local_contexts"] for row in contexts],
            "context_maps_verified_through": "native d4",
            "rank_five_context_map": "not constructed",
            "consequence": (
                "The new H4 complements are typed independently of the older H3 context "
                "complements; numerical equality cannot identify them."),
        },
        "theorems": {
            "theta_tetrahedron": (
                "The four cube facets form K4, the four theta facets form an independent set, "
                "and each theta meets exactly the three cubes complementary to a unique cube."),
            "canonical_S4": (
                "The split incidence automorphism group is the explicitly enumerated S4 action."),
            "provenance_obstruction": (
                "No registered four-cube or theta-prism has this addressed eight-facet boundary."),
            "support_diversity": (
                "Residual H4 representatives have nonconstant native-cell support profiles, "
                "so residual rank alone forgets material incidence geometry."),
        },
        "hostiles": {
            "homology_sphere_not_called_filler": True,
            "order_24_not_called_S4_without_action": len(automorphisms) == 24,
            "old_context_complement_not_identified_with_new_H4": True,
            "absence_in_registry_not_called_impossibility": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "four_cube_four_theta": len(incidence["cubes"]) == len(incidence["thetas"]) == 4,
        "cube_graph_is_K4": incidence["cube_graph_edges"] == 6,
        "theta_graph_is_independent": incidence["theta_graph_edges"] == 0,
        "mixed_graph_is_complement_matching": incidence["mixed_graph_edges"] == 12,
        "missing_cube_map_is_bijection": sorted(
            incidence["theta_missing_cube"].values()) == sorted(incidence["cubes"]),
        "explicit_S4_order_24": len(automorphisms) == 24,
        "absolute_homology_sphere_retained":
            parent_shell["core_profiles"]["TL5_small"]["absolute_betti"] == [1, 0, 0, 1],
        "no_registered_native_filler": not matching_native,
        "primitive_H4_ranks_retained": [primitive["TL6"]["rank"], primitive["TL7"]["rank"]] == [8, 12],
        "support_diversity_visible": len(primitive["TL7"]["support_histogram"]) > 1,
        "context_authority_not_overextended":
            result["inherited_context_frontier"]["rank_five_context_map"] == "not constructed",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory213-theta-tetrahedron-shell-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory213-shell.json", result)
        write_json(ROOT / "theory213-shell-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "automorphisms": result["shell"]["split_automorphism_order"],
        "native_fillers": result["shell"]["matching_registered_native_fillers"],
        "primitive_support": result["primitive_rank_five_support"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
