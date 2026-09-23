#!/usr/bin/env python3
"""Advisory exact cubic-jet attack on the selected signed-Fermat octic.

This reuses Theory 242's rational polynomial operations and pole-three
primitive pairing.  The numbers below are in its common nonzero plane-period
normalization C; they are literal derivatives in a fixed polynomial/observer
chart, not invariant Hodge-obstruction classes.  In particular, changing
projective-coordinate gauge changes the raw cubic.

The pole-five numerator has degree 34.  Its top (0,4) part and the top
(1,3) part left at pole four pair trivially with the (2,2) plane class.
Two Griffiths reductions are therefore needed before the socle pairing.
No atlas/work record is written by this script.
"""

import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path


BASE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "theory242_hessian_candidate", BASE / "theory242-hessian-candidate.py"
)
H = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(H)


def monomial(*powers):
    assert len(powers) == 6
    return {tuple(powers): Fraction(1)}


def restrict_to_plane(poly, root):
    """Restrict x=root*y, s=u, t=w; return a polynomial in (y,s,t)."""
    out = {}
    for e, c in poly.items():
        key = (e[0] + e[1], e[2] + e[3], e[4] + e[5])
        out[key] = out.get(key, Fraction()) + c * root ** e[0]
    return {e: c for e, c in out.items() if c}


def cubic_period(alpha, observer, first, second, normal, reverse=False):
    """Literal third derivative via pole 5 -> 4 -> 3.

    For a monomial with exponent e_i >= 7, the first reduction contributes
    (e_i-7)/(32*sign_i); the second contributes
    (e_j-7)/(24*sign_j).  The derivative of (F+...)^-2 contributes -24.
    Reversing the variable priority is an exact reduction-order control.
    """
    total = Fraction()
    numerator = H.mul(observer, first, second, normal)
    for exponents, coefficient in numerator.items():
        high = [i for i, power in enumerate(exponents) if power >= 7]
        if not high:
            continue
        i = high[-1] if reverse else high[0]
        lowered = list(exponents)
        lowered[i] -= 8
        coefficient *= Fraction(exponents[i] - 7, 32 * H.SIGNS[i])

        high = [j for j, power in enumerate(lowered) if power >= 7]
        if not high:
            continue
        j = high[-1] if reverse else high[0]
        coefficient *= Fraction(lowered[j] - 7, 24 * H.SIGNS[j])
        lowered[j] -= 8
        if any(power < 0 or power > 6 for power in lowered):
            continue
        dual = tuple(6 - power for power in lowered)
        total -= 24 * coefficient * alpha.get(dual, Fraction())
    return total


def main():
    hp = H.binary_plane_polynomial(0, 1, 1)
    hm = H.binary_plane_polynomial(0, 1, -1)
    hs = H.binary_plane_polynomial(2, 3, 1)
    ht = H.binary_plane_polynomial(4, 5, 1)
    anti = H.mul(H.add(hp, H.scale(hm, -1)), hs, ht)
    summ = H.mul(H.add(hp, hm), hs, ht)

    q = H.add(monomial(2, 0, 0, 0, 0, 0),
              H.scale(monomial(0, 2, 0, 0, 0, 0), -1))
    g6 = H.add(*(monomial(6 - 2 * j, 2 * j, 0, 0, 0, 0)
                 for j in range(4)))
    observer = H.mul(q, monomial(0, 0, 2, 0, 6, 0))
    normal = monomial(5, 1, 2, 0, 0, 0)
    sum_normal = H.mul(g6, monomial(0, 0, 2, 0, 0, 0))

    # These are genuine ordered-pair incidence tangents: on P_+ and P_-
    # their restrictions are respectively (+/- y^7*s) and (y^7*s).
    first = monomial(5, 2, 1, 0, 0, 0)
    second = monomial(6, 1, 1, 0, 0, 0)
    assert restrict_to_plane(first, 1) == {(7, 1, 0): 1}
    assert restrict_to_plane(first, -1) == {(7, 1, 0): -1}
    assert restrict_to_plane(second, 1) == {(7, 1, 0): 1}
    assert restrict_to_plane(second, -1) == {(7, 1, 0): 1}

    # The same moduli tangent classes have fixed-plane representatives.
    # x^7*s and y^7*s are Jacobian/projective-coordinate gauge.
    gauge_first = monomial(7, 0, 1, 0, 0, 0)
    gauge_second = monomial(0, 7, 1, 0, 0, 0)
    fixed_first = H.scale(H.mul(q, monomial(5, 0, 1, 0, 0, 0)), -1)
    fixed_second = H.add(second, H.scale(gauge_second, -1))
    assert H.add(gauge_first, fixed_first) == first
    assert H.add(gauge_second, fixed_second) == second
    assert not H.in_jacobian_quotient(gauge_first)
    assert not H.in_jacobian_quotient(gauge_second)
    for root in (1, -1):
        assert not restrict_to_plane(fixed_first, root)
        assert not restrict_to_plane(fixed_second, root)

    # First IVHS and the selected mixed Hessians vanish at this base point.
    for tangent in (first, second, normal):
        assert not H.in_jacobian_quotient(H.mul(anti, tangent))
    assert not H.in_jacobian_quotient(H.mul(anti, observer))
    for tangent in (first, second, fixed_first, fixed_second):
        assert H.polarized_second_period(anti, observer,
                                         tangent, normal) == 0

    raw = cubic_period(anti, observer, first, second, normal)
    fixed = cubic_period(anti, observer, fixed_first, fixed_second, normal)
    sum_raw = cubic_period(summ, observer, first, second, sum_normal)
    assert raw == -768
    assert fixed == 0
    assert sum_raw == -2048
    assert raw == cubic_period(anti, observer, first, second,
                               normal, reverse=True)
    assert fixed == cubic_period(anti, observer, fixed_first, fixed_second,
                                 normal, reverse=True)
    assert sum_raw == cubic_period(summ, observer, first, second,
                                   sum_normal, reverse=True)

    # Hand reconstruction of the nonzero entries:
    # anti: q*x^16*y^4 -> (33*x^2*y^4 - 9*y^6)/768 after two reductions;
    #       -24*(33-9)/768*(16*8*8) = -768.
    # sum:  q*g6=x^8-y^8, so its binary numerator is
    #       x^19*y^3-x^11*y^11 -> (1/12)*x^3*y^3;
    #       -24*(1/12)*(16*8*8) = -2048.
    assert Fraction(-24 * (33 - 9) * 16 * 8 * 8, 768) == raw
    assert Fraction(-24 * 16 * 8 * 8, 12) == sum_raw

    result = {
        "schema": "Theory244-higher-jet-candidate-check-v1",
        "authority": "advisory-exact-fixed-chart-only",
        "normalization": "common nonzero plane-period factor C suppressed",
        "anti_raw_cubic_over_C": int(raw),
        "anti_fixed_plane_gauge_cubic_over_C": int(fixed),
        "sum_geometric_raw_cubic_over_C": int(sum_raw),
        "same_moduli_incidence_tangents": True,
        "first_ivhs_and_selected_mixed_hessian_zero": True,
        "two_reduction_orders_agree": True,
        "interpretation": "raw cubic is gauge/connection dependent, not a Hodge obstruction",
        "automatic_promotions": 0,
    }
    if "--write" in sys.argv:
        (BASE / "theory244-higher-jet.json").write_text(
            json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
