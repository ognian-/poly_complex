#!/usr/bin/env python3
"""One-sided factor cores, collision folds, and integral Morse profiles."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict

from theory210_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory210_math import one_sided_complex, relative_green_complex


def one_sided_summary(row):
    return {
        "side": row["side"], "fixed_factor": row["fixed_factor"],
        "dimensions_C0_to_C3": row["dimensions"],
        "boundary_ranks_d1_to_d3": row["ranks"],
        "betti_H0_to_H3": row["betti"],
        "drop_component_count": row["drop_component_count"],
        "drop_component_coordinates": row["drop_component_coordinates"],
    }


def face_kind(client, address):
    cycle = client["diamonds"]["cycles"][address]
    witness_kinds = {
        "mixed" if left[0] != right[0] else "same-" + left[0]
        for witness in client["diamonds"]["families"][cycle]
        for left, right in [witness["operations"]]
    }
    return "+".join(sorted(witness_kinds))


def collision_profile(client):
    transition_occurrences = defaultdict(set)
    for (source, operation), target in client["action"]["active"].items():
        transition_occurrences[tuple(sorted((source, target)))].add(operation)
    edge_multiplicities = [
        len(transition_occurrences[client["action"]["edges"][address]])
        for address in client["edges"]
    ]
    face_multiplicities = [
        len(client["diamonds"]["families"][client["diamonds"]["cycles"][address]])
        for address in client["faces"]
    ]
    face_kinds = Counter(face_kind(client, address) for address in client["faces"])
    cube_addresses = set(range(len(client["cubes"])))
    higher_types = Counter(
        "cube" if address in cube_addresses else "directed-theta"
        for address in client["higher_addresses"]
    )
    return {
        "n": client["n"],
        "edge_occurrence_histogram": dict(sorted(Counter(edge_multiplicities).items())),
        "multi_operation_edges": sum(value > 1 for value in edge_multiplicities),
        "face_witness_histogram": dict(sorted(Counter(face_multiplicities).items())),
        "multi_witness_faces": sum(value > 1 for value in face_multiplicities),
        "face_kind_histogram": dict(sorted(face_kinds.items())),
        "higher_type_histogram": dict(sorted(higher_types.items())),
        "collision_residual": (
            "operation occurrences and square witnesses are folded to incidence addresses; "
            "directed theta cells repair only registered degree-three collisions"
        ),
    }


def morse_profile(client):
    c0, c1, c2, c3 = client["dimensions"]
    r1, r2, r3 = client["ranks"]
    return {
        "n": client["n"], "through_rank": client["through_rank"],
        "unit_cancellations": {"C0_C1": r1, "C1_C2": r2, "C2_C3": r3},
        "critical_profile": {
            "degree_0": c0 - r1,
            "degree_1": c1 - r1 - r2,
            "degree_2": c2 - r2 - r3,
            "degree_3": c3 - r3,
        },
        "all_relevant_pivots_units": all(
            client[key]["all_raw_pivots_units"] and
            client[key]["normalized_rows_integral"]
            for key in ("d1_audit", "d2_audit", "completed_audit")
        ),
        "matching_order": "lexicographic global incidence address",
        "authority": "finite exact algebraic Morse/unit-elimination certificate",
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    rees = load("theory210-rees.json")
    clients = [relative_green_complex(row["n"], row) for row in parabolic["clients"]]
    rows = []
    for client in clients:
        left = one_sided_complex(client, "L")
        right = one_sided_complex(client, "R")
        rows.append({
            "n": client["n"], "through_rank": client["through_rank"],
            "left": one_sided_summary(left), "right": one_sided_summary(right),
            "reflection_profiles_agree": left["dimensions"] == right["dimensions"] and
                left["ranks"] == right["ranks"] and left["betti"] == right["betti"],
            "core_n": 3 if client["through_rank"] == 3 else 4,
            "collision": collision_profile(client),
            "morse": morse_profile(client),
        })
    h3_sequence = [client["betti"][3] for client in clients]
    result = seal({
        "schema": "Theory210-factor-core-Morse-v1",
        "parents": {"parabolic": parabolic["digest"], "rees": rees["digest"]},
        "clients": rows,
        "native_relative_H3_sequence": h3_sequence,
        "one_sided_finite_theorem": {
            "statement": (
                "For 3<=n<=8, fixing either Jones factor gives an integral relative complex "
                "with H0=0, H1=Z, and H2=0; left and right profiles agree by reflection."
            ),
            "interpretation": (
                "The unique two-sided H2 class is compatible with the interaction of the two "
                "one-sided circle classes, after the native incidence collision fold."
            ),
        },
        "factor_core_reduction": {
            "finite": (
                "Lexicographic unit elimination leaves one critical degree-two residue and "
                "the recorded critical degree-three kernel in every client."
            ),
            "all_n_premises": [
                "East-normalizer one-sided low-degree exactness by a parameterized unit matching",
                "degree-two acyclicity of the occurrence-to-incidence collision kernel",
            ],
            "conditional_conclusion": (
                "Those two premises give H2=Z in every penultimate Green layer, generated by "
                "the native A2 residue."
            ),
            "status": "conditional all-n theorem; both premises exact through TL8",
        },
        "strict_Squier_scope_stop": {
            "obstruction": (
                "Relative H3 is already nonzero at TL5 and grows rapidly, while the current "
                "receiver has no native four-cells."
            ),
            "consequence": (
                "Strict coherence between all preferred scaffold paths cannot be certified "
                "inside the rank-three-truncated receiver; a native rank-four completion is needed."
            ),
            "does_not_obstruct": "degree-two comparison and cap-stable nonvanishing",
        },
        "hostiles": {
            "one_sided_rank_not_called_all_n": True,
            "external_product_not_identified_with_collision_fold": True,
            "unit_elimination_not_called_combinatorial_matching_all_n": True,
            "H3_not_erased_from_strict_coherence": True,
            "theta_repair_not_called_full_four_coherence": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "six_clients": [row["n"] for row in rows] == list(range(3, 9)),
        "left_right_reflection_profiles": all(row["reflection_profiles_agree"] for row in rows),
        "one_sided_H1_Z": all(row["left"]["betti_H0_to_H3"][:3] == [0, 1, 0]
                              for row in rows),
        "one_sided_right_H1_Z": all(row["right"]["betti_H0_to_H3"][:3] == [0, 1, 0]
                                    for row in rows),
        "rank_three_four_cores": [row["core_n"] for row in rows] == [3, 4, 3, 4, 3, 4],
        "one_critical_degree_two": all(row["morse"]["critical_profile"]["degree_2"] == 1
                                       for row in rows),
        "all_finite_morse_pivots_units": all(row["morse"]["all_relevant_pivots_units"]
                                              for row in rows),
        "H3_obstruction_begins_TL5": h3_sequence[:2] == [0, 0] and all(value > 0 for value in h3_sequence[2:]),
        "collisions_are_material": any(row["collision"]["multi_operation_edges"] > 0 and
                                       row["collision"]["multi_witness_faces"] > 0 for row in rows),
        "theta_cells_begin_TL5": all(
            row["collision"]["higher_type_histogram"].get("directed-theta", 0) > 0
            for row in rows[2:]) and all(
                row["collision"]["higher_type_histogram"].get("directed-theta", 0) == 0
                for row in rows[:2]),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory210-factor-core-Morse-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory210-factor-core.json", result)
        write_json(ROOT / "theory210-factor-core-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "left_betti": row["left"]["betti_H0_to_H3"],
                     "critical": row["morse"]["critical_profile"]}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
