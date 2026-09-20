#!/usr/bin/env python3
"""Typed construction terms, residual families, and finite search primitives."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable


SHAPES = (
    "map", "span", "cospan", "residual-map", "cone", "fibre",
    "fold", "trace", "totalizer", "higher-diagram",
)
RESIDUAL_FAMILIES = (
    "none", "additive", "group", "chain", "fold", "descent", "fox",
    "factorization", "native-realization",
)
AUTHORITY_ORDER = {
    "native-exact": 0,
    "formal-exact": 1,
    "exact-client": 2,
    "analytic-bound": 3,
    "source-scoped": 4,
    "numerical": 5,
    "conditional": 6,
    "proposal": 7,
    "open": 8,
}


@dataclass(frozen=True, order=True)
class Port:
    sort: str
    coefficient: str = "typed"
    interface: str = "closed"
    grading: str = "ungraded"
    receiver: str = "intrinsic"

    def packet(self):
        return {
            "sort": self.sort, "coefficient": self.coefficient,
            "interface": self.interface, "grading": self.grading,
            "receiver": self.receiver,
        }


@dataclass(frozen=True)
class Residual:
    family: str
    payload: tuple = ()

    def __post_init__(self):
        if self.family not in RESIDUAL_FAMILIES:
            raise ValueError(f"unknown residual family: {self.family}")

    def packet(self):
        return {"family": self.family, "payload": list(self.payload)}


@dataclass(frozen=True)
class Production:
    name: str
    inputs: tuple[Port, ...]
    output: Port
    shape: str = "map"
    layer: str = "atlas"
    requires: frozenset[str] = frozenset()
    supplies: frozenset[str] = frozenset()
    residual_family: str = "none"
    authority: str = "proposal"
    observer_delta: tuple[int, ...] = ()
    native_debt: int = 0
    cost: int = 1

    def __post_init__(self):
        if self.shape not in SHAPES:
            raise ValueError(f"unknown construction shape: {self.shape}")
        if self.residual_family not in RESIDUAL_FAMILIES:
            raise ValueError(f"unknown residual family: {self.residual_family}")
        if self.authority not in AUTHORITY_ORDER:
            raise ValueError(f"unknown authority: {self.authority}")

    def packet(self):
        return {
            "name": self.name, "inputs": [row.packet() for row in self.inputs],
            "output": self.output.packet(), "shape": self.shape, "layer": self.layer,
            "requires": sorted(self.requires), "supplies": sorted(self.supplies),
            "residual_family": self.residual_family, "authority": self.authority,
            "observer_delta": list(self.observer_delta),
            "native_debt": self.native_debt, "cost": self.cost,
        }


@dataclass(frozen=True)
class Term:
    port: Port
    shape: str
    rule: str
    children: tuple["Term", ...] = ()
    guards: frozenset[str] = frozenset()
    guard_debt: frozenset[str] = frozenset()
    residual: Residual = Residual("none")
    authority: str = "proposal"
    observer_residual: tuple[int, ...] = ()
    boundary_defect: int = 0
    native_debt: int = 0
    complexity: int = 1
    occurrence: str = ""

    def packet(self):
        return {
            "port": self.port.packet(), "shape": self.shape, "rule": self.rule,
            "children": [child.packet() for child in self.children],
            "guards": sorted(self.guards), "guard_debt": sorted(self.guard_debt),
            "residual": self.residual.packet(), "authority": self.authority,
            "observer_residual": list(self.observer_residual),
            "boundary_defect": self.boundary_defect,
            "native_debt": self.native_debt, "complexity": self.complexity,
            "occurrence": self.occurrence,
        }


def terminal(port: Port, guards: Iterable[str] = (), *, name: str | None = None,
             authority: str = "native-exact") -> Term:
    label = name or port.sort
    return Term(port=port, shape="map", rule="Terminal", guards=frozenset(guards),
                authority=authority, complexity=0, occurrence=f"terminal:{label}")


def weakest_authority(values: Iterable[str]) -> str:
    values = tuple(values)
    return max(values, key=AUTHORITY_ORDER.__getitem__) if values else "native-exact"


def apply(production: Production, children: tuple[Term, ...], occurrence: str) -> Term:
    if len(children) != len(production.inputs):
        raise TypeError(f"{production.name}: arity {len(children)} != {len(production.inputs)}")
    for index, (child, expected) in enumerate(zip(children, production.inputs)):
        if child.port != expected:
            raise TypeError(
                f"{production.name}: input {index} port {child.port} != {expected}")
    available = frozenset().union(*(child.guards for child in children))
    inherited_debt = frozenset().union(*(child.guard_debt for child in children))
    debt = inherited_debt | (production.requires - available)
    families = {child.residual.family for child in children if child.residual.family != "none"}
    if production.residual_family != "none":
        families.add(production.residual_family)
    if len(families) > 1:
        raise TypeError(f"{production.name}: incompatible residual families {sorted(families)}")
    family = next(iter(families), "none")
    payload = tuple(sorted({item for child in children for item in child.residual.payload}))
    if production.residual_family != "none":
        payload += (production.name,)
    width = max([len(child.observer_residual) for child in children] +
                [len(production.observer_delta)])
    observer = tuple(
        sum((child.observer_residual[index] if index < len(child.observer_residual) else 0)
            for child in children) +
        (production.observer_delta[index] if index < len(production.observer_delta) else 0)
        for index in range(width))
    return Term(
        port=production.output, shape=production.shape, rule=production.name,
        children=children, guards=available | production.supplies,
        guard_debt=debt, residual=Residual(family, payload),
        authority=weakest_authority(
            [production.authority] + [child.authority for child in children]),
        observer_residual=observer,
        boundary_defect=sum(child.boundary_defect for child in children),
        native_debt=production.native_debt + sum(child.native_debt for child in children),
        complexity=production.cost + sum(child.complexity for child in children),
        occurrence=occurrence,
    )


def validate_term(term: Term, registry: dict[str, Production]):
    errors = []
    if term.rule == "Terminal":
        return errors
    production = registry.get(term.rule)
    if production is None:
        return [f"unregistered rule {term.rule}"]
    for child in term.children:
        errors.extend(validate_term(child, registry))
    try:
        rebuilt = apply(production, term.children, term.occurrence)
    except (TypeError, ValueError) as error:
        errors.append(str(error)); return errors
    comparable = (
        "port", "shape", "rule", "guards", "guard_debt", "residual",
        "authority", "observer_residual", "boundary_defect", "native_debt",
        "complexity", "occurrence",
    )
    errors.extend(name for name in comparable if getattr(term, name) != getattr(rebuilt, name))
    return errors


def dominates(left: Term, right: Term) -> bool:
    """Pareto comparison, defined only in one packed semantic fibre."""
    if (left.port != right.port or left.shape != right.shape or
            left.residual.family != right.residual.family or
            len(left.observer_residual) != len(right.observer_residual)):
        return False
    weak = (
        left.guard_debt <= right.guard_debt and
        left.boundary_defect <= right.boundary_defect and
        all(abs(a) <= abs(b) for a, b in zip(left.observer_residual,
                                              right.observer_residual)) and
        left.native_debt <= right.native_debt and
        left.complexity <= right.complexity and
        AUTHORITY_ORDER[left.authority] <= AUTHORITY_ORDER[right.authority]
    )
    strict = (
        left.guard_debt < right.guard_debt or
        left.boundary_defect < right.boundary_defect or
        any(abs(a) < abs(b) for a, b in zip(left.observer_residual,
                                             right.observer_residual)) or
        left.native_debt < right.native_debt or
        left.complexity < right.complexity or
        AUTHORITY_ORDER[left.authority] < AUTHORITY_ORDER[right.authority]
    )
    return weak and strict


def pareto_front(terms: Iterable[Term]):
    terms = tuple(terms)
    return tuple(term for index, term in enumerate(terms)
                 if not any(other_index != index and dominates(other, term)
                            for other_index, other in enumerate(terms)))


def first_information_loss(term: Term):
    if term.guard_debt:
        return {"kind": "guard-debt", "value": sorted(term.guard_debt)[0]}
    if term.boundary_defect:
        return {"kind": "boundary-defect", "value": term.boundary_defect}
    if term.residual.family != "none":
        return {"kind": "residual", "value": term.residual.family}
    if term.native_debt:
        return {"kind": "native-realization", "value": term.native_debt}
    if any(term.observer_residual):
        return {"kind": "observer-residual", "value": list(term.observer_residual)}
    return None


def render(term: Term):
    if term.rule == "Terminal":
        return term.port.sort
    return f"{term.rule}(" + ",".join(render(child) for child in term.children) + ")"

