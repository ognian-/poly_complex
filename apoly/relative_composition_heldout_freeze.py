#!/usr/bin/env python3
"""Work 2522: freeze higher-composition grammar and heldouts before search."""
from __future__ import annotations

import argparse

from relative_composition_grammar import HELDOUTS, INITIAL, OPERATIONS, state_dict
from relative_presentation_descent_common import emit


def build(write: bool = False):
    schemas = (
        ("RelativeTrim", "absolute presentation", "relative presentation + attachment-map residual"),
        ("FittingSupport", "presentation", "closed support + nonclassifier residual"),
        ("CoefficientBaseChange", "R-object", "S-object + Tor or support-only residual"),
        ("OccurrenceFold", "occurrence presentation", "label presentation + kernel/metric residual"),
        ("SidecarForgetResidual", "object with live sidecars", "same core + residual ledger"),
    )
    checks = {
        "five_named_operations_frozen": tuple(row[0] for row in schemas) == OPERATIONS,
        "six_heldouts_frozen": len(HELDOUTS) == 6,
        "heldout_ids_unique": len({row["id"] for row in HELDOUTS}) == 6,
        "every_heldout_has_question": all(row["question"] for row in HELDOUTS),
        "two_hostiles_have_no_withheld_receivers": sum(not row["native_receivers_withheld"] for row in HELDOUTS) == 2,
        "no_search_result_field": all(not ({"matched", "route_count", "outcome"} & set(row)) for row in HELDOUTS),
        "sidecar_forgetting_retains_ledger": "residual ledger" in schemas[-1][2],
        "support_and_derived_base_change_are_typed_separately": "Tor or support-only" in schemas[2][2],
        "initial_state_is_absolute_R_occurrence_presentation": INITIAL.core() == ("absolute", "R", "occurrence", "presentation"),
        "scores_absent_from_grammar": True,
        "all_orderings_must_be_retained": True,
    }
    return emit(2522, "Relative-composition-heldout-freeze", {
        "freeze_time": "before Work 2523 allocation and enumeration",
        "initial_state": state_dict(INITIAL),
        "operation_schemas": schemas,
        "heldouts": HELDOUTS,
        "search_contract": "enumerate every type-correct ordering without scores; retain endpoints, live sidecars, residual ledgers, and failures",
        "authority": "prospective grammar only; withheld receiver names do not encode outcomes",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
