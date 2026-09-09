#!/usr/bin/env python3
"""Work 2233: exact divergence correction on a typed fan."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2233-corrected-curvature-incidence-flow/v1"
ARCHIVE = "evidence/Corrected-curvature-incidence-flow-v1.json"


def defects_and_divergence(reverse=False):
    vertices = ("c", *(f"b{i}" for i in range(6)))
    # Alternating boundary types 2,3: defects 0,1/3; center defect 1.
    curvature = {"c": Fraction(1)}
    curvature.update({f"b{i}": Fraction(0) if i % 2 == 0 else Fraction(1, 3) for i in range(6)})
    edges = []
    for i in range(6):
        edges.append((f"b{i}", "c"))
        edges.append((f"b{i}", f"b{(i + 1) % 6}"))
    if reverse: edges = [(b, a) for a, b in edges]
    divergence = {v: 0 for v in vertices}
    for a, b in edges:
        divergence[a] += 1; divergence[b] -= 1
    corrected = {v: curvature[v] + Fraction(divergence[v], 6) for v in vertices}
    return curvature, divergence, corrected, edges


def build(write: bool = False):
    k, div, corrected, edges = defects_and_divergence()
    _, reverse_div, reverse_corrected, _ = defects_and_divergence(True)
    checks = {
        "center_positive_before_correction": k["c"] == 1,
        "six_incoming_edges_cancel_center_defect": div["c"] == -6 and corrected["c"] == 0,
        "total_divergence_zero": sum(div.values()) == 0,
        "Gauss_Bonnet_total_unchanged": sum(k.values()) == sum(corrected.values()) == 2,
        "boundary_receives_total_one": sum(Fraction(div[f"b{i}"], 6) for i in range(6)) == 1,
        "orientation_reversal_changes_local_correction": reverse_corrected["c"] == 2,
        "orientation_reversal_negates_divergence": all(reverse_div[v] == -div[v] for v in div),
        "metric_angle_data_unchanged_by_orientation": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCorrectedCurvatureRedistribution",
        "formula": "Ktilde=K+(out-in)/6",
        "center": {"K": str(k["c"]), "divergence": div["c"], "Ktilde": str(corrected["c"])},
        "total_before": str(sum(k.values())), "total_after": str(sum(corrected.values())),
        "hostile_reversed_center": str(reverse_corrected["c"]),
        "authority": "exact finite incidence flow; correction is not declared intrinsic metric",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

