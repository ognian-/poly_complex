#!/usr/bin/env python3
"""Driven ConstructionSketch V3 pilot: typed plans, not mathematical promotion.

The executor uses Theory223's dependent unifier on every shared input context.
Its rule table is a bounded, receiver-specific search grammar.  An executed
plan means its *declared* ports and hard guards fit; the cited mathematical
arguments still require receiver-local adjudication.  Atlas V3 is invoked
separately as a retrieval engine and is never treated as a constructor.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, replace
import json
from pathlib import Path
from typing import Any

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory222_sketch import ConstructionSketch
from theory223_interfaces import UnificationFailure, app, const, substitute, unify_pair, var
from theory241_common import ROOT, digest, file_digest, finalize_panel, load, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory244/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory244/grammar-manifest.json"
PARENT_CONE_ID = "t244-client-cone"
PARENT_CONE_PAYLOAD_SHA256 = "b73c11f9f6992b955bb8aaf3b75ff95615964d48e71e0b6c5fd7ee7a62aef047"
PARENT_CONE_SEGMENT_SHA256 = "d8e071ef0bceb1fb9951a113102f7de7c90876e4b77e77131d59620f65bcce59"
PARENT_CONE_SOURCE = "theory244-cone-correspondence.md"
PARENT_CONE_SOURCE_SHA256 = "2a59abe8eb7b57f6bfd68f2ec85c4c4b452824e114e1924e92b74d22e1eda091"
MAX_DEPTH = 8
MAX_HOLES = 3
MAX_ROUTES = 24
MAX_OVERFLOW_DIAGNOSTICS = 24
MAX_PROPOSAL_QUESTIONS = 64


def port(sort: str, coefficient: str = "Q", branch: str = "ordered-s",
         obj: str = "split-X", realization: str = "native", root: str = "none"):
    """Closed six-axis port; shared variables may replace any value."""
    def atom(value):
        return value if isinstance(value, tuple) else const(value)
    return app("Port", *(atom(x) for x in (sort, coefficient, branch, obj, realization, root)))


def sort_of(term):
    return term[2][0][1]


def fresh(term, prefix):
    if term[0] == "var":
        return var(prefix + term[1])
    if term[0] == "app":
        return app(term[1], *(fresh(x, prefix) for x in term[2]))
    if term[0] == "record":
        return ("record", tuple((k, fresh(v, prefix)) for k, v in term[1]))
    return term


@dataclass(frozen=True)
class Seed:
    id: str
    term: tuple
    evidence: str
    authority: str
    provenance: dict[str, Any] | None = None


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple[tuple, ...]
    output: tuple
    shape: str
    evidence: str
    authority: str
    hard_guards: tuple[str, ...] = ()
    guard_debt: tuple[str, ...] = ()
    residual: str = "none"
    cost: int = 1


O = var("O")
B = var("B")
N = "none"
SURFACE_DIVISOR = port("DivisorEquation", branch=N, obj="Fermat-S")
PARENT_CONE_CONTRACT = port("LocalConeCorrespondence", branch=N, obj="Fermat-D1",
                            realization="algebraic-local")

RULES = (
    Rule("ConeFromDivisor", (SURFACE_DIVISOR, PARENT_CONE_CONTRACT),
         port("LocalConeDifference", obj=O), "cone", "theory244-cone-correspondence.md",
         "inherited-local-algebraic-proof", ("contact-four",), residual="local-not-global"),
    Rule("JoinPlus", (SURFACE_DIVISOR, port("SplitEquation", obj=O),
                      port("RootPoint", obj=O, root="plus")),
         port("JoinCycle", obj=O, root="plus"), "multi-input-map",
         "theory245-global-join.md", "receiver-local-Chow-argument",
         ("squarefree-binary", "ordered-cover")),
    Rule("JoinMinus", (SURFACE_DIVISOR, port("SplitEquation", obj=O),
                       port("RootPoint", obj=O, root="minus")),
         port("JoinCycle", obj=O, root="minus"), "multi-input-map",
         "theory245-global-join.md", "receiver-local-Chow-argument",
         ("squarefree-binary", "ordered-cover")),
    Rule("JoinChartPlus", (SURFACE_DIVISOR, port("RootPoint", obj=O, root="plus")),
         port("JoinChart", obj=O, realization="formal", root="plus"), "span",
         "theory245-global-join.md", "formal-chart-only", ("ordered-cover",),
         residual="requires-split-equation"),
    Rule("JoinChartMinus", (SURFACE_DIVISOR, port("RootPoint", obj=O, root="minus")),
         port("JoinChart", obj=O, realization="formal", root="minus"), "span",
         "theory245-global-join.md", "formal-chart-only", ("ordered-cover",),
         residual="requires-split-equation"),
    Rule("MaterializeJoinPlus", (port("JoinChart", obj=O, realization="formal", root="plus"),
                                 port("SplitEquation", obj=O)),
         port("JoinCycle", obj=O, root="plus"), "residual-corrected-map",
         "theory245-global-join.md", "receiver-local-Chow-argument",
         ("squarefree-binary",), residual="formal-chart-materialized", cost=2),
    Rule("MaterializeJoinMinus", (port("JoinChart", obj=O, realization="formal", root="minus"),
                                  port("SplitEquation", obj=O)),
         port("JoinCycle", obj=O, root="minus"), "residual-corrected-map",
         "theory245-global-join.md", "receiver-local-Chow-argument",
         ("squarefree-binary",), residual="formal-chart-materialized", cost=2),
    Rule("OrderedJoinDifference", (port("JoinCycle", obj=O, root="plus"),
                                   port("JoinCycle", obj=O, root="minus")),
         port("HorizontalJoinDifference", obj=O), "difference-cospan",
         "theory245-global-join.md", "receiver-local-horizontal-Chow-argument",
         ("distinct-roots", "ordered-cover")),
    Rule("SpecializeDifference", (port("HorizontalJoinDifference", obj=O),
                                  port("RegularSemistableModel", obj=O),
                                  port("DoubleLocusAgreement", obj=O)),
         port("PrelogConeDifference", obj=O), "three-input-specialization",
         "theory245-global-join.md", "receiver-local-specialization-argument",
         ("regular-SNC", "double-locus-zero"), residual="selected-family-only"),
    Rule("CompareLocalCone", (port("LocalConeDifference", obj=O),
                              port("PrelogConeDifference", obj=O)),
         port("ConeLimitComparison", obj=O), "span",
         "theory245-global-join.md", "receiver-local-weighted-initial-ideal-argument",
         ("contact-four",), residual="no-real-thimble-normalization"),
    Rule("WitnessSelectedLift", (port("ConeLimitComparison", obj=O),
                                 port("HorizontalJoinDifference", obj=O)),
         port("SelectedSplitLift", obj=O), "commuting-horn-filler",
         "theory245-global-join.md", "receiver-local-selected-split-family-argument",
         ("ordered-cover",), residual="not-arbitrary-octic"),
    Rule("RequestArbitraryLift", (port("SelectedSplitLift", obj="split-X"),
                                  port("ArbitraryDeformation", obj="general-X"),
                                  port("NativeCycleFiller", obj="general-X")),
         port("ArbitrarySmoothChow", obj="general-X"), "open-three-input-horn",
         "theory245-plan.md", "proposal-only", (),
         ("Hodge-persistence", "same-object-filtered-comparison",
          "arbitrary-X-alpha-coverage"), "native-global-cycle-unconstructed"),
    Rule("MellinFromTrace", (port("TraceSpectrum", branch=B, obj=O),
                             port("BranchChoice", branch=B, obj=O)),
         port("MellinPacket", branch=B, obj=O), "two-input-transform",
         "theory223-contour-divisor-guard.md", "source-scoped-analytic-proposal",
         ("Mellin-integrability",), residual="analytic-contour-conditions"),
    Rule("AttachFoxParameters", (port("MellinPacket", branch=B, obj=O),
                                 port("FoxParameters", branch=B, obj=O)),
         port("GammaPacket", branch=B, obj=O), "factorization",
         "theory223-contour-divisor-guard.md", "source-scoped-analytic-proposal",
         ("Fox-parameter-match",), residual="pole-separation-open"),
    Rule("ContourResidue", (port("GammaPacket", branch=B, obj=O),
                            port("PoleCertificate", branch=B, obj=O)),
         port("ContourResidue", branch=B, obj=O), "residue",
         "theory223-contour-divisor-guard.md", "source-scoped-analytic-proposal",
         ("contour-branch",), residual="native-contour-checker-required"),
)


@dataclass(frozen=True)
class Chart:
    name: str
    target: tuple
    seed_ids: tuple[str, ...]
    certified_guards: tuple[str, ...]
    description: str


SEEDS = {
    "line-divisor": Seed("line-divisor", SURFACE_DIVISOR,
                         "theory245-global-join.md", "explicit-Fermat-line"),
    "split-equation": Seed("split-equation", port("SplitEquation"),
                           "theory245-global-join.md", "selected-split-family"),
    "root-plus": Seed("root-plus", port("RootPoint", root="plus"),
                      "theory245-global-join.md", "ordered-root-fixture"),
    "root-minus": Seed("root-minus", port("RootPoint", root="minus"),
                       "theory245-global-join.md", "ordered-root-fixture"),
    "regular-model": Seed("regular-model", port("RegularSemistableModel"),
                          "theory245-global-join.md", "regular-model-hypothesis"),
    "double-agreement": Seed("double-agreement", port("DoubleLocusAgreement"),
                             "theory245-global-join.md", "selected-difference-vanishing"),
    "trace-spectrum": Seed("trace-spectrum", port("TraceSpectrum", branch="principal", obj="Fox-profile"),
                           "theory223-contour-divisor-guard.md", "orthogonal-test-fixture"),
    "branch-choice": Seed("branch-choice", port("BranchChoice", branch="principal", obj="Fox-profile"),
                          "theory223-contour-divisor-guard.md", "orthogonal-test-fixture"),
    "fox-parameters": Seed("fox-parameters", port("FoxParameters", branch="principal", obj="Fox-profile"),
                           "theory223-contour-divisor-guard.md", "orthogonal-test-fixture"),
    "pole-certificate-test": Seed("pole-certificate-test", port("PoleCertificate", branch="principal", obj="Fox-profile"),
                                  "theory223-contour-divisor-guard.md", "synthetic-incremental-fixture"),
}

HODGE_SEEDS = ("line-divisor", "atlas:t244-client-cone", "split-equation", "root-plus",
               "root-minus", "regular-model", "double-agreement")
HODGE_GUARDS = ("contact-four", "squarefree-binary", "ordered-cover", "distinct-roots",
                "regular-SNC", "double-locus-zero")
FOX_GUARDS = ("Mellin-integrability", "Fox-parameter-match", "contour-branch")
CHARTS = (
    Chart("selected-hodge-lift", port("SelectedSplitLift"), HODGE_SEEDS,
          HODGE_GUARDS, "selected smooth split octic over the ordered-root cover"),
    Chart("arbitrary-hodge-boundary", port("ArbitrarySmoothChow", obj="general-X"),
          HODGE_SEEDS, HODGE_GUARDS, "open arbitrary-octic receiver; native filler not supplied"),
    Chart("orthogonal-fox-contour", port("ContourResidue", branch="principal", obj="Fox-profile"),
          ("trace-spectrum", "branch-choice", "fox-parameters"), FOX_GUARDS,
          "orthogonal analytic branch/pole seam; fixtures do not prove contour theorem"),
)


def empty_state(substitution):
    return {"substitution": dict(substitution), "steps": [], "leaves": [], "holes": [],
            "debt": [], "residuals": [], "cost": 0}


class Constructor:
    def __init__(self, seeds, rules=RULES, certified_guards=()):
        self.seeds = tuple(seeds)
        self.rules = tuple(rules)
        self.guards = frozenset(certified_guards)
        self.rejections: list[dict[str, Any]] = []
        # These are exploratory side channels, never executable solve() rows.
        self.overflow_partials: list[dict[str, Any]] = []
        self.overflow_pruned_count = 0
        self.proposal_questions: list[dict[str, Any]] = []
        self.calls = 0

    def reject(self, path, name, reason, detail=None):
        if len(self.rejections) < 256:
            self.rejections.append({"path": path, "attempt": name,
                                    "reason": reason, "detail": detail})

    @staticmethod
    def step(rule, inputs, output):
        return {"rule": rule.name, "inputs": inputs, "output": output,
                "shape": rule.shape, "hard_guards": rule.hard_guards,
                "guard_debt": rule.guard_debt, "residual": rule.residual,
                "evidence": rule.evidence, "rule_authority": rule.authority,
                "execution_authority": "typed-plan-only"}

    @staticmethod
    def obligation_count(holes, substitution):
        """Count occurrence-addressed obligations, not interchangeable sorts.

        Sharing requires an explicit identical obligation/context/occurrence
        contract and unrestricted resources. Generated holes have no such
        contract, so even identical substituted ports remain separate.
        """
        obligations = set()
        for index, hole in enumerate(holes):
            sharing = hole.get("share")
            if (isinstance(sharing, dict) and sharing.get("resource") == "unrestricted"
                    and all(sharing.get(key) is not None for key in
                            ("obligation_id", "context", "occurrence"))):
                identity = ("explicit-share",
                            json.dumps(sharing["obligation_id"], sort_keys=True, default=str),
                            json.dumps(sharing["context"], sort_keys=True, default=str),
                            json.dumps(sharing["occurrence"], sort_keys=True, default=str))
            else:
                identity = ("distinct-appearance", index)
            obligations.add((identity, substitute(hole["expected"], substitution)))
        return len(obligations)

    def retain_overflow(self, path, rule, inputs, output, index, state):
        self.overflow_pruned_count += 1
        env = state["substitution"]
        holes = [{**hole, "expected": substitute(hole["expected"], env)}
                 for hole in state["holes"]]
        pending = [{"id": f"?{path}/{rule.name}[{i}]",
                    "expected": substitute(term, env),
                    "reason": "not-expanded-after-hole-cap"}
                   for i, term in enumerate(inputs) if i > index]
        confirmed_steps = [
            {**step, "inputs": [substitute(term, env) for term in step["inputs"]],
             "output": substitute(step["output"], env)}
            for step in state["steps"]]
        proposed_step = self.step(rule, [substitute(term, env) for term in inputs],
                                  substitute(output, env))
        row = {
            "path": path, "rule": rule.name, "status": "stopped-by-search-budget",
            "authority": "proposal-only-not-executable", "pruning_reason": "max-holes-exceeded",
            "hole_limit": MAX_HOLES,
            "independent_obligation_count": self.obligation_count(holes, env),
            "holes": holes, "unexpanded_inputs": pending,
            "confirmed_steps": confirmed_steps, "proposed_step": proposed_step,
            "skeleton_rules": [step["rule"] for step in state["steps"]] + [rule.name],
            "visible_seed_ids": sorted({seed.id for seed in state["leaves"]}),
            "guard_debt": sorted(set(state["debt"] + list(rule.guard_debt))),
            "residuals": sorted(set(state["residuals"] +
                                    ([] if rule.residual == "none" else [rule.residual]))),
            "substitution": {name: substitute(value, env) for name, value in sorted(env.items())},
            "stopped_before_expanding_remaining_inputs": bool(pending),
        }
        if row not in self.overflow_partials:
            self.overflow_partials.append(row)
            # Rootward diagnostics survive a flood of deeper search branches.
            self.overflow_partials.sort(key=lambda item: (
                item["path"].count("/"), item["path"], item["rule"],
                item["independent_obligation_count"],
                [hole["id"] for hole in item["holes"]]))
            del self.overflow_partials[MAX_OVERFLOW_DIAGNOSTICS:]

    def retain_proposal_question(self, expected, substitution, path,
                                 same_sort_seeds, same_sort_rules):
        normalized = substitute(expected, substitution)
        overflow = any(row["path"] == path for row in self.overflow_partials)
        failures = [row for row in self.rejections if row["path"] == path]
        blocked_by_type = bool(failures) and all(
            row["reason"] in {"hard-type-unification", "hard-output-unification"}
            for row in failures)
        state = ("stopped-by-search-budget" if overflow else
                 "no-compatible-visible-producer" if blocked_by_type else
                 "visible-producer-incomplete-or-guarded")
        question = {
            "path": path, "expected": normalized,
            "status": state, "authority": "proposal-only-not-executable",
            "question": ("Is there another native producer for this exact typed context?"
                         if normalized[2][4] == const("native") else
                         "Is there another producer for this exact typed context?"),
            "visible_same_sort_seeds": sorted(seed.id for seed in same_sort_seeds),
            "visible_same_sort_rules": sorted(rule.name for rule in same_sort_rules),
            "visible_rejections": [{"attempt": row["attempt"], "reason": row["reason"]}
                                   for row in failures],
            "does_not_discharge_hard_rejections": True,
        }
        if question not in self.proposal_questions:
            self.proposal_questions.append(question)
            self.proposal_questions.sort(key=lambda item: (
                item["path"].count("/"), item["path"], repr(item["expected"])))
            del self.proposal_questions[MAX_PROPOSAL_QUESTIONS:]

    def solve(self, expected, substitution=None, depth=MAX_DEPTH, path="target"):
        self.calls += 1
        if self.calls > 20000:
            raise RuntimeError("bounded constructor call limit exceeded")
        substitution = {} if substitution is None else substitution
        expected_sort = sort_of(expected)
        rows = []
        same_sort_seeds = [seed for seed in self.seeds if sort_of(seed.term) == expected_sort]
        same_sort_rules = [rule for rule in self.rules if sort_of(rule.output) == expected_sort]
        for seed in same_sort_seeds:
            trial = dict(substitution)
            try:
                unify_pair(expected, seed.term, trial, (path, seed.id))
            except UnificationFailure as error:
                self.reject(path, seed.id, "hard-type-unification", error.packet)
                continue
            row = empty_state(trial)
            row["leaves"] = [seed]
            rows.append(row)
        if depth:
            for rule in same_sort_rules:
                missing_guards = sorted(set(rule.hard_guards) - self.guards)
                if missing_guards:
                    self.reject(path, rule.name, "hard-guard-unmet", missing_guards)
                    continue
                prefix = path + "/" + rule.name + ":"
                output = fresh(rule.output, prefix)
                inputs = [fresh(term, prefix) for term in rule.inputs]
                trial = dict(substitution)
                try:
                    unify_pair(expected, output, trial, (path, rule.name, "output"))
                except UnificationFailure as error:
                    self.reject(path, rule.name, "hard-output-unification", error.packet)
                    continue
                partial = [empty_state(trial)]
                for index, input_term in enumerate(inputs):
                    following = []
                    for state in partial:
                        child_rows = self.solve(input_term, state["substitution"], depth - 1,
                                                f"{path}/{rule.name}[{index}]")
                        for child in child_rows:
                            holes = state["holes"] + child["holes"]
                            merged = {"substitution": child["substitution"],
                                "steps": state["steps"] + child["steps"],
                                "leaves": state["leaves"] + child["leaves"],
                                "holes": holes, "debt": state["debt"] + child["debt"],
                                "residuals": state["residuals"] + child["residuals"],
                                "cost": state["cost"] + child["cost"]}
                            if self.obligation_count(holes, child["substitution"]) > MAX_HOLES:
                                self.retain_overflow(path, rule, inputs, output, index, merged)
                                continue
                            following.append(merged)
                    partial = following[:MAX_ROUTES]
                    if not partial:
                        break
                for state in partial:
                    state["steps"].append(self.step(rule, inputs, output))
                    state["debt"].extend(rule.guard_debt)
                    if rule.residual != "none":
                        state["residuals"].append(rule.residual)
                    state["cost"] += rule.cost
                    rows.append(state)
        # Only an absent producer may become a strict latent input. A present
        # but incompatible producer stays hard-blocked. Its failure may still
        # invite a separate, proposal-only question about another producer.
        if not rows and not same_sort_seeds and not same_sort_rules:
            row = empty_state(substitution)
            row["holes"] = [{"id": f"?{path}", "expected": expected,
                             "reason": "no-visible-constructor-or-seed"}]
            row["cost"] = 1
            rows.append(row)
        elif not rows:
            self.retain_proposal_question(expected, substitution, path,
                                          same_sort_seeds, same_sort_rules)
        rows.sort(key=lambda row: (len(row["holes"]), len(set(row["debt"])),
                                   row["cost"], [x["rule"] for x in row["steps"]]))
        return rows[:MAX_ROUTES]


def _normalized(term, substitution):
    return substitute(term, substitution)


def sketch_packet(chart, candidate, index):
    env = candidate["substitution"]
    steps = candidate["steps"]
    unique_leaves = {leaf.id: leaf for leaf in candidate["leaves"]}
    holes = [{**hole, "expected": _normalized(hole["expected"], env)}
             for hole in candidate["holes"]]
    edges = [{**{key: value for key, value in step.items() if key not in {"inputs", "output"}},
              "id": f"step-{i+1}", "inputs": [_normalized(x, env) for x in step["inputs"]],
              "outputs": [_normalized(step["output"], env)]}
             for i, step in enumerate(steps)]
    subst = {name: _normalized(value, env) for name, value in sorted(env.items())}
    residuals = sorted(set(candidate["residuals"]))
    debts = sorted(set(candidate["debt"]))
    packet = ConstructionSketch(
        identifier=f"T245-CS-{chart.name}-{index:02d}",
        registry_version="Theory245-ConstructionSketch-v3",
        sources=sorted(unique_leaves), targets=[sort_of(chart.target)],
        explicit_objects=[{"id": seed.id, "interface": seed.term,
                           "evidence": seed.evidence, "authority": seed.authority,
                           "provenance": seed.provenance}
                          for seed in sorted(unique_leaves.values(), key=lambda x: x.id)],
        latent_objects=holes, diagram_shape=steps[-1]["shape"] if steps else "latent-object",
        incidence=[{"step": edge["id"], "inputs": edge["inputs"], "output": edge["outputs"][0]}
                   for edge in edges], operation_hyperedges=edges,
        occurrences=[edge["id"] for edge in edges], substitutions=subst,
        guards=sorted({guard for step in steps for guard in step["hard_guards"]}),
        missing_hypotheses=debts + sorted({sort_of(hole["expected"]) for hole in holes}),
        local_residuals=[{"step": edge["id"], "family": edge["residual"]}
                         for edge in edges if edge["residual"] != "none"],
        composite_residual={"families": residuals, "latent_count": len(holes),
                            "guard_debt": debts},
        native_realization_debt=sorted({sort_of(hole["expected"]) for hole in holes
                                        if hole["expected"][2][4] == const("native")}),
        authority_by_step=[{"step": edge["id"], "rule_authority": edge["rule_authority"],
                            "execution_authority": "typed-plan-only"} for edge in edges],
        evidence=sorted({seed.evidence for seed in unique_leaves.values()} |
                        {step["evidence"] for step in steps}),
        pareto_alternatives=[], hostile_controls=[],
        checker_requests=sorted(set(debts + ["manual-receiver-local-adjudication"])),
        novelty_seams=[],
        status=("syntactic-complete-checker-ready" if not holes and not debts
                else "partial-latent" if holes else "conditional-guard-debt"),
    ).packet()
    assert ConstructionSketch.from_packet(packet).packet() == packet
    return packet


def run_chart(chart, seeds, rules=RULES):
    selected = [seeds[seed_id] for seed_id in chart.seed_ids]
    executor = Constructor(selected, rules, chart.certified_guards)
    candidates = executor.solve(chart.target)
    packets = [sketch_packet(chart, row, index + 1) for index, row in enumerate(candidates)]
    for packet in packets:
        packet["pareto_alternatives"] = [row["identifier"] for row in packets
                                          if row["identifier"] != packet["identifier"]]
    # Keep even dominated alternatives: a longer materialization route is a
    # genuine masked-recovery witness, not a duplicate of a direct join.
    result = {
        "name": chart.name, "description": chart.description,
        "target": chart.target, "visible_seeds": list(chart.seed_ids),
        "certified_guard_names": list(chart.certified_guards),
        "search_bounds": {"max_depth": MAX_DEPTH, "max_holes": MAX_HOLES,
                          "max_routes": MAX_ROUTES, "calls": executor.calls},
        "candidate_count": len(packets), "complete_count": sum(
            row["status"] == "syntactic-complete-checker-ready" for row in packets),
        "partial_count": sum(row["status"] == "partial-latent" for row in packets),
        "packets": packets, "hard_rejections": executor.rejections,
        "overflow_partials": executor.overflow_partials,
        "overflow_pruned_count": executor.overflow_pruned_count,
        "proposal_questions": executor.proposal_questions,
        "rejection_histogram": dict(sorted(Counter(row["reason"] for row in executor.rejections).items())),
        "authority": "typed-constructor-output-only; no mathematical promotion",
    }
    result["digest"] = digest(result)
    return result


def dependency_sorts(target, rules=RULES):
    found = {sort_of(target)}
    changed = True
    while changed:
        before = len(found)
        for rule in rules:
            if sort_of(rule.output) in found:
                found.update(sort_of(term) for term in rule.inputs)
        changed = len(found) != before
    return sorted(found)


def incremental_event(charts, baseline, seeds):
    added = "pole-certificate-test"
    added_sort = sort_of(SEEDS[added].term)
    affected = [chart.name for chart in charts if added_sort in dependency_sorts(chart.target)]
    updated_specs = [replace(chart, seed_ids=chart.seed_ids + (added,))
                     if chart.name in affected else chart for chart in charts]
    incremental = {chart.name: (run_chart(chart, seeds) if chart.name in affected else baseline[chart.name])
                   for chart in updated_specs}
    cold = {chart.name: run_chart(chart, seeds) for chart in updated_specs}
    return {
        "event": "add synthetic PoleCertificate to orthogonal Fox chart",
        "added_seed": added, "added_sort": added_sort,
        "dependency_sorts": {chart.name: dependency_sorts(chart.target) for chart in charts},
        "affected_charts": affected,
        "recomputed_charts": affected,
        "unchanged_chart_digests": {name: baseline[name]["digest"] for name in baseline if name not in affected},
        "incremental_digests": {name: row["digest"] for name, row in incremental.items()},
        "cold_digests": {name: row["digest"] for name, row in cold.items()},
        "cold_full_parity": all(incremental[name]["digest"] == cold[name]["digest"] for name in cold),
        "unchanged_digest_parity": all(incremental[name]["digest"] == baseline[name]["digest"]
                                       for name in baseline if name not in affected),
        "affected_changed": all(incremental[name]["digest"] != baseline[name]["digest"]
                                for name in affected),
        "before_complete": {name: baseline[name]["complete_count"] for name in baseline},
        "after_complete": {name: incremental[name]["complete_count"] for name in incremental},
        "fixture_warning": "The added pole certificate tests incremental execution; it is not a native Fox proof.",
    }


def masked_recovery(seeds):
    chart = CHARTS[0]
    masked_rules = tuple(rule for rule in RULES if rule.name != "JoinPlus")
    row = run_chart(chart, seeds, rules=masked_rules)
    recovered = [packet for packet in row["packets"]
                 if packet["status"] == "syntactic-complete-checker-ready" and
                 {edge["rule"] for edge in packet["operation_hyperedges"]} >=
                 {"JoinChartPlus", "MaterializeJoinPlus"}]
    return {"masked_rule": "JoinPlus", "chart": chart.name,
            "recovered": bool(recovered), "route_ids": [x["identifier"] for x in recovered],
            "route_rules": [[edge["rule"] for edge in x["operation_hyperedges"]] for x in recovered],
            "authority": "typed route recovery, not independent proof"}


def hostile_controls(seed_map):
    chart = CHARTS[0]
    mutations = (
        ("wrong-coefficient", "line-divisor", port("DivisorEquation", coefficient="F2", branch=N, obj="Fermat-S"), ()),
        ("wrong-branch", "split-equation", port("SplitEquation", branch="coarse-t"), ()),
        ("wrong-object", "split-equation", port("SplitEquation", obj="other-X"), ()),
        ("formal-for-native", "split-equation", port("SplitEquation", realization="formal"), ()),
        ("same-root", "root-minus", port("RootPoint", root="plus"), ()),
        ("uncertified-double-locus", "double-agreement",
         port("DoubleLocusAgreement"), ("double-locus-zero",)),
    )
    rows = []
    for name, seed_id, bad_term, missing_guards in mutations:
        seeds = dict(seed_map)
        seeds[seed_id] = replace(seeds[seed_id], term=bad_term,
                                 authority="deliberately-hostile-fixture")
        chosen = replace(chart, certified_guards=tuple(
            x for x in chart.certified_guards if x not in missing_guards))
        output = run_chart(chosen, seeds=seeds)
        rows.append({"name": name, "mutated_seed": seed_id, "term": bad_term,
                     "complete_count": output["complete_count"],
                     "candidate_count": output["candidate_count"],
                     "hard_rejection_count": len(output["hard_rejections"]),
                     "rejection_histogram": output["rejection_histogram"],
                     "sample_rejections": output["hard_rejections"][:6],
                     "rejected": output["complete_count"] == 0 and bool(output["hard_rejections"])})
    return rows


def overlay_rows():
    base = {"carrier": "typed-construction-chart", "coefficient": "Q", "degree": "codim-two",
            "branch": "ordered-s", "orientation": "retained", "locality": "selected-family",
            "authority": "proposal", "quantifier": "selected", "scale": "global",
            "receiver": "selected-split-octic", "stratum": "smooth", "level": "Chow",
            "variance": "covariant", "metric": "intersection"}
    def node(rid, name, features, **axes):
        return {"id": rid, "collection": "nodes", "name": name,
                "lineage": "theory245-sketch-overlay", "features": features,
                "fiber": {**base, **axes}, "status": "proposal-only"}
    rows = [
        node("t245-sketch-join", "ordered-root smooth split octic join difference",
             ["horizontal", "Chow", "join", "surface", "divisor", "selected", "root"]),
        node("t245-sketch-cone", "selected cone limit comparison",
             ["prelog", "double locus", "exceptional", "cone", "specialization"],
             receiver="semistable-exceptional", stratum="central"),
        node("t245-sketch-global-gap", "arbitrary octic native cycle filler missing",
             ["Hodge", "arbitrary", "cycle", "missing", "native"],
             receiver="arbitrary-octic", authority="open-problem"),
        node("t245-sketch-fox", "principal-branch Fox contour candidate",
             ["Fox", "Mellin", "branch", "contour", "pole"],
             receiver="Fox-contour", branch="principal", stratum="analytic"),
    ]
    rows += [
        {"id": "t245-sketch-lift-horn", "collection": "higher_cells",
         "name": "selected Hodge lift retrieval horn", "lineage": "theory245-sketch-overlay",
         "features": ["Hodge", "lift", "join", "cone", "prelog"],
         "fiber": {**base, "authority": "proposal"},
         "incidence": ["t244-client-cone", "t245-sketch-join", "t245-sketch-cone"],
         "status": "retrieval-horn-only"},
        {"id": "t245-sketch-arbitrary-horn", "collection": "higher_cells",
         "name": "arbitrary Hodge cycle missing face", "lineage": "theory245-sketch-overlay",
         "features": ["Hodge", "arbitrary", "missing", "filler"],
         "fiber": {**base, "authority": "proposal", "receiver": "arbitrary-octic"},
         "incidence": ["t245-sketch-global-gap", "t245-unconstructed-arbitrary-cycle"],
         "status": "open-retrieval-horn"},
        {"id": "t245-sketch-fox-horn", "collection": "higher_cells",
         "name": "orthogonal Fox pole/branch missing face", "lineage": "theory245-sketch-overlay",
         "features": ["Fox", "contour", "branch", "pole", "missing"],
         "fiber": {**base, "authority": "proposal", "receiver": "Fox-contour",
                   "branch": "principal", "stratum": "analytic"},
         "incidence": ["t245-sketch-fox", "t245-unconstructed-native-contour"],
         "status": "open-retrieval-horn"},
    ]
    return rows


def bind_parent_cone(shortlisted_ids, pointer, payload, source_text):
    """Narrow reviewed adapter from one content-addressed atlas hit to a port.

    The atlas coordinate says only ``coefficient=retained``.  Q comes from the
    separately pinned Theory244 source contract, never from that wildcard.
    """
    fibre = payload.get("fiber", {})
    checks = {
        "shortlisted_by_common_v3": PARENT_CONE_ID in shortlisted_ids,
        "record_id": payload.get("id") == PARENT_CONE_ID == pointer.record_id,
        "payload_digest": digest(payload) == pointer.payload_digest == PARENT_CONE_PAYLOAD_SHA256,
        "segment_digest": pointer.source_digest == PARENT_CONE_SEGMENT_SHA256,
        "atlas_manifest": pointer.root_digest == file_digest(PARENT_ATLAS),
        "receiver_cone": fibre.get("receiver") == "cone",
        "coefficient_marker_retained": fibre.get("coefficient") == "retained",
        "pinned_Q_source": (payload.get("carrier") == PARENT_CONE_SOURCE and
                            file_digest(PARENT_CONE_SOURCE) == PARENT_CONE_SOURCE_SHA256 and
                            r"H^2(S,\mathbf Q)(-1)" in source_text),
        "authority_local_proof": fibre.get("authority") == "source-aided-local-proof" and
                                 payload.get("status") == "source-aided-local-proof",
        "parent_registry": fibre.get("registry_version") == "Theory244-v1",
    }
    accepted = all(checks.values())
    receipt = {
        "id": PARENT_CONE_ID, "accepted": accepted,
        "checks": checks, "rejected_reasons": [key for key, okay in checks.items() if not okay],
        "parent_payload_digest": pointer.payload_digest,
        "parent_segment_digest": pointer.source_digest,
        "parent_source": PARENT_CONE_SOURCE,
        "parent_source_sha256": PARENT_CONE_SOURCE_SHA256,
        "coefficient_resolution": "Q only under this manually reviewed, exact-digest Theory244 source contract",
        "receiver_scope": "Fermat exceptional D1 local cone; not smooth global octic Chow",
        "authority_scope": "inherited source-aided local proof; binding itself is typed execution only",
    }
    seed = None
    if accepted:
        seed = Seed("atlas:t244-client-cone", PARENT_CONE_CONTRACT,
                    PARENT_CONE_SOURCE, "bound-parent-local-cone-proof",
                    {"atlas_record": PARENT_CONE_ID,
                     "parent_atlas_root": pointer.root_digest,
                     "payload_sha256": pointer.payload_digest,
                     "source_sha256": PARENT_CONE_SOURCE_SHA256,
                     "binding_checks": checks})
    return receipt, seed


def atlas_retrieval():
    overlay = overlay_rows()
    queries = [
        {"name": "selected-Hodge-lift", "channels": [["t244-client-cone"],
            ["t245-sketch-join"], ["t245-sketch-cone"]],
         "required_tokens": ["Hodge", "join", "cone"],
         "optional_tokens": ["prelog", "Chow", "specialization"],
         "hops": 1, "beam_width": 12, "top_per_channel": 2,
         "max_inputs": 3, "horn_first": True, "mask_labels": True,
         "expected_targets": ["t245-sketch-lift-horn"],
         "external_checker": "Theory245 typed constructor and manual geometric adjudication"},
        {"name": "orthogonal-Fox-seam", "channels": [["t245-sketch-fox"]],
         "required_tokens": ["Fox", "branch", "pole"],
         "optional_tokens": ["Mellin", "contour"],
         "hops": 1, "beam_width": 12, "top_per_channel": 2,
         "max_inputs": 2, "horn_first": True, "mask_labels": True,
         "expected_targets": ["t245-sketch-fox-horn"],
         "external_checker": "Theory245 branch and contour guards; no native contour proof"},
    ]
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT_ATLAS, overlay)
    try:
        raw = driver.run_manifest([AtlasSearchQueryV3.from_dict(row) for row in queries])
        hodge = raw["queries"][0]
        shortlisted = {identifier for group in (hodge["strict"], hodge["adapter_relaxed"],
                                               hodge["multi_input"])
                       for candidate in group for identifier in candidate["ids"]}
        pointer = driver.atlas.handle(PARENT_CONE_ID)
        payload = driver.atlas.load(pointer)  # one content-addressed semantic payload read
        source_text = (ROOT / PARENT_CONE_SOURCE).read_text()
        binding, bound_seed = bind_parent_cone(shortlisted, pointer, payload, source_text)
        missing_hit, _ = bind_parent_cone(set(), pointer, payload, source_text)
        wrong_payload = {**payload, "fiber": {**payload["fiber"], "receiver": "jet"}}
        wrong_receiver, _ = bind_parent_cone(shortlisted, pointer, wrong_payload, source_text)
    finally:
        driver.close()
    receipts = []
    for row in raw["queries"]:
        receipts.append({"name": row["query"]["name"], "digest": row["digest"],
            "stages": row["stages"], "masked_holdout": row["holdout"],
            "strict_ids": [item["ids"] for item in row["strict"]],
            "multi_input_ids": [item["ids"] for item in row["multi_input"]],
            "horns": row["horns"], "residual_followups": row["residual_followups"],
            "rejected": [{"ids": item["ids"], "forbidden": item["forbidden"]}
                         for item in row["rejected"]],
            "retrieval_only": True, "construction_completion": False})
    receipt = {"driver": raw["driver"], "manifest": raw["manifest"],
            "parent_atlas_digest": raw["atlas_root"], "overlay_digest": digest(overlay),
            "overlay_count": len(overlay), "queries": receipts,
            "full_driver_digest": raw["digest"], "retrieval_payloads_copied": raw["payloads_copied"],
            "binding_semantic_payload_reads": 1, "binding_source_document_reads": 1,
            "binding": binding,
            "binding_dependencies": [PARENT_CONE_ID, pointer.payload_digest,
                                     pointer.source_digest, PARENT_CONE_SOURCE_SHA256,
                                     hodge["digest"]],
            "binding_hostiles": {
                "missing_shortlisted_hit": {"accepted": missing_hit["accepted"],
                                            "reasons": missing_hit["rejected_reasons"]},
                "synthetic_wrong_receiver": {"accepted": wrong_receiver["accepted"],
                                             "reasons": wrong_receiver["rejected_reasons"],
                                             "fixture": "in-memory type corruption; no extra payload read"},
            },
            "authority_boundary": "horn complete means incidence IDs found, never a mathematical filler"}
    return receipt, bound_seed


def build(write=False):
    atlas, bound_seed = atlas_retrieval()
    if bound_seed is None:
        raise ValueError("pinned parent cone atlas binding rejected")
    bound_seeds = {**SEEDS, bound_seed.id: bound_seed}
    baseline = {chart.name: run_chart(chart, bound_seeds) for chart in CHARTS}
    no_hit_chart = replace(CHARTS[0], seed_ids=tuple(
        seed_id for seed_id in CHARTS[0].seed_ids if seed_id != bound_seed.id))
    no_hit_result = run_chart(no_hit_chart, SEEDS)
    binding_ablation = {
        "event": "remove the shortlisted parent-cone binding before construction",
        "candidate_count": no_hit_result["candidate_count"],
        "complete_count": no_hit_result["complete_count"],
        "missing_cone_contract": any(
            "LocalConeCorrespondence" in packet["missing_hypotheses"]
            for packet in no_hit_result["packets"]),
        "status": "bounded partial request, not a local cone proof",
    }
    incremental = incremental_event(CHARTS, baseline, bound_seeds)
    masked = masked_recovery(bound_seeds)
    hostiles = hostile_controls(bound_seeds)
    legacy = load("theory222-construction-sketch.json")
    legacy_roundtrip = all(ConstructionSketch.from_packet(row).packet() == row
                           for row in legacy["sketches"])
    result = seal({
        "schema": "Theory245-ConstructionSketch-v3-pilot-v1",
        "parent": {"atlas_manifest": PARENT_ATLAS,
                   "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
                   "grammar_manifest": PARENT_GRAMMAR,
                   "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
                   "v1_sketch_registry_digest": legacy["digest"]},
        "constructor": {"rule_count": len(RULES), "rule_names": [rule.name for rule in RULES],
                        "port_axes": ["sort", "coefficient", "branch", "object", "realization", "root"],
                        "shared_unifier": "Theory223 dependent unifier with occurs check",
                        "hard_guard_policy": "typed mismatch or absent hard certificate rejects; no coercion",
                        "bounds": {"depth": MAX_DEPTH, "latent_holes": MAX_HOLES,
                                   "retained_routes": MAX_ROUTES}},
        "charts": baseline, "incremental_added_seed": incremental,
        "masked_constructor_recovery": masked, "hostile_controls": hostiles,
        "common_atlas_v3": atlas,
        "binding_ablation": binding_ablation,
        "driven_seed": {"id": bound_seed.id, "term": bound_seed.term,
                        "provenance": bound_seed.provenance,
                        "consuming_charts": [chart.name for chart in CHARTS
                                             if bound_seed.id in chart.seed_ids]},
        "packet_compatibility": {"legacy_count": len(legacy["sketches"]),
                                 "legacy_v1_roundtrip_lossless": legacy_roundtrip,
                                 "new_v3_packets_use_v1_field_set": all(
            set(packet) == set(legacy["sketches"][0])
            for chart in baseline.values() for packet in chart["packets"])},
        "authority": "search and typed execution are proposal/checker-routing only; manual receiver-local mathematics decides",
        "negative_scope": "No route is bounded by Theory244 atlas, this overlay and rule table, visible seeds, depth eight and route/latent budgets",
        "automatic_promotions": 0,
    })
    selected = baseline["selected-hodge-lift"]
    arbitrary = baseline["arbitrary-hodge-boundary"]
    fox = baseline["orthogonal-fox-contour"]
    checks = {
        "selected_split_plan_complete": selected["complete_count"] > 0,
        "multi_input_multi_hop_executed": any(
            len(packet["operation_hyperedges"]) >= 5 and
            any(len(edge["inputs"]) >= 3 for edge in packet["operation_hyperedges"])
            for packet in selected["packets"]),
        "shared_substitution_visible": any(packet["substitutions"] for packet in selected["packets"]),
        "arbitrary_global_remains_partial": arbitrary["complete_count"] == 0 and
            any({"ArbitraryDeformation", "NativeCycleFiller"} <=
                {sort_of(x["expected"]) for x in packet["latent_objects"]}
                for packet in arbitrary["packets"]),
        "orthogonal_seam_has_hole": fox["complete_count"] == 0 and fox["partial_count"] > 0,
        "masked_direct_rule_recovered_compositionally": masked["recovered"],
        "six_hostiles_hard_rejected": len(hostiles) == 6 and all(row["rejected"] for row in hostiles),
        "same_root_rejected_by_type": any(row["name"] == "same-root" and
            row["rejection_histogram"].get("hard-type-unification", 0) > 0
            for row in hostiles),
        "uncertified_hard_guard_rejected": any(row["name"] == "uncertified-double-locus" and
            row["rejection_histogram"].get("hard-guard-unmet", 0) > 0
            for row in hostiles),
        "affected_chart_selective": incremental["affected_charts"] == ["orthogonal-fox-contour"],
        "cold_full_recompute_parity": incremental["cold_full_parity"],
        "unchanged_chart_digest_preserved": incremental["unchanged_digest_parity"],
        "added_seed_changes_affected_chart": incremental["affected_changed"] and
            incremental["after_complete"]["orthogonal-fox-contour"] > 0,
        "v1_lossless_compatibility": legacy_roundtrip and
            result["packet_compatibility"]["new_v3_packets_use_v1_field_set"],
        "common_atlas_v3_invoked": atlas["driver"] == "common-atlas-search/v3" and
            atlas["manifest"] == PARENT_ATLAS and len(atlas["queries"]) == 2,
        "parent_cone_hit_bound_into_constructor": atlas["binding"]["accepted"] and
            atlas["binding_semantic_payload_reads"] == 1 and
            any(bound_seed.id in packet["sources"] for packet in selected["packets"]),
        "bound_hit_is_construction_dependency": binding_ablation["complete_count"] == 0 and
            binding_ablation["missing_cone_contract"],
        "binding_missing_hit_rejected": not atlas["binding_hostiles"]["missing_shortlisted_hit"]["accepted"] and
            "shortlisted_by_common_v3" in atlas["binding_hostiles"]["missing_shortlisted_hit"]["reasons"],
        "binding_wrong_receiver_rejected": not atlas["binding_hostiles"]["synthetic_wrong_receiver"]["accepted"] and
            "receiver_cone" in atlas["binding_hostiles"]["synthetic_wrong_receiver"]["reasons"],
        "retrieval_not_construction": all(row["retrieval_only"] and
            not row["construction_completion"] for row in atlas["queries"]),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory245-ConstructionSketch-v3-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory245-sketch-v3.json", result)
        write_json(ROOT / "theory245-sketch-v3-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "failed_checks": [name for name, okay in panel["checks"].items() if not okay],
                      "charts": {name: {"candidates": row["candidate_count"],
                                        "complete": row["complete_count"],
                                        "partial": row["partial_count"]}
                                 for name, row in result["charts"].items()},
                      "masked_recovered": result["masked_constructor_recovery"]["recovered"],
                      "hostiles_rejected": sum(row["rejected"] for row in result["hostile_controls"]),
                      "atlas_queries": len(result["common_atlas_v3"]["queries"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
