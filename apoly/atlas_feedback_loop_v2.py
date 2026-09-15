#!/usr/bin/env python3
"""Bounded two-layer candidate feedback with novelty and ancestry controls.

This is a visibility engine only.  Layer-one candidates may be premises of a
single layer-two template in the same round.  No layer-two output is visible
to any further template until a later search round returns its identifier.
"""
from __future__ import annotations

import re

from atlas_feedback_loop_v1 import chain_macros, digest, saturate, semantic_key


def tokens(row):
    values = [row.get("name", ""), row.get("conclusion", "")]
    values.extend(row.get("features", ()))
    return {x for value in values for x in re.findall(r"[a-z0-9]+", str(value).lower())}


def jaccard(a, b):
    union = a | b
    return len(a & b) / len(union) if union else 1.0


def instantiate(known, templates, existing, round_number, layer, prior_rows,
                *, novelty_floor=0.15, cap=96):
    frozen = set(known)
    rows, rejected = [], []
    comparison = list(prior_rows)
    for template in sorted(templates, key=lambda x: x["id"]):
        premises = tuple(template["premises"])
        if not set(premises) <= frozen:
            continue
        row = {
            "name": template["name"], "premises": list(premises),
            "conclusion": template["conclusion"], "features": list(template["features"]),
            "fiber": dict(template["fiber"]), "guard": template["guard"],
            "residual": template["residual"],
            "status": "temporary-candidate-only" if layer == 1 else
                      "temporary-second-order-candidate",
            "authority": f"heuristic-meta-grammar-layer-{layer}",
            "round": round_number, "layer": layer,
            "ancestry": list(template.get("ancestry", premises)),
        }
        key = semantic_key(row)
        if key in existing or row["conclusion"] in known:
            rejected.append({"template": template["id"], "reason": "semantic-echo"})
            continue
        row_tokens = tokens(row)
        similarity = max((jaccard(row_tokens, tokens(x)) for x in comparison), default=0.0)
        row["novelty"] = 1.0 - similarity
        if row["novelty"] < novelty_floor:
            rejected.append({"template": template["id"], "reason": "novelty-floor",
                             "novelty": row["novelty"]})
            continue
        row["semantic_key"] = key
        row["id"] = f"feedback-v2-{key[:16]}"
        rows.append(row)
        comparison.append(row)
        if len(rows) >= cap:
            rejected.append({"template": "remaining", "reason": "candidate-cap"})
            break
    return tuple(rows), tuple(rejected)


def run_feedback_v2(*, base_overlay, initial_seeds, rules, layer1_templates,
                    layer2_templates, search, max_rounds=4, max_depth=10,
                    fact_cap=384, macro_cap=768, candidate_cap=96,
                    novelty_floor=0.15):
    overlay = [dict(x) for x in base_overlay]
    candidates, keys, rounds = [], set(), []
    for round_number in range(max_rounds):
        search_result = search(tuple(overlay), tuple(x["id"] for x in candidates), round_number)
        visible = set(initial_seeds) | set(search_result["retrieved_ids"])
        visible.update(x["conclusion"] for x in candidates
                       if x["id"] in search_result["retrieved_ids"])
        fixed = saturate(visible, rules, max_depth=max_depth, fact_cap=fact_cap)
        remaining = max(0, candidate_cap - len(candidates))
        layer1, rejected1 = instantiate(
            fixed["known"], layer1_templates, keys, round_number, 1, candidates,
            novelty_floor=novelty_floor, cap=remaining)
        layer2_known = set(fixed["known"]) | {x["conclusion"] for x in layer1}
        remaining = max(0, remaining - len(layer1))
        layer2, rejected2 = instantiate(
            layer2_known, layer2_templates, keys | {x["semantic_key"] for x in layer1},
            round_number, 2, tuple(candidates) + layer1,
            novelty_floor=novelty_floor, cap=remaining)
        new = layer1 + layer2
        for row in new:
            keys.add(row["semantic_key"])
            candidates.append(row)
            overlay.append({
                "id": row["id"], "collection": "nodes", "name": row["name"],
                "lineage": "theory157-feedback-candidate", "features": row["features"],
                "fiber": row["fiber"], "status": row["status"],
                "residual": row["residual"], "ancestry": row["ancestry"],
                "layer": row["layer"],
            })
        rounds.append({
            "round": round_number, "search_digest": search_result["digest"],
            "retrieved_ids": search_result["retrieved_ids"], "fixed_point": fixed,
            "layer1": [x["id"] for x in layer1],
            "layer2": [x["id"] for x in layer2],
            "rejected": list(rejected1 + rejected2),
            "overlay_size_after": len(overlay),
        })
        if not new:
            break
    macros = chain_macros(rules, macro_cap=macro_cap)
    return {
        "rounds": rounds, "candidates": candidates, "final_overlay": overlay,
        "macros": macros, "fixed": bool(rounds and not rounds[-1]["layer1"] and
                                          not rounds[-1]["layer2"]),
        "limits": {"max_rounds": max_rounds, "max_depth": max_depth,
                   "fact_cap": fact_cap, "macro_cap": macro_cap,
                   "candidate_cap": candidate_cap, "novelty_floor": novelty_floor},
        "promotion_count": 0, "authority": "candidate visibility only",
        "digest": digest({"rounds": rounds, "candidates": candidates, "macros": macros}),
    }


__all__ = ["tokens", "jaccard", "instantiate", "run_feedback_v2"]
