#!/usr/bin/env python3
"""Synthesize Theory240 and define its strongest honest successor frontier."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


INPUTS = {
    "SameCollisionLMHSInstantiation": {
        "status": "filled-selected-rank49",
        "gain": "degree-eight quasi-homogeneous semistable reduction, finite-monodromy LMHS, MHM Thom-Sebastiani, and deck-sign selection on the displayed collision",
        "remaining": "extension beyond the selected algebraic packet",
    },
    "RelativeChowSpecialization": {
        "status": "filled-selected-rational-rank49",
        "gain": "strict-transform exceptional surfaces have 15 relations, rank 49, and Gram 128(I7+J7)^tensor2, exactly matching the generic anti-plane block",
        "remaining": "integral saturation and arbitrary-cycle specialization",
    },
    "GlobalOrlovFamily": {
        "status": "strict-partial",
        "gain": "a nonvacuous hyperbolically stabilized relative LG SOD with two base-category complements and a Walker relative Chern observer",
        "remaining": "sheaf-side relative projector, selected exceptional mutations, and classical ch2/Chow comparison",
    },
    "AdmissibleHigherChowCycle": {
        "status": "typed-conditional",
        "gain": "CH3(U,1) boundary, CH2(C,1) gluing, and degree-zero prelog carriers are separated; the boundary/clean-limit bifurcation is explicit",
        "remaining": "integral sweep, Bloch functions, face properness, tame symbols, and nonzero regulator",
    },
    "ProperRelativeCycleCorrespondence": {
        "status": "reopened-unfilled",
        "gain": "dominance and primitive novelty are separated; the K-theory elevator and spread/proper-incidence routes are correctly typed",
        "remaining": "a degree-correct proper return with nonzero primitive image on general nonsplit octics",
    },
}


def build(write=False):
    parents = {name: load(path) for name, path in {
        "semistable": "theory240-semistable.json", "exceptional_Gram": "theory240-exceptional-gram.json",
        "higher_cycle": "theory240-higher-cycle.json", "categorical": "theory240-categorical-lift.json",
        "wall": "theory240-wall-funnel.json", "corpus": "theory240-corpus.json",
        "search": "theory240-search.json", "adjudication": "theory240-adjudication.json",
        "halo": "theory240-halo.json", "policy": "theory240-trajectory-policy.json",
        "formal": "theory240-lean-declarations.json", "reconstruction": "theory240-independent-reconstruction.json",
        "review": "theory240-review.json",
    }.items()}
    result = seal({
        "schema": "Theory240-Hodge-wall-completion-synthesis-v1",
        "parent_digests": {name: row["digest"] for name, row in parents.items()},
        "decisive_inputs": INPUTS,
        "headline_theorems": [
            "the displayed collision is quasi-homogeneous of type (2,8,8,8,8), with Milnor number 2401 rather than an A1 fourfold singularity",
            "its selected algebraic vanishing sector has rank 49 inside a 231-dimensional middle minus-one band",
            "the degree-eight semistable exceptional surface differences form a nondegenerate rank-49 lattice with the same 128(I7+J7)^tensor2 Gram as the generic anti-plane block",
            "the selected rational rank-49 relative Chow specialization and same-collision LMHS receiver therefore meet on a native regular model",
            "incidence dominance and primitive novelty are independent, so neither literal planes nor ambient sections solve the global wall problem",
        ],
        "cross_lineage_consequences": {
            "fold_Work2": "ordinary pushdown kills the exceptional anti-packet while the semistable fold residual retains its nondegenerate Gram; observer zero is separated from native filling",
            "factorization_EML": "matrix-factorization jets detect the same 49 directions and the relative LG SOD now carries them categorically, but the classical ch2 adapter is absent",
            "object_per_dimension": "ordinary cycles on components, CH2(C,1) gluing, CH3(U,1) boundaries, nearby classes, and higher comparison cells occupy distinct typed ranks",
            "search_reflection": "the strongest theorem arose by composing collision geometry, prelog relations, fold residuals, and an exact matrix check; search retained the route and its remaining guards",
        },
        "distance_to_classical_Hodge": {
            "strict_progress": "two of five decisive interfaces are filled on one selected rank-49 collision packet",
            "not_a_proof": "the arbitrary-class and general-nonsplit cycle-production quantifiers are untouched",
            "remaining_global_gap": "construct algebraic cycles or a proper correspondence spanning targeted rational Hodge classes away from the split incidence locus",
            "benchmark_hard_discharges": 0,
        },
        "recommended_successor": {
            "title": "rank-49 exceptional globalization and higher-cycle return campaign",
            "lanes": [
                "construct or obstruct a degree-correct K-elevator return correspondence from the exceptional packet to CH2 of general octics",
                "build an explicit swept integral carrier and Bloch functions for one augmentation generator, then verify every face and tame symbol",
                "compute the selected 49 Walker classes and the two Orlov exceptional mutations before attempting classical ch2 comparison",
                "make the filtered nearby/cycle-class square explicit on the exceptional Gram basis, including integral saturation",
                "run the recurring blind halo, corpus observatory, guarded search, trajectory policy, hostile controls, and selective formalization",
            ],
            "cheapest_decisive_falsifiers": [
                "the return correspondence has zero primitive image or wrong codimension",
                "the proposed Bloch divisor has an uncancelled horizontal or double-stratum term",
                "the selected Walker classes vanish or collapse after exceptional projection",
                "integral saturation introduces torsion incompatible with the proposed lattice identification",
            ],
        },
        "authority": "finite-exact plus kernel-checked arithmetic, mixed exact/source geometry, source-scoped analytic/categorical theorems, and explicit conditional debt",
        "historical_work_replays": 0, "hard_discharges": 0, "automatic_promotions": 0,
    })
    checks = {
        "all_parents_valid": all(valid_digest(row) for row in parents.values()),
        "five_inputs": len(INPUTS) == 5,
        "two_selected_filled": sum(row["status"].startswith("filled") for row in INPUTS.values()) == 2,
        "three_open": sum(not row["status"].startswith("filled") for row in INPUTS.values()) == 3,
        "five_headlines": len(result["headline_theorems"]) == 5,
        "four_cross_lineages": len(result["cross_lineage_consequences"]) == 4,
        "five_successor_lanes": len(result["recommended_successor"]["lanes"]) == 5,
        "four_falsifiers": len(result["recommended_successor"]["cheapest_decisive_falsifiers"]) == 4,
        "classical_Hodge_not_claimed": result["distance_to_classical_Hodge"]["benchmark_hard_discharges"] == 0,
        "no_replays": result["historical_work_replays"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-synthesis-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-synthesis.json", result)
        write_json(ROOT / "theory240-synthesis-computation-panel.json", panel)
        lines = ["# Theory 240 synthesis", "", "Theory240 filled two of its five decisive interfaces on the selected rank-49 split-octic collision packet. It does not prove the classical Hodge conjecture.", "", "## Decisive inputs", ""]
        for name, row in INPUTS.items(): lines.append(f"- **{name} — {row['status']}.** {row['gain']} Remaining: {row['remaining']}.")
        lines += ["", "## Strongest result", "", "The exceptional differences on the degree-eight semistable component have exact rank 49 and Gram `128(I7+J7)^tensor2`, matching the generic anti-plane block. This turns the selected collision specialization from a formal residual into a native nondegenerate algebraic receiver.", "", "## Successor", "", "The next campaign should globalize this packet through a degree-correct proper return, construct one fully admissible higher cycle, compute the selected categorical observer, and close the filtered comparison on the explicit Gram basis.", ""]
        (ROOT / "theory240.md").write_text("\n".join(lines))
    return panel, result


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"inputs":{k:v["status"] for k,v in INPUTS.items()},"hard_discharges":result["hard_discharges"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
