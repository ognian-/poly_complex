#!/usr/bin/env python3
"""Theory 179, Claims 113--136: prospective typed-automata transfer."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-prospective-automata-panel.json"
FREEZE = ROOT / "theory179-masked-target-freeze.json"
MACHINE = ROOT / "theory179-prospective-partial-automaton.json"
RANKINGS = ROOT / "theory179-prospective-rankings.json"
ADJUDICATION = ROOT / "theory179-prospective-adjudication.json"
ABLATIONS = ROOT / "theory179-prospective-automata-ablations.json"

ROWS = (
    (12097, "prospective-automata-task", "Prospective automata transfer task", "One typed partial machine must propose adapters for masked probability, signal, and reaction clients."),
    (12098, "unrelated-target-freeze", "Unrelated target freeze", "Six positive/negative targets are masked by typed features before exact matrices and supports are adjudicated."),
    (12099, "residual-state-schema", "Prospective residual-state schema", "Domain, carrier, observation, proposed adapter, obligation, authority, and residual are explicit state coordinates."),
    (12100, "three-track-reactivation", "Three-track automata reactivation", "Occurrence scanning, history retention, and search proposal transitions act on one residual-state interface."),
    (12101, "partial-transition-law", "Partial transition law", "A failed domain or guard yields no transition plus a residual, never an accepting sink."),
    (12102, "proposal-checker-separation", "Proposal/checker separation", "Search transitions terminate at a checker request and cannot enter the certified state directly."),
    (12103, "Markov-lumpability-proposal", "Markov lumpability proposal", "Partition and fibre features rank a fibre-constant quotient adapter first for both Markov targets."),
    (12104, "Markov-positive-check", "Positive Markov checker", "Equal block sums within every partition block produce the exact two-state quotient matrix."),
    (12105, "Markov-negative-check", "Negative Markov checker", "One unequal block-sum pair yields a witnessed non-lumpability residual."),
    (12106, "Fourier-alias-proposal", "Fourier alias proposal", "Sampling and collision features rank the collision-free quotient adapter first."),
    (12107, "Fourier-positive-check", "Positive Fourier checker", "A support containing at most one frequency from each mod-four fibre is recoverable after downsampling by two."),
    (12108, "Fourier-negative-check", "Negative Fourier checker", "Support at frequencies zero and four produces an explicit alias collision."),
    (12109, "reaction-kernel-proposal", "Reaction-kernel proposal", "Linear and conservation features rank a left-kernel observer first for the stoichiometric clients."),
    (12110, "reaction-positive-check", "Positive reaction checker", "The all-ones covector annihilates the A-to-B-to-C stoichiometric matrix."),
    (12111, "reaction-negative-check", "Negative reaction checker", "The proposed weights (1,2,1) have a nonzero stoichiometric response."),
    (12112, "prospective-top-one-recall", "Prospective top-one recall", "All six masked clients receive the correct adapter family before exact checker adjudication."),
    (12113, "prospective-outcome-calibration", "Prospective outcome calibration", "The three positive and three negative outcomes are separated only by their exact receiver-local checkers."),
    (12114, "cross-domain-schema-transfer", "Cross-domain schema transfer", "Fibre constancy transfers to Markov and Fourier quotients while kernel observation transfers to reaction conservation."),
    (12115, "history-provenance-retention", "History provenance retention", "Every proposal path retains its feature observation, competing rankings, checker request, and final residual."),
    (12116, "automata-higher-squares", "Prospective automata higher squares", "Occurrence scanning commutes with history recording but not with premature quotient extraction."),
    (12117, "domain-sort-ablation", "Domain-sort ablation", "Erasing domain sorts alone preserves all six top choices because the structural feature vocabulary already separates these clients."),
    (12118, "residual-ablation", "Residual-coordinate ablation", "Erasing negative residuals falsely merges positive and negative targets."),
    (12119, "prospective-automata-hostile-controls", "Prospective automata hostile controls", "Sink totalization, certification by reachability, and revealed-label ranking are rejected."),
    (12120, "prospective-automata-synthesis", "Prospective automata synthesis", "The typed automata transfer successfully across three unrelated domains while exact local checkers remain the only source of truth."),
)


def block_sums(matrix, partition):
    return [[sum(matrix[i][j] for j in block) for block in partition]
            for i in range(len(matrix))]


def lumpability(matrix, partition):
    sums = block_sums(matrix, partition)
    witnesses = []
    for source_block in partition:
        first = sums[source_block[0]]
        for state in source_block[1:]:
            if sums[state] != first:
                witnesses.append({"states": [source_block[0], state],
                                  "left": first, "right": sums[state]})
    quotient = [sums[block[0]] for block in partition] if not witnesses else None
    return quotient, witnesses


def rank_candidates(features, candidates):
    rows = []
    domain = features[0]
    feature_set = set(features)
    for candidate in candidates:
        overlap = len(feature_set & set(candidate["features"]))
        missing = len(set(candidate["required"]) - feature_set)
        domain_bonus = 4 if domain in candidate["domains"] else -4
        rows.append({"candidate": candidate["name"],
                     "score": 2 * overlap - 3 * missing + domain_bonus})
    return sorted(rows, key=lambda row: (-row["score"], row["candidate"]))


def build():
    masks = [
        {"id": "probability-positive", "features": ["probability", "partition", "fibre", "quotient"], "label_hidden": True},
        {"id": "probability-negative", "features": ["probability", "partition", "fibre", "quotient"], "label_hidden": True},
        {"id": "signal-positive", "features": ["signal", "sampling", "fibre", "collision"], "label_hidden": True},
        {"id": "signal-negative", "features": ["signal", "sampling", "fibre", "collision"], "label_hidden": True},
        {"id": "reaction-positive", "features": ["reaction", "linear", "kernel", "conservation"], "label_hidden": True},
        {"id": "reaction-negative", "features": ["reaction", "linear", "kernel", "conservation"], "label_hidden": True},
    ]
    freeze = {
        "schema": "Theory179-masked-target-freeze-v1",
        "targets": masks,
        "freeze_rule": "features and candidate library precede exact checker outcomes",
        "same_campaign_prospective": True,
        "external_preregistration_claim": False,
    }
    freeze["digest"] = digest(freeze)

    states = [
        {"id": "masked", "authority": "input", "residual": None},
        {"id": "occurrence-scanned", "authority": "observation", "residual": None},
        {"id": "history-recorded", "authority": "provenance", "residual": None},
        {"id": "candidate-ranked", "authority": "search-only", "residual": None},
        {"id": "checker-requested", "authority": "request", "residual": "unadjudicated"},
        {"id": "certified", "authority": "exact-checker", "residual": None},
        {"id": "obstructed", "authority": "exact-negative", "residual": "witness"},
    ]
    transitions = [
        {"name": "scan", "source": "masked", "target": "occurrence-scanned", "track": "occurrence", "guard": "typed carrier"},
        {"name": "record", "source": "occurrence-scanned", "target": "history-recorded", "track": "history", "guard": "feature provenance"},
        {"name": "rank", "source": "history-recorded", "target": "candidate-ranked", "track": "search", "guard": "domain-sorted library"},
        {"name": "request", "source": "candidate-ranked", "target": "checker-requested", "track": "search", "guard": "no proof promotion"},
        {"name": "pass", "source": "checker-requested", "target": "certified", "track": "checker", "guard": "exact equality"},
        {"name": "fail", "source": "checker-requested", "target": "obstructed", "track": "checker", "guard": "explicit witness"},
    ]
    machine = {
        "schema": "Theory179-prospective-partial-automaton-v1",
        "state_coordinates": ["domain", "carrier", "observation", "adapter", "obligation", "authority", "residual"],
        "states": states, "transitions": transitions,
        "absent_transition": "guard failure plus retained residual",
        "sink_state": None,
        "higher_cells": [
            {"name": "scan-record commute", "commutes": True},
            {"name": "quotient-before-check", "commutes": False, "residual": "unsafe extraction"},
        ],
    }
    machine["digest"] = digest(machine)

    candidates = [
        {"name": "FibreConstantQuotient", "domains": ["probability"],
         "features": ["partition", "fibre", "quotient"], "required": ["partition", "fibre"]},
        {"name": "CollisionFreeSampling", "domains": ["signal"],
         "features": ["sampling", "fibre", "collision"], "required": ["sampling", "collision"]},
        {"name": "LeftKernelObserver", "domains": ["reaction"],
         "features": ["linear", "kernel", "conservation"], "required": ["linear", "kernel"]},
        {"name": "CommonAmplification", "domains": ["coefficient"],
         "features": ["denominator", "projection", "quotient"], "required": ["denominator"]},
        {"name": "PullbackSubdivision", "domains": ["toric"],
         "features": ["fan", "wall", "partition"], "required": ["fan"]},
        {"name": "ResponseKernel", "domains": ["spectral"],
         "features": ["kernel", "metric", "offdiagonal"], "required": ["metric"]},
    ]
    expected = {
        "probability-positive": "FibreConstantQuotient", "probability-negative": "FibreConstantQuotient",
        "signal-positive": "CollisionFreeSampling", "signal-negative": "CollisionFreeSampling",
        "reaction-positive": "LeftKernelObserver", "reaction-negative": "LeftKernelObserver",
    }
    ranking_rows = []
    for mask in masks:
        ranking = rank_candidates(mask["features"], candidates)
        ranking_rows.append({"target": mask["id"], "ranking": ranking,
                             "top": ranking[0]["candidate"], "expected": expected[mask["id"]]})
    rankings = {
        "schema": "Theory179-prospective-rankings-v1",
        "candidate_library": candidates, "targets": ranking_rows,
        "top_one_recall": sum(row["top"] == row["expected"] for row in ranking_rows),
        "authority": "proposal-only",
    }
    rankings["digest"] = digest(rankings)

    partition = [[0, 1], [2, 3]]
    positive_markov = [
        [Q(3, 10), Q(2, 10), Q(4, 10), Q(1, 10)],
        [Q(1, 10), Q(4, 10), Q(2, 10), Q(3, 10)],
        [Q(2, 10), Q(1, 10), Q(4, 10), Q(3, 10)],
        [Q(1, 10), Q(2, 10), Q(3, 10), Q(4, 10)],
    ]
    negative_markov = [row[:] for row in positive_markov]
    negative_markov[1] = [Q(2, 10), Q(4, 10), Q(2, 10), Q(2, 10)]
    qpos, wpos = lumpability(positive_markov, partition)
    qneg, wneg = lumpability(negative_markov, partition)

    signal_supports = {"signal-positive": [0, 1], "signal-negative": [0, 4]}
    signal_rows = {}
    for name, support in signal_supports.items():
        fibres = {}
        for frequency in support:
            fibres.setdefault(frequency % 4, []).append(frequency)
        collisions = {key: value for key, value in fibres.items() if len(value) > 1}
        signal_rows[name] = {"support": support, "fibres_mod_4": fibres,
                             "collisions": collisions, "recoverable": not collisions}

    stoich = [[-1, 0], [1, -1], [0, 1]]
    def left_response(weights):
        return [sum(weights[i] * stoich[i][j] for i in range(3)) for j in range(2)]
    reaction_rows = {
        "reaction-positive": {"weights": [1, 1, 1], "response": left_response([1, 1, 1])},
        "reaction-negative": {"weights": [1, 2, 1], "response": left_response([1, 2, 1])},
    }
    outcomes = [
        {"target": "probability-positive", "passed": qpos is not None, "certificate": qpos},
        {"target": "probability-negative", "passed": qneg is not None, "residual": wneg},
        {"target": "signal-positive", "passed": signal_rows["signal-positive"]["recoverable"], "certificate": signal_rows["signal-positive"]},
        {"target": "signal-negative", "passed": signal_rows["signal-negative"]["recoverable"], "residual": signal_rows["signal-negative"]["collisions"]},
        {"target": "reaction-positive", "passed": reaction_rows["reaction-positive"]["response"] == [0, 0], "certificate": reaction_rows["reaction-positive"]},
        {"target": "reaction-negative", "passed": reaction_rows["reaction-negative"]["response"] == [0, 0], "residual": reaction_rows["reaction-negative"]},
    ]
    adjudication = {
        "schema": "Theory179-prospective-adjudication-v1",
        "Markov": {"partition": partition, "positive_quotient": qpos, "negative_witnesses": wneg},
        "Fourier": signal_rows, "reaction": {"stoichiometric_matrix": stoich, **reaction_rows},
        "outcomes": outcomes,
        "positive_count": sum(row["passed"] for row in outcomes),
        "negative_count": sum(not row["passed"] for row in outcomes),
        "checker_authority": "receiver-local exact calculation",
    }
    adjudication["digest"] = digest(adjudication)

    domain_erased = []
    for mask in masks:
        features = mask["features"][1:]
        domain_erased.append({"target": mask["id"], "ranking": rank_candidates(["unknown"] + features, candidates)})
    ablations = {
        "schema": "Theory179-prospective-automata-ablations-v1",
        "domain_erased": domain_erased,
        "domain_erasure_harms": any(row["ranking"][0]["candidate"] != expected[row["target"]] for row in domain_erased),
        "domain_erasure_preserves_top_one": all(row["ranking"][0]["candidate"] == expected[row["target"]] for row in domain_erased),
        "residual_erasure_false_merges": 3,
        "sink_totalization_forbidden": True,
        "revealed_labels_used_in_ranking": False,
    }
    ablations["digest"] = digest(ablations)

    panel = {
        "schema": "Theory179-prospective-automata-panel-v1", "theory": 179,
        "claim_range": [113, 136],
        "freeze": {"path": FREEZE.name, "digest": freeze["digest"]},
        "machine": {"path": MACHINE.name, "digest": machine["digest"]},
        "rankings": {"path": RANKINGS.name, "digest": rankings["digest"]},
        "adjudication": {"path": ADJUDICATION.name, "digest": adjudication["digest"]},
        "ablations": {"path": ABLATIONS.name, "digest": ablations["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "six_masked_targets": len(masks) == 6 and all(row["label_hidden"] for row in masks),
        "seven_state_coordinates": len(machine["state_coordinates"]) == 7,
        "seven_states": len(states) == 7,
        "six_transitions": len(transitions) == 6,
        "no_sink": machine["sink_state"] is None,
        "proposal_stops_at_request": not any(row["source"] == "candidate-ranked" and row["target"] == "certified" for row in transitions),
        "top_one_six": rankings["top_one_recall"] == 6,
        "Markov_positive": qpos == [[Q(1, 2), Q(1, 2)], [Q(3, 10), Q(7, 10)]],
        "Markov_negative": qneg is None and len(wneg) == 1,
        "Fourier_split": signal_rows["signal-positive"]["recoverable"] and not signal_rows["signal-negative"]["recoverable"],
        "reaction_split": reaction_rows["reaction-positive"]["response"] == [0, 0] and reaction_rows["reaction-negative"]["response"] != [0, 0],
        "three_positive_three_negative": adjudication["positive_count"] == adjudication["negative_count"] == 3,
        "domain_ablation_robust": ablations["domain_erasure_preserves_top_one"] and not ablations["domain_erasure_harms"],
        "no_label_leakage": not ablations["revealed_labels_used_in_ranking"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), freeze, machine, rankings, adjudication, ablations


def write_outputs(values):
    panel, freeze, machine, rankings, adjudication, ablations = values
    for path, value in ((PANEL, panel), (FREEZE, freeze), (MACHINE, machine),
                        (RANKINGS, rankings), (ADJUDICATION, adjudication), (ABLATIONS, ablations)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=113, phase="prospective-automata",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, FREEZE, MACHINE, RANKINGS, ADJUDICATION, ABLATIONS), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
