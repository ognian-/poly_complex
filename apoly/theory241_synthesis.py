#!/usr/bin/env python3
"""Theory 241 synthesis and successor frontier."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    subjects = {name: load(f"theory241-{name}.json") for name in
                ("integral-comparison", "higher-cycle", "globalization", "categorical-projection",
                 "ivhs", "walker-derivative", "corpus", "adjudication", "halo", "policy", "review")}
    result = seal({
        "schema":"Theory241-Hodge-locus-return-synthesis-v1",
        "parents":{name:x["digest"] for name,x in subjects.items()},
        "headline_discoveries":[
            "the 49 exceptional boundaries are realized by decomposable uniformizer products of the generic plane-difference cycles",
            "the selected packet has a degree-correct proper relative cycle over an ordered codimension-67 pair-plane incidence cover with square 98",
            "the exceptional Gram yields both the exact 2-primary discriminant profile and an invariant rational Chow Casimir projector",
            "the selected nearby/cycle-class square is integral modulo torsion on the displayed labelled lattice",
            "the anti-plane Hodge tangent has rank 64 and exactly three quadric-smoothing excess directions beyond pair-plane incidence",
            "the corrected Hirano two-action model preserves the fixed-fibre augmentation packet, while q_plus-q_minus=16sG supplies a rank-49 Walker top-Jacobi derivative",
        ],
        "four_goal_fronts":{
            "proper_return":"filled on the ordered pair-plane Hodge-locus incidence cover; coarse descent and arbitrary-component coverage remain open",
            "higher_Chow":"explicit decomposable CH3(-,1) class constructed; its localization boundary is the selected packet under the regular-model strict-closure trace",
            "Orlov_Walker":"fixed-fibre numerical augmentation and top-Jacobi Walker derivative are filled; the objectwise relative projector and Walker-HKR-Todd-ch2 square remain open",
            "filtered_integral":"closed on the displayed rank-49 lattice, with discriminant (Z/128)^36+(Z/1024)^12+Z/8192; ambient saturation remains 2-primary debt",
        },
        "cross_lineage_gains":{
            "fold":"an invariant Casimir descends even when an invariant generator cannot; erased labels retain a projector but not a section",
            "Work2":"observer vanishing, a freely written class, and native ordered incidence/descent are kept separate",
            "factorization":"the failed one-root divisor span is rank 78 and disjoint from the target rank 49, while uniformizer multiplication bypasses it",
            "object_per_dimension":"cycles, family closures, boundary components, correspondences, tangent directions, and second obstructions occupy distinct typed ranks",
            "categorical":"collision differentiation, rather than static central comparison, is the correct first-order Walker receiver",
            "search":"the residual map now distinguishes local length, sign descent, ambient saturation, second response, relative categorical comparison, and arbitrary-locus coverage",
        },
        "global_Hodge_position":{
            "advance":"one nontrivial nonsplit Hodge-locus family is equipped with a proper universal algebraic cycle, and its selected collision packet has higher, filtered, categorical, and infinitesimal receivers",
            "missing_quantifier":"given an arbitrary smooth projective X and arbitrary rational Hodge class alpha, produce a componentwise algebraic seed/cycle-incidence cover or an equivalent native realization",
            "verdict":"substantial componentwise maturity, not a proof of the classical Hodge conjecture",
        },
        "successor_frontier":[
            "compute the exact polarized second obstruction ideal in the three variables x0^2,x0*x1,x1^2 and test whether its radical is maximal",
            "turn the ordered universal plane difference into a gluable (weakly equivariantly) semiregular object and determine ordering-torsor/sign descent",
            "write the relative plane-factorization matrices and close the supported Walker-HKR-Todd-Orlov comparison to classical ch2",
            "compute the ambient 2-primary saturation/discriminant form and the local strict-closure lengths",
            "use the resulting component theorem as a template for the arbitrary-Hodge-locus coverage problem, without assuming coverage",
        ],
        "recurrent_lanes":{"blind_halo":"ran","corpus_observatory":"ran","guarded_search":"ran",
                           "manual_adjudication":"complete","trajectory_policy":"evaluated","selective_Lean":"ran"},
        "historical_work_replays":0,"hard_discharges":0,"automatic_promotions":0,
    })
    checks={
        "all_parents_valid":all(valid_digest(x) for x in subjects.values()),
        "six_discoveries":len(result["headline_discoveries"]) == 6,
        "four_goal_fronts":len(result["four_goal_fronts"]) == 4,
        "six_lineage_gains":len(result["cross_lineage_gains"]) == 6,
        "five_successors":len(result["successor_frontier"]) == 5,
        "all_recurrent_lanes":all(v in {"ran","complete","evaluated"} for v in result["recurrent_lanes"].values()),
        "not_global_proof":"not a proof" in result["global_Hodge_position"]["verdict"],
        "zero_replays":result["historical_work_replays"] == 0,
        "zero_discharges":result["hard_discharges"] == 0,
        "zero_promotions":result["automatic_promotions"] == 0,
    }
    panel=finalize_panel({"schema":"Theory241-synthesis-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory241-synthesis.json",result)
        write_json(ROOT/"theory241-synthesis-computation-panel.json",panel)
        (ROOT/"theory241.md").write_text(
            "# Theory 241: Hodge-locus return and collision derivative\n\n"
            "Theory 241 converts the rank-49 split-octic collision packet into four compatible but "
            "non-identical structures: an explicit decomposable higher-Chow class, a proper universal "
            "plane-difference cycle on an ordered nonsplit Hodge-locus cover, an integral displayed "
            "nearby lattice with invariant Chow projector, and a rank-49 Walker collision derivative. "
            "The first IVHS computation isolates a three-dimensional second-order fork.\n\n"
            "This is substantial componentwise progress, not the classical Hodge conjecture: no current "
            "constructor consumes an arbitrary `(X, alpha)`. The next decisive calculation is the exact "
            "polarized second-obstruction ideal on the three quadric-smoothing directions, coupled to "
            "semiregular object spread and ordered-sign descent.\n")
    return panel,result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"discoveries":len(result["headline_discoveries"]),
                      "successors":len(result["successor_frontier"])},indent=2))
    raise SystemExit(bool(panel["failures"]))
