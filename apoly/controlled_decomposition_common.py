"""Finite witnesses for the controlled-decomposition campaign.

The routines in this file check combinatorial interfaces.  They deliberately
do not decide classical shrinkability of a topological decomposition.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Hashable, Iterable, Mapping


@dataclass(frozen=True)
class FiniteFold:
    domain: tuple[Hashable, ...]
    codomain: tuple[Hashable, ...]
    image: tuple[Hashable, ...]

    def valid(self) -> bool:
        return (
            len(self.domain) == len(self.image)
            and len(set(self.domain)) == len(self.domain)
            and set(self.image) == set(self.codomain)
        )

    def fibres(self) -> tuple[tuple[Hashable, ...], ...]:
        return tuple(
            tuple(x for x, y0 in zip(self.domain, self.image) if y0 == y)
            for y in self.codomain
        )

    def partition(self) -> bool:
        fibres = self.fibres()
        flat = tuple(x for fibre in fibres for x in fibre)
        return set(flat) == set(self.domain) and len(flat) == len(set(flat))

    def relative_residual(self) -> tuple[tuple[Hashable, tuple[Hashable, ...]], ...]:
        """Record precisely what the quotient forgets at each target point."""
        return tuple(zip(self.codomain, self.fibres()))


@dataclass(frozen=True)
class TopologicalGuard:
    compact_domain: bool
    hausdorff_domain: bool
    hausdorff_codomain: bool
    continuous: bool
    surjective: bool
    proper: bool
    complete_metric_scope: bool
    compact_fibres: bool
    upper_semicontinuous: bool

    def quotient_to_usc_ready(self) -> bool:
        return all((
            self.compact_domain,
            self.hausdorff_domain,
            self.hausdorff_codomain,
            self.continuous,
            self.surjective,
            self.compact_fibres,
            self.upper_semicontinuous,
        ))

    def bing_comparison_ready(self) -> bool:
        return all((
            self.quotient_to_usc_ready(),
            self.proper,
            self.complete_metric_scope,
        ))


def quotient_factorization(
    fold: FiniteFold,
    source_value: Mapping[Hashable, Hashable],
) -> tuple[bool, dict[Hashable, Hashable]]:
    """Test whether a finite observer factors through a fold."""
    target: dict[Hashable, Hashable] = {}
    for y, fibre in zip(fold.codomain, fold.fibres()):
        values = {source_value[x] for x in fibre}
        if len(values) != 1:
            return False, {}
        target[y] = values.pop()
    return True, target


def saturated_preimage(fold: FiniteFold, target_subset: Iterable[Hashable]):
    allowed = set(target_subset)
    return tuple(x for x, y in zip(fold.domain, fold.image) if y in allowed)


def max_diameter(points: Iterable[Fraction]) -> Fraction:
    points = tuple(points)
    return max(points) - min(points) if points else Fraction(0)
