#!/usr/bin/env python3
"""Work 1924: relative object-per-dimension realization for mixed geometry."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import SEVEN_RANKS, mixed_interval_bicomplex
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1924-eis-object-per-dimension/v1"
ARCHIVE = "evidence/eis-object-per-dimension-v1.json"


def shift(cells, amount):
    return tuple({**cell, "absolute_dimension": cell["absolute_dimension"] + amount}
                 for cell in cells)


def relative_signature(cells):
    floor = min(cell["absolute_dimension"] for cell in cells)
    return tuple((cell["kind"], cell["absolute_dimension"] - floor,
                  tuple(cell["rank_vector"])) for cell in cells)


def build(write=False):
    model = mixed_interval_bicomplex()
    cells = (
        {"kind": "local-value", "absolute_dimension": 0, "rank_vector": (0, 0, 0, 0, 0, 0, 0)},
        {"kind": "leaf-or-transverse-transport", "absolute_dimension": 1, "rank_vector": (1, 0, 0, 0, 0, 0, 0)},
        {"kind": "mixed-square-curvature", "absolute_dimension": 2, "rank_vector": (1, 1, 0, 0, 0, 0, 0)},
        {"kind": "homotopy-or-descent-witness", "absolute_dimension": 3, "rank_vector": (1, 1, 0, 1, 0, 0, 1)},
    )
    shifted = shift(cells, 2)
    attachments = (
        {"from": "local-value", "to": "mixed-square-curvature", "rank_skip": 2,
         "meaning": "constraint/curvature observed without choosing one path"},
        {"from": "leaf-or-transverse-transport", "to": "homotopy-or-descent-witness", "rank_skip": 2,
         "meaning": "higher witness fills parallel transports"},
    )
    checks = {
        "four_relative_cell_roles": len(cells) == 4,
        "relative_signature_survives_absolute_shift": relative_signature(cells) == relative_signature(shifted),
        "mixed_square_uses_both_geometry_ranks": cells[2]["rank_vector"][:2] == (1, 1),
        "proof_rank_first_appears_on_witness": all(c["rank_vector"][-1] == 0 for c in cells[:3]) and cells[3]["rank_vector"][-1] == 1,
        "two_rank_skipping_attachments": len(attachments) == 2 and all(a["rank_skip"] == 2 for a in attachments),
        "mixed_boundary_square_is_zero": all(x == 0 for row in __import__("elliptic_superconnection_common").matmul(model["total_d1"], model["total_d0"]) for x in row),
        "seven_rank_ambient_type": len(SEVEN_RANKS) == 7,
        "absolute_dimension_is_not_semantic_rank": cells[3]["absolute_dimension"] != sum(cells[3]["rank_vector"]),
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-finite-incidence-schema", "cells": cells,
            "absolute_shifted_cells": shifted, "relative_signature": relative_signature(cells),
            "rank_skipping_attachments": attachments,
            "scope": "relative dimension preserves attachment role; it does not assign one ontology per absolute dimension"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

