#!/usr/bin/env python3
"""Native Theory 164 operator clients.

The occurrence client is the (non-augmented) mapping cone of the proved
occurrence-to-exponent order-complex chain map.  The Chow client is the
oriented incidence nerve of an effective finite cycle together with an
optional normalization lift.  Neither is a renamed synthetic path fixture.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from typing import Iterable

from adaptive_operator_chart import (
    ChartCell, OperatorChart, ObserverSpec, SignedBoundary,
    TypedObserverRegistry,
)
from theory163_chow import ZeroCycle
from theory163_mobius import (
    boolean_flags, exponent_chart, exponent_flags, occurrence_colours,
    pi_flag,
)


def _mask_text(mask: int, width: int) -> str:
    return format(mask, f"0{width}b")


def _state_text(state) -> str:
    return "_".join(map(str, state))


def _target_id(flag) -> str:
    return "T[" + ";".join(_state_text(state) for state in flag) + "]"


def _source_id(flag, width: int) -> str:
    return "S[" + ";".join(_mask_text(mask, width) for mask in flag) + "]"


def _flag_weight_target(flag, primes) -> int:
    state = flag[-1]
    return sum(p * a for p, a in zip(primes, state))


def _flag_weight_source(flag, primes, exponents) -> int:
    colours = occurrence_colours(tuple(exponents))
    mask = flag[-1]
    return sum(primes[colour] for position, colour in enumerate(colours)
               if mask >> position & 1)


def occurrence_mapping_cone_chart(n: int, *, refined: bool) -> OperatorChart:
    """Build Cone(pi_*) directly from the two native order complexes."""
    primes, exponents = exponent_chart(n)
    width = sum(exponents)
    target_flags = exponent_flags(exponents)
    source_flags = boolean_flags(width)
    cells: list[ChartCell] = []

    for flag in target_flags:
        degree = len(flag) - 1
        boundary = None
        if degree:
            boundary = SignedBoundary.make({
                _target_id(flag[:i] + flag[i + 1:]): (-1) ** i
                for i in range(len(flag))
            }, verified=True, authority="native-exponent-order-complex")
        weight = _flag_weight_target(flag, primes) if refined else 1
        cells.append(ChartCell(
            _target_id(flag), degree,
            structural_incidence=tuple(target for target, _ in boundary.coefficients)
            if boundary else (),
            boundary=boundary,
            address="divisor:" + _state_text(flag[-1]),
            weight=Q(weight),
            gradings=(("valuation", _flag_weight_target(flag, primes)),
                      ("rank", sum(flag[-1]))),
            features=("native-exponent-simplex", "mapping-cone-target"),
        ))

    for flag in source_flags:
        degree = len(flag)  # the occurrence complex is shifted by one in Cone(pi)
        coefficients = {_target_id(pi_flag(flag, exponents)): Q(1)}
        if len(flag) > 1:
            for i in range(len(flag)):
                face = flag[:i] + flag[i + 1:]
                sid = _source_id(face, width)
                coefficients[sid] = coefficients.get(sid, Q(0)) - Q((-1) ** i)
        boundary = SignedBoundary.make(
            coefficients, verified=True,
            authority="native-mapping-cone-of-occurrence-orbit-map",
        )
        weight = _flag_weight_source(flag, primes, exponents) if refined else 1
        cells.append(ChartCell(
            _source_id(flag, width), degree,
            structural_incidence=tuple(target for target, _ in boundary.coefficients),
            boundary=boundary,
            address="occurrence:" + _mask_text(flag[-1], width),
            weight=Q(weight),
            gradings=(("valuation", _flag_weight_source(flag, primes, exponents)),
                      ("rank", flag[-1].bit_count())),
            features=("native-occurrence-simplex", "mapping-cone-source-shift"),
        ))

    return OperatorChart(
        f"occurrence-{n}", tuple(cells),
        "native Cone(pi_*) from theory163_mobius.boolean_flags/exponent_flags",
        tuple(sorted({
            "integer": str(n), "primes": repr(primes), "exponents": repr(exponents),
            "refined_prime_weights": str(refined).lower(),
            "authority": "native-exact-finite-chain-model",
        }.items())),
    )


def chow_cycle_chart(name: str, cycle: ZeroCycle, *, branch: str = "main",
                     refined_weights: bool, reveal_address: bool,
                     include_branch_lift: bool = False) -> OperatorChart:
    """Build the native finite support/normalization incidence nerve."""
    root = f"{name}:cycle"
    cells: list[ChartCell] = [ChartCell(
        root, 0, address="cycle-root",
        gradings=(("degree", cycle.degree),),
        features=("native-effective-zero-cycle",),
    )]
    for label, multiplicity in cycle.counts:
        vertex = f"{name}:support:{label}"
        edge = f"{name}:incidence:{label}"
        cells.append(ChartCell(
            vertex, 0, address=f"support:{label}",
            gradings=(("degree", cycle.degree), ("multiplicity", multiplicity)),
            features=("cycle-support",),
        ))
        boundary = SignedBoundary.make(
            {root: -1, vertex: 1}, verified=True,
            authority="native-oriented-cycle-support-incidence",
        )
        cells.append(ChartCell(
            edge, 1, structural_incidence=(root, vertex), boundary=boundary,
            address=f"support-incidence:{label}",
            weight=Q(multiplicity if refined_weights else multiplicity, cycle.degree)
            if not refined_weights else Q(multiplicity),
            gradings=(("degree", cycle.degree), ("multiplicity", multiplicity)),
            features=("normalized-cycle-mass" if not refined_weights else
                      "absolute-cycle-multiplicity",),
        ))

    degree_vertex = f"{name}:degree"
    degree_edge = f"{name}:degree-incidence"
    cells.append(ChartCell(
        degree_vertex, 0, address="external-degree-grade",
        gradings=(("degree", cycle.degree),), features=("external-degree",),
    ))
    cells.append(ChartCell(
        degree_edge, 1, structural_incidence=(root, degree_vertex),
        boundary=SignedBoundary.make(
            {root: -1, degree_vertex: 1}, verified=True,
            authority="native-external-degree-incidence"),
        address="degree-incidence", weight=Q(cycle.degree if refined_weights else 1),
        gradings=(("degree", cycle.degree),), features=("external-degree",),
    ))

    if include_branch_lift:
        lift = f"{name}:normalization-lift"
        edge = f"{name}:normalization-incidence"
        visible = f"normalization:{branch}" if reveal_address else "normalization:redacted"
        cells.append(ChartCell(
            lift, 0, address=visible, gradings=(("degree", cycle.degree),),
            features=("normalization-lift", "branch-address-retained"),
        ))
        cells.append(ChartCell(
            edge, 1, structural_incidence=(root, lift),
            boundary=SignedBoundary.make(
                {root: -1, lift: 1}, verified=True,
                authority="native-oriented-normalization-incidence"),
            address=visible, weight=Q(cycle.degree if refined_weights else 1),
            gradings=(("degree", cycle.degree),),
            features=("normalization-incidence",),
        ))

    return OperatorChart(
        name, tuple(cells), "native finite cycle/normalization incidence nerve",
        tuple(sorted({
            "cycle": repr(cycle.counts), "degree": str(cycle.degree),
            "branch": branch, "address_visible": str(reveal_address).lower(),
            "weight_channel": "absolute" if refined_weights else "normalized",
            "authority": "native-exact-finite-client",
        }.items())),
    )


def address_observer(chart: OperatorChart, hypothetical=False):
    return {
        "addresses_by_degree": [
            sorted(cell.address for cell in chart.cells_at(degree))
            for degree in range(chart.max_degree + 1)
        ],
        "redacted": sum("redacted" in cell.address for cell in chart.cells),
        "authority": "declared-native-address-channel",
    }


def chow_registry() -> TypedObserverRegistry:
    defaults = list(TypedObserverRegistry.DEFAULTS)
    defaults.append(ObserverSpec(
        "branch-address", 4, 4, ("addresses",), "v1", address_observer))
    # Put the genuinely defined address channel before the optional isotype
    # channel; the latter remains unavailable on these nonrepresentation charts.
    shifted = []
    for spec in defaults:
        if spec.name == "isotypic":
            shifted.append(ObserverSpec(spec.name, 5, spec.cost, spec.requirements,
                                        spec.version, spec.runner))
        elif spec.name == "moment":
            shifted.append(ObserverSpec(spec.name, 6, spec.cost, spec.requirements,
                                        spec.version, spec.runner))
        else:
            shifted.append(spec)
    return TypedObserverRegistry(shifted)


def _has_feature(overlay: Iterable[dict], feature: str) -> bool:
    return any(feature in row.get("features", ()) for row in overlay)


def _overlay(identifier: str, feature: str, receiver: str, round_number: int,
             residual: str):
    return {
        "id": identifier, "collection": "nodes", "name": identifier.replace("-", " "),
        "lineage": "theory164-native-diagnostic",
        "features": [feature, "collision-driven-refinement", "native-client"],
        "fiber": {"carrier": "operator-refinement-request", "coefficient": "Q",
                  "authority": "proposal-only", "quantifier": "finite",
                  "receiver": receiver, "address": "retained"},
        "status": "temporary-diagnostic-candidate", "residual": residual,
        "visible_after_round": round_number + 1,
    }


@dataclass(frozen=True)
class OccurrenceMobiusClient:
    name: str = "native-occurrence-Mobius-mapping-cone-client"

    def charts(self, _search_result, overlay):
        refined = _has_feature(overlay, "reveal-native-occurrence-weights")
        return {f"occurrence-{n}": occurrence_mapping_cone_chart(n, refined=refined)
                for n in (12, 18)}

    def refinement_overlay(self, observer, collisions, round_number):
        if collisions and observer == "hodge":
            return (_overlay(
                "adaptive-request-native-occurrence-weights",
                "reveal-native-occurrence-weights", "prime-weighted-mapping-cone",
                round_number, "unweighted coordinate-swap collision persists"),)
        if not collisions and observer == "weighted":
            return (_overlay(
                "adaptive-native-occurrence-separation", "native-weighted-separation",
                "prime-weighted-mapping-cone", round_number,
                "diagnostic separation; semantic use still requires reconstruction"),)
        return ()


@dataclass(frozen=True)
class ChowDegreeClient:
    name: str = "native-Chow-Wasserstein-degree-client"

    def charts(self, _search_result, overlay):
        refined = _has_feature(overlay, "reveal-native-Chow-multiplicity")
        base = ZeroCycle.from_dict({"p": 1, "q": 1})
        return {
            "chow-degree-2": chow_cycle_chart(
                "chow-degree-2", base, refined_weights=refined,
                reveal_address=False),
            "chow-degree-4": chow_cycle_chart(
                "chow-degree-4", base.scale(2), refined_weights=refined,
                reveal_address=False),
        }

    def refinement_overlay(self, observer, collisions, round_number):
        if collisions and observer == "hodge":
            return (_overlay(
                "adaptive-request-native-Chow-multiplicity",
                "reveal-native-Chow-multiplicity", "absolute-cycle-degree",
                round_number, "normalized cycle measure erases common scale"),)
        if not collisions and observer == "weighted":
            return (_overlay(
                "adaptive-native-Chow-degree-separation", "native-degree-separation",
                "absolute-cycle-degree", round_number,
                "degree separation is finite-client evidence"),)
        return ()


@dataclass(frozen=True)
class ChowBranchClient:
    name: str = "native-branch-aware-Chow-Wasserstein-client"

    def charts(self, _search_result, overlay):
        reveal = _has_feature(overlay, "reveal-native-Chow-branch-address")
        cycle = ZeroCycle.from_dict({"quartic-cycle": 4})
        addresses = ("p1+p2", "p1+p3", "p2+p3")
        return {
            f"chow-branch-{address}": chow_cycle_chart(
                f"chow-branch-{address}", cycle, branch=address,
                # Absolute degree is already known and identical on all three
                # branches.  This makes the weighted observer available while
                # preserving the genuine branch collision it is meant to test.
                refined_weights=True, reveal_address=reveal,
                include_branch_lift=True)
            for address in addresses
        }

    def refinement_overlay(self, observer, collisions, round_number):
        if collisions and observer == "weighted":
            return (_overlay(
                "adaptive-request-native-Chow-branch-address",
                "reveal-native-Chow-branch-address", "normalization-branch",
                round_number, "measure and weighted incidence retain the branch collision"),)
        if not collisions and observer == "branch-address":
            return (_overlay(
                "adaptive-native-Chow-branch-separation", "native-branch-separation",
                "normalization-branch", round_number,
                "branch visibility is not a global Chow equivalence"),)
        return ()


__all__ = [
    "occurrence_mapping_cone_chart", "chow_cycle_chart", "address_observer",
    "chow_registry", "OccurrenceMobiusClient", "ChowDegreeClient",
    "ChowBranchClient",
]
