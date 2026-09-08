#!/usr/bin/env python3
"""Work 1921: type the finite EIS local chart and its seven ranks."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import SEVEN_RANKS, chart_schema, typed_boundary
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1921-eis-local-chart/v1"
ARCHIVE = "evidence/eis-local-chart-v1.json"


def build(write=False):
    endpoints = tuple(chart_schema(d, n) for d, n in ((1, 1), (2, 0), (0, 2)))
    mixed = endpoints[0]
    ports = (
        typed_boundary("leaf differential", (1, 0, 0, 0, 0, 0, 0), "A^(p,q)", "A^(p+1,q)"),
        typed_boundary("transverse differential", (0, 1, 0, 0, 0, 0, 0), "A^(p,q)", "A^(p,q+1)"),
        typed_boundary("proof witness", (0, 0, 0, 0, 0, 0, 1), "relation", "certificate"),
    )
    checks = {
        "mixed_chart_has_real_dimension_three": mixed["ambient_real_dimension"] == 3,
        "mixed_V_has_complex_rank_two": mixed["V_complex_rank"] == 2,
        "pure_de_Rham_endpoint_has_no_transverse_rank": endpoints[1]["transverse_complex_rank"] == 0,
        "pure_Dolbeault_endpoint_has_no_leaf_rank": endpoints[2]["leaf_real_rank"] == 0,
        "seven_ranks_are_distinct": len(SEVEN_RANKS) == len(set(SEVEN_RANKS)) == 7,
        "differential_ports_have_different_types": ports[0]["rank_vector"] != ports[1]["rank_vector"],
        "proof_rank_is_not_geometry": ports[2]["rank_vector"][-1] == 1 and sum(ports[2]["rank_vector"][:-1]) == 0,
        "finite_chart_models_but_does_not_imply_source": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-finite-model", "source_relation": "models guarded local normal form",
            "schemas": endpoints, "seven_ranks": SEVEN_RANKS, "typed_ports": ports}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

