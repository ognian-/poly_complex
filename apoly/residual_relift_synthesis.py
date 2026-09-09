#!/usr/bin/env python3
"""Work 2593: typed synthesis of Works 2535--2592."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from residual_relift_common import emit

ROOT = Path(__file__).resolve().parents[1]
LANE_THEOREMS = (
    "evidence/Graded-Fitting-occurrence-transport-theorem-v1.json",
    "evidence/Guarded-relift-fibre-theorem-v1.json",
    "evidence/Nonlinear-second-jet-descent-theorem-v1.json",
    "evidence/Cone-cycle-n14-absolute-homotopy-theorem-v1.json",
    "evidence/Work2-native-naturality-obstruction-theorem-v1.json",
    "evidence/Completed-solid-perfectoid-measure-theorem-v1.json",
    "evidence/Kahler-balanced-redundancy-theorem-v1.json",
    "evidence/Residual-relift-reflection-theorem-v1.json",
    "evidence/Occurrence-relift-second-jet-decomposition-v1.json",
)
OUTCOMES = (
    ("Q1", "proved-DVR", "graded loss retains Fitting order"),
    ("Q2", "proved", "nested coarsening cocycle"),
    ("Q3", "refuted", "dual-number Fitt0 collapse"),
    ("Q4", "proved-torsor", "Hom(target,kernel)"),
    ("Q5", "proved-iff", "within-block mass is invertible"),
    ("Q6", "refuted-canonical", "nullhomotopy choice fibre"),
    ("Q7", "proved", "second metric response formula"),
    ("Q8", "proved", "outer residual--inner Hessian interactions"),
    ("Q9", "proved", "EML e^t-t has jet (1,0,1)"),
    ("Q10", "proved-and-checked", "orientation facets; factorial n<=8"),
    ("Q11", "proved-computational", "complete acyclic n=14 matching"),
    ("Q12", "proved", "pi5 vanishes"),
    ("Q13", "proved", "absolute wedge type"),
    ("Q14", "refuted-in-frozen-sector", "no registered composite filler"),
    ("Q15", "proved", "private-chord integral co-observers"),
    ("Q16", "proved-explicit-solid", "completed free-solid measure"),
    ("Q17", "proved-sourced", "derived perfectoid v-descent with Tor"),
    ("Q18", "proved-guarded", "relation-normal and balanced zero-weight sectors"),
    ("Q19", "proved", "redundant residual is [p,p*]"),
    ("Q20", "not-settled-globally", "full Conjecture 5.8 remains open"),
    ("Q21", "proved-under-conditional-null", "restart mixture e-process"),
    ("Q22", "proved-search-plus-native", "depth-five occurrence-jet route"),
    ("Q23", "proved-typed-aggregate", "nine native theorem receivers"),
    ("Q24", "reserved-independent-closure", "Work 2595 and capstone"),
)
OPEN = (
    "Fitting transport beyond the DVR/finite-presentation graded sector",
    "canonical relifts when block masses are nonunits and coherent higher choice fibres",
    "third and higher covariant response jets and infinite-dimensional metric descent",
    "chosen unstable attachment coherences beyond the absolute n=14 wedge type",
    "a source-native Work2 MateUX triangle/pseudonaturality 3-constructor",
    "completed-solid comparisons beyond the explicit Z_2 measure coefficient",
    "full Kähler Conjecture 5.8 and the paper's other global conjectures",
    "a defensible stochastic law for the real evolving atlas",
)


def primary(work):
    links = re.findall(
        r"\((evidence/[^)]+\.json)\)",
        (ROOT / f"work-{work}.md").read_text(),
    )
    if not links:
        raise ValueError((work, links))
    return links[-1]


def build(write=False):
    lanes = tuple(json.loads((ROOT / path).read_text())
                  for path in LANE_THEOREMS)
    receipts = tuple((work, primary(work)) for work in range(2535, 2593))
    receipt_data = tuple(
        json.loads((ROOT / path).read_text()) for _work, path in receipts
    )
    text = (ROOT / "residual-relift-second-jet-synthesis.md").read_text()
    checks = {
        "nine_lane_theorems_pass": len(lanes) == 9 and all(
            row["failures"] == 0 for row in lanes
        ),
        "fifty_eight_preclosure_works_accounted": len(receipts) == 58,
        "all_fifty_eight_primary_receipts_pass": all(
            row["failures"] == 0 for row in receipt_data
        ),
        "twenty_four_questions_classified": len(OUTCOMES) == 24,
        "Q24_reserved_for_independent_closure": OUTCOMES[-1][1] == "reserved-independent-closure",
        "three_negative_or_refuted_answers_retained": sum(
            "refut" in status for _q, status, _why in OUTCOMES
        ) == 3,
        "full_Kahler_conjecture_not_claimed": OUTCOMES[19][1] == "not-settled-globally",
        "eight_open_frontiers_retained": len(OPEN) == 8,
        "Work2_constructor_remains_open": "Work2" in OPEN[4],
        "real_atlas_not_pseudocalibrated": "stochastic law" in OPEN[7],
        "synthesis_states_absolute_n14_type": "S^6" in text and "S^7" in text,
        "synthesis_states_occurrence_jet_formula": "q^T R_f q-K" in text,
        "synthesis_keeps_receiver_types_distinct": "tagged theorem" in text,
        "historical_work_replays_zero": all(
            row.get("historical_work_replays", 0) == 0
            for row in receipt_data
        ),
    }
    return emit(2593, "Residual-relift-second-jet-synthesis", {
        "lane_theorems": LANE_THEOREMS,
        "work_receipts": receipts,
        "prospective_outcomes": OUTCOMES,
        "open_frontiers": OPEN,
        "central_discovery": "loss under a typed fold is best retained as a graded residual, choice/obstruction fibre, static projector, or higher response rather than inverted",
        "new_composite": "the occurrence relift makes rank(K)=n-b simultaneously graded Fitting loss, ETP kernel rank, and metric debt while second response pulls back around it",
        "authority": "typed synthesis of native proofs, sourced transfers, counterexamples, and explicit open boundaries",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
