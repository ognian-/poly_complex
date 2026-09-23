#!/usr/bin/env python3
"""Role/relationship retrieval over reviewed portable techniques.

This index complements lexical atlas retrieval. It does not execute a
technique, certify an unknown type, or infer a theorem from a shared noun.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Any

from mechanism_discovery import digest, validate_state


@dataclass(frozen=True)
class IndexedTechnique:
    contract_id: str
    family: str
    lineage: str
    relation_kinds: frozenset[str]
    sorts: frozenset[str]
    categories: frozenset[str]


class MechanismRoleIndex:
    """Deterministic semantic prefilter with an explicit loss funnel."""

    def __init__(self, contracts: list[dict]):
        self.contracts = {row["id"]: row for row in contracts}
        if len(self.contracts) != len(contracts):
            raise ValueError("duplicate contract ID")
        self.records = {}
        self.by_relation = defaultdict(set)
        self.by_sort = defaultdict(set)
        self.by_category = defaultdict(set)
        for row in contracts:
            record = IndexedTechnique(
                row["id"], row["family"], row["source"].get("lineage", "unknown"),
                frozenset(rel[0] for rel in row["relations"]),
                frozenset(sort for role in row["roles"].values()
                          for sort in role.get("sorts", ())),
                frozenset(role["category"] for role in row["roles"].values()
                          if role.get("category")),
            )
            self.records[row["id"]] = record
            for kind in record.relation_kinds:
                self.by_relation[kind].add(row["id"])
            for sort in record.sorts:
                self.by_sort[sort].add(row["id"])
            for category in record.categories:
                self.by_category[category].add(row["id"])

    @staticmethod
    def _role_availability(contract: dict, objects: dict[str, dict]) -> tuple[int, int]:
        available = 0
        for role in contract["roles"].values():
            if any(
                (not role.get("sorts") or obj.get("sort") in role["sorts"]) and
                (not role.get("category") or obj.get("category") == role["category"]) and
                all(obj.get("axes", {}).get(axis) in (value, None)
                    for axis, value in role.get("axes", {}).items())
                for obj in objects.values()
            ):
                available += 1
        return available, len(contract["roles"])

    @staticmethod
    def _round_robin(rows: list[dict], limit: int) -> list[dict]:
        by_lineage = defaultdict(lambda: defaultdict(list))
        for row in rows:
            by_lineage[row["lineage"]][row["family"]].append(row)
        selected = []
        while by_lineage and len(selected) < limit:
            for lineage in sorted(list(by_lineage)):
                families = by_lineage[lineage]
                for family in sorted(list(families)):
                    selected.append(families[family].pop(0))
                    if not families[family]:
                        del families[family]
                    if len(selected) >= limit:
                        break
                if not families:
                    del by_lineage[lineage]
                if len(selected) >= limit:
                    break
        return selected

    def retrieve(self, state: dict, *, allow_missing: bool = False,
                 limit: int = 64, lexical_ids: set[str] | None = None) -> dict[str, Any]:
        """Offer relational hits separately from optional lexical hints.

        At most one absent typed role is retained as a *question* in abductive
        mode. A contradictory known axis is excluded; an unknown axis is debt
        for the exact matcher, never accepted as a certified equality.
        """
        validate_state(state)
        if limit <= 0:
            raise ValueError("positive retrieval limit required")
        relation_kinds = {rel[0] for rel in state["relations"]}
        relation_ids = set().union(*(self.by_relation[kind] for kind in relation_kinds))
        lexical_ids = lexical_ids or set()
        candidates = relation_ids | (lexical_ids & self.contracts.keys())
        rows = []
        losses = Counter()
        for cid in sorted(candidates):
            contract = self.contracts[cid]
            record = self.records[cid]
            available, total = self._role_availability(contract, state["objects"])
            missing = total - available
            if missing > (1 if allow_missing else 0):
                losses["missing_typed_roles"] += 1
                continue
            role_overlap = available / total
            relation_overlap = len(record.relation_kinds & relation_kinds)
            # Structural recall is primary. Lexical hits are recorded but do
            # not manufacture a relation or override a typed mismatch.
            rows.append({"id": cid, "family": record.family,
                         "lineage": record.lineage,
                         "relation_overlap": relation_overlap,
                         "role_overlap": role_overlap,
                         "missing_roles": missing,
                         "channels": sorted(((["relational-role"] if cid in relation_ids else []) +
                                             (["lexical"] if cid in lexical_ids else [])))})
        rows.sort(key=lambda row: (-row["relation_overlap"], -row["role_overlap"],
                                   row["missing_roles"], row["lineage"], row["family"], row["id"]))
        selected = self._round_robin(rows, limit)
        losses["selection_cap"] = max(0, len(rows) - len(selected))
        return {"state_id": state["id"], "index_digest": digest(sorted(self.contracts)),
                "selected": selected,
                "contract_ids": [row["id"] for row in selected],
                "funnel": {
                    "reviewed_contracts": len(self.contracts),
                    "reviewed_families": len({row["family"] for row in self.contracts.values()}),
                    "relational_hits": len(relation_ids),
                    "lexical_hits": len(lexical_ids & self.contracts.keys()),
                    "typed_candidates": len(rows),
                    "selected_contracts": len(selected),
                    "selected_families": len({row["family"] for row in selected}),
                    "losses": dict(losses),
                },
                "authority": "source-reviewed pointers only; exact matcher and receiver-local probe follow"}
