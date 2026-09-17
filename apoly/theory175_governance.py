#!/usr/bin/env python3
"""Theory 175, Claims 1--16: prospective campaign commitments."""
from __future__ import annotations

import argparse
import json

from theory175_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory175-governance-panel.json"
BASELINE = ROOT / "theory175-baseline-commitment.json"
SPLIT = ROOT / "theory175-predictor-split.json"
ADAPTERS = ROOT / "theory175-adapter-commitment.json"
CLIENT = ROOT / "theory175-source-client-contract.json"

ROWS = (
    (11025, "campaign-charter", "Theory 175 campaign charter", "Theory 175 turns the Theory 174 successor handoff into one proof-gated differential-relift, certificate-persistence, adapter, client, and recursive-search loop."),
    (11026, "phase-map", "Ten-phase campaign map", "Ten disjoint phases cover 224 consecutive claims from Work 11025 through Work 11248."),
    (11027, "temporal-baseline", "Theory 174 temporal baseline", "The terminal Theory 174 atlas, grammar, recursive rounds, foundry, and closure are digest-frozen before Theory 175 construction."),
    (11028, "recursive-baseline", "Recursive fixed-point baseline", "Theory 174 round-three fixed-point and theorem-yield counts are retained as prospective comparison coordinates."),
    (11029, "rational-coefficient-contract", "Exact rational coefficient contract", "The differential family is relifted over Q(t), never reconstructed from samples."),
    (11030, "chart-divisor-contract", "Chart and exceptional-divisor contract", "Every Gaussian pivot denominator and chart failure is recorded before any specialization claim."),
    (11031, "no-interpolation", "No-interpolation firewall", "Special fibres may test an exact rational formula but cannot manufacture it."),
    (11032, "certificate-object", "Full certificate-complex contract", "Cancellation is retained as a signed facet/codimension-two certificate object rather than only its zero total."),
    (11033, "exit-path-contract", "Persistence and exit-path contract", "Birth, death, continuation, and monodromy data are typed separately from pointwise support."),
    (11034, "predictor-commitment", "Prospective predictor commitment", "Wall equations are deterministically split before contraction-local feature fitting or holdout scoring."),
    (11035, "label-firewall", "Feature-label firewall", "Holdout labels remain inaccessible to model construction and calibration."),
    (11036, "adapter-commitment", "Adapter-foundry commitment", "Six preselected high-leverage clusters receive identical-boundary checker attempts without automatic certification."),
    (11037, "source-client-contract", "Source-native client contract", "A relative Du Bois client must provide the actual morphism, base, coefficient object, and comparison maps or close with a precise obstruction."),
    (11038, "recursive-firewall", "Recursive temporal firewall", "Only independently adjudicated Theory 175 results may seed the next recursive round."),
    (11039, "authority-firewall", "Proposal and authority firewall", "Search visibility, predictor success, and adapter frequency never substitute for proof."),
    (11040, "governance-synthesis", "Theory 175 governance synthesis", "All campaign choices are frozen prospectively while ontology remains revisable."),
)

PHASES = (
    ("governance", 11025, 11040),
    ("exact-differential-relift", 11041, 11080),
    ("certificate-persistence", 11081, 11112),
    ("contraction-local-predictor", 11113, 11144),
    ("adapter-foundry", 11145, 11168),
    ("source-native-client", 11169, 11200),
    ("recursive-atlas", 11201, 11224),
    ("integration", 11225, 11232),
    ("publication", 11233, 11240),
    ("closure", 11241, 11248),
)

BASELINE_PATHS = (
    "theory174-successor-handoff.json",
    "theory174-adapter-foundry.json",
    "theory174-adjudication-ledger.json",
    "theory174-support-wall-registry.json",
    "theory174-wall-certificate-transport.json",
    "theory174-native-client-registry.json",
    "theory174-recursive-atlas-rounds.json",
    "theory174-actual-closure-panel.json",
    "atlas-deltas/theory174/atlas/manifest.json",
    "atlas-deltas/theory174/grammar-manifest.json",
)


def deterministic_split(equations):
    ranked = sorted((digest({"equation": value, "salt": "Theory175-prospective-v1"}), value) for value in equations)
    return {
        "train": [value for _key, value in ranked[:40]],
        "calibration": [value for _key, value in ranked[40:52]],
        "holdout": [value for _key, value in ranked[52:]],
    }


def build():
    baseline = {
        "schema": "Theory175-baseline-commitment-v1",
        "parent_theory": 174,
        "files": [{"path": path, "sha256": file_digest(ROOT / path)} for path in BASELINE_PATHS],
        "commit": "ec1591cb6",
        "purpose": "prospective Theory175 comparison root; not a historical replay",
    }
    baseline["digest"] = digest(baseline)

    walls = json.loads((ROOT / "theory174-support-wall-registry.json").read_text())
    equations = sorted(row["equation"] for row in walls["row_wall_equations"])
    parts = deterministic_split(equations)
    split = {
        "schema": "Theory175-prospective-wall-predictor-split-v1",
        "source": "theory174-support-wall-registry.json",
        "source_sha256": file_digest(ROOT / "theory174-support-wall-registry.json"),
        "equation_count": len(equations),
        "partition": parts,
        "partition_sizes": {key: len(value) for key, value in parts.items()},
        "model_access": {"train": True, "calibration": "after feature freeze", "holdout": "after model freeze"},
    }
    split["digest"] = digest(split)

    foundry = json.loads((ROOT / "theory174-adapter-foundry.json").read_text())
    chosen = {0: "largest wall-derived context", 5: "orthogonal metric stress test", 6: "Lie/homology/proof bridge", 8: "operadic bridge", 9: "constructible-effectivity context", 11: "presentation/proof bridge"}
    clusters = []
    for index, reason in chosen.items():
        row = foundry["proposed_clusters"][index]
        clusters.append({
            "id": row["id"], "candidate_count": row["candidate_count"],
            "shared_roles": row["shared_roles"], "member_digest": digest(row["members"]),
            "selection_reason": reason,
        })
    adapters = {
        "schema": "Theory175-adapter-attempt-commitment-v1",
        "foundry_sha256": file_digest(ROOT / "theory174-adapter-foundry.json"),
        "chosen_before_outcomes": clusters,
        "required_outcome": "certified, deferred with exact missing boundary map, or rejected by counterexample",
        "automatic_promotions": 0,
    }
    adapters["digest"] = digest(adapters)

    client = {
        "schema": "Theory175-source-native-client-contract-v1",
        "chosen_receiver": "RelativeDuBoisReceiver",
        "source_registry": "theory174-native-client-registry.json",
        "registry_sha256": file_digest(ROOT / "theory174-native-client-registry.json"),
        "required_ports": [
            "explicit morphism f:X->B", "smooth complex base B", "mixed Hodge module input",
            "smooth factorization or theorem-native substitute", "bounded filtered comparison",
            "derived fibre/base-change comparison", "independent hypothesis audit",
        ],
        "success": "one genuine instance with all ports constructed",
        "honest_fallback": "exact obstruction naming every unfilled port",
        "forbidden_shortcut": "renaming the K7 carrier as a Hodge module",
    }
    client["digest"] = digest(client)

    panel = {
        "schema": "Theory175-governance-panel-v1", "theory": 175,
        "work_range": [11025, 11248], "claim_count": 224,
        "governing_rule": "freeze evidence, not ontology",
        "phases": [{"name": name, "works": [start, end]} for name, start, end in PHASES],
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "predictor_split": {"path": SPLIT.name, "digest": split["digest"]},
        "adapter_commitment": {"path": ADAPTERS.name, "digest": adapters["digest"]},
        "client_contract": {"path": CLIENT.name, "digest": client["digest"]},
        "scope_stops": [
            "rational formulas are valid only off their recorded denominator divisor",
            "chart poles need not be intrinsic support walls",
            "certificate support is not semantic failure",
            "a fitted predictor is not a theorem",
            "a proposed adapter is not installed",
            "a source-native client retains all source hypotheses",
            "recursive visibility is not proof",
            "classical Hodge algebraicity is not claimed",
        ],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "two_hundred_twenty_four_claims": panel["claim_count"] == 224,
        "ten_disjoint_phases": len(PHASES) == 10 and all(PHASES[i][2] < PHASES[i+1][1] for i in range(9)),
        "range_exact": PHASES[0][1] == 11025 and PHASES[-1][2] == 11248,
        "phase_counts_sum": sum(end-start+1 for _name,start,end in PHASES) == 224,
        "ten_baseline_files": len(baseline["files"]) == 10,
        "all_baseline_digests": all(len(row["sha256"]) == 64 for row in baseline["files"]),
        "sixty_four_equations": len(equations) == 64,
        "partition_40_12_12": split["partition_sizes"] == {"train": 40, "calibration": 12, "holdout": 12},
        "partition_disjoint": len(set(sum(parts.values(), []))) == 64,
        "six_adapter_attempts": len(clusters) == 6,
        "orthogonal_adapter_roles": any(row["shared_roles"] == ["metric"] for row in clusters) and any(row["shared_roles"] == ["operadic"] for row in clusters),
        "seven_client_ports": len(client["required_ports"]) == 7,
        "eight_scope_stops": len(panel["scope_stops"]) == 8,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_automatic_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), baseline, split, adapters, client


def write_outputs(panel, baseline, split, adapters, client):
    for path, value in ((PANEL,panel),(BASELINE,baseline),(SPLIT,split),(ADAPTERS,adapters),(CLIENT,client)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(*values)
    else:
        for path, value in zip((PANEL,BASELINE,SPLIT,ADAPTERS,CLIENT), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
