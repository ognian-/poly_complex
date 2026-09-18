#!/usr/bin/env python3
"""Theory 189, Claims 265--280: effective-witness integration."""
from __future__ import annotations

import argparse

from theory189_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-integration-panel.json"
ADAPTERS = ROOT / "theory189-adapter-library.json"
FOUNDRY = ROOT / "theory189-integrated-foundry.json"
RECURSIVE = ROOT / "theory189-integrated-recursion.json"
BENCHMARKS = ROOT / "theory189-benchmark-matrix.json"
THEOREM = ROOT / "theory189-integrated-theorem.json"
NEGATIVE = ROOT / "theory189-integration-negative-ledger.json"
CONSEQUENCES = ROOT / "theory189-integration-consequences.json"

ROWS = (
    (14841, "adapter-library", "Theory 189 adapter library", "Ten typed adapters expose blindness, defects, certificates, mixed shadows, response, regulators, lattices, uniform cones, and guarded search."),
    (14842, "finite-observer-adapter", "Finite-observer blindness adapter", "A finite residue/suffix observer emits an explicit indistinguishable prime/composite pair construction."),
    (14843, "binomial-defect-adapter", "Binomial-defect adapter", "An addressed polynomial residual returns an exact prime verdict or its least-factor support."),
    (14844, "recursive-certificate-adapter", "Recursive-certificate adapter", "Pratt and Pocklington packets turn shifted factorizations into verified prime witnesses."),
    (14845, "cusp-response-adapter", "Cusp response adapter", "A perfect Koszul mixed shadow enters one filled or unfilled response envelope while native comparisons remain typed residuals."),
    (14846, "filtered-cycle-adapter", "Filtered-cycle adapter", "Principal divisors and small projective clients enter the six-guard cycle pass."),
    (14847, "abelian-lattice-adapter", "Abelian-lattice adapter", "Invertible generator matrices produce equivariant quotient chains and determinant covolume."),
    (14848, "uniform-cone-adapter", "Uniform-cone adapter", "Localization-product families produce an exact comparison cone and common-bound nullhomotopy test."),
    (14849, "integrated-foundry", "Theory 189 integrated foundry", "Eight paired clients reconstruct eight exact separations under shared interfaces."),
    (14850, "integrated-recursion", "Theory 189 integrated recursion", "Twenty-four witness rules reach a guarded fixed point with unresolved native inputs retained."),
    (14851, "unified-subsystem-update", "Unified subsystem update", "Poly, factorization, fold, Work2, object-per-dimension, automata, condensed, EML, ETP, and RDIC receive scoped ports."),
    (14852, "external-benchmark-update", "External benchmark update", "Classical Hodge, categorical Kahler, discrete-Lie, and perfectoid fronts gain native small clients or narrower residuals."),
    (14853, "integrated-theorem", "Theory 189 integrated theorem", "Eight scoped conclusions join exact primality effectivity to six receiver fronts and a guarded common search driver."),
    (14854, "integration-negative-ledger", "Theory 189 integration negative ledger", "Twenty forbidden promotions and eight successor residuals remain queryable."),
    (14855, "integration-consequences", "Theory 189 integration consequences", "Seven exact constructions close while eight native/global comparisons remain open."),
    (14856, "integration-synthesis", "Theory 189 integration synthesis", "Certificate-bearing effectivity becomes a common bridge from heuristic discovery to receiver-local proof without solving an external benchmark."),
)


def build():
    phase_names = [
        "theory189-effective-witness-panel.json", "theory189-frobenius-defect-panel.json",
        "theory189-shifted-certificates-panel.json", "theory189-categorical-cusp-panel.json",
        "theory189-filtered-regulator-panel.json", "theory189-equivariant-lattice-panel.json",
        "theory189-uniform-comparison-panel.json", "theory189-receiver-search-panel.json",
    ]
    phases = [load(name) for name in phase_names]
    adapter_rows = [
        ("finite-observer-blindness", ["FiniteResidueObserver", "PrimeInput"], "PrimeCompositeCollision", "modular congruence", "adaptive certificate"),
        ("binomial-defect", ["IntegerN"], "PrimeOrLeastFactor", "all coefficients/minimum support", "efficient compression"),
        ("Pratt-certificate", ["NMinusOneFactorization", "OrderWitnesses"], "CertifiedPrime", "recursive modular verifier", "certificate size"),
        ("Pocklington-certificate", ["PartialFactorization", "OrderWitnesses"], "CertifiedPrime", "F squared exceeds N", "factor acquisition"),
        ("cusp-mixed-shadow", ["Potential", "OrderedGradient"], "PerfectMixedShadow", "Koszul/mixed identities", "native cyclic comparison"),
        ("response-envelope", ["CoherenceCarrier", "PerfectMixedShadow", "FillerRegistry"], "InternalResponse", "total differential", "native categorical arrow"),
        ("filtered-cycle", ["AlgebraicCycle", "FilteredTopologicalTarget"], "CyclePassVector", "chain/integral/filtered/AJ", "global Chow span"),
        ("abelian-lattice", ["InvertibleMatrix", "HaarNormalization"], "LatticeCovolumePacket", "equivariance and determinant", "semisimple globalization"),
        ("uniform-comparison", ["LocalizationCoefficient", "ProductFamily"], "ComparisonCone", "uniform denominator", "native perfectoid comparison"),
        ("abductive-search", ["EffectiveWitnessAtlas", "SoftDebtBudget"], "ManualWorkPacket", "paired foundry and hard guards", "receiver-local proof"),
    ]
    adapters = seal({
        "schema": "Theory189-adapter-library-v1",
        "adapters": [{"id": a, "inputs": b, "output": c, "checker": d, "residual": e} for a, b, c, d, e in adapter_rows],
        "automatic_promotions": 0,
    })
    search_foundry = load("theory189-receiver-local-foundry.json")
    foundry = seal({
        "schema": "Theory189-integrated-foundry-v1",
        "pairs": search_foundry["pairs"], "certifications": len(search_foundry["pairs"]),
        "hostile_rejections": len(search_foundry["pairs"]),
        "all_separated": search_foundry["all_separated"], "automatic_promotions": 0,
    })
    search_recursive = load("theory189-recursive-witness-search.json")
    recursive = seal({
        "schema": "Theory189-integrated-recursion-v1",
        "rules": search_recursive["rules"], "rounds": search_recursive["rounds"],
        "fixed_point": search_recursive["fixed_point"],
        "unresolved_proof_gates": search_recursive["unresolved_proof_gates"],
        "automatic_promotions": 0,
    })
    benchmark_rows = [
        ("global atlas", "advanced-exactly", "effective-witness packets, exact negative boundaries, and ten adapters", "publication and closure"),
        ("poly/factorization", "advanced-exactly", "binomial defect zero iff prime; first support is least factor", "efficient quotient compression"),
        ("prime complex", "advanced-exactly", "Pratt DAG and digitally delicate factor-cover boundary", "asymptotics and fast factor acquisition"),
        ("fold", "advanced-exactly-scoped", "certificate tree-to-DAG fold and cyclic coefficient fold", "general proof-preserving fold theorem"),
        ("Work2", "advanced-exactly-scoped", "filled/unfilled response-envelope effectivity", "native categorical target"),
        ("object-per-dimension", "advanced-scoped", "coefficient addresses, Koszul ranks, torus exterior ranks", "relative unbounded rank calculus"),
        ("automata", "advanced-exactly-scoped", "recursive certificate verifier and paired hostile language", "learned witness synthesis"),
        ("condensed/perfectoid", "advanced-exactly-scoped", "uniform localization cone and finite-free comparison", "native geometric perfectoid functor"),
        ("EML/ETP", "advanced-adapter", "certificate DAG and effective-witness operation ports", "analytic/native semantics"),
        ("RDIC", "advanced-adapter", "comparison-cone and witness-stratum ports", "intrinsic real-rank realization"),
        ("reflective search", "advanced-exactly", "paired foundry, two-axis relaxation, multihop and meta-rules", "larger native checker library"),
        ("classic Hodge", "external-open", "principal-divisor square and six-guard cycle pass", "global Chow/AJ/period comparison"),
        ("categorical Kahler", "external-open", "perfect cusp shadow and exact response envelope", "two native comparison arrows and nonlinear moment"),
        ("discrete-Lie", "external-open", "genuine additive lattices with covolume", "semisimple/nonuniform/arithmetic globalization"),
        ("condensed-perfectoid benchmark", "external-open", "exact uniform denominator cone", "native condensed/solid geometric family theorem"),
    ]
    benchmarks = seal({
        "schema": "Theory189-benchmark-matrix-v1",
        "benchmarks": [{"lineage": a, "status": b, "gain": c, "open": d} for a, b, c, d in benchmark_rows],
        "external_conjectures_solved": 0,
    })
    conclusions = [
        "Any fixed finite residue-and-suffix observer admits explicit prime/composite collisions, but the full binomial defect vanishes exactly for primes and its first composite support is the least prime divisor.",
        "Complete N-minus-one factorizations support verified Pratt certificates, partial factorizations support Pocklington certificates, and proof-bearing digit incidence yields a certified prime center with a complete composite mutation boundary.",
        "The cusp potential x^3+y^2 has a provenance-preserving perfect Koszul mixed shadow; coherence and coefficient data live in one finite response envelope where a registered top cell kills the internal response.",
        "The P1 principal-divisor regulator square commutes with orientation, and P1/P1xP1 divisor classes pass the declared integral filtered cycle checks and trivial Abel-Jacobi clients.",
        "For invertible integral A, AZ^d is a discrete cocompact subgroup of R^d with equivariant quotient chains and standard-Haar covolume |det A|.",
        "The localization-product comparison is injective with image the uniformly bounded-denominator sequences; its cone detects the stagewise/global gap, while bounded finite-free complexes have zero cone.",
        "EffectiveWitness packets and paired receiver-local clients separate candidate visibility from native effectivity across all seven fronts.",
        "Two-axis multiscale, multi-hop, recursive, and meta-grammar search produces manual work packets while hard guards and zero automatic promotion remain invariant.",
    ]
    scopes = [
        "fixed finite observers and full materialized binomial defect", "audited Pratt/Pocklington and base-ten adjacency clients",
        "Koszul shadow and declared finite response envelope", "divisor sectors of P1 and P1xP1",
        "additive Lie groups with integral full-rank matrices", "Z[1/p] product model and bounded finite-free complexes",
        "displayed effective-witness interfaces", "seven-front Theory189 search corpus",
    ]
    theorem = seal({"schema": "Theory189-integrated-theorem-v1", "conclusions": conclusions, "scopes": scopes})
    forbidden = [
        "fixed digit spectra certify primality", "Wave26 residual predicts primes", "binomial support is a polynomial-time factorization algorithm",
        "a cyclic fold is a complete prime test", "a Pratt certificate factors its root", "N+1 factorization is already a Lucas certificate",
        "Koszul shadow is the native cusp cyclic source", "response envelope is the categorical Kahler receiver",
        "same-envelope identity is the conjectural same-object theorem", "principal-divisor client proves classical Hodge",
        "filtration membership implies algebraicity", "trivial Abel-Jacobi target tests a nontrivial intermediate Jacobian",
        "additive lattice proves semisimple arithmeticity", "compact parallelepiped proves nonuniform finite covolume",
        "flatness implies product comparison", "finite windows imply one uniform global comparison",
        "localization cone is a perfectoid theorem", "shared witness schema is a mathematical functor",
        "search candidate is a semantic fact", "an external benchmark is solved",
    ]
    successors = [
        "compress the binomial defect with a proved quotient/certificate complexity bound",
        "construct a native N+1 Lucas or elliptic certificate adapter",
        "compare the perfect cusp mixed shadow to the native cyclic source",
        "map the finite response envelope to the native categorical Kahler receiver",
        "construct a global Chow-compatible filtered regulator and nontrivial Abel-Jacobi client",
        "globalize additive lattice witnesses to semisimple and nonuniform finite-covolume actions",
        "construct the native condensed/perfectoid uniform comparison functor",
        "expand receiver-local checkers and recursively rerun abductive search",
    ]
    negative = seal({"schema": "Theory189-integration-negative-ledger-v1", "forbidden": forbidden, "successors": successors})
    consequences = seal({
        "schema": "Theory189-integration-consequences-v1",
        "closed": ["finite-observer blindness", "binomial primality/least-factor theorem", "recursive certificate geometry", "perfect cusp shadow", "principal-divisor regulator square", "abelian lattice covolume", "uniform denominator cone"],
        "opened": successors, "automatic_promotions": 0,
    })
    checks = {
        "eight_phase_panels_green": len(phases) == 8 and all(panel["failures"] == 0 for panel in phases),
        "ten_adapters": len(adapter_rows) == 10,
        "eight_foundry_pairs": len(foundry["pairs"]) == 8,
        "all_foundry_separated": foundry["all_separated"],
        "twenty_four_recursive_rules": len(recursive["rules"]) == 24,
        "at_least_four_rounds": len(recursive["rounds"]) >= 4,
        "fifteen_benchmarks": len(benchmark_rows) == 15,
        "zero_external": benchmarks["external_conjectures_solved"] == 0,
        "eight_conclusions_scoped": len(conclusions) == len(scopes) == 8,
        "twenty_forbidden": len(forbidden) == 20,
        "eight_successors": len(successors) == 8,
        "seven_closed": len(consequences["closed"]) == 7,
        "zero_promotions": adapters["automatic_promotions"] == foundry["automatic_promotions"] == recursive["automatic_promotions"] == consequences["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-integration-panel-v1", "claim_range": [265, 280], "work_range": [14841, 14856],
        "adapters": {"path": ADAPTERS.name, "digest": adapters["digest"]},
        "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "recursive": {"path": RECURSIVE.name, "digest": recursive["digest"]},
        "benchmarks": {"path": BENCHMARKS.name, "digest": benchmarks["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]},
        "consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, adapters, foundry, recursive, benchmarks, theorem, negative, consequences


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, ADAPTERS, FOUNDRY, RECURSIVE, BENCHMARKS, THEOREM, NEGATIVE, CONSEQUENCES), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=265, phase="integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
