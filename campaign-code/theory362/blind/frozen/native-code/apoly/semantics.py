"""Exact semantic status of local moves and paths.

The project uses the source-minus-target defect

``D(e : K -> L) = Phi(K) - Phi(L)``.

There are three genuinely different notions that earlier work logs sometimes
conflated:

* an edge is *edgewise sound* when ``D(e) = 0``;
* an edge is *quotient sound* modulo an ideal when its normal form is zero;
* a path is *balanced-debt* when its individual edges may be unsound but the
  accumulated defect returns to zero at the endpoint.

The last item is a property of a path, not of an individual move.  This module
keeps that typing explicit and supplies the exact checks used from work 39 on.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Callable, Iterable

import sympy as sp

__all__ = [
    "EdgeSemantics",
    "PathSemantics",
    "PathAssessment",
    "classify_edge",
    "assess_path",
    "debt_profile",
]


class EdgeSemantics(str, Enum):
    """Semantic status of one directed move."""

    EDGEWISE_SOUND = "edgewise-sound"
    QUOTIENT_SOUND = "quotient-sound"
    DEBT_INCURRING = "debt-incurring"


class PathSemantics(str, Enum):
    """Semantic status of a composable defect sequence."""

    EDGEWISE_SOUND = "edgewise-sound"
    QUOTIENT_SOUND = "quotient-sound"
    BALANCED_DEBT = "balanced-debt"
    UNBALANCED = "unbalanced"


@dataclass(frozen=True)
class PathAssessment:
    """Exact classification and accumulated debt of a path."""

    semantics: PathSemantics
    profile: tuple[sp.Expr, ...]

    @property
    def final_debt(self) -> sp.Expr:
        return self.profile[-1]


def _normal(expr) -> sp.Expr:
    return sp.expand(sp.sympify(expr))


def classify_edge(
    defect,
    *,
    quotient_normal_form: Callable[[sp.Expr], object] | None = None,
) -> EdgeSemantics:
    """Classify one defect exactly.

    ``quotient_normal_form`` is an ideal-reduction oracle: it must return zero
    precisely for expressions in the chosen ideal.  No quotient is inferred
    when the oracle is absent.
    """

    defect = _normal(defect)
    if defect == 0:
        return EdgeSemantics.EDGEWISE_SOUND
    if quotient_normal_form is not None:
        reduced = _normal(quotient_normal_form(defect))
        if reduced == 0:
            return EdgeSemantics.QUOTIENT_SOUND
    return EdgeSemantics.DEBT_INCURRING


def debt_profile(defects: Iterable[object]) -> tuple[sp.Expr, ...]:
    """Return ``(0, D_1, D_1+D_2, ...)`` for a directed path."""

    total = sp.Integer(0)
    out = [total]
    for defect in defects:
        total = _normal(total + _normal(defect))
        out.append(total)
    return tuple(out)


def assess_path(
    defects: Iterable[object],
    *,
    quotient_normal_form: Callable[[sp.Expr], object] | None = None,
) -> PathAssessment:
    """Classify a path without turning telescoping into edgewise soundness.

    Exact soundness is checked first, quotient soundness second, and balanced
    debt only third.  A path with nonzero final debt is ``UNBALANCED``.
    """

    ds = tuple(_normal(d) for d in defects)
    statuses = tuple(
        classify_edge(d, quotient_normal_form=quotient_normal_form) for d in ds
    )
    profile = debt_profile(ds)

    if all(s is EdgeSemantics.EDGEWISE_SOUND for s in statuses):
        kind = PathSemantics.EDGEWISE_SOUND
    elif quotient_normal_form is not None and all(
        s in (EdgeSemantics.EDGEWISE_SOUND, EdgeSemantics.QUOTIENT_SOUND)
        for s in statuses
    ):
        kind = PathSemantics.QUOTIENT_SOUND
    elif profile[-1] == 0:
        kind = PathSemantics.BALANCED_DEBT
    else:
        kind = PathSemantics.UNBALANCED
    return PathAssessment(kind, profile)
