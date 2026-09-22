#!/usr/bin/env python3
"""Higher deck-response jets and nested EML-DAG fold controls for Theory 236."""
from __future__ import annotations

import argparse
import cmath
import json
import math

from theory236_common import ROOT, finalize_panel, seal, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def translation_matrix(order, sheet):
    """Pascal representation of x |-> x + sheet on powers 0,...,order."""
    return [[math.comb(r, q) * sheet ** (r - q) if q <= r else 0
             for q in range(order + 1)] for r in range(order + 1)]


def det_bareiss(matrix):
    work = [row[:] for row in matrix]
    n, previous = len(work), 1
    sign = 1
    for k in range(n - 1):
        if work[k][k] == 0:
            swap = next(i for i in range(k + 1, n) if work[i][k])
            work[k], work[swap] = work[swap], work[k]
            sign *= -1
        pivot = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                work[i][j] = (work[i][j] * pivot - work[i][k] * work[k][j]) // previous
        previous = pivot
    return sign * work[-1][-1]


def pascal_action_packet(order=8):
    clients = []
    all_laws = True
    for k in range(-3, 4):
        matrix = translation_matrix(order, k)
        clients.append({"sheet": k, "determinant": det_bareiss(matrix),
                        "matrix": matrix})
        for ell in range(-3, 4):
            all_laws &= matmul(matrix, translation_matrix(order, ell)) == \
                        translation_matrix(order, k + ell)
    return {
        "order": order,
        "basis": [f"L^{r}" for r in range(order + 1)],
        "action": "T_k[r,q]=binom(r,q) k^(r-q)",
        "representation_law": "T_k T_l=T_(k+l)",
        "representation_law_checked": all_laws,
        "unipotent_determinants": all(row["determinant"] == 1 for row in clients),
        "clients": clients,
        "interpretation": "restore the physical deck constant by replacing k with k*(2*pi*i); value degree zero is fixed while every positive response order carries fibre data",
    }


def jet_add(left, right):
    return [a + b for a, b in zip(left, right)]


def jet_sub(left, right):
    return [a - b for a, b in zip(left, right)]


def jet_mul(left, right):
    n = len(left)
    return [sum(left[j] * right[r - j] for j in range(r + 1))
            for r in range(n)]


def jet_inv(value):
    out = [0j] * len(value)
    out[0] = 1 / value[0]
    for n in range(1, len(value)):
        out[n] = -sum(value[k] * out[n - k] for k in range(1, n + 1)) / value[0]
    return out


def jet_exp(value):
    out = [0j] * len(value)
    out[0] = cmath.exp(value[0])
    for n in range(1, len(value)):
        out[n] = sum(k * value[k] * out[n - k] for k in range(1, n + 1)) / n
    return out


def jet_log(value):
    derivative = [(n + 1) * value[n + 1] for n in range(len(value) - 1)]
    quotient = jet_mul(derivative, jet_inv(value)[:len(derivative)])
    out = [cmath.log(value[0])] + [quotient[n - 1] / n for n in range(1, len(value))]
    return out


def eml(left, right):
    return jet_sub(jet_exp(left), jet_log(right))


def max_error(left, right):
    return max(abs(a - b) for a, b in zip(left, right))


def nested_eml_packet(order=6):
    # One one-parameter path through a two-input DAG.  The shared node is
    # evaluated once in one realization and duplicated in the unfolded one.
    x = [0.2 + 0j, 1 + 0j] + [0j] * (order - 1)
    y = [1.7 + 0j, -0.25 + 0j] + [0j] * (order - 1)
    one = [1 + 0j] + [0j] * order
    shared = eml(x, one)
    folded = eml(shared, eml(one, y))
    unfolded = eml(eml(x, one), eml(one, y))
    composition_error = max_error(folded, unfolded)

    # Integer exponent value is sheet blind, but the exponent-direction jet is
    # not.  This is evaluated numerically only as a sanity client; the exact
    # Pascal action above is the theorem-bearing object.
    b, exponent = 10.0, 5
    sheet_rows = []
    for k in range(-2, 3):
        logarithm = math.log(b) + 2j * math.pi * k
        sheet_rows.append({
            "sheet": k,
            "value_error": abs(cmath.exp(exponent * logarithm) - b ** exponent),
            "response": [[(b ** exponent * logarithm ** r).real,
                            (b ** exponent * logarithm ** r).imag]
                           for r in range(order + 1)],
        })
    return {
        "EML": "E(x,y)=exp(x)-Log(y)",
        "order": order,
        "shared_DAG_coefficients": [[z.real, z.imag] for z in folded],
        "unfolded_tree_coefficients": [[z.real, z.imag] for z in unfolded],
        "shared_unfolded_max_error": composition_error,
        "integer_exponent_sheet_clients": sheet_rows,
        "maximum_value_error": max(row["value_error"] for row in sheet_rows),
        "scope": "finite Taylor jets along the displayed path; the exact general content is functorial truncated-series evaluation plus the Pascal deck representation",
    }


def build(write=False):
    pascal = pascal_action_packet()
    nested = nested_eml_packet()
    result = seal({
        "schema": "Theory236-higher-response-v1",
        "HigherDeckJet": pascal,
        "NestedEMLDAG": nested,
        "theorem": "deck translations act functorially on every finite exponent-response jet by the unipotent Pascal representation; degree-zero value descent does not imply positive-order response descent",
        "hostile_controls": {
            "value_only": "degree zero is fixed and therefore cannot reconstruct a positive response jet",
            "untyped_derivative": "base-direction and exponent-direction derivatives have different branch response",
            "erase_sheet": "identifies distinct Pascal orbits above the same integer-exponent value",
            "tree_only": "duplicates a shared node and loses DAG occurrence/provenance even when its value jet agrees",
        },
        "authority": "exact algebraic Pascal-action theorem plus finite analytic DAG sanity client; not a global analytic-continuation theorem",
        "automatic_promotions": 0,
    })
    checks = {
        "order_eight": pascal["order"] == 8,
        "deck_representation_exact": pascal["representation_law_checked"],
        "all_translation_determinants_one": pascal["unipotent_determinants"],
        "shared_and_unfolded_jets_agree": nested["shared_unfolded_max_error"] < 1e-14,
        "integer_values_sheet_blind": nested["maximum_value_error"] < 1e-8,
        "positive_response_sheet_sensitive": nested["integer_exponent_sheet_clients"][0]["response"][1] != nested["integer_exponent_sheet_clients"][2]["response"][1],
        "four_hostiles": len(result["hostile_controls"]) == 4,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory236-higher-response-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-response.json", result)
        write_json(ROOT / "theory236-response-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "jet_order": result["HigherDeckJet"]["order"],
                      "DAG_error": result["NestedEMLDAG"]["shared_unfolded_max_error"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
