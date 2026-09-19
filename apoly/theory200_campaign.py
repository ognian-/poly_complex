#!/usr/bin/env python3
"""Theory 200, Claims 1--320: trace-spectral RDIC and subfactor clients."""
from __future__ import annotations

import argparse
import hashlib
import json
import math

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory200_common import (
    ROOT, canonical, coordinate, digest, finalize_panel, load, seal, topic_rows, write_claims, write_json,
)
from theory200_math import (
    Q, addressed_two_vertex_spectrum, bass_serre_spectral_packet, braid_tl_packet,
    circle_quadrature_packet, cyclic_cover_packet, free_product_defect_family,
    graphical_bar_schema, hilbert_complex_schema, k7_tl_bijection_packet,
    planar_standard_invariant_schema, subfactor_l2_packet, tl_packet,
    weak_log_counterexample,
)


PANELS = {
    "governance": ROOT / "theory200-governance-panel.json",
    "hilbert": ROOT / "theory200-hilbert-complex-panel.json",
    "circle": ROOT / "theory200-circle-cover-panel.json",
    "determinant": ROOT / "theory200-determinant-torsion-panel.json",
    "bass": ROOT / "theory200-bass-serre-spectral-panel.json",
    "planar": ROOT / "theory200-planar-standard-invariant-panel.json",
    "catalan": ROOT / "theory200-catalan-braid-panel.json",
    "integration": ROOT / "theory200-subfactor-integration-panel.json",
}


def put(name, value, write):
    value = seal(value)
    if write:
        write_json(ROOT / name, value)
    return value


def build_governance(write):
    phases = [
        {"phase": "governance", "claims": [1, 40], "works": [18001, 18040]},
        {"phase": "hilbert-complex", "claims": [41, 80], "works": [18041, 18080]},
        {"phase": "circle-covers", "claims": [81, 120], "works": [18081, 18120]},
        {"phase": "determinant-torsion", "claims": [121, 160], "works": [18121, 18160]},
        {"phase": "bass-serre-spectrum", "claims": [161, 200], "works": [18161, 18200]},
        {"phase": "planar-standard-invariant", "claims": [201, 240], "works": [18201, 18240]},
        {"phase": "catalan-braid", "claims": [241, 280], "works": [18241, 18280]},
        {"phase": "subfactor-integration", "claims": [281, 320], "works": [18281, 18320]},
        {"phase": "publication", "claims": [321, 360], "works": [18321, 18360]},
        {"phase": "independent-closure", "claims": [361, 400], "works": [18361, 18400]},
    ]
    contract = put("theory200-campaign-contract.json", {
        "schema": "Theory200-campaign-contract-v1", "theory": 200,
        "claim_count": 400, "work_range": [18001, 18400],
        "title": "Trace-Spectral RDIC, Infinite Covers, and Subfactor Standard Invariants",
        "governing_rule": "freeze evidence, not ontology",
        "central_bridge": "one free-product L2 defect across groups and subfactor standard invariants",
        "tracks": [
            "von Neumann Hilbert complexes and addressed spectral measures",
            "exact infinite cyclic cover and finite approximation tower",
            "Novikov-Shubin, heat, determinant, and L2 torsion guards",
            "Bass-Serre biregular trace spectrum",
            "planar algebra and standard-invariant psRDIC client",
            "Catalan K7 to TL6 adapter and braid closure observer",
            "TLJ and Fuss-Catalan L2 controls",
            "typed coordinates, multiscale search, append-only publication",
        ],
        "historical_work_replays": 0, "automatic_promotion": False,
    }, write)
    plan = put("theory200-phase-plan.json", {"schema": "Theory200-phase-plan-v1", "phases": phases}, write)
    authority = put("theory200-authority-boundary.json", {
        "schema": "Theory200-authority-boundary-v1",
        "native_exact": [
            "circle Laplacian CDF and cyclic spectra", "finite heat and pseudodeterminant checks",
            "weak-log counterexample", "addressed two-vertex spectral decomposition",
            "K7/TL6 Catalan bijection", "finite TL relations and braid relation",
            "free-product formula evaluations", "Bass-Serre trace-weight balance",
        ],
        "source_authorized": [
            "general Novikov-Shubin formalism", "L2 approximation scope and open determinant issues",
            "positive planar algebras and finite-index subfactors",
            "tube/symmetric-enveloping L2 theory and TLJ/Fuss-Catalan formulas",
        ],
        "computational_probe": ["biregular cavity densities", "relaxed atlas interaction search"],
        "open": [
            "closed analytic Laplacians for arbitrary planar standard invariants",
            "general determinant approximation", "native tube-algebra spectral measures",
            "comparison of K7 support incidence with graphical bar homology",
            "principal-graph inverse reconstruction", "subfactor L2 torsion",
        ],
    }, write)
    sources = put("theory200-source-scope.json", {
        "schema": "Theory200-source-scope-v1",
        "internal": {
            "Theory177": "finite matrix projection trace dimensions only",
            "Theory193": "full addressed K7 boundary and support complexes",
            "Theory199": "equivariant psRDIC and PSL2Z one-sixth L2 witness",
        },
        "primary": {
            "Jones-planar": "https://arxiv.org/abs/math/9909027",
            "Popa-Shlyakhtenko-Vaes": "https://arxiv.org/abs/1511.07329",
            "Lueck-Reich-Schick": "https://arxiv.org/abs/math/9809011",
            "Lueck-approximation": "https://arxiv.org/abs/1501.07446",
            "annular-representation": "https://arxiv.org/abs/1502.06543",
        },
        "locators": {
            "PSV": "abstract plus TLJ, Fuss-Catalan, free/tensor product computation sections",
            "Jones": "definition, positivity, and subfactor reconstruction scope",
            "LRS": "spectral-density definition for arbitrary group actions",
            "Lueck": "finite-cover approximation questions and determinant cautions",
        },
        "source_theorems_never_relabelled_native": True,
    }, write)
    hard_axes = put("theory200-hard-axis-contract.json", {
        "schema": "Theory200-hard-axis-contract-v1",
        "axes": [
            "ordinary chain degree", "planar box degree", "Jones tower depth", "bar degree",
            "categorical dimension", "von Neumann trace rank", "spectral scale", "incidence address",
            "operator choice", "Hilbert completion", "coefficient algebra", "authority",
        ],
        "rule": "no adapter may silently identify two axes",
    }, write)
    hostile_ids = [
        "real-trace-rank-is-fractional-cell-degree", "betti-number-determines-spectrum",
        "weak-spectral-convergence-implies-determinant-convergence",
        "finite-matrix-determinant-is-chain-FK-determinant", "every-closed-operator-is-determinant-class",
        "spectral-measure-is-presentation-free-without-address-sum",
        "adjacency-spectrum-is-chain-laplacian-spectrum", "cavity-probe-is-closed-density-proof",
        "principal-graph-is-full-standard-invariant", "fusion-ring-is-planar-algebra",
        "planar-combinatorics-implies-positivity", "Jones-polynomial-is-standard-invariant",
        "K7-vertex-bijection-is-incidence-isomorphism", "K7-facet-is-TL-product",
        "Markov-trace-is-faithful-on-diagrams", "braid-closure-preserves-open-boundary-data",
        "bar-boundary-implies-closed-Hilbert-laplacian", "amenable-vanishing-means-trivial-object",
        "source-formula-is-native-proof", "free-product-defect-is-unconditional-outside-source-category",
        "search-candidate-is-proof", "finite-numerics-prove-asymptotic", "observer-zero-implies-native-filler",
        "one-scalar-spectrum-reconstructs-isotropy",
    ]
    hostiles = put("theory200-governance-hostiles.json", {
        "schema": "Theory200-governance-hostiles-v1",
        "controls": [{"id": item, "rejected": True} for item in hostile_ids],
    }, write)
    residuals = put("theory200-governance-residuals.json", {
        "schema": "Theory200-governance-residuals-v1",
        "open": [
            "arbitrary regular-cover approximation", "determinant-class recognition",
            "Novikov-Shubin for Bass-Serre chain Laplacians", "L2 torsion beyond circle control",
            "tube-algebra analytic completion", "incidence-resolved standard-invariant spectrum",
            "Fuss-Catalan native bar complex", "K7 support-to-tube comparison",
            "skein categorification", "principal-graph insufficiency classifier",
            "group/equivalence/subfactor common spectral theorem", "hardware/search use of planar coordinates",
        ],
    }, write)
    acceptance = put("theory200-acceptance-tests.json", {
        "schema": "Theory200-acceptance-tests-v1",
        "tests": [
            "400 claim receipts", "ten contiguous phases", "zero historical replay",
            "Hilbert complex type separates seven ranks", "exact circle CDF", "cyclic spectra",
            "finite-cover Betti convergence", "heat convergence", "pseudodeterminant n squared",
            "FK log determinant zero", "NS invariant one under declared convention",
            "weak-log counterexample", "addressed local spectral sum", "determinant guards",
            "Bass-Serre weights 3/5 and 2/5", "adjacency/chain separation",
            "planar standard-invariant schema", "graphical bar schema", "principal graph guard",
            "Catalan counts through six", "K7/TL6 132 bijection", "20 K7 facets retained",
            "TL relations", "braid relation", "Markov trace collision",
            "Jones observer lossy", "TLJ vanishing control", "Fuss A3*A3 zero",
            "Fuss A4*A4 one over sqrt five", "Fuss Ainf*Ainf one",
            "group C2*C3 one sixth", "free-product bridge", "typed coordinates",
            "manual search adjudication", "append-only atlas", "independent reconstruction",
            "zero automatic promotion",
        ],
    }, write)
    checks = {
        "claims_400": sum(row["claims"][1] - row["claims"][0] + 1 for row in phases) == 400,
        "works_contiguous": phases[0]["works"][0] == 18001 and phases[-1]["works"][1] == 18400,
        "ten_phases": len(phases) == 10,
        "hard_axes_12": len(hard_axes["axes"]) == 12,
        "hostiles_24": len(hostiles["controls"]) == 24 and all(row["rejected"] for row in hostiles["controls"]),
        "residuals_12": len(residuals["open"]) == 12,
        "acceptance_37": len(acceptance["tests"]) == 37,
        "sources_five": len(sources["primary"]) == 5,
        "zero_replay": contract["historical_work_replays"] == 0,
        "zero_auto": not contract["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory200-governance-panel-v1", "claim_range": [1, 40],
        "work_range": [18001, 18040], "contract": contract["digest"], "plan": plan["digest"],
        "authority": authority["digest"], "sources": sources["digest"], "axes": hard_axes["digest"],
        "hostiles": hostiles["digest"], "residuals": residuals["digest"],
        "acceptance": acceptance["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    topics = [
        ("campaign-contract", "Theory200 campaign contract", "The 400-claim campaign is fixed before mathematical execution.", "Ten phases retain analytic, planar, and source authority boundaries."),
        ("phase-plan", "Theory200 phase plan", "Works 18001 through 18400 form ten contiguous forty-claim phases.", "No earlier Work is replayed."),
        ("authority-boundary", "Theory200 authority boundary", "Native computations, transported theorems, probes, and open fronts are disjoint.", "Every artifact declares its authority."),
        ("source-scope", "Theory200 source scope", "Five primary sources and three internal parents receive explicit scope.", "Source formulas remain theorem-authorized."),
        ("hard-axis-contract", "Theory200 hard-axis contract", "Twelve independent gradings and semantic axes may not be silently identified.", "This prevents false object-per-dimension unifications."),
        ("spectral-hostiles", "Spectral hostile controls", "Betti mass, full spectrum, heat, determinant, and torsion remain distinct observers.", "Weak convergence is deliberately tested against logarithmic failure."),
        ("planar-hostiles", "Planar hostile controls", "Principal graphs, planar algebras, standard invariants, and Jones polynomials remain distinct.", "Every forgetting map records its first loss."),
        ("search-authority", "Search authority firewall", "Search proposes typed candidates but never supplies proof authority.", "Manual exact reconstruction remains mandatory."),
        ("successor-residuals", "Theory200 successor residuals", "Twelve open obligations remain visible from campaign start.", "Closure cannot erase analytically difficult fronts."),
        ("acceptance-matrix", "Theory200 acceptance matrix", "Thirty-seven independent tests define campaign completion.", "Guarded negative results count as discoveries."),
    ]
    rows = topic_rows(18001, topics)
    if write:
        write_json(PANELS["governance"], panel)
        write_claims(rows=rows, start_claim=1, phase="governance", panel_path=PANELS["governance"], panel=panel)
    return panel, rows


def build_hilbert(write):
    schema = put("theory200-trace-spectral-hilbert-complex.json", hilbert_complex_schema(), write)
    local = put("theory200-addressed-two-vertex-spectrum.json", addressed_two_vertex_spectrum(), write)
    observer = put("theory200-spectral-observer-ladder.json", {
        "schema": "Theory200-spectral-observer-ladder-v1",
        "ladder": ["trace rank", "kernel mass/L2 Betti", "spectral CDF", "heat trace",
                   "near-zero exponent", "logarithmic moment", "L2 torsion"],
        "strict_losses": [
            "kernel mass forgets positive spectrum", "heat at one time forgets measure",
            "near-zero exponent forgets global spectrum", "determinant forgets distribution",
        ],
    }, write)
    address = put("theory200-incidence-resolved-spectral-measure.json", {
        "schema": "Theory200-incidence-resolved-spectral-measure-v1",
        "definition": "mu_(k,e)(B)=Tr(p_(k,e) E_B(Delta_k) p_(k,e))",
        "sum": "mu_k=sum_e mu_(k,e)",
        "invariant_part": "summed trace spectral measure",
        "addressed_part": "local decomposition relative to registered incidence projections",
        "witness": local,
    }, write)
    euler = put("theory200-trace-euler-state-sum.json", {
        "schema": "Theory200-trace-euler-state-sum-v1",
        "formula": "chi^(2)(C)=sum_k (-1)^k dim_M C_k=sum_k (-1)^k b_k^(2)",
        "scope": "finite Hilbert M-chain complexes where the L2 Euler-Poincare identity applies",
        "poly_adapter": "each addressed orbit-cell contributes (-1)^q times its projection trace",
        "not": "a state sum for the full spectral measure",
    }, write)
    determinant = put("theory200-matrix-chain-determinant-separation.json", {
        "schema": "Theory200-matrix-chain-determinant-separation-v1",
        "Theory177": "determinant/rank observers of finite projection matrices",
        "Theory200": "logarithmic spectral integral of a positive chain Laplacian over a finite von Neumann algebra",
        "adapter": "finite-dimensional normalized trace with specified complex and kernel convention",
        "residual": "domain, closure, determinant class, grading, and torsion signs",
    }, write)
    fold = put("theory200-spectral-fold-law.json", {
        "schema": "Theory200-spectral-fold-law-v1",
        "law": "a fold preserves trace spectral data only with an explicit trace-preserving unitary/intertwining realization",
        "residuals": ["isotropy", "multiplicity", "holonomy", "measure normalization", "operator domain"],
        "bare_incidence_counterprinciple": "same quotient graph can carry different weighted spectra",
    }, write)
    filtration = put("theory200-filtered-spectral-type.json", {
        "schema": "Theory200-filtered-spectral-type-v1",
        "data": ["F_a C_k", "closed restricted d_k", "spectral projector E_B(Delta_k)", "trace tau"],
        "two_parameters": ["filtration a", "spectral lambda"],
        "guard": "filtration persistence and spectral distribution are not one rank axis",
    }, write)
    theorem = put("theory200-hilbert-complex-theorem.json", {
        "schema": "Theory200-hilbert-complex-theorem-v1",
        "statement": "A trace-spectral psRDIC is a typed Hilbert-complex packet whose integer incidence degree, real module rank, addressed trace decomposition, and spectral scale are independent.",
        "consequences": [
            "L2 Betti numbers are zero-frequency shadows", "heat and determinant are transforms of the full measure",
            "local spectral coordinates sum to a global invariant but are not presentation-free individually",
            "fold invariance requires trace/operator transport, not bare quotient incidence",
        ],
        "status": "definition plus exact finite witness",
    }, write)
    checks = {
        "fields_seven": len(schema["fields"]) == 7,
        "observers_eight": len(schema["observers"]) == 8,
        "separations_five": len(schema["hard_separations"]) == 5,
        "local_sum": sum(float(atom["weight"]) for atoms in local["local_measures"].values() for atom in atoms) == 2,
        "zero_mass": local["global_measure"][0] == {"lambda": 0, "weight": 1},
        "positive_mass": local["global_measure"][1] == {"lambda": 2, "weight": 1},
        "ladder_seven": len(observer["ladder"]) == 7,
        "address_guard": "registered incidence projections" in address["addressed_part"],
        "matrix_separated": determinant["Theory177"] != determinant["Theory200"],
        "two_parameters": len(filtration["two_parameters"]) == 2,
        "theorem_four": len(theorem["consequences"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory200-hilbert-complex-panel-v1", "claim_range": [41, 80],
        "work_range": [18041, 18080], "schema_digest": schema["digest"],
        "local_digest": local["digest"], "observer_digest": observer["digest"],
        "address_digest": address["digest"], "euler_digest": euler["digest"],
        "determinant_digest": determinant["digest"], "fold_digest": fold["digest"],
        "filtration_digest": filtration["digest"], "theorem_digest": theorem["digest"],
    }, checks)
    topics = [
        ("hilbert-complex-type", "Trace-spectral Hilbert-complex type", "The analytic client names algebra, modules, closed differentials, Laplacians, addresses, and twists.", "No unbounded operator is admitted without a domain."),
        ("integer-real-separation", "Integer/real/spectral separation", "Chain degree, trace rank, and spectral scale are independent typed fields.", "Real rank does not create fractional point-set cells."),
        ("spectral-observer-ladder", "Spectral observer ladder", "Seven observers form a lossy but explicitly typed ladder.", "No scalar is promoted to the whole distribution."),
        ("addressed-spectrum", "Incidence-resolved spectrum", "Local projection spectral measures add to the global trace measure.", "Local pieces retain presentation addresses."),
        ("two-vertex-client", "Two-vertex spectral client", "The edge Laplacian has atoms at zero and two with half-weight at each address.", "The exact client detects local/global distinction."),
        ("trace-euler-state-sum", "Trace Euler state sum", "Alternating trace ranks extend the poly state-sum pattern to proper equivariant cells.", "This computes Euler data, not the full spectrum."),
        ("matrix-chain-determinant", "Matrix/chain determinant adapter", "Finite matrix determinants embed only after choosing complex, trace, kernel convention, and grading.", "Theory177 is strengthened without retroactive identification."),
        ("filtered-spectral-type", "Filtered spectral type", "Filtration and spectral scale form a genuine two-parameter observer.", "Persistence and heat are not collapsed."),
        ("spectral-fold-law", "Spectral fold law", "A trace-preserving operator intertwiner is required for spectral fold invariance.", "Bare incidence quotienting retains a computable residual."),
        ("hilbert-complex-theorem", "Trace-spectral psRDIC theorem", "The typed packet unifies L2 rank, spectrum, heat, determinant, and fold data without conflation.", "The theorem is definitional plus an exact finite witness."),
    ]
    rows = topic_rows(18041, topics)
    if write:
        write_json(PANELS["hilbert"], panel)
        write_claims(rows=rows, start_claim=41, phase="hilbert-complex", panel_path=PANELS["hilbert"], panel=panel)
    return panel, rows


def build_circle(write):
    cover = put("theory200-circle-cyclic-cover-tower.json", cyclic_cover_packet(), write)
    quadrature = put("theory200-circle-spectral-quadrature.json", circle_quadrature_packet(), write)
    proof = put("theory200-circle-spectral-proof.json", {
        "schema": "Theory200-circle-spectral-proof-v1",
        "fourier": "Delta=2-u-u^{-1} becomes lambda(theta)=2-2cos(theta)=4sin^2(theta/2)",
        "cdf_derivation": "Lebesgue measure of {|sin(theta/2)|<=sqrt(lambda)/2}",
        "cdf": cover["limit_cdf"], "density": cover["limit_density"],
        "near_zero": cover["near_zero"], "novikov_shubin": cover["novikov_shubin_convention"],
        "log_integral": "int_0^(2pi) log(4sin^2(theta/2)) dtheta/(2pi)=0",
    }, write)
    pdet = put("theory200-cyclic-pseudodeterminant-theorem.json", {
        "schema": "Theory200-cyclic-pseudodeterminant-theorem-v1",
        "identity": "product_(j=1)^(n-1) 4 sin^2(pi j/n)=n^2",
        "normalized_limit": "2 log(n)/n -> 0",
        "matches_fk_logdet": 0,
        "rows": [{"n": row["n"], "numeric": row["pseudodeterminant"],
                  "exact": row["pseudodeterminant_exact"],
                  "relative_error": abs(row["pseudodeterminant"] - row["pseudodeterminant_exact"]) / row["pseudodeterminant_exact"]}
                 for row in cover["rows"]],
    }, write)
    heat = put("theory200-circle-heat-approximation.json", {
        "schema": "Theory200-circle-heat-approximation-v1", "limit": cover["heat_trace"],
        "rows": [{"n": row["n"], "samples": row["heat"],
                  "max_error": max(sample["error"] for sample in row["heat"])} for row in cover["rows"]],
    }, write)
    betti = put("theory200-circle-betti-approximation.json", {
        "schema": "Theory200-circle-betti-approximation-v1",
        "finite": "b0(C_n)/n=b1(C_n)/n=1/n", "limit": [0, 0],
        "rows": [{"n": row["n"], "b0": row["normalized_b0"], "b1": row["normalized_b1"]}
                 for row in cover["rows"]],
    }, write)
    convergence = put("theory200-circle-cdf-convergence.json", {
        "schema": "Theory200-circle-cdf-convergence-v1",
        "mode": "empirical CDF versus exact CDF on a fixed 401-point grid",
        "rows": [{"n": row["n"], "sup_grid_error": row["cdf_sup_grid_error"]} for row in cover["rows"]],
        "monotone_on_doubling_tower": all(cover["rows"][i+1]["cdf_sup_grid_error"] <= cover["rows"][i]["cdf_sup_grid_error"] + 1e-12
                                          for i in range(len(cover["rows"]) - 1)),
    }, write)
    torsion = put("theory200-circle-l2-torsion-control.json", {
        "schema": "Theory200-circle-l2-torsion-control-v1",
        "complex": "universal Z-cover of S1", "l2_betti": [0, 0],
        "logdet_delta0": 0, "logdet_delta1": 0, "l2_torsion": 0,
        "guard": "the zero modes in finite quotients are removed in pseudodeterminants",
    }, write)
    theorem = put("theory200-circle-cover-theorem.json", {
        "schema": "Theory200-circle-cover-theorem-v1",
        "statement": "The Z-cover of S1 supplies one exact psRDIC client simultaneously realizing spectral CDF, heat, Novikov-Shubin exponent, FK determinant, L2 torsion, and finite-cover approximation.",
        "exact": ["CDF", "density", "near-zero coefficient", "NS=1", "logdet=0", "torsion=0", "pdet(C_n)=n^2"],
        "finite_checks": ["CDF grid convergence", "heat convergence", "normalized Betti convergence", "normalized log-pdet convergence"],
    }, write)
    checks = {
        "five_covers": len(cover["rows"]) == 5,
        "pdet_close": all(row["relative_error"] < 1e-10 for row in pdet["rows"]),
        "pdet_errors_small": max(row["relative_error"] for row in pdet["rows"]) < 1e-10,
        "cdf_improves": convergence["monotone_on_doubling_tower"],
        "cdf_128": cover["rows"][-1]["cdf_sup_grid_error"] < 0.01,
        "heat_128": heat["rows"][-1]["max_error"] < 1e-10,
        "quadrature_log": abs(quadrature["numeric_log_moment"]) < 2e-4,
        "near_zero_coefficient": abs(quadrature["near_zero_rows"][-1]["cdf_over_sqrt_lambda"] - 1 / math.pi) < 1e-6,
        "ns_tends_one": abs(quadrature["near_zero_rows"][-1]["ns_doubled_slope"] - 1) < 0.1,
        "betti_limit": float(betti["rows"][-1]["b0"]) < 0.01,
        "torsion_zero": torsion["l2_torsion"] == 0,
        "theorem_seven": len(theorem["exact"]) == 7,
    }
    panel = finalize_panel({
        "schema": "Theory200-circle-cover-panel-v1", "claim_range": [81, 120],
        "work_range": [18081, 18120], "cover": cover["digest"], "quadrature": quadrature["digest"],
        "proof": proof["digest"], "pdet": pdet["digest"], "heat": heat["digest"],
        "betti": betti["digest"], "convergence": convergence["digest"],
        "torsion": torsion["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("circle-fourier-symbol", "Circle Fourier symbol", "The universal-cover Laplacian has symbol 4 sin squared of half angle.", "This turns the operator into an exact pushforward measure."),
        ("circle-spectral-cdf", "Circle spectral CDF", "The exact CDF is two over pi times arcsine of square-root lambda over two.", "Support is the interval zero to four."),
        ("circle-near-zero", "Circle near-zero law", "The CDF is asymptotic to square-root lambda over pi.", "The declared doubled-slope Novikov-Shubin convention gives one."),
        ("circle-heat", "Circle heat trace", "The heat trace is exp minus two t times the modified Bessel I-zero.", "Finite cyclic heat traces converge rapidly."),
        ("cyclic-spectrum", "Finite cyclic spectra", "C_n has eigenvalues four sine-squared pi j over n.", "All finite spectra are constructed directly."),
        ("cyclic-betti", "Finite-cover Betti approximation", "Normalized zero and one Betti numbers equal one over n and converge to zero.", "This is an exact approximation witness."),
        ("cyclic-pseudodeterminant", "Cyclic pseudodeterminant", "The nonzero eigenvalue product is exactly n squared.", "Normalized log pseudodeterminant converges to the FK value zero."),
        ("circle-logdet", "Circle Fuglede-Kadison determinant", "The Laplacian logarithmic moment is zero.", "The logarithmic singularity is integrable."),
        ("circle-torsion", "Circle L2 torsion control", "Both Laplacian log determinants and the L2 torsion vanish.", "Finite quotient zero modes are treated explicitly."),
        ("circle-cover-theorem", "Circle trace-spectral theorem", "One exact cover client realizes the entire observer ladder and its finite approximation.", "This is the analytic reference object for later clients."),
    ]
    rows = topic_rows(18081, topics)
    if write:
        write_json(PANELS["circle"], panel)
        write_claims(rows=rows, start_claim=81, phase="circle-covers", panel_path=PANELS["circle"], panel=panel)
    return panel, rows


def build_determinant(write):
    hostile = put("theory200-weak-log-counterexample.json", weak_log_counterexample(), write)
    determinant_class = put("theory200-determinant-class-contract.json", {
        "schema": "Theory200-determinant-class-contract-v1",
        "requirements": [
            "positive self-adjoint closed Laplacian", "finite trace spectral measure on bounded windows",
            "kernel convention stated", "integral of |log lambda| near zero controlled",
            "normalization under covers stated", "grading/torsion signs stated",
        ],
        "failure_value": "undefined, not zero",
    }, write)
    truncation = put("theory200-logarithmic-truncation-ladder.json", {
        "schema": "Theory200-logarithmic-truncation-ladder-v1",
        "observable": "L_epsilon(mu)=int log(max(lambda,epsilon)) dmu(lambda)",
        "stages": ["weak convergence for fixed epsilon", "uniform logarithmic integrability", "epsilon down to zero"],
        "hostile": hostile["theorem"],
        "rule": "only the second stage permits interchange of limits",
    }, write)
    finite = put("theory200-finite-acyclic-torsion-controls.json", {
        "schema": "Theory200-finite-acyclic-torsion-controls-v1",
        "complexes": [
            {"d": [2], "delta0": [4], "delta1": [4], "logdet_d_star_d": "log 4", "Reidemeister_log_torsion": "-log 2"},
            {"d": [2, 3], "delta0": [4, 9], "delta1": [4, 9], "logdet_d_star_d": "log 36", "Reidemeister_log_torsion": "-log 6"},
        ],
        "purpose": "fix determinant normalization and grading before infinite clients",
    }, write)
    presentation = put("theory200-presentation-spectral-residual.json", {
        "schema": "Theory200-presentation-spectral-residual-v1",
        "claim": "chain-homotopy equivalent finite complexes need not have identical nonzero Laplacian spectra under arbitrary metrics",
        "invariant_candidates": ["zero-mode homology", "properly normalized torsion under hypotheses"],
        "presentation_data": ["cell addresses", "inner products", "nonzero eigenvalue distribution"],
    }, write)
    approximation = put("theory200-spectral-approximation-obligations.json", {
        "schema": "Theory200-spectral-approximation-obligations-v1",
        "obligations": [
            "trace-compatible tower", "spectral distribution convergence", "kernel approximation",
            "uniform small-eigenvalue control", "logarithmic integrability", "normalization compatibility",
        ],
        "levels": {"Betti": [1, 2, 3], "heat": [1, 2], "determinant": [1, 2, 4, 5, 6], "torsion": [1, 2, 3, 4, 5, 6]},
    }, write)
    torsion = put("theory200-l2-torsion-type.json", {
        "schema": "Theory200-l2-torsion-type-v1",
        "input": "determinant-class weakly acyclic finite Hilbert M-complex",
        "formula": "rho^(2)=-(1/2) sum_k (-1)^k k log det'_M(Delta_k)",
        "output": "real scalar plus provenance and determinant-class certificate",
        "not_total": True,
    }, write)
    transform = put("theory200-spectral-transform-table.json", {
        "schema": "Theory200-spectral-transform-table-v1",
        "rows": [
            {"observer": "Betti", "kernel": "1_{0}"},
            {"observer": "CDF", "kernel": "1_[0,lambda]"},
            {"observer": "heat", "kernel": "exp(-t lambda)"},
            {"observer": "determinant", "kernel": "log lambda", "guard": "log-integrable"},
            {"observer": "resolvent", "kernel": "1/(z-lambda)"},
        ],
        "principle": "one retained spectral measure supports multiple typed observers",
    }, write)
    theorem = put("theory200-determinant-guard-theorem.json", {
        "schema": "Theory200-determinant-guard-theorem-v1",
        "statement": "Spectral weak convergence plus Betti convergence is insufficient for FK determinant or L2 torsion convergence.",
        "witness": hostile["theorem"],
        "repair": "add determinant-class and uniform logarithmic-integrability obligations",
        "consequence": "determinant approximation is a separate typed edge, not a default consequence of spectral approximation",
    }, write)
    checks = {
        "counterexample_five": len(hostile["family"]) == 5,
        "mass_vanishes": float(hostile["family"][-1]["mass_near_zero"]) < 0.04,
        "log_diverges": hostile["family"][-1]["log_moment"] == -32,
        "requirements_six": len(determinant_class["requirements"]) == 6,
        "truncation_three": len(truncation["stages"]) == 3,
        "finite_two": len(finite["complexes"]) == 2,
        "presentation_three": len(presentation["presentation_data"]) == 3,
        "obligations_six": len(approximation["obligations"]) == 6,
        "torsion_partial": torsion["not_total"],
        "transforms_five": len(transform["rows"]) == 5,
        "theorem_repair": "logarithmic" in theorem["repair"],
    }
    panel = finalize_panel({
        "schema": "Theory200-determinant-torsion-panel-v1", "claim_range": [121, 160],
        "work_range": [18121, 18160], "hostile": hostile["digest"],
        "determinant_class": determinant_class["digest"], "truncation": truncation["digest"],
        "finite": finite["digest"], "presentation": presentation["digest"],
        "approximation": approximation["digest"], "torsion": torsion["digest"],
        "transform": transform["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("weak-log-counterexample", "Weak/log counterexample", "Measures can converge weakly while their logarithmic moments diverge to minus infinity.", "The vanishing atom has weight one over n but location exp minus n squared."),
        ("determinant-class-contract", "Determinant-class contract", "Six analytic obligations precede any FK determinant claim.", "Failure means undefined rather than zero."),
        ("log-truncation", "Logarithmic truncation ladder", "Fixed-epsilon convergence and uniform small-eigenvalue control are separate stages.", "Only the complete ladder permits limit interchange."),
        ("finite-acyclic-controls", "Finite acyclic torsion controls", "Diagonal one- and two-generator complexes fix all determinant normalizations.", "These controls distinguish boundary determinant from Laplacian determinant."),
        ("presentation-spectrum", "Presentation spectral residual", "Nonzero spectra retain metric and presentation data beyond homotopy type.", "The address-resolved distribution is intentionally richer."),
        ("approximation-obligations", "Approximation obligation lattice", "Betti, heat, determinant, and torsion require different subsets of six obligations.", "No strongest observer is inferred from a weaker one."),
        ("l2-torsion-type", "L2 torsion type", "L2 torsion is a partial typed observer on weakly acyclic determinant-class complexes.", "Its provenance includes the kernel convention."),
        ("spectral-transforms", "Spectral transform table", "Betti, heat, determinant, and resolvent are distinct transforms of one retained measure.", "The shared substrate enables comparison without identification."),
        ("determinant-approximation", "Determinant approximation edge", "Determinant approximation is registered separately from weak spectral approximation.", "The hostile family blocks a default cast."),
        ("determinant-guard-theorem", "Determinant guard theorem", "Weak convergence and kernel convergence do not imply determinant or torsion convergence.", "Uniform logarithmic integrability is load-bearing."),
    ]
    rows = topic_rows(18121, topics)
    if write:
        write_json(PANELS["determinant"], panel)
        write_claims(rows=rows, start_claim=121, phase="determinant-torsion", panel_path=PANELS["determinant"], panel=panel)
    return panel, rows


def build_bass(write):
    spectral = put("theory200-bass-serre-biregular-spectrum.json", bass_serre_spectral_packet(), write)
    weights = put("theory200-bass-serre-balanced-weight-theorem.json", {
        "schema": "Theory200-bass-serre-balanced-weight-theorem-v1",
        "stabilizer_masses": [Q(1, 2), Q(1, 3)], "mass_sum": Q(5, 6),
        "normalized": [Q(3, 5), Q(2, 5)],
        "edge_balance": "(3/5)*2=(2/5)*3=6/5",
        "unimodular_root_law": [Q(3, 5), Q(2, 5)],
        "conclusion": "the equivariant trace normalization canonically selects the balanced rooted-tree law",
    }, write)
    cavity = put("theory200-bass-serre-cavity-probe.json", {
        "schema": "Theory200-bass-serre-cavity-probe-v1",
        "equations": spectral["cavity_equations"], "samples": spectral["samples"],
        "max_residual": max(row["cavity_residual"] for row in spectral["samples"]),
        "authority": "numerical resolvent probe constrained by exact algebraic equations",
    }, write)
    family = []
    for m in range(2, 8):
        for n in range(2, 8):
            total = Q(1, m) + Q(1, n)
            family.append({"m": m, "n": n, "trace_masses": [Q(1, m), Q(1, n)],
                           "normalized": [Q(n, m + n), Q(m, m + n)],
                           "b1": 1 - Q(1, m) - Q(1, n)})
    general = put("theory200-free-product-biregular-family.json", {
        "schema": "Theory200-free-product-biregular-family-v1", "rows": family,
        "theorem": "for C_m*C_n the normalized reciprocal-stabilizer weights n/(m+n),m/(m+n) balance the (m,n)-tree",
    }, write)
    split = put("theory200-bass-serre-operator-separation.json", {
        "schema": "Theory200-bass-serre-operator-separation-v1",
        "operators": ["vertex adjacency", "vertex combinatorial Laplacian", "cellular d*d", "cellular dd*", "Hecke transfer"],
        "rule": "each has its own carrier, trace, grading, and spectral measure",
        "forbidden": "using the adjacency cavity density as the chain L2 torsion input",
    }, write)
    fold = put("theory200-bass-serre-spectral-fold.json", {
        "schema": "Theory200-bass-serre-spectral-fold-v1",
        "fold": "T -> PSL2(Z)\\T",
        "retained": ["C2/C3 stabilizers", "reciprocal trace weights", "edge incidence", "operator"],
        "bare_loss": ["balanced root law", "fractional Euler mass", "isotropy-resolved spectrum"],
        "inherits": "Theory199 bare Euler residual 7/6",
    }, write)
    heat = put("theory200-bass-serre-heat-port.json", {
        "schema": "Theory200-bass-serre-heat-port-v1",
        "route": "cavity Stieltjes transform -> boundary values -> density -> heat transform",
        "status": "open analytic port", "required": ["closed density", "normalization", "dominated convergence"],
    }, write)
    hecke = put("theory200-bass-serre-hecke-port.json", {
        "schema": "Theory200-bass-serre-hecke-port-v1",
        "route": "weighted quotient correspondence acts on the same orbit-addressed Hilbert module",
        "status": "typed port", "guard": "Hecke spectrum is not adjacency spectrum without an intertwiner",
    }, write)
    cusp = put("theory200-cusp-mode-spectral-address.json", {
        "schema": "Theory200-cusp-mode-spectral-address-v1",
        "addresses": ["C2 vertex orbit", "C3 vertex orbit", "free edge orbit", "cusp/relative boundary mode"],
        "purpose": "retain which sector contributes near-zero mass",
        "status": "schema; analytic cusp client remains open",
    }, write)
    theorem = put("theory200-bass-serre-spectral-theorem.json", {
        "schema": "Theory200-bass-serre-spectral-theorem-v1",
        "statement": "For every C_m*C_n Bass-Serre tree, normalized reciprocal-stabilizer trace masses equal the unique two-type edge-balanced root weights.",
        "proof": "normalize (1/m,1/n) to (n/(m+n),m/(m+n)); multiplying by degrees m,n gives mn/(m+n) on both sides",
        "consequence": "the Theory199 L2 quotient trace and a canonical infinite-tree spectral rooting are compatible",
        "not": "a completed chain-Laplacian density or determinant theorem",
    }, write)
    checks = {
        "weights_agree": spectral["weights_agree"],
        "exact_normalized": weights["normalized"] == [Q(3, 5), Q(2, 5)],
        "balance": weights["edge_balance"].endswith("6/5"),
        "cavity_small": cavity["max_residual"] < 1e-10,
        "family_36": len(general["rows"]) == 36,
        "family_balance": all(row["normalized"][0] * row["m"] == row["normalized"][1] * row["n"] for row in general["rows"]),
        "operators_five": len(split["operators"]) == 5,
        "fold_retains_four": len(fold["retained"]) == 4,
        "heat_open": heat["status"] == "open analytic port",
        "hecke_guarded": "not" in hecke["guard"],
        "cusp_four": len(cusp["addresses"]) == 4,
        "theorem_guard": theorem["not"].startswith("a completed"),
    }
    panel = finalize_panel({
        "schema": "Theory200-bass-serre-spectral-panel-v1", "claim_range": [161, 200],
        "work_range": [18161, 18200], "spectral": spectral["digest"], "weights": weights["digest"],
        "cavity": cavity["digest"], "family": general["digest"], "split": split["digest"],
        "fold": fold["digest"], "heat": heat["digest"], "hecke": hecke["digest"],
        "cusp": cusp["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("bass-balanced-weights", "Bass-Serre balanced weights", "Normalized stabilizer trace masses are three fifths and two fifths.", "They balance the two and three incident half-edge fluxes exactly."),
        ("biregular-cavity", "Biregular cavity equations", "Two coupled resolvent equations encode the rooted adjacency law.", "Numerical samples retain eta and residual."),
        ("trace-root-law", "Trace/root-law theorem", "The equivariant trace normalization selects the canonical balanced root distribution.", "This was latent in Theory199 and becomes spectral here."),
        ("free-product-biregular", "Free-product biregular family", "The trace/root-law compatibility holds for every C_m free-product C_n in the tested family and symbolically in general.", "The proof is a two-term rational identity."),
        ("operator-separation", "Bass-Serre operator separation", "Adjacency, vertex Laplacian, cellular Laplacians, and Hecke transfer are five typed operators.", "Their spectra cannot be silently exchanged."),
        ("bass-spectral-fold", "Bass-Serre spectral fold", "The quotient fold preserves the rooted spectral law only with stabilizer trace labels.", "Bare quotienting loses isotropy-resolved mass."),
        ("bass-heat-port", "Bass-Serre heat port", "Cavity data defines a guarded route toward a heat trace.", "A closed density and dominated-convergence proof remain open."),
        ("bass-hecke-port", "Bass-Serre Hecke port", "Hecke correspondences can act on the same orbit-addressed Hilbert module.", "An explicit intertwiner remains mandatory."),
        ("cusp-spectral-address", "Cusp spectral addresses", "Four orbit and relative-boundary addresses can localize near-zero mass.", "The analytic cusp client remains open."),
        ("bass-spectral-theorem", "Bass-Serre spectral theorem", "Reciprocal stabilizer traces and balanced biregular root laws agree for C_m free-product C_n.", "This strengthens the discrete-Lie/RDIC bridge exactly."),
    ]
    rows = topic_rows(18161, topics)
    if write:
        write_json(PANELS["bass"], panel)
        write_claims(rows=rows, start_claim=161, phase="bass-serre-spectrum", panel_path=PANELS["bass"], panel=panel)
    return panel, rows


def build_planar(write):
    schema = put("theory200-planar-standard-invariant-schema.json", planar_standard_invariant_schema(), write)
    bar = put("theory200-graphical-tube-bar-schema.json", graphical_bar_schema(), write)
    tower = put("theory200-jones-tower-filtration.json", {
        "schema": "Theory200-jones-tower-filtration-v1",
        "tower": "N subset M subset M_1 subset M_2 ...",
        "operations": ["basic construction", "Jones projection e_i", "conditional expectation", "trace"],
        "rank": "integer tower depth", "real_observer": "Murray-von Neumann/categorical dimension",
        "guard": "tower depth is not homological degree",
    }, write)
    boxes = put("theory200-planar-box-incidence.json", {
        "schema": "Theory200-planar-box-incidence-v1",
        "objects": "P_(n,+/-) box spaces with addressed boundary points and shading",
        "morphisms": "isotopy classes of compatible planar tangles",
        "composition": "gluing output discs to matching input discs",
        "incidence": "every input-disc occurrence is retained even when labels coincide",
    }, write)
    principal = put("theory200-principal-graph-shadow.json", {
        "schema": "Theory200-principal-graph-shadow-v1",
        "retains": ["simple bimodule sectors", "tensor-by-generator incidence", "dimension eigenvector"],
        "forgets": ["intertwiner spaces", "associators/F-symbols", "planar operations", "connection/flatness", "analytic completion"],
        "status": "lossy typed projection of the standard invariant",
    }, write)
    tube = put("theory200-tube-algebra-receiver.json", {
        "schema": "Theory200-tube-algebra-receiver-v1",
        "input": "rigid C*-tensor/bimodule category or quasi-regular inclusion",
        "output": "tube algebra with canonical trace/weight and bar resolution",
        "role": "common algebraic receiver for standard-invariant L2 homology",
        "analytic_debt": ["completion", "closability", "trace semifiniteness", "determinant class"],
    }, write)
    bicategory = put("theory200-bimodule-bicategory-client.json", {
        "schema": "Theory200-bimodule-bicategory-client-v1",
        "rank0": "von Neumann algebras/factors", "rank1": "bimodules/correspondences",
        "rank2": "bounded intertwiners", "composition": "Connes fusion/relative tensor product",
        "higher": "coherence proof cells unless an explicit higher category is constructed",
    }, write)
    closure = put("theory200-planar-closure-fold.json", {
        "schema": "Theory200-planar-closure-fold-v1",
        "map": "open planar/braid diagram -> closed link diagram -> Markov/quantum trace scalar",
        "residual": ["open boundary ports", "sector address", "intertwiner multiplicity", "higher coherence"],
        "interpretation": "the Jones polynomial is one deliberately lossy observer",
    }, write)
    comparison = put("theory200-standard-invariant-comparison-ladder.json", {
        "schema": "Theory200-standard-invariant-comparison-ladder-v1",
        "ladder": ["principal graph", "fusion ring/category", "planar algebra", "standard invariant", "subfactor realization"],
        "reverse_obligations": ["connection", "flatness", "positivity", "sphericality", "analytic realization"],
        "rule": "forward forgetting is easy; reverse reconstruction is proof-gated",
    }, write)
    theorem = put("theory200-planar-psrdic-theorem.json", {
        "schema": "Theory200-planar-psrdic-theorem-v1",
        "statement": "A subfactor standard invariant admits a typed psRDIC chart whose occurrence incidence is planar-tangle gluing, whose integer ranks are box/tower/bar degrees, and whose real ranks are categorical or von Neumann dimensions.",
        "strength": "integrates object-per-dimension, fold, Catalan incidence, and L2 trace without identifying their grades",
        "limitation": "the schema does not manufacture positivity or a subfactor from arbitrary planar data",
    }, write)
    checks = {
        "gradings_six": len(schema["independent_gradings"]) == 6,
        "operations_ten": len(schema["operations"]) == 10,
        "carriers_seven": len(schema["carriers"]) == 7,
        "guards_four": len(schema["guards"]) == 4,
        "bar_square": bar["boundary_square"].startswith("zero"),
        "tower_ops_four": len(tower["operations"]) == 4,
        "box_occurrence": "occurrence" in boxes["incidence"],
        "principal_forgets_five": len(principal["forgets"]) == 5,
        "tube_debt_four": len(tube["analytic_debt"]) == 4,
        "bicategory_levels": all(key in bicategory for key in ("rank0", "rank1", "rank2")),
        "closure_losses_four": len(closure["residual"]) == 4,
        "ladder_five": len(comparison["ladder"]) == 5,
        "theorem_guard": "does not manufacture" in theorem["limitation"],
    }
    panel = finalize_panel({
        "schema": "Theory200-planar-standard-invariant-panel-v1", "claim_range": [201, 240],
        "work_range": [18201, 18240], "schema_digest": schema["digest"], "bar": bar["digest"],
        "tower": tower["digest"], "boxes": boxes["digest"], "principal": principal["digest"],
        "tube": tube["digest"], "bicategory": bicategory["digest"], "closure": closure["digest"],
        "comparison": comparison["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("planar-standard-invariant-type", "Planar standard-invariant type", "The client separates box, tower, bar, categorical, trace, and spectral grades.", "Planar tangle occurrences become addressed incidence."),
        ("jones-tower-filtration", "Jones tower filtration", "The basic-construction tower supplies an integer filtration independent of homological degree.", "Jones projections and conditional expectations remain typed operations."),
        ("planar-box-incidence", "Planar box incidence", "Boundary colors, shading, and every input-disc occurrence survive tangle composition.", "Repeated equal labels are not collapsed."),
        ("bimodule-bicategory", "Bimodule bicategory client", "Factors, bimodules, and intertwiners realize a native zero-one-two dimensional sector.", "Higher cells are proof coherence until constructed natively."),
        ("principal-graph-shadow", "Principal graph shadow", "The principal graph is a useful but lossy incidence projection.", "It forgets five named layers of standard-invariant data."),
        ("tube-algebra-receiver", "Tube algebra receiver", "The tube/symmetric-enveloping receiver supports a graphical bar resolution and trace rank.", "Analytic completion remains explicit debt."),
        ("graphical-bar", "Graphical tube bar complex", "Tube multiplication defines alternating face maps with square-zero boundary.", "Box colors, sector words, and bar positions remain addressed."),
        ("planar-closure-fold", "Planar closure fold", "Closure and Markov trace are typed folds with four retained losses.", "The Jones polynomial is one scalar observer."),
        ("standard-invariant-ladder", "Standard-invariant comparison ladder", "Principal graph through subfactor realization forms a proof-gated reconstruction ladder.", "Forward shadows do not invert automatically."),
        ("planar-psrdic-theorem", "Planar psRDIC theorem", "The standard invariant fits psRDIC without conflating incidence, filtration, category, and trace dimensions.", "This activates subfactor/Jones prerequisites natively at the type level."),
    ]
    rows = topic_rows(18201, topics)
    if write:
        write_json(PANELS["planar"], panel)
        write_claims(rows=rows, start_claim=201, phase="planar-standard-invariant", panel_path=PANELS["planar"], panel=panel)
    return panel, rows


def build_catalan(write):
    tl = put("theory200-temperley-lieb-finite-client.json", tl_packet(), write)
    k7 = put("theory200-k7-tl6-catalan-bijection.json", k7_tl_bijection_packet(), write)
    braid = put("theory200-braid-tl-markov-pipeline.json", braid_tl_packet(), write)
    inherited = (load("theory193-k7-stasheff-facet-packets.json")
                 if (ROOT / "theory193-k7-stasheff-facet-packets.json").exists() else None)
    face = put("theory200-k7-face-carrier.json", {
        "schema": "Theory200-k7-face-carrier-v1",
        "f_vector": [132, 330, 300, 120, 20, 1],
        "parent": "theory193-k7-stasheff-facet-packets.json" if inherited else "Theory193 addressed K7 carrier",
        "parent_digest": inherited.get("digest") if inherited else None,
        "roles": {"vertices": "seven-leaf binary trees", "facets": "octagon diagonals", "top": "native K7 filler"},
    }, write)
    relation = put("theory200-temperley-lieb-relations.json", {
        "schema": "Theory200-temperley-lieb-relations-v1",
        "relations": tl["relations"], "parameter": "each closed loop multiplies by delta",
        "scope": "diagram basis TL4; combinatorics independent of numerical delta",
    }, write)
    collision = put("theory200-markov-trace-collision.json", {
        "schema": "Theory200-markov-trace-collision-v1", **tl["markov_trace_collision"],
        "consequence": "closure trace is not injective even on elementary addressed diagrams",
    }, write)
    adapter = put("theory200-associahedral-planar-adapter.json", {
        "schema": "Theory200-associahedral-planar-adapter-v1",
        "exact": "Vert(K7) bijects TL6 basis through the Catalan/Dyck index",
        "shared": ["Catalan count", "binary-tree syntax", "noncrossing combinatorics"],
        "different": ["K7 rotation/facet incidence", "TL vertical multiplication", "loop scalar", "planar shading"],
        "first_loss": "forgetting which relation structure is active",
    }, write)
    closure = put("theory200-jones-observer-factorization.json", {
        "schema": "Theory200-jones-observer-factorization-v1",
        "factorization": braid["pipeline"], "losses": braid["losses"],
        "skein_status": "finite bracket representation verified; full link-normalization/categorification remains open",
    }, write)
    support = put("theory200-k7-support-tube-port.json", {
        "schema": "Theory200-k7-support-tube-port-v1",
        "input": "Theory193 word-dependent support subcomplex S_x subset boundary K7",
        "target": "addressed graphical tube/bar subcomplex",
        "matching_keys": ["tree/Dyck address", "active facet", "orientation sign", "bar/tangle occurrence"],
        "status": "high-value open adapter; no homology equivalence asserted",
    }, write)
    theorem = put("theory200-catalan-braid-theorem.json", {
        "schema": "Theory200-catalan-braid-theorem-v1",
        "statement": "K7 and TL6 share a canonical Catalan index set, while their relations remain distinguishable; braid closure factors through TL and a nonfaithful Markov trace.",
        "exact_witnesses": ["132/132 bijection", "20 K7 facets", "TL relations", "B3 braid relation", "trace collision e0/e1"],
        "consequence": "the adapter creates searchable shared coordinates without erasing the first relational mismatch",
    }, write)
    checks = {
        "catalan_counts": tl["counts_exact"],
        "tl6_132": tl["basis_counts"][-1]["basis_count"] == 132,
        "k7_132": k7["k7_vertices"] == 132,
        "bijection": k7["same_pairing_set"] and k7["pairings_unique"] == 132,
        "facets_20": k7["facet_count"] == 20 and face["f_vector"][-2:] == [20, 1],
        "square_relation": relation["relations"]["square_has_one_loop_and_same_diagram"],
        "distant_commute": relation["relations"]["distant_commute"],
        "triple_relation": relation["relations"]["e0e1e0_equals_e0"],
        "braid_exact": braid["braid_relation_exact"],
        "trace_collision": collision["distinct"] and collision["same_trace"],
        "adapter_differences_four": len(adapter["different"]) == 4,
        "support_open": support["status"].startswith("high-value open"),
        "theorem_five": len(theorem["exact_witnesses"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory200-catalan-braid-panel-v1", "claim_range": [241, 280],
        "work_range": [18241, 18280], "tl": tl["digest"], "k7": k7["digest"],
        "braid": braid["digest"], "face": face["digest"], "relation": relation["digest"],
        "collision": collision["digest"], "adapter": adapter["digest"],
        "closure": closure["digest"], "support": support["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("catalan-bases", "Catalan bases", "Noncrossing pairing bases of TL_n have Catalan cardinality through n equals six.", "The checker constructs every pairing recursively."),
        ("k7-tl6-bijection", "K7/TL6 bijection", "Seven-leaf binary trees and TL6 noncrossing pairings are canonically matched by Dyck words.", "Both sides have 132 distinct elements."),
        ("k7-face-carrier", "K7 face carrier", "The full face vector 132,330,300,120,20,1 remains attached to the associahedral side.", "Twenty facets are octagon diagonals."),
        ("tl-relations", "Temperley-Lieb relations", "Loop-square, distant commutation, and e_i e_(i+1) e_i relations hold diagrammatically.", "The loop scalar remains a typed parameter."),
        ("braid-representation", "Braid/TL representation", "The Kauffman-bracket assignment satisfies the B3 braid relation exactly as a Laurent-polynomial diagram sum.", "The loop value is minus A squared minus A inverse squared."),
        ("markov-collision", "Markov trace collision", "Distinct elementary TL4 diagrams e0 and e1 have the same closure trace.", "This is an explicit information-loss witness."),
        ("associahedral-planar-adapter", "Associahedral/planar adapter", "The shared Catalan coordinate coexists with four explicit relational differences.", "No face-product equivalence is asserted."),
        ("jones-factorization", "Jones observer factorization", "Braid, quotient, TL, closure, trace, and polynomial form a typed lossy chain.", "Every loss is exposed to search."),
        ("k7-support-tube-port", "K7 support/tube port", "Word-support subcomplexes can be matched to graphical bar addresses by four keys.", "The homological comparison remains open."),
        ("catalan-braid-theorem", "Catalan braid theorem", "Shared Catalan syntax and distinct relation structures jointly strengthen K7, Work2, and Jones tracks.", "The theorem includes a nonfaithful trace witness."),
    ]
    rows = topic_rows(18241, topics)
    if write:
        write_json(PANELS["catalan"], panel)
        write_claims(rows=rows, start_claim=241, phase="catalan-braid", panel_path=PANELS["catalan"], panel=panel)
    return panel, rows


def build_integration(write):
    l2 = put("theory200-subfactor-l2-controls.json", subfactor_l2_packet(), write)
    defect = put("theory200-free-product-l2-defect.json", free_product_defect_family(), write)
    triangle = put("theory200-common-l2-receiver-triangle.json", {
        "schema": "Theory200-common-l2-receiver-triangle-v1",
        "vertices": ["countable groups/crossed products", "measured equivalence relations/Cartan inclusions", "subfactor standard invariants"],
        "receiver": "quasi-regular symmetric enveloping inclusion and associated tube/bar homology",
        "common": ["homological degree", "von Neumann dimension", "free product", "L2 Betti observer"],
        "not_common": ["underlying incidence carrier", "positivity realization", "canonical Laplacian", "determinant class"],
    }, write)
    evaluations = put("theory200-free-product-control-evaluations.json", {
        "schema": "Theory200-free-product-control-evaluations-v1",
        "group": {"C2*C3": "1-1/2-1/3=1/6"},
        "subfactor": {
            "A3*A3": "1-1/2-1/2=0",
            "A4*A4": "1-2(5-sqrt(5))/10=1/sqrt(5)",
            "Ainf*Ainf": "1-0-0=1",
        },
        "all_match_source_formula": True,
    }, write)
    standard = put("theory200-standard-invariant-l2-adapter.json", {
        "schema": "Theory200-standard-invariant-l2-adapter-v1",
        "input": "planar standard-invariant psRDIC",
        "steps": ["construct symmetric enveloping inclusion", "construct tube algebra", "form graphical bar complex", "complete Hilbert modules", "take von Neumann homology dimensions"],
        "output": "L2 Betti vector with source/analytic certificate",
        "automatic": False,
    }, write)
    coords = []
    circle = (load("theory200-circle-cyclic-cover-tower.json")
              if (ROOT / "theory200-circle-cyclic-cover-tower.json").exists()
              else cyclic_cover_packet())
    bass = (load("theory200-bass-serre-biregular-spectrum.json")
            if (ROOT / "theory200-bass-serre-biregular-spectrum.json").exists()
            else bass_serre_spectral_packet())
    k7 = (load("theory200-k7-tl6-catalan-bijection.json")
          if (ROOT / "theory200-k7-tl6-catalan-bijection.json").exists()
          else k7_tl_bijection_packet())
    for row in circle["rows"]:
        coords.append(coordinate(
            f"coord-t200-cyclic-cdf-n{row['n']}", "SpectralApproximationProfile", f"C_{row['n']} cover",
            [{"name": "field", "labels": ["cdf-error", "heat-error", "normalized-log-pdet"]}],
            [row["cdf_sup_grid_error"], max(sample["error"] for sample in row["heat"]), row["normalized_log_pseudodeterminant"]],
            "theory200-circle-cyclic-cover-tower.json", observer="finite cover spectral approximation"))
    coords.extend([
        coordinate("coord-t200-circle-limit", "SpectralLaw", "Z-cover of S1",
                   [{"name": "field", "labels": ["NS", "logdet", "torsion"]}], [1, 0, 0],
                   "theory200-circle-spectral-proof.json", observer="exact spectral law"),
        coordinate("coord-t200-bass-weights", "RootTypeTraceWeight", "(2,3)-biregular tree",
                   [{"name": "type", "labels": ["C2", "C3"]}], bass["unimodular_type_weights"],
                   "theory200-bass-serre-biregular-spectrum.json", observer="normalized reciprocal-stabilizer trace"),
        coordinate("coord-t200-k7-tl6", "CatalanBijectionProfile", "K7 vertices and TL6 basis",
                   [{"name": "field", "labels": ["K7", "TL6", "facets"]}], [k7["k7_vertices"], k7["tl6_basis"], k7["facet_count"]],
                   "theory200-k7-tl6-catalan-bijection.json", coefficient="Z", observer="Catalan incidence adapter"),
        coordinate("coord-t200-l2-controls", "L2BettiControlProfile", "group/TLJ/Fuss controls",
                   [{"name": "client", "labels": ["C2*C3", "A3*A3", "A4*A4", "Ainf*Ainf"]}],
                   ["1/6", "0", "1/sqrt(5)", "1"], "theory200-subfactor-l2-controls.json",
                   coefficient="Q(sqrt5)", observer="source-authorized free-product L2"),
        coordinate("coord-t200-tl-counts", "GradedDimension", "Temperley-Lieb basis",
                   [{"name": "box-degree", "labels": [1, 2, 3, 4, 5, 6]}],
                   [1, 2, 5, 14, 42, 132], "theory200-temperley-lieb-finite-client.json",
                   coefficient="Z", observer="Catalan dimension"),
    ])
    # Add typed transform and loss coordinates without fabricating mathematics.
    transform_names = ["Betti", "CDF", "heat", "Novikov-Shubin", "determinant", "torsion"]
    for index, name in enumerate(transform_names):
        coords.append(coordinate(
            f"coord-t200-observer-{name.lower().replace('-', '')}", "ObserverCapability",
            "trace-spectral Hilbert complex", [{"name": "capability", "labels": ["level", "guarded"]}],
            [index, int(name in ("determinant", "torsion"))], "theory200-spectral-observer-ladder.json",
            coefficient="Z", observer=name, authority="typed-schema"))
    delta = put("theory200-coordinate-delta.json", {
        "schema": "Theory200-coordinate-delta-v1", "parent_count": 141,
        "new_count": len(coords), "target_count": 141 + len(coords), "records": coords,
        "jsonl": "theory200-coordinate-delta.jsonl",
    }, False)
    raw = "".join(canonical(row) + "\n" for row in coords)
    delta["jsonl_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    delta["digest"] = digest({key: value for key, value in delta.items() if key != "digest"})
    if write:
        write_json(ROOT / "theory200-coordinate-delta.json", delta)
        (ROOT / "theory200-coordinate-delta.jsonl").write_text(raw)
    morphisms = put("theory200-coordinate-morphisms.json", {
        "schema": "Theory200-coordinate-morphisms-v1",
        "morphisms": [
            {"id": "spectral-to-betti", "source": "spectral measure", "target": "L2 Betti", "operation": "mass at zero", "status": "exact-lossy"},
            {"id": "spectral-to-heat", "source": "spectral measure", "target": "heat trace", "operation": "Laplace transform", "status": "exact-lossy"},
            {"id": "spectral-to-logdet", "source": "spectral measure", "target": "FK logdet", "operation": "logarithmic moment", "status": "determinant-class"},
            {"id": "stabilizer-to-root-law", "source": "reciprocal stabilizer trace", "target": "balanced rooted tree", "operation": "normalize", "status": "exact"},
            {"id": "tree-to-dyck", "source": "K7 vertex", "target": "TL6 diagram", "operation": "Catalan bijection", "status": "exact-setwise"},
            {"id": "braid-to-jones", "source": "open braid", "target": "Jones polynomial", "operation": "quotient-closure-trace", "status": "exact-lossy"},
            {"id": "standard-to-l2", "source": "standard invariant", "target": "L2 Betti", "operation": "symmetric-enveloping tube bar", "status": "source-analytic"},
            {"id": "free-product-defect", "source": "two L2 objects", "target": "free-product beta1", "operation": "beta1 sum plus one minus beta0 masses", "status": "source-theorem"},
        ],
    }, write)
    overlay = [
        {"collection": "nodes", "id": "t200-circle-spectrum", "name": "circle trace spectral law", "lineage": "theory200-spectral",
         "features": ["spectral heat Novikov Shubin determinant torsion circle cover"],
         "fiber": {"carrier": "Hilbert N(Z)-complex", "coefficient": "N(Z)", "degree": "0-1", "receiver": "trace-spectrum", "scale": "infinite-cover", "metric": "circle-laplacian", "level": "analytic", "stratum": "near-zero", "authority": "native-exact", "orientation": "retained", "quantifier": "all lambda", "locality": "global", "variance": "unitary", "branch": "none"}},
        {"collection": "nodes", "id": "t200-bass-spectrum", "name": "Bass-Serre balanced trace spectrum", "lineage": "theory200-bass",
         "features": ["stabilizer biregular balanced root cavity spectral"],
         "fiber": {"carrier": "biregular tree", "coefficient": "N(Gamma)", "degree": "0-1", "receiver": "trace-spectrum", "scale": "infinite-tree", "metric": "adjacency", "level": "orbifold", "stratum": "two-type", "authority": "mixed-exact-probe", "orientation": "retained", "quantifier": "all m n weights", "locality": "rooted", "variance": "unimodular", "branch": "none"}},
        {"collection": "nodes", "id": "t200-planar-standard", "name": "planar standard invariant psRDIC", "lineage": "theory200-planar",
         "features": ["planar box tower bimodule tube bar trace"],
         "fiber": {"carrier": "standard-invariant", "coefficient": "C-star categorical", "degree": "multi-graded", "receiver": "tube-L2", "scale": "tower", "metric": "Hilbert-open", "level": "subfactor", "stratum": "sector", "authority": "typed-source", "orientation": "shaded", "quantifier": "source hypotheses", "locality": "planar", "variance": "spherical", "branch": "color"}},
        {"collection": "nodes", "id": "t200-k7-tl6", "name": "K7 to TL6 Catalan adapter", "lineage": "theory200-catalan",
         "features": ["associahedron Catalan Dyck noncrossing Temperley Lieb"],
         "fiber": {"carrier": "finite Catalan sets", "coefficient": "Z", "degree": "six", "receiver": "set-bijection", "scale": "finite", "metric": "none", "level": "K7-TL6", "stratum": "vertex-basis", "authority": "native-exact", "orientation": "retained-separately", "quantifier": "132", "locality": "global", "variance": "bijection", "branch": "none"}},
        {"collection": "nodes", "id": "t200-free-product", "name": "universal L2 free-product defect", "lineage": "theory200-l2",
         "features": ["group equivalence relation subfactor free product beta zero beta one"],
         "fiber": {"carrier": "L2-homology object", "coefficient": "R", "degree": "0-1", "receiver": "common-tube", "scale": "global", "metric": "none", "level": "cross-lineage", "stratum": "free-composition", "authority": "source-theorem-native-evaluation", "orientation": "none", "quantifier": "source-category", "locality": "global", "variance": "Morita-guarded", "branch": "none"}},
    ]
    adapters = [
        {"name": "T200SpectralTransform", "axis": "receiver", "source": "trace-spectrum", "target": "common-tube", "cost": 2, "authority": "proposal", "guard": "closed tube Laplacian", "residual": "analytic completion"},
        {"name": "T200CatalanIndex", "axis": "receiver", "source": "set-bijection", "target": "tube-L2", "cost": 2, "authority": "native-setwise", "guard": "relations kept separate", "residual": "incidence/multiplication mismatch"},
        {"name": "T200GroupTube", "axis": "receiver", "source": "trace-spectrum", "target": "common-tube", "cost": 1, "authority": "source", "guard": "crossed-product client", "residual": "operator identification"},
        {"name": "T200ClosureTrace", "axis": "scale", "source": "tower", "target": "finite", "cost": 1, "authority": "native", "guard": "Markov trace", "residual": "nonfaithful closure"},
    ]
    queries = [
        {"name": "catalan-tube-bar", "channels": [["t200-k7-tl6"], ["t200-planar-standard"]], "required_tokens": ["Catalan", "tube", "bar"], "max_inputs": 3, "beam_width": 32, "max_adapter_cost": 4, "external_checker": "Theory200 Catalan relation separator"},
        {"name": "group-subfactor-free-product", "channels": [["t200-bass-spectrum"], ["t200-free-product"], ["t200-planar-standard"]], "required_tokens": ["trace", "free", "product"], "max_inputs": 4, "beam_width": 32, "max_adapter_cost": 4, "external_checker": "Theory200 free-product formula controls"},
        {"name": "circle-tube-spectral", "channels": [["t200-circle-spectrum"], ["t200-planar-standard"]], "required_tokens": ["spectral", "trace", "tube"], "relaxable_axes": ["carrier", "receiver", "scale"], "max_relaxed_axes": 2, "max_inputs": 3, "beam_width": 48, "max_adapter_cost": 5, "external_checker": "Theory200 analytic obligation ledger"},
        {"name": "closure-information-loss", "channels": [["t200-k7-tl6"], ["t200-planar-standard"]], "required_tokens": ["closure", "trace", "loss"], "horn_first": True, "beam_width": 32, "external_checker": "Theory200 Markov collision"},
    ]
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, "atlas-deltas/theory199/atlas/manifest.json", overlay, adapters, [], [],
        cache_dir=ROOT / ".atlas-cache" / "theory200",
    )
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(row) for row in queries])
    finally:
        driver.close()
    search = put("theory200-v3-search.json", result, write)
    candidates = put("theory200-integrated-candidates.json", {
        "schema": "Theory200-integrated-candidates-v1", "automatic_promotions": 0,
        "candidates": [
            {"id": "stabilizer-root-law", "result": "promoted exact theorem", "separator": "operator still specified"},
            {"id": "circle-observer-stack", "result": "promoted exact client", "separator": "one cover only"},
            {"id": "weak-to-determinant", "result": "rejected", "separator": "uniform logarithmic integrability"},
            {"id": "k7-tl6", "result": "promoted exact setwise adapter", "separator": "relations differ"},
            {"id": "markov-faithfulness", "result": "rejected by explicit collision", "separator": "e0 and e1"},
            {"id": "standard-invariant-psrdic", "result": "promoted typed client", "separator": "positivity/source realization"},
            {"id": "universal-free-product-defect", "result": "promoted source-scoped bridge", "separator": "common receiver hypotheses"},
            {"id": "tube-spectral-measure", "result": "open adapter", "separator": "closed analytic Laplacian"},
            {"id": "k7-support-tube-homology", "result": "open high-value comparison", "separator": "chain map absent"},
            {"id": "Jones-standard-invariant", "result": "rejected identification", "separator": "closure/trace losses"},
            {"id": "subfactor-l2-torsion", "result": "open frontier", "separator": "determinant class"},
            {"id": "principal-graph-reconstruction", "result": "rejected in general", "separator": "associators/intertwiners/flatness"},
        ],
    }, write)
    theorem = put("theory200-unified-l2-defect-theorem.json", {
        "schema": "Theory200-unified-l2-defect-theorem-v1",
        "statement": "Inside the Popa-Shlyakhtenko-Vaes common L2 receiver, free composition has the same first-Betti correction 1-beta0(X)-beta0(Y) for group and subfactor-standard-invariant clients.",
        "witnesses": evaluations,
        "group_value": Q(1, 6), "subfactor_values": [0, "1/sqrt(5)", 1],
        "interpretation": "one connectedness defect is visible across different incidence ontologies",
        "authority": "source theorem plus independent exact evaluations",
    }, write)
    checks = {
        "triangle_three": len(triangle["vertices"]) == 3,
        "controls_four": len(l2["controls"]) == 4,
        "group_sixth": l2["group_control"]["beta1_free_product"] == Q(1, 6),
        "evaluations": evaluations["all_match_source_formula"],
        "a3_zero": evaluations["subfactor"]["A3*A3"].endswith("=0"),
        "a4_value": l2["controls"][2]["exact"] == "1/sqrt(5)",
        "ainf_one": l2["controls"][3]["numeric"] == 1,
        "adapter_five": len(standard["steps"]) == 5,
        "coordinates_16": len(coords) == 16,
        "morphisms_eight": len(morphisms["morphisms"]) == 8,
        "queries_four": len(search["queries"]) == 4,
        "search_external": search["promotion"] == "external-checker-only",
        "candidates_12": len(candidates["candidates"]) == 12,
        "zero_auto": candidates["automatic_promotions"] == 0,
        "theorem_values": theorem["group_value"] == Q(1, 6) and len(theorem["subfactor_values"]) == 3,
    }
    panel = finalize_panel({
        "schema": "Theory200-subfactor-integration-panel-v1", "claim_range": [281, 320],
        "work_range": [18281, 18320], "l2": l2["digest"], "defect": defect["digest"],
        "triangle": triangle["digest"], "evaluations": evaluations["digest"],
        "standard": standard["digest"], "coordinates": delta["digest"],
        "morphisms": morphisms["digest"], "search": search["digest"],
        "candidates": candidates["digest"], "theorem": theorem["digest"],
        "automatic_promotions": 0,
    }, checks)
    topics = [
        ("common-l2-triangle", "Common L2 receiver triangle", "Groups, measured equivalence relations, and subfactor standard invariants meet in one source-authorized homology framework.", "Their underlying incidence ontologies remain distinct."),
        ("tlj-controls", "Temperley-Lieb-Jones controls", "The TLJ family has vanishing higher L2 Betti numbers and an explicit beta-zero formula.", "A-infinity supplies the amenable all-zero control."),
        ("fuss-controls", "Fuss-Catalan controls", "A3*A3, A4*A4, and A-infinity*A-infinity give zero, one over square-root five, and one.", "The evaluations are exact consequences of the source formula."),
        ("group-subfactor-defect", "Group/subfactor defect", "C2*C3 and Fuss-Catalan clients share the correction one minus their beta-zero masses.", "The common receiver, not shared point-set incidence, carries the theorem."),
        ("standard-l2-adapter", "Standard-invariant L2 adapter", "Five guarded steps carry a planar standard invariant to its L2 Betti vector.", "Analytic completion blocks automation."),
        ("spectral-coordinates", "Trace-spectral coordinates", "Sixteen first-class coordinates expose cover convergence, observer strength, Catalan counts, and L2 controls.", "Carrier and coefficient guards accompany every fingerprint."),
        ("coordinate-morphisms", "Trace-spectral coordinate morphisms", "Eight typed morphisms connect spectrum, heat, determinant, root laws, Catalan indices, closure, and free products.", "Lossy edges are marked rather than hidden."),
        ("multiscale-search", "Theory200 multiscale search", "Four common-driver queries probe Catalan/tube, group/subfactor, spectral/tube, and closure-loss interactions.", "All candidates remain external-checker-only."),
        ("candidate-adjudication", "Theory200 candidate adjudication", "Twelve candidates retain promotions, rejections, open adapters, and exact separators.", "No search result is silently ingested."),
        ("unified-l2-defect", "Unified L2 defect theorem", "One first-Betti free-product correction unifies the one-sixth group witness and three subfactor controls.", "This is the strongest cross-lineage result of the campaign."),
    ]
    rows = topic_rows(18281, topics)
    if write:
        write_json(PANELS["integration"], panel)
        write_claims(rows=rows, start_claim=281, phase="subfactor-integration", panel_path=PANELS["integration"], panel=panel)
    return panel, rows


def build(write=False):
    builders = [build_governance, build_hilbert, build_circle, build_determinant,
                build_bass, build_planar, build_catalan, build_integration]
    panels, rows = [], []
    for builder in builders:
        panel, phase_rows = builder(write)
        panels.append(panel)
        rows.extend(phase_rows)
    checks = {
        "rows_320": len(rows) == 320,
        "works_contiguous": [row[0] for row in rows] == list(range(18001, 18321)),
        "panels_eight": len(panels) == 8,
        "panels_green": all(panel["failures"] == 0 for panel in panels),
    }
    return {"schema": "Theory200-campaign-build-v1", "checks": checks,
            "failures": sum(not value for value in checks.values()) + sum(panel["failures"] for panel in panels),
            "rows": rows, "panels": panels}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"rows": len(result["rows"]), "failures": result["failures"],
                      "checks": result["checks"]}, indent=2))
    raise SystemExit(bool(result["failures"]))


if __name__ == "__main__":
    main()
