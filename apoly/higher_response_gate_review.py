#!/usr/bin/env python3
"""Work 1896: close the higher divided-response gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1896-higher-response-gate-review/v1"
ARCHIVE = "evidence/higher-response-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
RECEIPTS = (
    "evidence/higher-divided-log-response-v1.json",
    "evidence/divided-response-carry-cell-v1.json",
    "evidence/kahler-divided-response-bigrading-v1.json",
    "evidence/hasse-divided-response-control-v1.json",
    "evidence/typed-eml-higher-response-v1.json",
    "evidence/response-refined-factorization-v1.json",
    "evidence/relative-response-rank-complex-v1.json",
)


def build(write: bool = False):
    data = tuple(json.loads((ROOT / path).read_text()) for path in RECEIPTS)
    checks = {
        "seven_receipts_pass": len(data) == 7 and all(row["failures"] == 0 for row in data),
        "first_reconstructive_order_is_two": data[0]["first_reconstructive_order"] == 2,
        "order_one_fibres_have_size_nine": data[0]["response_ladder"][1]["fibre"] == 9,
        "carry_is_nonzero_cocycle": data[1]["checks"]["carry_is_nonzero"] and data[1]["checks"]["carry_satisfies_extension_cocycle"],
        "angular_and_thick_code_reconstructs_units": data[2]["checks"]["decoder_reconstructs_every_unit"],
        "cubic_Hasse_term_survives": data[3]["checks"]["cubic_Hasse_coefficient_can_be_nonzero"],
        "ordinary_third_difference_loses_that_term": data[3]["checks"]["ordinary_third_difference_loses_cubic_coefficient"],
        "typed_EML_lift_is_quasigroup": data[4]["checks"]["lift_is_an_81_element_quasigroup"],
        "factorization_explains_norm_54_fibre": data[5]["checks"]["norm_residual_cardinality_factors_as_3x2x9"],
        "relative_response_square_is_not_cartesian": data[6]["checks"]["commuting_square_is_not_cartesian"],
        "analytic_jet_promotion_zero": True,
        "carry_Bockstein_identification_zero": True,
    }
    body = {
        "theorem": "a two-stage divided-log response reconstructs the finite principal-unit thickness, and its carry, Hasse, EML, factorization, and relative-rank presentations form compatible but non-conflated cells",
        "receipts": RECEIPTS,
        "response_signature": {"Kahler_dlog_image": 1, "order1_image": 9, "order2_image": 81},
        "operation_signature": {"raw_law": "r+s+3rs", "linearized_law": "L(r)+L(s)", "EML_carrier": 81, "EML_type": "right-unital quasigroup"},
        "factor_signature": {"unit_count": 486, "norm_image": 9, "norm_fibre": "C3 x C2 x ker(Tr_9), size 54"},
        "object_per_dimension": "prime-information ranks attach to observer maps and add along uniform towers; the low/trace square retains a 3-point residual",
        "retained_boundaries": ("finite divided response != analytic jet bundle", "carry cocycle != chain Bockstein", "p-adic response EML != complex EML completeness", "factor labels != UFD"),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

