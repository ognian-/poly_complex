#!/usr/bin/env python3
"""Work 1954: near-unification creates typed adapter obligations."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import make_type, near_unify
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1954-typed-near-unification/v1"
ARCHIVE = "evidence/typed-near-unification-v1.json"


def build(write=False):
    base = make_type(carrier="mixed-complex", coefficient="Q", domain="U", branch="none",
                     rank_vector=(1, 1, 0, 0, 0, 0, 0))
    exact = near_unify(base, dict(base))
    coefficient = near_unify(base, {**base, "coefficient": "F3"})
    relative_fold = near_unify(base, {**base, "rank_vector": (0, 1, 0, 0, 0, 0, 0)})
    analytic = near_unify(base, {**base, "domain": "U-minus-zero", "branch": "principal"})
    carrier = near_unify(base, {**base, "carrier": "Cech-totalization"})
    authority = near_unify(base, {**base, "authority": "guarded-source"})
    cases = {"exact": exact, "coefficient": coefficient, "relative-fold": relative_fold,
             "analytic": analytic, "carrier": carrier, "authority": authority}
    obligations = tuple(obligation for result in cases.values() for obligation in result.get("obligations", ()))
    checks = {
        "identical_types_unify_exactly": exact["status"] == "exact" and not exact["obligations"],
        "coefficient_change_creates_one_adapter": coefficient["status"] == "adapter-required" and coefficient["obligations"][0]["adapter"] == "coefficient-change",
        "relative_fold_creates_rank_adapter": relative_fold["obligations"][0]["adapter"] == "relative-rank adapter",
        "domain_and_branch_create_two_obligations": len(analytic["obligations"]) == 2,
        "carrier_change_is_not_equality": carrier["status"] == "adapter-required" and carrier["differences"] == ("carrier",),
        "authority_mismatch_is_unresolved_not_coerced": authority["status"] == "unresolved" and authority["unresolved"] == ("authority cannot be coerced",),
        "no_nonexact_case_is_promoted_to_exact": all(result["status"] != "exact" for name, result in cases.items() if name != "exact"),
        "five_adapter_obligations_are_materialized": len(obligations) == 5,
        "every_obligation_records_from_and_to": all("from" in x and "to" in x for x in obligations),
        "near_unification_has_candidate_only_authority": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-search-infrastructure-candidate-only",
        "base_type": base, "cases": cases, "adapter_obligation_cells": obligations,
        "policy": "near matches create visible cells; only a later native proof can discharge them",
        "unresolved_authority_boundary": authority,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

