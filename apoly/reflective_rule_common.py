"""Normalized rule-complex helpers for Works 1759--1774."""
from __future__ import annotations
import json
from collections import defaultdict
from cotangent_ramification_common import root

GRAMMAR_PATH="evidence/reflected-matrix-tropical-promoted-grammar-v1.json"


def source_grammar():
    return json.loads((root()/GRAMMAR_PATH).read_text())["productions"]


def normalize_rule(row):
    explicit="input_sorts" in row and "output_sort" in row
    guards=tuple(row.get("guards",())) or (row.get("guard",""),)
    inputs=tuple(row.get("input_sorts",())) if explicit else tuple(f"FormalSlot{i}" for i in range(row["arity"]))
    return {
        "id":row["id"],"name":row["name"],
        "kind":"ground-production" if explicit else "schema-template",
        "left":inputs,"interface":tuple((i,s) for i,s in enumerate(inputs)),
        "right":row.get("output_sort"),"arity":row["arity"],
        "guards":guards,"guard_text":row.get("guard",""),
        "rank_effect":row.get("rank_effect",""),"residual":row.get("residual",""),
        "status":row.get("status","schema"),"authority":row.get("authority","schema only"),
        "evidence":row.get("evidence"),
    }


def normalized_grammar():return tuple(normalize_rule(row) for row in source_grammar())


def ground_rules():return tuple(r for r in normalized_grammar() if r["kind"]=="ground-production")


def producers(rules=None):
    result=defaultdict(list)
    for rule in rules or ground_rules():result[rule["right"]].append(rule)
    return result


def incidence_edges(rules=None):
    rules=rules or ground_rules();prod=producers(rules);answer=[]
    for consumer in rules:
        for slot,sort in enumerate(consumer["left"]):
            for producer in prod.get(sort,()):
                answer.append({"source":producer["id"],"target":consumer["id"],
                               "slot":slot,"sort":sort})
    return tuple(answer)


def authority_class(status):
    if "candidate" in status or status in {"review-request-only","observation-only"}:return "heuristic-or-review"
    if "obstruction" in status:return "obstruction"
    if "residual" in status:return "residual"
    if status=="schema":return "schema"
    return "certified"
