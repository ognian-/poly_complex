#!/usr/bin/env python3
"""Advisory exact mixed-Hessian checks on the selected signed-Fermat fibre.

The independent mathematical derivation is in theory243-mixed-candidate.md.
This script reuses Theory 242's exact rational polynomial/pole reducer, but
does not alter authoritative evidence. It prints a deterministic check packet.
"""

import importlib.util
from fractions import Fraction
from pathlib import Path


BASE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "theory242_hessian_candidate", BASE / "theory242-hessian-candidate.py"
)
H = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(H)


def var(index, exponent=1):
    e = [0] * 6
    e[index] = exponent
    return {tuple(e): Fraction(1)}


def power_product(exponents):
    return {tuple(exponents): Fraction(1)}


def response(alpha, observer, tangent, normal):
    return H.polarized_second_period(alpha, observer, tangent, normal)


def all_mixed_response(alpha, observer, tangent, normal):
    """One-step pole reduction and selected-Fermat primitive pairing.

    A monomial surviving in the fixed R_26 quotient is of type (0,4) on
    this diagonal Fermat fibre and has zero pairing with the (2,2) plane
    class. All Jacobian terms reduce by the displayed exact identity.
    """
    total = Fraction()
    for exponents, coefficient in H.mul(observer, tangent, normal).items():
        index = next((i for i, power in enumerate(exponents)
                      if power >= 7), None)
        if index is None:
            continue
        lowered = list(exponents)
        lowered[index] -= 8
        if any(power < 0 or power > 6 for power in lowered):
            continue
        dual = tuple(6 - power for power in lowered)
        total += (6 * coefficient
                  * Fraction(exponents[index] - 7,
                             24 * H.SIGNS[index])
                  * alpha.get(dual, Fraction()))
    return total


def compositions(total, slots):
    if slots == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, slots - 1):
                yield (first,) + tail


def gauge_motion(source, target):
    """dF(Mz), with M(source)=target and M killing other basis vectors.

    All six chosen basis vectors have squared norm two, so the source-dual
    coordinate is (source dot z)/2.
    """
    terms = []
    for i, ti in enumerate(target):
        if not ti:
            continue
        for j, sj in enumerate(source):
            if not sj:
                continue
            e = [0] * 6
            e[i] += 7
            e[j] += 1
            terms.append({tuple(e): Fraction(4 * H.SIGNS[i] * ti * sj)})
    return H.add(*terms)


def main():
    hp = H.binary_plane_polynomial(0, 1, 1)
    hm = H.binary_plane_polynomial(0, 1, -1)
    hs = H.binary_plane_polynomial(2, 3, 1)
    ht = H.binary_plane_polynomial(4, 5, 1)
    anti = H.mul(H.add(hp, H.scale(hm, -1)), hs, ht)
    summ = H.mul(H.add(hp, hm), hs, ht)
    q = H.add(var(0, 2), H.scale(var(1, 2), -1))
    r = H.add(var(2), H.scale(var(3), -1))
    ell = H.add(var(4), H.scale(var(5), -1))
    g6 = H.add(*(power_product((6 - 2 * j, 2 * j, 0, 0, 0, 0))
                 for j in range(4)))
    observers = [H.mul(q, power_product((0, 0, 6 - a, 0, a + 2, 0)))
                 for a in range(5)]
    normal_powers = (2, 1, 0)
    anti_normals = [H.mul(power_product((5, 1, 0, 0, 0, 0)),
                          power_product((0, 0, p, 0, 2 - p, 0)))
                    for p in normal_powers]
    sum_normals = [H.mul(g6, power_product((0, 0, p, 0, 2 - p, 0)))
                   for p in normal_powers]

    # Exact arbitrary-T block: check all 7 binary sextics times all 10
    # degree-two transverse monomials against all 3 W and 5 observers.
    transverse_quadratics = []
    for j in range(3):
        for k in range(3 - j):
            for ell_power in range(3 - j - k):
                w_power = 2 - j - k - ell_power
                transverse_quadratics.append((j, k, ell_power, w_power))
    monomial_entries = 0
    for i in range(7):
        for j, k, ell_power, w_power in transverse_quadratics:
            tangent = power_product((i, 6 - i, j, k, ell_power, w_power))
            for p, normal in zip(normal_powers, anti_normals):
                for a, observer in enumerate(observers):
                    expected = Fraction(512 if i % 2 and p + j + k == a else 0)
                    found = response(anti, observer, tangent, normal)
                    assert found == expected, (
                        "monomial block", i, j, k, ell_power, w_power, p, a,
                        found, expected,
                    )
                    monomial_entries += 1
    assert monomial_entries == 1050

    # Include the other 1,217 octic monomials. Their top R_26 pieces
    # cannot pair with alpha; this checks the claimed arbitrary-T formula.
    all_monomial_entries = 0
    for e in compositions(8, 6):
        tangent = power_product(e)
        for p, normal in zip(normal_powers, anti_normals):
            for a, observer in enumerate(observers):
                expected = Fraction(
                    512 if (e[0] + e[1] == 6 and e[0] % 2 == 1
                            and p + e[2] + e[3] == a) else 0
                )
                found = all_mixed_response(anti, observer,
                                           tangent, normal)
                assert found == expected, (
                    "all-octic block", e, p, a, found, expected,
                )
                all_monomial_entries += 1
    assert all_monomial_entries == 19305

    # Matrix-unit coordinate-gauge directions contain every infinitesimal
    # projective motion. They all have D=0 and zero mixed response.
    gauge_entries = 0
    for i in range(6):
        for j in range(6):
            e = [0] * 6
            e[i] += 7
            e[j] += 1
            tangent = power_product(e)
            for normal in anti_normals:
                for observer in observers:
                    assert response(anti, observer, tangent, normal) == 0, (
                        "matrix gauge", i, j,
                    )
                    gauge_entries += 1
    assert gauge_entries == 540

    # Explicit 8+6 basis for ordered pair-plane configuration motions.
    Ls = (0, 0, 1, 1, 0, 0)
    Lt = (0, 0, 0, 0, 1, 1)
    A = (1, 1, 0, 0, 0, 0)
    B = (1, -1, 0, 0, 0, 0)
    Cs = (0, 0, 1, -1, 0, 0)
    Ct = (0, 0, 0, 0, 1, -1)
    motions = [(src, dst) for src in (Ls, Lt) for dst in (A, B, Cs, Ct)]
    motions += [(A, dst) for dst in (B, Cs, Ct)]
    motions += [(B, dst) for dst in (A, Cs, Ct)]
    assert len(motions) == 14
    motion_entries = 0
    for src, dst in motions:
        tangent = gauge_motion(src, dst)
        for normal in anti_normals:
            for observer in observers:
                assert response(anti, observer, tangent, normal) == 0, (
                    "ordered pair-plane motion", src, dst,
                )
                motion_entries += 1
    assert motion_entries == 210

    # The relevant (6,2) piece of the fixed-plane ideal (r,ell,q) is
    # spanned by these 106, possibly linearly dependent, generators.
    ideal_generators = []
    for i in range(5):
        for j, k, ell_power, w_power in transverse_quadratics:
            ideal_generators.append(H.mul(
                q, power_product((i, 4 - i, j, k, ell_power, w_power))
            ))
    for defining_linear in (r, ell):
        for i in range(7):
            for j in range(2, 6):
                ideal_generators.append(H.mul(
                    defining_linear,
                    power_product((i, 6 - i, 0, 0, 0, 0)), var(j)
                ))
    assert len(ideal_generators) == 106
    ideal_anti_entries = 0
    ideal_sum_entries = 0
    for tangent in ideal_generators:
        for observer in observers:
            for normal in anti_normals:
                assert response(anti, observer, tangent, normal) == 0
                ideal_anti_entries += 1
            for normal in sum_normals:
                assert response(summ, observer, tangent, normal) == 0
                ideal_sum_entries += 1
    assert ideal_anti_entries == ideal_sum_entries == 1590

    # Hostile orientation control: the sum class uses g6*h, not x^5*y*h.
    sum_pure_entries = 0
    for observer in observers:
        for i in range(3):
            for j in range(i, 3):
                assert response(summ, observer,
                                sum_normals[i], sum_normals[j]) == 0
                sum_pure_entries += 1
    assert sum_pure_entries == 30
    assert response(anti, observers[4], anti_normals[0],
                    anti_normals[0]) == 512
    hostile_zero = H.mul(q, power_product((3, 1, 2, 0, 0, 0)))
    assert response(anti, observers[4], hostile_zero,
                    anti_normals[0]) == 0

    print({
        "schema": "Theory243-mixed-candidate-check-v1",
        "authority": "advisory-exact-check",
        "monomial_formula_entries": monomial_entries,
        "all_octic_monomial_formula_entries": all_monomial_entries,
        "ordered_plane_motion_entries_zero": motion_entries,
        "matrix_gauge_entries_zero": gauge_entries,
        "fixed_plane_anti_entries_zero": ideal_anti_entries,
        "fixed_plane_sum_entries_zero": ideal_sum_entries,
        "sum_pure_entries_zero": sum_pure_entries,
        "anti_nonincidence_entry": 512,
        "anti_restriction_zero_control": True,
        "automatic_promotions": 0,
    })


if __name__ == "__main__":
    main()
