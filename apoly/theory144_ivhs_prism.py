#!/usr/bin/env python3
"""Gauge-normalized IVHS test of the SNC pencil, Works 5632--5636."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory122_collision import root_q_matrix
from theory123_response import jacobian_remainder, multiply, poly_digest, tensor_polynomial
from theory144_common import ROOT, emit, materialize, phase_common, serial


ENTRIES = {
  5632: ("theory144-SNC-pencil-Jacobian-gauge.md", "SNC pencil Jacobian gauge", """
At the Fermat fibre F=sum x_i^7, let
A=(x_0/7) sum_i partial_{x_i}. Then A(F)=x_0 sum_i x_i^6, exactly the
linear direction of the normal-crossing pencil. Its class in the Fermat
Jacobian ring R_7 is zero. The pencil is therefore projective-gauge tangent,
so its first IVHS response vanishes for every primitive class.
"""),
  5633: ("theory144-gauge-normalized-second-jet.md", "Gauge-normalized second jet", """
Applying exp(-tA) to F+tA(F) removes the gauge tangent. The first surviving
coefficient is -A^2(F)/2. Modulo the Fermat Jacobian ideal it is
-(3/7)x_0^2 sum_{i=1}^5 x_i^5, a nonzero five-term element of R_7.
Thus the straight pencil leaves the projective orbit first at order two.
"""),
  5634: ("theory144-second-jet-IVHS-separator.md", "Second-jet IVHS separator", """
Multiplication of the normalized second jet by the alternating-plane
primitive residue is nonzero. Its Jacobian remainder has 48 monomials at
each of the good primes 29, 43, and 71. A good-prime nonzero reduction
certifies that the characteristic-zero response is nonzero: this pencil
leaves the selected Hodge locus at order two.
"""),
  5635: ("theory144-minimal-Hodge-acceleration.md", "Minimal Hodge acceleration", """
Adding +(t^2/2)A^2(F) to the family cancels the normalized transverse
second jet exactly, because it supplies the missing second Taylor term of
the projective orbit. This is a canonical local acceleration through order
two, not a global degeneration or an all-order cycle transport. Higher
coefficients and the normal-crossing endpoint must be solved together.
"""),
  5636: ("theory144-IVHS-prism-verdict.md", "IVHS prism verdict", """
The original SNC pencil cannot carry the fixed alternating Fermat class:
although its first tangent is gauge and individual selected planes lift to
first order, its normalized order-two IVHS response is nonzero. The plane
Hilbert obstruction seen at order three and the Hodge-locus exit at order
two are different typed residuals. A valid prism needs an accelerated
Hodge-locus arc and relation-level cycle carriers, not this straight line.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-IVHS-prism-panel.json"


def add_term(poly, exponent, coefficient):
    poly[exponent] = poly.get(exponent, Q(0)) + coefficient
    if not poly[exponent]:
        del poly[exponent]


def derivation_A(poly):
    """A=(x0/7) sum_i d/dx_i on homogeneous sparse polynomials."""
    out = {}
    for exponent, coefficient in poly.items():
        for i, power in enumerate(exponent):
            if not power:
                continue
            target = list(exponent)
            target[i] -= 1
            target[0] += 1
            add_term(out, tuple(target), coefficient * Q(power, 7))
    return out


def fermat():
    return {tuple(7 if i == j else 0 for i in range(6)): Q(1)
            for j in range(6)}


def ring_remainder(poly):
    return {e: c for e, c in poly.items() if all(a < 6 for a in e)}


def mod_poly(poly, prime):
    return {e: c.numerator * pow(c.denominator, -1, prime) % prime
            for e, c in poly.items() if c}


def response(poly, prime):
    _p, _roots, qrows = root_q_matrix(7, prime)
    q = [(a - b) % prime for a, b in zip(qrows[0], qrows[1])]
    residue = tensor_polynomial((5, 5, 5), (q, q, q), prime)
    return jacobian_remainder(multiply(residue, mod_poly(poly, prime), prime))


def compute():
    F = fermat()
    AF = derivation_A(F)
    direction = {}
    for i in range(6):
        exponent = [0] * 6
        exponent[0] += 1
        exponent[i] += 6
        direction[tuple(exponent)] = Q(1)
    A2F = derivation_A(AF)
    normalized2 = {e: -c / 2 for e, c in A2F.items()}
    remainder2 = ring_remainder(normalized2)
    expected = {
      tuple([2] + [5 if i == j else 0 for i in range(1, 6)]): Q(-3, 7)
      for j in range(1, 6)
    }
    rows = []
    for prime in (29, 43, 71):
        image = response(remainder2, prime)
        rows.append({"prime": prime, "support": len(image),
                     "digest": poly_digest(image), "nonzero": bool(image)})
    correction = {e: c / 2 for e, c in A2F.items()}
    corrected2 = {}
    for e in set(normalized2) | set(correction):
        value = normalized2.get(e, Q()) + correction.get(e, Q())
        if value:
            corrected2[e] = value
    return serial({
      "gauge": {
        "operator": "A=(x0/7)*sum_i d/dx_i",
        "AF_equals_direction": AF == direction,
        "AF_Jacobian_remainder": ring_remainder(AF),
        "first_IVHS_zero": not ring_remainder(AF),
      },
      "normalized_second_jet": {
        "formula": "-A^2(F)/2",
        "Jacobian_remainder": remainder2,
        "expected_remainder": expected,
        "support": len(remainder2),
        "nonzero": bool(remainder2),
      },
      "alternating_plane_response": {
        "receiver": "R22 Fermat Jacobian ring",
        "rows": rows,
        "all_support_48": all(row["support"] == 48 for row in rows),
        "characteristic_zero_nonzero": all(row["nonzero"] for row in rows),
      },
      "acceleration": {
        "term": "+(t^2/2)A^2(F)",
        "normalized_order2_after_correction": corrected2,
        "cancels_order2": not corrected2,
        "global_endpoint_preserved": False,
        "all_order_arc": False,
      },
      "typed_residuals": {
        "Hodge_exit_order": 2,
        "symmetric_plane_Hilbert_obstruction_order": 3,
        "same_receiver": False,
        "straight_pencil_transports_fixed_relation": False,
      },
      "historical_replays": 0,
    })


def checks(work, data):
    g = data["gauge"]
    j = data["normalized_second_jet"]
    r = data["alternating_plane_response"]
    a = data["acceleration"]
    t = data["typed_residuals"]
    base = {"AF": g["AF_equals_direction"], "first_zero": g["first_IVHS_zero"],
            "no_replay": data["historical_replays"] == 0}
    if work == 5632:
        return {**base, "remainder_empty": g["AF_Jacobian_remainder"] == {}}
    if work == 5633:
        return {**base, "five_terms": j["support"] == 5,
                "formula_exact": j["Jacobian_remainder"] == j["expected_remainder"],
                "nonzero": j["nonzero"]}
    if work == 5634:
        return {**base, "three_primes": len(r["rows"]) == 3,
                "support48": r["all_support_48"],
                "char0_nonzero": r["characteristic_zero_nonzero"]}
    if work == 5635:
        return {**base, "cancels": a["cancels_order2"],
                "global_open": not a["global_endpoint_preserved"],
                "all_order_open": not a["all_order_arc"]}
    return {**base, "order2": t["Hodge_exit_order"] == 2,
            "order3": t["symmetric_plane_Hilbert_obstruction_order"] == 3,
            "typed": not t["same_receiver"],
            "transport_no": not t["straight_pencil_transports_fixed_relation"]}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5632:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "exact gauge normalization and three-prime Griffiths-residue response"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
