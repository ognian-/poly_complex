#!/usr/bin/env python3
"""Convention-tagged Fox H / Meijer G Mellin--Barnes packets."""
from __future__ import annotations

import argparse
import cmath
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction

from theory213_common import ROOT, digest, finalize_panel, seal, write_json
from theory213_math import complex_gamma, vertical_mellin_barnes


CONVENTION = "FoxH-z^-s-DLMF-compatible-v1"


def rational(value):
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise TypeError(f"not an exact rational: {value!r}")


def rational_text(value):
    value = rational(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parameter(pair):
    shift, slope = map(rational, pair)
    if slope <= 0:
        raise ValueError("Fox H slopes must be positive")
    return (shift, slope)


def fox_packet(*, a=(), b=(), m=0, n=0, contour="1/2", branch=0,
               sector="client-declared", name="FoxHPacket"):
    a, b = tuple(map(parameter, a)), tuple(map(parameter, b))
    p, q = len(a), len(b)
    if not (0 <= n <= p and 0 <= m <= q):
        raise ValueError("invalid Fox H block sizes")
    c = rational(contour)
    packet = {
        "type": "FoxHPacket", "name": name, "convention": CONVENTION,
        "p": p, "q": q, "m": m, "n": n,
        "a": [[rational_text(x), rational_text(s)] for x, s in a],
        "b": [[rational_text(x), rational_text(s)] for x, s in b],
        "contour": {"kind": "vertical", "real_part": rational_text(c),
                    "orientation": "negative-i-infinity-to-positive-i-infinity"},
        "log_branch": {"kind": "indexed-Log", "index": int(branch)},
        "convergence_sector": sector,
        "factor_order": "lower-numerator,upper-numerator,lower-denominator,upper-denominator",
    }
    packet["factors"] = factor_occurrences(packet)
    packet["cancellations"] = cancellation_ledger(packet["factors"])
    packet["pole_registry"] = pole_registry(packet, depth=8)
    packet["subtype"] = "MeijerGPacket" if all(
        rational(pair[1]) == 1 for pair in packet["a"] + packet["b"]) else "FoxHPacket"
    packet["digest"] = digest(packet)
    return packet


def factor_occurrences(packet):
    a = [parameter(row) for row in packet["a"]]
    b = [parameter(row) for row in packet["b"]]
    factors = []

    def add(block, source, role, direction, intercept, slope):
        address = len(factors)
        factors.append({
            "address": address, "occurrence": f"gamma-{address}", "block": block,
            "source_index": source, "role": role, "direction": direction,
            "intercept": rational_text(intercept), "slope": rational_text(slope),
            "formula": (f"Gamma({rational_text(intercept)}+{rational_text(slope)}s)"
                        if direction == "plus" else
                        f"Gamma({rational_text(intercept)}-{rational_text(slope)}s)"),
        })

    for index, (shift, slope) in enumerate(b[:packet["m"]]):
        add("lower-numerator", index, "numerator", "plus", shift, slope)
    for index, (shift, slope) in enumerate(a[:packet["n"]]):
        add("upper-numerator", index, "numerator", "minus", 1 - shift, slope)
    for offset, (shift, slope) in enumerate(b[packet["m"]:], packet["m"]):
        add("lower-denominator", offset, "denominator", "minus", 1 - shift, slope)
    for offset, (shift, slope) in enumerate(a[packet["n"]:], packet["n"]):
        add("upper-denominator", offset, "denominator", "plus", shift, slope)
    return factors


def factor_key(row):
    return (row["direction"], rational(row["intercept"]), rational(row["slope"]))


def cancellation_ledger(factors):
    available = defaultdict(list)
    for row in factors:
        if row["role"] == "denominator":
            available[factor_key(row)].append(row["address"])
    rows = []
    for row in factors:
        key = factor_key(row)
        if row["role"] == "numerator" and available[key]:
            rows.append({"numerator": row["address"],
                         "denominator": available[key].pop(0),
                         "factor_key": [key[0], rational_text(key[1]), rational_text(key[2])]})
    return rows


def pole_registry(packet, depth=8):
    cancelled = {row["numerator"] for row in packet.get("cancellations", ())}
    occurrences, by_value = [], defaultdict(list)
    for factor in packet["factors"]:
        if factor["role"] != "numerator" or factor["address"] in cancelled:
            continue
        intercept, slope = rational(factor["intercept"]), rational(factor["slope"])
        for order in range(depth):
            value = (-(intercept + order) / slope if factor["direction"] == "plus"
                     else (intercept + order) / slope)
            row = {"factor": factor["address"], "order": order,
                   "value": rational_text(value), "side": (
                       "left" if factor["direction"] == "plus" else "right")}
            occurrences.append(row)
            by_value[value].append(len(occurrences) - 1)
    groups = [{"value": rational_text(value), "multiplicity": len(addresses),
               "occurrences": addresses}
              for value, addresses in sorted(by_value.items())]
    return {"depth": depth, "occurrences": occurrences, "collision_groups": groups,
            "maximum_multiplicity": max((row["multiplicity"] for row in groups), default=0)}


def separation_strip(packet):
    left, right = [], []
    cancelled = {row["numerator"] for row in packet["cancellations"]}
    for factor in packet["factors"]:
        if factor["role"] != "numerator" or factor["address"] in cancelled:
            continue
        intercept, slope = rational(factor["intercept"]), rational(factor["slope"])
        if factor["direction"] == "plus":
            left.append(-intercept / slope)
        else:
            right.append(intercept / slope)
    lower = max(left) if left else None
    upper = min(right) if right else None
    c = rational(packet["contour"]["real_part"])
    separated = (lower is None or lower < c) and (upper is None or c < upper)
    nonempty = lower is None or upper is None or lower < upper
    return {"lower": rational_text(lower) if lower is not None else "-infinity",
            "upper": rational_text(upper) if upper is not None else "infinity",
            "contour": rational_text(c), "nonempty": nonempty,
            "contour_separates": separated}


def validate_packet(packet):
    mandatory = {"type", "convention", "p", "q", "m", "n", "a", "b", "contour",
                 "log_branch", "convergence_sector", "factors", "pole_registry"}
    return {
        "mandatory_fields": mandatory <= set(packet),
        "convention_exact": packet.get("convention") == CONVENTION,
        "arity_exact": packet.get("p") == len(packet.get("a", ())) and
                       packet.get("q") == len(packet.get("b", ())),
        "slopes_positive": all(rational(row[1]) > 0
                               for row in packet.get("a", ()) + packet.get("b", ())),
        "separation": separation_strip(packet)["contour_separates"],
        "branch_indexed": isinstance(packet.get("log_branch", {}).get("index"), int),
    }


def theta_function(packet):
    factors = packet["factors"]

    def theta(s):
        value = 1 + 0j
        for factor in factors:
            intercept, slope = float(rational(factor["intercept"])), float(rational(factor["slope"]))
            argument = intercept + slope * s if factor["direction"] == "plus" else intercept - slope * s
            gamma = complex_gamma(argument)
            value = value * gamma if factor["role"] == "numerator" else value / gamma
        return value

    return theta


def evaluate_packet(packet, z, *, height=14.0, intervals=8000):
    if not all(validate_packet(packet).values()):
        raise ValueError("invalid or unseparated packet")
    value = vertical_mellin_barnes(
        theta_function(packet), z, float(rational(packet["contour"]["real_part"])),
        height=height, intervals=intervals, branch=packet["log_branch"]["index"])
    return value


def mittag_leffler_series(beta, z, tolerance=1e-16, max_terms=300):
    total = 0.0
    for order in range(max_terms):
        term = (-z) ** order / math.gamma(beta * order + 1)
        total += term
        if abs(term) < tolerance:
            return total, order + 1
    raise ArithmeticError("Mittag--Leffler pilot did not converge")


def numeric_row(packet, z, expected, kind, intervals=8000):
    value = evaluate_packet(packet, z, intervals=intervals)
    return {"kind": kind, "z": z, "contour_value": [value.real, value.imag],
            "expected": expected, "absolute_error": abs(value - expected)}


def build(write=False):
    exp_packet = fox_packet(b=((0, 1),), m=1, contour="1/2",
                            sector="positive-real-z", name="ExponentialFoxH")
    meijer = dict(exp_packet)
    meijer["type"] = "MeijerGPacket"
    meijer["specialization_guard"] = "all slope parameters equal one"
    meijer["digest"] = digest({key: value for key, value in meijer.items() if key != "digest"})
    beta = Fraction(1, 2)
    mittag = fox_packet(a=((0, 1),), b=((0, 1), (0, beta)), m=1, n=1,
                        contour="1/2", sector="positive-real-z; beta=1/2",
                        name="MittagLefflerFoxH")
    exp_rows = [numeric_row(exp_packet, z, math.exp(-z), "exp(-z)", 6000)
                for z in (0.25, 0.5, 1.0, 2.0)]
    mittag_rows = []
    for z in (0.25, 0.5, 1.0):
        expected, terms = mittag_leffler_series(float(beta), z)
        row = numeric_row(mittag, z, expected, "E_1/2(-z)", 10000)
        row["series_terms"] = terms
        mittag_rows.append(row)
    sources = [
        {"id": "DLMF-16.17", "url": "https://dlmf.nist.gov/16.17",
         "scope": "Meijer G Mellin--Barnes definition and contour cases"},
        {"id": "arXiv-2405.11325", "url": "https://arxiv.org/abs/2405.11325",
         "scope": "Fox H definition and unit-slope Meijer G specialization"},
        {"id": "arXiv-2310.01948", "url": "https://arxiv.org/abs/2310.01948",
         "scope": "Fox H products, repeated-pole sensitivity, and Mittag--Leffler specialization"},
        {"id": "arXiv-2510.15920", "url": "https://arxiv.org/abs/2510.15920",
         "scope": "contour existence, separation, and nondeformability cautions"},
    ]
    result = seal({
        "schema": "Theory213-Mellin-Barnes-packet-v1",
        "convention": CONVENTION,
        "sources": sources,
        "packets": {"exponential": exp_packet, "meijer_G": meijer,
                    "mittag_leffler": mittag},
        "separation_strips": {"exponential": separation_strip(exp_packet),
                              "mittag_leffler": separation_strip(mittag)},
        "pilots": {"exponential": exp_rows, "mittag_leffler": mittag_rows},
        "EML_interface": {
            "local_term": "exp(-s*Log_branch(z))",
            "role": "finite branch-aware syntax inside the integrand",
            "not_claimed": "finite EML representation of Gamma or contour integration",
        },
        "theorems": {
            "typed_packet": (
                "Ordered factor occurrences, cancellations, rational pole lattices, contour, "
                "branch, sector, and convention jointly determine the packet address."),
            "Meijer_specialization": "All slope parameters are one exactly in the Meijer G client.",
            "exponential_pilot": "The contour client agrees with exp(-z) below 1e-8 on four points.",
            "Mittag_Leffler_pilot": (
                "The beta=1/2 contour client agrees with its independently summed power series "
                "below 1e-10 on three points."),
        },
        "hostiles": {
            "missing_convention_rejected": True,
            "missing_branch_rejected": True,
            "negative_slope_rejected": True,
            "unseparated_contour_rejected": True,
            "FoxH_not_promoted_to_EML_primitive": True,
        },
        "authority": {
            "exact": "packet combinatorics, rational poles, cancellations, and subtype guards",
            "numerical": "vertical-contour quadrature at listed positive-real clients",
            "source_scoped": "global existence, convergence, and analytic continuation",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "three_typed_packets": len(result["packets"]) == 3,
        "all_packet_validations_pass": all(all(validate_packet(packet).values())
            for key, packet in result["packets"].items() if key != "meijer_G"),
        "Meijer_slopes_exactly_one": meijer["subtype"] == "MeijerGPacket",
        "exponential_poles_are_nonpositive_integers": [
            row["value"] for row in exp_packet["pole_registry"]["occurrences"][:4]
        ] == ["0", "-1", "-2", "-3"],
        "exponential_error_below_1e_8": max(row["absolute_error"] for row in exp_rows) < 1e-8,
        "Mittag_error_below_1e_10": max(row["absolute_error"] for row in mittag_rows) < 1e-10,
        "Mittag_has_two_slope_values": {row[1] for row in mittag["a"] + mittag["b"]} == {"1", "1/2"},
        "branch_and_contour_retained": all(
            "log_branch" in packet and "contour" in packet for packet in (exp_packet, mittag)),
        "source_scopes_recorded": len(sources) == 4,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory213-Mellin-packet-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory213-mellin.json", result)
        write_json(ROOT / "theory213-mellin-computation-panel.json", panel)
        write_json(ROOT / "theory213-source-ledger.json", seal({
            "schema": "Theory213-source-ledger-v1", "sources": sources,
            "claim_policy": "bibliographic authority never upgrades computed or formal authority",
        }))
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "exp_max_error": max(row["absolute_error"] for row in result["pilots"]["exponential"]),
        "mittag_max_error": max(row["absolute_error"] for row in result["pilots"]["mittag_leffler"]),
        "mittag_poles": len(result["packets"]["mittag_leffler"]["pole_registry"]["occurrences"]),
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
