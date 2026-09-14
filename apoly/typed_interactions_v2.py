#!/usr/bin/env python3
"""Lossless dialect lenses and guarded partial rule composition for Theory 150."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class LosslessView:
    dialect: str
    version: int
    view: dict
    remainder: dict


def project_lossless(payload: Mapping, fields, *, dialect: str, version: int) -> LosslessView:
    fields=tuple(fields)
    view={key:payload[key] for key in fields if key in payload}
    remainder={key:value for key,value in payload.items() if key not in view}
    return LosslessView(dialect,version,view,remainder)


def put_lossless(projected: LosslessView, *, dialect: str, version: int) -> dict:
    if (projected.dialect,projected.version)!=(dialect,version):
        raise ValueError("dialect/version mismatch")
    if set(projected.view)&set(projected.remainder):
        raise ValueError("overlapping lens fields")
    return {**projected.view,**projected.remainder}


@dataclass(frozen=True)
class LinearArrow:
    name: str
    inputs: tuple[str,...]
    output: str
    guards: tuple[str,...]=()
    residuals: tuple[str,...]=()
    path: tuple[str,...]=()

    def __post_init__(self):
        if not self.path: object.__setattr__(self,"path",(self.name,))


@dataclass(frozen=True)
class StructuralArrow:
    name: str
    inputs: tuple[str,...]
    outputs: tuple[str,...]
    mode: str


def compose(left: LinearArrow,right: LinearArrow,port: int) -> LinearArrow:
    if not 0<=port<len(right.inputs) or right.inputs[port]!=left.output:
        raise TypeError("unmatched composition port")
    inputs=right.inputs[:port]+left.inputs+right.inputs[port+1:]
    return LinearArrow(f"{right.name}o{left.name}@{port}",inputs,right.output,
                       tuple(dict.fromkeys(left.guards+right.guards)),
                       tuple(dict.fromkeys(left.residuals+right.residuals)),
                       left.path+right.path)


def compose_structural(*_args):
    raise TypeError("copy/erase requires the separately typed nonlinear PROP boundary")


def compatible_pairs(arrows):
    return [(left.name,right.name,i) for left in arrows for right in arrows
            for i,sort in enumerate(right.inputs) if left.output==sort]


def tree_and_dag_cost(root,children,costs):
    def tree(node,active=()):
        if node in active: raise ValueError("cycle")
        return costs[node]+sum(tree(c,active+(node,)) for c in children.get(node,()))
    seen=set()
    def dag(node):
        if node in seen:return 0
        seen.add(node)
        return costs[node]+sum(dag(c) for c in children.get(node,()))
    return {"tree":tree(root),"dag":dag(root),"shared":tree(root)-sum(costs[x] for x in seen)}


__all__=["LosslessView","project_lossless","put_lossless","LinearArrow","StructuralArrow",
         "compose","compose_structural","compatible_pairs","tree_and_dag_cost"]
