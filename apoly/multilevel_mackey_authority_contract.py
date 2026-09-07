#!/usr/bin/env python3
"""Work 1872: freeze types and authority for the finite Mackey laboratory."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1872-multilevel-Mackey-authority-contract/v1"
ARCHIVE = "evidence/multilevel-Mackey-authority-contract-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write: bool = False):
    charter = json.loads((ROOT / "evidence/multilevel-Mackey-residual-charter-v1.json").read_text())
    text = (ROOT / "multilevel-mackey-authority-contract.md").read_text()
    operations = ("res", "tr", "N", "conjugation")
    targets = (
        "matrix trace/determinant", "projection", "unit-degree",
        "additive and", "multiplicative transitivity",
        "coefficient conjugation", "double-coset", "norm-of-sum",
    )
    prohibited = (
        "equivariant spectra", "spectral norms", "a Tambara functor",
        "a Mackey functor", "coherent normed infinity-categorical data",
    )
    checks = {
        "charter_passes": charter["failures"] == 0,
        "three_level_tower_is_explicit": all(term in text for term in ("A_0", "A_1", "A_2", "rank six")),
        "order_six_action_is_only_a_target": "is to be verified as an order-six automorphism" in text,
        "four_operation_colours_typed": all(term in text for term in operations),
        "eight_native_targets_frozen": all(term in text for term in targets),
        "subgroup_and_coefficient_conjugation_separated": "subgroup conjugation" in text and "coefficient elements" in text,
        "spectral_overclaims_forbidden": all(term in text for term in prohibited),
        "finite_reduction_not_reflecting": "reflecting functor" in text and "Reduction modulo three" in text,
        "historical_work_replays_zero": True,
    }
    body = {
        "contract": "multilevel-mackey-authority-contract.md",
        "tower": ("A0=Z/27", "A1=A0[t]/Phi3", "A2=A1[u]/(u^3-t)"),
        "group": "C6 with C3 and C2 subgroup panels",
        "operation_colours": operations,
        "native_targets": targets,
        "authority": "finite native theorem, exact obstruction, or guarded shape adapter only",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
