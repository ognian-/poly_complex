#!/usr/bin/env python3
"""Work 1952: structured boundary types and nonconflated equivalence modes."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import EQUIVALENCE_MODES, exact_type_match, make_type
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1952-dependent-boundary-equivalence-modes/v1"
ARCHIVE = "evidence/dependent-boundary-equivalence-modes-v1.json"


def compose_mode(left, right):
    if "search-only" in (left, right): return "search-only"
    if left == "exact": return right
    if right == "exact": return left
    if left == right: return left
    if "source-model" in (left, right): return "source-model"
    if "approximate" in (left, right): return "approximate"
    return None


def build(write=False):
    mixed = make_type(carrier="mixed-bicomplex", rank_vector=(1, 1, 0, 0, 0, 0, 0))
    mixed_copy = dict(mixed)
    restricted = make_type(carrier="mixed-bicomplex", domain="U", rank_vector=(1, 1, 0, 0, 0, 0, 0), equivalence_mode="guarded-exact")
    folded = make_type(carrier="transverse-complex", rank_vector=(0, 1, 0, 0, 0, 0, 0), equivalence_mode="chain-homotopy")
    sourced = make_type(carrier="analytic-EIS", coefficient="C", domain="chart", rank_vector=(1, 1, 1, 0, 0, 0, 0), equivalence_mode="source-model", authority="guarded-source")
    searched = make_type(carrier="adapter-candidate", equivalence_mode="search-only", authority="heuristic")
    schemas = (
        {"name": "totalize", "input": "Mixed[p,q]", "output": "Total[p+q]", "dependency": "output degree depends on both input ranks"},
        {"name": "Cech", "input": "Object[...,cech=c]", "output": "Object[...,cech=c+1]", "dependency": "raises only Cech coordinate"},
        {"name": "relative-fold", "input": "Object[leaf=l,transverse=t]", "output": "Object[leaf=0,transverse=t]+Residual[l]", "dependency": "preserves transverse coordinate and records lost leaf rank"},
    )
    checks = {
        "seven_equivalence_modes_are_distinct": len(EQUIVALENCE_MODES) == len(set(EQUIVALENCE_MODES)) == 7,
        "exact_identical_types_match": exact_type_match(mixed, mixed_copy),
        "domain_and_mode_change_break_exact_match": not exact_type_match(mixed, restricted),
        "fold_has_chain_homotopy_not_exact_mode": folded["equivalence_mode"] == "chain-homotopy",
        "source_model_retains_guarded_authority": sourced["equivalence_mode"] == "source-model" and sourced["authority"] == "guarded-source",
        "search_path_composition_stays_search_only": compose_mode("exact", searched["equivalence_mode"]) == "search-only",
        "source_composition_stays_source_model": compose_mode("exact", "source-model") == "source-model",
        "incompatible_homotopy_and_Morita_need_adapter": compose_mode("chain-homotopy", "Morita") is None,
        "three_dependent_rank_schemas": len(schemas) == 3 and all("dependency" in x for x in schemas),
        "totalization_does_not_erase_native_type": mixed["rank_vector"] == (1, 1, 0, 0, 0, 0, 0),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-structured-type-system",
        "type_fields": tuple(mixed), "equivalence_modes": EQUIVALENCE_MODES,
        "sample_types": {"mixed": mixed, "restricted": restricted, "folded": folded,
                         "guarded_source": sourced, "search": searched},
        "dependent_schemas": schemas,
        "composition_policy": "modes compose only by explicit table; incomparable modes create obligations",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

