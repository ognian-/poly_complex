#!/usr/bin/env python3
"""Bounded common investigation loop for unlike proposal services.

The coordinator preserves service provenance and alternatives. A service may
offer candidates or diagnostics but cannot add a map, relation, certificate or
theorem. Only an explicit receiver-local ProbeOutcome changes mathematical
state. The policy is symbolic and deterministic; no trained weights are used.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from time import perf_counter_ns
from typing import Callable, Iterable

from mechanism_discovery import (
    append_probe, append_service_report, canonical, digest, propose, validate_state,
)
from mechanism_role_index import MechanismRoleIndex


PROPOSAL_AUTHORITY = {"retrieval-only", "proposal-only", "bounded-finite-check"}


@dataclass(frozen=True)
class ServiceAdapter:
    name: str
    service_class: str
    source_digest: str
    dependencies: frozenset[str]
    run: Callable[[dict], dict]


def contract_adapter(contracts: list[dict], *, abductive: bool = False,
                     limit: int = 8, index_limit: int = 64) -> ServiceAdapter:
    """One reviewed library serves strict and missing-input question arms."""
    index = MechanismRoleIndex(contracts)
    service = "abductive-question" if abductive else "contract-proposal"

    def run(state: dict) -> dict:
        recall = index.retrieve(state, allow_missing=abductive, limit=index_limit)
        selected = [index.contracts[cid] for cid in recall["contract_ids"]]
        result = propose(state, selected, allow_missing=abductive,
                         portfolio_limit=limit, strict_certificates=True)
        candidates = [{**row, "origin_service": service,
                       "source_contract_id": row["contract_id"]}
                      for row in result["portfolio"]]
        return {"candidates": candidates,
                "partials": [row for row in result["rejections"]
                             if row.get("reason") in {"binding-budget-stop", "missing-typed-role"}],
                "rejections": result["rejections"],
                "spent": {"reviewed_contracts": len(selected),
                          "finite_checker_calls": sum("local_check" in row
                                                      for row in candidates),
                          "index_selected_families": recall["funnel"]["selected_families"]},
                "visibility": recall["funnel"], "authority": "proposal-only"}

    return ServiceAdapter(service, service, digest(contracts),
                          frozenset({"objects", "relations", "guards", "source_versions"}),
                          run)


def callback_adapter(name: str, service_class: str, source_digest: str,
                     dependencies: Iterable[str], callback: Callable[[dict], dict]
                     ) -> ServiceAdapter:
    """Connect an existing bounded service without changing its authority."""
    return ServiceAdapter(name, service_class, source_digest,
                          frozenset(dependencies), callback)


def _changed_fields(event: dict) -> set[str]:
    fields = set()
    if event.get("new_objects"):
        fields.add("objects")
    if event.get("new_maps"):
        fields.add("maps")
    if event.get("new_relations"):
        fields.add("relations")
    if event.get("guard_updates"):
        fields.add("guards")
    if event.get("source_version_updates"):
        fields.add("source_versions")
    if event.get("question_branch"):
        fields.add("question")
    return fields


def _normalize_candidate(row: dict, adapter: ServiceAdapter,
                         state_id: str) -> dict:
    result = deepcopy(row)
    result.setdefault("family", adapter.name)
    result.setdefault("origin_service", adapter.name)
    result.setdefault("authority", "proposal-only; manual receiver-local adjudication required")
    result.setdefault("guard_debt", [])
    result.setdefault("type_debt", [])
    result.setdefault("missing_roles", [])
    result.setdefault("cheapest_test", "source inspection or receiver-local check required")
    result.setdefault("id", digest((state_id, adapter.name, result))[:20])
    return result


def _select_portfolio(candidates: list[dict], *, limit: int,
                      protected_lineages: frozenset[str], protected_slots: int) -> list[dict]:
    """Protect unlike families without equating distance with truth."""
    if limit < 0 or protected_slots < 0 or protected_slots > limit:
        raise ValueError("invalid review budget")
    by_family = {}
    for row in sorted(candidates, key=lambda x: (
        len(x.get("guard_debt", ())) + len(x.get("type_debt", ())) +
        len(x.get("missing_roles", ())), x["family"], x["id"]
    )):
        by_family.setdefault(row["family"], row)
    rows = list(by_family.values())
    protected = [row for row in rows if row.get("lineage") in protected_lineages]
    chosen = protected[:protected_slots]
    chosen_ids = {row["id"] for row in chosen}
    chosen.extend(row for row in rows if row["id"] not in chosen_ids)
    return chosen[:limit]


def run_round(state: dict, adapters: list[ServiceAdapter], *, round_id: str,
              portfolio_limit: int = 8, protected_lineages: Iterable[str] = (),
              protected_slots: int = 2) -> dict:
    validate_state(state)
    if len({adapter.name for adapter in adapters}) != len(adapters):
        raise ValueError("duplicate service name")
    working = deepcopy(state)
    before_math = (deepcopy(working["objects"]), deepcopy(working["relations"]),
                   deepcopy(working["guards"]), deepcopy(working.get("maps", {})))
    reports, candidates, derivations, services = [], [], {}, []
    for adapter in adapters:
        started = perf_counter_ns()
        output = adapter.run(deepcopy(working))
        elapsed_ms = (perf_counter_ns() - started) / 1_000_000
        if output.get("authority") not in PROPOSAL_AUTHORITY:
            raise ValueError("service output claims unsupported authority")
        rows = [_normalize_candidate(row, adapter, state["id"])
                for row in output.get("candidates", ())]
        for row in rows:
            derivations.setdefault(row["id"], []).append({
                "service": adapter.name, "source_digest": adapter.source_digest,
                "row": row})
        candidates.extend(rows)
        report = {"id": digest((round_id, adapter.name, state["id"]))[:24],
                  "service": adapter.service_class, "source_digest": adapter.source_digest,
                  "scope": f"{round_id}:{state['id']}",
                  "candidates": [row["id"] for row in rows],
                  "partials": output.get("partials", []),
                  "rejections": output.get("rejections", []),
                  "spent": {**output.get("spent", {}),
                            "actual_service_wall_ms": round(elapsed_ms, 3)},
                  "authority": output["authority"]}
        working = append_service_report(working, report)
        reports.append(report)
        services.append({"service": adapter.name, "visibility": output.get("visibility", {}),
                         "candidate_count": len(rows)})
    after_math = (working["objects"], working["relations"],
                  working["guards"], working.get("maps", {}))
    if before_math != after_math:
        raise AssertionError("proposal service mutated mathematical state")
    portfolio = _select_portfolio(candidates, limit=portfolio_limit,
                                  protected_lineages=frozenset(protected_lineages),
                                  protected_slots=protected_slots)
    return {"round_id": round_id, "state": working, "reports": reports,
            "candidate_count": len(candidates), "candidate_families": len({
                row["family"] for row in candidates}),
            "portfolio": portfolio, "derivations": derivations,
            "services": services, "authority": "advisory, proposal-only",
            "automatic_promotions": 0}


def feedback_round(first: dict, event: dict, adapters: list[ServiceAdapter], *,
                   round_id: str, portfolio_limit: int = 8,
                   protected_lineages: Iterable[str] = (),
                   protected_slots: int = 2) -> dict:
    """One real probe drives only services depending on changed state fields."""
    visible = {row["id"] for row in first["portfolio"]}
    if event.get("candidate_id") not in visible:
        raise ValueError("feedback probe did not name a reviewed first-round candidate")
    changed = _changed_fields(event)
    next_state = append_probe(first["state"], event)
    affected = [adapter for adapter in adapters if adapter.dependencies & changed]
    result = run_round(next_state, affected, round_id=round_id,
                       portfolio_limit=portfolio_limit,
                       protected_lineages=protected_lineages,
                       protected_slots=protected_slots)
    result["probe_event"] = event
    result["changed_fields"] = sorted(changed)
    result["skipped_services"] = [adapter.name for adapter in adapters
                                  if adapter not in affected]
    result["first_round_digest"] = digest({"round_id": first["round_id"],
                                            "portfolio": first["portfolio"]})
    return result


def suggest_macro_rules(derivations: list[dict], *, minimum_contexts: int = 2) -> list[dict]:
    """Anti-unify repeated *action shapes* as unproved macro suggestions.

    The expansion is kept literally. This deliberately does not generalize
    across different action orders or claim higher coherence.
    """
    grouped = {}
    for item in derivations:
        actions = tuple(item.get("actions", ()))
        context = item.get("context")
        if actions and context:
            grouped.setdefault(actions, set()).add(context)
    return [{"id": digest(actions)[:20], "actions": list(actions),
             "contexts": sorted(contexts), "expansion": list(actions),
             "authority": "unproved macro-rule proposal; original derivations retained"}
            for actions, contexts in sorted(grouped.items())
            if len(contexts) >= minimum_contexts]
