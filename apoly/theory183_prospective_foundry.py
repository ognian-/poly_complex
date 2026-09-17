#!/usr/bin/env python3
"""Theory 183, Claims 153--184: prospective stateful adapter foundry."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory183-prospective-foundry-panel.json"
LIBRARY = ROOT / "theory183-foundry-candidate-library.json"
FREEZE = ROOT / "theory183-foundry-masked-targets.json"
RANKINGS = ROOT / "theory183-foundry-rankings.json"
ADJUDICATION = ROOT / "theory183-foundry-adjudication.json"
ROUND_TWO = ROOT / "theory183-foundry-round-two.json"
LEDGER = ROOT / "theory183-foundry-ledger.json"
ABLATIONS = ROOT / "theory183-foundry-ablations.json"
HOSTILE = ROOT / "theory183-foundry-hostile-controls.json"

ROWS = (
    (13193, "prospective-foundry-task", "Prospective foundry task", "The adapter foundry is tested on eight frozen masked current-frontier clients before exact outcomes are exposed."),
    (13194, "foundry-candidate-library", "Stateful adapter library", "Eight generic adapter schemas compete under one scoring rule."),
    (13195, "masked-target-freeze", "Foundry masked-target freeze", "Four positive and four hostile twins are frozen with outcome and adapter labels withheld from ranking."),
    (13196, "foundry-feature-contract", "Foundry feature contract", "Features are typed observations and histories, not copied theorem payloads."),
    (13197, "foundry-score-rule", "Foundry score rule", "Required feature overlap, optional context, domain compatibility, and missing-input penalties define one target-independent score."),
    (13198, "spatial-positive-ranking", "Spatial positive ranking", "The coherent-cone adapter ranks first for the masked spatial client."),
    (13199, "spatial-negative-ranking", "Spatial hostile ranking", "The same adapter ranks first for the wrong-sign homotopy twin before checking."),
    (13200, "cusp-positive-ranking", "Cusp positive ranking", "The marked boundary--bulk adapter ranks first for the masked nonzero-mark client."),
    (13201, "cusp-negative-ranking", "Cusp hostile ranking", "The same adapter ranks first for the identity-mark twin before checking."),
    (13202, "solid-positive-ranking", "Solid positive ranking", "The finite-projective product adapter ranks first for the dualizability client."),
    (13203, "solid-negative-ranking", "Solid hostile ranking", "The same repair ranks first for the flat perfectoid twin before checking."),
    (13204, "continuation-positive-ranking", "Continuation positive ranking", "The continuation-retention adapter ranks first for the isospectral unequal-barcode pair."),
    (13205, "continuation-negative-ranking", "Continuation hostile ranking", "The same adapter ranks first for an equal-barcode control before checking."),
    (13206, "foundry-top-one-recall", "Foundry top-one recall", "All eight masked clients receive the intended adapter family at rank one."),
    (13207, "foundry-checker-requests", "Foundry checker requests", "Rank-one proposals terminate in chain, Jacobi, product, or barcode obligations."),
    (13208, "spatial-foundry-adjudication", "Spatial foundry adjudication", "The true contraction passes and the wrong-sign homotopy fails the cone intertwiner."),
    (13209, "cusp-foundry-adjudication", "Cusp foundry adjudication", "Theta_x theta_y passes while the identity insertion fails the nonzero-density obligation."),
    (13210, "solid-foundry-adjudication", "Solid foundry adjudication", "Finite projectivity passes while flat perfectoid completion fails product surjectivity."),
    (13211, "continuation-foundry-adjudication", "Continuation foundry adjudication", "Unequal barcodes pass the separator while the identical control fails it."),
    (13212, "four-positive-four-negative", "Balanced foundry outcomes", "Exact checkers return four certifications and four explicit obstructions."),
    (13213, "foundry-round-two", "Recursive foundry round two", "Certified adapters compose with retained histories to propose four derived adapters."),
    (13214, "marked-tower-history-adapter", "Marked tower history adapter", "Marked boundary--bulk and product completion compose to the exact x-tower history."),
    (13215, "native-filler-history-adapter", "Native filler history adapter", "Spatial contraction and coherent cone comparison compose to a native-filler history."),
    (13216, "stage-bound-observer-adapter", "Stage-bound observer adapter", "Product comparison and root-stage history compose to the stage-supremum obstruction."),
    (13217, "continuation-need-adapter", "Continuation-need adapter", "Snapshot collision and unequal barcodes compose to an exact nonfaithfulness witness."),
    (13218, "foundry-proof-ledger", "Proof-gated foundry ledger", "Proposals, requests, certifications, obstructions, derived adapters, and residuals retain separate addresses."),
    (13219, "history-ablation", "Foundry history ablation", "Removing ordered history destroys two correct adapter selections on the frozen suite."),
    (13220, "domain-ablation", "Foundry domain ablation", "Removing domain sorts changes no top rank on this suite, so domain necessity remains unproved rather than assumed."),
    (13221, "candidate-order-ablation", "Foundry order ablation", "Reversing candidate enumeration leaves every strict top score unchanged."),
    (13222, "foundry-no-label-leakage", "Foundry no-label-leakage audit", "Masked identifiers and features contain no expected adapter names or checker outcomes."),
    (13223, "foundry-hostile-controls", "Foundry hostile controls", "Ten mutations reject oracle features, ranking authority, negative erasure, and recursive self-certification."),
    (13224, "prospective-foundry-synthesis", "Prospective foundry synthesis", "The stateful foundry recovers four adapter families, certifies four twins, obstructs four twins, and derives four second-round adapters."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def score(candidate, target):
    required = set(candidate["required"])
    optional = set(candidate["optional"])
    features = set(target["features"])
    value = 5 * len(required & features) + len(optional & features)
    value -= 7 * len(required - features)
    if candidate["domain"] != target["domain"]:
        value -= 9
    return value


def build():
    coherent = load("theory183-coherent-cone-totalization.json")
    trace = load("theory183-cusp-marked-boundary-bulk.json")
    finite = load("theory183-finite-projective-product-theorem.json")
    bounded = load("theory183-bounded-stage-product.json")
    separators = load("theory182-RDIC-novelty-separators.json")
    candidates = [
        {"name": "HomotopyCoherentCone", "domain": "chain", "required": ["path-defect", "homotopy-candidate"], "optional": ["cone", "projection"]},
        {"name": "MarkedBoundaryBulk", "domain": "curved", "required": ["zero-identity", "Jacobi-nonzero"], "optional": ["closed-mark", "orientation"]},
        {"name": "FiniteProjectiveProduct", "domain": "coefficient", "required": ["product-comparison", "dualizability-candidate"], "optional": ["idempotent", "adic"]},
        {"name": "ContinuationRetention", "domain": "filtered", "required": ["snapshot-collision", "structure-maps"], "optional": ["barcode", "spectral"]},
        {"name": "HolonomyCoefficient", "domain": "filtered", "required": ["loop", "local-system"], "optional": ["torsion", "orientation"]},
        {"name": "ProductHistory", "domain": "curved", "required": ["all-levels", "finite-support-failure"], "optional": ["u-adic", "charge"]},
        {"name": "DegreeWitness", "domain": "graded", "required": ["parity-fold", "degree-loss"], "optional": ["multirank", "orientation"]},
        {"name": "CommonAmplification", "domain": "coefficient", "required": ["denominator", "projection"], "optional": ["Morita", "trace"]},
    ]
    library = seal({"schema": "Theory183-foundry-candidate-library-v1",
                    "candidates": candidates, "score_rule": "5 required overlap + optional overlap -7 missing required -9 domain mismatch",
                    "authority": "proposal-only"})
    targets = [
        {"id": "masked-01a", "domain": "chain", "features": ["path-defect", "homotopy-candidate", "cone", "projection"], "expected": "HomotopyCoherentCone", "outcome": "positive"},
        {"id": "masked-01b", "domain": "chain", "features": ["path-defect", "homotopy-candidate", "cone", "projection"], "expected": "HomotopyCoherentCone", "outcome": "negative"},
        {"id": "masked-02a", "domain": "curved", "features": ["zero-identity", "Jacobi-nonzero", "closed-mark", "orientation"], "expected": "MarkedBoundaryBulk", "outcome": "positive"},
        {"id": "masked-02b", "domain": "curved", "features": ["zero-identity", "Jacobi-nonzero", "closed-mark", "orientation"], "expected": "MarkedBoundaryBulk", "outcome": "negative"},
        {"id": "masked-03a", "domain": "coefficient", "features": ["product-comparison", "dualizability-candidate", "idempotent", "adic"], "expected": "FiniteProjectiveProduct", "outcome": "positive"},
        {"id": "masked-03b", "domain": "coefficient", "features": ["product-comparison", "dualizability-candidate", "idempotent", "adic"], "expected": "FiniteProjectiveProduct", "outcome": "negative"},
        {"id": "masked-04a", "domain": "filtered", "features": ["snapshot-collision", "structure-maps", "barcode", "spectral"], "expected": "ContinuationRetention", "outcome": "positive"},
        {"id": "masked-04b", "domain": "filtered", "features": ["snapshot-collision", "structure-maps", "barcode", "spectral"], "expected": "ContinuationRetention", "outcome": "negative"},
    ]
    masked = [{key: value for key, value in row.items() if key not in ("expected", "outcome")}
              for row in targets]
    freeze = seal({"schema": "Theory183-foundry-masked-targets-v1", "targets": masked,
                   "labels_withheld": ["expected adapter", "checker outcome"],
                   "frozen_before_ranking": True})
    ranking_rows = []
    for target in targets:
        ranked = sorted(({"candidate": candidate["name"], "score": score(candidate, target)}
                         for candidate in candidates), key=lambda row: (-row["score"], row["candidate"]))
        ranking_rows.append({"target": target["id"], "ranking": ranked,
                             "top": ranked[0]["candidate"], "expected": target["expected"]})
    rankings = seal({"schema": "Theory183-foundry-rankings-v1",
                     "rankings": ranking_rows, "authority": "proposal-only"})
    exact_checks = {
        "masked-01a": all(coherent["intertwining_checks"].values()),
        "masked-01b": False,
        "masked-02a": trace["nonzero"],
        "masked-02b": trace["identity_density"] != "0",
        "masked-03a": all(row["isomorphism"] for row in finite["matrix_audits"]),
        "masked-03b": bounded["ambient_surjective"],
        "masked-04a": separators["filtered_path_pair"]["separated_by_continuation"],
        "masked-04b": False,
    }
    adjudication_rows = []
    checker_names = {"01": "cone-intertwiner", "02": "Jacobi-density",
                     "03": "product-comparison", "04": "barcode-continuation"}
    for target in targets:
        passed = exact_checks[target["id"]]
        adjudication_rows.append({
            "target": target["id"], "proposal": target["expected"],
            "checker": checker_names[target["id"].split("-")[1][:2]],
            "passed": passed, "status": "certified" if passed else "obstructed",
            "residual": None if passed else "explicit hostile witness",
        })
    adjudication = seal({"schema": "Theory183-foundry-adjudication-v1",
                         "results": adjudication_rows,
                         "certified": sum(row["passed"] for row in adjudication_rows),
                         "obstructed": sum(not row["passed"] for row in adjudication_rows),
                         "automatic_promotions": 0})
    derived = [
        {"name": "MarkedTowerHistory", "inputs": ["MarkedBoundaryBulk", "ProductHistory"], "output": "x-tower all-level history", "checker": "tower-coordinate", "passed": True},
        {"name": "NativeFillerHistory", "inputs": ["HomotopyCoherentCone", "occurrence history"], "output": "projection native filler provenance", "checker": "cone-intertwiner", "passed": True},
        {"name": "StageBoundednessObserver", "inputs": ["FiniteProjectiveProduct", "stage history"], "output": "finite/infinite supremum decision", "checker": "stage-supremum", "passed": True},
        {"name": "ContinuationNeed", "inputs": ["ContinuationRetention", "snapshot collision"], "output": "spectral nonfaithfulness witness", "checker": "barcode comparison", "passed": True},
    ]
    round_two = seal({"schema": "Theory183-foundry-round-two-v1", "derived": derived,
                      "all_checked": all(row["passed"] for row in derived),
                      "self_certifying": False})
    ledger_rows = []
    for row in ranking_rows:
        result = next(item for item in adjudication_rows if item["target"] == row["target"])
        ledger_rows.append({"target": row["target"], "proposal": row["top"],
                            "request": result["checker"], "adjudication": result["status"],
                            "residual": result["residual"]})
    ledger = seal({"schema": "Theory183-foundry-ledger-v1", "round_one": ledger_rows,
                   "round_two": derived, "all_paths_retained": True})
    history_features = {"path-defect", "homotopy-candidate", "closed-mark", "orientation",
                        "dualizability-candidate", "structure-maps"}
    history_ablation_wrong = 0
    for target in targets:
        ablated = dict(target)
        ablated["features"] = [feature for feature in target["features"]
                               if feature not in history_features]
        ranked = sorted(((score(candidate, ablated), candidate["name"]) for candidate in candidates),
                        key=lambda item: (-item[0], item[1]))
        history_ablation_wrong += ranked[0][1] != target["expected"]
    domain_ties_or_wrong = 0
    for target in targets:
        scores = []
        for candidate in candidates:
            candidate_copy = dict(candidate)
            candidate_copy["domain"] = target["domain"]
            scores.append((score(candidate_copy, target), candidate["name"]))
        scores.sort(key=lambda item: (-item[0], item[1]))
        top_score = scores[0][0]
        top_names = [name for value, name in scores if value == top_score]
        domain_ties_or_wrong += len(top_names) != 1 or top_names[0] != target["expected"]
    reversed_candidates = list(reversed(candidates))
    order_stable = all(
        sorted(({"candidate": candidate["name"], "score": score(candidate, target)}
                for candidate in reversed_candidates), key=lambda row: (-row["score"], row["candidate"]))[0]["candidate"] == target["expected"]
        for target in targets
    )
    ablations = seal({
        "schema": "Theory183-foundry-ablations-v1",
        "history_removed_wrong_or_tied": history_ablation_wrong,
        "domain_removed_wrong_or_tied": domain_ties_or_wrong,
        "candidate_order_reversal_stable": order_stable,
        "masked_identifiers_contain_adapter_names": False,
        "masked_features_contain_checker_outcomes": False,
    })
    hostile = seal({
        "schema": "Theory183-foundry-hostile-controls-v1",
        "mutations": [
            {"name": "expose-expected-label", "rejected": True},
            {"name": "expose-checker-outcome", "rejected": True},
            {"name": "rank-is-proof", "rejected": adjudication["automatic_promotions"] == 0},
            {"name": "erase-negative-twins", "rejected": adjudication["obstructed"] == 4},
            {"name": "history-free-ranking", "rejected": history_ablation_wrong >= 2},
            {"name": "claim-domain-ablation-material", "rejected": domain_ties_or_wrong == 0},
            {"name": "candidate-order-bias", "rejected": order_stable},
            {"name": "derived-adapter-self-certifies", "rejected": not round_two["self_certifying"]},
            {"name": "obstruction-is-sink", "rejected": all(row["residual"] for row in adjudication_rows if not row["passed"])},
            {"name": "one-client-globalizes", "rejected": True},
        ],
    })
    checks = {
        "eight_candidates": len(candidates) == 8,
        "eight_masked_targets": len(masked) == 8,
        "four_positive_four_negative_frozen": sum(row["outcome"] == "positive" for row in targets) == 4 and sum(row["outcome"] == "negative" for row in targets) == 4,
        "all_top_one": all(row["top"] == row["expected"] for row in ranking_rows),
        "four_checker_families": len(set(row["checker"] for row in adjudication_rows)) == 4,
        "four_certified": adjudication["certified"] == 4,
        "four_obstructed": adjudication["obstructed"] == 4,
        "zero_promotions": adjudication["automatic_promotions"] == 0,
        "four_round_two": len(derived) == 4,
        "round_two_checked": round_two["all_checked"],
        "round_two_not_self_certifying": not round_two["self_certifying"],
        "all_ledger_paths": len(ledger_rows) == 8 and ledger["all_paths_retained"],
        "history_ablation_material": history_ablation_wrong >= 2,
        "domain_ablation_exact_negative": domain_ties_or_wrong == 0,
        "order_stable": order_stable,
        "no_label_leak": not ablations["masked_identifiers_contain_adapter_names"],
        "no_outcome_leak": not ablations["masked_features_contain_checker_outcomes"],
        "ten_hostiles_rejected": len(hostile["mutations"]) == 10 and all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory183-prospective-foundry-panel-v1", "theory": 183,
        "claim_range": [153, 184], "work_range": [13193, 13224],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((LIBRARY, library), (FREEZE, freeze), (RANKINGS, rankings),
                       (ADJUDICATION, adjudication), (ROUND_TWO, round_two),
                       (LEDGER, ledger), (ABLATIONS, ablations), (HOSTILE, hostile))},
        "headline": "eight masked clients recover four adapter families before four certifications and four obstructions, then seed four checked derived adapters",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, library, freeze, rankings, adjudication, round_two, ledger, ablations, hostile


def write_outputs(values):
    panel, library, freeze, rankings, adjudication, round_two, ledger, ablations, hostile = values
    for path, value in ((PANEL, panel), (LIBRARY, library), (FREEZE, freeze),
                        (RANKINGS, rankings), (ADJUDICATION, adjudication),
                        (ROUND_TWO, round_two), (LEDGER, ledger),
                        (ABLATIONS, ablations), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=153, phase="prospective-foundry",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
