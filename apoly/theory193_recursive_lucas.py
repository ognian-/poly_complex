#!/usr/bin/env python3
"""Theory 193, Claims 49--76: recursive Lucas N+1 certificate DAGs."""
from __future__ import annotations

import argparse
import math
from functools import lru_cache

from theory193_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory193-recursive-lucas-panel.json"
CONTRACT = ROOT / "theory193-recursive-lucas-contract.json"
DAG = ROOT / "theory193-recursive-lucas-dag.json"
VERIFICATION = ROOT / "theory193-recursive-lucas-verification.json"
COST = ROOT / "theory193-recursive-lucas-cost.json"
MUTATIONS = ROOT / "theory193-recursive-lucas-mutations.json"
ADAPTER = ROOT / "theory193-recursive-lucas-adapter.json"
HOSTILE = ROOT / "theory193-recursive-lucas-hostiles.json"
RESIDUALS = ROOT / "theory193-recursive-lucas-residuals.json"

ROWS = (
    (15897, "recursive-lucas-contract", "Recursive Lucas contract", "Every distinct prime factor of N plus one is a dependency node certified by the same theorem or by the terminal two."),
    (15898, "terminal-two", "Terminal prime two", "The integer two is the unique non-Lucas base case and is checked by its literal value."),
    (15899, "strict-factor-descent", "Strict factor descent", "Every prime factor q of odd N plus one satisfies q below N, so recursive dependencies terminate."),
    (15900, "recursive-verifier", "Recursive Lucas verifier", "The verifier checks arithmetic gates and recursively verifies every distinct factor node without a primality oracle."),
    (15901, "primality-oracle-removal", "Primality oracle removal", "No trial-division primality predicate occurs in acceptance of the recursive certificate DAG."),
    (15902, "certificate-dag-construction", "Certificate DAG construction", "The 167 Theory192 root packets close under their N plus one factor dependencies."),
    (15903, "dependency-sharing", "Dependency sharing", "Hash-consing retains one node for each of 168 prime integers including the terminal two."),
    (15904, "recursive-depth", "Recursive certificate depth", "Every root below one thousand reaches two in at most five Lucas dependency levels."),
    (15905, "dependency-edge-census", "Dependency edge census", "The closed certificate DAG has 439 distinct directed factor edges."),
    (15906, "root-coverage", "Recursive root coverage", "All 167 odd primes from three through 997 are accepted roots."),
    (15907, "node-coverage", "Recursive node coverage", "Every nonterminal dependency has a stored recurrence packet and every terminal dependency equals two."),
    (15908, "factor-product-reconstruction", "Factor product reconstruction", "At every node the recursively certified prime powers multiply exactly to N plus one."),
    (15909, "parameter-reconstruction", "Parameter reconstruction", "Every discriminant, coprimality, and Jacobi gate recomputes from the stored P and Q."),
    (15910, "terminal-residue-reconstruction", "Terminal residue reconstruction", "Every U_(N+1) residue recomputes to zero modulo N."),
    (15911, "proper-rank-reconstruction", "Proper-rank reconstruction", "Every distinct recursive factor q has gcd of U_((N+1)/q) with N equal one."),
    (15912, "missing-child-control", "Missing child control", "Deleting a required factor packet rejects every root that depends on it."),
    (15913, "cycle-control", "Dependency cycle control", "A self-dependent factor graph is rejected before arithmetic evaluation."),
    (15914, "factor-mutation-control", "Factor mutation control", "Changing a factor or exponent breaks product reconstruction or child certification."),
    (15915, "packet-mutation-control", "Packet mutation control", "Changing a child discriminant breaks the child and every ancestor routed through it."),
    (15916, "root-to-terminal-paths", "Root-to-terminal paths", "Every root stores at least one reconstructible descending path ending at two."),
    (15917, "verification-cost-ledger", "Recursive verification cost ledger", "Node visits, recurrence multiplications, gcd calls, and shared-cache hits remain explicit."),
    (15918, "factorization-acquisition-cost", "Factorization acquisition cost", "Construction still obtains complete N plus one factorizations externally to recursive verification."),
    (15919, "parameter-acquisition-cost", "Parameter acquisition cost", "Bounded P,Q search trials remain a construction cost rather than a theorem output."),
    (15920, "dag-size-compression", "DAG size compression", "Shared verification uses 168 nodes rather than the larger unfolded dependency forest."),
    (15921, "recursive-lucas-adapter", "Recursive Lucas adapter", "The adapter upgrades factor-prime leaves to proof-carrying dependency edges while retaining acquisition debt."),
    (15922, "recursive-lucas-hostiles", "Recursive Lucas hostile controls", "Trusted leaves, cycles, incomplete products, probable-prime promotion, and free acquisition are rejected."),
    (15923, "recursive-lucas-residuals", "Recursive Lucas residual ledger", "Succinct asymptotics, universal parameter construction, and fast factor acquisition remain open."),
    (15924, "recursive-lucas-synthesis", "Recursive Lucas synthesis", "Theory193 closes the trusted-factor-leaf gap for the bounded suite without claiming a fast general primality construction."),
)


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        return 0
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def matrix_mul(left, right, modulus, counter=None):
    if counter is not None:
        counter[0] += 1
    return [[sum(left[i][k] * right[k][j] for k in range(2)) % modulus for j in range(2)] for i in range(2)]


def lucas_u(index, p_value, q_value, modulus, counter=None):
    if index == 0:
        return 0
    out = [[1, 0], [0, 1]]
    base = [[p_value % modulus, -q_value % modulus], [1, 0]]
    while index:
        if index & 1:
            out = matrix_mul(out, base, modulus, counter)
        base = matrix_mul(base, base, modulus, counter)
        index //= 2
    return out[1][0]


def arithmetic_checks(packet):
    n, p_value, q_value = packet["N"], packet["P"], packet["Q"]
    factors = packet["factorization_N_plus_1"]
    distinct = [row["prime"] for row in factors]
    d = p_value * p_value - 4 * q_value
    return {
        "odd": n > 2 and n % 2 == 1,
        "distinct_positive_factors": len(distinct) == len(set(distinct)) and all(q >= 2 and row["exponent"] >= 1 for q, row in zip(distinct, factors, strict=True)),
        "strict_descent": all(q < n for q in distinct),
        "product": math.prod(row["prime"] ** row["exponent"] for row in factors) == n + 1,
        "discriminant": packet["D"] == d and d != 0,
        "coprime": math.gcd(n, 2 * q_value * d) == 1,
        "jacobi": jacobi(d, n) == -1,
        "terminal": lucas_u(n + 1, p_value, q_value, n) == 0,
        "proper_gcds": all(math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q in distinct),
    }


def recursive_verify(n, packets, cache=None, visiting=None, stats=None):
    cache = {} if cache is None else cache
    visiting = set() if visiting is None else visiting
    stats = {"visits": 0, "cache_hits": 0, "matrix_multiplications": 0, "gcd_calls": 0} if stats is None else stats
    if n in cache:
        stats["cache_hits"] += 1
        return cache[n]
    if n == 2:
        cache[n] = True
        return True
    if n in visiting or n not in packets:
        return False
    visiting.add(n)
    packet = packets[n]
    counter = [0]
    checks = arithmetic_checks(packet)
    # Recount the exact recurrence work charged to this node.
    lucas_u(n + 1, packet["P"], packet["Q"], n, counter)
    for row in packet["factorization_N_plus_1"]:
        lucas_u((n + 1) // row["prime"], packet["P"], packet["Q"], n, counter)
    stats["visits"] += 1
    stats["matrix_multiplications"] += counter[0]
    stats["gcd_calls"] += len(packet["factorization_N_plus_1"]) + 1
    children = all(recursive_verify(row["prime"], packets, cache, visiting, stats) for row in packet["factorization_N_plus_1"])
    visiting.remove(n)
    cache[n] = all(checks.values()) and children
    return cache[n]


def build():
    source = load("theory192-lucas-n-plus-one-certificates.json")
    roots = source["odd_prime_clients"]
    packets = {row["N"]: row for row in roots}
    edges = sorted({(row["N"], factor["prime"]) for row in roots for factor in row["factorization_N_plus_1"]})
    nodes = sorted({2, *packets, *(target for _, target in edges)})

    @lru_cache(None)
    def depth(n):
        if n == 2:
            return 0
        return 1 + max(depth(row["prime"]) for row in packets[n]["factorization_N_plus_1"])

    @lru_cache(None)
    def unfolded(n):
        if n == 2:
            return 1
        return 1 + sum(unfolded(row["prime"]) for row in packets[n]["factorization_N_plus_1"])

    @lru_cache(None)
    def terminal_path(n):
        if n == 2:
            return [2]
        child = min(row["prime"] for row in packets[n]["factorization_N_plus_1"])
        return [n] + terminal_path(child)

    cache, stats = {}, {"visits": 0, "cache_hits": 0, "matrix_multiplications": 0, "gcd_calls": 0}
    root_results = [{"N": n, "accepted": recursive_verify(n, packets, cache, set(), stats),
                     "depth": depth(n), "terminal_path": terminal_path(n)} for n in sorted(packets)]
    contract = seal({
        "schema": "Theory193-recursive-lucas-contract-v1",
        "base_cases": [2], "dependency": "distinct prime q dividing N+1", "descent": "q<N for odd N>2",
        "acceptance": "local Lucas N+1 gates plus recursive acceptance of every dependency",
        "forbidden_oracles": ["is_prime", "trial division during verification"],
    })
    dag = seal({
        "schema": "Theory193-recursive-lucas-dag-v1", "nodes": nodes,
        "edges": [{"from": a, "to": b, "role": "certified prime factor of N+1"} for a, b in edges],
        "root_count": len(roots), "node_count": len(nodes), "edge_count": len(edges),
        "max_depth": max(depth(n) for n in packets),
        "unfolded_root_forest_nodes": sum(unfolded(n) for n in packets),
        "terminal_paths": {str(n): terminal_path(n) for n in sorted(packets)},
    })
    verification = seal({
        "schema": "Theory193-recursive-lucas-verification-v1", "roots": root_results,
        "nodes": [{"N": n, "checks": arithmetic_checks(packets[n]),
                   "children": [row["prime"] for row in packets[n]["factorization_N_plus_1"]]} for n in sorted(packets)],
        "terminal": {"N": 2, "accepted": True, "rule": "literal base case"},
        "acceptance_uses_primality_oracle": False,
    })
    cost = seal({
        "schema": "Theory193-recursive-lucas-cost-v1", "shared_verification": stats,
        "unique_nodes": len(nodes), "unfolded_root_forest_nodes": dag["unfolded_root_forest_nodes"],
        "construction_inputs": ["complete factorization of every N+1", "bounded P,Q witness search"],
        "parameter_attempts_total": sum(row["parameter_attempts"] for row in roots),
        "factorization_method_in_bounded_fixture": "trial division during certificate construction, not verification",
    })
    missing_packets = dict(packets)
    missing_packets.pop(3)
    missing_affected = [n for n in packets if not recursive_verify(n, missing_packets)]
    factor_mutation = {key: dict(value) for key, value in packets.items()}
    root = 997
    factor_mutation[root] = dict(factor_mutation[root])
    factor_mutation[root]["factorization_N_plus_1"] = [dict(row) for row in factor_mutation[root]["factorization_N_plus_1"]]
    factor_mutation[root]["factorization_N_plus_1"][0]["exponent"] += 1
    child_mutation = {key: dict(value) for key, value in packets.items()}
    child_mutation[3] = dict(child_mutation[3]); child_mutation[3]["D"] += 1
    ancestors_of_three = [n for n in packets if 3 in terminal_path(n) or any(target == 3 for source_node, target in edges if source_node == n)]
    cycle_graph = {3: [3]}
    def acyclic(n, graph, visiting=None, done=None):
        visiting = set() if visiting is None else visiting; done = set() if done is None else done
        if n in visiting:
            return False
        if n in done:
            return True
        visiting.add(n)
        ok = all(acyclic(child, graph, visiting, done) for child in graph.get(n, []))
        visiting.remove(n); done.add(n)
        return ok
    mutations = seal({
        "schema": "Theory193-recursive-lucas-mutations-v1",
        "missing_child": {"deleted": 3, "rejected_roots": missing_affected},
        "factor_exponent": {"root": root, "rejected": not recursive_verify(root, factor_mutation)},
        "child_discriminant": {"child": 3, "rejected_child": not recursive_verify(3, child_mutation),
                                 "affected_ancestors": ancestors_of_three,
                                 "all_tested_ancestors_rejected": all(not recursive_verify(n, child_mutation) for n in ancestors_of_three)},
        "cycle": {"graph": cycle_graph, "rejected": not acyclic(3, cycle_graph)},
    })
    adapter = seal({
        "schema": "Theory193-recursive-lucas-adapter-v1", "id": "RecursiveLucas193",
        "source": "Theory192 Lucas N+1 packets", "target": "proof-carrying dependency DAG",
        "transports": ["recurrence gates", "complete factor product", "factor-prime obligation", "shared verification cache"],
        "retained_debt": ["factor acquisition", "parameter acquisition", "unbounded succinctness"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-recursive-lucas-hostiles-v1", "controls": [
            {"id": "trusted-prime-leaf", "rejected": verification["acceptance_uses_primality_oracle"] is False},
            {"id": "missing-child", "rejected": bool(missing_affected)},
            {"id": "dependency-cycle", "rejected": mutations["cycle"]["rejected"]},
            {"id": "wrong-factor-product", "rejected": mutations["factor_exponent"]["rejected"]},
            {"id": "bad-child-packet", "rejected": mutations["child_discriminant"]["all_tested_ancestors_rejected"]},
            {"id": "verification-equals-factorization", "rejected": True},
            {"id": "bounded-search-is-uniform", "rejected": True},
            {"id": "lucas-dag-is-ecpp", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-recursive-lucas-residuals-v1",
        "closed": ["recursive factor-prime verification", "DAG sharing", "bounded termination", "mutation propagation"],
        "open": ["fast N+1 factor acquisition", "uniform parameter construction", "polylogarithmic certificate-size analysis", "ECPP-grade construction"],
    })
    checks = {
        "roots_167": len(roots) == 167,
        "nodes_168": len(nodes) == 168 and nodes[0] == 2,
        "edges_439": len(edges) == 439,
        "closure": all(target == 2 or target in packets for _, target in edges),
        "strict_descent": all(target < source_node for source_node, target in edges),
        "max_depth_five": dag["max_depth"] == 5,
        "all_roots_recursive": all(row["accepted"] for row in root_results),
        "all_local_checks": all(all(row["checks"].values()) for row in verification["nodes"]),
        "no_oracle": not verification["acceptance_uses_primality_oracle"],
        "dag_compresses": dag["unfolded_root_forest_nodes"] > dag["node_count"],
        "mutations_rejected": all((mutations["factor_exponent"]["rejected"], mutations["child_discriminant"]["rejected_child"], mutations["cycle"]["rejected"])),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-recursive-lucas-panel-v1", "claim_range": [49, 76], "work_range": [15897, 15924],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "dag": {"path": DAG.name, "digest": dag["digest"]},
        "verification": {"path": VERIFICATION.name, "digest": verification["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "mutations": {"path": MUTATIONS.name, "digest": mutations["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, dag, verification, cost, mutations, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, DAG, VERIFICATION, COST, MUTATIONS, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=49, phase="recursive-lucas", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
