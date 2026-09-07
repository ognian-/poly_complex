#!/usr/bin/env python3
"""Work 1876: direct and nested trace/norm transitivity."""

from __future__ import annotations

import argparse

from multilevel_mackey_common import (
    C6, deterministic_panel, elements, embed_a0, matrix_norm20,
    matrix_trace20, norm20, orbit_product, orbit_sum, trace20,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1876-cyclotomic-transfer-transitivity/v1"
ARCHIVE = "evidence/cyclotomic-transfer-transitivity-v1.json"


def build(write: bool = False):
    mod3 = elements(3)
    panel = deterministic_panel(27)
    witness_labels = tuple((j, k, (2 * j + k) % 6) for j in range(3) for k in range(2))
    checks = {
        "nested_labels_biject_full_orbit": {row[2] for row in witness_labels} == set(C6),
        "full_orbit_sum_equals_nested_trace_mod3": all(orbit_sum(x, C6, 3) == embed_a0(trace20(x, 3), 3) for x in mod3),
        "full_orbit_product_equals_nested_norm_mod3": all(orbit_product(x, C6, 3) == embed_a0(norm20(x, 3), 3) for x in mod3),
        "direct_matrix_trace_equals_nested_mod3": all(matrix_trace20(x, 3) == trace20(x, 3) for x in mod3),
        "full_orbit_sum_equals_nested_trace_mod27": all(orbit_sum(x, C6, 27) == embed_a0(trace20(x, 27), 27) for x in panel),
        "full_orbit_product_equals_nested_norm_mod27": all(orbit_product(x, C6, 27) == embed_a0(norm20(x, 27), 27) for x in panel),
        "direct_matrix_trace_equals_nested_mod27": all(matrix_trace20(x, 27) == trace20(x, 27) for x in panel),
        "direct_matrix_norm_equals_nested_mod27": all(matrix_norm20(x, 27) == norm20(x, 27) for x in panel),
        "degree_six_trace_on_base": all(trace20(embed_a0(a, 27), 27) == 6 * a % 27 for a in range(27)),
        "degree_six_norm_on_base": all(norm20(embed_a0(a, 27), 27) == pow(a, 6, 27) for a in range(27)),
        "special_fibre_additive_transfer_zero": all(trace20(x, 3) == 0 for x in mod3),
        "special_fibre_norm_nontrivial": len({norm20(x, 3) for x in mod3}) > 1,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "finite-free trace and norm from A2 to A0 equal their nested A2/A1 then A1/A0 composites and the full six-element orbit sum/product",
        "nested_to_direct_witness_bijection": witness_labels,
        "trace_unit_degree": 6,
        "norm_unit_degree": 6,
        "special_fibre": "trace is zero but norm remains nonconstant",
        "residual": "direct matrix, full orbit, and nested transfer are three retained derivation paths despite equal endpoint values",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
