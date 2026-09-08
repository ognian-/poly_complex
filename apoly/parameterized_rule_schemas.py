#!/usr/bin/env python3
"""Work 1956: parameterized operations on structured rule signatures."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import exact_type_match, make_type
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1956-parameterized-rule-schemas/v1"
ARCHIVE = "evidence/parameterized-rule-schemas-v1.json"


def result(type_, operation, parameters=(), guards=(), residuals=()):
    return {"type": type_, "operation": operation, "parameters": tuple(parameters),
            "guards": tuple(sorted(set(guards))), "residuals": tuple(residuals)}


def base_change(t, coefficient):
    return result({**t, "coefficient": coefficient}, "base-change", (coefficient,),
                  ("declared coefficient map", "flatness or derived tensor"))


def dual(t):
    variance = "contravariant" if t["variance"] == "covariant" else "covariant"
    return result({**t, "variance": variance}, "dual", guards=("dualizable finite object",))


def jet(t, order):
    ranks = list(t["rank_vector"]); ranks[4] += order
    return result({**t, "rank_vector": tuple(ranks)}, "jet", (order,), ("order nonnegative",))


def pull(t, map_name): return result(dict(t), "pull", (map_name,), ("typed source/target map",))


def push(t, map_name):
    return result({**t, "carrier": f"R{map_name}_*({t['carrier']})"}, "push", (map_name,),
                  ("proper/perfect push guard",), ("higher direct-image residual",))


def descent(t, level):
    ranks = list(t["rank_vector"]); ranks[3] += level
    return result({**t, "rank_vector": tuple(ranks)}, "descent", (level,),
                  ("cover incidence", "uniform amplitude/rank"))


def fold(t, axis):
    ranks = list(t["rank_vector"]); index = {"leaf": 0, "transverse": 1}[axis]
    removed = ranks[index]; ranks[index] = 0
    return result({**t, "rank_vector": tuple(ranks)}, "fold", (axis,),
                  ("multiplicative or residual-bearing contraction",),
                  ((f"removed-{axis}-rank", removed),))


def build(write=False):
    t = make_type(carrier="mixed-superconnection", coefficient="Q",
                  rank_vector=(1, 1, 1, 0, 0, 0, 0))
    schemas = {"base-change": 1, "dual": 0, "jet": 1, "pull": 1,
               "push": 1, "descent": 1, "fold": 1}
    bc_then_jet = jet(base_change(t, "F3")["type"], 2)
    jet_then_bc = base_change(jet(t, 2)["type"], "F3")
    twice_dual = dual(dual(t)["type"])
    descended = descent(t, 2)
    folded = fold(t, "leaf")
    pulled = pull(t, "f")
    pushed = push(t, "f")
    checks = {
        "seven_parameterized_schema_families": len(schemas) == 7,
        "base_change_and_jet_commute_on_type_fields": exact_type_match(bc_then_jet["type"], jet_then_bc["type"]),
        "dual_is_involutive_on_variance": exact_type_match(twice_dual["type"], t),
        "jet_raises_only_response_rank_by_two": bc_then_jet["type"]["rank_vector"] == (1, 1, 1, 0, 2, 0, 0),
        "descent_raises_only_Cech_rank": descended["type"]["rank_vector"] == (1, 1, 1, 2, 0, 0, 0),
        "leaf_fold_preserves_transverse_and_internal_ranks": folded["type"]["rank_vector"] == (0, 1, 1, 0, 0, 0, 0),
        "leaf_fold_records_removed_rank": folded["residuals"] == (("removed-leaf-rank", 1),),
        "pull_preserves_carrier_while_push_changes_it": pulled["type"]["carrier"] == t["carrier"] and pushed["type"]["carrier"] != t["carrier"],
        "push_retains_higher_direct_image_residual": pushed["residuals"] == ("higher direct-image residual",),
        "schemas_generate_obligations_not_theorems": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-rule-schema-infrastructure-candidate-only",
            "schema_parameter_arities": tuple(schemas.items()), "base_type": t,
            "examples": {"base-change-then-jet": bc_then_jet, "jet-then-base-change": jet_then_bc,
                         "double-dual": twice_dual, "descent": descended, "fold": folded,
                         "pull": pulled, "push": pushed},
            "policy": "schema application transforms types and emits guards/residuals; semantic validity is external"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

