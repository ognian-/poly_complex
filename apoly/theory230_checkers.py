#!/usr/bin/env python3
"""Independent finite reconstruction checks for Theory230."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, finalize_panel, load, rank_q, seal, valid_digest, write_json
from theory230_hodge_defect import build as rebuild_hodge
from theory230_native_repairs import build as rebuild_native
from theory230_categorical_repair import build as rebuild_categorical
from theory230_inertial_weil import observer_relative_quotient


OUTPUTS = (
    "theory230-governance.json", "theory230-hodge-defect.json",
    "theory230-native-repairs.json", "theory230-db-transgression.json",
    "theory230-inertial-weil.json", "theory230-solid-finite-tor.json",
    "theory230-categorical-repair.json", "theory230-search.json",
    "theory230-adjudication.json", "theory230-halo.json",
    "theory230-lean-build-receipt.json", "theory230-lean-declarations.json",
)


def reconstruct_group(groupoid):
    table = groupoid["multiplication_table"]
    inverses = groupoid["inverse_table"]
    identity = groupoid["identity"]
    permutations = [tuple(row) for row in groupoid["apartment_permutations"]]
    compose = lambda p, q: tuple(p[q[i]] for i in range(len(q)))
    return {
        "order": len(table),
        "associativity_failures": sum(table[table[a][b]][c] != table[a][table[b][c]]
                                      for a in range(32) for b in range(32) for c in range(32)),
        "inverse_failures": sum(table[g][inverses[g]] != identity or table[inverses[g]][g] != identity
                                for g in range(32)),
        "action_failures": sum(compose(permutations[a], permutations[b]) != permutations[table[a][b]]
                               for a in range(32) for b in range(32)),
        "kernel": [i for i, p in enumerate(permutations) if p == tuple(range(8))],
    }


def build(write=False):
    loaded = {path: load(path) for path in OUTPUTS}
    hodge_panel, hodge = rebuild_hodge(False)
    native_panel, native = rebuild_native(False)
    categorical_panel, categorical = rebuild_categorical(False)

    db = loaded["theory230-db-transgression.json"]["dual_number_exact_control"]
    b2 = db["b2"]; detector = db["Euler_detector"]
    detector_boundary = [sum(detector[i] * b2[i][j] for i in range(2)) for j in range(2)]
    omega_rank_jump = rank_q(b2) < rank_q([b2[0] + [1], b2[1] + [0]])

    groupoid = loaded["theory230-inertial-weil.json"]["LinkRestrictionWithNormalizerIsotropy"]["action_groupoid"]
    group_reconstruction = reconstruct_group(groupoid)
    quotient = observer_relative_quotient(groupoid)
    stored_quotient = loaded["theory230-inertial-weil.json"]["LinkRestrictionWithNormalizerIsotropy"]["observer_relative_minimum"]

    adjudication = loaded["theory230-adjudication.json"]
    halo = loaded["theory230-halo.json"]
    formal = loaded["theory230-lean-build-receipt.json"]
    result = seal({
        "schema": "Theory230-independent-reconstruction-v1",
        "output_digests": {path: value["digest"] for path, value in loaded.items()},
        "DB_control": {"boundary_rank": rank_q(b2),
                       "detector_on_boundaries": detector_boundary,
                       "omega_rank_jump": omega_rank_jump},
        "recomputed_hodge_digest": hodge["digest"],
        "recomputed_native_digest": native["digest"],
        "recomputed_categorical_digest": categorical["digest"],
        "group_reconstruction": group_reconstruction,
        "observer_quotient_reconstruction": quotient,
        "adjudication_partition": adjudication["summary"],
        "halo_summary": halo["summary"],
        "formal_profile": {key: formal[key] for key in
                           ("declaration_count", "theorem_count", "unexpected_axioms")},
        "reconstruction_policy": "finite outputs are recomputed from definitions or raw stored group tables; source theorems are checked only for pin and scope",
    })
    checks = {
        "all_outputs_digest_valid": all(valid_digest(value) for value in loaded.values()),
        "fast_hodge_reconstruction_exact": hodge_panel["failures"] == 0 and hodge["digest"] == loaded["theory230-hodge-defect.json"]["digest"],
        "fast_native_reconstruction_exact": native_panel["failures"] == 0 and native["digest"] == loaded["theory230-native-repairs.json"]["digest"],
        "fast_categorical_reconstruction_exact": categorical_panel["failures"] == 0 and categorical["digest"] == loaded["theory230-categorical-repair.json"]["digest"],
        "DB_detector_reconstructed": rank_q(b2) == 1 and detector_boundary == [0, 0] and omega_rank_jump,
        "group_table_independently_valid": group_reconstruction["order"] == 32 and group_reconstruction["associativity_failures"] == group_reconstruction["inverse_failures"] == 0,
        "group_action_independently_valid": group_reconstruction["action_failures"] == 0 and len(group_reconstruction["kernel"]) == 4,
        "observer_quotient_reconstructed": quotient == stored_quotient and quotient["quotient_order"] == 16,
        "all_candidates_adjudicated": adjudication["summary"]["search_candidates"] == 33,
        "halo_zero_discharges": halo["summary"]["hard_discharges"] == 0,
        "formal_has_no_unexpected_axioms": formal["unexpected_axioms"] == [] and formal["theorem_count"] >= 20,
    }
    panel = finalize_panel({"schema": "Theory230-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-independent-reconstruction.json", result)
        write_json(ROOT / "theory230-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "group": result["group_reconstruction"],
                      "formal": result["formal_profile"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
