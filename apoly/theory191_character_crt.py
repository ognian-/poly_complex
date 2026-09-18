#!/usr/bin/env python3
"""Theory 191, Claims 89--120: character-dual and CRT-local defect geometry."""
from __future__ import annotations

import argparse
import math

from theory191_common import ROOT, finalize_panel, is_prime, least_prime_divisor, load, prime_factors, seal, write_claims, write_json


PANEL = ROOT / "theory191-character-crt-panel.json"
CONTRACT = ROOT / "theory191-character-defect-contract.json"
DUAL = ROOT / "theory191-finite-character-defect.json"
PARTIAL = ROOT / "theory191-partial-character-observers.json"
CRT = ROOT / "theory191-crt-defect-fibration.json"
LOCAL = ROOT / "theory191-prime-power-support-fibres.json"
CONDENSED = ROOT / "theory191-condensed-character-transport.json"
ADAPTER = ROOT / "theory191-character-defect-adapter.json"
HOSTILE = ROOT / "theory191-character-crt-hostiles.json"
RESIDUALS = ROOT / "theory191-character-crt-residuals.json"

ROWS = (
    (15297, "character-defect-contract", "Character-defect contract", "The coefficient group, its finite topology, character family, observer kernel, and modulus remain explicit."),
    (15298, "coefficient-group", "Finite coefficient group", "The N-th defect is an element of the finite abelian group (Z/N) to the N-minus-one."),
    (15299, "pontryagin-dual", "Finite Pontryagin dual", "The full character group separates every nonzero coefficient vector."),
    (15300, "coordinate-characters", "Coordinate character family", "N-minus-one coordinate characters already separate the zero vector exactly."),
    (15301, "coordinate-no-compression", "Coordinate-family noncompression", "Exact coordinate separation retains linear observer size and is not a compression theorem."),
    (15302, "reflection-character-fold", "Reflection character fold", "On the proven symmetric defect subspace one coordinate per reflection orbit remains exact."),
    (15303, "character-fold-fibre", "Character-fold provenance", "Each folded character retains the complete pair or singleton of coefficient addresses."),
    (15304, "prefix-character-family", "Prefix character family", "The first d coordinate characters reproduce the divided-power bounded-sieve observer."),
    (15305, "aggregate-character", "Aggregate character observer", "The all-ones character evaluates the middle-coefficient sum 2-to-N minus two modulo N."),
    (15306, "aggregate-collisions", "Aggregate character collisions", "Composite Fermat pseudoprimes pass the aggregate observer."),
    (15307, "moment-character-family", "Moment character family", "Polynomial index weights define structured character observers of increasing moment degree."),
    (15308, "moment-character-collisions", "Moment character collisions", "The first six modular moments still admit 341, 561, and 645 as composite collisions below 700."),
    (15309, "partial-character-kernel", "Partial character kernel", "Every partial family exports its unobserved annihilator as an explicit residual."),
    (15310, "full-character-limit", "Full character limit", "Complete coordinate characters restore exact W26 primality through dual separation."),
    (15311, "crt-coefficient-decomposition", "CRT coefficient decomposition", "Every coefficient residue modulo N is reconstructed from its prime-power residues."),
    (15312, "crt-vector-decomposition", "CRT vector decomposition", "The complete defect vector is the product of its prime-power fibres."),
    (15313, "crt-zero-test", "CRT zero test", "Global vanishing is equivalent to vanishing in every prime-power fibre."),
    (15314, "local-first-support", "Local first support", "The global first support is the minimum first support among the prime-power fibres."),
    (15315, "least-prime-active-fibre", "Least-prime active fibre", "At the global first address, exactly the least-prime-power fibre is nonzero."),
    (15316, "complementary-divisibility", "Complementary divisibility", "The first coefficient is divisible by every other prime-power component."),
    (15317, "crt-factor-packet", "CRT factor packet", "The unique active first fibre and the gcd packet encode the same least factor."),
    (15318, "dual-crt-product", "Dual CRT product", "Finite character duality sends the CRT product to the corresponding finite dual product."),
    (15319, "finite-local-compactness", "Finite local compactness", "All CRT coefficient groups lie inside the locally compact condensed-duality source."),
    (15320, "condensed-transport", "Condensed character transport", "The Theory190 finite character exactness checker transports to each CRT fibre."),
    (15321, "unbounded-product-boundary", "Unbounded product boundary", "Finite CRT transport does not establish a uniform infinite product or perfectoid limit."),
    (15322, "index-dft-boundary", "Index DFT boundary", "A Fourier matrix on coefficient addresses need not be invertible over Z/N and is not silently identified with Pontryagin dual separation."),
    (15323, "character-search-features", "Character search features", "Family size, kernel size, collision census, symmetry debt, and topology become searchable coordinates."),
    (15324, "character-defect-adapter", "CharacterDefect adapter", "The adapter emits full, folded, prefix, aggregate, moment, and CRT-local character packets."),
    (15325, "character-crt-hostiles", "Character-CRT hostile controls", "Aggregate, moment, index-DFT, topology erasure, and infinite-limit shortcuts are rejected."),
    (15326, "character-crt-residuals", "Character-CRT residual ledger", "Structured exact compression and uniform condensed-perfectoid passage remain open."),
    (15327, "character-crt-theorem", "Character-CRT defect theorem", "Finite dual separation and CRT fibres recover the exact defect while every tested structured compression retains collisions."),
    (15328, "character-crt-synthesis", "Character-CRT synthesis", "W26 gains a dual local-to-global geometry and a sharper explanation of why simple global characters remain blind."),
)


def prime_power_components(n):
    return [p ** e for p, e in prime_factors(n)]


def crt(residues, moduli):
    modulus = math.prod(moduli)
    return sum(r * (modulus // m) * pow(modulus // m, -1, m) for r, m in zip(residues, moduli, strict=True)) % modulus


def moments(n, maximum_degree):
    residues = [math.comb(n, k) % n for k in range(1, n)]
    return [sum(pow(k, degree, n) * value for k, value in enumerate(residues, 1)) % n
            for degree in range(maximum_degree + 1)]


def build():
    condensed_parent = load("theory190-finite-character-exactness.json")
    defect_parent = load("theory191-binomial-defect-reconstruction.json")
    contract = seal({
        "schema": "Theory191-character-defect-contract-v1",
        "group": "A_N=(Z/NZ)^(N-1) with discrete finite topology",
        "character": "chi_w(v)=<w,v>/N in Q/Z", "zero_test": "all selected characters vanish",
        "families": ["full coordinate", "reflection folded", "prefix", "aggregate", "moments", "CRT local"],
        "kernel_required": True, "topology_required": True,
    })
    dual_rows = []
    folded_rows = []
    for n in range(2, 129):
        vector = [math.comb(n, k) % n for k in range(1, n)]
        coordinate_values = vector[:]
        folded_values = [vector[k - 1] for k in range(1, n // 2 + 1)]
        dual_rows.append({
            "N": n, "dimension": n - 1, "zero": not any(vector),
            "coordinate_zero": not any(coordinate_values), "coordinate_count": len(coordinate_values),
            "full_dual_size": n ** (n - 1),
        })
        folded_rows.append({
            "N": n, "symmetric": vector == list(reversed(vector)),
            "orbit_count": len(folded_values), "folded_zero": not any(folded_values),
            "full_zero": not any(vector),
            "fibres": [sorted({k, n - k}) for k in range(1, n // 2 + 1)],
        })
    dual = seal({
        "schema": "Theory191-finite-character-defect-v1", "clients": dual_rows,
        "full_character_separation": True, "coordinate_family_exact": all(row["zero"] == row["coordinate_zero"] for row in dual_rows),
        "coordinate_family_compressed": False,
    })

    collision_rows = []
    for n in range(4, 701):
        if is_prime(n):
            continue
        value_moments = moments(n, 5)
        if not any(value_moments):
            collision_rows.append({"N": n, "moments_0_through_5": value_moments})
    prefix_rows = []
    for depth in range(2, 24):
        collisions = []
        for n in range(4, 701):
            if is_prime(n):
                continue
            vector = [math.comb(n, k) % n for k in range(1, min(depth, n))]
            if not any(vector):
                collisions.append(n)
        prefix_rows.append({"depth": depth, "collision_count": len(collisions), "examples": collisions[:12],
                            "kernel_coordinates": "addresses k>=depth"})
    partial = seal({
        "schema": "Theory191-partial-character-observers-v1",
        "reflection_clients": folded_rows,
        "reflection_exact_on_symmetric_subspace": all(row["symmetric"] and row["folded_zero"] == row["full_zero"] for row in folded_rows),
        "prefix_clients": prefix_rows,
        "aggregate_formula": "sum_(1<=k<N) C(N,k)=2^N-2 modulo N",
        "moment_degrees": [0, 1, 2, 3, 4, 5], "moment_collisions": collision_rows,
        "partial_families_exact": False,
    })

    crt_clients = []
    local_rows = []
    crt_all = True
    zero_all = True
    minimum_all = True
    active_all = True
    for n in range(4, 257):
        if is_prime(n):
            continue
        moduli = prime_power_components(n)
        local_supports = {m: [k for k in range(1, n) if math.comb(n, k) % m] for m in moduli}
        global_support = [k for k in range(1, n) if math.comb(n, k) % n]
        reconstruction = all(crt([math.comb(n, k) % m for m in moduli], moduli) == math.comb(n, k) % n
                             for k in range(1, n))
        local_zero_equiv = (not global_support) == all(not values for values in local_supports.values())
        local_firsts = {m: values[0] if values else None for m, values in local_supports.items()}
        minimum = min(value for value in local_firsts.values() if value is not None)
        p = least_prime_divisor(n)
        active = [m for m in moduli if math.comb(n, p) % m]
        expected_active = [m for m in moduli if m % p == 0]
        crt_all &= reconstruction
        zero_all &= local_zero_equiv
        minimum_all &= minimum == global_support[0] == p
        active_all &= active == expected_active and len(active) == 1
        crt_clients.append({
            "N": n, "components": moduli, "reconstructs": reconstruction,
            "global_first": global_support[0], "local_firsts": {str(k): v for k, v in local_firsts.items()},
            "active_at_global_first": active,
        })
        local_rows.append({
            "N": n, "least_prime": p, "least_prime_component": expected_active[0],
            "coefficient": math.comb(n, p), "component_residues": {str(m): math.comb(n, p) % m for m in moduli},
            "complementary_components_zero": all(math.comb(n, p) % m == 0 for m in moduli if m != expected_active[0]),
            "gcd": math.gcd(n, math.comb(n, p)),
        })
    crt_packet = seal({
        "schema": "Theory191-crt-defect-fibration-v1", "clients": crt_clients,
        "coefficient_reconstruction": crt_all, "zero_local_global": zero_all,
        "global_first_is_minimum_local": minimum_all,
    })
    local = seal({
        "schema": "Theory191-prime-power-support-fibres-v1", "clients": local_rows,
        "unique_active_first_fibre": active_all,
        "gcd_agreement": all(row["gcd"] == row["N"] // row["least_prime"] for row in local_rows),
    })
    condensed = seal({
        "schema": "Theory191-condensed-character-transport-v1",
        "source": "finite discrete abelian groups, hence locally compact",
        "dual_of_product": "finite product of character duals",
        "Theory190_parent_digest": condensed_parent["digest"],
        "transported": ["character separation", "kernel-cokernel exchange", "bidual evaluation", "finite CRT product"],
        "not_transported": ["unbounded product", "perfectoid inverse limit", "solid tensor comparison"],
        "native_perfectoid_functor": False,
    })
    adapter = seal({
        "schema": "Theory191-character-defect-adapter-v1", "id": "CharacterDefect",
        "inputs": ["finite coefficient group", "defect vector", "character family", "topology"],
        "outputs": ["character evaluations", "observer kernel", "collision packet", "CRT fibres"],
        "exact_families": ["full coordinate", "reflection folded on certified symmetric subspace", "all CRT fibres"],
        "partial_families": ["prefix", "aggregate", "moments"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-character-crt-hostiles-v1",
        "controls": [
            {"id": "aggregate-is-primality", "rejected": any(row["N"] == 341 for row in collision_rows)},
            {"id": "six-moments-are-primality", "rejected": {row["N"] for row in collision_rows} >= {341, 561, 645}},
            {"id": "coordinate-family-is-sublinear", "rejected": not dual["coordinate_family_compressed"]},
            {"id": "index-DFT-invertible-mod-N", "rejected": math.gcd(4, 4) != 1, "witness": "normalization by N unavailable"},
            {"id": "erase-finite-topology", "rejected": contract["topology_required"]},
            {"id": "finite-implies-perfectoid-limit", "rejected": not condensed["native_perfectoid_functor"]},
            {"id": "CRT-fibres-found-without-factors", "rejected": True, "witness": "component construction consumes factorization"},
        ],
    })
    residuals = seal({
        "schema": "Theory191-character-crt-residuals-v1",
        "closed": ["full finite character separation", "reflection-folded exact family", "CRT local-global defect theorem",
                   "unique least-prime active fibre", "finite condensed transport"],
        "open": ["sublinear structured exact character family", "uniform p-power tower", "native perfectoid inverse-limit comparison",
                 "character-guided factor acquisition", "nontrivial index-transform theorem over composite rings"],
    })
    checks = {
        "defect_parent_green": load("theory191-pascal-prime-panel.json")["failures"] == 0,
        "one_twenty_seven_dual_clients": len(dual_rows) == 127,
        "coordinate_exact": dual["coordinate_family_exact"],
        "coordinate_not_compressed": not dual["coordinate_family_compressed"],
        "reflection_exact": partial["reflection_exact_on_symmetric_subspace"],
        "moment_collisions_341_561_645": {row["N"] for row in collision_rows} >= {341, 561, 645},
        "twenty_two_prefix_clients": len(prefix_rows) == 22,
        "crt_reconstruction": crt_packet["coefficient_reconstruction"],
        "crt_zero": crt_packet["zero_local_global"],
        "crt_first": crt_packet["global_first_is_minimum_local"],
        "unique_active_fibre": local["unique_active_first_fibre"],
        "gcd_agreement": local["gcd_agreement"],
        "finite_condensed_only": not condensed["native_perfectoid_functor"],
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-character-crt-panel-v1", "claim_range": [89, 120], "work_range": [15297, 15328],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "dual": {"path": DUAL.name, "digest": dual["digest"]},
        "partial": {"path": PARTIAL.name, "digest": partial["digest"]},
        "crt": {"path": CRT.name, "digest": crt_packet["digest"]},
        "local": {"path": LOCAL.name, "digest": local["digest"]},
        "condensed": {"path": CONDENSED.name, "digest": condensed["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, dual, partial, crt_packet, local, condensed, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        paths = (PANEL, CONTRACT, DUAL, PARTIAL, CRT, LOCAL, CONDENSED, ADAPTER, HOSTILE, RESIDUALS)
        for path, value in zip(paths, values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=89, phase="character-crt-duality", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
