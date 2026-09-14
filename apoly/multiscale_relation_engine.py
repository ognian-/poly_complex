#!/usr/bin/env python3
"""Small persistent typed multiscale relation engine used by Theory 148.

The store separates equality inside a typed scale fibre from refinement
between fibres.  It is intentionally finite and transparent: search proposes
records, while caller-supplied certificate checks retain authority.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


@dataclass(frozen=True, order=True)
class Scale:
    cover: int = 0
    expansion: int = 0
    degree: int = 0
    filtration: int = 0
    approximation: int = 0

    def refines(self, other: "Scale") -> bool:
        """Coordinatewise refinement order; equality is allowed."""
        return all(a >= b for a, b in zip(asdict(self).values(), asdict(other).values()))


@dataclass(frozen=True, order=True)
class Fiber:
    carrier: str
    coefficient: str
    port: str
    degree: str
    branch: str = "none"
    orientation: str = "fixed"
    authority: str = "native-scoped"


class MultiscaleEngine:
    residual_kinds = {"exact", "lossy", "approximate", "guarded-open"}

    def __init__(self):
        self.nodes = {}
        self.parent = {}
        self.records = []
        self.rejected_unions = []

    def _record(self, kind, payload):
        row = {"kind": kind, "payload": payload}
        row["id"] = digest(row)
        self.records.append(row)
        return row["id"]

    def add_node(self, label, fiber: Fiber, scale: Scale, semantics, *, materialized=True, metadata=None):
        payload = {"label": label, "fiber": asdict(fiber), "scale": asdict(scale),
                   "semantics": semantics, "materialized": bool(materialized),
                   "metadata": metadata or {}}
        node_id = digest({"node": payload})
        if node_id not in self.nodes:
            self.nodes[node_id] = payload
            self.parent[node_id] = node_id
            self._record("node", {"node_id": node_id, **payload})
        return node_id

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, left, right, reason, certificate):
        a, b = self.nodes[left], self.nodes[right]
        if a["fiber"] != b["fiber"] or a["scale"] != b["scale"]:
            row = {"left": left, "right": right, "reason": reason,
                   "residual": "cross-fibre equality forbidden"}
            self.rejected_unions.append(row);self._record("rejected-union", row)
            return False
        x, y = self.find(left), self.find(right)
        if x != y:
            if x > y:x,y=y,x
            self.parent[y] = x
        self._record("equality", {"left": left, "right": right, "reason": reason,
                                  "certificate": certificate, "fiber": a["fiber"], "scale": a["scale"]})
        return True

    def add_refinement(self, coarse, fine, axis, residual="exact", certificate=None):
        if residual not in self.residual_kinds:raise ValueError(residual)
        c, f = self.nodes[coarse], self.nodes[fine]
        if not Scale(**f["scale"]).refines(Scale(**c["scale"])):
            raise ValueError("target is not coordinatewise finer")
        return self._record("refinement", {"coarse": coarse, "fine": fine, "axis": axis,
          "residual": residual, "certificate": certificate or "declared"})

    def add_naturality(self, coarse_edge, fine_edge, left_refinement, right_refinement, certificate):
        return self._record("naturality-cell", {"coarse_edge": coarse_edge, "fine_edge": fine_edge,
          "left_refinement": left_refinement, "right_refinement": right_refinement,
          "certificate": certificate})

    def add_higher_cell(self, boundary, dimension, law, certificate):
        return self._record("higher-cell", {"boundary": list(boundary), "dimension": dimension,
          "law": law, "certificate": certificate})

    def add_search_candidate(self, inputs, output, mismatches, score, status="heuristic"):
        return self._record("search-candidate", {"inputs": list(inputs), "output": output,
          "mismatches": list(mismatches), "score": score, "status": status})

    def eclass_count(self):
        return len({self.find(x) for x in self.nodes})

    def counts(self):
        out={}
        for row in self.records:out[row["kind"]]=out.get(row["kind"],0)+1
        out["nodes-live"]=len(self.nodes);out["eclasses-live"]=self.eclass_count()
        return out

    def write_jsonl(self, path):
        path=Path(path)
        path.write_text("".join(canonical(row)+"\n" for row in self.records))
        return {"records":len(self.records),"digest":digest(self.records)}

    @staticmethod
    def reconstruct(path):
        rows=[json.loads(line) for line in Path(path).read_text().splitlines() if line]
        return {"records":len(rows),"digest":digest(rows),
                "kinds":{k:sum(row["kind"]==k for row in rows) for k in sorted({r["kind"] for r in rows})}}

