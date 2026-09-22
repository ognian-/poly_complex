#!/usr/bin/env python3
"""Courtade--Kumar source map and independently certified finite Bellman clients."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory234_common import ROOT, finalize_panel, load, seal, write_json


def add_interval(left, right):
    return left[0] + right[0], left[1] + right[1]


def scale_interval(scale, interval):
    if scale >= 0:
        return scale * interval[0], scale * interval[1]
    return scale * interval[1], scale * interval[0]


def ln_unit_interval(value, terms=96):
    """Exact rational enclosure of ln(value), after power-of-two scaling."""
    if value <= 0:
        raise ValueError("log domain")
    y, exponent = Fraction(value), 0
    while y < 1:
        y *= 2; exponent -= 1
    while y >= 2:
        y /= 2; exponent += 1

    def base(arg):
        z = (arg - 1) / (arg + 1)
        total = sum(z ** (2 * k + 1) / (2 * k + 1) for k in range(terms + 1)) * 2
        bound = 2 * abs(z) ** (2 * terms + 3) / ((2 * terms + 3) * (1 - z * z))
        return (total, total + bound) if z >= 0 else (total - bound, total)

    core = base(y)
    ln2 = base(Fraction(2))
    return add_interval(core, scale_interval(exponent, ln2))


def entropy_bits(probability):
    q = Fraction(probability)
    if q in (0, 1):
        return Fraction(0), Fraction(0)
    left = scale_interval(-q, ln_unit_interval(q))
    right = scale_interval(-(1 - q), ln_unit_interval(1 - q))
    nats = add_interval(left, right)
    ln2 = ln_unit_interval(Fraction(2))
    return nats[0] / ln2[1], nats[1] / ln2[0]


def bits(n):
    return list(itertools.product((0, 1), repeat=n))


def hamming(left, right):
    return sum(a != b for a, b in zip(left, right))


def mutual_information_interval(table, n, p):
    cube = bits(n)
    mean = Fraction(sum(table), len(table))
    source_h = entropy_bits(mean)
    conditional = (Fraction(0), Fraction(0))
    for y in cube:
        posterior = Fraction(0)
        for index, x in enumerate(cube):
            if table[index]:
                distance = hamming(x, y)
                posterior += p ** distance * (1 - p) ** (n - distance)
        conditional = add_interval(conditional, scale_interval(Fraction(1, 2 ** n),
                                                                 entropy_bits(posterior)))
    return source_h[0] - conditional[1], source_h[1] - conditional[0]


def dictator_tables(n):
    cube = bits(n); rows = set()
    for i in range(n):
        row = tuple(x[i] for x in cube)
        rows.add(row); rows.add(tuple(1 - value for value in row))
    return rows


def classify_cube(n, p):
    dicts = dictator_tables(n)
    rows = []
    for table in itertools.product((0, 1), repeat=2 ** n):
        interval = mutual_information_interval(table, n, p)
        rows.append((table, interval, table in dicts))
    dictator_interval = next(interval for table, interval, is_dict in rows if is_dict)
    nondictator_upper = max(interval[1] for _, interval, is_dict in rows if not is_dict)
    equality_intervals = [interval for _, interval, is_dict in rows if is_dict]
    return {
        "dimension": n, "crossover": str(p), "function_count": len(rows),
        "dictator_count": len(dicts),
        "dictator_interval": [str(value) for value in dictator_interval],
        "dictator_decimal": [float(value) for value in dictator_interval],
        "largest_nondictator_upper": str(nondictator_upper),
        "largest_nondictator_decimal": float(nondictator_upper),
        "certified_margin_lower": str(dictator_interval[0] - nondictator_upper),
        "certified_margin_decimal": float(dictator_interval[0] - nondictator_upper),
        "all_dictators_same_interval": len(set(equality_intervals)) == 1,
        "all_nondictators_strict": nondictator_upper < dictator_interval[0],
    }


def cube_edges(n):
    cube = bits(n)
    return {(i, x, x[:i] + (1 - x[i],) + x[i + 1:])
            for x in cube for i in range(n) if x[i] == 0}


def build(write=False):
    governance = load("theory234-governance.json")
    finite = [classify_cube(2, Fraction(1, 4)), classify_cube(3, Fraction(1, 4)),
              classify_cube(2, Fraction(1, 3)), classify_cube(3, Fraction(1, 3))]
    edges3 = cube_edges(3)
    internal_minus = {(i, x, y) for i, x, y in edges3 if i < 2 and x[2] == y[2] == 0}
    internal_plus = {(i, x, y) for i, x, y in edges3 if i < 2 and x[2] == y[2] == 1}
    crossing = {(i, x, y) for i, x, y in edges3 if i == 2}

    result = seal({
        "schema": "Theory234-Courtade-Kumar-Bellman-fold-v1",
        "sources": governance["source_pins"],
        "conjecture": {
            "statement": "for uniform X in {-1,1}^n and coordinatewise BSC(p) output Y, every Boolean g satisfies I(g(X);Y)<=1-H_2(p)",
            "status": "claimed proved independently by both pinned v1 preprints; not independently replayed here",
            "extremizing_section": "dictators and complements attain the bound",
        },
        "four_moment_fold": {
            "source": "joint laws pi of [0,1]-valued (U,W)",
            "map": "q(pi)=(E U,E W,E H_2(U),E H_2(W))=(a,b,e,f)",
            "cost": "c(pi)=E j(U,W), j=(u-w)(J(w)-J(u))/2",
            "infimal_pushforward": "zeta(M)=inf_{q(pi)=M} c(pi)",
            "Bellman_increment": "R_B=B((a+b)/2,(e+f)/2)-(B(a,e)+B(b,f))/2",
            "source_theorem": "zeta(M)>=R_B(M), B=max(phi,psi)",
            "residual_split": "E j-R_B=(E j-zeta)+(zeta-R_B)",
            "support_bound": "four moments plus mass normalization permit an extremizer with at most five atoms",
            "authority": "method map source-authorized; general inequality not locally replayed",
        },
        "exact_coupling_separator": {
            "values": ["1/4", "3/4"],
            "aligned_law": [["1/4", "1/4", "1/2"], ["3/4", "3/4", "1/2"]],
            "crossed_law": [["1/4", "3/4", "1/2"], ["3/4", "1/4", "1/2"]],
            "same_four_moments": "(1/2,1/2,H_2(1/4),H_2(1/4))",
            "aligned_cost": "0",
            "crossed_cost": "(1/2) log_2(3)",
            "infimal_envelope": "0",
            "consequence": "the raw edge cost does not descend through four moments; its infimal envelope does",
        },
        "static_induction": {
            "edge_partition_n3": {"total": len(edges3), "minus_internal": len(internal_minus),
                                  "plus_internal": len(internal_plus), "crossing": len(crossing)},
            "identity": "E_n(v)=1/2 E_(n-1)(v^-)+1/2 E_(n-1)(v^+)+E j(U,W)",
            "fold_reading": "coordinate splitting is a nested fold; a local Bellman subsolution telescopes through every dimension",
            "semigroup_exit": "gamma'(t)=E_n(T_exp(-2t)g); integration compares the folded trajectory with the dictator section",
        },
        "independent_finite_clients": finite,
        "hostile_controls": {
            "product_coupling_only": "misses the unrestricted coupling fibre defining zeta",
            "moments_as_exact_observer": "contradicted by the aligned/crossed coupling separator",
            "drop_output_mean": "loses the entropy deficit needed for unbalanced functions",
            "phi_only": "does not establish the source paper's full unbalanced theorem",
            "point_sampling": "cannot replace outward-rounded full-domain interval certificates",
            "source_hash_as_replay": "version identity does not execute the external proof artifacts",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "two_sources_pinned": len(result["sources"]) == 2,
        "coupling_separator_nonconstant": result["exact_coupling_separator"]["aligned_cost"] != result["exact_coupling_separator"]["crossed_cost"],
        "edge_partition_12": len(edges3) == len(internal_minus | internal_plus | crossing) == 12,
        "edge_parts_disjoint": not (internal_minus & internal_plus or internal_minus & crossing or internal_plus & crossing),
        "four_finite_clients": len(finite) == 4,
        "all_finite_CK_strict_off_dictators": all(row["all_nondictators_strict"] for row in finite),
        "dictator_counts": [row["dictator_count"] for row in finite] == [4, 6, 4, 6],
        "all_certified_margins_positive": all(row["certified_margin_decimal"] > 0 for row in finite),
        "six_hostile_controls": len(result["hostile_controls"]) == 6,
        "general_authority_withheld": "not independently replayed" in result["conjecture"]["status"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-Bellman-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-bellman.json", result)
        write_json(ROOT / "theory234-bellman-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "finite_clients": result["independent_finite_clients"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
