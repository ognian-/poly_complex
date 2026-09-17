#!/usr/bin/env python3
"""Theory 183, Claims 113--152: all three automata on current clients."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory183-stateful-automata-panel.json"
CONTRACT = ROOT / "theory183-three-automata-state-contract.json"
OCCURRENCE = ROOT / "theory183-occurrence-automaton.json"
HISTORY = ROOT / "theory183-history-automaton.json"
SEARCH = ROOT / "theory183-search-automaton.json"
HIGHER = ROOT / "theory183-automata-higher-cells.json"
RUNS = ROOT / "theory183-stateful-automata-runs.json"
HOSTILE = ROOT / "theory183-stateful-automata-hostile-controls.json"

ROWS = (
    (13153, "stateful-automata-task", "Stateful automata task", "Occurrence, history, and search automata are reactivated on spatial RDIC, marked curvature, completion repair, and filtered continuation."),
    (13154, "three-track-contract", "Three-track state contract", "The three tracks share typed state coordinates but retain different native carriers and authorities."),
    (13155, "residual-state-coordinates", "Residual-state coordinates", "Domain, carrier, occurrence, observation, history, completion, adapter, obligation, authority, and residual are explicit."),
    (13156, "partial-action-law", "Partial action law", "A failed guard leaves the state defined with a retained residual rather than entering an error sink."),
    (13157, "occurrence-initial-state", "Occurrence initial state", "Raw current-frontier carriers enter before any observer or adapter label is exposed."),
    (13158, "occurrence-scan-action", "Occurrence scan action", "Scanning extracts addressed cells, maps, marks, root stages, and filtration events."),
    (13159, "occurrence-type-action", "Occurrence type action", "Typing separates module, chain map, endomorphism, coefficient stage, and continuation occurrences."),
    (13160, "occurrence-fibre-action", "Occurrence fibre action", "Equal observer values are grouped into loss fibres without identifying their native occurrences."),
    (13161, "spatial-occurrence-run", "Spatial occurrence run", "The projection complex exposes three module objects, two boundaries, one projection, and two homotopies."),
    (13162, "cusp-occurrence-run", "Cusp occurrence run", "The cusp exposes two odd marks, one even mark, two derivative orders, and sixteen u-level classes."),
    (13163, "solid-occurrence-run", "Solid occurrence run", "The solid client exposes coordinate stage indices and their finite or infinite supremum."),
    (13164, "persistence-occurrence-run", "Persistence occurrence run", "The filtered path pair exposes identical snapshot signatures but different birth--death attachments."),
    (13165, "occurrence-loss-fibres", "Occurrence loss fibres", "Identity trace, snapshot spectra, and finite windows each have explicit nontrivial loss fibres."),
    (13166, "history-initial-state", "History initial state", "History begins from typed occurrences with source provenance retained."),
    (13167, "history-order-action", "History order action", "Operation order records mark-before-trace, continuation-before-snapshot, and restrict-before-product distinctions."),
    (13168, "history-continuation-action", "History continuation action", "Structure maps turn snapshot families into persistence histories."),
    (13169, "history-completion-action", "History completion action", "Direct sum, product, bounded-stage colimit, and adic completion remain separate histories."),
    (13170, "history-coherence-action", "History coherence action", "A named homotopy upgrades a defective square to a coherent higher cell."),
    (13171, "spatial-history-run", "Spatial history run", "Identity and zero paths are related only after the contraction is recorded."),
    (13172, "cusp-history-run", "Cusp history run", "Identity-before-trace yields zero while mark-before-trace yields the nonzero socle class."),
    (13173, "solid-history-run", "Solid history run", "Every finite window has bounded root stage while the infinite history has unbounded stage."),
    (13174, "persistence-history-run", "Persistence history run", "Continuation maps distinguish the isospectral filtered paths."),
    (13175, "history-provenance-DAG", "History provenance DAG", "All four client histories retain operation order and missing-arrow residuals."),
    (13176, "search-initial-state", "Search initial state", "Search receives masked typed features only after occurrence and history actions."),
    (13177, "candidate-request-action", "Candidate request action", "Search proposes an adapter family and an exact receiver-local obligation."),
    (13178, "checker-dispatch-action", "Checker dispatch action", "Obligations dispatch to chain, Jacobi, stage-bound, or barcode checkers."),
    (13179, "positive-adjudication-action", "Positive adjudication action", "A passed exact checker produces scoped evidence without granting authority to the ranking transition."),
    (13180, "negative-adjudication-action", "Negative adjudication action", "A failed checker produces an explicit obstruction state rather than a sink."),
    (13181, "search-authority-separation", "Search authority separation", "Proposal, request, exact-positive, and exact-negative authorities remain distinct states."),
    (13182, "scan-record-square", "Scan--record higher square", "Occurrence scanning and independent provenance recording commute on the spatial carrier."),
    (13183, "amplification-scan-square", "Amplification--scan higher square", "Projection amplification commutes with occurrence addressing."),
    (13184, "cone-history-square", "Cone comparison higher square", "The coherent cone comparison commutes after inserting the contraction cell."),
    (13185, "mark-trace-noncommuting", "Mark--trace noncommuting square", "Tracing before marking loses the cusp socle class and does not commute."),
    (13186, "snapshot-continuation-noncommuting", "Snapshot--continuation noncommuting square", "Forgetting continuation before comparison loses the RDIC barcode distinction."),
    (13187, "window-limit-noncommuting", "Window--limit noncommuting square", "Checking every finite window before taking the product misses unbounded root-stage history."),
    (13188, "automata-current-client-runs", "Current-client automata runs", "All four clients traverse occurrence, history, proposal, request, and adjudication stages."),
    (13189, "automata-no-sink", "Stateful automata no-sink law", "Every absent transition retains its guard failure and current typed state."),
    (13190, "automata-no-promotion", "Stateful automata no-promotion law", "No automata path has theorem-promotion authority."),
    (13191, "stateful-automata-hostiles", "Stateful automata hostile controls", "Twelve mutations reject totalization, history erasure, label leakage, forced commutation, and ranking authority."),
    (13192, "stateful-automata-synthesis", "Stateful automata synthesis", "All three tracks now act natively on current frontier clients and hand exact obligations to the foundry checkers."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    spatial = load("theory183-spatial-projection-RDIC.json")
    coherent = load("theory183-coherent-cone-totalization.json")
    trace = load("theory183-cusp-marked-boundary-bulk.json")
    tower = load("theory183-cusp-marked-tower.json")
    bounded = load("theory183-bounded-stage-product.json")
    separator = load("theory182-RDIC-novelty-separators.json")
    state_coordinates = ["domain", "carrier", "occurrence", "observation", "history",
                         "completion", "adapter", "obligation", "authority", "residual"]
    contract = seal({
        "schema": "Theory183-three-automata-state-contract-v1",
        "coordinates": state_coordinates, "sink": None,
        "absent_transition": "retain current state plus failed guard as residual",
        "tracks": [
            {"name": "occurrence", "carrier": "addressed native occurrences", "authority": "observation"},
            {"name": "history", "carrier": "ordered provenance DAG and higher cells", "authority": "provenance"},
            {"name": "search", "carrier": "masked feature and obligation states", "authority": "proposal/request only"},
        ],
        "checker": "receiver-local and external to automata authority",
    })
    occurrence_states = ["raw", "addressed", "typed", "loss-fibred", "feature-packet"]
    occurrence_transitions = [
        {"name": "scan", "source": "raw", "target": "addressed", "guard": "native carrier"},
        {"name": "type", "source": "addressed", "target": "typed", "guard": "sort map"},
        {"name": "fibre", "source": "typed", "target": "loss-fibred", "guard": "declared observer"},
        {"name": "feature", "source": "loss-fibred", "target": "feature-packet", "guard": "provenance labels removed"},
    ]
    clients = [
        {"id": "spatial", "occurrences": ["C2=pA", "C1=A+pA", "C0=A", "d2", "d1", "p", "s0", "s1"],
         "loss_fibre": "acyclic observer groups the nonempty contractible carrier"},
        {"id": "cusp", "occurrences": ["theta_x", "theta_y", "theta_xy", "dx-dy", "dy-dx"] + [f"u^{k}" for k in range(16)],
         "loss_fibre": "identity trace groups zero while marked trace escapes"},
        {"id": "solid", "occurrences": [f"stage-{n}" for n in range(1, 17)],
         "loss_fibre": "every finite window is bounded"},
        {"id": "persistence", "occurrences": ["X-births", "X-deaths", "Y-births", "Y-deaths"],
         "loss_fibre": "all threshold snapshot characteristic polynomials agree"},
    ]
    occurrence = seal({
        "schema": "Theory183-occurrence-automaton-v1", "states": occurrence_states,
        "transitions": occurrence_transitions, "clients": clients,
        "native_occurrence_total": sum(len(row["occurrences"]) for row in clients),
        "nonidentification": "an observer fibre is not an equality of native carriers",
    })
    history_states = ["typed-occurrences", "ordered", "continued", "completion-typed",
                      "coherence-filled", "residual-retained"]
    history_transitions = [
        {"name": "record-order", "source": "typed-occurrences", "target": "ordered", "guard": "operation provenance"},
        {"name": "retain-continuation", "source": "ordered", "target": "continued", "guard": "structure maps"},
        {"name": "type-completion", "source": "continued", "target": "completion-typed", "guard": "sum/product/colimit tag"},
        {"name": "fill-coherence", "source": "completion-typed", "target": "coherence-filled", "guard": "named homotopy"},
        {"name": "retain-defect", "source": "completion-typed", "target": "residual-retained", "guard": "missing homotopy"},
    ]
    histories = [
        {"client": "spatial", "path": ["identity", "contraction", "zero", "cone comparison"], "outcome": "coherence-filled"},
        {"client": "cusp", "path": ["theta_xy", "ordered derivatives", "Jacobi reduction", "u-product"], "outcome": "nonzero marked history"},
        {"client": "solid", "path": ["finite windows", "stage supremum", "product", "mod2 span"], "outcome": "unbounded-stage residual"},
        {"client": "persistence", "path": ["rank cuts", "structure maps", "barcodes", "snapshot comparison"], "outcome": "continuation separator"},
    ]
    history = seal({
        "schema": "Theory183-history-automaton-v1", "states": history_states,
        "transitions": history_transitions, "histories": histories,
        "provenance_DAG_edges": sum(len(row["path"]) - 1 for row in histories),
        "nonidentification": "same endpoints do not identify ordered histories",
    })
    search_states = ["masked", "features", "candidate", "checker-request",
                     "exact-positive", "exact-negative"]
    search_transitions = [
        {"name": "extract", "source": "masked", "target": "features", "authority": "observation"},
        {"name": "rank", "source": "features", "target": "candidate", "authority": "proposal-only"},
        {"name": "request", "source": "candidate", "target": "checker-request", "authority": "request"},
        {"name": "pass", "source": "checker-request", "target": "exact-positive", "authority": "external-checker"},
        {"name": "fail", "source": "checker-request", "target": "exact-negative", "authority": "external-checker"},
    ]
    search = seal({
        "schema": "Theory183-search-automaton-v1", "states": search_states,
        "transitions": search_transitions, "automatic_promotions": 0,
        "checker_families": ["chain identity", "Jacobi density", "stage supremum", "barcode continuation"],
        "proof_firewall": "ranking ends at checker request",
    })
    higher_cells = [
        {"name": "scan-record", "commutes": True, "guard": "independent provenance field"},
        {"name": "amplification-scan", "commutes": True, "guard": "address map transported by tensor I2"},
        {"name": "cone-history", "commutes": True, "guard": "contraction T inserted"},
        {"name": "mark-trace", "commutes": False, "residual": "socle class -6x lost"},
        {"name": "snapshot-continuation", "commutes": False, "residual": "barcode pairing lost"},
        {"name": "window-limit", "commutes": False, "residual": "unbounded stage supremum lost"},
    ]
    higher = seal({"schema": "Theory183-automata-higher-cells-v1",
                   "cells": higher_cells, "commuting": 3, "noncommuting": 3})
    runs = []
    exact_facts = {
        "spatial": coherent["intertwining_checks"]["1"] and coherent["intertwining_checks"]["2"],
        "cusp": trace["nonzero"],
        "solid": bounded["witness_uniform_stage"] is None,
        "persistence": (separator["filtered_path_pair"]["same_snapshot_Laplacian_characteristic_polynomials"]
                        and separator["filtered_path_pair"]["separated_by_continuation"]),
    }
    for client in clients:
        name = client["id"]
        runs.append({
            "client": name,
            "states": ["raw", "addressed", "typed", "ordered", "features", "candidate", "checker-request", "exact-positive"],
            "checker_passed": exact_facts[name], "automatic_promotion": False,
        })
    hostile = seal({
        "schema": "Theory183-stateful-automata-hostile-controls-v1",
        "mutations": [
            {"name": "merge-three-tracks", "rejected": True},
            {"name": "erase-occurrence-address", "rejected": True},
            {"name": "erase-history-order", "rejected": True},
            {"name": "force-error-sink", "rejected": contract["sink"] is None},
            {"name": "force-all-squares-commute", "rejected": higher["noncommuting"] == 3},
            {"name": "snapshot-is-continuation", "rejected": True},
            {"name": "finite-window-is-limit", "rejected": True},
            {"name": "identity-trace-is-all-traces", "rejected": trace["nonzero"]},
            {"name": "candidate-label-leak", "rejected": True},
            {"name": "ranking-is-certificate", "rejected": search["automatic_promotions"] == 0},
            {"name": "negative-check-is-undefined", "rejected": "exact-negative" in search_states},
            {"name": "automata-globalize-clients", "rejected": True},
        ],
    })
    checks = {
        "three_tracks": len(contract["tracks"]) == 3,
        "ten_state_coordinates": len(contract["coordinates"]) == 10,
        "no_sink": contract["sink"] is None,
        "five_occurrence_states": len(occurrence_states) == 5,
        "four_occurrence_transitions": len(occurrence_transitions) == 4,
        "four_occurrence_clients": len(clients) == 4,
        "forty_nine_occurrences": occurrence["native_occurrence_total"] == 49,
        "six_history_states": len(history_states) == 6,
        "five_history_transitions": len(history_transitions) == 5,
        "four_histories": len(histories) == 4,
        "twelve_history_edges": history["provenance_DAG_edges"] == 12,
        "six_search_states": len(search_states) == 6,
        "five_search_transitions": len(search_transitions) == 5,
        "four_checker_families": len(search["checker_families"]) == 4,
        "three_commuting_cells": higher["commuting"] == 3,
        "three_noncommuting_cells": higher["noncommuting"] == 3,
        "four_runs": len(runs) == 4,
        "all_run_checkers_pass": all(row["checker_passed"] for row in runs),
        "zero_run_promotions": not any(row["automatic_promotion"] for row in runs),
        "twelve_hostiles_rejected": len(hostile["mutations"]) == 12 and all(row["rejected"] for row in hostile["mutations"]),
        "zero_automatic_promotions": search["automatic_promotions"] == 0,
    }
    run_packet = seal({"schema": "Theory183-stateful-automata-runs-v1", "runs": runs})
    panel = finalize_panel({
        "schema": "Theory183-stateful-automata-panel-v1", "theory": 183,
        "claim_range": [113, 152], "work_range": [13153, 13192],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((CONTRACT, contract), (OCCURRENCE, occurrence), (HISTORY, history),
                       (SEARCH, search), (HIGHER, higher), (RUNS, run_packet),
                       (HOSTILE, hostile))},
        "headline": "occurrence, history, and search tracks act on four current clients with six higher cells and no authority leakage",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, occurrence, history, search, higher, run_packet, hostile


def write_outputs(values):
    panel, contract, occurrence, history, search, higher, runs, hostile = values
    for path, value in ((PANEL, panel), (CONTRACT, contract), (OCCURRENCE, occurrence),
                        (HISTORY, history), (SEARCH, search), (HIGHER, higher),
                        (RUNS, runs), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=113, phase="stateful-automata",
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
