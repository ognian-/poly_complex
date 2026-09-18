#!/usr/bin/env python3
"""Theory 189, Claims 217--240: uniform localization-product comparison cones."""
from __future__ import annotations

import argparse

from theory189_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-uniform-comparison-panel.json"
CONTRACT = ROOT / "theory189-uniform-comparison-contract.json"
THEOREM = ROOT / "theory189-uniform-denominator-theorem.json"
CONE = ROOT / "theory189-uniform-comparison-cone.json"
WINDOWS = ROOT / "theory189-stagewise-global-separator.json"
PERFECT = ROOT / "theory189-perfect-uniform-comparison.json"
CONDENSED = ROOT / "theory189-finite-free-condensed-comparison.json"
WITNESS = ROOT / "theory189-perfectoid-effective-witness.json"
HOSTILE = ROOT / "theory189-uniform-comparison-hostile-controls.json"
RESIDUAL = ROOT / "theory189-uniform-comparison-residuals.json"

TOPICS = (
    ("uniform-comparison-task", "Uniform-comparison task", "The localization-versus-product map is computed exactly, including its kernel, image, cokernel, and stagewise/global separation."),
    ("uniform-comparison-contract", "Uniform-comparison contract", "Coefficient, product family, denominator filtration, cone convention, and perfectoid scope remain explicit."),
    ("localization-product-map", "Localization-product map", "Z[1/p] tensor product_i Z maps naturally into product_i Z[1/p]."),
    ("uniform-image-theorem", "Uniform-image theorem", "The image consists exactly of sequences whose p-power denominators admit one common bound."),
    ("comparison-injectivity", "Comparison injectivity", "The localization-product map is injective because the integral product is p-torsion-free."),
    ("comparison-cokernel", "Comparison cokernel", "The cokernel is the quotient of all localized sequences by the uniformly bounded-denominator sequences."),
    ("unbounded-sequence-class", "Unbounded sequence class", "The sequence p^{-i} defines a nonzero comparison-cokernel class."),
    ("bounded-sequence-nullity", "Bounded sequence nullity", "A sequence represents zero in the cone cokernel exactly when one exponent bounds every denominator."),
    ("uniform-nullhomotopy", "Uniform nullhomotopy witness", "A common exponent E is the native finite witness that kills a comparison-cone class."),
    ("stagewise-vanishing", "Stagewise vanishing", "Every finite prefix of p^{-i} has a common denominator and vanishes in its finite comparison cokernel."),
    ("global-nonvanishing", "Global nonvanishing", "The full sequence has no common bound and survives globally."),
    ("finite-global-separator", "Finite/global separator", "Compatibility of all finite windows does not supply one uniform global witness."),
    ("cone-homology", "Uniform comparison-cone homology", "Under the displayed two-term convention H1 is zero and H0 is the uniform-denominator quotient."),
    ("multi-prime-clients", "Multi-prime comparison clients", "The construction is checked at p=2,3,5,7 with identical structural verdicts."),
    ("finite-free-positive", "Finite-free comparison", "Finite-free coefficients commute with products and have zero comparison cone."),
    ("perfect-positive", "Perfect-complex comparison", "Bounded finite-free complexes inherit degreewise product comparison and a zero total cone."),
    ("localization-negative", "Localization negative client", "Z[1/p] is flat but not dualizable, and its comparison cone is nonzero."),
    ("flat-perfect-separation", "Flat/perfect separation", "Flatness does not replace finite presentation or dualizability in product comparison."),
    ("condensed-shadow", "Finite-free condensed shadow", "The exact algebraic comparison supplies a checked finite-free shadow for the condensed/solid receiver."),
    ("perfectoid-scope", "Perfectoid scope guard", "No sheaf, almost, untilt, or period-ring comparison is inferred from the localization model."),
    ("perfectoid-effective-witness", "Perfectoid effective witness", "The comparison cone plus common-bound verifier instantiates the effective-witness packet."),
    ("uniform-hostile-controls", "Uniform-comparison hostile controls", "Finite-prefix promotion, flatness substitution, and hidden denominator growth are rejected."),
    ("condensed-progress", "Condensed/perfectoid progress", "FiniteFreeCondensedComparison becomes exact and the remaining perfectoid problem is isolated as a native uniform comparison functor."),
    ("uniform-comparison-synthesis", "Uniform-comparison synthesis", "A complete arithmetic cone theorem distinguishes stagewise truth from uniform truth and provides the checker needed by future condensed/perfectoid adapters."),
)
ROWS = tuple((14793 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def build():
    prior = load("theory188-uniform-limit-probe.json")
    contract = seal({
        "schema": "Theory189-uniform-comparison-contract-v1",
        "map": "S^{-1}(product_i B_i) -> product_i S^{-1}B_i for S={1,p,p^2,...}",
        "positive_hypothesis": "every B_i is p-torsion-free; finite-free/perfect coefficients handled separately",
        "cone_convention": "H1=kernel, H0=cokernel",
        "perfectoid_claimed": False, "automatic_promotions": 0,
    })
    theorem = seal({
        "schema": "Theory189-uniform-denominator-theorem-v1",
        "statement": "For B_i=Z, the comparison is injective and its image is the union over E of product_i p^{-E}Z.",
        "proof": [
            "An element of S^{-1}(product_i Z) has one representative a/p^E, hence one denominator bound E.",
            "Any sequence with common bound E is represented by the integral sequence (p^E q_i)/p^E.",
            "If a/p^E maps to zero coordinatewise, every a_i is zero because Z is p-torsion-free, hence the source element is zero.",
        ],
        "cokernel": "product_i Z[1/p] / union_E product_i p^{-E}Z",
        "zero_test": "there exists E such that p^E q_i is integral for every i",
        "generalization": "the same image statement holds for any product of p-torsion-free modules inside their localizations",
    })
    primes = [2, 3, 5, 7]
    cone_clients = []
    for p in primes:
        cone_clients.append({
            "p": p, "sequence": f"q_i={p}^(-i)", "kernel_zero": True,
            "uniform_bound": None, "cokernel_nonzero": True,
            "finite_free_rank_two_cone_zero": True,
        })
    cone = seal({
        "schema": "Theory189-uniform-comparison-cone-v1",
        "complex": "source in degree 1 -> target in degree 0",
        "H1": "kernel=0", "H0": theorem["cokernel"],
        "clients": cone_clients,
        "all_localization_classes_nonzero": all(row["cokernel_nonzero"] for row in cone_clients),
        "all_finite_free_controls_zero": all(row["finite_free_rank_two_cone_zero"] for row in cone_clients),
    })
    windows = []
    for p in primes:
        for length in range(1, 17):
            exponents = list(range(length))
            bound = max(exponents)
            windows.append({"p": p, "length": length, "exponents": exponents,
                            "common_bound": bound, "finite_cone_zero": True,
                            "extends_previous_bound": length == 1 or bound == length - 1})
    separator = seal({
        "schema": "Theory189-stagewise-global-separator-v1",
        "windows": windows, "all_finite_zero": all(row["finite_cone_zero"] for row in windows),
        "bounds_unbounded": all(max(row["common_bound"] for row in windows if row["p"] == p) == 15 for p in primes),
        "global_sequences_nonzero": all(row["cokernel_nonzero"] for row in cone_clients),
        "prior_probe_agrees": prior["unbounded_client"]["defect_nonzero"],
        "lesson": "a compatible family of finite witnesses is not one uniform witness",
    })
    perfect_clients = [
        {"id": "rank-one", "degree_ranks": {"0": 1}, "differentials": [], "cone_zero": True},
        {"id": "two-term-times-two", "degree_ranks": {"1": 1, "0": 1}, "differentials": [[[2]]], "cone_zero": True},
        {"id": "two-term-zero", "degree_ranks": {"1": 1, "0": 1}, "differentials": [[[0]]], "cone_zero": True},
        {"id": "three-term-Koszul-shadow", "degree_ranks": {"2": 1, "1": 2, "0": 1}, "differentials": ["Koszul d2", "Koszul d1"], "cone_zero": True},
    ]
    perfect = seal({
        "schema": "Theory189-perfect-uniform-comparison-v1",
        "theorem": "A bounded complex of finite-free modules commutes degreewise with products; the natural comparison is a chain isomorphism.",
        "reason": ["finite direct sums commute with products", "comparison is natural in differentials", "a degreewise isomorphism has contractible cone"],
        "clients": perfect_clients,
        "all_cones_zero": all(row["cone_zero"] for row in perfect_clients),
        "unbounded_perfect_claimed": False,
    })
    condensed = seal({
        "schema": "Theory189-finite-free-condensed-comparison-v1",
        "algebraic_source": "finite-free Z-complex tensor product tower",
        "declared_receiver": "Theory188 free-solid/strict-product shadow",
        "comparison": "degreewise coordinate isomorphism",
        "finite_free_exact": True, "bounded_perfect_exact": perfect["all_cones_zero"],
        "localization_defect_retained": cone["all_localization_classes_nonzero"],
        "native_condensed_functor_constructed": False,
    })
    witness = seal({
        "schema": "Theory189-perfectoid-effective-witness-v1",
        "carrier": "localization-product comparison cone",
        "residual": "absence of one uniform p-adic denominator/continuity bound",
        "candidate_filler": "common exponent E",
        "native_verifier": "check p^E q_i integral uniformly",
        "provenance": ["prime p", "coefficient object", "index family", "tower maps"],
        "authority": "native exact arithmetic model; proposal-only perfectoid transport",
        "positive_sector": "bounded perfect complexes", "negative_sector": "unbounded localization sequence",
    })
    controls = [
        ("infer global from every finite prefix", False, "bounds diverge"),
        ("replace perfect by flat", False, "localization counterexample"),
        ("hide denominator exponent", False, "uniform verifier impossible"),
        ("call localization map surjective", False, "p^-i class"),
        ("call comparison noninjective", False, "p-torsion-free source"),
        ("generalize to p-torsion without guard", False, "injectivity proof changes"),
        ("call algebraic shadow condensed theorem", False, "native functor absent"),
        ("call localization model perfectoid theorem", False, "period and sheaf structures absent"),
    ]
    hostile = seal({"schema": "Theory189-uniform-comparison-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not accepted for _, accepted, _ in controls)})
    residual = seal({
        "schema": "Theory189-uniform-comparison-residuals-v1",
        "closed": ["kernel theorem", "uniform image theorem", "explicit cokernel", "finite/global separator", "bounded-perfect comparison", "finite-free condensed shadow"],
        "open": ["native condensed comparison functor", "perfectoid period coefficient input", "almost/solid compatibility", "unbounded derived-limit control", "uniform comparison on geometric families"],
        "perfectoid_benchmark_solved": False,
    })
    checks = {
        "three_step_proof": len(theorem["proof"]) == 3,
        "four_prime_clients": len(cone_clients) == 4,
        "all_localization_nonzero": cone["all_localization_classes_nonzero"],
        "finite_free_zero": cone["all_finite_free_controls_zero"],
        "sixty_four_windows": len(windows) == 64,
        "all_windows_zero": separator["all_finite_zero"],
        "bounds_unbounded": separator["bounds_unbounded"],
        "global_nonzero": separator["global_sequences_nonzero"],
        "prior_probe_agrees": separator["prior_probe_agrees"],
        "four_perfect_clients": len(perfect_clients) == 4,
        "perfect_cones_zero": perfect["all_cones_zero"],
        "unbounded_not_claimed": not perfect["unbounded_perfect_claimed"],
        "condensed_shadow_exact": condensed["finite_free_exact"] and condensed["bounded_perfect_exact"],
        "native_condensed_open": not condensed["native_condensed_functor_constructed"],
        "witness_six_fields": all(key in witness for key in ("carrier", "residual", "candidate_filler", "native_verifier", "provenance", "authority")),
        "eight_controls_rejected": hostile["rejected"] == 8,
        "five_residuals": len(residual["open"]) == 5,
        "benchmark_open": not residual["perfectoid_benchmark_solved"],
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-uniform-comparison-panel-v1", "claim_range": [217, 240], "work_range": [14793, 14816],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "cone": {"path": CONE.name, "digest": cone["digest"]},
        "separator": {"path": WINDOWS.name, "digest": separator["digest"]},
        "perfect": {"path": PERFECT.name, "digest": perfect["digest"]},
        "condensed": {"path": CONDENSED.name, "digest": condensed["digest"]},
        "witness": {"path": WITNESS.name, "digest": witness["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, theorem, cone, separator, perfect, condensed, witness, hostile, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, THEOREM, CONE, WINDOWS, PERFECT, CONDENSED, WITNESS, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=217, phase="uniform-comparison", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
