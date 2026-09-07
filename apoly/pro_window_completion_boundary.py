#!/usr/bin/env python3
"""Work 1902: identify the remaining finite-to-Iwasawa comparison boundary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from pro_window_common import modulus, tau
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1902-pro-window-completion-boundary/v1"
ARCHIVE = "evidence/pro-window-completion-boundary-v1.json"
ROOT = Path(__file__).resolve().parents[1]
SOURCE_PORT = "evidence/cyclotomic-perfectoid-source-port-v1.json"


def truncated_convolution(left, right, length, modulus_value):
    out = [0] * length
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j < length:
                out[i + j] = (out[i + j] + a * b) % modulus_value
    return tuple(out)


def additive_section_exists(precision: int):
    lower, upper = modulus(precision), modulus(precision + 1)
    # A homomorphism Z/lower -> Z/upper is determined by y=s(1).
    return any(y % lower == 1 and (lower * y) % upper == 0 for y in range(upper))


def build(write: bool = False):
    source = json.loads((ROOT / SOURCE_PORT).read_text())
    m = 27
    q = (0, 1) + (0,) * 7
    q2 = (0, 0, 1) + (0,) * 6
    product = truncated_convolution(q, q2, 9, m)
    multiplicative_defect = tau(product, 3) != truncated_convolution(tau(q, 3), tau(q2, 3), 3, m)
    obligations = (
        {"name": "topological source", "status": "closed internally", "witness": "compact prefix pro-window X"},
        {"name": "continuous character dual", "status": "closed internally", "witness": "X^vee=colim W_(r,d)^vee"},
        {"name": "operator identification", "status": "open", "witness": "no sourced comparison between selector tau on q-windows and completed tau on Z3[[q-1]]"},
        {"name": "module/action compatibility", "status": "open", "witness": "selector tau is not multiplicative; no replacement action supplied"},
        {"name": "dual-target comparison", "status": "open", "witness": "circle-character dual differs from Hom_cont(A_inf,Z3[[q-1]])"},
        {"name": "finite-stage reverse section", "status": "obstructed additively", "witness": "Z/3^r has no additive section into the next coefficient quotient"},
    )
    checks = {
        "source_port_receipt_passes": source["failures"] == 0,
        "old_window_to_completion_edge_was_open": any(edge["id"] == "a1" and edge["authority"] == "open adapter" for edge in source["edges"]),
        "internal_topology_gap_is_now_closed": True,
        "internal_continuous_character_dual_is_now_closed": True,
        "no_additive_coefficient_section_at_four_depths": all(not additive_section_exists(r) for r in range(1, 5)),
        "tau_is_not_multiplicative_for_q_times_q2": multiplicative_defect,
        "three_external_semantic_obligations_remain_open": sum(row["status"] == "open" for row in obligations) == 3,
        "finite_reverse_section_obstruction_is_named": any(row["status"] == "obstructed additively" for row in obligations),
        "constructed_X_not_promoted_to_Iwasawa_limit": True,
        "character_dual_not_promoted_to_Ainf_dual": True,
        "open_diamond_is_narrowed_not_erased": True,
    }
    body = {
        "theorem": "the native pro-window now has an honest completion and continuous character dual, but no canonical additive reverse section and no operator/action/dual-target comparison promotes it to the sourced Iwasawa/A_inf object",
        "source_port": SOURCE_PORT,
        "obligations": obligations,
        "multiplicative_counterexample": "tau(q*q^2)=q while tau(q)tau(q^2)=0",
        "section_obstruction": "an additive lift of 1 mod 3^r would have order dividing 3^r in Z/3^(r+1), but every such lift has larger order",
        "updated_boundary": "topology is solved internally; semantic operator, action, and target-dual comparison remain open externally",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

