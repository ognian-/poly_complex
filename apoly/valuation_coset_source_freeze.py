#!/usr/bin/env python3
"""Work 2218: freeze source claims and validate the common finite lab."""
from __future__ import annotations

import argparse
import hashlib
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    add, affine_class, clip_excess_vector, compose, constant, leading_support,
    mul, normalize_log_weights, power, reconstruct_ratios, scale,
    squared_distance, valuation, variables,
)

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2218-valuation-coset-source-freeze/v1"
ARCHIVE = "evidence/Valuation-coset-source-freeze-v1.json"
LEDGER = "valuation-coset-source-ledger.md"
CHARTER_SHA = "7099cdb433817b7d84340e8fd2621272a96962a28fa275be5f16c3b8238ba97c"


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    x, y = variables(2)
    one = constant(2, 1)
    f = (add(x, power(y, 2)), y)
    g = (add(one, scale(2, f[0]), scale(-1, f[1])), add(f[0], f[1]))
    p = add(power(x, 2), mul(x, y), one)
    q = add(x, scale(-1, y))
    cancel_left = add(x, y)
    cancel_right = add(scale(-1, x), scale(-1, y), one)
    weights = (Fraction(2), Fraction(1))
    beta = (Fraction(5, 2), Fraction(1, 2), Fraction(-1))
    ratios, clipped, excess = clip_excess_vector(beta)
    ledger = (ROOT / LEDGER).read_text()
    checks = {
        "charter_receipt_pinned": sha("evidence/Valuation-coset-campaign-charter-v1.json") == CHARTER_SHA,
        "polynomial_distributivity_exact": mul(x, add(y, one)) == add(mul(x, y), x),
        "polynomial_composition_identity": compose(f, (x, y)) == f,
        "affine_output_change_preserves_partial_class": affine_class(f) == affine_class(g),
        "valuation_multiplication_exact": valuation(mul(p, q), weights)
            == valuation(p, weights) + valuation(q, weights),
        "valuation_sum_inequality": valuation(add(p, q), weights)
            >= min(valuation(p, weights), valuation(q, weights)),
        "leading_cancellation_is_strict": valuation(add(cancel_left, cancel_right), weights)
            > min(valuation(cancel_left, weights), valuation(cancel_right, weights)),
        "leading_support_nonempty": bool(leading_support(p, weights)),
        "log_weights_normalize_to_zero": sum(normalize_log_weights(beta), Fraction(0)) == 0,
        "projective_metric_translation_invariant": squared_distance(beta, (0, 0, 0))
            == squared_distance(tuple(x + 7 for x in beta), (7, 7, 7)),
        "clip_plus_excess_reconstructs_ratios": reconstruct_ratios(clipped, excess) == ratios,
        "source_and_derived_authority_separated": all(token in ledger for token in (
            "Primary-source authority", "New derived constructions", "does **not** assert"
        )),
        "finite_lab_and_no_replay_stated": "do not replay historical Works" in ledger,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "paper": {
            "title": "Tame polynomial automorphisms",
            "author": "Stephane Lamy",
            "identifier": "arXiv:2609.05655v1",
            "submitted": "2026-09-04",
            "url": "https://arxiv.org/abs/2609.05655v1",
        },
        "source_claim_count": 11,
        "derived_bridge_count": 6,
        "strict_cancellation_witness": {
            "left_valuation": str(valuation(cancel_left, weights)),
            "right_valuation": str(valuation(cancel_right, weights)),
            "sum_valuation": str(valuation(add(cancel_left, cancel_right), weights)),
        },
        "clip_witness": {
            "ratios": tuple(map(str, ratios)),
            "clipped": tuple(map(str, clipped)),
            "excess": tuple(map(str, excess)),
        },
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

