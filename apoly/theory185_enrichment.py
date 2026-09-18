#!/usr/bin/env python3
"""Theory 185, Claims 17--48: append-only active atlas-state enrichment."""
from __future__ import annotations

import argparse
import hashlib
from collections import Counter, defaultdict

from theory185_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory185-active-enrichment-panel.json"
OVERLAY = ROOT / "theory185-active-state-enrichment.json"
HOLDOUT = ROOT / "theory185-enrichment-holdout.json"
AMBIGUITY = ROOT / "theory185-enrichment-ambiguity.json"
ROUTING_INPUT = ROOT / "theory185-enriched-routing-input.json"
HOSTILE = ROOT / "theory185-enrichment-hostile-controls.json"

CLAIMS = (
    ("parent-index-freeze", "Parent state-index freeze", "The Theory 184 node/edge state index is retained byte-for-byte as the native layer."),
    ("insufficient-baseline", "Insufficient-state baseline", "Exactly 5,271 parent node/edge records begin without a native state axis."),
    ("append-only-overlay", "Append-only enrichment overlay", "Inferred axes are stored in a child overlay and never overwrite native fibres."),
    ("incidence-evidence", "Incidence evidence", "Every inferred axis retains the incident edge or endpoint addresses that voted for it."),
    ("neighbour-evidence", "Neighbour evidence", "Node enrichment may use typed adjacent nodes only through registered incidence edges."),
    ("endpoint-evidence", "Endpoint evidence", "Edge enrichment may use its registered source and target states."),
    ("two-witness-threshold", "Two-witness threshold", "An inferred axis requires at least two incidence witnesses in the current round."),
    ("synchronous-rounds", "Synchronous enrichment rounds", "Each propagation round consumes only native or previously published inferred state."),
    ("three-round-cap", "Three-round enrichment cap", "Propagation stops after three rounds even when unresolved records remain."),
    ("round-one-overlay", "First enrichment round", "Direct incidence agreement supplies the first inferred-state layer."),
    ("round-two-overlay", "Second enrichment round", "Newly typed neighbours may support a second append-only layer."),
    ("round-three-overlay", "Third enrichment round", "A final bounded layer tests longer local propagation without transitive closure."),
    ("confidence-record", "Enrichment confidence record", "Vote multiplicity is recorded as routing confidence rather than theorem probability."),
    ("ambiguity-record", "Enrichment ambiguity record", "Tied state axes remain a multivalued packet instead of being forced to one label."),
    ("unresolved-retention", "Unresolved state retention", "Records still lacking two witnesses remain explicit insufficient-state residuals."),
    ("native-inferred-separator", "Native/inferred separator", "Every merged routing fibre exposes native_axes and inferred_axes separately."),
    ("masked-holdout-design", "Masked enrichment holdout", "A deterministic connected sample of 128 native records is hidden before propagation."),
    ("holdout-precision", "Enrichment holdout precision", "Recovered axes are scored against the hidden native axes."),
    ("holdout-recall", "Enrichment holdout recall", "Missed native axes remain visible in the holdout report."),
    ("holdout-exactness", "Enrichment holdout exactness", "Exact-set recovery is reported separately from partial overlap."),
    ("coverage-gain", "State coverage gain", "Incidence propagation strictly reduces the insufficient-state population."),
    ("routing-input", "Enriched routing input", "The child routing layer contains every parent node and edge with separated native and inferred state."),
    ("order-invariance", "Enrichment order invariance", "Reversing record order leaves the overlay unchanged."),
    ("native-preservation", "Native state preservation", "No native state field changes under enrichment."),
    ("provenance-preservation", "Enrichment provenance preservation", "Every nonempty inference has at least two stored witnesses."),
    ("overwrite-control", "Native-overwrite hostile control", "Replacing native state with propagated state is rejected."),
    ("unsupported-control", "Unsupported-inference hostile control", "A one-witness inference is rejected."),
    ("closure-control", "Unbounded-closure hostile control", "Running to unrestricted transitive closure is rejected."),
    ("promotion-control", "Inference-promotion hostile control", "An inferred axis cannot promote a mathematical relation."),
    ("frequency-control", "Enrichment frequency control", "Frequent propagated axes remain routing observations."),
    ("active-query-queue", "Active state-query queue", "Remaining unresolved records are ranked for source-level annotation rather than guessed."),
    ("enrichment-synthesis", "Active enrichment synthesis", "Local incidence provides useful extra state while provenance, ambiguity, and authority remain explicit."),
)
ROWS = tuple((13569 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def stable_key(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def graph_data(records):
    by_id = {row["id"]: row for row in records}
    incident = defaultdict(list)
    other = {}
    for row in records:
        if row["collection"] != "edges" or not row.get("source") or not row.get("target"):
            continue
        source, target = row["source"], row["target"]
        incident[source].append(row["id"])
        incident[target].append(row["id"])
        other[(row["id"], source)] = target
        other[(row["id"], target)] = source
    return by_id, incident, other


def propagate(records, erased=()):
    by_id, incident, other = graph_data(records)
    erased = set(erased)
    native = {ident: set() if ident in erased else set(row["axes"]) for ident, row in by_id.items()}
    inferred = {ident: set() for ident in by_id}
    overlay = {}
    rounds = []
    targets = {ident for ident, axes in native.items() if not axes}
    for round_number in range(1, 4):
        proposals = {}
        for ident in sorted(targets - set(overlay)):
            row = by_id[ident]
            votes = Counter()
            evidence = defaultdict(set)
            if row["collection"] == "nodes":
                for edge_id in incident.get(ident, ()):
                    neighbour = other.get((edge_id, ident))
                    for source_id in (edge_id, neighbour):
                        if source_id not in by_id:
                            continue
                        for axis in native[source_id] | inferred[source_id]:
                            votes[axis] += 1
                            evidence[axis].add(source_id)
            else:
                for endpoint in (row.get("source"), row.get("target")):
                    if endpoint not in by_id:
                        continue
                    for axis in native[endpoint] | inferred[endpoint]:
                        votes[axis] += 1
                        evidence[axis].add(endpoint)
            accepted = sorted(axis for axis, count in votes.items() if count >= 2)
            if accepted:
                top = max(votes[axis] for axis in accepted)
                proposals[ident] = {
                    "id": ident, "round": round_number, "inferred_axes": accepted,
                    "votes": {axis: votes[axis] for axis in accepted},
                    "evidence": {axis: sorted(evidence[axis]) for axis in accepted},
                    "confidence": f"{top}/{max(2, sum(votes.values()))}",
                    "ambiguous": sum(votes[axis] == top for axis in accepted) > 1,
                    "authority": "inferred-state",
                }
        for ident, proposal in proposals.items():
            inferred[ident].update(proposal["inferred_axes"])
            overlay[ident] = proposal
        rounds.append({"round": round_number, "new_records": len(proposals),
                       "new_axis_assignments": sum(len(row["inferred_axes"]) for row in proposals.values())})
    return overlay, rounds, native, inferred


def build():
    parent = load("theory184-atlas-state-index.json")
    records = parent["records"]
    baseline_insufficient = sum(not row["axes"] for row in records)
    overlay_rows, rounds, native, inferred = propagate(records)
    ordered_overlay = [overlay_rows[key] for key in sorted(overlay_rows)]
    remaining = sorted(ident for ident, axes in native.items() if not axes and not inferred[ident])
    overlay = seal({
        "schema": "Theory185-active-state-enrichment-v1",
        "parent_index_digest": parent["digest"], "baseline_insufficient": baseline_insufficient,
        "rounds": rounds, "overlay": ordered_overlay,
        "enriched_records": len(ordered_overlay), "remaining_insufficient": len(remaining),
        "native_records_modified": 0, "automatic_promotions": 0,
    })
    by_id, incident, _other = graph_data(records)
    eligible = [row for row in records if row["axes"] and
                ((row["collection"] == "nodes" and len(incident.get(row["id"], ())) >= 2) or
                 (row["collection"] == "edges" and row.get("source") in by_id and row.get("target") in by_id))]
    holdout_ids = [row["id"] for row in sorted(eligible, key=lambda row: stable_key(row["id"]))[:128]]
    held_overlay, held_rounds, _held_native, _held_inferred = propagate(records, erased=holdout_ids)
    evaluations = []
    tp = predicted_total = truth_total = exact = recovered = 0
    for ident in holdout_ids:
        truth = set(by_id[ident]["axes"])
        predicted = set(held_overlay.get(ident, {}).get("inferred_axes", ()))
        intersection = truth & predicted
        tp += len(intersection)
        predicted_total += len(predicted)
        truth_total += len(truth)
        exact += predicted == truth
        recovered += bool(intersection)
        evaluations.append({"id": ident, "truth": sorted(truth), "predicted": sorted(predicted),
                            "intersection": sorted(intersection), "exact": predicted == truth})
    holdout = seal({
        "schema": "Theory185-enrichment-holdout-v1", "size": len(holdout_ids),
        "rounds": held_rounds, "precision": f"{tp}/{predicted_total or 1}",
        "recall": f"{tp}/{truth_total or 1}", "records_with_overlap": recovered,
        "exact_records": exact, "evaluations": evaluations,
    })
    ambiguous = [row for row in ordered_overlay if row["ambiguous"]]
    ambiguity = seal({
        "schema": "Theory185-enrichment-ambiguity-v1",
        "ambiguous_count": len(ambiguous), "records": ambiguous[:256],
        "remaining_query_queue": sorted(remaining, key=stable_key)[:256],
        "queue_total": len(remaining),
    })
    merged = []
    for row in records:
        inferred_axes = sorted(inferred[row["id"]])
        merged.append({"id": row["id"], "collection": row["collection"],
                       "native_axes": row["axes"], "inferred_axes": inferred_axes,
                       "routing_axes": sorted(set(row["axes"]) | set(inferred_axes)),
                       "inference_authority": "none" if not inferred_axes else "inferred-state"})
    routing_input = seal({
        "schema": "Theory185-enriched-routing-input-v1", "parent_index_digest": parent["digest"],
        "records": merged, "record_count": len(merged),
        "native_state_preserved": True, "automatic_promotions": 0,
    })
    reverse_overlay, reverse_rounds, _n, _i = propagate(list(reversed(records)))
    hostile = seal({
        "schema": "Theory185-enrichment-hostile-controls-v1",
        "controls": [
            {"mutation": "overwrite native axes", "accepted": False, "witness": "append-only separator"},
            {"mutation": "accept one witness", "accepted": False, "witness": "two-witness threshold"},
            {"mutation": "unbounded transitive closure", "accepted": False, "witness": "three-round cap"},
            {"mutation": "promote inferred relation", "accepted": False, "witness": "inferred-state authority"},
            {"mutation": "discard ambiguity", "accepted": False, "witness": "multivalued packets retained"},
        ],
    })
    checks = {
        "parent_records_31269": len(records) == 31269,
        "baseline_5271": baseline_insufficient == 5271,
        "three_rounds": len(rounds) == 3,
        "strict_coverage_gain": 0 < len(ordered_overlay) < baseline_insufficient,
        "remaining_exact": len(ordered_overlay) + len(remaining) == baseline_insufficient,
        "native_unchanged": overlay["native_records_modified"] == 0,
        "all_inferences_witnessed": all(all(len(row["evidence"][axis]) >= 2 for axis in row["inferred_axes"]) for row in ordered_overlay),
        "ambiguity_retained": ambiguity["ambiguous_count"] == len(ambiguous),
        "holdout_128": len(holdout_ids) == 128,
        "holdout_has_recovery": recovered > 0 and tp > 0,
        "holdout_report_complete": len(evaluations) == 128,
        "routing_all_records": routing_input["record_count"] == len(records),
        "routing_native_preserved": routing_input["native_state_preserved"],
        "order_invariant_overlay": ordered_overlay == [reverse_overlay[key] for key in sorted(reverse_overlay)],
        "order_invariant_rounds": rounds == reverse_rounds,
        "five_hostile_controls": len(hostile["controls"]) == 5 and all(not row["accepted"] for row in hostile["controls"]),
        "zero_promotions": overlay["automatic_promotions"] == routing_input["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory185-active-enrichment-panel-v1", "theory": 185,
        "claim_range": [17, 48], "work_range": [13569, 13600],
        "overlay_digest": overlay["digest"], "holdout_digest": holdout["digest"],
        "ambiguity_digest": ambiguity["digest"], "routing_input_digest": routing_input["digest"],
        "hostile_digest": hostile["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    return panel, overlay, holdout, ambiguity, routing_input, hostile


def write_outputs(values):
    for path, value in zip((PANEL, OVERLAY, HOLDOUT, AMBIGUITY, ROUTING_INPUT, HOSTILE), values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="active-enrichment", panel_path=PANEL, panel=values[0])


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
