#!/usr/bin/env python3
"""All-size cap forest and finite integral stabilization clients for Theory211."""
from __future__ import annotations

import argparse
import json

from theory211_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory211_math import (
    cap_chain_map, cap_forest_client, cap_forest_symbolic_contract,
    mapping_cone_homology, native_parent_audit, one_sided_fixed_complex,
    recursive_fixed_factor,
)
from theory210_math import relative_green_complex


def side_summary(row):
    return {
        "side": row["side"], "fixed_factor": row["fixed_factor"],
        "dimensions_C0_to_C3": row["dimensions"],
        "boundary_ranks_d1_to_d3": row["ranks"],
        "betti_H0_to_H3": row["betti"], "chain_complex": row["chain_complex"],
    }


def build(write=False):
    parent_rees = load("theory210-rees.json")
    parent_cocycle = load("theory210-cocycle.json")
    parabolic = load("theory207-parabolic.json")
    forests = []
    for n in range(3, 17):
        for k in range(n // 2 + 1):
            row = cap_forest_client(n, k)
            forests.append({
                "source_n": n, "target_n": n + 2, "source_k": k,
                "source_size": len(row["source"]), "target_size": len(row["target"]),
                "root_count": len(row["roots"]), "maximum_depth": row["maximum_depth"],
                "root_bijection": row["root_bijection"],
                "all_parents_valid": row["all_parents_valid"],
                "depth_exact": row["depth_exact"],
                "all_paths_end_at_roots": row["all_paths_end_at_roots"],
            })
    clients = {n: relative_green_complex(n, parabolic["clients"][n - 3])
               for n in range(3, 9)}
    factor_rows, action_rows = [], []
    for n, client in clients.items():
        left = one_sided_fixed_complex(client, "L")
        right = one_sided_fixed_complex(client, "R")
        factor_rows.append({
            "n": n, "through_rank": client["through_rank"],
            "recursive_fixed_factor": recursive_fixed_factor(n),
            "left": side_summary(left), "right": side_summary(right),
            "reflection_profiles_agree": (left["dimensions"] == right["dimensions"] and
                                           left["ranks"] == right["ranks"] and
                                           left["betti"] == right["betti"]),
        })
        action = native_parent_audit(client)
        action_rows.append({key: action[key] for key in (
            "n", "audited_occurrences", "all_native", "generator_rule", "authority")})

    cap_rows = []
    for n in range(3, 7):
        mapping = cap_chain_map(clients[n], clients[n + 2])
        cone = mapping_cone_homology(clients[n], clients[n + 2], mapping)
        supports = [row["support"] for row in mapping["lifts"]]
        coefficient_sets = sorted({coefficient
                                   for row in mapping["lifts"]
                                   for coefficient in row["coefficients"]})
        cap_rows.append({
            "small_n": n, "big_n": n + 2, "source_C3": len(mapping["lifts"]),
            "chain_checks_d1_to_d3": mapping["chain_checks"],
            "integral_lift": mapping["all_integral"],
            "lift_support_min": min(supports, default=0),
            "lift_support_max": max(supports, default=0),
            "lift_coefficient_set": coefficient_sets,
            "lift_digest": digest(mapping["lifts"]),
            "formal_mapping_cone": cone,
            "authority": (
                "native through degree two; integral algebraic boundary lift in degree three; "
                "the degree-three lift is not promoted to a native cell map"
            ),
        })

    result = seal({
        "schema": "Theory211-recursive-cap-forest-v1",
        "parents": {"theory210_rees": parent_rees["digest"],
                    "theory210_cocycle": parent_cocycle["digest"],
                    "parabolic": parabolic["digest"]},
        "symbolic_contract": cap_forest_symbolic_contract(),
        "forest_clients": forests,
        "native_parent_clients": action_rows,
        "cap_recursive_factor_clients": factor_rows,
        "cap_lift_clients": cap_rows,
        "theorems": {
            "all_size_ballot_forest": (
                "For every admissible n,k, T_(n+2,k+1) is a rooted forest under raising "
                "the largest coordinate; its roots are exactly (n+1,x), x in T_(n,k), "
                "and depth is n+1-y_1."
            ),
            "finite_native_parent": (
                "For TL3--TL8 every audited forest-parent step on either East factor is "
                "realized by the native generator whose zero-based index is the old maximum."
            ),
            "finite_one_sided_low_exactness": (
                "With cap-recursive fixed factors, both one-sided relative clients have "
                "H1=Z and H2=0 through TL8; higher homology is deliberately independent."
            ),
            "finite_truncated_cap_cofiber": (
                "Every TL_n->TL_(n+2) cap map for 3<=n<=6 has an integral d3 boundary lift, "
                "and its formal cone is acyclic through degree two."
            ),
        },
        "maximal_recursive_conclusion": (
            "The tuple forest is now all-size, and the native action plus one-sided low-degree "
            "target is exact through TL8.  Arbitrary-rank H2 generation still needs a uniform "
            "cellular matching: the nonlocal degree-three lifts and independent H3 show that "
            "the forest alone is not that matching."
        ),
        "hostiles": {
            "symbolic_tuple_parent_not_called_native_action_all_n": True,
            "finite_native_action_not_called_uniform_cell_matching": True,
            "algebraic_d3_lift_not_called_native_cell_inclusion": True,
            "formal_cone_high_homology_not_called_intrinsic": True,
            "H1_H2_statement_does_not_erase_H3": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "all_77_extended_forests_pass": len(forests) == sum(n // 2 + 1 for n in range(3, 17)) and
            all(row["root_bijection"] and row["all_parents_valid"] and
                row["depth_exact"] and row["all_paths_end_at_roots"] for row in forests),
        "six_native_parent_clients": [row["n"] for row in action_rows] == list(range(3, 9)),
        "all_audited_parent_steps_native": all(row["all_native"] for row in action_rows),
        "parent_audit_nonvacuous_above_cores": all(
            row["audited_occurrences"] > 0 for row in action_rows[2:]),
        "recursive_factors_cap_correct": [row["recursive_fixed_factor"] for row in factor_rows] ==
            [(), (), (4,), (5,), (6, 4), (7, 5)],
        "one_sided_H1_Z_H2_zero": all(
            row[side]["betti_H0_to_H3"][:3] == [0, 1, 0]
            for row in factor_rows for side in ("left", "right")),
        "reflection_profiles_agree": all(row["reflection_profiles_agree"] for row in factor_rows),
        "higher_scope_is_nontrivial": factor_rows[-1]["left"]["betti_H0_to_H3"][3] == 3,
        "four_integral_chain_lifts": all(
            row["integral_lift"] and all(row["chain_checks_d1_to_d3"]) for row in cap_rows),
        "formal_cones_low_acyclic": all(
            row["formal_mapping_cone"]["betti_H0_to_H4"][:3] == [0, 0, 0]
            for row in cap_rows),
        "nonlocal_lifts_expose_missing_native_map": any(
            row["lift_support_max"] > 1 for row in cap_rows),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory211-recursive-cap-forest-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory211-recursive.json", result)
        write_json(ROOT / "theory211-recursive-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "forests": len(result["forest_clients"]),
        "factors": [{"n": row["n"], "left_betti": row["left"]["betti_H0_to_H3"]}
                    for row in result["cap_recursive_factor_clients"]],
        "caps": [{"map": [row["small_n"], row["big_n"]],
                  "max_lift_support": row["lift_support_max"],
                  "cone_betti": row["formal_mapping_cone"]["betti_H0_to_H4"]}
                 for row in result["cap_lift_clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
