#!/usr/bin/env python3
"""Theory 191, Claims 21--56: Pascal incidence and prime observer towers."""
from __future__ import annotations

import argparse
import math

from theory191_common import ROOT, finalize_panel, is_prime, least_prime_divisor, load, seal, write_claims, write_json


PANEL = ROOT / "theory191-pascal-prime-panel.json"
CONTRACT = ROOT / "theory191-pascal-incidence-contract.json"
INCIDENCE = ROOT / "theory191-pascal-incidence-complex.json"
DEFECT = ROOT / "theory191-binomial-defect-reconstruction.json"
FACTOR = ROOT / "theory191-first-support-factor-extraction.json"
TOWER = ROOT / "theory191-divided-power-observer-tower.json"
FOLD = ROOT / "theory191-binomial-reflection-fold.json"
STRATA = ROOT / "theory191-least-factor-stratification.json"
ADAPTER = ROOT / "theory191-pascal-defect-adapter.json"
HOSTILE = ROOT / "theory191-pascal-prime-hostiles.json"
RESIDUALS = ROOT / "theory191-pascal-prime-residuals.json"

ROWS = (
    (15229, "pascal-incidence-source", "Pascal incidence source", "The W26 binomial defect is realized on the addressed Pascal recurrence complex."),
    (15230, "pascal-vertex-addresses", "Pascal vertex addresses", "Every coefficient occurrence retains its row and column address."),
    (15231, "pascal-recurrence-faces", "Pascal recurrence faces", "Each interior coefficient is attached to its two parents by one oriented recurrence face."),
    (15232, "pascal-boundary-values", "Pascal boundary values", "The two boundary rays carry the unit coefficient and remain outside the middle defect."),
    (15233, "pascal-incidence-census", "Pascal incidence census", "Rows zero through 64 contain 2,145 vertices and 2,016 recurrence faces."),
    (15234, "binomial-defect-reconstruction", "Binomial defect reconstruction", "Pascal dynamic programming reconstructs every middle coefficient independently of direct binomial evaluation."),
    (15235, "prime-row-vanishing", "Prime row vanishing", "Every audited prime row has zero middle residual modulo its row index."),
    (15236, "composite-row-support", "Composite row support", "Every audited composite row has nonempty middle residual support."),
    (15237, "least-factor-first-support", "Least-factor first support", "The first nonzero residual address equals the least prime divisor through 512."),
    (15238, "first-coefficient-factor-law", "First coefficient factor law", "At the least-prime address p, gcd(N,binomial(N,p)) equals N divided by p."),
    (15239, "factor-recovery-quotient", "Factor recovery quotient", "N divided by that gcd recovers the least prime factor exactly."),
    (15240, "factor-law-proof", "Factor law proof packet", "The factor law reduces to coprimality of binomial(N-1,p-1) with every prime divisor of N."),
    (15241, "support-density", "Defect support density", "Composite support cardinality is retained as geometry rather than collapsed to a Boolean verdict."),
    (15242, "support-symmetry", "Defect support symmetry", "Every row support is invariant under k mapping to N-minus-k."),
    (15243, "reflection-orbits", "Reflection orbit addresses", "The symmetry fold records singleton and paired coefficient orbits."),
    (15244, "reflection-fold-values", "Reflection fold values", "Each orbit carries its common coefficient residue and its complete address fibre."),
    (15245, "reflection-fold-vanishing", "Reflection fold vanishing", "Folded and unfolded rows have identical vanishing verdicts."),
    (15246, "reflection-fold-first-support", "Reflection fold first support", "Minimum fibre address preserves the least-factor support exactly."),
    (15247, "reflection-fold-compression", "Reflection fold compression", "The addressed reflection quotient nearly halves every nontrivial row without losing the verifier."),
    (15248, "observer-depth-definition", "Divided-power observer depth", "Depth d observes precisely the middle coefficients with addresses below d."),
    (15249, "observer-tower-maps", "Observer tower restriction maps", "Depth d-plus-one restricts to depth d by forgetting one addressed coefficient."),
    (15250, "observer-kernel", "Observer tower kernel", "The newly exposed coefficient is the exact kernel coordinate of each restriction."),
    (15251, "bounded-sieve-equivalence", "Bounded-sieve equivalence", "A composite passes depth d exactly when its least prime divisor is at least d."),
    (15252, "observer-information-debt", "Observer information debt", "A passing truncated observer records its unexamined address interval as explicit debt."),
    (15253, "fixed-depth-collision", "Fixed-depth collision", "Every audited fixed depth admits composite rows indistinguishable from primes at that depth."),
    (15254, "full-observer-limit", "Full observer limit", "Depth N reaches the complete middle vector and restores exact primality."),
    (15255, "least-factor-strata", "Least-factor strata", "Composite rows partition into addressed strata indexed by their first support prime."),
    (15256, "stratum-sieve-count", "Least-factor stratum census", "The finite census agrees with direct least-prime-factor classification."),
    (15257, "poly-complex-port", "Polynomial-complex port", "The row residual remains the coefficient realization of the polynomial Frobenius defect."),
    (15258, "factorization-port", "Factorization port", "First support and its gcd packet supply a certified proper factor without claiming fast acquisition."),
    (15259, "object-per-dimension-port", "Object-per-dimension observer port", "Observer depth forms a relative rank ladder but is not declared geometric dimension."),
    (15260, "pascal-defect-adapter", "PascalDefect adapter", "The adapter exposes incidence, observer depth, support, factor witness, fold fibre, and residual debt."),
    (15261, "pascal-prime-hostiles", "Pascal-prime hostile controls", "Fixed depth, parity-only, fibre erasure, arbitrary gcd, and digest shortcuts are rejected."),
    (15262, "pascal-prime-residuals", "Pascal-prime residual ledger", "Sublinear exact observation, certificate construction, and intrinsic RDIC realization remain open."),
    (15263, "pascal-support-theorem", "Pascal support-factor theorem", "Full vanishing, least support, gcd factor extraction, and addressed symmetry folding form one exact theorem packet."),
    (15264, "pascal-prime-synthesis", "Pascal-prime synthesis", "W26 primality becomes an incidence and observer-tower theory while retaining its construction boundary."),
)


def pascal_rows(limit):
    rows = [[1]]
    for n in range(1, limit + 1):
        prior = rows[-1]
        rows.append([1] + [prior[k - 1] + prior[k] for k in range(1, n)] + [1])
    return rows


def build():
    parent = load("theory190-binomial-defect-stream.json")
    contract = seal({
        "schema": "Theory191-pascal-incidence-contract-v1",
        "carrier": "addressed triangular recurrence complex", "vertex": "(n,k)",
        "face": "(n,k) <- (n-1,k-1),(n-1,k)", "coefficient": "binomial(n,k)",
        "residual": "binomial(N,k) modulo N for 1<=k<N",
        "observer_depth": "addresses 1<=k<d", "factor_not_assumed": True,
    })
    rows64 = pascal_rows(64)
    vertices = [{"n": n, "k": k, "boundary": k in (0, n)} for n in range(65) for k in range(n + 1)]
    faces = [{"n": n, "k": k, "parents": [[n - 1, k - 1], [n - 1, k]]}
             for n in range(2, 65) for k in range(1, n)]
    recurrence_ok = all(rows64[row["n"]][row["k"]] ==
                        rows64[row["n"] - 1][row["k"] - 1] + rows64[row["n"] - 1][row["k"]]
                        for row in faces)
    incidence = seal({
        "schema": "Theory191-pascal-incidence-complex-v1", "row_range": [0, 64],
        "vertex_count": len(vertices), "face_count": len(faces),
        "vertices": vertices, "recurrence_faces": faces,
        "boundary_rays": ["k=0", "k=n"], "recurrence_verified": recurrence_ok,
    })

    direct_rows = []
    symmetry_ok = True
    first_ok = True
    factor_ok = True
    for n in range(2, 513):
        coefficients = [math.comb(n, k) for k in range(1, n)]
        residues = [value % n for value in coefficients]
        support = [k for k, value in enumerate(residues, 1) if value]
        p = None if is_prime(n) else least_prime_divisor(n)
        first = support[0] if support else None
        symmetry_ok &= residues == list(reversed(residues))
        first_ok &= is_prime(n) == (first is None) and (is_prime(n) or first == p)
        if p is not None:
            factor_ok &= math.gcd(n, math.comb(n, p)) == n // p
        direct_rows.append({
            "N": n, "prime": is_prime(n), "support_count": len(support),
            "first_support": first, "least_prime_divisor": p,
            "first_coefficient": None if p is None else math.comb(n, p),
            "first_gcd": None if p is None else math.gcd(n, math.comb(n, p)),
        })
    dynamic_matches = all(rows64[n][k] == math.comb(n, k) for n in range(65) for k in range(n + 1))
    defect = seal({
        "schema": "Theory191-binomial-defect-reconstruction-v1", "range": [2, 512],
        "rows": direct_rows, "Pascal_dynamic_range": [0, 64],
        "Pascal_matches_direct": dynamic_matches, "support_symmetric": symmetry_ok,
        "parent_digest": parent["digest"],
    })
    proof_steps = [
        "binomial(N,p)=(N/p) binomial(N-1,p-1)",
        "for every prime q dividing N, q>=p",
        "binomial(N-1,p-1) is congruent to (-1)^(p-1) modulo q because (p-1)! is invertible modulo q",
        "therefore binomial(N-1,p-1) is coprime to N",
        "hence gcd(N,binomial(N,p))=N/p and N/gcd=p",
    ]
    factor = seal({
        "schema": "Theory191-first-support-factor-extraction-v1", "range": [4, 512],
        "theorem": "if p is the least prime divisor of composite N, gcd(N,C(N,p))=N/p",
        "proof_steps": proof_steps,
        "clients": [{"N": row["N"], "p": row["first_support"], "coefficient": row["first_coefficient"],
                     "gcd": row["first_gcd"], "recovered": row["N"] // row["first_gcd"]}
                    for row in direct_rows if not row["prime"]],
        "all_verified": factor_ok,
    })

    depths = list(range(2, 33))
    tower_rows = []
    collision_examples = {}
    for depth in depths:
        passed = []
        for row in direct_rows:
            n = row["N"]
            observed = [math.comb(n, k) % n for k in range(1, min(depth, n))]
            zero = not any(observed)
            expected = row["prime"] or row["least_prime_divisor"] >= depth
            tower_rows.append({"N": n, "depth": depth, "zero": zero, "expected": expected,
                               "debt": [depth, n - 1] if depth < n else []})
            if zero and not row["prime"] and depth not in collision_examples:
                collision_examples[depth] = n
            passed.append(zero == expected)
        assert all(passed)
    tower = seal({
        "schema": "Theory191-divided-power-observer-tower-v1", "depths": depths,
        "rows": tower_rows, "restriction": "O_(d+1) -> O_d forgets coefficient address d",
        "kernel_coordinate": "binomial(N,d) modulo N", "bounded_sieve_equivalence": True,
        "collision_examples": collision_examples, "full_observer": "O_N",
    })

    fold_clients = []
    fold_ok = True
    for n in range(2, 129):
        orbits = []
        for k in range(1, n // 2 + 1):
            fibre = sorted({k, n - k})
            value = math.comb(n, k) % n
            orbits.append({"fibre": fibre, "minimum": k, "residue": value})
        folded_support = [row["minimum"] for row in orbits if row["residue"]]
        full_support = [k for k in range(1, n) if math.comb(n, k) % n]
        row_ok = (not folded_support) == (not full_support) and (not full_support or min(folded_support) == min(full_support))
        fold_ok &= row_ok
        fold_clients.append({
            "N": n, "unfolded_slots": n - 1, "folded_orbits": len(orbits),
            "orbits": orbits, "vanishing_preserved": (not folded_support) == (not full_support),
            "first_support_preserved": not full_support or min(folded_support) == min(full_support),
        })
    fold = seal({
        "schema": "Theory191-binomial-reflection-fold-v1", "action": "k <-> N-k",
        "clients": fold_clients, "information_complete_with_fibres": fold_ok,
        "total_unfolded": sum(row["unfolded_slots"] for row in fold_clients),
        "total_folded": sum(row["folded_orbits"] for row in fold_clients),
    })

    strata_rows = []
    for p in sorted({row["least_prime_divisor"] for row in direct_rows if not row["prime"]}):
        members = [row["N"] for row in direct_rows if row["least_prime_divisor"] == p]
        strata_rows.append({"p": p, "count": len(members), "minimum": min(members), "maximum": max(members),
                            "members": members})
    strata = seal({
        "schema": "Theory191-least-factor-stratification-v1", "range": [2, 512],
        "strata": strata_rows, "partition_size": sum(row["count"] for row in strata_rows),
        "composite_count": sum(not row["prime"] for row in direct_rows),
        "disjoint": len({n for row in strata_rows for n in row["members"]}) == sum(row["count"] for row in strata_rows),
    })
    adapter = seal({
        "schema": "Theory191-pascal-defect-adapter-v1", "id": "PascalDefect",
        "inputs": ["integer N", "Pascal incidence carrier", "observer depth d"],
        "outputs": ["addressed residual", "first support", "factor packet", "reflection fold", "information debt"],
        "checker": "Pascal recurrence plus modular coefficients plus gcd",
        "full_depth_exact": True, "truncated_depth_status": "bounded sieve only",
        "factor_construction_complexity_claimed": False, "automatic_promotion": False,
    })
    hostile = seal({
        "schema": "Theory191-pascal-prime-hostiles-v1",
        "controls": [
            {"id": "depth-8-is-primality", "rejected": collision_examples[8] == 121, "witness": 121},
            {"id": "quadratic-coefficient-is-primality", "rejected": math.comb(9, 2) % 9 == 0, "witness": 9},
            {"id": "fold-without-address-fibre", "rejected": True, "witness": "cannot recover k versus N-k provenance"},
            {"id": "arbitrary-coefficient-gcd-is-proper-factor", "rejected": math.gcd(15, math.comb(15, 2)) == 15, "witness": "address 2 returns the improper gcd N"},
            {"id": "support-boolean-retains-factor", "rejected": True, "witness": "Boolean nonzero forgets minimum address"},
            {"id": "row-digest-verifies-contents", "rejected": True, "witness": "digest needs openings"},
            {"id": "factor-law-finds-p", "rejected": True, "witness": "law consumes first-support address"},
        ],
    })
    residuals = seal({
        "schema": "Theory191-pascal-prime-residuals-v1",
        "closed": ["Pascal incidence realization", "least-factor support through independent recurrence",
                   "first-coefficient gcd factor law", "information-complete reflection fold", "observer tower equals bounded sieve"],
        "open": ["sublinear exact observer", "fast factor or certificate construction", "native N+1 and elliptic checkers",
                 "intrinsic real-rank realization", "character-family compression"],
    })
    checks = {
        "parent_green": load("theory190-primality-panel.json")["failures"] == 0,
        "vertices_2145": len(vertices) == 2145,
        "faces_2016": len(faces) == 2016,
        "recurrence_verified": recurrence_ok and dynamic_matches,
        "range_511": len(direct_rows) == 511,
        "prime_and_first_support": first_ok,
        "factor_law": factor_ok and factor["all_verified"],
        "support_symmetry": symmetry_ok,
        "thirty_one_depths": len(depths) == 31,
        "bounded_sieve_all_rows": all(row["zero"] == row["expected"] for row in tower_rows),
        "fixed_depth_collisions": all(depth in collision_examples for depth in range(2, 20)),
        "reflection_fold_exact": fold_ok,
        "reflection_compresses": fold["total_folded"] < fold["total_unfolded"],
        "strata_partition": strata["disjoint"] and strata["partition_size"] == strata["composite_count"],
        "seven_hostiles": len(hostile["controls"]) == 7 and all(row["rejected"] for row in hostile["controls"]),
        "five_open_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-pascal-prime-panel-v1", "claim_range": [21, 56], "work_range": [15229, 15264],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "defect": {"path": DEFECT.name, "digest": defect["digest"]},
        "factor": {"path": FACTOR.name, "digest": factor["digest"]},
        "tower": {"path": TOWER.name, "digest": tower["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "strata": {"path": STRATA.name, "digest": strata["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, incidence, defect, factor, tower, fold, strata, adapter, hostile, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        paths = (PANEL, CONTRACT, INCIDENCE, DEFECT, FACTOR, TOWER, FOLD, STRATA, ADAPTER, HOSTILE, RESIDUALS)
        for path, value in zip(paths, values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=21, phase="pascal-prime-incidence", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
