"""Compiler and typed search helpers for Works 1951--1965.

The module reads the promoted Theory 93 artifacts as persistent data.  It
does not execute or replay any historical Work.  Work 1966's independent
reconstruction must not import this module.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GRAMMAR_PATH = ROOT / "evidence/multilevel-Mackey-promoted-grammar-v1.json"
ATLAS_PATH = ROOT / "evidence/multilevel-Mackey-promoted-atlas-v1.json"


def read_json(path): return json.loads(Path(path).read_text())


def sha256(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def normalize_guards(row):
    guards = list(row.get("guards", ()))
    if row.get("guard") and row["guard"] not in guards: guards.append(row["guard"])
    return tuple(guards)


def normalize_production(row):
    typed = "input_sorts" in row and "output_sort" in row
    return {
        "id": row["id"], "name": row["name"], "arity": int(row["arity"]),
        "inputs": tuple(row.get("input_sorts", ("legacy:any",) * int(row["arity"]))),
        "output": row.get("output_sort", "legacy:any"),
        "guards": normalize_guards(row), "rank_effect": row.get("rank_effect", "unspecified"),
        "authority": row.get("authority", "legacy-authority-unresolved"),
        "status": row.get("status", "legacy-status-unresolved"),
        "typing": "dependent-declared" if typed else "legacy-opaque-obligation",
        "raw": row,
    }


def compile_persistent_hypergraph():
    grammar = read_json(GRAMMAR_PATH); atlas = read_json(ATLAS_PATH)
    productions = tuple(normalize_production(row) for row in grammar["productions"])
    nodes = {row["id"]: dict(row) for row in atlas["nodes"]}
    edges = {row["id"]: dict(row) for row in atlas["edges"]}
    production_ids = {row["id"] for row in productions}
    missing_anchors = sorted({row["born_at"] for row in atlas["residual_signatures"] if row["born_at"] not in nodes})
    synthetic = {
        name: {"id": name, "carrier": "residual-locus anchor", "lineage": "compiled-anchor",
               "rank": None, "authority": "anchor-only", "synthetic": True}
        for name in missing_anchors
    }
    runtime_nodes = {**nodes, **synthetic}
    higher_missing = tuple((cell["id"], incidence) for cell in atlas["higher_cells"]
                           for incidence in cell["incidence"]
                           if incidence not in edges and incidence not in production_ids)
    edge_missing = tuple(row["id"] for row in atlas["edges"]
                         if row["source"] not in nodes or row["target"] not in nodes)
    residual_missing = tuple(row["id"] for row in atlas["residual_signatures"]
                             if row["born_at"] not in runtime_nodes)
    adjacency = {name: set() for name in runtime_nodes}
    for row in atlas["edges"]:
        adjacency[row["source"]].add(row["target"])
    return {
        "grammar_source": grammar, "atlas_source": atlas,
        "productions": productions, "nodes": nodes, "runtime_nodes": runtime_nodes,
        "synthetic_anchors": synthetic, "edges": edges, "adjacency": adjacency,
        "higher_missing": higher_missing, "edge_missing": edge_missing,
        "residual_missing": residual_missing,
        "source_hashes": {"grammar": sha256(GRAMMAR_PATH), "atlas": sha256(ATLAS_PATH)},
    }


EQUIVALENCE_MODES = (
    "exact", "guarded-exact", "chain-homotopy", "Morita",
    "source-model", "approximate", "search-only",
)


TYPE_FIELDS = (
    "carrier", "coefficient", "domain", "branch", "rank_vector",
    "variance", "equivalence_mode", "authority",
)


def make_type(*, carrier, coefficient="Q", domain="total", branch="none",
              rank_vector=(0, 0, 0, 0, 0, 0, 0), variance="covariant",
              equivalence_mode="exact", authority="native"):
    if len(rank_vector) != 7: raise ValueError("rank_vector must have seven coordinates")
    if equivalence_mode not in EQUIVALENCE_MODES: raise ValueError("unknown equivalence mode")
    return {"carrier": carrier, "coefficient": coefficient, "domain": domain,
            "branch": branch, "rank_vector": tuple(rank_vector), "variance": variance,
            "equivalence_mode": equivalence_mode, "authority": authority}


def exact_type_match(left, right): return all(left[field] == right[field] for field in TYPE_FIELDS)


def differing_fields(left, right): return tuple(field for field in TYPE_FIELDS if left[field] != right[field])


def guard_check(guards, context):
    """Evaluate structured guards.  Opaque text remains an obligation."""
    failures, obligations = [], []
    for guard in guards:
        kind = guard.get("kind")
        if kind == "equal":
            if context.get(guard["left"]) != context.get(guard["right"]): failures.append(guard)
        elif kind == "nonzero":
            if context.get(guard["field"]) == 0: failures.append(guard)
        elif kind == "at-most":
            if context.get(guard["field"], float("inf")) > guard["value"]: failures.append(guard)
        elif kind == "contains":
            if guard["value"] not in context.get(guard["field"], ()): failures.append(guard)
        elif kind == "authority-in":
            if context.get("authority") not in guard["values"]: failures.append(guard)
        elif kind == "opaque": obligations.append(guard)
        else: obligations.append({**guard, "reason": "unknown guard kind"})
    return {"passed": not failures and not obligations, "failures": tuple(failures),
            "obligations": tuple(obligations)}


ADAPTERS = {
    "coefficient": "coefficient-change", "domain": "domain-restriction",
    "branch": "branch-transport", "rank_vector": "relative-rank adapter",
    "variance": "adjunction/variance adapter", "equivalence_mode": "equivalence-mode comparison",
    "carrier": "semantic carrier adapter",
}


def near_unify(left, right):
    differences = differing_fields(left, right)
    if not differences: return {"status": "exact", "differences": (), "obligations": ()}
    obligations = []
    unresolved = []
    for field in differences:
        if field == "authority": unresolved.append("authority cannot be coerced")
        elif field in ADAPTERS: obligations.append({"field": field, "adapter": ADAPTERS[field],
                                                    "from": left[field], "to": right[field]})
        else: unresolved.append(field)
    return {"status": "adapter-required" if not unresolved else "unresolved",
            "differences": differences, "obligations": tuple(obligations),
            "unresolved": tuple(unresolved)}


def first_separating_observer(left, right, observers):
    trace = []
    for observer in observers:
        lv, rv = observer["read"](left), observer["read"](right)
        trace.append((observer["name"], lv, rv))
        if lv != rv: return {"observer": observer["name"], "rank_axis": observer["rank_axis"], "trace": tuple(trace)}
    return {"observer": None, "rank_axis": None, "trace": tuple(trace)}

