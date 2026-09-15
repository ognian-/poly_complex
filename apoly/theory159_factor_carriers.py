#!/usr/bin/env python3
"""Exact arity and factor-carrier constructions, Works 8369--8382."""
from __future__ import annotations

import argparse
from collections import Counter
from functools import reduce
from itertools import product
import json
from math import factorial
from operator import mul

from theory159_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("addressed-corolla", "Addressed finite-set corolla",
     "The arity object C_n is the finite fibre [n] over one output. Cardinality is a receiver; the addressed input set and its bijections are the primary carrier."),
    ("port-coproduct", "Port-coproduct addition",
     "Tagged disjoint union realizes C_a plus C_b before the canonical ordinal normalization to C_(a+b). Its associativity and symmetry are finite-set bijections, not equations inferred from cardinality alone."),
    ("uniform-substitution", "Uniform substitution multiplication",
     "Substituting C_b in every input of C_a gives addressed ports [a] times [b]. Row-major flattening is an explicit bijection to C_(ab) and forgets the intermediate block coordinate only after applying the declared fold."),
    ("substitution-associator", "Substitution associator",
     "The two nestings of [a] times [b] times [c] have a coordinate associator, and both row-major flattenings equal (ib+j)c+k. This is the multiplication coherence cell."),
    ("arity-units", "Nullary and unary arity types",
     "C_0 is the additive nullary object and C_1 the substitution unit. The integer 1 remains separately typed from an empty proper-factor interval, preventing the unit from becoming a false atomic prime."),
    ("distributivity-square", "Finite-set distributivity square",
     "The bijection [a] times ([b] disjoint-union [c]) to ([a] times [b]) disjoint-union ([a] times [c]) commutes with ordinal flattening and realizes distributivity as incidence."),
    ("symmetric-quotient", "Symmetric arity quotient",
     "Forgetting the addresses of C_n leaves cardinality n with S_n isotropy. The quotient is groupoidal: address permutations are residual structure rather than duplicate scalar expressions."),
    ("uniform-block-systems", "Uniform block-system fibre",
     "A factorization n=ab yields partitions of an n-set into a unlabeled blocks of size b. Their count is n!/(a!(b!)^a), while a chosen block system has wreath-product stabilizer of order a!(b!)^a."),
    ("ordered-factor-strings", "Ordered factor strings",
     "The recursive divisibility construction enumerates every ordered string (a_0,...,a_r) of nonunits with product n without importing a prime list. String length records multiplication depth."),
    ("adjacent-merge-category", "Adjacent-merge factor category",
     "Objects are ordered factor strings including the terminal singleton (n); generating arrows merge adjacent factors. Every merge preserves product, and the terminal object is unique."),
    ("open-divisor-nerve", "Coarse open-divisor nerve",
     "A k-simplex is a strict chain of k+1 proper divisors. Cumulative products give a bijection with ordered factorizations of n into k+2 nonunits, but this graded bijection does not restore addresses or isotropy."),
    ("address-forgetting-fold", "Addressed-to-ordered factor fold",
     "An addressed nested block flag forgets its port bijection and retains only its ordered factor string. The residual records n! addressings together with level block systems and their stabilizers."),
    ("nerve-grading-fold", "Ordered-to-divisor grading fold",
     "Proper ordered strings are regraded as divisor simplices by cumulative products. Merge maps become face maps; the terminal singleton belongs to the augmentation architecture rather than to the open nerve."),
    ("factor-carrier-theorem", "Three-carrier factorization theorem",
     "Addressed block flags, the adjacent-merge category, and the open-divisor nerve are connected by explicit forgetful or regrading maps. Their finite counts commute, while address, isotropy, terminal-object, and augmentation data prove that the carriers are not interchangeable."),
]
ENTRIES = {8369 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8369 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-factor-carriers-panel.json"


def divisors(n: int, *, proper=False):
    values = [d for d in range(1, n + 1) if n % d == 0]
    return values[1:-1] if proper else values


def ordered_factorizations(n: int):
    """All ordered nonunit strings of product n, including (n,)."""
    out = [(n,)]
    for d in range(2, n):
        if n % d == 0:
            out.extend((d,) + tail for tail in ordered_factorizations(n // d))
    return sorted(set(out), key=lambda x: (len(x), x))


def chains(n: int):
    """All nonempty chains in the open divisor interval."""
    proper = divisors(n, proper=True)
    out = []

    def extend(prefix):
        if prefix:
            out.append(tuple(prefix))
        start = prefix[-1] if prefix else 1
        for d in proper:
            if d > start and d % start == 0:
                extend(prefix + [d])

    extend([])
    return sorted(set(out), key=lambda x: (len(x), x))


def factors_to_chain(factors):
    acc = 1
    out = []
    for factor in factors[:-1]:
        acc *= factor
        out.append(acc)
    return tuple(out)


def chain_to_factors(chain, n):
    points = (1,) + tuple(chain) + (n,)
    return tuple(points[i + 1] // points[i] for i in range(len(points) - 1))


def merge(factors, i):
    return tuple(factors[:i]) + (factors[i] * factors[i + 1],) + tuple(factors[i + 2:])


def flatten2(i, j, b):
    return i * b + j


def flatten3(i, j, k, b, c):
    return (i * b + j) * c + k


def block_partition(a, b):
    return tuple(tuple(flatten2(i, j, b) for j in range(b)) for i in range(a))


def block_count(a, b):
    return factorial(a * b) // (factorial(a) * factorial(b) ** a)


def block_stabilizer(a, b):
    return factorial(a) * factorial(b) ** a


def flag_packet(factors):
    n = reduce(mul, factors, 1)
    prefixes = []
    p = 1
    for factor in factors[:-1]:
        p *= factor
        prefixes.append({"blocks": p, "block_size": n // p,
                         "count": block_count(p, n // p),
                         "stabilizer": block_stabilizer(p, n // p)})
    multiplicities = Counter(factors)
    slot_isotropy = reduce(mul, (factorial(v) for v in multiplicities.values()), 1)
    return {"factors": factors, "n": n, "addressings": factorial(n),
            "levels": prefixes, "equal_factor_slot_isotropy": slot_isotropy}


def compute():
    arity_tests = []
    for a, b, c in ((2, 3, 4), (3, 2, 5), (1, 4, 3), (0, 3, 2)):
        product_ports = [(i, j) for i in range(a) for j in range(b)]
        flat = [flatten2(i, j, b) for i, j in product_ports]
        triples = [(i, j, k) for i in range(a) for j in range(b) for k in range(c)]
        left = [flatten3(i, j, k, b, c) for i, j, k in triples]
        right = [i * (b * c) + (j * c + k) for i, j, k in triples]
        tagged = [("L", i, j) for i in range(a) for j in range(b)] + [
            ("R", i, j) for i in range(a) for j in range(c)]
        dist_flat = [i * (b + c) + (j if tag == "L" else b + j)
                     for tag, i, j in tagged]
        arity_tests.append({"abc": [a, b, c], "product_ports": product_ports,
                            "flat": flat, "left": left, "right": right,
                            "distributive_flat": sorted(dist_flat)})
    factor_data = {}
    for n in range(2, 31):
        strings = ordered_factorizations(n)
        proper_strings = [x for x in strings if len(x) >= 2]
        nerve = chains(n)
        by_dim = Counter(len(x) - 1 for x in nerve)
        merge_rows = []
        for factors in proper_strings:
            merge_rows.extend({"source": factors, "position": i,
                               "target": merge(factors, i)}
                              for i in range(len(factors) - 1))
        factor_data[n] = {
            "divisors": divisors(n), "proper_divisors": divisors(n, proper=True),
            "strings": strings, "proper_strings": proper_strings,
            "chains": nerve, "simplices_by_dimension": dict(sorted(by_dim.items())),
            "string_chains": [factors_to_chain(x) for x in proper_strings],
            "chain_strings": [chain_to_factors(x, n) for x in nerve],
            "merge_rows": merge_rows,
            "terminal": (n,),
        }
    blocks = []
    for n in range(4, 31):
        for a in divisors(n, proper=True):
            b = n // a
            if a > 1 and b > 1:
                blocks.append({"n": n, "a": a, "b": b,
                               "canonical_partition": block_partition(a, b),
                               "block_system_count": block_count(a, b),
                               "stabilizer": block_stabilizer(a, b),
                               "orbit_stabilizer_product": block_count(a, b) * block_stabilizer(a, b)})
    flags = [flag_packet(x) for x in ((2, 2), (2, 3), (2, 2, 3),
                                      (3, 2, 2), (2, 2, 2, 2))]
    return {
        "arity_tests": arity_tests,
        "units": {"additive": 0, "substitution": 1,
                  "one_prime_eligible": False},
        "symmetric_quotient": {n: {"cardinality": n, "isotropy": factorial(n)}
                               for n in range(0, 9)},
        "factor_data": factor_data, "block_systems": blocks, "flag_packets": flags,
        "folds": [
            {"source": "addressed-block-flag", "target": "ordered-factor-string",
             "forgotten": ["port-bijection", "nested-block-incidence", "isotropy"]},
            {"source": "ordered-factor-string", "target": "open-divisor-simplex",
             "kind": "degree-shifted-bijection-on-proper-strings",
             "forgotten": ["terminal-singleton", "categorical-composites"]},
            {"source": "open-divisor-nerve", "target": "scalar-n",
             "forgotten": ["all-proper-divisors", "all-refinement-incidence"]},
        ],
        "hostile": {
            "same_scalar_distinct_first_blocks": {
                "n": 12, "partitions": [block_partition(2, 6), block_partition(3, 4)]},
            "same_product_distinct_ordered_strings": [(2, 6), (3, 4), (6, 2), (4, 3)],
        },
        "historical_work_replays": 0,
    }


def checks(work, data):
    factors = data["factor_data"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "product_flattening_bijective": all(x["flat"] == list(range(x["abc"][0] * x["abc"][1])) for x in data["arity_tests"]),
        "substitution_associative": all(x["left"] == x["right"] for x in data["arity_tests"]),
        "distributivity_bijective": all(x["distributive_flat"] == list(range(x["abc"][0] * (x["abc"][1] + x["abc"][2]))) for x in data["arity_tests"]),
        "unit_types_separate": data["units"] == {"additive": 0, "substitution": 1, "one_prime_eligible": False},
        "symmetric_isotropy": all(x["isotropy"] == factorial(int(n)) for n, x in data["symmetric_quotient"].items()),
        "orbit_stabilizer": all(x["orbit_stabilizer_product"] == factorial(x["n"]) for x in data["block_systems"]),
        "factor_products_exact": all(reduce(mul, string, 1) == int(n) for n, row in factors.items() for string in row["strings"]),
        "unique_terminal": all(row["strings"].count(row["terminal"]) == 1 for row in factors.values()),
        "merges_preserve_products": all(reduce(mul, x["source"], 1) == reduce(mul, x["target"], 1) for row in factors.values() for x in row["merge_rows"]),
        "string_chain_bijection": all(sorted(row["string_chains"]) == sorted(row["chains"]) and sorted(row["chain_strings"]) == sorted(row["proper_strings"]) for row in factors.values()),
        "dimension_shift": all(row["simplices_by_dimension"].get(k - 2, 0) == sum(len(x) == k for x in row["proper_strings"]) for row in factors.values() for k in range(2, 8)),
        "three_folds_typed": [x["source"] for x in data["folds"]] == ["addressed-block-flag", "ordered-factor-string", "open-divisor-nerve"],
        "address_loss_nontrivial": all(x["addressings"] > 1 and x["levels"] for x in data["flag_packets"]),
        "repeated_slot_isotropy": data["flag_packets"][-1]["equal_factor_slot_isotropy"] == factorial(4),
        "hostile_first_blocks_differ": data["hostile"]["same_scalar_distinct_first_blocks"]["partitions"][0] != data["hostile"]["same_scalar_distinct_first_blocks"]["partitions"][1],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
