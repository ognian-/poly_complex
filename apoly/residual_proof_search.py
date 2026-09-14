#!/usr/bin/env python3
"""Residual-directed, typed proof-skeleton search.

Search makes constructors and missing obligations visible.  A returned
skeleton has no mathematical authority until its named external checkers
accept the relevant witnesses.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import heapq
import json
from typing import Callable, Iterable

from typed_interactions import FibreType


@dataclass(frozen=True)
class TypedGoal:
    sort: str
    fibre: FibreType
    homological_degree: int = 0
    source: str = "requested-output"


@dataclass(frozen=True)
class Constructor:
    name: str
    inputs: tuple[str, ...]
    output: str
    guards: tuple[str, ...] = ()
    constraints: tuple[tuple[str, str], ...] = ()
    evidence: str = ""
    authority: str = "heuristic-schema"
    residual: str = ""
    cost: int = 1

    @property
    def arity(self):
        return len(self.inputs)


@dataclass(frozen=True)
class ProofStep:
    constructor: str
    output: str
    inputs: tuple[str, ...]
    evidence: str
    authority: str


@dataclass(frozen=True)
class ProofSkeleton:
    goal: TypedGoal
    steps: tuple[ProofStep, ...]
    open_leaves: tuple[TypedGoal, ...]
    guard_debt: tuple[str, ...]
    residuals: tuple[str, ...]
    mode: str
    search_score: int
    authority: str = "candidate-visible-external-check-required"

    def digest(self):
        raw = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(raw.encode()).hexdigest()


@dataclass
class SearchReport:
    solutions: list[ProofSkeleton]
    partials: list[ProofSkeleton]
    rejections: list[dict]
    states_expanded: int
    states_generated: int
    shared_states: int
    budget: int
    mode: str


SIEVE_FIELDS = (
    ("homological", "homological_degree"),
    ("degree", "degree"),
    ("coefficient", "coefficient"),
    ("locality", "locality"),
    ("authority", "authority"),
    ("branch", "branch"),
    ("metric", "metric"),
)


class SearchEngine:
    def __init__(self, constructors: Iterable[Constructor], types: dict[str, TypedGoal],
                 available: Iterable[str] = ()):
        self.constructors = tuple(constructors)
        self.types = dict(types)
        self.available = set(available)
        self.by_output: dict[str, list[Constructor]] = {}
        for constructor in self.constructors:
            self.by_output.setdefault(constructor.output, []).append(constructor)

    def compatibility(self, constructor: Constructor, goal: TypedGoal):
        reasons = []
        for field_name, expected in constructor.constraints:
            actual = (goal.homological_degree if field_name == "homological_degree"
                      else getattr(goal.fibre, field_name))
            if str(actual) != str(expected):
                label = next((name for name, field in SIEVE_FIELDS if field == field_name), field_name)
                reasons.append({"sieve": label, "expected": str(expected), "actual": str(actual)})
        return reasons

    def search(self, goal: TypedGoal, assumptions=(), *, strict=True, mode="hybrid",
               budget=256, max_arity=8, keep=32):
        assumptions = set(assumptions)
        counter = 0
        # priority, insertion order, obligations, steps, debt, residuals
        queue = [(0, counter, (goal,), (), (), ())]
        solutions, partials, rejections = [], [], []
        visited = set()
        expanded = generated = shared = 0
        while queue and expanded < budget:
            _priority, _order, obligations, steps, debt, residuals = heapq.heappop(queue)
            expanded += 1
            unresolved = tuple(x for x in obligations if x.sort not in self.available)
            if not unresolved:
                solutions.append(ProofSkeleton(goal, steps, (), tuple(sorted(set(debt))), residuals,
                                               mode, len(steps) + len(set(debt))))
                if len(solutions) >= keep:
                    break
                continue
            current = unresolved[0]
            rest = list(obligations)
            rest.remove(current)
            options = self.by_output.get(current.sort, ())
            if not options:
                partials.append(ProofSkeleton(goal, steps, unresolved, tuple(sorted(set(debt))), residuals,
                                              mode, len(steps) + 10 * len(unresolved) + len(set(debt))))
                continue
            advanced = False
            for constructor in options:
                reasons = self.compatibility(constructor, current)
                if constructor.arity > max_arity:
                    reasons.append({"sieve": "arity", "expected": f"<={max_arity}",
                                    "actual": str(constructor.arity)})
                missing_guards = tuple(x for x in constructor.guards if x not in assumptions)
                if strict and missing_guards:
                    reasons.append({"sieve": "guard", "expected": "discharged",
                                    "actual": ",".join(missing_guards)})
                if reasons:
                    rejections.append({"constructor": constructor.name, "goal": current.sort,
                                       "reasons": reasons})
                    continue
                advanced = True
                inputs = tuple(self.types[x] for x in constructor.inputs)
                new_obligations = tuple(rest) + inputs
                new_debt = tuple(debt) + (() if strict else missing_guards)
                new_residuals = tuple(residuals) + ((constructor.residual,) if constructor.residual else ())
                step = ProofStep(constructor.name, constructor.output, constructor.inputs,
                                 constructor.evidence, constructor.authority)
                new_steps = tuple(steps) + (step,)
                key = (tuple(sorted(x.sort for x in new_obligations)), tuple(sorted(set(new_debt))))
                if mode in ("egraph", "hybrid") and key in visited:
                    shared += 1
                    continue
                if mode in ("egraph", "hybrid"):
                    visited.add(key)
                generated += 1
                counter += 1
                if mode == "hybrid":
                    residual_priority = sum(1 for x in new_obligations if x.sort.startswith("Residual"))
                    priority = len(new_steps) + 3 * len(new_debt) - residual_priority
                elif mode == "egraph":
                    priority = len(new_obligations) + len(new_steps)
                else:
                    priority = counter
                heapq.heappush(queue, (priority, counter, new_obligations, new_steps,
                                       new_debt, new_residuals))
            if not advanced and options:
                partials.append(ProofSkeleton(goal, steps, unresolved, tuple(sorted(set(debt))), residuals,
                                              mode, len(steps) + 10 * len(unresolved) + len(set(debt))))
        return SearchReport(solutions, partials, rejections, expanded, generated, shared, budget, mode)


class ExternalCheckers:
    def __init__(self):
        self.checkers: dict[str, Callable[[object], bool]] = {}

    def register(self, name: str, checker: Callable[[object], bool]):
        self.checkers[name] = checker

    def check(self, name: str, witness):
        if name not in self.checkers:
            return {"checker": name, "accepted": False, "reason": "checker-absent"}
        try:
            accepted = bool(self.checkers[name](witness))
        except Exception as error:
            return {"checker": name, "accepted": False, "reason": type(error).__name__}
        return {"checker": name, "accepted": accepted,
                "reason": "native-check-passed" if accepted else "native-check-failed"}


def fixture_types():
    def g(sort, carrier, degree="0", coefficient="Q", locality="global", authority="candidate",
          branch="none", metric="none", homological=0):
        return TypedGoal(sort, FibreType(carrier, coefficient=coefficient, degree=degree,
                         locality=locality, authority=authority, branch=branch, metric=metric), homological)
    rows = (
        g("AbsoluteHigherChowClass", "CH2(S,1)", "2", homological=1),
        g("ClosedBlochCycle", "z2(S,1)", "2", homological=1),
        g("RelativeChain", "relative divisors", "2", homological=1),
        g("AuxiliarySupport", "moving divisor", "1"),
        g("FaceCertificate", "cubical faces", "1"),
        g("DescentCertificate", "Cech descent", "1"),
        g("ParameterBoundary", "compactification boundary", "1"),
        g("FamilyCycleCompiler", "relative CH3 family", "3", branch="mu7-marked"),
        g("RelativeFermatCycle", "relative plane cycle", "3", branch="mu7-marked"),
        g("FixedFermatCycle", "Fermat rank-six packet", "3", authority="native-exact"),
        g("SmoothFamily", "degree-seven family", "3", branch="mu7-marked"),
        g("FlatLCIWitness", "relative LCI", "3"),
        g("BranchTransport", "mu7 torsor", "1", branch="mu7-marked"),
        g("MetricAlgebraicComparison", "common analytic cover", "1", metric="Fubini-Study"),
        g("ResiduePeriodCell", "Cech-deRham comparison", "1", metric="Fubini-Study"),
        g("CommonCover", "P1 analytic cover", "1", metric="Fubini-Study"),
        g("CechDeRhamData", "forms and overlaps", "1"),
        g("MetricMargin", "annular interval", "1", metric="Fubini-Study"),
        g("DistortionResidual", "metric distortion", "1", metric="Euclidean"),
        g("WrongIntegralCycle", "integral lattice", "3", coefficient="Z"),
        g("WrongDegreeCycle", "cycle", "4"),
        g("WrongLocalCycle", "cycle", "3", locality="germ"),
    )
    return {x.sort: x for x in rows}


def fixture_constructors():
    return (
        Constructor("HigherChowFromBloch", ("ClosedBlochCycle", "FaceCertificate", "DescentCertificate"),
                    "AbsoluteHigherChowClass", ("all-faces-admissible", "descent-closed"),
                    (("degree", "2"), ("coefficient", "Q"), ("homological_degree", "1")),
                    "native Bloch checker", "native-check-required"),
        Constructor("CloseMixedSupport", ("RelativeChain", "AuxiliarySupport", "ParameterBoundary"),
                    "ClosedBlochCycle", ("componentwise-boundary-zero",),
                    (("degree", "2"),), "Gersten boundary checker", residual="parameter-boundary"),
        Constructor("CloseSingleSupport", ("RelativeChain",), "ClosedBlochCycle",
                    ("single-support-boundary-zero",), (("degree", "2"),), "hostile control"),
        Constructor("TransportRelativeFermat", ("RelativeFermatCycle", "BranchTransport"),
                    "FamilyCycleCompiler", ("horizontal-cycle-class",),
                    (("degree", "3"), ("branch", "mu7-marked")), "relative cycle-class comparison"),
        Constructor("BuildRelativeFermat", ("FixedFermatCycle", "SmoothFamily", "FlatLCIWitness"),
                    "RelativeFermatCycle", ("matching-compatible", "flat-LCI"),
                    (("degree", "3"),), "family native checker", residual="nonmatching-packets"),
        Constructor("CompareResiduePeriod", ("CommonCover", "CechDeRhamData", "MetricMargin"),
                    "MetricAlgebraicComparison", ("normalized-period", "restriction-chain-map"),
                    (("degree", "1"), ("metric", "Fubini-Study")), "residue-period checker"),
        Constructor("MetricNearMatch", ("CommonCover", "DistortionResidual"),
                    "MetricAlgebraicComparison", ("identify-metrics",),
                    (("degree", "1"), ("metric", "Fubini-Study")), "relaxed metric candidate",
                    residual="metric-choice"),
        Constructor("CompareResiduePeriodAlternate", ("CommonCover", "CechDeRhamData", "MetricMargin"),
                    "MetricAlgebraicComparison", ("normalized-period", "restriction-chain-map"),
                    (("degree", "1"), ("metric", "Fubini-Study")), "alternate residue presentation"),
        Constructor("FourChartComparison", ("CommonCover", "CechDeRhamData", "MetricMargin", "FaceCertificate"),
                    "MetricAlgebraicComparison", ("four-chart-compatible",),
                    (("degree", "1"), ("metric", "Fubini-Study")), "four-input chart fixture"),
        Constructor("WrongCoefficientBridge", ("WrongIntegralCycle",), "FamilyCycleCompiler", (),
                    (("coefficient", "Z"),), "negative control"),
        Constructor("WrongDegreeBridge", ("WrongDegreeCycle",), "FamilyCycleCompiler", (),
                    (("degree", "4"),), "negative control"),
        Constructor("WrongLocalityBridge", ("WrongLocalCycle",), "FamilyCycleCompiler", (),
                    (("locality", "germ"),), "negative control"),
        Constructor("WrongAuthorityBridge", ("FixedFermatCycle",), "FamilyCycleCompiler", (),
                    (("authority", "theorem"),), "negative control"),
        Constructor("WrongHomologicalBridge", ("RelativeChain",), "AbsoluteHigherChowClass", (),
                    (("homological_degree", "0"),), "negative control"),
        Constructor("WrongBranchBridge", ("FixedFermatCycle",), "FamilyCycleCompiler", (),
                    (("branch", "principal-log"),), "negative control"),
        Constructor("WrongMetricBridge", ("CommonCover",), "MetricAlgebraicComparison", (),
                    (("metric", "Euclidean"),), "negative control"),
        Constructor("ArityNineBridge", tuple("CommonCover" for _ in range(9)),
                    "MetricAlgebraicComparison", (), (("degree", "1"),), "arity control"),
    )


__all__ = ["TypedGoal", "Constructor", "ProofStep", "ProofSkeleton", "SearchReport",
           "SearchEngine", "ExternalCheckers", "fixture_types", "fixture_constructors", "SIEVE_FIELDS"]
