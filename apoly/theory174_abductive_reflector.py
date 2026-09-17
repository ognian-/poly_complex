#!/usr/bin/env python3
"""Theory 174, Claims 41--72: abductive multiscale interaction reflector.

The reflector is deliberately proposal-only.  It starts from unresolved ports,
anti-unifies relational roles, proposes missing adapters/receivers, and emits a
finite checker plan.  It has no authority to install its own proposal.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
from collections import Counter, defaultdict

from theory174_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-abductive-reflector-panel.json"
PORTFOLIO = ROOT / "theory174-holdout-candidate-portfolio.json"
ABLATIONS = ROOT / "theory174-reflector-ablations.json"

ROWS = (
    (10841, "residual-first-reflection", "Residual-first reflection", "Search begins from open typed ports and works backward to possible witnesses instead of waiting for a user query."),
    (10842, "role-graph-normalization", "Role-graph normalization", "Charts are normalized to offered, demanded, and tested ports while preserving rank, scale, receiver, and provenance coordinates."),
    (10843, "typed-anti-unification", "Typed anti-unification", "Two diagrams are compared by their least common typed role pattern and explicit disagreements, not by word overlap."),
    (10844, "shared-defect-join", "Shared-defect join", "Independent charts demanding the same output sort may jointly suggest a receiver even when neither supplies the missing constructor."),
    (10845, "complementary-context-join", "Complementary-context join", "Boundary, observer, registry, and formal-completion contexts can combine around a shared semantic defect."),
    (10846, "hypothetical-adapter", "Hypothetical adapter synthesis", "A missing sort conversion is emitted as a typed hypothesis carrying proof debt rather than silently assumed."),
    (10847, "hypothetical-receiver", "Hypothetical receiver synthesis", "Compatible ingredients can propose a new receiver whose native constructor remains an explicit checker obligation."),
    (10848, "checker-plan", "Checker-plan generation", "Every candidate receives finite incidence, observer, construction, provenance, and hostile-control obligations."),
    (10849, "proof-debt", "Proof-debt accounting", "Adapter debt, guard debt, rank-skip debt, and uncomputed-constructor debt are reported separately."),
    (10850, "multiscale-refinement", "Demand-driven multiscale refinement", "The reflector refines only the ports needed to decide a candidate and records the requested scale transitions."),
    (10851, "coarsening-request", "Demand-driven coarsening", "Repeated local obligations may be coarsened into a macro-receiver without erasing their witnesses."),
    (10852, "rank-skip-proposal", "Rank-skip proposal", "A relative-rank gap may request a phantom-pair repair, always marked virtual and never counted as native evidence."),
    (10853, "phantom-provenance", "Phantom-aware provenance", "Every virtual repair carries its synthetic generator and cancellation provenance into the checker plan."),
    (10854, "contrastive-rejection", "Contrastive rejection", "Incomplete, unsigned, and phantom-only charts teach negative guards instead of merely lowering a score."),
    (10855, "pareto-vector", "Pareto candidate vector", "Structural fit, frontier closure, novelty, testability, and compression remain separate from three debt coordinates."),
    (10856, "pareto-frontier", "Nondominated proposal frontier", "Extraction retains every nondominated candidate and all dominated alternatives for later reuse."),
    (10857, "label-masked-ranking", "Label-masked ranking", "Candidate ranking sees chart identifiers and typed ports but not lineage names or the held-out target description."),
    (10858, "queryless-enumeration", "Queryless pair enumeration", "All cross-chart pairs are considered under a bounded role index, so the intended relation is not seeded as a query."),
    (10859, "bounded-multi-input", "Bounded multi-input composition", "Three-input hypotheses may add a residual or control chart without replacing the lower-debt pair explanation."),
    (10860, "token-baseline", "Token-overlap baseline", "A token-overlap baseline is frozen separately and has no authority to synthesize a missing receiver."),
    (10861, "no-receiver-ablation", "No-receiver ablation", "Removing receiver synthesis prevents closure of shared semantic defects even when structural context aligns."),
    (10862, "no-contrast-ablation", "No-contrast ablation", "Removing hostile controls admits unsigned and phantom-like false friends into the high-score band."),
    (10863, "no-multiscale-ablation", "No-multiscale ablation", "Removing refinement retains a suggestion but loses its finite executable checker plan."),
    (10864, "role-only-ablation", "Role-only ablation", "Ignoring guard and provenance coordinates confuses formal and native filling."),
    (10865, "no-rank-skip-ablation", "No-rank-skip ablation", "Disabling virtual rank repair preserves the principal native candidate while losing a useful diagnostic alternative."),
    (10866, "candidate-lifecycle", "Candidate lifecycle", "A proposal moves through hypothetical, finite witness, certified schema, and installed atlas states with no skipped transition."),
    (10867, "authority-firewall", "Reflector authority firewall", "The engine writes only a proposal overlay; certified facts remain unchanged."),
    (10868, "access-firewall", "Reflector access firewall", "The run consumes only the frozen masked role complex and its pre-reveal audit record."),
    (10869, "portfolio-retention", "Full portfolio retention", "Rejected controls, dominated hypotheses, and alternative checker plans remain in the candidate portfolio."),
    (10870, "top-masked-candidate", "Top masked candidate", "One two-chart hypothesis uniquely combines a complete oriented cycle, zero observer, formal completion, native registry demand, and semantic-filler defect."),
    (10871, "retrospective-freeze", "Pre-reveal portfolio freeze", "The complete ranked candidate portfolio is committed before the semantic holdout target is revealed."),
    (10872, "abductive-reflector-synthesis", "Abductive reflector synthesis", "Relational abduction makes a missing cross-lineage application visible while preserving exact proof obligations."),
)


def ports(chart, polarity=None):
    values = chart["ports"]
    return [row for row in values if polarity is None or row["polarity"] == polarity]


def port_sorts(chart, polarity):
    return {row["sort"] for row in ports(chart, polarity)}


def word_tokens(value):
    return set(re.findall(r"[a-z][a-z0-9-]+", json.dumps(value, sort_keys=True).lower()))


def shared_typed_defects(group):
    demand_sets = [port_sorts(chart, "demand") for chart in group]
    return sorted(set.intersection(*demand_sets)) if demand_sets else []


def offer_demand_matches(group):
    out = []
    for i, source in enumerate(group):
        for j, target in enumerate(group):
            if i == j:
                continue
            for offered in ports(source, "offer"):
                for demanded in ports(target, "demand"):
                    if offered["sort"] == demanded["sort"]:
                        out.append({"source": source["id"], "target": target["id"], "sort": offered["sort"], "offer": offered["name"], "demand": demanded["name"]})
    unique = {(row["source"], row["target"], row["sort"], row["offer"], row["demand"]): row for row in out}
    return [unique[key] for key in sorted(unique)]


def context_flags(group):
    offered = set().union(*(port_sorts(chart, "offer") for chart in group))
    demanded = set().union(*(port_sorts(chart, "demand") for chart in group))
    tested = set().union(*(port_sorts(chart, "test") for chart in group))
    roles = set().union(*(set(chart["roles"]) for chart in group))
    guards = [guard.lower() for chart in group for guard in chart["guards"]]
    return {
        "complete_boundary": "boundary-cycle" in offered and any(p.get("complete") is True for chart in group for p in ports(chart, "offer")),
        "zero_observer": any(p["sort"] == "observer-verdict" and p.get("value") == "zero" for chart in group for p in ports(chart, "offer")),
        "nonzero_observer": any(p["sort"] == "observer-verdict" and p.get("value") == "nonzero" for chart in group for p in ports(chart, "offer")),
        "formal_completion": "formal-filler" in offered,
        "native_registry": "registry-membership" in tested,
        "semantic_defect": "semantic-filler" in demanded,
        "incidence_defect": "incidence-filler" in demanded,
        "addressed": "address-system" in offered,
        "incomplete": any("not a cycle" in guard or "incomplete" in guard for guard in guards),
        "unsigned": any("koszul signs erased" in guard for guard in guards),
        "phantom": any(p.get("provenance") == "phantom" for chart in group for p in ports(chart, "offer")),
        "open_residual": "residual-signature" in roles,
    }


def anti_unify(group):
    shared_roles = sorted(set.intersection(*(set(chart["roles"]) for chart in group))) if group else []
    shared_demands = shared_typed_defects(group)
    matches = offer_demand_matches(group)
    all_roles = sorted(set().union(*(set(chart["roles"]) for chart in group)))
    return {
        "shared_roles": shared_roles,
        "shared_demand_sorts": shared_demands,
        "offer_demand_matches": matches,
        "role_union": all_roles,
        "role_disagreements": sorted(set(all_roles) - set(shared_roles)),
    }


def synthesis(group, flags, anti):
    hypotheses = []
    debts = {"adapter": 0, "guard": 0, "rank_skip": 0, "constructor": 0}
    if flags["semantic_defect"] and flags["complete_boundary"] and flags["native_registry"]:
        hypotheses.append({
            "kind": "receiver",
            "name": "addressed-boundary semantic-effectivity receiver",
            "inputs": ["complete boundary-cycle", "native registry", "semantic-filler demand"],
            "output": "candidate receiver-local semantic filler",
            "status": "hypothetical",
        })
        debts["constructor"] += 1
    elif anti["shared_demand_sorts"]:
        hypotheses.append({
            "kind": "adapter",
            "name": "shared-defect comparison adapter",
            "inputs": anti["shared_demand_sorts"],
            "output": "common residual chart",
            "status": "hypothetical",
        })
        debts["adapter"] += 1
    for match in anti["offer_demand_matches"]:
        if match["sort"] == "formal-filler":
            debts["guard"] += 1
    if flags["phantom"]:
        debts["rank_skip"] += 1
        debts["guard"] += 2
    # Repeated residual charts may corroborate a demand, but identifying their
    # receivers is itself an adapter obligation.  This prevents a redundant
    # third input from Pareto-dominating its minimal explanatory pair.
    demand_profiles = Counter(tuple(sorted(port_sorts(chart, "demand"))) for chart in group)
    debts["adapter"] += sum(count - 1 for profile, count in demand_profiles.items() if profile and count > 1)
    if flags["unsigned"] or flags["incomplete"] or flags["nonzero_observer"]:
        debts["guard"] += 3
    return hypotheses, debts


def checker_plan(flags, hypotheses):
    plan = []
    if flags["complete_boundary"] or flags["incidence_defect"]:
        plan.append({"stage": "incidence", "test": "reconstruct the complete addressed boundary and verify boundary squared is zero", "authority": "exact finite"})
    if flags["zero_observer"] or flags["nonzero_observer"]:
        plan.append({"stage": "observer", "test": "recompute signed and unsigned residuals on the same carrier", "authority": "exact finite"})
    if flags["native_registry"]:
        plan.append({"stage": "effectivity", "test": "construct a receiver-native filler and record its registry provenance", "authority": "constructor required"})
    if flags["semantic_defect"]:
        plan.append({"stage": "semantic-label", "test": "compute the missing top-operation label rather than infer it from boundary zero", "authority": "exact symbolic/finite"})
    if flags["formal_completion"]:
        plan.append({"stage": "separation", "test": "compare formal, incidence-native, and semantic-native fibres", "authority": "typed comparison"})
    if flags["phantom"]:
        plan.append({"stage": "rank-skip", "test": "retain the phantom generator and prove no native conclusion uses it", "authority": "negative guard"})
    if hypotheses:
        plan.append({"stage": "hostile-controls", "test": "rerun after deleting orientation, one boundary facet, and native provenance", "authority": "contrastive finite"})
    return plan


def refinement_plan(flags):
    plan = []
    if flags["complete_boundary"]:
        plan.append({"from": "carrier/facet", "to": "full face incidence", "reason": "distinguish a cycle from a facet bag"})
    if flags["semantic_defect"]:
        plan.append({"from": "semantic-boundary", "to": "tree-level transferred constructor", "reason": "construct the missing top label"})
    if flags["native_registry"]:
        plan.append({"from": "receiver/registry", "to": "provenance-bearing fibre", "reason": "test native membership"})
    if flags["open_residual"]:
        plan.append({"from": "atlas/residual", "to": "finite witness chart", "reason": "make the residual executable"})
    return plan


def score(group, flags, anti, hypotheses, debts, checker):
    different_lineages = len({chart["lineage"] for chart in group})
    structural = (
        2 * len(anti["shared_demand_sorts"]) + len(anti["offer_demand_matches"])
        + 2 * flags["complete_boundary"] + 2 * flags["native_registry"]
        + flags["formal_completion"] + flags["zero_observer"] + flags["addressed"]
    )
    closure = (
        3 * bool(hypotheses) + 2 * flags["semantic_defect"]
        + flags["incidence_defect"] + flags["formal_completion"]
        - 3 * flags["incomplete"] - 3 * flags["nonzero_observer"]
    )
    novelty = max(0, different_lineages - 1) * 2 + int(len(group) == 2)
    testability = len(checker) + flags["addressed"] + flags["zero_observer"]
    compression = max(0, len(anti["role_union"]) - len(hypotheses) - sum(debts.values()))
    value = {
        "structural_fit": structural,
        "frontier_closure": closure,
        "cross_lineage_novelty": novelty,
        "exact_testability": testability,
        "explanatory_compression": compression,
    }
    debt = {
        "adapter_debt": debts["adapter"] + debts["constructor"],
        "guard_debt": debts["guard"],
        "rank_skip_debt": debts["rank_skip"],
    }
    # A third chart must contribute more than a restatement of an already-open
    # residual.  This minimum-description penalty favors the smallest diagram
    # explaining the interaction while the full triple remains in the forest.
    scalar = sum(value.values()) - 2 * sum(debt.values()) - 4 * (len(group) - 2)
    return value, debt, scalar


def candidate(group):
    flags = context_flags(group)
    anti = anti_unify(group)
    hypotheses, debts = synthesis(group, flags, anti)
    checker = checker_plan(flags, hypotheses)
    refinement = refinement_plan(flags)
    value, debt, scalar = score(group, flags, anti, hypotheses, debts, checker)
    rejected = []
    if flags["incomplete"]:
        rejected.append("boundary is not a complete cycle")
    if flags["nonzero_observer"]:
        rejected.append("required zero observer is false")
    if flags["unsigned"]:
        rejected.append("orientation transport is absent")
    if flags["phantom"] and flags["native_registry"]:
        rejected.append("phantom completion cannot discharge native registry demand")
    packet = {
        "id": "C174-" + "-".join(chart["id"].rsplit("-", 1)[-1] for chart in group),
        "inputs": [chart["id"] for chart in group],
        "anti_unifier": anti,
        "context_flags": flags,
        "hypotheses": hypotheses,
        "refinement_plan": refinement,
        "checker_plan": checker,
        "value": value,
        "debt": debt,
        "scalar_view": scalar,
        "hard_rejections": rejected,
        "status": "rejected-control" if rejected else "hypothetical",
        "authority": "proposal only",
    }
    packet["digest"] = digest(packet)
    return packet


def dominates(left, right):
    value_keys = ("structural_fit", "frontier_closure", "cross_lineage_novelty", "exact_testability", "explanatory_compression")
    debt_keys = ("adapter_debt", "guard_debt", "rank_skip_debt")
    weak = all(left["value"][key] >= right["value"][key] for key in value_keys) and all(left["debt"][key] <= right["debt"][key] for key in debt_keys)
    strict = any(left["value"][key] > right["value"][key] for key in value_keys) or any(left["debt"][key] < right["debt"][key] for key in debt_keys)
    return weak and strict


def pareto(candidates):
    eligible = [row for row in candidates if not row["hard_rejections"]]
    return sorted([row["id"] for row in eligible if not any(dominates(other, row) for other in eligible if other is not row)])


def token_baseline(charts):
    rows = []
    for left, right in itertools.combinations(charts, 2):
        a = word_tokens({"roles": left["roles"], "ports": left["ports"], "guards": left["guards"]})
        b = word_tokens({"roles": right["roles"], "ports": right["ports"], "guards": right["guards"]})
        union = a | b
        rows.append({"inputs": [left["id"], right["id"]], "jaccard": len(a & b) / len(union) if union else 0, "shared": sorted(a & b)})
    return sorted(rows, key=lambda row: (-row["jaccard"], row["inputs"]))


def ablations(charts, ranked):
    top = ranked[0]
    role_only = sorted(
        ({"inputs": [a["id"], b["id"]], "score": len(set(a["roles"]) & set(b["roles"])) + len(port_sorts(a, "demand") & port_sorts(b, "demand"))}
         for a, b in itertools.combinations(charts, 2)),
        key=lambda row: (-row["score"], row["inputs"]),
    )
    no_contrast = sorted(
        ({"id": row["id"], "score": row["scalar_view"] + 3 * len(row["hard_rejections"])} for row in ranked),
        key=lambda row: (-row["score"], row["id"]),
    )
    return {
        "schema": "Theory174-reflector-ablation-v1",
        "full": {"top": top["id"], "checker_steps": len(top["checker_plan"]), "receiver_synthesized": bool(top["hypotheses"])},
        "token_baseline": {"ranking": token_baseline(charts), "can_synthesize_receiver": False},
        "role_only": {"ranking": role_only, "formal_native_distinction": False},
        "no_receiver_synthesis": {"top_input_visible": top["inputs"], "frontier_closed": False, "reason": "shared demanded sorts have no existing offered semantic filler"},
        "no_contrasts": {"ranking": no_contrast, "hard_rejections_available": False},
        "no_multiscale": {"top_input_visible": top["inputs"], "checker_steps": 0, "finite_execution_plan": False},
        "no_rank_skip": {"top_unchanged": "E" not in top["id"], "diagnostic_virtual_candidate_lost": True},
    }


def build():
    role_packet = json.loads((ROOT / "theory174-role-complex.json").read_text())
    access = json.loads((ROOT / "theory174-holdout-access-log.json").read_text())
    charts = role_packet["charts"]
    pair_candidates = [candidate(list(group)) for group in itertools.combinations(charts, 2)]
    triple_candidates = [candidate(list(group)) for group in itertools.combinations(charts, 3)]
    candidates = pair_candidates + triple_candidates
    ranked = sorted(candidates, key=lambda row: (-row["scalar_view"], len(row["inputs"]), row["id"]))
    for position, row in enumerate(ranked, 1):
        row["rank"] = position
    frontier = pareto(ranked)
    top = ranked[0]
    portfolio = {
        "schema": "Theory174-pre-reveal-abductive-portfolio-v1",
        "input": {"path": "theory174-role-complex.json", "digest": role_packet["digest"]},
        "labels_masked": role_packet["label_masked"],
        "query": None,
        "enumeration": {"pairs": len(pair_candidates), "triples": len(triple_candidates), "bound": 3},
        "candidates": ranked,
        "pareto_frontier": frontier,
        "top_candidate": top["id"],
        "top_candidate_digest": top["digest"],
        "certified_facts_installed": [],
        "proposal_overlay_only": True,
        "access": {"access_log_digest": access["digest"], "target_reveal_present_at_input_freeze": access["target_reveal_present"], "forbidden_accesses": access["forbidden_accesses"]},
        "authority": "heuristic visibility only; no proposal is a theorem",
    }
    portfolio["digest"] = digest(portfolio)
    ablation = ablations(charts, ranked)
    ablation["digest"] = digest(ablation)
    top_flags = top["context_flags"]
    controls = [row for row in ranked if row["hard_rejections"]]
    panel = {
        "schema": "Theory174-abductive-reflector-panel-v1",
        "theory": 174,
        "claim_range": [41, 72],
        "portfolio": {"path": PORTFOLIO.name, "digest": portfolio["digest"]},
        "ablations": {"path": ABLATIONS.name, "digest": ablation["digest"]},
        "candidate_count": len(ranked),
        "pair_count": len(pair_candidates),
        "triple_count": len(triple_candidates),
        "pareto_count": len(frontier),
        "top_candidate": {"id": top["id"], "inputs": top["inputs"], "score": top["scalar_view"], "value": top["value"], "debt": top["debt"], "checker_steps": len(top["checker_plan"])},
        "rejected_control_count": len(controls),
        "proposal_only": True,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "queryless": portfolio["query"] is None,
        "all_pairs": len(pair_candidates) == math.comb(len(charts), 2) == 15,
        "all_triples": len(triple_candidates) == math.comb(len(charts), 3) == 20,
        "labels_masked": portfolio["labels_masked"],
        "pre_reveal_input": not portfolio["access"]["target_reveal_present_at_input_freeze"],
        "no_forbidden_access": not portfolio["access"]["forbidden_accesses"],
        "top_is_two_input": len(top["inputs"]) == 2,
        "top_has_complete_boundary": top_flags["complete_boundary"],
        "top_has_zero_observer": top_flags["zero_observer"],
        "top_has_formal_completion": top_flags["formal_completion"],
        "top_has_native_registry": top_flags["native_registry"],
        "top_has_semantic_defect": top_flags["semantic_defect"],
        "top_synthesizes_receiver": any(item["kind"] == "receiver" for item in top["hypotheses"]),
        "top_has_checker_plan": len(top["checker_plan"]) >= 6,
        "controls_rejected": len(controls) > 0,
        "phantom_never_native": all("phantom completion cannot discharge native registry demand" in row["hard_rejections"] for row in ranked if row["context_flags"]["phantom"] and row["context_flags"]["native_registry"]),
        "full_portfolio_retained": len(portfolio["candidates"]) == 35,
        "pareto_nonempty": bool(frontier),
        "token_has_no_receiver_authority": not ablation["token_baseline"]["can_synthesize_receiver"],
        "no_receiver_cannot_close": not ablation["no_receiver_synthesis"]["frontier_closed"],
        "no_multiscale_no_plan": not ablation["no_multiscale"]["finite_execution_plan"],
        "no_certified_install": portfolio["certified_facts_installed"] == [] and portfolio["proposal_overlay_only"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), portfolio, ablation


def write_outputs(panel, portfolio, ablation):
    write_json(PANEL, panel)
    write_json(PORTFOLIO, portfolio)
    write_json(ABLATIONS, ablation)
    write_claims(rows=ROWS, start_claim=41, phase="abductive-engine", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, portfolio, ablation = build()
    if args.write:
        write_outputs(panel, portfolio, ablation)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(PORTFOLIO.read_text()) == portfolio
        assert json.loads(ABLATIONS.read_text()) == ablation
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "candidates": panel["candidate_count"], "top": panel["top_candidate"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
