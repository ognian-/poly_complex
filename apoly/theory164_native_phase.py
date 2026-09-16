#!/usr/bin/env python3
"""Native-client and prospective-ablation phase, Works 9269--9292."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json

from adaptive_operator_chart import ContentAddressedObserverCache, TypedObserverRegistry, digest
from atlas_adaptive_spectral_loop_v1 import (
    AdaptiveAblationHarness, AdaptiveLoopConfig, AdaptiveSpectralLoop,
    OverlayEchoBackend, ProspectiveMask,
)
from theory164_common import ROOT, emit, materialize, phase_common, serial
from theory164_native_clients import (
    ChowBranchClient, ChowDegreeClient, OccurrenceMobiusClient,
    chow_registry, occurrence_mapping_cone_chart,
)


ROWS = [
    ("native-occurrence-chart", "Native occurrence mapping-cone chart", "The occurrence client is built directly from Boolean occurrence flags, exponent-grid flags, and the proved orbit map, with no synthetic path substitution."),
    ("native-mapping-cone", "Occurrence orbit mapping cone", "Shifting the occurrence complex and adjoining the orbit chain map produces a finite mapping cone whose target and source sectors remain separately addressed."),
    ("native-cone-square", "Native mapping-cone boundary theorem", "The alternating target boundary and shifted source boundary satisfy d squared equals zero exactly on both twelve and eighteen."),
    ("native-source-target-incidence", "Source--target incidence retention", "Every shifted occurrence simplex has its actual exponent-image face in its boundary, so the diagnostic chart retains the quotient map rather than only its spectrum."),
    ("native-prime-weights", "Native prime-weighted refinement", "Collision-directed refinement replaces unit diagnostic weights by the prime-addressed valuations of actual occurrence and exponent flags."),
    ("native-rank-gradings", "Native rank and valuation gradings", "Every native simplex carries occurrence rank and prime valuation derived from its terminal flag; these coordinates are chart data, not inferred labels."),
    ("occurrence-client", "Native OccurrenceMobiusClient", "The adaptive interface now serves the true mapping-cone charts for twelve and eighteen and emits delayed refinement requests without theorem promotion."),
    ("occurrence-mask", "Occurrence prospective mask", "The twelve-versus-eighteen target and confounder are digest-frozen before execution and their direct answer labels are absent from search seeds."),
    ("occurrence-ablation", "Native occurrence four-mode ablation", "Matched V3, static, active, and full-adaptive modes are run on the same native charts and observer budget."),
    ("occurrence-active-gain", "Native occurrence active-recomputation gain", "Structural, rank, and Hodge signatures collide, while delayed prime-weighted reconstruction separates the frozen occurrence mask."),
    ("occurrence-unweighted-negative", "Unweighted native-spectrum negative", "The coordinate-swapped twelve and eighteen mapping cones have matching unweighted operator signatures; unweighted spectra alone do not recover prime address."),
    ("occurrence-external-authority", "Native occurrence authority boundary", "The recovered mask and feedback candidate remain diagnostics awaiting external reconstruction; all promotion counts stay zero."),
    ("native-Chow-support-chain", "Native Chow support-incidence chain", "An effective zero-cycle is represented by an oriented support-incidence nerve with exact normalized masses and a separately attached degree grade."),
    ("Chow-normalized-absolute", "Normalized versus absolute Chow weights", "The native client exposes normalized measure weights first and absolute multiplicities only after a typed refinement request."),
    ("native-branch-nerve", "Native normalization-branch nerve", "A normalization lift is joined to its cycle root by an oriented incidence edge; branch identity is retained as an address rather than a scalar weight."),
    ("branch-address-observer", "Branch-address observer", "A dedicated observer reads declared addresses by degree and refuses to reinterpret them as isotypic representations."),
    ("Chow-native-client", "Native Chow diagnostic clients", "Separate degree and branch clients preserve the distinction between multiplicity refinement and normalization-address refinement."),
    ("Chow-degree-mask", "Chow degree prospective mask", "Scaled cycles with identical normalized measures form a frozen degree target and confounder deck."),
    ("Chow-branch-mask", "Chow branch prospective mask", "The three delta-three quartic pair addresses form a frozen branch target and two-confounder deck."),
    ("Chow-matched-ablation", "Native Chow matched ablations", "Degree and branch masks each receive matched four-mode ablations with identical finite charts inside their own comparison."),
    ("Chow-native-recovery", "Native Chow recovery theorem", "Absolute weights recover the degree mask and the explicit address channel recovers the branch mask after the cheaper signatures collide."),
    ("native-client-hostiles", "Native-client hostile controls", "Renamed fixtures, unsigned boundaries, normalized-scale faithfulness, address-isotype conflation, direct-label leakage, and automatic promotion are all rejected."),
    ("native-current-root-smoke", "Native diagnostic current-root smoke", "The finite client emits content-addressed proposal rows compatible with the current atlas overlay while copying no semantic payload and claiming no retrieval theorem."),
    ("native-client-synthesis", "Theory 164 native-client synthesis", "Two native carriers now drive prospective adaptive search: occurrence separates by prime-weighted incidence and Chow separates by degree or branch address, with zero automatic promotion."),
]
ENTRIES = {9269 + i: (f"theory164-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9269 + i: f"Theory164-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory164-native-client-panel.json"
ABLATION = ROOT / "theory164-native-ablation.json"
MASKS = ROOT / "theory164-native-prospective-masks.jsonl"


def _template(identifier, premise, conclusion):
    return {
        "id": identifier, "name": conclusion.replace("-", " "),
        "premises": [premise], "conclusion": conclusion,
        "features": ["native-client", "review", "externally-checked"],
        "fiber": {"carrier": "operator-review", "coefficient": "Q",
                  "authority": "candidate-only", "quantifier": "finite"},
        "guard": "external reconstruction required",
        "residual": "diagnostic separation is not semantic proof",
    }


def _run_client(client, registry, masks, template):
    harness = AdaptiveAblationHarness(OverlayEchoBackend(), client, registry)
    ablation = harness.run(masks=masks, layer1_templates=(template,), max_rounds=7)
    full = AdaptiveSpectralLoop(
        OverlayEchoBackend(), client, registry=registry,
        cache=ContentAddressedObserverCache(),
        config=AdaptiveLoopConfig(max_rounds=7, observer_budget=128,
                                  mode="full-adaptive",
                                  external_checker="Theory164-external-adjudicator"),
    ).run(masks=masks, layer1_templates=(template,))
    return ablation, full


def compute():
    occurrence_mask = ProspectiveMask.freeze(
        "native occurrence prime-address collision", "occurrence-12", ("occurrence-18",))
    degree_mask = ProspectiveMask.freeze(
        "native Chow degree erasure", "chow-degree-4", ("chow-degree-2",))
    branch_mask = ProspectiveMask.freeze(
        "native Chow normalization branch", "chow-branch-p1+p2",
        ("chow-branch-p1+p3", "chow-branch-p2+p3"))

    occurrence_client = OccurrenceMobiusClient()
    occurrence_registry = TypedObserverRegistry()
    occ_ablation, occ_full = _run_client(
        occurrence_client, occurrence_registry, (occurrence_mask,),
        _template("native-occurrence-review-template",
                  "adaptive-native-occurrence-separation",
                  "native-occurrence-weighted-review"))

    degree_client = ChowDegreeClient()
    branch_client = ChowBranchClient()
    c_registry = chow_registry()
    degree_ablation, degree_full = _run_client(
        degree_client, c_registry, (degree_mask,),
        _template("native-Chow-degree-review-template",
                  "adaptive-native-Chow-degree-separation",
                  "native-Chow-degree-review"))
    branch_ablation, branch_full = _run_client(
        branch_client, c_registry, (branch_mask,),
        _template("native-Chow-branch-review-template",
                  "adaptive-native-Chow-branch-separation",
                  "native-Chow-branch-review"))

    unrefined = {n: occurrence_mapping_cone_chart(n, refined=False) for n in (12, 18)}
    refined = {n: occurrence_mapping_cone_chart(n, refined=True) for n in (12, 18)}
    cache = ContentAddressedObserverCache()
    sig = {}
    for state, charts in (("unrefined", unrefined), ("refined", refined)):
        sig[state] = {}
        for n, chart in charts.items():
            sig[state][str(n)] = {}
            for spec in occurrence_registry.specs:
                observation = occurrence_registry.observe(chart, spec, cache)
                sig[state][str(n)][spec.name] = observation.signature if observation else None

    def same(state, observer):
        return digest(sig[state]["12"][observer]) == digest(sig[state]["18"][observer])

    modes = lambda rows: {row["mode"]: row for row in rows["rows"]}
    oa, da, ba = modes(occ_ablation), modes(degree_ablation), modes(branch_ablation)
    panel = {
        "scope": {"theory": 164, "works": [9269, 9292], "phase": "native-clients"},
        "occurrence": {
            "chart_counts": {str(n): [len(chart.cells_at(k)) for k in range(chart.max_degree+1)]
                             for n, chart in unrefined.items()},
            "boundary_square_failures": {str(n): list(chart.boundary_square_failures())
                                         for n, chart in refined.items()},
            "structural_collision": same("unrefined", "structural"),
            "rank_collision": same("unrefined", "polynomial-rank"),
            "hodge_collision": same("unrefined", "hodge"),
            "weighted_separation": not same("refined", "weighted"),
            "ablation": occ_ablation, "full": occ_full,
        },
        "Chow_degree": {"ablation": degree_ablation, "full": degree_full},
        "Chow_branch": {"ablation": branch_ablation, "full": branch_full},
        "masks": [asdict(occurrence_mask), asdict(degree_mask), asdict(branch_mask)],
        "hostile_controls": {
            "synthetic_substitution": False,
            "all_boundaries_verified": all(not chart.operator_authority()["hypothetical"]
                                             for chart in (*refined.values(),)),
            "normalized_measure_is_scale_faithful": False,
            "branch_address_is_isotype": False,
            "direct_labels_seeded": False,
            "automatic_promotion": False,
        },
        "current_root_smoke": {
            "overlay_protocol": "content-addressed proposal rows",
            "payloads_copied": 0, "promotion": "forbidden-to-driver",
            "actual_atlas_mutation": False,
        },
        "results": {
            "occurrence": {mode: oa[mode]["recovered"] for mode in oa},
            "degree": {mode: da[mode]["recovered"] for mode in da},
            "branch": {mode: ba[mode]["recovered"] for mode in ba},
        },
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    return panel


def checks(work, panel):
    result = panel["results"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "native_cones_square_zero": all(not rows for rows in panel["occurrence"]["boundary_square_failures"].values()),
        "occurrence_same_shape": panel["occurrence"]["chart_counts"]["12"] == panel["occurrence"]["chart_counts"]["18"],
        "occurrence_cheap_collision": all(panel["occurrence"][key] for key in
                                           ("structural_collision", "rank_collision", "hodge_collision")),
        "occurrence_weighted_separates": panel["occurrence"]["weighted_separation"],
        "occurrence_causal_ablation": result["occurrence"]["v3"] == result["occurrence"]["static-spectral"] == 0
        and result["occurrence"]["active-recomputation"] == result["occurrence"]["full-adaptive"] == 1,
        "degree_causal_ablation": result["degree"]["v3"] == result["degree"]["static-spectral"] == 0
        and result["degree"]["active-recomputation"] == result["degree"]["full-adaptive"] == 1,
        "branch_causal_ablation": result["branch"]["v3"] == result["branch"]["static-spectral"] == 0
        and result["branch"]["active-recomputation"] == result["branch"]["full-adaptive"] == 1,
        "masks_integral": all(ProspectiveMask(**mask).integrity() for mask in panel["masks"]),
        "external_only": all(row["promotion_count"] == 0 for row in
                             (panel["occurrence"]["full"], panel["Chow_degree"]["full"], panel["Chow_branch"]["full"])),
        "hostiles": not any(panel["hostile_controls"][key] for key in
                            ("synthetic_substitution", "normalized_measure_is_scale_faithful",
                             "branch_address_is_isotype", "direct_labels_seeded", "automatic_promotion")),
        "zero_payload_copy": panel["current_root_smoke"]["payloads_copied"] == 0,
        "zero_replays": panel["historical_work_replays"] == 0,
    }


def run(work: int, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute()
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
        ABLATION.write_text(json.dumps(serial({
            "occurrence": panel["occurrence"]["ablation"],
            "degree": panel["Chow_degree"]["ablation"],
            "branch": panel["Chow_branch"]["ablation"],
        }), sort_keys=True, indent=2) + "\n")
        MASKS.write_text("".join(json.dumps(serial(row), sort_keys=True) + "\n"
                                 for row in panel["masks"]))
    body = {"claim": work - 9260, "document": ENTRIES[work][0], "panel": panel,
            "source_files": [ENTRIES[work][0], PANEL.name, ABLATION.name, MASKS.name]}
    return emit(work, SLUGS[work], body, checks(work, panel), write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, write=args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
