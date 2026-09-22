#!/usr/bin/env python3
"""Independent reconstruction of the finite Theory 236 core."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter, deque
from pathlib import Path

from theory236_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def pascal(k, order=8):
    return [[math.comb(r, q) * k ** (r-q) if q <= r else 0
             for q in range(order + 1)] for r in range(order + 1)]


def pascal_check():
    return all(mm(pascal(k), pascal(l)) == pascal(k + l)
               for k in range(-3, 4) for l in range(-3, 4))


def prime_factors(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: out[n] = 1
    return out


def v2(n):
    out = 0
    while n and n % 2 == 0:
        out += 1; n //= 2
    return out


def cyclotomic(bound=120):
    values = {1: 1}
    for n in range(2, 342):
        values[n] = (2**n - 1) // math.prod(values[d] for d in range(1, n) if n % d == 0)
    rows = []
    for n in range(2, bound + 1):
        fs = prime_factors(n); rad = math.prod(fs)
        rows.append(v2(values[n]-1) == n//rad and
                    v2(values[n]+1) == (min(fs) if all(e == 1 for e in fs.values()) else 1))
    return {"clients": len(rows), "all_exact": all(rows),
            "factor_341": v2(values[341]+1), "hostile_15": v2(values[15]-1)}


def idempotents(bound=120):
    return all(len([x for x in range(n) if x*x % n == x]) == 2**len(prime_factors(n))
               for n in range(2, bound + 1))


def append_graph(base, modulus):
    adjacency = [[0]*modulus for _ in range(modulus)]
    for source in range(modulus):
        for digit in range(base):
            adjacency[source][(base*source+digit) % modulus] += 1
    reached = {0}; queue = deque([0])
    while queue:
        source = queue.popleft()
        for target, count in enumerate(adjacency[source]):
            if count and target not in reached:
                reached.add(target); queue.append(target)
    columns = [sum(adjacency[i][j] for i in range(modulus)) for j in range(modulus)]
    symmetric = adjacency == [list(row) for row in zip(*adjacency)]
    predicted = any(modulus and value % modulus == 0 for value in (base-1, base, base+1))
    return len(reached) == modulus, columns == [base]*modulus, symmetric == predicted


def entropy_clients():
    rows = []
    for counts in ([1,1,1,1], [2,1,1,1], [2,2,2,2]):
        total = sum(counts)
        loss = sum((c/total)*math.log2(c) for c in counts)
        rows.append(loss)
    return rows


def truncated_counts():
    return [sum(math.comb(4, odd)*(length-odd+1)
                for odd in range(min(4, length)+1)) for length in range(4)]


def build(write=False):
    parents = {path: load(path) for path in
               ("theory236-response.json", "theory236-arithmetic.json", "theory236-dynamics.json",
                "theory236-trajectory-policy.json", "theory236-corpus.json", "theory236-search.json",
                "theory236-adjudication.json")}
    append_rows = [append_graph(b, m) for b in range(2, 11) for m in range(2, 31)]
    cy = cyclotomic(); entropy = entropy_clients()
    model_path = Path(load("theory236-trajectory-policy.json")["training"]["external_path"])
    model_hash = hashlib.sha256(model_path.read_bytes()).hexdigest()
    oracle = load("theory236-trajectory-policy.json")["bounded_exact_extraction"]["clients"]
    result = seal({"schema": "Theory236-independent-reconstruction-v1",
                   "parent_digests": {path: row["digest"] for path, row in parents.items()},
                   "pascal": {"order": 8, "integer_pairs": 49, "representation_exact": pascal_check()},
                   "arithmetic": {"idempotent_count_through_120": idempotents(),
                                  "pseudoprimes": {n: pow(2, n-1, n) for n in (341,561,645)},
                                  "cyclotomic": cy},
                   "append": {"clients": len(append_rows),
                              "strong_uniform_reversible_exact": all(all(row) for row in append_rows)},
                   "entropy_losses": entropy,
                   "congruence": {"source": 27**4, "target": 9**4, "fibre": 3**4,
                                  "composite_fibre": 3**8},
                   "cdga_word_counts": truncated_counts(),
                   "policy": {"model_sha256": model_hash,
                              "oracle_clients": len(oracle),
                              "oracle_regrets": [r["regret"] for r in oracle]},
                   "search": {"rules": parents["theory236-search.json"]["rule_count"],
                              "candidates": parents["theory236-search.json"]["retained_candidate_count"]},
                   "adjudication": parents["theory236-adjudication.json"]["summary"],
                   "authority": "independent finite reconstruction; it neither replays source theorems nor upgrades conditional native receivers"})
    checks = {"all_parents_valid": all(valid_digest(row) for row in parents.values()),
              "pascal_representation": result["pascal"]["representation_exact"],
              "idempotent_count": result["arithmetic"]["idempotent_count_through_120"],
              "three_pseudoprimes": set(result["arithmetic"]["pseudoprimes"].values()) == {1},
              "cyclotomic_119": cy["clients"] == 119 and cy["all_exact"] and cy["factor_341"] == 11,
              "cyclotomic_hostile": cy["hostile_15"] == 1,
              "append_261_clients": result["append"]["clients"] == 261 and result["append"]["strong_uniform_reversible_exact"],
              "entropy_0_two_fifths_one": all(abs(a-b) < 1e-12 for a,b in zip(entropy, [0,0.4,1])),
              "congruence_counts": result["congruence"] == {"source":531441,"target":6561,"fibre":81,"composite_fibre":6561},
              "cdga_counts": result["cdga_word_counts"] == [1,6,17,32],
              "model_hash_matches": model_hash == parents["theory236-trajectory-policy.json"]["training"]["model_sha256"],
              "oracle_exact_and_exposes_regret": len(oracle) == 8 and all(r["oracle"]["exact"] for r in oracle) and max(r["regret"] for r in oracle) == 2,
              "search_counts": result["search"] == {"rules":542,"candidates":61},
              "adjudication_complete": result["adjudication"]["search_candidates"] == 61 and result["adjudication"]["corpus_candidates"] == 12}
    panel = finalize_panel({"schema": "Theory236-reconstruction-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-independent-reconstruction.json", result)
        write_json(ROOT / "theory236-reconstruction-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "pascal": result["pascal"],
                      "arithmetic": result["arithmetic"], "append": result["append"],
                      "policy": result["policy"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
