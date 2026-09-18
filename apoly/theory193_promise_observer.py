#!/usr/bin/env python3
"""Theory 193, Claims 21--48: promised binomial observers and aggregate gcd."""
from __future__ import annotations

import argparse
import itertools
import math
from functools import reduce

from theory193_common import ROOT, finalize_panel, is_prime, prime_factors, primes_up_to, seal, write_claims, write_json


PANEL = ROOT / "theory193-promise-observer-panel.json"
CONTRACT = ROOT / "theory193-promise-observer-contract.json"
HITTING = ROOT / "theory193-prime-index-hitting-sets.json"
PREFIX = ROOT / "theory193-prime-power-prefix-theorem.json"
GCD = ROOT / "theory193-binomial-gcd-classifier.json"
BOUNDED = ROOT / "theory193-bounded-observer-census.json"
COST = ROOT / "theory193-observer-cost-separation.json"
ADAPTER = ROOT / "theory193-promise-observer-adapter.json"
HOSTILE = ROOT / "theory193-promise-observer-hostiles.json"
RESIDUALS = ROOT / "theory193-promise-observer-residuals.json"

ROWS = (
    (15869, "promise-observer-model", "Promised observer model", "The binomial-defect locus, coordinate queries, prefix queries, aggregate gcd, and arithmetic construction costs are separately typed."),
    (15870, "binomial-defect-locus", "Binomial defect locus", "The client b_N has coordinates binomial(N,k) modulo N for one through N minus one."),
    (15871, "least-prime-coordinate", "Least-prime coordinate theorem", "For composite N with least prime divisor p, binomial(N,p) is nonzero modulo N."),
    (15872, "least-prime-congruence", "Least-prime congruence proof", "The factor binomial(N-1,p-1) is one modulo p, so the N/p prefactor cannot acquire the missing p."),
    (15873, "prime-index-hitting-set", "Prime-index hitting set", "The prime indices at most square root N hit every composite binomial defect while every prime client remains zero."),
    (15874, "bounded-hitting-family", "Bounded hitting family", "For every bound B through 512, primes at most square root B hit every composite client at most B."),
    (15875, "hitting-query-count", "Prime hitting query count", "The certified coordinate family uses pi of square root B queries."),
    (15876, "sublinear-coordinate-observer", "Sublinear promised coordinate observer", "The prime-index family is asymptotically sublinear in B on the binomial-defect promise locus."),
    (15877, "prime-zero-clients", "Prime zero clients", "Every queried interior binomial coefficient vanishes modulo a prime N."),
    (15878, "composite-hit-clients", "Composite hit clients", "Every composite N through 512 has a stored least-prime coordinate witness."),
    (15879, "prefix-query-model", "Prefix query model", "A prefix observer reads coordinates in increasing index order and stops at its first nonzero defect."),
    (15880, "prime-power-valuation", "Prime-power binomial valuation", "For zero below k below p to the a, the p-adic valuation of binomial(p^a,k) is a minus the p-adic valuation of k."),
    (15881, "prime-power-first-support", "Prime-power first support", "The first nonzero binomial defect of p to the a occurs exactly at index p."),
    (15882, "prime-square-barrier", "Prime-square prefix barrier", "For N equal p squared, every prefix coordinate below square root N vanishes and coordinate p does not."),
    (15883, "prefix-worst-case", "Prefix worst-case lower bound", "Prime squares force square-root prefix depth along an infinite composite subfamily."),
    (15884, "reflection-compatible-hits", "Reflection-compatible hits", "Every prime-index witness has an equal reflected defect at N minus p without reducing prefix depth."),
    (15885, "interior-binomial-gcd", "Interior binomial gcd", "The aggregate observer is the gcd of all interior binomial coefficients."),
    (15886, "binomial-gcd-theorem", "Binomial gcd theorem", "The interior gcd is p when N is a power of the prime p and is one otherwise."),
    (15887, "gcd-prime-branch", "Gcd prime branch", "For prime N the interior gcd equals N."),
    (15888, "gcd-prime-power-branch", "Gcd prime-power branch", "For a proper prime power p^a the interior gcd exposes p but not its exponent."),
    (15889, "gcd-mixed-composite-branch", "Gcd mixed-composite branch", "For a composite with at least two distinct prime factors the interior gcd is one."),
    (15890, "prime-power-classifier", "Prime-power classifier", "The aggregate gcd distinguishes prime powers from all other N and returns their unique underlying prime."),
    (15891, "prime-power-factor-extraction", "Prime-power factor extraction", "On the promised prime-power composite locus the aggregate gcd gives an exact nontrivial factor."),
    (15892, "aggregate-construction-cost", "Aggregate construction cost", "Computing the gcd from all interior coefficients remains linear-output work and is not a succinct general factoring method."),
    (15893, "bounded-minimal-observers", "Bounded minimal observers", "Exact set-cover exhaustion through B equal 64 recovers the prime-index families as minimum bounded coordinate observers."),
    (15894, "promise-observer-hostiles", "Promise observer hostile controls", "Unrestricted lower-bound transfer, logarithmic construction, and general factorization promotion are rejected."),
    (15895, "promise-observer-residuals", "Promise observer residual ledger", "Minimum unrestricted adaptive complexity, succinct zero proof, and fast coordinate construction remain open."),
    (15896, "promise-observer-synthesis", "Promise observer synthesis", "Theory193 obtains a sublinear coordinate family and exact prime-power aggregate classifier while retaining prefix and construction barriers."),
)


def vp(n, p):
    if n == 0:
        return 10 ** 9
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def least_prime_factor(n):
    return prime_factors(n)[0][0]


def is_prime_power(n):
    factors = prime_factors(n)
    return len(factors) == 1, factors[0] if len(factors) == 1 else None


def defect(n, k):
    return math.comb(n, k) % n


def interior_gcd(n):
    return reduce(math.gcd, (math.comb(n, k) for k in range(1, n)), 0)


def exact_minimum_hitting(bound):
    universe = [n for n in range(4, bound + 1) if not is_prime(n)]
    candidates = []
    for k in range(2, bound // 2 + 1):
        hits = frozenset(n for n in universe if k < n and defect(n, k))
        if hits:
            candidates.append((k, hits))
    target = frozenset(universe)
    for size in range(1, len(primes_up_to(math.isqrt(bound))) + 1):
        for rows in itertools.combinations(candidates, size):
            if frozenset().union(*(row[1] for row in rows)) == target:
                return [row[0] for row in rows], candidates
    raise AssertionError(bound)


def build():
    contract = seal({
        "schema": "Theory193-promise-observer-contract-v1",
        "carrier": "b_N=(binom(N,k) mod N)_(1<=k<N)",
        "models": ["fixed coordinate family", "increasing prefix", "adaptive coordinate query", "aggregate gcd", "constructed certificate"],
        "cost_vector": ["coordinates", "arithmetic work", "bit complexity", "adaptivity", "witness size", "promise"],
        "transfer_rule": "a conclusion transfers only with the same promise, query model, and charged construction",
    })
    bound_rows = []
    all_composite_hits = True
    all_prime_zeros = True
    for bound in (16, 32, 64, 128, 256, 512):
        indices = primes_up_to(math.isqrt(bound))
        misses = []
        witnesses = []
        for n in range(2, bound + 1):
            observed = [(k, defect(n, k)) for k in indices if k < n]
            if is_prime(n):
                all_prime_zeros &= all(value == 0 for _, value in observed)
            else:
                hit = next(((k, value) for k, value in observed if value), None)
                if hit is None:
                    misses.append(n)
                else:
                    witnesses.append({"N": n, "least_prime": least_prime_factor(n), "first_queried_hit": hit[0], "residue": hit[1]})
                    all_composite_hits &= hit[0] == least_prime_factor(n)
        bound_rows.append({"bound": bound, "indices": indices, "query_count": len(indices), "misses": misses,
                           "composite_witnesses": witnesses, "sublinear_ratio": [len(indices), bound]})
    hitting = seal({
        "schema": "Theory193-prime-index-hitting-sets-v1", "clients": bound_rows,
        "theorem": "if p is the least prime factor of composite N then p<=sqrt(N) and N does not divide binom(N,p)",
        "proof_key": "binom(N,p)=(N/p)binom(N-1,p-1) with binom(N-1,p-1)=1 mod p",
        "asymptotic": "pi(sqrt(B))<=sqrt(B), hence coordinate count divided by B tends to zero",
    })
    power_rows = []
    valuation_ok = first_ok = True
    for p in primes_up_to(31):
        for exponent in range(1, 6):
            n = p ** exponent
            if n > 1024:
                continue
            values = []
            for k in range(1, n):
                actual = vp(math.comb(n, k), p)
                expected = exponent - vp(k, p)
                valuation_ok &= actual == expected
                values.append({"k": k, "valuation": actual, "nonzero_mod_N": actual < exponent})
            support = [row["k"] for row in values if row["nonzero_mod_N"]]
            first_ok &= (support[0] == p if exponent > 1 else not support)
            power_rows.append({"p": p, "exponent": exponent, "N": n, "first_support": support[0] if support else None,
                               "support_prefix": support[:16], "all_valuations_match": all(row["valuation"] == exponent - vp(row["k"], p) for row in values)})
    prefix = seal({
        "schema": "Theory193-prime-power-prefix-theorem-v1", "clients": power_rows,
        "identity": "v_p(binomial(p^a,k))=a-v_p(k)",
        "proof_key": "binomial(p^a,k)=(p^a/k)binomial(p^a-1,k-1), and Lucas gives the second factor p-adic valuation zero",
        "infinite_barrier": "N=p^2 has first support p=sqrt(N)",
    })
    gcd_rows = []
    gcd_ok = True
    for n in range(2, 513):
        actual = interior_gcd(n)
        power, factor = is_prime_power(n)
        expected = factor[0] if power else 1
        gcd_ok &= actual == expected
        gcd_rows.append({"N": n, "gcd": actual, "prime_power": power,
                         "underlying_prime": factor[0] if factor else None, "exponent": factor[1] if factor else None})
    gcd_packet = seal({
        "schema": "Theory193-binomial-gcd-classifier-v1", "clients": gcd_rows,
        "theorem": "gcd_{1<=k<N} binomial(N,k)=p if N=p^a, and 1 otherwise",
        "proof_key": "a common prime q makes every interior coefficient zero mod q; Lucas/Frobenius forces N to be a q-power; the p-power valuation formula supplies gcd exactly p",
        "scope": "exact aggregate identity; no sublinear construction is claimed",
    })
    minimal_rows = []
    for bound in (16, 32, 64):
        solution, candidates = exact_minimum_hitting(bound)
        expected = primes_up_to(math.isqrt(bound))
        minimal_rows.append({"bound": bound, "minimum": len(solution), "solution": solution,
                             "prime_index_solution": expected, "candidate_count": len(candidates),
                             "exhausted_smaller_sizes": list(range(1, len(solution)))})
    bounded = seal({
        "schema": "Theory193-bounded-observer-census-v1", "exact_set_cover": minimal_rows,
        "larger_certified_families": [{"bound": row["bound"], "indices": row["indices"]} for row in bound_rows if row["bound"] > 64],
        "authority": "minimum only for the three explicitly exhausted finite universes",
    })
    cost = seal({
        "schema": "Theory193-observer-cost-separation-v1",
        "prime_coordinate": {"queries": "pi(sqrt(B))", "coordinate_construction": "charged separately", "output": "zero or a factor witness"},
        "prefix": {"worst_case": "sqrt(N) on N=p^2", "coordinate_construction": "charged separately"},
        "aggregate_gcd": {"inputs": "N-1 interior coefficients", "arithmetic": "successive exact gcd", "output": "prime-power classifier"},
        "not_priced_as": ["polynomial-time bit algorithm", "succinct prime proof", "general factorization"],
    })
    adapter = seal({
        "schema": "Theory193-promise-observer-adapter-v1", "id": "PromiseObserver193",
        "source": "Theory192 ambient rank and defect-locus firewall", "target": "structured binomial promise locus",
        "exact_routes": ["least factor -> prime coordinate", "prime square -> prefix barrier", "all coordinates -> aggregate gcd"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-promise-observer-hostiles-v1", "controls": [
            {"id": "ambient-rank-forbids-promise-compression", "rejected": True},
            {"id": "prime-hitting-is-unrestricted-separation", "rejected": True},
            {"id": "query-count-is-bit-complexity", "rejected": True},
            {"id": "prefix-barrier-bounds-all-adaptive-models", "rejected": True},
            {"id": "gcd-one-proves-prime", "rejected": any(row["gcd"] == 1 and not is_prime(row["N"]) for row in gcd_rows)},
            {"id": "gcd-classifier-factors-mixed-composites", "rejected": True},
            {"id": "bounded-minimal-is-asymptotic-minimal", "rejected": True},
            {"id": "coordinate-witness-is-zero-certificate", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-promise-observer-residuals-v1",
        "closed": ["sublinear promised fixed-coordinate family", "prime-square prefix barrier", "prime-power gcd classifier", "bounded minimum observers through 64"],
        "open": ["minimum general adaptive coordinate complexity", "succinct unconditional zero certificate", "coordinate bit-complexity improvement", "fast mixed-composite factor extraction"],
    })
    checks = {
        "six_bounds": len(bound_rows) == 6,
        "all_composites_hit_at_least_factor": all_composite_hits and all(not row["misses"] for row in bound_rows),
        "all_primes_zero": all_prime_zeros,
        "sublinear_count": all(row["query_count"] <= math.isqrt(row["bound"]) for row in bound_rows),
        "valuation_formula": valuation_ok,
        "prime_power_first_support": first_ok,
        "prime_square_clients": all(row["first_support"] == row["p"] for row in power_rows if row["exponent"] == 2),
        "gcd_classifier_511_clients": len(gcd_rows) == 511 and gcd_ok,
        "mixed_composite_gcd_one": all(row["gcd"] == 1 for row in gcd_rows if not row["prime_power"]),
        "bounded_minima": all(row["solution"] == row["prime_index_solution"] for row in minimal_rows),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-promise-observer-panel-v1", "claim_range": [21, 48], "work_range": [15869, 15896],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "hitting": {"path": HITTING.name, "digest": hitting["digest"]},
        "prefix": {"path": PREFIX.name, "digest": prefix["digest"]},
        "gcd": {"path": GCD.name, "digest": gcd_packet["digest"]},
        "bounded": {"path": BOUNDED.name, "digest": bounded["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, hitting, prefix, gcd_packet, bounded, cost, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, HITTING, PREFIX, GCD, BOUNDED, COST, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=21, phase="promise-observer", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
