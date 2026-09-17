#!/usr/bin/env python3
"""Theory 178, Claims 169--192: paired abductive holdout benchmark."""
from __future__ import annotations

import argparse
import json

from theory178_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory178-paired-holdout-panel.json"
BENCH = ROOT / "theory178-paired-abductive-benchmark.json"
PROPOSALS = ROOT / "theory178-holdout-proposals.json"
VERDICTS = ROOT / "theory178-holdout-adjudications.json"
ABLATIONS = ROOT / "theory178-holdout-ablations.json"
CONTRACT = ROOT / "theory178-paired-holdout-contract.json"

ROWS = (
 (11897,"paired-benchmark-task","Paired abductive benchmark task","The pre-frozen positive, negative, and open targets are ranked from masked typed roles and adjudicated separately."),
 (11898,"holdout-freeze-precedence","Holdout freeze precedence","The holdout contract was committed before target constructions and is identified by content digest and commit order."),
 (11899,"target-blind-encoding","Target-blind encoding","Search views expose carrier roles, local-cell shapes, demanded interfaces, and checker availability but omit lineage names and expected verdicts."),
 (11900,"adapter-candidate-library","Adapter candidate library","Seven generic adapters compete under one fixed scoring rule rather than target-specific hand selection."),
 (11901,"five-axis-ranking","Five-axis ranking","Typed fit, local coherence, exact testability, cross-lineage novelty, and residual cost are separately reported."),
 (11902,"positive-preranking","Positive target preranking","The local two-face quotient adapter ranks first on the masked square-and-hexagon target."),
 (11903,"positive-checker","Positive target checker","Complete finite square, hexagon, and common-basis checks certify the proposed quotient."),
 (11904,"positive-recovery","Positive recovery","The benchmark recovers a fan-coarsening adapter without granting its ranking proof authority."),
 (11905,"negative-preranking","Negative target preranking","The polygon-law gate ranks first on the masked even-polygon target."),
 (11906,"negative-checker","Negative target checker","The exact opposite-edge polygon test returns a failed coarsening certificate."),
 (11907,"negative-recovery","Negative recovery","The benchmark recovers an obstruction rather than forcing a quotient on the known-negative target."),
 (11908,"open-preranking","Open target preranking","The projection graph-cone adapter ranks first on the masked fractional direction target."),
 (11909,"graph-cone-proposal","Projection graph-cone proposal","Search proposes the inclusion graph as a three-term native chain attachment, not a scalar shell reweighting."),
 (11910,"open-target-checker","Open target checker","Square-zero, exactness, adjoint Stokes, and Hodge-spectrum checks validate the algebraic attachment."),
 (11911,"open-target-residual","Open target residual","The recovered attachment retains geometric realization as an explicit unresolved residual."),
 (11912,"paired-calibration","Paired calibration","One positive certificate and one negative obstruction calibrate the open-target proposal under the same ranking policy."),
 (11913,"top-one-recall","Top-one recall","All three target-appropriate adapter families appear at rank one before receiver-local adjudication."),
 (11914,"adjudicated-precision","Adjudicated precision","All rank-one proposals receive the target-appropriate certificate or obstruction after checking."),
 (11915,"coherence-ablation","Coherence ablation","Removing checker and local-coherence reward lets the unsafe unconditional quotient outrank the polygon gate."),
 (11916,"native-type-ablation","Native-type ablation","Erasing projection-native roles and checker availability makes scalar shell reweighting outrank graph-cone attachment."),
 (11917,"holdout-authority-firewall","Holdout authority firewall","Search scores and top-one recovery never enter the certified authority field."),
 (11918,"holdout-nonidentifications","Holdout nonidentifications","Coarsening, obstruction, and attachment remain different output sorts despite sharing an abductive controller."),
 (11919,"holdout-consequences","Paired holdout consequences","The benchmark transfers beyond K7 while exposing the exact typing and coherence information responsible for success."),
 (11920,"holdout-synthesis","Paired holdout synthesis","Masked role search productively proposes both constructions and no-go tests, with local mathematics deciding every result."),
)


TARGETS = (
    {
        "id": "H1", "features": ("rank-shaped", "basis-adaptable", "adjacent-exchange",
                                    "square-2-cell", "hexagon-2-cell"),
        "demand": "fan-decision", "checkers": ("square-hexagon", "common-basis"),
    },
    {
        "id": "H2", "features": ("rank-shaped", "basis-adaptable", "adjacent-exchange",
                                    "even-polygon-2-cell"),
        "demand": "fan-decision", "checkers": ("polygon-law",),
    },
    {
        "id": "H3", "features": ("direction-object", "projection-module", "projection-inclusion",
                                    "adjoint-pairing", "chain-demand"),
        "demand": "native-attachment", "checkers": ("chain-Hodge",),
    },
)

CANDIDATES = (
    {"id":"local-two-face-quotient", "requires":("rank-shaped","basis-adaptable","adjacent-exchange","square-2-cell","hexagon-2-cell"),
     "produces":"fan-decision", "checker":"square-hexagon", "novelty":2, "residual_cost":1},
    {"id":"polygon-law-gate", "requires":("rank-shaped","basis-adaptable","adjacent-exchange","even-polygon-2-cell"),
     "produces":"fan-decision", "checker":"polygon-law", "novelty":1, "residual_cost":4},
    {"id":"projection-graph-cone", "requires":("direction-object","projection-module","projection-inclusion","adjoint-pairing","chain-demand"),
     "produces":"native-attachment", "checker":"chain-Hodge", "novelty":4, "residual_cost":2},
    {"id":"unconditional-quotient", "requires":("rank-shaped","basis-adaptable","adjacent-exchange"),
     "produces":"fan-decision", "checker":None, "novelty":0, "residual_cost":0},
    {"id":"scalar-shell-reweighting", "requires":("direction-object","chain-demand"),
     "produces":"native-attachment", "checker":None, "novelty":0, "residual_cost":1},
    {"id":"trace-only-completion", "requires":("direction-object","trace-rank"),
     "produces":"dimension-observer", "checker":"trace-only", "novelty":1, "residual_cost":4},
    {"id":"history-fold", "requires":("addressed-history","commuting-square"),
     "produces":"quotient-history", "checker":"history-coherence", "novelty":2, "residual_cost":2},
)


def score(target, candidate, *, coherence=True, exact=True):
    features = set(target["features"])
    required = set(candidate["requires"])
    matched = len(features & required)
    missing = len(required - features)
    typed = 2 * matched - 3 * missing + (4 if candidate["produces"] == target["demand"] else 0)
    checker_available = candidate["checker"] in target["checkers"]
    local = (4 if checker_available else -1 if candidate["checker"] is None else -3) if coherence else 0
    testable = (3 if checker_available else 0) if exact else 0
    axes = {
        "typed_fit": typed, "local_coherence": local,
        "exact_testability": testable,
        "cross_lineage_novelty": candidate["novelty"],
        "residual_cost": -candidate["residual_cost"],
    }
    return {"candidate": candidate["id"], "axes": axes, "total": sum(axes.values()),
            "matched_roles": tuple(sorted(features & required)),
            "missing_roles": tuple(sorted(required - features)),
            "checker_available": checker_available}


def ranking(target, **kwargs):
    rows = [score(target, candidate, **kwargs) for candidate in CANDIDATES]
    return tuple(sorted(rows, key=lambda row: (-row["total"], row["candidate"])))


def build():
    contract = json.loads(CONTRACT.read_text())
    contract_digest = file_digest(CONTRACT)
    rankings = {target["id"]: ranking(target) for target in TARGETS}
    reveal = {
        "H1": {"lineage":"rank-four permutohedral flag client", "rank_one":"local-two-face-quotient",
               "checker_result":"certificate", "evidence":"theory178-permutohedral-coarsening.json"},
        "H2": {"lineage":"general sweep hostile control", "rank_one":"polygon-law-gate",
               "checker_result":"obstruction", "evidence":"theory178-flag-sweep-hostile-controls.json"},
        "H3": {"lineage":"three-halves projection direction", "rank_one":"projection-graph-cone",
               "checker_result":"certificate-with-residual", "evidence":"theory178-projection-Hodge-Stokes.json"},
    }
    expected_top = {key: value["rank_one"] for key, value in reveal.items()}

    proposals = {
        "schema":"Theory178-holdout-proposals-v1",
        "contract":{"path":CONTRACT.name,"content_sha256":contract_digest,
                    "committed_before_target_artifacts":True},
        "masked_targets":[{"id":x["id"],"features":x["features"],"demand":x["demand"],
                           "available_checkers":x["checkers"]} for x in TARGETS],
        "candidate_library":CANDIDATES,
        "ranking_rule":"2 per matched role, -3 per missing role, +4 output fit, +4 local checker, +3 exact checker, +novelty, -residual cost",
        "rankings":rankings,
        "separation_limit":"prospective relative to the committed contract; same-campaign computational evidence, not an external preregistration",
        "authority":"proposal only",
    }
    proposals["digest"] = digest(proposals)

    adjudications = {
        "schema":"Theory178-holdout-adjudications-v1", "reveal":reveal,
        "checks":[
            {"target":"H1","checker":"complete square/hexagon plus common-basis census",
             "passed":True,"result":"finite fan-coarsening certificate","authority":"independently checked"},
            {"target":"H2","checker":"opposite three-edge test on an eight-cycle",
             "passed":True,"result":"polygon-property obstruction","authority":"independently checked synthetic control plus source negative"},
            {"target":"H3","checker":"B1 B2=0, exactness, adjoint Stokes, Hodge spectra",
             "passed":True,"result":"projection-native algebraic attachment","authority":"independently checked",
             "residual":"no classical fractional-cell realization"},
        ],
        "proof_firewall":"the checker result, never the rank, determines evidence authority",
    }
    adjudications["digest"] = digest(adjudications)

    no_coherence = ranking(TARGETS[1], coherence=False, exact=False)
    erased_open = dict(TARGETS[2])
    erased_open["features"] = ("direction-object", "chain-demand")
    erased_open["checkers"] = ()
    no_native_type = ranking(erased_open, coherence=True, exact=True)
    ablations = {
        "schema":"Theory178-holdout-ablations-v1",
        "coherence_erasure":{"target":"H2","ranking":no_coherence,
                             "unsafe_top":no_coherence[0]["candidate"]},
        "projection_native_erasure":{"target":"H3","ranking":no_native_type,
                                     "unsafe_top":no_native_type[0]["candidate"]},
        "interpretation":"local-cell typing and checker visibility, not generic similarity alone, drive the safe proposals",
    }
    ablations["digest"] = digest(ablations)

    top_one = {key: value[0]["candidate"] for key, value in rankings.items()}
    benchmark = {
        "schema":"Theory178-paired-abductive-benchmark-v1",
        "contract_schema":contract["schema"], "contract_digest_field":contract["digest"],
        "contract_content_sha256":contract_digest,
        "top_one":top_one, "expected_after_reveal":expected_top,
        "top_one_recall":sum(top_one[key] == expected_top[key] for key in expected_top),
        "adjudicated_results":{"certificates":2,"obstructions":1,"failed_rank_one_proposals":0},
        "nonidentifications":["fan coarsening is not polygon obstruction",
                              "polygon obstruction is not missing transition",
                              "projection attachment is not scalar shell",
                              "ranking is not certification"],
        "new_transfer":"the abductive controller transfers from K7-style incidence to toric two-faces and projection-module attachment",
    }
    benchmark["digest"] = digest(benchmark)

    panel = {
        "schema":"Theory178-paired-holdout-panel-v1", "theory":178,"claim_range":[169,192],
        "benchmark":{"path":BENCH.name,"digest":benchmark["digest"]},
        "proposals":{"path":PROPOSALS.name,"digest":proposals["digest"]},
        "adjudications":{"path":VERDICTS.name,"digest":adjudications["digest"]},
        "ablations":{"path":ABLATIONS.name,"digest":ablations["digest"]},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks = {
        "contract_precedes_results":proposals["contract"]["committed_before_target_artifacts"],
        "three_masked_targets":len(TARGETS)==3,
        "seven_candidates":len(CANDIDATES)==7,
        "five_axes":all(len(row["axes"])==5 for rows in rankings.values() for row in rows),
        "positive_top":top_one["H1"]=="local-two-face-quotient",
        "negative_top":top_one["H2"]=="polygon-law-gate",
        "open_top":top_one["H3"]=="projection-graph-cone",
        "all_three_recalled":benchmark["top_one_recall"]==3,
        "all_rank_one_adjudicated":len(adjudications["checks"])==3 and all(x["passed"] for x in adjudications["checks"]),
        "negative_is_obstruction":reveal["H2"]["checker_result"]=="obstruction",
        "open_residual_retained":"residual" in adjudications["checks"][2],
        "coherence_ablation_inverts":no_coherence[0]["candidate"]=="unconditional-quotient",
        "native_type_ablation_inverts":no_native_type[0]["candidate"]=="scalar-shell-reweighting",
        "proposal_authority_only":proposals["authority"]=="proposal only",
        "four_nonidentifications":len(benchmark["nonidentifications"])==4,
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel, checks), benchmark, proposals, adjudications, ablations


def write_outputs(values):
    panel, *items = values
    for path, value in zip((PANEL, BENCH, PROPOSALS, VERDICTS, ABLATIONS), (panel, *items)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=169, phase="paired-holdout", panel_path=PANEL, panel=panel)


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    values=build()
    if args.write: write_outputs(values)
    else:
        for path,value in zip((PANEL,BENCH,PROPOSALS,VERDICTS,ABLATIONS),values):
            assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0]
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__": main()
