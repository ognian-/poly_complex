#!/usr/bin/env python3
"""Exact weighted-homogeneous collision spectrum, with scope guards."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, seal, write_json


def convolve(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def build(write=False):
    # f=x^2+y1^8+...+y4^8; the x Jacobian exponent is 0 and
    # each y exponent is 0..6. Spectral degree is 1+sum(j)/8.
    coefficients = [1]
    for _ in range(4):
        coefficients = convolve(coefficients, [1] * 7)
    minus_one = {s: coefficients[s] for s in (4, 12, 20)}
    selected = [(a, 6-a, b, 6-b) for a in range(7) for b in range(7)]
    checks = {
        "total_milnor_rank_2401": sum(coefficients) == 7**4 == 2401,
        "selected_packet_49_distinct": len(selected) == len(set(selected)) == 49,
        "selected_spectral_degree_5_over_2": all(sum(row) == 12 for row in selected),
        "minus_one_band_35_231_35": minus_one == {4: 35, 12: 231, 20: 35},
        "minus_one_total_301": sum(minus_one.values()) == 301,
        "selected_is_proper_subpacket": 49 < minus_one[12],
    }
    if not all(checks.values()):
        raise AssertionError([key for key, value in checks.items() if not value])
    result = seal({
        "schema": "Theory247-weighted-homogeneous-local-spectrum-v1",
        "germ": "x^2+y1^8+y2^8+y3^8+y4^8",
        "spectrum_polynomial": "t*(1+t^(1/8)+...+t^(6/8))^4",
        "coefficient_by_eighth_excess": coefficients,
        "selected_packet_exponents": [list(row) for row in selected],
        "selected_packet_rank": len(selected),
        "selected_spectral_degree": "5/2",
        "minus_one_band_dimensions": {str(s): n for s, n in minus_one.items()},
        "minus_one_total_rank": sum(minus_one.values()),
        "authority_boundary": "finite weighted spectrum only; no labelled ray or Chow-coordinate selection",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-local-spectrum.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "minus_one": row["minus_one_total_rank"]})
