#!/usr/bin/env python3
"""A small executable calculus of typed interactions for Theory 149.

The module supplies syntax and safety checks.  Mathematical authority belongs
to the witness attached to an application, never to registry membership.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from fractions import Fraction
from math import gcd
from typing import Callable, Iterable


@dataclass(frozen=True)
class FibreType:
    carrier: str
    coefficient: str = "Z"
    degree: str = "0"
    branch: str = "none"
    orientation: str = "unspecified"
    marking: str = "unmarked"
    locality: str = "global"
    analytic_domain: str = "not-applicable"
    metric: str = "none"
    scale: str = "native"
    approximation: str = "exact"
    authority: str = "candidate"
    quantifier: str = "finite-fixture"


@dataclass(frozen=True)
class Port:
    name: str
    sort: str
    fibre: FibreType


@dataclass(frozen=True)
class Residual:
    kind: str
    carrier: str
    witness: str
    obligations: tuple[str, ...] = ()
    zero_means: str = "comparison is exact"


@dataclass(frozen=True)
class InteractionRule:
    name: str
    input_sorts: tuple[str, ...]
    output_sort: str
    preserves: tuple[str, ...]
    guards: tuple[str, ...]
    authority_effect: str
    residual_effect: str
    arity: int = field(init=False)

    def __post_init__(self):
        object.__setattr__(self, "arity", len(self.input_sorts))


@dataclass(frozen=True)
class Application:
    rule: str
    inputs: tuple[Port, ...]
    output: Port
    witness: str
    discharged: tuple[str, ...]
    guard_debt: tuple[str, ...]
    residuals: tuple[Residual, ...]


@dataclass(frozen=True)
class RuleRelation:
    relation: str
    left: str
    right: str
    witness: str
    residual: Residual | None = None


FIBRE_FIELDS = tuple(FibreType.__dataclass_fields__)
RELATIONS = ("commutes-with", "requires", "obstructs", "creates-residual")


class InteractionCalculus:
    def __init__(self):
        self.rules: dict[str, InteractionRule] = {}
        self.relations: list[RuleRelation] = []

    def register(self, rule: InteractionRule):
        if rule.name in self.rules:
            raise ValueError(f"duplicate rule {rule.name}")
        self.rules[rule.name] = rule
        return rule

    def relate(self, relation: RuleRelation):
        if relation.relation not in RELATIONS:
            raise ValueError(relation.relation)
        if relation.left not in self.rules or relation.right not in self.rules:
            raise KeyError("relation endpoint")
        self.relations.append(relation)
        return relation

    def apply(self, name: str, inputs: Iterable[Port], output: Port, *, witness: str,
              discharged: Iterable[str] = (), residuals: Iterable[Residual] = ()):
        rule = self.rules[name]
        inputs = tuple(inputs)
        discharged = tuple(discharged)
        residuals = tuple(residuals)
        if tuple(x.sort for x in inputs) != rule.input_sorts:
            raise TypeError("input-sort mismatch")
        if output.sort != rule.output_sort:
            raise TypeError("output-sort mismatch")
        debt = tuple(g for g in rule.guards if g not in discharged)
        baseline = inputs[0].fibre if inputs else output.fibre
        for field_name in rule.preserves:
            if field_name not in FIBRE_FIELDS:
                raise ValueError(f"unknown fibre field {field_name}")
            if getattr(output.fibre, field_name) != getattr(baseline, field_name):
                raise ValueError(f"unwitnessed {field_name} change")
        return Application(name, inputs, output, witness, discharged, debt, residuals)


def rule(name, inputs, output, guards=(), residual="none", preserves=FIBRE_FIELDS):
    return InteractionRule(name, tuple(inputs), output, tuple(preserves), tuple(guards),
                           "inherits witness authority", residual)


def standard_calculus():
    calc = InteractionCalculus()
    definitions = (
        rule("Totalize", ("Bicomplex",), "Complex", ("anticommuting-sign",)),
        rule("Boundary", ("OrientedCell",), "Chain", ("orientation",)),
        rule("Refine", ("Complex",), "RefinedComplex", ("comparison-map",)),
        rule("Coarsen", ("RefinedComplex",), "Complex", ("retraction-or-residual",), "may-create-residual"),
        rule("ResidualTransport", ("Residual", "ComparisonMap"), "Residual", ("naturality-square",)),
        rule("Localize", ("Module", "MultiplicativeSet"), "LocalizedModule", ("denominators-nonzero",)),
        rule("Descent", ("LocalData", "Cocycle"), "GlobalObject", ("pair-overlap", "triple-cocycle")),
        rule("BaseChange", ("Family", "BaseMap"), "Family", ("cartesian-square", "flatness-or-derived-data")),
        rule("BoundaryRelift", ("RelativeChain", "BoundaryWitness"), "RelativeChain", ("typed-support",), "creates-boundary-residual"),
        rule("Receiver", ("Cycle", "TestClass"), "Response", ("proper-intersection", "orientation")),
        rule("MetricPropagate", ("MetricObject", "Map"), "MetricObject", ("Lipschitz-bound",), "creates-distortion-residual"),
        rule("IntervalPropagate", ("IntervalObject", "Map"), "IntervalObject", ("directed-rounding",), "creates-width-residual"),
        rule("Saturate", ("RationalLattice",), "IntegralLattice", ("Smith-data",), "creates-index-residual"),
        rule("Materialize", ("VirtualFamily", "DemandRegion"), "FiniteComplex", ("finite-demand",)),
        rule("Fold", ("FiniteComplex", "Equivalence"), "FoldedComplex", ("multiplicity-or-transfer",), "may-create-fold-residual"),
    )
    for item in definitions:
        calc.register(item)
    calc.relate(RuleRelation("commutes-with", "Totalize", "Refine", "signed chain-map square"))
    calc.relate(RuleRelation("commutes-with", "BaseChange", "Receiver", "projection-formula square"))
    calc.relate(RuleRelation("requires", "Descent", "Localize", "localized overlap data"))
    calc.relate(RuleRelation("requires", "Saturate", "Receiver", "integral pairing data"))
    calc.relate(RuleRelation("obstructs", "BoundaryRelift", "Receiver", "nonzero boundary has no absolute receiver"))
    calc.relate(RuleRelation("creates-residual", "MetricPropagate", "Fold", "quotient distortion retained",
                             Residual("distortion", "metric quotient", "Lipschitz comparison")))
    return calc


def total_square(a: int, signed=True):
    """The commuting 1x1 bicomplex h=2, v=3."""
    x, y = 2 * a, 3 * a
    return 3 * x - 2 * y if signed else 3 * x + 2 * y


def triangle_boundary_square():
    # [012] -> [12]-[02]+[01] -> (2-1)-(2-0)+(1-0)
    coefficients = {0: 0, 1: 0, 2: 0}
    for edge, sign in (((1, 2), 1), ((0, 2), -1), ((0, 1), 1)):
        coefficients[edge[1]] += sign
        coefficients[edge[0]] -= sign
    return coefficients


def refine_edge(value: Fraction):
    return (value / 2, value / 2)


def coarsen_edge(parts):
    return sum(parts, Fraction(0))


def cech_line_fixture():
    transitions = {(0, 1): Fraction(2), (1, 2): Fraction(3), (0, 2): Fraction(6)}
    sections = {0: Fraction(6), 1: Fraction(3), 2: Fraction(1)}
    pairwise = all(sections[i] == g * sections[j] for (i, j), g in transitions.items())
    triple = transitions[0, 1] * transitions[1, 2] == transitions[0, 2]
    return {"transitions": transitions, "sections": sections, "pairwise": pairwise, "triple": triple,
            "global_parameter": sections[2] if pairwise and triple else None}


def specialize_family(t: Fraction, x: Fraction):
    return t * x + x * x


def divisor(vector):
    return tuple(vector)


def relift_boundaries():
    first = divisor((1, -1))
    second = divisor((-1, 1))
    return first, second, tuple(a + b for a, b in zip(first, second))


def receiver(matrix, cycle, test):
    return sum(cycle[i] * matrix[i][j] * test[j]
               for i in range(len(cycle)) for j in range(len(test)))


def interval_multiply(left, right):
    products = [a * b for a in left for b in right]
    return min(products), max(products)


def smith_2x2(matrix):
    entries = [abs(x) for row in matrix for x in row]
    d1 = 0
    for x in entries:
        d1 = gcd(d1, x)
    determinant = abs(matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])
    if determinant == 0:
        return (d1, 0), 1 if d1 else 0, 0
    return (d1, determinant // d1), 2, determinant


def materialize_sum(start: int, stop: int):
    return tuple(range(start, stop))


def multiplicity_fold(values, key: Callable[[int], int]):
    folded = {}
    for value in values:
        label = key(value)
        count, total = folded.get(label, (0, 0))
        folded[label] = (count + 1, total + value)
    return folded


__all__ = [
    "FibreType", "Port", "Residual", "InteractionRule", "Application", "RuleRelation",
    "InteractionCalculus", "RELATIONS", "standard_calculus", "total_square",
    "triangle_boundary_square", "refine_edge", "coarsen_edge", "cech_line_fixture",
    "specialize_family", "relift_boundaries", "receiver", "interval_multiply", "smith_2x2",
    "materialize_sum", "multiplicity_fold", "replace",
]
