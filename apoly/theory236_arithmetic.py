#!/usr/bin/env python3
"""Guard-complete bounded AKS and monoid-with-zero factor clients."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from functools import reduce

from theory236_common import ROOT, finalize_panel, seal, write_json


def prime_factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, math.isqrt(n) + 1))


def perfect_power_witness(n):
    for exponent in range(2, n.bit_length() + 1):
        lo, hi = 2, 1 << ((n.bit_length() + exponent - 1) // exponent)
        while lo <= hi:
            base = (lo + hi) // 2
            value = base ** exponent
            if value == n:
                return [base, exponent]
            if value < n:
                lo = base + 1
            else:
                hi = base - 1
    return None


def order_mod(n, r):
    if math.gcd(n, r) != 1:
        return None
    value = 1
    for order in range(1, r + 1):
        value = value * n % r
        if value == 1:
            return order
    raise AssertionError("finite unit order missing")


def euler_phi(n):
    result = n
    for p in prime_factors(n):
        result = result // p * (p - 1)
    return result


def find_aks_r(n):
    threshold = math.ceil(math.log2(n) ** 2)
    for r in range(2, 5000):
        order = order_mod(n, r)
        if order is not None and order > threshold:
            return r, order, threshold
    raise RuntimeError("bounded r search exhausted")


def poly_mul(left, right, modulus, degree):
    out = [0] * degree
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if b:
                out[(i + j) % degree] = (out[(i + j) % degree] + a * b) % modulus
    return out


def poly_pow(base, exponent, modulus, degree):
    out = [1] + [0] * (degree - 1)
    while exponent:
        if exponent & 1:
            out = poly_mul(out, base, modulus, degree)
        base = poly_mul(base, base, modulus, degree)
        exponent //= 2
    return out


def aks_polynomial_holds(n, r, a):
    base = [0] * r
    base[0] = a % n
    base[1 % r] = (base[1 % r] + 1) % n
    left = poly_pow(base, n, n, r)
    right = [0] * r
    right[0] = a % n
    right[n % r] = (right[n % r] + 1) % n
    return left == right


def aks_packet(n, *, perfect_power=True, gcd_guard=True, order_guard=True,
               full_range=True):
    if n < 2:
        return {"n": n, "prime": False, "stage": "below-two"}
    witness = perfect_power_witness(n)
    if perfect_power and witness:
        return {"n": n, "prime": False, "stage": "perfect-power",
                "witness": witness}
    if order_guard:
        r, order, threshold = find_aks_r(n)
    else:
        r, order, threshold = 2, order_mod(n, 2), math.ceil(math.log2(n) ** 2)
    if gcd_guard:
        for a in range(2, min(r, n - 1) + 1):
            divisor = math.gcd(a, n)
            if 1 < divisor < n:
                return {"n": n, "prime": False, "stage": "gcd",
                        "divisor": divisor, "r": r, "order": order,
                        "order_threshold": threshold}
    if n <= r:
        return {"n": n, "prime": True, "stage": "small-n", "r": r,
                "order": order, "order_threshold": threshold}
    limit = math.floor(math.sqrt(euler_phi(r)) * math.log2(n)) if full_range else 1
    for a in range(1, limit + 1):
        if not aks_polynomial_holds(n, r, a):
            return {"n": n, "prime": False, "stage": "polynomial",
                    "failed_a": a, "range": limit, "r": r,
                    "order": order, "order_threshold": threshold}
    return {"n": n, "prime": True, "stage": "all-guards-pass",
            "range": limit, "r": r, "order": order,
            "order_threshold": threshold}


def single_fold_holds(n):
    return aks_polynomial_holds(n, 2, 1)


def first_false_positive(bound, **options):
    for n in range(2, bound + 1):
        if aks_packet(n, **options)["prime"] and not is_prime(n):
            return n
    return None


def bounded_aks(bound=200):
    rows = [aks_packet(n) for n in range(2, bound + 1)]
    mismatches = [row["n"] for row in rows if row["prime"] != is_prime(row["n"])]
    stages = Counter(row["stage"] for row in rows)
    single_passers = [n for n in range(2, 701) if not is_prime(n) and single_fold_holds(n)]
    ablations = {
        "single_r2_a1": single_passers[:12],
        "without_perfect_power": first_false_positive(bound, perfect_power=False),
        "without_gcd_guard": first_false_positive(bound, gcd_guard=False),
        "without_order_guard": first_false_positive(700, order_guard=False),
        "only_one_polynomial": first_false_positive(700, full_range=False),
    }
    return {
        "bound": bound, "clients": rows, "mismatches": mismatches,
        "stage_counts": dict(sorted(stages.items())),
        "single_fold_composite_passers_below_701": single_passers,
        "guard_ablations_first_false_positive": ablations,
        "guard_packet": ["perfect-power", "multiplicative-order",
                         "gcd-coprimality", "polynomial-range", "cyclic-polynomial"],
        "authority": "exact bounded execution of the guarded AKS decision procedure; the general AKS correctness theorem is source-level background, not reproved here",
    }


def idempotents(n):
    return [value for value in range(n) if value * value % n == value]


def idempotent_factor_witness(n, value):
    left, right = math.gcd(value, n), math.gcd(value - 1, n)
    return {"idempotent": value, "gcd_e_n": left, "gcd_e_minus_1_n": right,
            "product_is_n": left * right == n, "coprime": math.gcd(left, right) == 1,
            "nontrivial": 1 < left < n and 1 < right < n}


def functional_graph(n, exponent=2, units_only=False):
    vertices = [x for x in range(n) if not units_only or math.gcd(x, n) == 1]
    successor = {x: pow(x, exponent, n) for x in vertices}
    cycles, seen = [], set()
    for start in vertices:
        if start in seen:
            continue
        path, positions, current = [], {}, start
        while current not in seen and current not in positions:
            positions[current] = len(path); path.append(current); current = successor[current]
        if current in positions:
            cycles.append(path[positions[current]:])
        seen.update(path)
    return {"vertices": len(vertices), "cycles": sorted([sorted(cycle) for cycle in cycles]),
            "fixed_points": sorted(x for x in vertices if successor[x] == x)}


def prime_power_factors(n):
    return [(prime, exponent, prime ** exponent)
            for prime, exponent in prime_factors(n).items()]


def valuation(value, prime):
    if value == 0:
        return 10**6
    out = 0
    while value % prime == 0:
        out += 1; value //= prime
    return out


def multiplicative_order(value, modulus):
    if modulus == 1:
        return 1
    current = value % modulus
    for order in range(1, euler_phi(modulus) + 1):
        if current == 1:
            return order
        current = current * value % modulus
    raise AssertionError("unit order missing")


def lcm(left, right):
    return left // math.gcd(left, right) * right


def power_orbit(value, exponent, modulus):
    path, positions, current = [], {}, value % modulus
    while current not in positions:
        positions[current] = len(path); path.append(current)
        current = pow(current, exponent, modulus)
    return path, positions[current], len(path) - positions[current]


def predicted_power_orbit(value, exponent, modulus):
    tails, periods, unit_orders, support_components = [], [], [], []
    for prime, power, component_modulus in prime_power_factors(modulus):
        component = value % component_modulus
        if component % prime == 0:
            v = valuation(component, prime)
            tail = 0
            while exponent ** tail * v < power:
                tail += 1
            tails.append(tail); periods.append(1); support_components.append((component_modulus, 0))
        else:
            order = multiplicative_order(component, component_modulus)
            unit_orders.append(order); support_components.append((component_modulus, 1))
            parallel, perpendicular = 1, order
            for factor, multiplicity in prime_factors(order).items():
                if exponent % factor == 0:
                    parallel *= factor ** multiplicity
                    perpendicular //= factor ** multiplicity
            tail = 0
            for factor, multiplicity in prime_factors(parallel).items():
                tail = max(tail, math.ceil(multiplicity / valuation(exponent, factor)))
            tails.append(tail)
            periods.append(multiplicative_order(exponent % perpendicular, perpendicular))
    global_tail = max(tails, default=0)
    global_period = reduce(lcm, periods, 1)
    # The support idempotent is recovered by direct CRT search only for the
    # small exact audit range; its characterization is the order condition.
    support = next(candidate for candidate in range(modulus)
                   if all(candidate % component_modulus == bit
                          for component_modulus, bit in support_components))
    contains_support = all(not prime_factors(order) or
                           all(exponent % prime == 0 for prime in prime_factors(order))
                           for order in unit_orders)
    return global_tail, global_period, support, contains_support


def monoid_power_theorem(bound=80, max_exponent=8):
    clients, mismatches, idempotent_mismatches = 0, [], []
    hostile = None
    for modulus in range(2, bound + 1):
        for exponent in range(2, max_exponent + 1):
            for value in range(modulus):
                path, tail, period = power_orbit(value, exponent, modulus)
                ptail, pperiod, support, predicted_contains = predicted_power_orbit(value, exponent, modulus)
                cycle = path[tail:]
                clients += 1
                if (tail, period) != (ptail, pperiod):
                    mismatches.append([modulus, exponent, value, tail, period, ptail, pperiod])
                if (support in cycle) != predicted_contains:
                    idempotent_mismatches.append([modulus, exponent, value, support, cycle])
                if (modulus, exponent, value) == (15, 3, 3):
                    hostile = {"modulus": 15, "exponent": 3, "start": 3,
                               "orbit": path, "support_idempotent": support,
                               "support_reached": support in cycle}
    return {"theorem": "CRT prime-power components give the power-map tail by valuation/order maxima and the period by their lcm",
            "idempotent_criterion": "the eventual cycle contains the CRT support idempotent iff every surviving unit order is exponent-smooth",
            "clients": clients, "modulus_bound": bound, "exponent_bound": max_exponent,
            "tail_period_mismatches": mismatches,
            "idempotent_criterion_mismatches": idempotent_mismatches,
            "hostile_m15_x3_k3": hostile,
            "authority": "exact for Z/m power maps; not an arbitrary finite or noncommutative monoid theorem"}


def radical(n):
    return math.prod(prime_factors(n))


def v2(n):
    value = 0
    while n and n % 2 == 0:
        value += 1; n //= 2
    return value


def cyclotomic_values_at_two(bound=120):
    values = {1: 1}
    # 2^n-1 = product_{d|n} Phi_d(2).
    for n in range(2, max(bound, 341) + 1):
        proper = [d for d in range(1, n) if n % d == 0]
        denominator = math.prod(values[d] for d in proper)
        values[n] = (2 ** n - 1) // denominator
    clients, mismatches = [], []
    for n in range(2, bound + 1):
        factors = prime_factors(n)
        squarefree = all(exponent == 1 for exponent in factors.values())
        expected_minus = n // radical(n)
        expected_plus = min(factors) if squarefree else 1
        row = {"n": n, "Phi_n_2": str(values[n]),
               "v2_minus": v2(values[n] - 1), "expected_minus": expected_minus,
               "v2_plus": v2(values[n] + 1), "expected_plus": expected_plus,
               "squarefree": squarefree}
        clients.append(row)
        if row["v2_minus"] != expected_minus or row["v2_plus"] != expected_plus:
            mismatches.append(row)
    return {"theorem": "v2(Phi_n(2)-1)=n/rad(n); v2(Phi_n(2)+1) is the least prime factor for squarefree n and one otherwise",
            "bound": bound, "clients": clients, "mismatches": mismatches,
            "pseudoprime_341_observer": {"n": 341, "v2_minus": v2(values[341]-1),
                                          "v2_plus": v2(values[341]+1),
                                          "expected_plus": 11},
            "hostile_n15": next(row for row in clients if row["n"] == 15),
            "efficiency_guard": "computing Phi_n(2) explicitly is not an efficient integer-factorization algorithm"}


def monoid_packet(bound=200):
    clients, all_count, all_witness = [], True, True
    for n in range(2, bound + 1):
        values = idempotents(n)
        expected = 2 ** len(prime_factors(n))
        witnesses = [idempotent_factor_witness(n, value)
                     for value in values if value not in (0, 1)]
        all_count &= len(values) == expected
        all_witness &= all(row["product_is_n"] and row["coprime"] and row["nontrivial"]
                           for row in witnesses)
        clients.append({"n": n, "distinct_primes": len(prime_factors(n)),
                        "idempotents": values, "expected_count": expected,
                        "factor_witnesses": witnesses})
    example = next(row for row in clients if row["n"] == 15)
    return {
        "bound": bound, "clients": clients,
        "idempotent_count_theorem_checked": all_count,
        "all_nontrivial_idempotents_factor": all_witness,
        "n15": {"idempotents": example["idempotents"],
                "full_monoid_square_graph": functional_graph(15),
                "unit_square_graph": functional_graph(15, units_only=True),
                "factor_witnesses": example["factor_witnesses"]},
        "theorem": "e^2=e mod n with e not 0 or 1 yields the coprime factor pair gcd(e,n), gcd(e-1,n); the number of idempotents is 2^omega(n)",
        "complexity_guard": "enumerating the monoid or its idempotents is not an efficient factoring algorithm; a nontrivial idempotent already contains factor information",
    }


def build(write=False):
    aks = bounded_aks()
    monoid = monoid_packet()
    powers = monoid_power_theorem()
    cyclotomic = cyclotomic_values_at_two()
    result = seal({
        "schema": "Theory236-arithmetic-v1",
        "BoundedAKS": aks,
        "MonoidZeroFactorization": monoid,
        "MonoidPowerMapTheorem": powers,
        "CyclotomicFactorObserver": cyclotomic,
        "interaction": "transient-cycle and automata coordinates may schedule guarded tests, but none replaces the full AKS packet or manufactures a nontrivial idempotent",
        "hostile_controls": {
            "one_quotient": aks["single_fold_composite_passers_below_701"],
            "unit_group_only": "for n=15 the unit square graph sees fixed point 1 but omits idempotents 6 and 10",
            "idempotent_support_only": "the actual residue value is required for gcd extraction",
            "bounded_to_general": "finite agreement through the declared bound is not the general AKS correctness theorem",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "bounded_AKS_matches_trial_division": not aks["mismatches"],
        "single_fold_has_composite_passers": aks["single_fold_composite_passers_below_701"][:3] == [341, 561, 645],
        # An ablation need not manufacture a bounded false positive: the other
        # guards can redundantly reject the same client.  Preserve that negative
        # result instead of tuning the range until a counterexample appears.
        "perfect_power_ablation_recorded": "without_perfect_power" in aks["guard_ablations_first_false_positive"],
        "gcd_guard_has_witness": aks["guard_ablations_first_false_positive"]["without_gcd_guard"] is not None,
        "order_guard_has_witness": aks["guard_ablations_first_false_positive"]["without_order_guard"] is not None,
        "range_ablation_negative_receipt": "only_one_polynomial" in aks["guard_ablations_first_false_positive"],
        "idempotent_count_through_bound": monoid["idempotent_count_theorem_checked"],
        "idempotents_extract_factors": monoid["all_nontrivial_idempotents_factor"],
        "n15_full_idempotents": monoid["n15"]["idempotents"] == [0, 1, 6, 10],
        "unit_graph_omits_factor_idempotents": monoid["n15"]["unit_square_graph"]["fixed_points"] == [1],
        "power_map_clients": powers["clients"] > 20000,
        "power_tail_period_exact": not powers["tail_period_mismatches"],
        "power_idempotent_criterion_exact": not powers["idempotent_criterion_mismatches"],
        "hostile_orbit_misses_idempotent": not powers["hostile_m15_x3_k3"]["support_reached"],
        "cyclotomic_119_clients": len(cyclotomic["clients"]) == 119,
        "cyclotomic_valuations_exact": not cyclotomic["mismatches"],
        "cyclotomic_341_extracts_11": cyclotomic["pseudoprime_341_observer"]["v2_plus"] == 11,
        "cyclotomic_n15_not_prime_certificate": cyclotomic["hostile_n15"]["v2_minus"] == 1,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory236-arithmetic-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-arithmetic.json", result)
        write_json(ROOT / "theory236-arithmetic-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "AKS_clients": len(result["BoundedAKS"]["clients"]),
                      "AKS_ablations": result["BoundedAKS"]["guard_ablations_first_false_positive"],
                      "monoid_clients": len(result["MonoidZeroFactorization"]["clients"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
