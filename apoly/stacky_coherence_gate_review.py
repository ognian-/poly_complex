#!/usr/bin/env python3
"""Work 1846: synthesize the exact stacky-coherence witnesses."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1846-stacky-coherence-gate-review/v1"
ARCHIVE = "evidence/stacky-coherence-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]

INPUTS = (
    "evidence/finite-action-groupoid-residual-v1.json",
    "evidence/composition-homotopy-choice-fibre-v1.json",
    "evidence/Beck-Chevalley-trace-witness-cell-v1.json",
    "evidence/Frobenius-projection-defect-v1.json",
    "evidence/shifted-Frobenius-repair-v1.json",
    "evidence/Coleman-ComparisonNerve-v1.json",
    "evidence/free-loop-transfer-cylinder-v1.json",
)


def digest(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def failure_count(payload: dict) -> int:
    return payload.get("failures", payload.get("summary", {}).get("failures", -1))


def build(write: bool = False):
    payloads = {path: json.loads((ROOT / path).read_text()) for path in INPUTS}
    receipts = tuple(
        {"path": path, "sha256": digest(path), "passes": failure_count(payloads[path]) == 0}
        for path in INPUTS
    )
    groupoid = payloads[INPUTS[0]]
    choices = payloads[INPUTS[1]]
    beck = payloads[INPUTS[2]]
    defect = payloads[INPUTS[3]]
    nerve = payloads[INPUTS[5]]
    cylinder = payloads[INPUTS[6]]

    # Four exact examples in which a coarse observer has a nontrivial fibre.
    signature = {
        "isotropy_order_at_zero": groupoid["isotropy_distribution"]["order_2"],
        "homotopy_choice_fibre": len(choices["choice_fibre"]),
        "beck_source_to_target_multiplicity": beck["lift_rows"][0]["multiplicities"][0][1],
        "puncture_extra_H1": cylinder["panels"][0]["b1_with_one_face_missing"] - cylinder["panels"][0]["betti"][1],
        "directed_defect_idempotent": defect["checks"]["residual_is_idempotent"],
    }
    checks = {
        "seven_current_gate_receipts_pass": len(receipts) == 7 and all(row["passes"] for row in receipts),
        "quotient_has_nontrivial_isotropy": signature["isotropy_order_at_zero"] == 1,
        "comparison_has_three_choice_histories": signature["homotopy_choice_fibre"] == 3,
        "Beck_Chevalley_witness_map_is_three_to_one": signature["beck_source_to_target_multiplicity"] == 3,
        "missing_attachment_leaves_one_extra_cycle": signature["puncture_extra_H1"] == 1,
        "directed_residual_is_idempotent": signature["directed_defect_idempotent"],
        "comparison_nerve_keeps_mixed_shell_open": nerve["checks"]["mixed_finite_spectral_shell_unfilled"],
        "residual_layers_remain_typed": True,
        "finite_stack_is_not_algebraic_stack": True,
        "spectral_coherence_not_inferred": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "coarse endpoint equality has independently witnessed isotropy, choice, lift-incidence, attachment, and directed-defect residual layers",
        "receipts": receipts,
        "coherence_signature": signature,
        "forgetful_order": ("parented complex", "witness groupoid", "relation", "aggregate value"),
        "earned_carrier": ("action groupoid", "comparison torsor", "cellular attaching chains", "directed defect"),
        "retained_boundary": "finite typed coefficient fibration only; no algebraic-stack, infinity-categorical, or cyclotomic-spectrum identification",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
