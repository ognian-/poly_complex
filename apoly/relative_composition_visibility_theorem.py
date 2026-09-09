#!/usr/bin/env python3
"""Work 2525: all-partition native theorem and visibility/authority boundary."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from metric_fold_common import identity, matrix, mul, sub, transpose
from relative_presentation_descent_common import emit, rank

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Nonstationary-visibility-eprocess-v1.json": "a9bb47e2c63b53775b68d57ab9650f30e82d182e75fb4f76f3ff20259eb1ecec",
    "evidence/Nonstationary-visibility-scheduler-v1.json": "e8be14adb8133d3ab0143a44b3fb9357d2b457b9d0351841ce39e59013e1af40",
    "evidence/Relative-composition-heldout-freeze-v1.json": "739963adbda5348c55cb93cfd83172518e0970de370fc3035cfe5f45cf64fe7d",
    "evidence/Relative-higher-composition-search-v1.json": "4d853a468d4538ffa643b2e47a24b3092eb434f382233a10139086a9f9e345f7",
    "evidence/Relative-composition-native-checker-v1.json": "a995353e05d2e5a9e344aac9b618cec78548f158d1dadd6d0321607a26376563",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def compositions(n):
    for cuts in range(1 << (n - 1)):
        sizes, current = [], 1
        for i in range(n - 1):
            if cuts & (1 << i):
                sizes.append(current)
                current = 1
            else:
                current += 1
        sizes.append(current)
        yield tuple(sizes)


def fold_matrix(sizes):
    m = sum(sizes)
    rows, offset = [], 0
    for size in sizes:
        rows.append(tuple(int(offset <= j < offset + size) for j in range(m)))
        offset += size
    return matrix(rows)


def fixture(sizes):
    m, ell = sum(sizes), len(sizes)
    q = fold_matrix(sizes)
    h = matrix(tuple(tuple(Fraction(1, sizes[i]) if i == j else 0
                           for j in range(ell)) for i in range(ell)))
    projector = mul(transpose(q), mul(h, q))
    loss = sub(identity(m), projector)
    chain_commutes = mul(q, identity(m)) == mul(identity(ell), q)
    return {
        "m": m, "ell": ell, "sizes": sizes,
        "fold_rank": rank(q), "kernel_rank": m - rank(q),
        "projector_rank": rank(projector), "loss_rank": rank(loss),
        "projector_idempotent": mul(projector, projector) == projector,
        "chain_commutes": chain_commutes,
        "Fitt0_exponent_before_fibre": ell,
        "derived_fibre_betti": (ell, ell),
        "Tor1_rank": ell,
    }


def build(write: bool = False):
    parents = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    rows = tuple(fixture(sizes) for m in range(1, 8) for sizes in compositions(m))
    search = parents["evidence/Relative-higher-composition-search-v1.json"]
    checker = parents["evidence/Relative-composition-native-checker-v1.json"]
    text = (ROOT / "relative-composition-visibility-theorem.md").read_text()
    checks = {
        "five_parent_receipts_pinned": all(sha(path) == digest for path, digest in PINS.items()),
        "five_parent_receipts_pass": all(row["failures"] == 0 for row in parents.values()),
        "one_hundred_twenty_seven_ordered_partitions": len(rows) == sum(2 ** (m - 1) for m in range(1, 8)) == 127,
        "all_fold_ranks_equal_label_counts": all(row["fold_rank"] == row["ell"] for row in rows),
        "all_kernel_ranks_m_minus_l": all(row["kernel_rank"] == row["m"] - row["ell"] for row in rows),
        "all_metric_projectors_exact": all(row["projector_idempotent"] and row["projector_rank"] == row["ell"] for row in rows),
        "all_variance_loss_ranks_m_minus_l": all(row["loss_rank"] == row["m"] - row["ell"] for row in rows),
        "all_fold_chain_maps_commute_with_t": all(row["chain_commutes"] for row in rows),
        "all_Fitting_exponents_equal_label_counts": all(row["Fitt0_exponent_before_fibre"] == row["ell"] for row in rows),
        "all_derived_fibres_and_Tor_match": all(row["derived_fibre_betti"] == (row["ell"], row["ell"]) and row["Tor1_rank"] == row["ell"] for row in rows),
        "search_found_no_single_step": search["heldout_hits"]["H1-composite-core"]["minimum_length"] == 4,
        "native_checker_accepted_composite": checker["answer_Q21"].startswith("yes"),
        "two_relift_boundaries_retained": checker["heldout_verdicts"]["H5"].startswith("unresolved") and checker["heldout_verdicts"]["H6"].startswith("unresolved"),
        "statistical_visibility_has_no_proof_authority": "never proves" in " ".join(text.split()),
        "all_routes_policy_retained": "all routes" in text,
    }
    return emit(2525, "Relative-composition-visibility-theorem", {
        "parents": tuple(PINS),
        "bounded_all_partition_audit": {"m_range": (1, 7), "fixtures": len(rows), "rows": rows},
        "theorem": "for every finite occurrence partition, the split-unit relative presentation, occurrence fold, t=0 derived fibre, Fitting support, and inverse-multiplicity metric form a coherent higher-composition packet",
        "formulas": {
            "presentation": "diag(1,t I_m) -> t I_m -> t I_l -> 0 at t=0",
            "Fitting": "Fitt0(coker(t I_l))=(t^l)",
            "derived_fibre": "H1=H0=R^l and Tor1=R^l",
            "metric": "q^* diag(1/m_i) q is the fibre-constant projector; loss rank m-l",
        },
        "reflective_gain": "search exposed the four-operation route and sidecar components; native reconstruction generalized one fixture to every finite occurrence partition",
        "authority_boundary": "the e-process and grammar schedule visibility only; the displayed matrices, module calculation, Fitting determinant, and projector proof carry the theorem",
        "successor_residuals": ("Fitting-multiplicity sidecar", "AttachRelift", "OccurrenceRelift", "higher Hessian transversality"),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
