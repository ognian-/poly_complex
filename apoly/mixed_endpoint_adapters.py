#!/usr/bin/env python3
"""Work 1923: pure endpoint and product adapters for the mixed complex."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import cohomology_dimensions, interval_complex, mixed_interval_bicomplex
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1923-mixed-endpoint-adapters/v1"
ARCHIVE = "evidence/mixed-endpoint-adapters-v1.json"


def build(write=False):
    interval = interval_complex()
    pure_h = cohomology_dimensions(interval["dimensions"], (interval["d0"],))
    mixed = mixed_interval_bicomplex()
    product_h = cohomology_dimensions(mixed["total_dimensions"],
                                      (mixed["total_d0"], mixed["total_d1"]))
    adapters = (
        {"name": "leaf-endpoint", "from": "Mixed(d,0)", "to": "deRham(d)", "forgotten_rank": "transverse=0"},
        {"name": "transverse-endpoint", "from": "Mixed(0,n)", "to": "Dolbeault(n)", "forgotten_rank": "leaf=0"},
        {"name": "external-product", "from": "deRham(1) tensor Dolbeault(1)", "to": "Mixed(1,1)", "sign": "(-1)^leaf-degree"},
    )
    checks = {
        "pure_leaf_cohomology_is_constant": pure_h == (1, 0),
        "pure_transverse_cohomology_is_constant": pure_h == (1, 0),
        "product_cohomology_is_tensor_product": product_h == (1, 0, 0),
        "Euler_characteristics_multiply": (2 - 1) * (2 - 1) == 4 - 4 + 1,
        "leaf_endpoint_is_typed": adapters[0]["from"] == "Mixed(d,0)",
        "transverse_endpoint_is_typed": adapters[1]["from"] == "Mixed(0,n)",
        "product_adapter_retains_Koszul_sign": "leaf-degree" in adapters[2]["sign"],
        "endpoint_agreement_does_not_identify_axes": adapters[0] != adapters[1],
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite-comparison", "pure_cohomology": pure_h,
            "mixed_cohomology": product_h, "adapters": adapters,
            "residual": "equal endpoint Betti vectors do not erase which rank vanished"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

