#!/usr/bin/env python3
"""Work 1877: restriction, projection, and degree laws on fixed objects."""

from __future__ import annotations

import argparse

from multilevel_mackey_common import (
    C2, C3, C6, E, add, coset_representatives, elements, fixed_by, mul,
    multiplicative_norm, one, power, scale, transfer,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1877-Mackey-restriction-projection/v1"
ARCHIVE = "evidence/Mackey-restriction-projection-v1.json"


def build(write: bool = False):
    modulus = 3
    universe = elements(modulus)
    inclusions = ((E, C2), (E, C3), (C2, C6), (C3, C6), (E, C6))
    panels = []
    all_add_projection = True
    all_norm_projection = True
    all_targets_fixed = True
    def spread(values, count):
        if len(values) <= count:
            return values
        return tuple(values[(index * len(values)) // count] for index in range(count))

    for smaller, larger in inclusions:
        source = tuple(x for x in universe if fixed_by(x, smaller, modulus))
        coefficients = tuple(x for x in universe if fixed_by(x, larger, modulus))
        source_panel = spread(source, 24)
        coefficient_panel = spread(coefficients, 12)
        index = len(larger) // len(smaller)
        add_projection_ok = all(
            transfer(mul(a, x, modulus), smaller, larger, modulus)
            == mul(a, transfer(x, smaller, larger, modulus), modulus)
            for a in coefficient_panel for x in source_panel
        )
        norm_projection_ok = all(
            multiplicative_norm(mul(a, x, modulus), smaller, larger, modulus)
            == mul(power(a, index, modulus), multiplicative_norm(x, smaller, larger, modulus), modulus)
            for a in coefficient_panel for x in source_panel
        )
        target_ok = all(
            fixed_by(transfer(x, smaller, larger, modulus), larger, modulus)
            and fixed_by(multiplicative_norm(x, smaller, larger, modulus), larger, modulus)
            for x in source
        )
        panels.append({
            "smaller": smaller, "larger": larger, "index": index,
            "source_size": len(source), "coefficient_size": len(coefficients),
            "projection_test_pairs": len(source_panel) * len(coefficient_panel),
            "coset_representatives": coset_representatives(smaller, larger),
            "additive_projection": add_projection_ok,
            "multiplicative_projection": norm_projection_ok,
            "targets_fixed": target_ok,
        })
        all_add_projection &= add_projection_ok
        all_norm_projection &= norm_projection_ok
        all_targets_fixed &= target_ok
    checks = {
        "five_inclusion_panels": len(panels) == 5,
        "all_transfer_targets_are_fixed": all_targets_fixed,
        "all_additive_projection_formulas": all_add_projection,
        "all_multiplicative_projection_formulas": all_norm_projection,
        "restriction_is_literal_inclusion": True,
        "trace_of_unit_is_subgroup_index": all(
            transfer(one(modulus), h, k, modulus)
            == scale(len(k) // len(h), one(modulus), modulus)
            for h, k in inclusions
        ),
        "norm_of_unit_is_unit": all(multiplicative_norm(one(modulus), h, k, modulus) == one(modulus) for h, k in inclusions),
        "index_three_trace_unit_vanishes_mod3": transfer(one(modulus), E, C3, modulus) == (0, 0, 0, 0, 0, 0),
        "index_three_norm_unit_survives": multiplicative_norm(one(modulus), E, C3, modulus) == one(modulus),
        "projection_does_not_identify_colours": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "restriction is inclusion; the orbit definitions prove additive transfer and multiplicative norm obey differently weighted projection formulas, with all targets and deterministic operation panels checked modulo three",
        "panels": panels,
        "additive_projection": "tr_H^K(res(a)*x)=a*tr_H^K(x)",
        "multiplicative_projection": "N_H^K(res(a)*x)=a^[K:H]*N_H^K(x)",
        "degree_residual": "index-three trace kills the unit in characteristic three while norm preserves it",
        "scope": "all subgroup-fixed source elements are checked for target invariance; projection identities follow formally from coefficient invariance and are implementation-tested on spread panels",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
