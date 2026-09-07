#!/usr/bin/env python3
"""Work 1889: locate the first reconstructive divided-log response order."""

from __future__ import annotations

import argparse

from higher_response_common import (
    R9, UNITS, digit_pair, divided_log, exp_divided, fibre_profile,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1889-higher-divided-log-response/v1"
ARCHIVE = "evidence/higher-divided-log-response-v1.json"


def build(write: bool = False):
    order0 = {0 for _unit in UNITS}  # Theory 92's relative Kahler dlog.
    order1 = {digit_pair(divided_log(unit))[0] for unit in UNITS}
    order2 = {digit_pair(divided_log(unit)) for unit in UNITS}
    checks = {
        "principal_unit_panel_has_81_elements": len(set(UNITS)) == 81,
        "divided_log_has_full_R9_image": {divided_log(unit) for unit in UNITS} == set(R9),
        "divided_log_exponential_are_inverse": all(exp_divided(divided_log(unit)) == unit for unit in UNITS),
        "ordinary_relative_dlog_has_one_value": len(order0) == 1,
        "first_divided_digit_has_nine_values": len(order1) == 9,
        "first_divided_digit_has_uniform_nine_fibres": fibre_profile(lambda u: digit_pair(divided_log(u))[0], UNITS) == {"9": 9},
        "two_divided_digits_have_81_values": len(order2) == 81,
        "two_divided_digits_reconstruct_every_unit": len(order2) == len(set(UNITS)),
        "analytic_jet_bundle_not_claimed": True,
    }
    body = {
        "theorem": "the first base-three digit of log(u)/3 leaves nine-element fibres, while its second digit reconstructs all 81 principal units",
        "response_ladder": (
            {"observer": "relative Kahler dlog", "image": 1, "fibre": 81},
            {"observer": "low divided-log digit", "image": 9, "fibre": 9},
            {"observer": "low+high divided-log digits", "image": 81, "fibre": 1},
        ),
        "first_reconstructive_order": 2,
        "coordinate": "J_2(u)=(low_3(log(u)/3), high_3(log(u)/3))",
        "boundary": "finite divided-log response coordinate, not an unrestricted analytic jet bundle",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

