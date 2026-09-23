#!/usr/bin/env python3
"""Exact monomial witnesses for the (2,3)-weighted blowup fibre residual.

This is a bounded receiver-local algebra check of a source example, not a
general theorem on weighted contractions or derived base change.
"""
from __future__ import annotations

from itertools import product


def in_monomial_ideal(monomial: tuple[int, int, int],
                      generators: tuple[tuple[int, int, int], ...]) -> bool:
    """Exponent order is (s,u,v)."""
    return any(all(a >= b for a, b in zip(monomial, generator))
               for generator in generators)


def saturation_witness(monomial: tuple[int, int, int],
                       generators: tuple[tuple[int, int, int], ...],
                       *, max_power: int = 6) -> int | None:
    """First n<=max_power with (u,v)^n times monomial in the ideal.

    A returned value is exact; None is bounded absence and is never used as
    a proof of nonmembership in an unbounded saturation.
    """
    s, u, v = monomial
    for n in range(max_power + 1):
        if all(in_monomial_ideal((s, u + k, v + n - k), generators)
               for k in range(n + 1)):
            return n
    return None


def build() -> dict:
    weighted = ((2, 1, 0), (3, 0, 1))  # (s^2u,s^3v)
    ordinary = ((1, 1, 0), (1, 0, 1))  # (su,sv)
    assert saturation_witness((3, 0, 0), weighted) == 1
    assert saturation_witness((1, 0, 0), ordinary) == 1
    # Every s^2 v^n lacks both u and the third s, so s^2 cannot enter the
    # weighted saturation for *any* power n. This is an unbounded witness.
    assert all(not in_monomial_ideal((2, 0, n), weighted) for n in range(7))
    return {
        "schema": "Theory251-weighted-fold-residual-v1",
        "carrier": "Q[u,v,s], deg(u)=2, deg(v)=3, deg(s)=-1, U=Spec(Q[u,v,s])\\V(u,v)",
        "ordinary_fibre_ideal": ["s^2 u", "s^3 v"],
        "exceptional_ideal": ["s"],
        "ordinary_weight_control_ideal": ["s u", "s v"],
        "exact_witnesses": {
            "s3_in_weighted_saturation_power": 1,
            "s2_not_in_weighted_saturation_reason":
                "for every n, s^2 v^n is divisible by neither s^2u nor s^3v",
            "s_in_ordinary_saturation_power": 1,
            "on_Du": "I=(s^2); s is nonzero and s^2=0",
            "on_Dv_at_u0": "I=(s^3); s^2 is nonzero and s^3=0",
            "kernel_nilpotence": {"K_nonzero": True, "K_squared_nonzero": True,
                                    "K_cubed_zero": True},
            "reduced_support": "rad(I):(u,v)^infinity=(s), so F_red=E on U",
            "hostile_projection": "replacing ordinary fibre I by reduced exceptional ideal (s) falsely declares the square Cartesian",
        },
        "guards": ["underived stack quotient from source graded presentation",
                   "Q coefficients for exact check; source states C",
                   "U excludes u=v=0", "stack and coarse observers distinguished"],
        "authority": "exact bounded monomial calculation plus explicit algebra argument; no arbitrary weighted-contraction theorem",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(build(), indent=2, sort_keys=True))
