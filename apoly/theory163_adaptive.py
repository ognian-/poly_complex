#!/usr/bin/env python3
"""Theory 163 adaptive operator-search phase, Works 9213--9236."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json

from adaptive_operator_chart import (
    AtlasOperatorChartDecoder, ChartCell, ContentAddressedObserverCache,
    OperatorChart, SignedBoundary, TypedObserverRegistry, digest,
)
from atlas_adaptive_spectral_loop_v1 import (
    AdaptiveAblationHarness, AdaptiveLoopConfig, AdaptiveSpectralLoop,
    OccurrenceMobiusClientStub, OverlayEchoBackend, ProspectiveMask,
    V3SearchBackend,
)
from persistent_federated_atlas import PersistentFederatedAtlas
from theory163_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("signed-operator-chart", "Finite signed OperatorChart",
     "A disposable finite OperatorChart separates structural incidence from signed boundary data and records the authority of every boundary column."),
    ("unsigned-incidence-guard", "Unsigned-incidence guard",
     "An incidence list without coefficients remains structural adjacency; the engine never invents alternating signs or calls it a chain operator."),
    ("boundary-sidecar", "Content-addressed boundary sidecar",
     "Verified and hypothetical signed boundaries, weights, gradings, isotypes and addresses enter through digest-checked sidecars with explicit authority."),
    ("address-axis-exposure", "Finite-chart address exposure",
     "The chart decoder exposes canonical fibre or sidecar addresses and retains absent edge addresses as unspecified rather than fabricating coordinates."),
    ("residual-metadata-exposure", "Normalized residual metadata exposure",
     "Federated record metadata now joins its normalized residual row so exact observer, kernel and zero semantics reach search clients without copying payloads."),
    ("typed-observer-registry", "Typed operator-observer registry",
     "A costed registry orders structural, polynomial-rank, Hodge, weighted, isotypic and grading-moment observers by declared requirements."),
    ("structural-observer", "Cheap structural observer",
     "Degree counts, structural incidences, components, address presence and operator-authority counts provide the first collision screen."),
    ("polynomial-rank-observer", "Polynomial-rank observer",
     "Exact rational boundary ranks, chain dimensions and boundary-square failures provide a coefficient-aware second diagnostic tier."),
    ("hodge-observer", "Finite Hodge observer",
     "Degreewise Hodge ranks, nullities and exact power traces are recomputed on the current signed chart and remain response signatures rather than complete invariants."),
    ("weighted-observer", "Weighted incidence observer",
     "Exact weighted boundary-Gram moments expose multiplicity data invisible to the unweighted chart while retaining the source of every weight."),
    ("isotypic-observer", "Isotypic block observer",
     "Declared symmetry labels split degree counts and signed boundary ranks into finite isotypic blocks without inferring an absent group action."),
    ("moment-observer", "Relative-grading moment observer",
     "Polynomial grading moments and exact incidence commutator ranks connect the adaptive engine to the chart-relative P(N) calculus."),
    ("observer-cache", "Content-addressed observer cache",
     "Chart digest, observer version and operator channel key a disposable cache; verified and hypothetical computations cannot collide."),
    ("collision-scheduler", "Collision-driven observer scheduler",
     "The scheduler escalates one typed observer tier at a time only while visible chart fingerprints collide and the finite observer budget remains."),
    ("v3-outer-adapter", "Common V3 outer adapter",
     "The adaptive loop reconstructs a V3 driver over each finite overlay, normalizes its typed result channels and leaves V3 retrieval semantics unchanged."),
    ("finite-visibility-overlay", "Finite diagnostic visibility overlay",
     "Verified diagnostic rows enter a capped temporary overlay; they neither copy semantic payloads nor modify the append-only atlas."),
    ("delayed-reentry", "Delayed diagnostic re-entry",
     "New operator observations and refinement requests become searchable only in the following outer round before the existing feedback grammar may use them."),
    ("hypothetical-quarantine", "Hypothetical-operator quarantine",
     "Speculative signed completions are computed in a separate channel and never enter V3 retrieval, grammar premises or external-review authority."),
    ("occurrence-client-interface", "Occurrence--Mobius client interface",
     "A synthetic two-chart fixture tests multiplicity-aware orchestration while explicitly carrying test-only authority until the native occurrence module supplies its client."),
    ("adaptive-prospective-mask", "Adaptive prospective mask",
     "A digest-frozen target and confounder deck evaluates recovery without placing the hidden answer or its direct label into search seeds."),
    ("four-mode-ablation", "Four-mode causal ablation",
     "Matched V3, static spectral, active recomputation and full adaptive modes distinguish retrieval gain, recomputation gain and feedback gain."),
    ("adaptive-benchmark", "Multiplicity-collision adaptive benchmark",
     "The designed occurrence-interface collision survives V3 and static Hodge, separates under active weighted recomputation, and yields one review-only full-loop candidate."),
    ("engine-hostile-controls", "Adaptive-engine hostile controls",
     "Unsigned incidence, invalid sidecar digests, hypothetical operators, overlay caps, mask integrity and external-only promotion form independent hostile controls."),
    ("adaptive-engine-synthesis", "Adaptive spectral-search synthesis",
     "One bounded outer loop now joins V3 retrieval, actively recomputed typed operators, collision-directed refinement, delayed feedback and external adjudication with zero automatic promotions."),
]
ENTRIES = {9213 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9213 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory163-adaptive-panel.json"
ABLATION = ROOT / "theory163-adaptive-ablation.json"
MASKS = ROOT / "theory163-adaptive-prospective-masks.jsonl"
MANIFEST = "atlas-deltas/theory162/atlas/manifest.json"


def feedback_template():
    return {
        "id": "weighted-refinement-template",
        "name": "weighted occurrence quotient review",
        "premises": ["adaptive-weighted-occurrence-separation"],
        "conclusion": "weighted-occurrence-quotient-review",
        "features": ["weighted", "occurrence", "review"],
        "fiber": {"carrier": "operator-review", "authority": "candidate-only",
                  "quantifier": "finite"},
        "guard": "external reconstruction required",
        "residual": "synthetic client is not theorem evidence",
    }


def prospective_mask():
    return ProspectiveMask.freeze(
        "weighted occurrence collision", "occurrence-18-stub",
        ("occurrence-12-stub",))


class HypotheticalFixtureClient:
    name = "hypothetical-quarantine-fixture"

    def charts(self, _search, _overlay):
        cells = (
            ChartCell("hv0", 0), ChartCell("hv1", 0),
            ChartCell("he", 1, boundary=SignedBoundary.make(
                {"hv0": -1, "hv1": 1}, verified=False,
                authority="deliberate-hypothesis")),
        )
        return {"hypothetical": OperatorChart(
            "hypothetical", cells, "designed-hostile-fixture")}

    def refinement_overlay(self, _observer, _collisions, _round):
        return ()


def v3_smoke():
    query = {
        "name": "theory163-adaptive-v3-smoke",
        "channels": [["engine-smoke-seed"]],
        "required_tokens": ["t163enginesmokexyz"],
        "axes": {"authority": "proposal-only", "quantifier": "finite"},
        "max_inputs": 1, "hops": 0, "beam_width": 4,
        "top_per_channel": 2, "mask_labels": True,
        "expected_targets": ["engine-smoke-seed"],
        "adaptive_axes": [], "seek_horns": False, "seek_residuals": False,
    }
    overlay = ({
        "id": "engine-smoke-seed", "collection": "nodes", "name": "masked",
        "lineage": "theory163-test", "features": ["t163enginesmokexyz"],
        "fiber": {"authority": "proposal-only", "quantifier": "finite",
                  "carrier": "operator-chart", "address": "retained"},
        "status": "temporary-candidate-only", "residual": "smoke",
    },)
    result = V3SearchBackend(ROOT, MANIFEST, query).run(overlay, 0)
    return {
        "masked_complete": result["holdout"]["complete"],
        "recovered": result["holdout"]["recovered"],
        "retrieved_ids": result["retrieved_ids"],
        "payloads_copied": result["payloads_copied"],
        "promotion": result["promotion"], "atlas_root": result["atlas_root"],
        "digest": result["digest"],
    }


def compute(*, run_actual_v3=False):
    mask = prospective_mask()
    template = feedback_template()
    registry = TypedObserverRegistry()
    unrefined = {label: OccurrenceMobiusClientStub._chart(label, refined=False)
                 for label in ("occurrence-12-stub", "occurrence-18-stub")}
    refined = {label: OccurrenceMobiusClientStub._chart(label, refined=True)
               for label in unrefined}
    observer_signatures = {}
    cache = ContentAddressedObserverCache()
    for state, charts in (("unrefined", unrefined), ("refined", refined)):
        observer_signatures[state] = {}
        for label, chart in charts.items():
            observer_signatures[state][label] = {}
            for spec in registry.specs:
                observation = registry.observe(chart, spec, cache)
                observer_signatures[state][label][spec.name] = (
                    observation.signature if observation else None)
    before_hits = cache.hits
    for spec in registry.specs:
        registry.observe(refined["occurrence-12-stub"], spec, cache)
    cache_reuse_hits = cache.hits - before_hits

    ablation = AdaptiveAblationHarness(
        OverlayEchoBackend(), OccurrenceMobiusClientStub(), registry).run(
            masks=(mask,), layer1_templates=(template,))
    full = AdaptiveSpectralLoop(
        OverlayEchoBackend(), OccurrenceMobiusClientStub(), registry=registry,
        config=AdaptiveLoopConfig(mode="full-adaptive",
                                  external_checker="Theory163-external-adjudicator"),
    ).run(masks=(mask,), layer1_templates=(template,))
    hypothetical = AdaptiveSpectralLoop(
        OverlayEchoBackend(), HypotheticalFixtureClient(), registry=registry,
        config=AdaptiveLoopConfig(max_rounds=2, mode="active-recomputation"),
    ).run()

    atlas = PersistentFederatedAtlas(ROOT, MANIFEST)
    try:
        residual = atlas.record_meta("T162-RES-RESULT-001")
        decoded = AtlasOperatorChartDecoder(atlas).decode(
            "receipt-edge", ("t162-e-work-8901",))
    finally:
        atlas.connection.close()
    addresses = {cell.identifier: cell.address for cell in decoded.cells}
    boundary_authority = decoded.operator_authority()

    modes = {row["mode"]: row for row in ablation["rows"]}
    same = lambda observer: digest(observer_signatures["refined"]["occurrence-12-stub"][observer]) == digest(
        observer_signatures["refined"]["occurrence-18-stub"][observer])
    panel = {
        "scope": {"theory": 163, "works": [9213, 9236], "phase": "adaptive-engine"},
        "operator_chart": {
            "observer_order": [spec.name for spec in registry.specs],
            "observer_costs": {spec.name: spec.cost for spec in registry.specs},
            "verified_boundaries": len(boundary_authority["verified"]),
            "unsigned_boundaries": len(boundary_authority["unsigned"]),
            "decoded_addresses": addresses,
            "residual_metadata": {key: residual[key] for key in
                                  ("observer", "kernel", "zero_means", "residual")},
            "cache": cache.report(), "cache_reuse_hits": cache_reuse_hits,
        },
        "fixture_separation": {
            "authority": "synthetic interface fixture; not arithmetic evidence",
            "structural_collision": same("structural"),
            "polynomial_rank_collision": same("polynomial-rank"),
            "hodge_collision": same("hodge"),
            "weighted_separates": not same("weighted"),
            "isotypic_separates": not same("isotypic"),
            "moment_separates": not same("moment"),
        },
        "ablation": ablation,
        "full_loop": {
            "rounds": len(full["rounds"]),
            "round_trace": full["rounds"],
            "observer_cost": full["observer_cost"],
            "observers": full["observers_executed"],
            "verified_overlay": len(full["verified_overlay"]),
            "verified_overlay_ids": [row["id"] for row in full["verified_overlay"]],
            "candidates": len(full["feedback_candidates"]),
            "review_queue": list(full["review_queue"]),
            "mask_results": list(full["masks"]),
            "promotion_count": full["promotion_count"],
            "delayed_reentry": any(row["newly_visible"] for row in full["rounds"][1:]),
        },
        "hypothetical": {
            "quarantined": len(hypothetical["hypothetical_quarantine"]),
            "quarantined_ids": [row["id"] for row in hypothetical["hypothetical_quarantine"]],
            "entered_verified_overlay": any(
                row["fiber"]["authority"] == "hypothetical-operator-diagnostic"
                for row in hypothetical["verified_overlay"]),
            "promotion_count": hypothetical["promotion_count"],
        },
        "prospective_mask": asdict(mask),
        "actual_v3_smoke": v3_smoke() if run_actual_v3 else {
            "status": "not-run-for-this-claim; exercised by regression and Works 9227/9235/9236"},
        "test_command": "PYTHONPATH=apoly python apoly/test_theory163_adaptive_engine.py -v",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "six_observers_ordered": panel["operator_chart"]["observer_order"] == [
            "structural", "polynomial-rank", "hodge", "weighted", "isotypic", "moment"],
        "residual_exactly_exposed": residual["residual"] == "no further loss under stated adapter",
        "address_gap_not_fabricated": addresses["t162-e-work-8901"] == "unspecified",
        "endpoint_addresses_retained": addresses["t162-theory"] == addresses["t162-work-8901"] == "retained",
        "cache_reused": cache_reuse_hits == len(registry.specs),
        "cheap_collisions_retained": all(panel["fixture_separation"][key] for key in
                                         ("structural_collision", "polynomial_rank_collision", "hodge_collision")),
        "rich_observers_separate": all(panel["fixture_separation"][key] for key in
                                       ("weighted_separates", "isotypic_separates", "moment_separates")),
        "v3_and_static_fail_mask": modes["v3"]["recovered"] == modes["static-spectral"]["recovered"] == 0,
        "active_and_full_recover_mask": modes["active-recomputation"]["recovered"] == modes["full-adaptive"]["recovered"] == 1,
        "full_adds_one_review_candidate": modes["full-adaptive"]["candidates"] == 1,
        "mask_integrity": mask.integrity() and all(row["integrity"] for row in full["masks"]),
        "delayed_reentry": panel["full_loop"]["delayed_reentry"],
        "external_review_only": all(row["promotion"] == "not-authorized" for row in full["review_queue"]),
        "hypothetical_quarantined": panel["hypothetical"]["quarantined"] > 0 and not panel["hypothetical"]["entered_verified_overlay"],
        "promotions_zero": panel["automatic_promotions"] == full["promotion_count"] == hypothetical["promotion_count"] == 0,
        "historical_replays_zero": panel["historical_work_replays"] == 0,
    }
    if run_actual_v3:
        checks.update({
            "actual_v3_masked_recovery": panel["actual_v3_smoke"]["masked_complete"],
            "actual_v3_zero_copy": panel["actual_v3_smoke"]["payloads_copied"] == 0,
            "actual_v3_no_promotion": panel["actual_v3_smoke"]["promotion"] == "forbidden-to-driver",
        })
    return panel, checks


def run(work: int, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    run_actual_v3 = work in (9227, 9235, 9236)
    panel, checks = compute(run_actual_v3=run_actual_v3)
    checks = {**phase_common(work, ENTRIES[work][0]), **checks}
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
        ABLATION.write_text(json.dumps(serial(panel["ablation"]), sort_keys=True, indent=2) + "\n")
        MASKS.write_text(json.dumps(serial(panel["prospective_mask"]), sort_keys=True) + "\n")
    body = {
        "claim": work - 9140, "document": ENTRIES[work][0],
        "panel": panel, "source_files": [ENTRIES[work][0], PANEL.name,
                                          ABLATION.name, MASKS.name],
    }
    return emit(work, SLUGS[work], body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, write=args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
