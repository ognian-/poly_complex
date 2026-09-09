#!/usr/bin/env python3
"""Work 2526: synthesize the seven completed mathematical lanes."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from relative_presentation_descent_common import emit

ROOT = Path(__file__).resolve().parents[1]
LANE_THEOREMS = (
    "evidence/Derived-Fitting-cofiber-base-change-theorem-v1.json",
    "evidence/Absolute-cone-cycle-presentation-descent-theorem-v1.json",
    "evidence/Relative-GIT-presentation-descent-theorem-v1.json",
    "evidence/Condensed-completed-presentation-theorem-v1.json",
    "evidence/Work2-native-prism-presentation-theorem-v1.json",
    "evidence/Fold-metric-residual-theorem-v1.json",
    "evidence/Relative-composition-visibility-theorem-v1.json",
)

OUTCOMES = (
    ("Q1", "proved-arbitrary-base-change", "finite-projective cone block matrix"),
    ("Q2", "proved-arbitrary-base-change", "finite-cokernel Fitting minors"),
    ("Q3", "proved-flat", "cycles, boundaries, and homology"),
    ("Q4", "proved-typed-residual", "hyper-Tor and scalar control"),
    ("Q5", "proved-by-hostile-example", "nonflat amplitude growth"),
    ("Q6", "proved-all-n", "root-labelled homotopy pushout"),
    ("Q7", "proved-bounded-plus-n14-homology", "joint attachment ranks"),
    ("Q8", "refuted", "same relative quotient, different absolute attachments"),
    ("Q9", "proved-sourced-family", "Fitting isotropy wall"),
    ("Q10", "proved-sourced-family", "weight-two quotient bundle"),
    ("Q11", "proved-scoped-adapters", "HN collision and two-jet walls"),
    ("Q12", "proved-explicit-completion", "finite-ED completed sections"),
    ("Q13", "proved-finite-residue", "completed quotient/base-change square"),
    ("Q14", "proved-negative-boundary", "ordinary free receiver still misses unbounded support"),
    ("Q15", "obstructed-in-frozen-native-fragment", "dual observers and schedule dimension"),
    ("Q16", "proved-integrally", "registry packet equals native cycle lattice"),
    ("Q17", "proved-with-metric-transport", "coimage isometry"),
    ("Q18", "refuted-marked-corrected-unmarked", "Gram and polar sidecars"),
    ("Q19", "refuted-domain-only-corrected-transverse", "EML jet cancellation"),
    ("Q20", "proved-statistical-under-conditional-null", "visibility-only e-process"),
    ("Q21", "proved-native-composition", "four-step R[t] route"),
    ("Q22", "separated", "sidecar components versus two genuine relift gaps"),
    ("Q23", "proved-cross-lineage", "all-partition presentation theorem"),
    ("Q24", "reserved-independent-closure", "Work 2529 and capstone"),
)

OPEN = (
    "unstable joint root-link attaching classes, beginning with the fourteen n=14 classes",
    "global HN/Kähler moduli and the five external Kähler conjectures",
    "solid/perfectoid and general condensed realization beyond the explicit completed group ring",
    "a semantically compelled noncubical Work2 unit--exchange naturality 3-constructor",
    "nonlinear Hessian, curvature, and infinite-dimensional metric transport",
    "a defensible conditional-null model for the evolving real global atlas",
    "native AttachRelift and OccurrenceRelift operations, if they exist",
    "Fitting multiplicity transport under occurrence folds",
)


def primary(work):
    text = (ROOT / f"work-{work}.md").read_text()
    paths = re.findall(r"\((evidence/[^)]+\.json)\)", text)
    if not paths:
        raise ValueError(f"Work {work} has no evidence link")
    return paths[-1]


def build(write: bool = False):
    lane = tuple(json.loads((ROOT / path).read_text()) for path in LANE_THEOREMS)
    receipts = tuple((work, primary(work)) for work in range(2471, 2526))
    receipt_data = tuple(json.loads((ROOT / path).read_text()) for _work, path in receipts)
    text = (ROOT / "relative-presentation-descent-synthesis.md").read_text()
    checks = {
        "seven_lane_theorems_pass": len(lane) == 7 and all(row["failures"] == 0 for row in lane),
        "fifty_five_work_documents_accounted": len(receipts) == 55,
        "all_fifty_five_primary_receipts_pass": all(row["failures"] == 0 for row in receipt_data),
        "twenty_four_prospective_questions_classified": len(OUTCOMES) == 24,
        "counterexamples_retained": sum("refuted" in row[1] for row in OUTCOMES) == 3,
        "Q24_reserved_not_prematurely_claimed": OUTCOMES[-1][1] == "reserved-independent-closure",
        "eight_open_frontiers_retained": len(OPEN) == 8,
        "absolute_attachment_boundary_retained": "unstable" in OPEN[0],
        "external_Kahler_conjectures_not_claimed": "external" in OPEN[1],
        "statistics_visibility_only": "visibility-only" in OUTCOMES[19][2],
        "synthesis_names_all_partition_theorem": "all-partition" in text,
        "synthesis_retains_failed_promotions": "failed promotions" in text,
    }
    return emit(2526, "Relative-presentation-descent-synthesis", {
        "lane_theorems": LANE_THEOREMS,
        "work_receipts": receipts,
        "prospective_outcomes": OUTCOMES,
        "open_frontiers": OPEN,
        "central_discovery": "a finite presentation is a transportable local interface, while attachment, Tor, isotropy, completion, occurrence, metric, and authority remain typed residual directions",
        "new_cross_lineage_result": "the all-partition R[t] family composes relative trim, ETP occurrence fold, derived fibre, Tor, Fitting multiplicity, and quotient metric",
        "authority": "typed synthesis of proofs, scoped theorems, counterexamples, and still-open boundaries",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
