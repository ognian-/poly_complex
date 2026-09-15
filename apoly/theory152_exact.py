#!/usr/bin/env python3
"""Exact finite algebra used by Theory 152.

The module deliberately implements only the rank-one calculations that the
campaign proves natively.  Geometric/categorical theorems remain sourced.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product


Poly = dict[tuple[int, ...], Fraction]


def clean(p: Poly) -> Poly:
    return {m: Fraction(c) for m, c in p.items() if c}


def add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, Fraction(0)) + c
    return clean(out)


def scale(c, a: Poly) -> Poly:
    return clean({m: Fraction(c) * v for m, v in a.items()})


def mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb))
            out[m] = out.get(m, Fraction(0)) + ca * cb
    return clean(out)


def pow_poly(a: Poly, n: int) -> Poly:
    if n < 0:
        raise ValueError("negative polynomial power")
    one = {(0,) * len(next(iter(a))): Fraction(1)}
    out = one
    base = a
    while n:
        if n & 1:
            out = mul(out, base)
        base = mul(base, base)
        n //= 2
    return out


def laurent_character_sl2(n: int) -> Poly:
    """Character of the SL2 irrep of highest weight n."""
    if n < 0:
        raise ValueError(n)
    return {(n - 2 * i,): Fraction(1) for i in range(n + 1)}


def laurent_character_pgl2(n: int) -> Poly:
    """Character of the PGL2 irrep indexed by n (SL2 weight 2n)."""
    return laurent_character_sl2(2 * n)


def character_gl2(a: int, b: int) -> Poly:
    """Character det^b Sym^(a-b) of dual GL2, with a >= b."""
    if a < b:
        raise ValueError((a, b))
    return {(a - i, b + i): Fraction(1) for i in range(a - b + 1)}


def cg_sl2(a: int, b: int) -> list[int]:
    return list(range(a + b, abs(a - b) - 1, -2))


def cg_pgl2(a: int, b: int) -> list[int]:
    """PGL2 tensor law in the index with highest SL2 weight 2n."""
    return list(range(a + b, abs(a - b) - 1, -1))


def cg_gl2(a: tuple[int, int], b: tuple[int, int]) -> list[tuple[int, int]]:
    """Rank-two Littlewood--Richardson law for two dominant weights."""
    a1, a2 = a
    b1, b2 = b
    if a1 < a2 or b1 < b2:
        raise ValueError((a, b))
    return [(a1 + b1 - i, a2 + b2 + i)
            for i in range(min(a1 - a2, b1 - b2) + 1)]


def sum_characters(chars: list[Poly]) -> Poly:
    out: Poly = {}
    for c in chars:
        out = add(out, c)
    return out


@dataclass(frozen=True)
class A1RootDatum:
    geometric_group: str
    dual_group: str
    coweight_coordinate: str
    coroot_step: int
    component_modulus: int | None
    dimension_scale: int
    dual_highest_weight_scale: int

    def component(self, n: int) -> int:
        return 0 if self.component_modulus is None else n % self.component_modulus

    def closure_contains(self, upper: int, lower: int) -> bool:
        return (upper >= lower >= 0 and
                (upper - lower) % self.coroot_step == 0)

    def dimension(self, n: int) -> int:
        return self.dimension_scale * n

    def dual_dimension(self, n: int) -> int:
        return self.dual_highest_weight_scale * n + 1


PGL2_DATUM = A1RootDatum(
    "PGL2", "SL2", "n omega^vee", 2, 2, 1, 1,
)
SL2_DATUM = A1RootDatum(
    "SL2", "PGL2", "n alpha^vee", 1, None, 2, 2,
)


def gl2_component(mu: tuple[int, int]) -> int:
    return mu[0] + mu[1]


def gl2_dimension(mu: tuple[int, int]) -> int:
    a, b = mu
    if a < b:
        raise ValueError(mu)
    return a - b


def gl2_closure_contains(upper: tuple[int, int], lower: tuple[int, int]) -> bool:
    a, b = upper
    c, d = lower
    return a >= b and c >= d and a + b == c + d and a >= c


def root_data_panel(limit: int = 8) -> dict:
    pgl_closure = [[n, m] for n in range(limit + 1)
                   for m in range(limit + 1)
                   if PGL2_DATUM.closure_contains(n, m)]
    sl_closure = [[n, m] for n in range(limit + 1)
                  for m in range(limit + 1)
                  if SL2_DATUM.closure_contains(n, m)]
    sl_cg = {}
    pg_cg = {}
    for a, b in product(range(5), repeat=2):
        lhs = mul(laurent_character_sl2(a), laurent_character_sl2(b))
        rhs = sum_characters([laurent_character_sl2(c) for c in cg_sl2(a, b)])
        if lhs != rhs:
            raise AssertionError((a, b, lhs, rhs))
        sl_cg[f"{a},{b}"] = cg_sl2(a, b)
        lhs = mul(laurent_character_pgl2(a), laurent_character_pgl2(b))
        rhs = sum_characters([laurent_character_pgl2(c) for c in cg_pgl2(a, b)])
        if lhs != rhs:
            raise AssertionError((a, b, lhs, rhs))
        pg_cg[f"{a},{b}"] = cg_pgl2(a, b)
    gl_pairs = [((1, 0), (1, 0)), ((2, 0), (1, 0)),
                ((2, 1), (2, 0)), ((3, 1), (2, 1))]
    gl_cg = {}
    for a, b in gl_pairs:
        outputs = cg_gl2(a, b)
        lhs = mul(character_gl2(*a), character_gl2(*b))
        rhs = sum_characters([character_gl2(*c) for c in outputs])
        if lhs != rhs:
            raise AssertionError((a, b, outputs))
        gl_cg[f"{a};{b}"] = outputs
    incompatible = {
        "total_closure": SL2_DATUM.coroot_step == 1,
        "dual_has_dimension_2_generator": SL2_DATUM.dual_dimension(1) == 2,
        "two_summand_square": cg_pgl2(1, 1) == [2, 0],
    }
    return {
        "limit": limit,
        "PGL2": {
            "datum": PGL2_DATUM.__dict__,
            "components": [PGL2_DATUM.component(n) for n in range(limit + 1)],
            "closure_pairs": pgl_closure,
            "dimensions": [PGL2_DATUM.dimension(n) for n in range(limit + 1)],
            "dual_dimensions": [PGL2_DATUM.dual_dimension(n) for n in range(limit + 1)],
            "Clebsch_Gordan": sl_cg,
        },
        "SL2": {
            "datum": SL2_DATUM.__dict__,
            "components": [SL2_DATUM.component(n) for n in range(limit + 1)],
            "closure_pairs": sl_closure,
            "dimensions": [SL2_DATUM.dimension(n) for n in range(limit + 1)],
            "dual_dimensions": [SL2_DATUM.dual_dimension(n) for n in range(limit + 1)],
            "Clebsch_Gordan": pg_cg,
        },
        "GL2": {
            "mu": [1, 0],
            "twice_mu": [2, 0],
            "determinant_point": [1, 1],
            "component": gl2_component((2, 0)),
            "dimensions": {"mu": gl2_dimension((1, 0)),
                           "twice_mu": gl2_dimension((2, 0)),
                           "determinant_point": gl2_dimension((1, 1))},
            "closure_det_in_twice_mu": gl2_closure_contains((2, 0), (1, 1)),
            "Clebsch_Gordan": gl_cg,
            "standard_square": [[2, 0], [1, 1]],
        },
        "wave22_joint_fixture": {
            "predicates": incompatible,
            "compatible": all(incompatible.values()),
            "minimal_unsatisfied_count": sum(not x for x in incompatible.values()),
            "repair": ["PGL2 dual SL2 parity closure",
                       "SL2 dual PGL2 three-summand square",
                       "GL2 determinant-coordinate square"],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(root_data_panel(), sort_keys=True, indent=2))
