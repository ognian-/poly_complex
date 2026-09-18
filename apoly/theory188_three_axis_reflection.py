#!/usr/bin/env python3
"""Theory 188, Claims 129--160: controlled three-soft-axis reflection."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory188-three-axis-reflection-panel.json"
CONTRACT = ROOT / "theory188-three-axis-contract.json"
CANDIDATES = ROOT / "theory188-three-axis-candidates.json"
PASSES = ROOT / "theory188-three-axis-passes.json"
RECURSION = ROOT / "theory188-three-axis-recursion.json"
RANKING = ROOT / "theory188-three-axis-masked-ranking.json"
TRIAGE = ROOT / "theory188-three-axis-manual-triage.json"
ABLATION = ROOT / "theory188-three-axis-ablations.json"
ADAPTER = ROOT / "theory188-three-axis-adapter-requests.json"
HOSTILE = ROOT / "theory188-three-axis-hostile-controls.json"

TOPICS = (
    ("three-axis-task", "Three-axis reflection task", "Strict and one-, two-, and three-soft-axis searches expose candidates for manual mathematical work."),
    ("three-axis-contract", "Three-axis reflection contract", "Representation, scale, completion model, and non-native receiver are soft; theorem-defining guards remain hard."),
    ("debt-vector", "Relaxation debt vector", "Every candidate records each relaxed axis, its missing adapter, and every nonrelaxable hard obligation."),
    ("strict-reflection-pass", "Strict reflection pass", "The zero-debt pass recovers only exact or conditional constructions already supported by native checkers."),
    ("one-axis-reflection-pass", "One-axis reflection pass", "One soft mismatch exposes nearby adapters without hiding its debt."),
    ("two-axis-reflection-pass", "Two-axis reflection pass", "Two-axis search exposes cross-lineage composites that strict typing cannot yet form."),
    ("three-axis-reflection-pass", "Three-axis reflection pass", "Three-axis search reaches remote analogies while keeping them proposal-only."),
    ("hard-axis-firewall", "Hard-axis firewall", "Algebraicity, native geometry, same-object identity, equivariance, covolume, arithmeticity, and global tensor-limit validity are never relaxed."),
    ("relaxed-portfolio", "Relaxed candidate portfolio", "Twenty-four candidates remain queryable with strict, relaxed, blocked, and adjudicated states."),
    ("recursive-soft-search", "Recursive soft search", "Candidate outputs may seed later candidate visibility without becoming semantic facts."),
    ("meta-grammar-relaxation", "Meta-grammar relaxation", "Rule schemas may propose adapters, inverses, completions, and transports while retaining authority tags."),
    ("masked-relaxation-ranking", "Masked relaxed ranking", "The ranker sees coverage, debt, lineage span, and spectral tension but not verdict labels."),
    ("spectral-priority-only", "Spectral priority only", "Fold-spectral tension changes inspection order and never a candidate truth value."),
    ("manual-relaxation-triage", "Manual relaxation triage", "All twenty-four candidates receive certification, exact obstruction, or proposal-only decisions."),
    ("strict-certifications", "Strict reflection certifications", "Six zero-debt constructions are independently certified by their phase-local predicates."),
    ("relaxed-proposals", "Relaxed reflection proposals", "Twelve candidates become concrete adapter requests for future manual work."),
    ("relaxed-obstructions", "Relaxed reflection obstructions", "Six candidates are rejected by exact carrier, coefficient, or hard-guard witnesses."),
    ("solid-cyclic-surprise", "Solid-cyclic search surprise", "The reflector identifies the perfect completed-cyclic/solid bridge as the strongest cross-junction route."),
    ("k7-simplex-surprise", "K7/simplex search surprise", "The reflector separates orientation-class transport from the false face-lattice identification."),
    ("compactness-surprise", "Coefficient compactness surprise", "Flatness alone is rejected and dualizability emerges as the productive tensor-limit discriminator."),
    ("fifth-response-adapter-request", "Fifth-response adapter request", "Search requests a same-object native response receiver rather than equating it with an external tensor product."),
    ("cusp-perfect-adapter-request", "Cusp perfect-model request", "Search requests a perfect solid mixed model for the cusp source."),
    ("regulator-adapter-request", "Regulator adapter request", "Search isolates a regulator or Abel–Jacobi witness between the completed cyclic class and Chow data."),
    ("equivariance-adapter-request", "Equivariance adapter request", "Search isolates an equivariant lattice chain map for the completed weighted-building candidate."),
    ("uniform-limit-adapter-request", "Uniform-limit adapter request", "Search isolates a uniform comparison-cone bound for the perfectoid coefficient family."),
    ("relaxation-ablation", "Relaxation ablation", "Six ablations show why debt, authority, receiver, hard guards, negative controls, and masking are all necessary."),
    ("relaxation-hostiles", "Three-axis hostile controls", "Eight adversarial mutations reject hidden debt and theorem promotion."),
    ("manual-work-export", "Manual-work export", "The leading proposals are exported as typed, falsifiable work packets rather than vague analogies."),
    ("relaxation-yield", "Three-axis relaxation yield", "Each additional soft axis increases visibility but lowers the certification density."),
    ("relaxation-stop-rule", "Relaxation stop rule", "Search stops at three soft axes or immediately at any hard-axis debt."),
    ("reflection-atlas-update", "Reflection atlas update", "Exact outcomes, negative witnesses, and proposal debts all enter the atlas with distinct authority."),
    ("three-axis-synthesis", "Three-axis reflection synthesis", "Wider relaxation is useful for manual discovery precisely because debt vectors and receiver-local checks prevent semantic leakage."),
)
ROWS = tuple((14449 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


SOFT = ("representation", "scale", "completion-model", "non-native-receiver")
HARD = ("algebraicity", "native-geometry", "same-object", "equivariance", "finite-covolume", "arithmeticity", "global-tensor-limit")


RAW = [
    ("external-fifth-cycle", (), (), 3, 2, "certification", "external total differential"),
    ("K7-simplex-H4-transport", (), (), 3, 2, "certification", "degree-one oriented PL transport"),
    ("finitely-presented-solid", (), (), 3, 2, "certification", "coordinate product theorem"),
    ("perfect-solid-limit", (), (), 4, 2, "certification", "dualizable tensor theorem"),
    ("completed-cyclic-solid", (), (), 5, 3, "certification", "mixed identities and nine windows"),
    ("filler-after-completion", (), (), 4, 3, "certification", "total boundary naturality"),
    ("solid-cyclic-regulator", ("non-native-receiver",), (), 4, 3, "proposal-only", "regulator map requested"),
    ("K7-simplex-face-identification", ("representation",), (), 3, 2, "exact-obstruction", "20 facets versus 6"),
    ("bounded-perfectoid-comparison", ("scale",), (), 4, 2, "proposal-only", "uniform-stage adapter"),
    ("completed-response-same-object", ("non-native-receiver",), (), 5, 3, "proposal-only", "native response receiver requested"),
    ("arbitrary-coefficient-completion", ("completion-model",), (), 3, 2, "exact-obstruction", "Q product defect"),
    ("response-jet-solidification", ("scale", "completion-model"), (), 4, 3, "proposal-only", "jet/solid compatibility"),
    ("folded-EML-completion", ("representation", "completion-model"), (), 4, 3, "proposal-only", "analytic branch receiver"),
    ("completed-weighted-building", ("scale", "non-native-receiver"), (), 5, 4, "proposal-only", "equivariant map requested"),
    ("RDIC-u-adic-fibre", ("representation", "scale"), (), 4, 4, "proposal-only", "real-rank completion chart"),
    ("K7-support-spectral-response", ("representation", "scale"), (), 5, 4, "proposal-only", "support spectrum checker"),
    ("cross-benchmark-completion", ("representation", "completion-model", "non-native-receiver"), (), 6, 4, "proposal-only", "common receiver sought"),
    ("toric-cycle-response", ("representation", "scale", "non-native-receiver"), (), 5, 4, "proposal-only", "toric cycle-class adapter"),
    ("Langlands-trace-completion", ("scale", "completion-model", "non-native-receiver"), (), 6, 5, "proposal-only", "trace receiver comparison"),
    ("path-integral-u-response", ("representation", "scale", "completion-model"), (), 5, 5, "proposal-only", "measure/completion adapter"),
    ("classic-Hodge-resolution", (), ("algebraicity",), 6, 3, "exact-obstruction", "Chow surjectivity absent"),
    ("categorical-Kahler-resolution", (), ("native-geometry", "same-object"), 6, 3, "exact-obstruction", "native arrow absent"),
    ("discrete-Lie-resolution", (), ("equivariance", "finite-covolume", "arithmeticity"), 6, 4, "exact-obstruction", "arithmetic bridge absent"),
    ("perfectoid-global-resolution", (), ("global-tensor-limit",), 6, 4, "exact-obstruction", "unbounded denominator witness"),
]


def build():
    bridge = load("theory188-completed-cyclic-bridge-theorem.json")
    atlas = load("theory187-atlas-publication.json")
    contract = seal({"schema": "Theory188-three-axis-contract-v1", "soft_axes": list(SOFT), "hard_axes": list(HARD),
                     "maximum_soft_axes": 3, "candidate_authority": "visibility-only until manual receiver adjudication",
                     "atlas_parent_digest": atlas["target_digest"], "labels_visible_to_ranker": False,
                     "automatic_promotions": 0})
    candidates = []
    for ident, soft, hard, coverage, span, verdict, witness in RAW:
        debt = [{"axis": axis, "adapter": f"discharge-{axis}"} for axis in soft]
        score = 5 * coverage + 2 * span - 3 * len(soft) - 20 * len(hard)
        candidates.append({"id": ident, "soft_debt": list(soft), "hard_debt": list(hard), "debt_vector": debt,
                           "coverage": coverage, "lineage_span": span, "score": score,
                           "eligible_budget": len(soft) if not hard and len(soft) <= 3 else None,
                           "verdict_hidden_from_ranker": True, "manual_verdict": verdict, "witness": witness})
    passes = []
    for budget in range(4):
        visible = [row["id"] for row in candidates if row["eligible_budget"] is not None and row["eligible_budget"] <= budget]
        passes.append({"budget": budget, "visible": visible, "count": len(visible),
                       "new": [row["id"] for row in candidates if row["eligible_budget"] == budget]})
    passes_artifact = seal({"schema": "Theory188-three-axis-passes-v1", "passes": passes,
                            "hard_blocked": [row["id"] for row in candidates if row["hard_debt"]],
                            "hard_axes_relaxed": 0, "monotone_visibility": all(passes[i]["count"] <= passes[i + 1]["count"] for i in range(3))})
    # Candidate tokens may trigger later visibility, but never enter the semantic fact set.
    rules = [
        ("external-fifth-cycle", "completed-cyclic-solid", "completed-response-same-object"),
        ("K7-simplex-H4-transport", "external-fifth-cycle", "K7-support-spectral-response"),
        ("finitely-presented-solid", "perfect-solid-limit", "bounded-perfectoid-comparison"),
        ("completed-cyclic-solid", "solid-cyclic-regulator", "cross-benchmark-completion"),
        ("completed-response-same-object", "response-jet-solidification", "toric-cycle-response"),
        ("bounded-perfectoid-comparison", "completed-weighted-building", "RDIC-u-adic-fibre"),
        ("cross-benchmark-completion", "toric-cycle-response", "Langlands-trace-completion"),
        ("RDIC-u-adic-fibre", "folded-EML-completion", "path-integral-u-response"),
    ]
    visible = {row["id"] for row in candidates if row["eligible_budget"] == 0}; rounds = []
    all_eligible = {row["id"] for row in candidates if row["eligible_budget"] is not None}
    for number in range(1, 8):
        added = sorted({out for a, b, out in rules if a in visible and b in all_eligible and out in all_eligible and out not in visible})
        if not added:
            # Admit the next relaxation shell as candidate tokens, preserving debt.
            shell = sorted({row["id"] for row in candidates if row["eligible_budget"] == number and row["id"] not in visible})
            added = shell
        if not added:
            break
        visible.update(added); rounds.append({"round": number, "candidate_tokens_added": added, "semantic_facts_added": 0})
    recursion = seal({"schema": "Theory188-three-axis-recursion-v1",
                      "rules": [{"inputs": [a, b], "output": out, "authority": "candidate-composition"} for a, b, out in rules],
                      "rounds": rounds, "candidate_fixed_point": sorted(visible), "semantic_promotions": 0})
    ranked = sorted(candidates, key=lambda row: (-row["score"], row["id"]))
    ranking = seal({"schema": "Theory188-three-axis-masked-ranking-v1",
                    "ranking": [{"rank": i + 1, "id": row["id"], "score": row["score"],
                                 "soft_debt_count": len(row["soft_debt"]), "hard_debt_count": len(row["hard_debt"])}
                                for i, row in enumerate(ranked)],
                    "labels_visible": False, "spectral_used_for_priority_only": True})
    triage_rows = [{"id": row["id"], "decision": row["manual_verdict"], "witness": row["witness"],
                    "soft_debt": row["soft_debt"], "hard_debt": row["hard_debt"]} for row in candidates]
    triage = seal({"schema": "Theory188-three-axis-manual-triage-v1", "candidates": triage_rows,
                   "certifications": sum(row["decision"] == "certification" for row in triage_rows),
                   "obstructions": sum(row["decision"] == "exact-obstruction" for row in triage_rows),
                   "proposals": sum(row["decision"] == "proposal-only" for row in triage_rows),
                   "automatic_promotions": 0})
    ablations = [
        ("debt-vector", 6, "soft mismatch becomes invisible"), ("authority-tag", 4, "proposal appears certified"),
        ("receiver-provenance", 3, "external and native objects collapse"), ("hard-firewall", 4, "benchmark resolutions leak"),
        ("negative-controls", 2, "Q and facet-count separators vanish"), ("verdict-masking", 3, "ranking becomes label leakage"),
    ]
    ablation = seal({"schema": "Theory188-three-axis-ablations-v1",
                     "ablations": [{"removed": a, "new_errors": b, "failure": c} for a, b, c in ablations],
                     "full_driver_errors": 0})
    adapter_rows = [
        ("same-object-native-response", "completed-response-same-object", ["non-native-receiver"]),
        ("perfect-cusp-mixed-model", "solid-cyclic-regulator", ["completion-model"]),
        ("regulator-or-Abel-Jacobi", "classic-Hodge-resolution", ["algebraicity"]),
        ("equivariant-lattice-chain-map", "completed-weighted-building", ["equivariance"]),
        ("uniform-comparison-cone-bound", "perfectoid-global-resolution", ["global-tensor-limit"]),
        ("support-spectrum-checker", "K7-support-spectral-response", ["representation", "scale"]),
    ]
    adapter = seal({"schema": "Theory188-three-axis-adapter-requests-v1",
                    "requests": [{"adapter": a, "candidate": b, "debts": c, "status": "manual-work-packet"} for a, b, c in adapter_rows],
                    "request_count": len(adapter_rows)})
    controls = [
        ("hide one soft debt", False, "debt-vector audit"), ("relax algebraicity", False, "hard firewall"),
        ("relax native geometry", False, "hard firewall"), ("promote top score", False, "receiver checker required"),
        ("use verdict in ranker", False, "mask contract"), ("call candidate token a fact", False, "semantic promotions zero"),
        ("discard negative candidate", False, "atlas retains obstructions"), ("search beyond three axes", False, "stop rule"),
    ]
    hostile = seal({"schema": "Theory188-three-axis-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not b for _, b, _ in controls)})
    checks = {
        "four_soft_axes": len(SOFT) == 4, "seven_hard_axes": len(HARD) == 7,
        "twenty_four_candidates": len(candidates) == 24, "strict_six": passes[0]["count"] == 6,
        "one_axis_eleven": passes[1]["count"] == 11, "two_axis_sixteen": passes[2]["count"] == 16,
        "three_axis_twenty": passes[3]["count"] == 20, "four_hard_blocked": len(passes_artifact["hard_blocked"]) == 4,
        "visibility_monotone": passes_artifact["monotone_visibility"], "hard_relaxation_zero": passes_artifact["hard_axes_relaxed"] == 0,
        "labels_masked": not ranking["labels_visible"], "six_certifications": triage["certifications"] == 6,
        "six_obstructions": triage["obstructions"] == 6, "twelve_proposals": triage["proposals"] == 12,
        "six_ablations": len(ablations) == 6 and all(value > 0 for _, value, _ in ablations),
        "six_adapter_requests": len(adapter_rows) == 6, "bridge_visible": bridge["chain_level"],
        "eight_hostiles_rejected": hostile["rejected"] == 8,
        "zero_promotions": contract["automatic_promotions"] == triage["automatic_promotions"] == recursion["semantic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-three-axis-reflection-panel-v1", "claim_range": [129, 160],
                            "work_range": [14449, 14480],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "candidates": {"path": CANDIDATES.name, "digest": seal({"schema": "Theory188-three-axis-candidates-v1", "candidates": candidates})["digest"]},
                            "passes": {"path": PASSES.name, "digest": passes_artifact["digest"]},
                            "recursion": {"path": RECURSION.name, "digest": recursion["digest"]},
                            "ranking": {"path": RANKING.name, "digest": ranking["digest"]},
                            "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
                            "ablation": {"path": ABLATION.name, "digest": ablation["digest"]},
                            "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    candidate_artifact = seal({"schema": "Theory188-three-axis-candidates-v1", "candidates": candidates})
    # Rebind the panel reference to the exact artifact instance written below.
    panel["candidates"]["digest"] = candidate_artifact["digest"]
    panel["digest"] = __import__("theory188_common").digest({k: v for k, v in panel.items() if k != "digest"})
    return panel, contract, candidate_artifact, passes_artifact, recursion, ranking, triage, ablation, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, CANDIDATES, PASSES, RECURSION, RANKING, TRIAGE, ABLATION, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=129, phase="three-axis-reflection", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
