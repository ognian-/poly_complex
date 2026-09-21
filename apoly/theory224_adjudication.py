#!/usr/bin/env python3
"""Main-integrator adjudication with conclusion and authority on separate axes."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory224_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PILOT = {
    "relative-boundary": ("exact computational evidence", "computationally checked",
        "Finite relative/quiver receiver at the declared parameters and degrees; not a planar functor", [], "boundary"),
    "boundary-saturation": ("obstruction or separator", "computationally checked",
        "At x in {5/2,4,6}, operation saturation fills the constructed degree-0-through-4 quiver", [], "boundary"),
    "bounded-planar": ("exact computational evidence", "computationally checked",
        "Action-kernel completion is exact only at declared degree and history length", [], "planar"),
    "finite-corner-trace": ("exact computational evidence", "computationally checked",
        "Nonunital finite positive corner and ordinary trace are exact", [], "planar"),
    "analytic-limit": ("conditional bridge with named hypotheses", "computationally checked",
        "The present type-A family has no fixed all-degree positive parameter; only the tested (2,3,4,5,6) slot-zero normalization fails the displayed old-dagger tests",
        ["alternative varying form/connection", "closed analytic receiver"], "analytic"),
    "coxeter-factor": ("exact computational evidence", "computationally checked",
        "Typed zeta-Gram factorization holds for the checked finite clients only", [], "coxeter"),
    "kahler-relative": ("obstruction or separator", "computationally checked",
        "At x=4 the stated V3<->V4 identity-carrier/native-cap/Gram-adjoint model has a noncentral moment residual",
        ["RelativeBoundaryHarmonicRealization"], "deep-checks"),
    "lie-coxeter": ("obstruction or separator", "computationally checked",
        "For explicit C4 integral permutation modules, no augmentation-one equivariant map exists; a multiplicity-four transfer does",
        ["AugmentedEquivariantNCBuildingComparison"], "deep-checks"),
    "condensed-corner": ("no progress under pinned grammar, atlas, guards, and bounds", "proposal",
        "The finite rational corner packet contains no solid topology, completed tensor, limit exchange, or descent datum",
        ["solid base change", "tensor-limit exchange", "perfectoid realization"], "halo-live"),
    "halo-sentinel": ("exact computational evidence", "computationally checked",
        "Four digest-chained sentinel deltas and two bounded trigger attacks are retained, with raw-transport provenance limitation explicit", [], "halo-live"),
    "cross-client-residual": ("observer-level analogy", "proposal",
        "Three debts anti-unify as scheduling patterns, not object identifications",
        ["two receiver-specific exact adapters"], "halo-live"),
}


def ref(name, artifacts):
    return {"path": f"theory224-{name}.json", "digest": artifacts[name]["digest"]}


def row(candidate, source, conclusion, authority_after, interpretation, missing,
        evidence, checker, *, authority_before="proposal", decision="retain"):
    return {
        "candidate_id": candidate, "source": source,
        "conclusion_class": conclusion,
        "authority_before": authority_before, "authority_after": authority_after,
        "interpretation": interpretation, "unresolved_obligations": list(missing),
        "evidence_references": evidence, "checker_references": checker,
        "promotion_decision": decision,
        "promotion_reason": (
            "bounded evidence and checker support the stated authority"
            if decision.startswith("publish") else
            "retain at current authority; required native inputs remain absent"),
        "authoritative_manifest_delta": None,
        "automatic_promotion": False,
    }


def build(write=False):
    names = ["boundary", "planar", "coxeter", "analytic", "search", "calibration",
             "engine", "halo-live", "literature", "deep-checks"]
    artifacts = {name: load(f"theory224-{name}.json") for name in names}
    search = artifacts["search"]; calibration = artifacts["calibration"]
    engine = artifacts["engine"]; halo = artifacts["halo-live"]; literature = artifacts["literature"]
    panels = {name: load(f"theory224-{name}-computation-panel.json")
              for name in names if (ROOT / f"theory224-{name}-computation-panel.json").exists()}
    rows = []
    for pilot in search["pilots"]:
        conclusion, authority, interpretation, missing, artifact = PILOT[pilot["name"]]
        rows.append(row("pilot:" + pilot["name"], "recursive-search", conclusion, authority,
                        interpretation, missing, [ref(artifact, artifacts)],
                        [{"path": f"theory224-{artifact}-computation-panel.json",
                          "digest": panels[artifact]["digest"]}],
                        decision="publish-bounded-evidence" if authority == "computationally checked" else "retain"))
    for item in search["masked_recovery"]:
        rows.append(row("masked:" + item["name"], "masked-calibration",
            "exact computational evidence", "computationally checked",
            "An alternate unmasked route reconstructs a known target; this is calibration, not novelty.",
            [], [ref("search", artifacts)],
            [{"path": "theory224-calibration-computation-panel.json", "digest": panels["calibration"]["digest"]}],
            decision="retain-calibration-only"))
    for client, pointer in halo["sentinel_deltas"].items():
        packet = load(pointer["path"])
        conclusion = ("obstruction or separator" if packet["trigger"]
                      else "observer-level analogy" if packet["observer_delta"]
                      else "no progress under pinned grammar, atlas, guards, and bounds")
        rows.append(row("halo:" + client, "fresh-benchmark-sentinel", conclusion, "proposal",
            packet["bounded_conclusion"], packet["obligation_ids"], [pointer],
            [{"path": "theory224-halo-live-computation-panel.json", "digest": panels["halo-live"]["digest"]}],
            decision="retain-benchmark-delta"))
    halo_adjudications = {}
    for client, pointer in halo["deep_attack_packets"].items():
        packet = load(pointer["path"])
        adjudication = seal({
            "schema": "HaloAdjudication-v1", "candidate_id": "deep:" + client,
            "client": client, "conclusion_class": "obstruction or separator",
            "authority_before": "fresh-agent report", "authority_after": "computationally checked",
            "evidence_references": [pointer], "checker_references": [packet["checker"]],
            "promotion_decision": "publish bounded separator, not benchmark theorem",
            "promotion_reason": packet["conclusion"], "atlas_or_grammar_delta": None,
            "unresolved_obligations": packet["unresolved_obligations"],
            "automatic_promotion": False,
        })
        path = f"halo-runs/theory224/{client}-adjudication.json"
        halo_adjudications[client] = {"path": path, "digest": adjudication["digest"], "packet": adjudication}
        rows.append(row("deep:" + client, "triggered-deep-lane",
            adjudication["conclusion_class"], adjudication["authority_after"],
            adjudication["promotion_reason"], adjudication["unresolved_obligations"],
            [pointer], [packet["checker"]], authority_before="fresh-agent report",
            decision="publish-bounded-separator"))
    cross = load(halo["cross_client_synthesis"]["path"])
    for pattern in cross["shared_residual_signatures"]:
        rows.append(row("anti-unification:" + pattern["name"], "cross-client-residual",
            "observer-level analogy", "proposal",
            "Receiver-indexed scheduling pattern only; no object equivalence.",
            ["two receiver-specific exact clients"], [halo["cross_client_synthesis"]],
            [{"path": "theory224-halo-live-computation-panel.json", "digest": panels["halo-live"]["digest"]}],
            decision="retain-staged-schema"))
    for rule in engine["three_automata_and_meta_grammar"]["meta_rules"]:
        authority = "computationally checked" if rule["status"] == "strict" else "proposal"
        rows.append(row("meta:" + rule["name"], "meta-grammar",
            "exact computational evidence" if rule["status"] == "strict" else "observer-level analogy",
            authority, "Rule authority remains exactly " + rule["status"] + ".",
            rule.get("promotion_debt", []), [ref("engine", artifacts)],
            [{"path": "theory224-engine-computation-panel.json", "digest": panels["engine"]["digest"]}],
            decision="retain-rule-at-current-stage"))
    for item in literature["cards"]:
        rows.append(row("literature:" + item["id"], "2026-literature-lane",
            "conditional bridge with named hypotheses", "source-scoped",
            item["proposal"], item["debt"], [ref("literature", artifacts)],
            [{"path": "theory224-literature-computation-panel.json", "digest": panels["literature"]["digest"]}],
            authority_before="unread source", decision="retain-unconsumed-method-probe"))
    conclusion_histogram = Counter(item["conclusion_class"] for item in rows)
    authority_histogram = Counter(item["authority_after"] for item in rows)
    result = seal({
        "schema": "Theory224-main-manual-adjudication-v2",
        "parents": {name: artifacts[name]["digest"] for name in names},
        "manual_count": len(rows),
        "conclusion_class_histogram": dict(sorted(conclusion_histogram.items())),
        "authority_histogram": dict(sorted(authority_histogram.items())),
        "adjudications": rows,
        "halo_adjudications": {name: {k: v for k, v in pointer.items() if k != "packet"}
                               for name, pointer in halo_adjudications.items()},
        "benchmark_authority_delta": {name: "none" for name in halo["sentinel_deltas"]},
        "named_open_debts": [{"candidate": item["candidate_id"],
                              "missing": item["unresolved_obligations"]}
                             for item in rows if item["unresolved_obligations"]],
        "novel_bounded_discoveries": [
            "x=4 V3<->V4 identity-carrier moment residual with block ranks (1,2) and (6,8)",
            "B2/C4 integral augmentation-one obstruction with multiplicity-four transfer retained",
            "x in {5/2,4,6} degree-0-through-4 operation-saturated quotient obstruction",
        ],
        "policy": "candidate visibility and authority assignment are separate; no automatic promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "all_eleven_pilots_adjudicated": sum(item["source"] == "recursive-search" for item in rows) == 11,
        "all_three_masked_paths_retained": sum(item["source"] == "masked-calibration" for item in rows) == 3,
        "all_four_sentinels_adjudicated": sum(item["source"] == "fresh-benchmark-sentinel" for item in rows) == 4,
        "two_deep_halo_adjudications": len(halo_adjudications) == 2,
        "conclusion_and_authority_separate": all(item["conclusion_class"] and item["authority_after"] for item in rows),
        "every_row_has_exact_references": all(item["evidence_references"] and item["checker_references"] for item in rows),
        "all_referenced_digests_valid": all(valid_digest(load(pointer["path"]))
            for item in rows for pointer in item["evidence_references"] if pointer["path"].endswith(".json")),
        "benchmark_authority_unchanged": set(result["benchmark_authority_delta"].values()) == {"none"},
        "every_open_outcome_names_debt": all(item["unresolved_obligations"]
            for item in rows if item["authority_after"] == "proposal"),
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(item["automatic_promotion"] for item in rows),
    }
    panel = finalize_panel({"schema": "Theory224-adjudication-panel-v2",
                            "result_digest": result["digest"]}, checks)
    if write:
        for pointer in halo_adjudications.values(): write_json(ROOT / pointer["path"], pointer["packet"])
        write_json(ROOT / "theory224-adjudication.json", result)
        write_json(ROOT / "theory224-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manual": result["manual_count"],
                      "conclusions": result["conclusion_class_histogram"],
                      "authority": result["authority_histogram"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
