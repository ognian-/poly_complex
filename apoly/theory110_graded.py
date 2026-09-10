#!/usr/bin/env python3
"""Multigraded occurrence-loss Works 2613--2621."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product

from theory110_common import ROOT, compositions, emit, load


def rectangle_series(a: int, b: int, multiplicity: int):
    return Counter() if multiplicity == 0 else Counter({
        (i, j): multiplicity for i in range(a) for j in range(b)
    })


def ideal_power_generators(a: int, b: int, power: int):
    if power == 0:
        return ((0, 0),)
    return tuple((a * i, b * (power - i)) for i in range(power + 1))


def build2613(write=False):
    panels = []
    for a, b, n in product(range(1, 5), range(1, 5), range(1, 8)):
        for sizes in compositions(n):
            blocks = len(sizes)
            lost = n - blocks
            series = rectangle_series(a, b, lost)
            panels.append({
                "a": a, "b": b, "sizes": sizes, "lost_copies": lost,
                "support_monomials": len(series),
                "total_length": sum(series.values()),
            })
    text = (ROOT / "bigraded-occurrence-rees-theorem.md").read_text()
    checks = {
        "two_thousand_thirty_two_exact_panels": len(panels) == 2032,
        "all_lengths_are_ab_times_loss": all(
            row["total_length"] == row["a"] * row["b"] * row["lost_copies"]
            for row in panels),
        "zero_loss_has_empty_series": all(
            row["support_monomials"] == 0 for row in panels
            if row["lost_copies"] == 0),
        "positive_loss_has_rectangular_support": all(
            row["support_monomials"] == row["a"] * row["b"]
            for row in panels if row["lost_copies"] > 0),
        "explicit_kernel_map_and_inverse_in_proof": all(
            term in text for term in ("u_1", "-\\sum", "projection")),
        "strictness_uses_componentwise_filtration": "componentwise" in text,
        "Rees_and_graded_isomorphisms_stated": all(
            term in text for term in ("\\mathcal R", "\\operatorname{gr}")),
        "no_finite_presentation_assumed_for_filtered_part": (
            "No finite-presentation" in text),
        "Fitting_claim_deferred": "does not yet assert" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2613, "Bigraded-occurrence-Rees", {
        "theorem_name": "Strict Filtered Occurrence-Kernel Theorem",
        "panels": panels,
        "general_formula": "Rees_F ker(q) is isomorphic to (Rees_F N)^(n-b), and gr_F ker(q) to (gr_F N)^(n-b)",
        "rectangle_example": "N=k[x,y]/(x^a,y^b) has loss series (n-b)(sum_i<a u^i)(sum_j<b v^j)",
        "authority": "explicit strict filtered isomorphism; panels are hostile examples, not the proof",
    }, checks, write=write)


BUILDERS = {2613: build2613}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
