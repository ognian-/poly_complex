#!/usr/bin/env python3
"""Collision-driven spectral diagnostics around the common V3 atlas search.

This module is an outer proposal controller.  V3 remains the retrieval engine;
signed operator charts are finite disposable views; the existing V2 feedback
loop remains the grammar component; and every resulting candidate is queued
for an external checker.  No method here can mutate an atlas or promote a
mathematical claim.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from fractions import Fraction as Q
import itertools
from pathlib import Path
from typing import Iterable, Mapping, Protocol

from adaptive_operator_chart import (
    ChartCell, ContentAddressedObserverCache, Observation, OperatorChart,
    SignedBoundary, TypedObserverRegistry, canonical, digest,
)
from atlas_feedback_loop_v2 import run_feedback_v2
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver


def retrieved_ids(result):
    """Normalize V3's typed result channels for the feedback interface."""
    ids = set()
    # Rejected rows remain auditable in the V3 result but are not visible facts
    # for grammar premises.
    for channel in ("strict", "adapter_relaxed", "multi_input"):
        for row in result.get(channel, ()):
            ids.update(map(str, row.get("ids", ())))
    for row in result.get("horns", ()):
        ids.update(map(str, row.get("matched_faces", ())))
    for row in result.get("residual_followups", ()):
        ids.add(str(row.get("id")))
    return tuple(sorted(x for x in ids if x and x != "None"))


class SearchBackend(Protocol):
    def run(self, overlay: tuple[dict, ...], round_number: int) -> dict: ...


@dataclass(frozen=True)
class V3SearchBackend:
    root: Path
    manifest: str
    query: AtlasSearchQueryV3 | dict
    adapters: tuple[dict, ...] = ()
    commuting_squares: tuple[tuple[str, ...], ...] = ()
    commuting_cubes: tuple[tuple[str, ...], ...] = ()
    cache_dir: Path | None = None

    def run(self, overlay, round_number):
        query = self.query if isinstance(self.query, AtlasSearchQueryV3) else AtlasSearchQueryV3.from_dict(self.query)
        driver = CoherentAdaptiveAtlasSearchDriver(
            self.root, self.manifest, overlay, self.adapters,
            self.commuting_squares, self.commuting_cubes, cache_dir=self.cache_dir,
        )
        try:
            result = driver.run(query)
        finally:
            driver.close()
        result["retrieved_ids"] = list(retrieved_ids(result))
        result["adaptive_outer_round"] = round_number
        return result


@dataclass(frozen=True)
class OverlayEchoBackend:
    """Deterministic test backend; not evidence about atlas prevalence."""
    fixed_ids: tuple[str, ...] = ()

    def run(self, overlay, round_number):
        ids = tuple(sorted(set(self.fixed_ids) | {str(row["id"]) for row in overlay}))
        result = {"driver": "overlay-echo-test-backend", "round": round_number,
                  "retrieved_ids": list(ids), "promotion": "forbidden-to-driver"}
        result["digest"] = digest(result)
        return result


@dataclass(frozen=True)
class ProspectiveMask:
    name: str
    target: str
    confounders: tuple[str, ...]
    answer_digest: str
    mask_digest: str

    @staticmethod
    def freeze(name: str, target: str, confounders: Iterable[str]):
        confounders = tuple(sorted(map(str, confounders)))
        answer = {"target": str(target), "confounders": confounders}
        return ProspectiveMask(
            str(name), str(target), confounders, digest(answer),
            digest({"name": str(name), "answer_digest": digest(answer),
                    "policy": "target-and-direct-labels-not-search-seeds"}),
        )

    def integrity(self):
        answer = {"target": self.target, "confounders": self.confounders}
        return (self.answer_digest == digest(answer) and
                self.mask_digest == digest({"name": self.name,
                    "answer_digest": self.answer_digest,
                    "policy": "target-and-direct-labels-not-search-seeds"}))


class DiagnosticClient(Protocol):
    name: str

    def charts(self, search_result: dict, overlay: tuple[dict, ...]) -> Mapping[str, OperatorChart]: ...

    def refinement_overlay(self, observer: str, collisions: tuple[tuple[str, ...], ...],
                           round_number: int) -> tuple[dict, ...]: ...


@dataclass(frozen=True)
class OccurrenceMobiusClientStub:
    """Synthetic interface fixture pending the native occurrence module.

    The fixture deliberately asserts no number-theoretic theorem.  It has two
    isomorphic unweighted path complexes whose independently supplied weights,
    isotypes, and occurrence gradings differ.  It tests orchestration and the
    separation of observer authority only.
    """
    name: str = "occurrence-Mobius-interface-stub"

    @staticmethod
    def _chart(label, *, refined):
        vertex_ids = tuple(f"{label}-v{i}" for i in range(4))
        if label == "occurrence-12-stub":
            weights, isotypes, grades = (1, 2, 4), ("p", "q", "p"), (0, 1, 2, 3)
        else:
            weights, isotypes, grades = (1, 3, 3), ("q", "p", "q"), (0, 1, 1, 3)
        cells = [ChartCell(v, 0, address=f"{label}:0:{i}",
                           gradings=(("occurrence", grades[i]),),
                           isotype=isotypes[min(i, 2)]) for i, v in enumerate(vertex_ids)]
        for i in range(3):
            eid = f"{label}-e{i}"
            boundary = SignedBoundary.make(
                {vertex_ids[i]: -1, vertex_ids[i + 1]: 1}, verified=True,
                authority="synthetic-interface-fixture")
            cells.append(ChartCell(
                eid, 1, structural_incidence=(vertex_ids[i], vertex_ids[i + 1]),
                boundary=boundary, address=f"{label}:1:{i}",
                weight=Q(weights[i] if refined else 1),
                gradings=(("occurrence", i + 1),), isotype=isotypes[i],
            ))
        return OperatorChart(label, tuple(cells), "synthetic-interface-fixture",
                             (("authority", "test-only-not-number-theoretic-evidence"),
                              ("refined", str(refined).lower())))

    def charts(self, search_result, overlay):
        refined = any("reveal-multiplicity-weights" in row.get("features", ()) for row in overlay)
        return {label: self._chart(label, refined=refined)
                for label in ("occurrence-12-stub", "occurrence-18-stub")}

    def refinement_overlay(self, observer, collisions, round_number):
        if observer == "weighted" and not collisions:
            return ({
                "id": "adaptive-weighted-occurrence-separation",
                "collection": "nodes", "name": "weighted occurrence separation diagnostic",
                "lineage": "theory163-adaptive-diagnostic",
                "features": ["weighted", "occurrence", "observer-separated",
                             "external-review-required"],
                "fiber": {"carrier": "operator-separation-diagnostic", "coefficient": "Q",
                          "authority": "proposal-only", "quantifier": "finite",
                          "receiver": "weighted-Hodge", "address": "retained"},
                "status": "temporary-diagnostic-candidate",
                "residual": "synthetic separation requires native occurrence reconstruction",
                "visible_after_round": round_number + 1,
            },)
        if not collisions or observer not in ("structural", "polynomial-rank", "hodge"):
            return ()
        row = {
            "id": "adaptive-request-occurrence-multiplicity-weights",
            "collection": "nodes", "name": "multiplicity weight refinement request",
            "lineage": "theory163-adaptive-diagnostic",
            "features": ["reveal-multiplicity-weights", "collision-driven-refinement"],
            "fiber": {"carrier": "operator-refinement-request", "coefficient": "Q",
                      "authority": "proposal-only", "quantifier": "finite",
                      "receiver": "weighted-Hodge", "address": "retained"},
            "status": "temporary-diagnostic-candidate",
            "residual": "unweighted operator fingerprints still collide",
            "visible_after_round": round_number + 1,
        }
        return (row,)


@dataclass(frozen=True)
class AdaptiveLoopConfig:
    max_rounds: int = 7
    observer_budget: int = 64
    overlay_cap: int = 96
    candidate_cap: int = 32
    mode: str = "full-adaptive"
    hypothetical_visibility: str = "quarantine"
    external_checker: str = "unassigned-external-checker"

    def __post_init__(self):
        if self.mode not in {"v3", "static-spectral", "active-recomputation", "full-adaptive"}:
            raise ValueError("unknown adaptive-loop mode")
        if self.hypothetical_visibility != "quarantine":
            raise ValueError("hypothetical operators must remain quarantined")


def _collision_partition(observations, chart_names, observer_names):
    buckets = {}
    for chart in chart_names:
        fingerprint = []
        for observer in observer_names:
            item = observations.get(chart, {}).get(observer)
            if item is not None:
                # Cache keys intentionally include the chart address; equality
                # testing must compare observed values rather than addresses.
                fingerprint.append((observer, digest(item.signature)))
        buckets.setdefault(tuple(fingerprint), []).append(chart)
    return tuple(sorted((tuple(sorted(values)) for values in buckets.values() if len(values) > 1),
                        key=lambda row: (len(row), row)))


def _mask_result(mask, observations, observer_names):
    if mask.target not in observations or any(item not in observations for item in mask.confounders):
        return {"name": mask.name, "recovered": False, "reason": "chart-not-visible",
                "integrity": mask.integrity()}
    def fingerprint(chart):
        return tuple((observer, digest(observations[chart][observer].signature))
                     for observer in observer_names if observer in observations[chart])
    target = fingerprint(mask.target)
    return {"name": mask.name,
            "recovered": bool(target) and all(target != fingerprint(other) for other in mask.confounders),
            "reason": "observer-separated" if target else "no-observer-visible",
            "integrity": mask.integrity()}


class AdaptiveSpectralLoop:
    def __init__(self, backend: SearchBackend, client: DiagnosticClient, *,
                 registry=None, cache=None, config=None):
        self.backend = backend
        self.client = client
        self.registry = registry or TypedObserverRegistry()
        self.cache = cache or ContentAddressedObserverCache()
        self.config = config or AdaptiveLoopConfig()

    @staticmethod
    def _observation_overlay(chart_name: str, observation: Observation, round_number: int):
        oid = f"adaptive-observation-{observation.observer}-{digest((chart_name, observation.cache_key))[:16]}"
        return {
            "id": oid, "collection": "nodes",
            "name": f"{observation.observer} diagnostic on {chart_name}",
            "lineage": "theory163-adaptive-diagnostic",
            "features": [observation.observer, "operator-observation",
                         f"signature-{observation.cache_key[:16]}", "address-retained"],
            "fiber": {"carrier": "finite-operator-chart", "coefficient": "Q",
                      "authority": observation.authority, "quantifier": "finite",
                      "receiver": observation.observer, "address": "retained"},
            "status": "temporary-diagnostic-candidate",
            "residual": "observer equality is diagnostic and not semantic equality",
            "visible_after_round": round_number + 1,
            "chart_digest": observation.chart_digest,
            "observer_cache_key": observation.cache_key,
        }

    def _specs_for_round(self, round_number):
        specs = self.registry.specs
        if self.config.mode == "v3":
            return ()
        if self.config.mode == "static-spectral":
            return tuple(spec for spec in specs if spec.name in ("structural", "hodge")) if round_number == 0 else ()
        # One new tier per round makes the reason for every refinement visible
        # and forces a delayed-search boundary between diagnostic stages.
        return tuple(spec for spec in specs if spec.tier == round_number)

    def run(self, *, base_overlay=(), masks=(), initial_seeds=(), rules=(),
            layer1_templates=(), layer2_templates=()):
        base_overlay = tuple(dict(row) for row in base_overlay)
        masks = tuple(masks)
        if not all(mask.integrity() for mask in masks):
            raise ValueError("prospective mask integrity failure")
        pending_verified, visible_verified = [], []
        quarantined = []
        feedback_overlay = []
        feedback_candidates = []
        observations = {}
        executed_observers = []
        rounds = []
        observer_cost = 0
        seen_overlay_ids = {row["id"] for row in base_overlay}
        seen_candidate_conclusions = set()
        for round_number in range(self.config.max_rounds):
            newly_visible = [row for row in pending_verified
                             if int(row.get("visible_after_round", 0)) <= round_number]
            pending_verified = [row for row in pending_verified if row not in newly_visible]
            for row in newly_visible:
                if row["id"] not in seen_overlay_ids and len(visible_verified) < self.config.overlay_cap:
                    visible_verified.append(row); seen_overlay_ids.add(row["id"])
            effective = tuple(base_overlay + tuple(visible_verified) + tuple(feedback_overlay))
            search_result = self.backend.run(effective, round_number)
            search_result.setdefault("retrieved_ids", list(retrieved_ids(search_result)))
            charts = dict(self.client.charts(search_result, effective))
            before_misses = self.cache.misses
            round_observers = []
            prior_names = tuple(dict.fromkeys(executed_observers))
            prior_collisions = _collision_partition(observations, sorted(charts), prior_names)
            resolved_before = bool(prior_names) and len(charts) > 1 and not prior_collisions
            scheduled_specs = () if (resolved_before and self.config.mode in {
                "active-recomputation", "full-adaptive"}) else self._specs_for_round(round_number)
            for spec in scheduled_specs:
                if observer_cost + spec.cost * max(1, len(charts)) > self.config.observer_budget:
                    continue
                for chart_name, chart in sorted(charts.items()):
                    observation = self.registry.observe(chart, spec, self.cache, hypothetical=False)
                    if observation is None:
                        continue
                    observations.setdefault(chart_name, {})[spec.name] = observation
                    overlay = self._observation_overlay(chart_name, observation, round_number)
                    pending_verified.append(overlay)
                    observer_cost += spec.cost
                    round_observers.append({"chart": chart_name, "observer": spec.name,
                                            "verified": observation.verified,
                                            "cache_key": observation.cache_key})
                    # Speculative completions are computed, but never fed into
                    # V3 or the grammar feedback loop.
                    if chart.operator_authority()["hypothetical"]:
                        hypothetical = self.registry.observe(chart, spec, self.cache, hypothetical=True)
                        if hypothetical is not None:
                            quarantined.append(self._observation_overlay(chart_name, hypothetical, round_number))
                if round_observers:
                    executed_observers.append(spec.name)
            active_names = tuple(dict.fromkeys(executed_observers))
            collisions = _collision_partition(observations, sorted(charts), active_names)
            if self.config.mode in {"active-recomputation", "full-adaptive"} and round_observers:
                last = round_observers[-1]["observer"]
                for row in self.client.refinement_overlay(last, collisions, round_number):
                    if row["id"] not in seen_overlay_ids:
                        pending_verified.append(dict(row))

            feedback_round = None
            if self.config.mode == "full-adaptive":
                eligible_l1 = tuple(template for template in layer1_templates
                                    if template["conclusion"] not in seen_candidate_conclusions)
                eligible_l2 = tuple(template for template in layer2_templates
                                    if template["conclusion"] not in seen_candidate_conclusions)
                remaining_candidates = max(0, self.config.candidate_cap - len(feedback_candidates))
                if remaining_candidates:
                    retrieved = set(search_result["retrieved_ids"])
                    delayed_conclusions = tuple(
                        candidate["conclusion"] for candidate in feedback_candidates
                        if candidate["id"] in retrieved)
                    one = run_feedback_v2(
                        base_overlay=effective,
                        initial_seeds=tuple(initial_seeds) + delayed_conclusions,
                        rules=tuple(rules),
                        layer1_templates=eligible_l1, layer2_templates=eligible_l2,
                        search=lambda _overlay, _candidate_ids, _inner_round: {
                            "retrieved_ids": list(search_result["retrieved_ids"]),
                            "digest": search_result["digest"],
                        }, max_rounds=1, candidate_cap=remaining_candidates,
                    )
                else:
                    one = {"candidates": (), "authority": "candidate visibility only"}
                for candidate in one["candidates"]:
                    if candidate["conclusion"] in seen_candidate_conclusions:
                        continue
                    seen_candidate_conclusions.add(candidate["conclusion"])
                    feedback_candidates.append(candidate)
                    feedback_overlay.append({
                        "id": candidate["id"], "collection": "nodes", "name": candidate["name"],
                        "lineage": "theory163-adaptive-feedback-candidate",
                        "features": candidate["features"], "fiber": candidate["fiber"],
                        "status": candidate["status"], "residual": candidate["residual"],
                        "ancestry": candidate["ancestry"], "layer": candidate["layer"],
                    })
                feedback_round = {"new_candidates": [x["id"] for x in one["candidates"]],
                                  "authority": one["authority"]}
            rounds.append({
                "round": round_number, "search_digest": search_result["digest"],
                "retrieved": len(search_result["retrieved_ids"]),
                "visible_diagnostics": len(visible_verified),
                "newly_visible": [row["id"] for row in newly_visible],
                "observers": round_observers, "operator_recomputations": self.cache.misses - before_misses,
                "collisions": [list(row) for row in collisions], "feedback": feedback_round,
                "pending_for_next_round": len(pending_verified),
            })
        active_names = tuple(dict.fromkeys(executed_observers))
        mask_results = tuple(_mask_result(mask, observations, active_names) for mask in masks)
        review_queue = tuple({
            "id": candidate["id"], "conclusion": candidate["conclusion"],
            "checker": self.config.external_checker,
            "status": "awaiting-external-adjudication", "promotion": "not-authorized",
        } for candidate in feedback_candidates)
        result = {
            "engine": "adaptive-spectral-loop/v1", "mode": self.config.mode,
            "client": self.client.name, "rounds": rounds,
            "observers_executed": list(active_names), "observer_cost": observer_cost,
            "observations": {chart: {name: asdict(item) for name, item in rows.items()}
                             for chart, rows in observations.items()},
            "verified_overlay": visible_verified,
            "pending_verified_overlay": pending_verified,
            "hypothetical_quarantine": quarantined,
            "feedback_candidates": feedback_candidates, "review_queue": review_queue,
            "masks": mask_results, "cache": self.cache.report(),
            "promotion_count": 0, "promotion": "external-checker-only",
            "limits": asdict(self.config),
        }
        result["digest"] = digest(result)
        return result


class AdaptiveAblationHarness:
    MODES = ("v3", "static-spectral", "active-recomputation", "full-adaptive")

    def __init__(self, backend, client, registry=None):
        self.backend, self.client = backend, client
        self.registry = registry or TypedObserverRegistry()

    def run(self, *, masks=(), base_overlay=(), initial_seeds=(), rules=(),
            layer1_templates=(), layer2_templates=(), max_rounds=7):
        rows = []
        for mode in self.MODES:
            engine = AdaptiveSpectralLoop(
                self.backend, self.client, registry=self.registry,
                cache=ContentAddressedObserverCache(),
                config=AdaptiveLoopConfig(max_rounds=max_rounds, mode=mode,
                                          external_checker="ablation-external-checker"),
            )
            result = engine.run(
                base_overlay=base_overlay, masks=masks, initial_seeds=initial_seeds,
                rules=rules, layer1_templates=layer1_templates,
                layer2_templates=layer2_templates,
            )
            rows.append({
                "mode": mode, "recovered": sum(row["recovered"] for row in result["masks"]),
                "masks": len(result["masks"]), "observer_cost": result["observer_cost"],
                "observer_recomputations": sum(row["operator_recomputations"] for row in result["rounds"]),
                "candidates": len(result["feedback_candidates"]),
                "quarantined": len(result["hypothetical_quarantine"]),
                "promotions": result["promotion_count"], "digest": result["digest"],
            })
        result = {"harness": "adaptive-spectral-ablation/v1", "rows": rows,
                  "authority": "designed interface benchmark, not natural prevalence",
                  "promotion_count": 0}
        result["digest"] = digest(result)
        return result


__all__ = [
    "SearchBackend", "V3SearchBackend", "OverlayEchoBackend", "ProspectiveMask",
    "DiagnosticClient", "OccurrenceMobiusClientStub", "AdaptiveLoopConfig",
    "AdaptiveSpectralLoop", "AdaptiveAblationHarness", "retrieved_ids",
]
