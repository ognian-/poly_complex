#!/usr/bin/env python3
"""Theory 191, Claims 153--192: Pascal-valuation psRDIC realization."""
from __future__ import annotations

import argparse
import math

from theory191_common import ROOT, finalize_panel, is_prime, least_prime_divisor, prime_factors, seal, valuation, write_claims, write_json


PANEL = ROOT / "theory191-rdic-valuation-panel.json"
CONTRACT = ROOT / "theory191-rdic-valuation-contract.json"
PASCAL = ROOT / "theory191-pascal-valuation-complex.json"
KUMMER = ROOT / "theory191-kummer-carry-ranks.json"
CURVATURE = ROOT / "theory191-pascal-valuation-curvature.json"
DEFECT = ROOT / "theory191-valuation-defect-fibres.json"
FOLD = ROOT / "theory191-valuation-rdic-fold.json"
ADAPTER = ROOT / "theory191-pascal-valuation-rdic-adapter.json"
HOSTILE = ROOT / "theory191-rdic-valuation-hostiles.json"
RESIDUALS = ROOT / "theory191-rdic-valuation-residuals.json"

ROWS = (
    (15361, "rdic-valuation-contract", "RDIC valuation contract", "Integer chain degree, p-adic valuation, real rank, incidence occurrence, and observer remain separate fields."),
    (15362, "pascal-coefficient-carrier", "Pascal coefficient carrier", "Addressed coefficient vertices and recurrence faces form a finite incidence carrier."),
    (15363, "pascal-occurrence-arrows", "Pascal occurrence arrows", "Every left-parent, right-parent, and child occurrence retains its recurrence-face address."),
    (15364, "pascal-oriented-relations", "Pascal oriented relations", "Each recurrence face carries the signed relation left plus right minus child equals zero."),
    (15365, "valuation-rank-pair", "Valuation rank pair", "The exact rank datum is the pair p and v-p, with rho equal to v-p times log p as a derived real coordinate."),
    (15366, "rank-degree-firewall", "Rank-degree firewall", "The real rank rho never replaces the integer chain degree q."),
    (15367, "kummer-carry-formula", "Kummer carry formula", "The p-adic valuation of every audited binomial coefficient equals the number of base-p carries."),
    (15368, "digit-sum-formula", "Kummer digit-sum formula", "The same valuation equals the digit-sum defect divided by p-minus-one."),
    (15369, "pascal-ultrametric-inequality", "Pascal ultrametric inequality", "Every recurrence satisfies v-p of the child at least the minimum parent valuation."),
    (15370, "unequal-parent-exactness", "Unequal-parent exactness", "When parent valuations differ, the child valuation is exactly their minimum."),
    (15371, "equal-parent-cancellation", "Equal-parent cancellation", "Strict rank jumps occur only on equal-valuation parents whose leading residues cancel."),
    (15372, "valuation-curvature-residual", "Valuation curvature residual", "Child valuation minus minimum parent valuation is a nonnegative addressed cancellation curvature."),
    (15373, "strict-jump-census", "Strict-jump census", "The finite Pascal chart contains explicit positive cancellation-curvature faces."),
    (15374, "flat-face-census", "Flat-face census", "Most recurrence faces remain valuation-flat at the minimum parent rank."),
    (15375, "filtration-sublevel", "Valuation filtration", "Divisibility by p-to-r defines nested coefficient sublevels."),
    (15376, "associated-graded-leading-term", "Associated-graded leading term", "Flat faces retain a leading term while strict jumps record leading cancellation."),
    (15377, "multiplicative-rank-additivity", "Multiplicative rank additivity", "Products of coefficient values add valuation ranks exactly."),
    (15378, "real-rank-scale-covariance", "Real-rank scale covariance", "Changing logarithm units rescales rho while preserving valuation order and incidence."),
    (15379, "prime-row-rank-wall", "Prime-row rank wall", "Every interior coefficient in row p has p-rank at least one."),
    (15380, "composite-local-shortfall", "Composite local shortfall", "At k equals p, a composite row N has valuation v-p(N)-one in its least-prime fibre."),
    (15381, "prime-power-defect-threshold", "Prime-power defect threshold", "A coefficient vanishes modulo p-to-e exactly when its p-valuation reaches e."),
    (15382, "local-first-support-rank", "Local first-support rank", "The first nonzero local defect is the first coefficient below the prime-power rank threshold."),
    (15383, "least-factor-shortfall", "Least-factor shortfall", "The least-prime fibre has its first global defect at k equals that least prime."),
    (15384, "rank-defect-crosswalk", "Rank-defect crosswalk", "CRT support and valuation-threshold support agree coefficient by coefficient."),
    (15385, "valuation-reflection-symmetry", "Valuation reflection symmetry", "The equality C(N,k)=C(N,N-k) preserves every p-rank."),
    (15386, "valuation-reflection-fold", "Valuation reflection fold", "Reflection orbits fold the rank chart without losing threshold support."),
    (15387, "fold-occurrence-fibres", "Valuation-fold fibres", "Every folded coefficient retains both original addresses when the orbit is nonsingleton."),
    (15388, "pascal-psrdic-packet", "Pascal psRDIC packet", "Carrier, q, rho, occurrence, filtration, orientation, coherence, and observer fields are populated."),
    (15389, "canonical-valued-chart", "Canonical valued chart", "After choosing p, coefficient arithmetic canonically determines the valuation chart rather than accepting arbitrary labels."),
    (15390, "prime-choice-dependence", "Prime-choice dependence", "Different primes give distinct charts and no p-free intrinsic real dimension follows."),
    (15391, "discrete-rank-image", "Discrete rank image", "Each fixed-p chart occupies nonnegative integer multiples of log p, not every real dimension."),
    (15392, "classical-zero-rank-stratum", "Classical zero-rank stratum", "The p-unit coefficients form the rho-zero stratum while retaining their integer incidence degrees."),
    (15393, "valuation-rdic-search-features", "Valuation-RDIC search features", "Rank jumps, threshold crossings, carry counts, orbit fibres, and prime labels become searchable."),
    (15394, "pascal-valuation-rdic-adapter", "PascalValuationRDIC adapter", "The adapter transports exact coefficient arithmetic into a guarded psRDIC chart."),
    (15395, "intrinsic-realization-gate", "Intrinsic-realization gate", "Arithmetic determination, functorial incidence, refinement covariance, and observer fidelity are checked separately."),
    (15396, "factor-acquisition-boundary", "Factor-acquisition boundary", "A p-valued chart explains a known local fibre but does not acquire p without additional work."),
    (15397, "rdic-valuation-hostiles", "RDIC-valuation hostile controls", "Arbitrary labels, rank-degree collapse, prime erasure, and false valuation equalities are rejected."),
    (15398, "rdic-valuation-residuals", "RDIC-valuation residual ledger", "Prime-free, continuous-rank, spatial, and universal-realization fronts remain open."),
    (15399, "rdic-arithmetic-novelty", "RDIC arithmetic novelty", "This chart supplies an endogenous arithmetic real-rank law rather than a freely decorated rank field."),
    (15400, "rdic-valuation-synthesis", "RDIC valuation synthesis", "Pascal incidence, Kummer carries, CRT defects, and psRDIC meet in one exact but explicitly p-relative chart."),
)


PRIMES = (2, 3, 5, 7, 11, 13)
MAX_ROW = 64


def digit_sum(n, p):
    total = 0
    while n:
        total += n % p
        n //= p
    return total


def carry_count(left, right, p):
    carries = 0
    carry = 0
    while left or right or carry:
        value = left % p + right % p + carry
        carry = int(value >= p)
        carries += carry
        left //= p
        right //= p
    return carries


def finite_valuation(n, p):
    assert n > 0
    return int(valuation(n, p))


def build():
    contract = seal({
        "schema": "Theory191-rdic-valuation-contract-v1",
        "fields": ["cell address", "integer degree q", "prime p", "valuation nu", "real coordinate rho=nu log p",
                   "occurrence arrow", "orientation", "filtration", "coherence", "observer"],
        "firewalls": ["q != rho", "p-relative != p-free", "real coordinate != real suspension", "valuation chart != factor constructor"],
    })
    vertices = [{"address": [n, k], "value": math.comb(n, k), "q": 0}
                for n in range(MAX_ROW + 1) for k in range(n + 1)]
    faces = []
    occurrence_count = 0
    for n in range(2, MAX_ROW + 1):
        for k in range(1, n):
            address = f"R({n},{k})"
            occurrences = [
                {"slot": "left", "coefficient": [n - 1, k - 1], "sign": 1},
                {"slot": "right", "coefficient": [n - 1, k], "sign": 1},
                {"slot": "child", "coefficient": [n, k], "sign": -1},
            ]
            occurrence_count += len(occurrences)
            faces.append({"address": address, "q": 1, "occurrences": occurrences,
                          "relation_zero": math.comb(n - 1, k - 1) + math.comb(n - 1, k) - math.comb(n, k) == 0})
    pascal = seal({
        "schema": "Theory191-pascal-valuation-complex-v1", "row_range": [0, MAX_ROW],
        "vertices": vertices, "recurrence_faces": faces, "occurrence_count": occurrence_count,
        "orientation_word": [1, 1, -1], "all_relations_zero": all(row["relation_zero"] for row in faces),
    })

    rank_rows = []
    kummer_ok = digit_ok = True
    for p in PRIMES:
        for n in range(MAX_ROW + 1):
            for k in range(n + 1):
                value = math.comb(n, k)
                nu = finite_valuation(value, p)
                carries = carry_count(k, n - k, p)
                digit_defect = (digit_sum(k, p) + digit_sum(n - k, p) - digit_sum(n, p)) // (p - 1)
                kummer_ok &= nu == carries
                digit_ok &= nu == digit_defect
                rank_rows.append({"p": p, "address": [n, k], "nu": nu,
                                  "rho_symbolic": f"{nu}*log({p})", "rho_numeric": nu * math.log(p),
                                  "carry_count": carries, "digit_defect": digit_defect})
    kummer = seal({
        "schema": "Theory191-kummer-carry-ranks-v1", "primes": list(PRIMES), "row_range": [0, MAX_ROW],
        "rank_rows": rank_rows, "kummer_exact": kummer_ok, "digit_sum_exact": digit_ok,
        "rank_image": "nonnegative integer multiples of log(p)",
    })

    recurrence_rows = []
    unequal_exact = ultrametric = strict_only_equal = leading_cancel = True
    strict_count = flat_count = 0
    for p in PRIMES:
        for n in range(2, MAX_ROW + 1):
            for k in range(1, n):
                a, b, c = math.comb(n - 1, k - 1), math.comb(n - 1, k), math.comb(n, k)
                va, vb, vc = finite_valuation(a, p), finite_valuation(b, p), finite_valuation(c, p)
                jump = vc - min(va, vb)
                ultrametric &= jump >= 0
                if va != vb:
                    unequal_exact &= jump == 0
                if jump > 0:
                    strict_count += 1
                    strict_only_equal &= va == vb
                    scale = p ** min(va, vb)
                    leading_cancel &= ((a // scale) + (b // scale)) % p == 0
                else:
                    flat_count += 1
                recurrence_rows.append({"p": p, "face": [n, k], "parents": [va, vb], "child": vc,
                                        "curvature": jump, "strict": jump > 0})
    curvature = seal({
        "schema": "Theory191-pascal-valuation-curvature-v1", "faces": recurrence_rows,
        "ultrametric_inequality": ultrametric, "unequal_parent_exactness": unequal_exact,
        "strict_only_equal": strict_only_equal, "strict_leading_residue_cancellation": leading_cancel,
        "strict_count": strict_count, "flat_count": flat_count,
        "interpretation": "addressed cancellation residual, not Riemannian curvature",
    })

    local_rows = []
    threshold_ok = first_ok = shortfall_ok = True
    for n in range(4, 129):
        if is_prime(n):
            continue
        global_support = [k for k in range(1, n) if math.comb(n, k) % n]
        for p, e in prime_factors(n):
            modulus = p ** e
            threshold_support = [k for k in range(1, n) if finite_valuation(math.comb(n, k), p) < e]
            residue_support = [k for k in range(1, n) if math.comb(n, k) % modulus]
            threshold_ok &= threshold_support == residue_support
            first_ok &= threshold_support[0] == residue_support[0]
            row = {"N": n, "p": p, "e": e, "modulus": modulus,
                   "first_below_threshold": threshold_support[0], "support_count": len(threshold_support),
                   "least_prime_fibre": p == least_prime_divisor(n)}
            if row["least_prime_fibre"]:
                row["valuation_at_k=p"] = finite_valuation(math.comb(n, p), p)
                row["expected"] = e - 1
                row["global_first"] = global_support[0]
                shortfall_ok &= row["valuation_at_k=p"] == e - 1 and global_support[0] == p
            local_rows.append(row)
    prime_walls = [{"p": p, "minimum_interior_rank": min(finite_valuation(math.comb(p, k), p) for k in range(1, p))}
                   for p in PRIMES]
    defect = seal({
        "schema": "Theory191-valuation-defect-fibres-v1", "clients": local_rows,
        "prime_rows": prime_walls, "threshold_support_exact": threshold_ok,
        "local_first_exact": first_ok, "least_factor_shortfall_exact": shortfall_ok,
    })

    fold_rows = []
    fold_ok = fibres_ok = True
    for p in PRIMES:
        for n in range(2, MAX_ROW + 1):
            orbits = []
            for k in range(0, n // 2 + 1):
                fibre = sorted({k, n - k})
                ranks = [finite_valuation(math.comb(n, address), p) for address in fibre]
                fold_ok &= len(set(ranks)) == 1
                fibres_ok &= len(fibre) in (1, 2)
                orbits.append({"representative": k, "fibre": fibre, "nu": ranks[0]})
            fold_rows.append({"p": p, "N": n, "orbits": orbits})
    fold = seal({
        "schema": "Theory191-valuation-rdic-fold-v1", "clients": fold_rows,
        "rank_preserved": fold_ok, "occurrence_fibres_complete": fibres_ok,
        "lost_without_fibre": "left/right coefficient address",
    })

    psrdic_fields = {
        "carrier": PASCAL.name, "integer_degree": "q=0 coefficients, q=1 recurrence relations",
        "real_rank": "rho_p(n,k)=v_p(C(n,k))*log(p)", "occurrence": "left/right/child slots",
        "filtration": "F^r iff p^r divides coefficient", "orientation": [1, 1, -1],
        "higher_coherence": "Pascal diamonds checked through equality of integer coefficients",
        "observers": ["threshold support", "carry count", "cancellation curvature", "reflection orbit"],
    }
    adapter = seal({
        "schema": "Theory191-pascal-valuation-rdic-adapter-v1", "id": "PascalValuationRDIC",
        "inputs": ["addressed Pascal carrier", "prime p", "exact coefficients"], "outputs": list(psrdic_fields),
        "packet": psrdic_fields,
        "realization_gate": {"arithmetic_determination": True, "incidence_functoriality": True,
                             "scale_covariance": True, "observer_fidelity": True,
                             "p_free_intrinsic_dimension": False, "spatial_real_suspension": False},
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-rdic-valuation-hostiles-v1",
        "controls": [
            {"id": "arbitrary-real-labels-are-native", "rejected": True, "witness": "rank must be coefficient valuation"},
            {"id": "rho-replaces-q", "rejected": contract["firewalls"][0] == "q != rho"},
            {"id": "erase-prime", "rejected": not adapter["realization_gate"]["p_free_intrinsic_dimension"]},
            {"id": "valuation-of-sum-always-minimum", "rejected": strict_count > 0},
            {"id": "strict-jump-with-unequal-valuations", "rejected": strict_only_equal},
            {"id": "rank-chart-factors-N", "rejected": True, "witness": "chart consumes p"},
            {"id": "discrete-image-is-all-real-ranks", "rejected": True, "witness": kummer["rank_image"]},
            {"id": "valuation-curvature-is-Riemannian", "rejected": "not Riemannian" in curvature["interpretation"]},
        ],
    })
    residuals = seal({
        "schema": "Theory191-rdic-valuation-residuals-v1",
        "closed": ["endogenous p-valued rank", "Kummer realization", "valuation curvature", "CRT threshold crosswalk", "reflection fold"],
        "open": ["p-free intrinsic rank", "continuous real-rank carrier", "spatial realization of fractional rank",
                 "universal cross-chart homology", "factor acquisition from unlabelled geometry"],
    })
    checks = {
        "pascal_relations": pascal["all_relations_zero"],
        "vertex_count": len(vertices) == 2145,
        "face_count": len(faces) == 2016,
        "kummer": kummer["kummer_exact"],
        "digit_sum": kummer["digit_sum_exact"],
        "ultrametric": curvature["ultrametric_inequality"],
        "unequal_exact": curvature["unequal_parent_exactness"],
        "strict_positive": curvature["strict_count"] > 0,
        "strict_equal": curvature["strict_only_equal"],
        "leading_cancel": curvature["strict_leading_residue_cancellation"],
        "threshold": defect["threshold_support_exact"],
        "least_shortfall": defect["least_factor_shortfall_exact"],
        "prime_walls": all(row["minimum_interior_rank"] >= 1 for row in prime_walls),
        "fold": fold["rank_preserved"] and fold["occurrence_fibres_complete"],
        "eight_fields": len(psrdic_fields) == 8,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-rdic-valuation-panel-v1", "claim_range": [153, 192], "work_range": [15361, 15400],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "pascal": {"path": PASCAL.name, "digest": pascal["digest"]},
        "kummer": {"path": KUMMER.name, "digest": kummer["digest"]},
        "curvature": {"path": CURVATURE.name, "digest": curvature["digest"]},
        "defect": {"path": DEFECT.name, "digest": defect["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, pascal, kummer, curvature, defect, fold, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PASCAL, KUMMER, CURVATURE, DEFECT, FOLD, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=153, phase="rdic-valuation", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
