#!/usr/bin/env python3
"""Bounded candidate-only orchestration around the common V3 atlas search.

This module deliberately has no publication or promotion operation.  It turns
retrieved identifiers into a finite rule fixed point, constructs lossless
two-rule views, admits one layer of meta-candidates to a temporary overlay,
and asks a caller-supplied search function to index that overlay again.
"""
from __future__ import annotations

import hashlib
import json
from collections import defaultdict


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def semantic_key(row):
    return digest({k: row[k] for k in sorted(row) if k not in {"id", "round", "score"}})


def saturate(seeds, rules, *, max_depth=8, fact_cap=256):
    known = set(seeds)
    depths = {x: 0 for x in known}
    derivations = defaultdict(list)
    changed = True
    while changed:
        changed = False
        for rule in sorted(rules, key=lambda x: x["id"]):
            premises = tuple(rule["premises"])
            if not all(x in known for x in premises):
                continue
            depth = 1 + max((depths[x] for x in premises), default=0)
            if depth > max_depth:
                continue
            conclusion = rule["conclusion"]
            witness = {
                "rule": rule["id"], "premises": premises, "depth": depth,
                "guard": rule["guard"], "residual": rule["residual"],
                "authority": "candidate-derivation-only",
            }
            if witness not in derivations[conclusion]:
                derivations[conclusion].append(witness)
            if conclusion not in known:
                if len(known) >= fact_cap:
                    return _sat_result(known, depths, derivations, True, max_depth, fact_cap)
                known.add(conclusion)
                depths[conclusion] = depth
                changed = True
            else:
                depths[conclusion] = min(depths.get(conclusion, depth), depth)
    return _sat_result(known, depths, derivations, False, max_depth, fact_cap)


def _sat_result(known, depths, derivations, cap_hit, max_depth, fact_cap):
    routes = {k: tuple(sorted(v, key=lambda x: (x["depth"], x["rule"], x["premises"])))
              for k, v in sorted(derivations.items())}
    return {
        "known": tuple(sorted(known)), "depths": dict(sorted(depths.items())),
        "derivations": routes, "route_count": sum(map(len, routes.values())),
        "parallel_conclusions": tuple(k for k, v in routes.items() if len(v) > 1),
        "cap_hit": cap_hit, "max_depth": max_depth, "fact_cap": fact_cap,
    }


def chain_macros(rules, *, macro_cap=512):
    rows, seen = [], set()
    for first in sorted(rules, key=lambda x: x["id"]):
        for second in sorted(rules, key=lambda x: x["id"]):
            if first["conclusion"] not in second["premises"]:
                continue
            premises = tuple(dict.fromkeys(tuple(first["premises"]) +
                                           tuple(x for x in second["premises"] if x != first["conclusion"])))
            if second["conclusion"] in premises:
                continue
            key = (premises, second["conclusion"], first["id"], second["id"])
            if key in seen:
                continue
            seen.add(key)
            rows.append({
                "id": f"macro-{len(rows)+1:04d}", "source_rules": [first["id"], second["id"]],
                "premises": premises, "conclusion": second["conclusion"],
                "guard": f"({first['guard']}) and ({second['guard']})",
                "residuals": [first["residual"], second["residual"]],
                "authority": "proof-compression-view-only",
            })
            if len(rows) >= macro_cap:
                return tuple(rows)
    return tuple(rows)


def one_meta_layer(known, templates, existing_keys, round_number):
    rows = []
    frozen = set(known)
    for template in sorted(templates, key=lambda x: x["id"]):
        if not set(template["premises"]) <= frozen:
            continue
        row = {
            "name": template["name"], "premises": list(template["premises"]),
            "conclusion": template["conclusion"], "features": list(template["features"]),
            "fiber": dict(template["fiber"]), "guard": template["guard"],
            "residual": template["residual"], "status": "temporary-candidate-only",
            "authority": "heuristic-meta-grammar", "round": round_number,
        }
        key = semantic_key(row)
        if key in existing_keys:
            continue
        row["semantic_key"] = key
        row["id"] = f"feedback-{key[:16]}"
        rows.append(row)
    return tuple(rows)


def run_feedback(*, base_overlay, initial_seeds, rules, templates, search,
                 max_rounds=4, max_depth=8, fact_cap=256, macro_cap=512):
    overlay = [dict(x) for x in base_overlay]
    candidates, keys, rounds = [], set(), []
    for round_number in range(max_rounds):
        search_result = search(tuple(overlay), tuple(x["id"] for x in candidates), round_number)
        visible = set(initial_seeds) | set(search_result["retrieved_ids"])
        visible.update(x["conclusion"] for x in candidates if x["id"] in search_result["retrieved_ids"])
        fixed = saturate(visible, rules, max_depth=max_depth, fact_cap=fact_cap)
        meta = one_meta_layer(fixed["known"], templates, keys, round_number)
        for row in meta:
            keys.add(row["semantic_key"])
            candidates.append(row)
            overlay.append({
                "id": row["id"], "collection": "nodes", "name": row["name"],
                "lineage": "theory156-feedback-candidate", "features": row["features"],
                "status": row["status"], "residual": row["residual"], "fiber": row["fiber"],
            })
        rounds.append({
            "round": round_number, "search_digest": search_result["digest"],
            "retrieved_ids": search_result["retrieved_ids"],
            "fixed_point": fixed, "new_candidates": [x["id"] for x in meta],
            "overlay_size_after": len(overlay),
        })
        if not meta:
            break
    macros = chain_macros(rules, macro_cap=macro_cap)
    return {
        "rounds": rounds, "candidates": candidates, "final_overlay": overlay,
        "macros": macros, "fixed": bool(rounds and not rounds[-1]["new_candidates"]),
        "limits": {"max_rounds": max_rounds, "max_depth": max_depth,
                   "fact_cap": fact_cap, "macro_cap": macro_cap},
        "promotion_count": 0, "authority": "candidate visibility only",
        "digest": digest({"rounds": rounds, "candidates": candidates, "macros": macros}),
    }


__all__ = ["canonical", "digest", "semantic_key", "saturate", "chain_macros",
           "one_meta_layer", "run_feedback"]
