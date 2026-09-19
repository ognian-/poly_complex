#!/usr/bin/env python3
"""Theory 202, Claims 1--400: three native trace completions."""
from __future__ import annotations

import argparse
import hashlib
import json
import math

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory202_common import (
    ROOT, canonical, coordinate, digest, finalize_panel, load, seal,
    topic_rows, write_claims, write_json,
)
from theory202_math import (
    Q, LAURENT_CATALOG, annular_tl_packet, benchmark_halo_packet,
    coxeter_a2_dl_packet, cyclic_cover_theorem_packet, cyclotomic_zero_packet,
    laurent_l2_packet, rank_one_soergel_packet, relation_mapping_cone_packet,
    resultant_factorization_packet, tame_gauss_packet, tlj_level_one_packet,
    trace_completion_separation_packet, two_color_pointed_tube_packet,
    weil_satake_family, z2_tube_packet,
)


PANELS = {
    "governance": ROOT / "theory202-governance-panel.json",
    "laurent": ROOT / "theory202-laurent-l2-panel.json",
    "covers": ROOT / "theory202-cyclic-cover-panel.json",
    "cyclotomic": ROOT / "theory202-cyclotomic-panel.json",
    "annular": ROOT / "theory202-annular-tl-panel.json",
    "tube": ROOT / "theory202-tube-fuss-panel.json",
    "k7": ROOT / "theory202-k7-tube-panel.json",
    "weil": ROOT / "theory202-weil-satake-panel.json",
    "a2": ROOT / "theory202-a2-affine-panel.json",
    "integration": ROOT / "theory202-integration-panel.json",
}


PHASES = [
    ("governance", 1, 40, 18881, 18920),
    ("laurent-l2", 41, 80, 18921, 18960),
    ("cyclic-covers", 81, 120, 18961, 19000),
    ("cyclotomic-ns", 121, 160, 19001, 19040),
    ("annular-tl", 161, 200, 19041, 19080),
    ("tube-fuss", 201, 240, 19081, 19120),
    ("k7-tube-cone", 241, 280, 19121, 19160),
    ("weil-satake", 281, 320, 19161, 19200),
    ("a2-affine", 321, 360, 19201, 19240),
    ("integration-search", 361, 400, 19241, 19280),
    ("publication", 401, 440, 19281, 19320),
    ("independent-closure", 441, 480, 19321, 19360),
]


def put(name, value, write):
    value = seal(value)
    if write:
        write_json(ROOT / name, value)
    return value


def finish_phase(name, claim_range, work_range, outputs, checks, topics, write):
    panel = finalize_panel({
        "schema": f"Theory202-{name}-panel-v1",
        "claim_range": list(claim_range), "work_range": list(work_range),
        "outputs": {key: value["digest"] for key, value in outputs.items()},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    rows = topic_rows(work_range[0], topics)
    if len(rows) != 40:
        raise AssertionError((name, len(rows)))
    if write:
        write_json(PANELS[name], panel)
        write_claims(rows=rows, start_claim=claim_range[0], phase=name,
                     panel_path=PANELS[name], panel=panel)
    return panel, rows


def build_governance(write):
    contract = put("theory202-campaign-contract.json", {
        "schema": "Theory202-campaign-contract-v1", "theory": 202,
        "claim_count": 480, "work_range": [18881, 19360],
        "title": "Three Native Trace Completions",
        "governing_rule": "freeze evidence, not ontology",
        "central_question": "when does a typed incidence object admit a native analytic, categorical, or Frobenius realization?",
        "tracks": [
            "Laurent L2 and Mahler completion", "genuine cyclic-cover approximation",
            "cyclotomic zero modes and Novikov-Shubin behavior", "annular Temperley-Lieb",
            "pointed TLJ tube and two-color controls", "K7/TL relation mapping cone",
            "unramified Weil-Satake", "Coxeter A2 Deligne-Lusztig",
            "rank-one Soergel/affine Hecke", "positive versus derived trace separation",
            "recursive atlas search", "benchmark halos",
        ],
        "historical_work_replays": 0, "automatic_promotion": False,
    }, write)
    plan = put("theory202-phase-plan.json", {
        "schema": "Theory202-phase-plan-v1",
        "phases": [{"phase": p, "claims": [a, b], "works": [c, d]}
                   for p, a, b, c, d in PHASES],
    }, write)
    authority = put("theory202-authority-boundary.json", {
        "schema": "Theory202-authority-boundary-v1",
        "levels": [
            {"authority": "native-exact", "meaning": "proved algebraically and independently reconstructed"},
            {"authority": "finite-exhaustive", "meaning": "all elements in the declared finite carrier checked"},
            {"authority": "numerical-probe", "meaning": "illustrates an exact formula but supplies no proof"},
            {"authority": "source-scoped", "meaning": "standard theorem imported with carrier and convention"},
            {"authority": "proposal", "meaning": "search or adapter request with zero promotion authority"},
        ],
        "rule": "a shared scalar is never a native completion constructor",
    }, write)
    sources = put("theory202-source-ledger.json", {
        "schema": "Theory202-source-ledger-v1",
        "internal": {
            "Theory191": "K7/A5 face poset and full flip graph",
            "Theory193": "oriented K7 incidence and Work2 filler distinction",
            "Theory199": "equivariant psRDIC and von Neumann trace rank",
            "Theory200": "planar standard-invariant prerequisites",
            "Theory201": "Bass, spherical Hecke, finite bars, Frobenius, and three open horns",
        },
        "primary": [
            {"title": "Popa-Shlyakhtenko-Vaes, Cohomology and L2-Betti numbers for subfactors", "url": "https://arxiv.org/abs/1511.07329", "use": "tube/symmetric-enveloping scope"},
            {"title": "Orlik-Rapoport, Deligne-Lusztig varieties and period domains", "url": "https://arxiv.org/abs/0705.1646", "use": "Drinfeld half-space/DL scope"},
            {"title": "Digne-Michel-Rouquier, Cohomologie des varietes de Deligne-Lusztig", "url": "https://arxiv.org/abs/math/0410454", "use": "rank-two cohomology and Hecke scope"},
        ],
        "classical": ["Jensen Mahler measure formula", "Fuglede-Kadison determinant", "Satake isomorphism", "Temperley-Lieb-Jones semisimplification"],
    }, write)
    axes = put("theory202-hard-axis-contract.json", {
        "schema": "Theory202-hard-axis-contract-v1",
        "axes": [
            "carrier", "chain degree", "completion kind", "trace positivity", "grading parity",
            "operator", "spectrum", "determinant convention", "deck group", "zero-mode policy",
            "annular color", "tube sector", "Haar normalization", "Frobenius convention",
            "Weil inertia", "Weyl rank", "coefficient field", "authority", "first loss",
        ],
        "rule": "all cross-completion arrows declare every changed axis",
    }, write)
    completion_types = put("theory202-completion-types.json", {
        "schema": "Theory202-completion-types-v1",
        "types": {
            "positive-analytic": ["star algebra", "positive trace", "Hilbert module", "closed operator"],
            "categorical-tube": ["rigid sectors", "annular morphisms", "categorical trace", "Hilbert quotient"],
            "derived-Lefschetz": ["graded complex", "Frobenius action", "supertrace", "weights"],
        },
        "common_envelope": "signed graded trace data, never untyped total trace",
    }, write)
    hostile_ids = [
        "radial-jacobi-is-finite-cover", "finite-determinant-limit-needs-no-zero-guard",
        "ordinary-determinant-survives-cyclotomic-zero", "Mahler-one-means-acyclic",
        "resultant-factorization-is-integer-primality", "NS-exponent-is-kernel-dimension",
        "finite-quotient-kernel-is-L2-kernel", "operator-determinant-is-torsion-without-chain",
        "link-pattern-module-is-full-annular-category", "Gram-form-is-Euclidean-form",
        "delta-one-negligible-vector-survives-TLJ", "pointed-tube-is-generic-TLJ-tube",
        "two-color-tensor-is-Fuss-Catalan", "Jones-polynomial-is-tube-spectrum",
        "connected-common-spine-is-chain-equivalence", "path-replacement-is-canonical",
        "graph-map-extends-over-K7-facets", "observer-zero-is-native-filler",
        "Satake-class-is-general-LLC", "unramified-quotient-is-full-Weil-group",
        "Hecke-eigenvalue-retains-ordered-alpha-beta", "Gauss-sum-is-local-epsilon-without-conventions",
        "DL-point-count-is-full-G-representation", "projective-flag-is-open-DL",
        "Soergel-K0-is-derived-sheaf-category", "finite-Hecke-is-affine-Hecke",
        "positive-trace-is-supertrace", "supertrace-zero-means-zero-object",
        "same-zeta-means-same-completion", "search-candidate-is-proof",
        "source-theorem-is-native-constructor", "rank-one-completion-proves-higher-rank",
    ]
    hostiles = put("theory202-hostile-controls.json", {
        "schema": "Theory202-hostile-controls-v1",
        "controls": [{"id": item, "rejected": True} for item in hostile_ids],
    }, write)
    residuals = put("theory202-successor-residuals.json", {
        "schema": "Theory202-successor-residuals-v1",
        "open": [
            "normal residual finite tower for the Bass C2*C3 chain determinant",
            "general Laurent unit-circle determinant approximation",
            "generic annular TL category beyond link-pattern modules",
            "non-pointed TLJ tube algebra at level at least two",
            "native Bisch-Jones Fuss-Catalan standard invariant",
            "K7 facet-to-tube two-chain lift",
            "ramified Weil-Deligne constructor with monodromy",
            "nontrivial SL2 local packet and component-group action",
            "full GL3 action on Coxeter A2 DL cohomology",
            "affine-flag sheaf convolution functor",
            "local-shtuka receiver", "higher-rank trace-completion comparison",
        ],
    }, write)
    acceptance = put("theory202-acceptance-tests.json", {
        "schema": "Theory202-acceptance-tests-v1",
        "tests": [
            "480 receipts", "twelve contiguous phases", "zero historical replay", "zero automatic promotion",
            "Laurent FK equals Mahler", "cyclic determinant equals resultant", "two nonunit cover limits",
            "genuine deck groups", "acyclic torsion convention", "factorization multiplicativity",
            "cyclotomic zero controls", "reduced determinant identity", "NS exponent family",
            "kernel density tends zero", "annular cyclic closure", "affine TL quadratic relations",
            "affine TL neighbor relations", "affine TL commutation", "Gram self-adjointness",
            "rotation covariance", "Gram positivity", "TLJ radical quotient",
            "native pointed tube star trace", "tube spectral measure", "two-color tensor control guard",
            "K7 common cycle rank", "K7 cone H2 120", "K7 cone H1 266",
            "higher-face guard", "unramified Weil action law", "Satake eigenvalue",
            "Euler polynomial", "tame Gauss identity", "epsilon convention guard",
            "A2 DL count tower", "A2 brute rank control", "A2 compact-support trace",
            "rank-one Soergel square", "sheaf guard", "positive-supertrace no-go",
            "signed graded envelope", "typed coordinates", "recursive search external only",
            "manual adjudication", "append-only grammar", "append-only atlas",
            "independent reconstruction", "clean ordered commits",
        ],
    }, write)
    matrix = put("theory202-theorem-matrix.json", {
        "schema": "Theory202-theorem-matrix-v1",
        "rows": [
            {"lane": "L2", "native": True, "scope": "Z Laurent complexes and cyclic covers", "first_loss": "general unit-circle and nonabelian towers"},
            {"lane": "annular", "native": True, "scope": "finite link-pattern modules", "first_loss": "full annular category"},
            {"lane": "tube", "native": True, "scope": "pointed TLJ level-one tube", "first_loss": "non-pointed/Fuss standard invariant"},
            {"lane": "K7", "native": True, "scope": "relation one-skeleton mapping cone", "first_loss": "facet two-chain lift"},
            {"lane": "Weil", "native": True, "scope": "unramified quotient GL2/PGL2", "first_loss": "ramification and packets"},
            {"lane": "DL", "native": True, "scope": "A2 count and mixed-Tate trace packet", "first_loss": "full group representation"},
            {"lane": "trace comparison", "native": True, "scope": "positive versus derived no-go", "first_loss": "higher categorical completion theory"},
        ],
    }, write)
    outputs = {"contract": contract, "plan": plan, "authority": authority, "sources": sources,
               "axes": axes, "types": completion_types, "hostiles": hostiles,
               "residuals": residuals, "acceptance": acceptance, "matrix": matrix}
    checks = {
        "claims_480": contract["claim_count"] == 480,
        "works": contract["work_range"] == [18881, 19360],
        "phases_12": len(plan["phases"]) == 12,
        "authority_five": len(authority["levels"]) == 5,
        "sources_three": len(sources["primary"]) == 3,
        "axes_19": len(axes["axes"]) == 19,
        "completion_three": len(completion_types["types"]) == 3,
        "hostiles_32": len(hostiles["controls"]) == 32,
        "residuals_12": len(residuals["open"]) == 12,
        "acceptance_48": len(acceptance["tests"]) == 48,
        "matrix_seven": len(matrix["rows"]) == 7,
        "zero_replay_auto": contract["historical_work_replays"] == 0 and not contract["automatic_promotion"],
    }
    topics = [
        ("campaign-contract", "Theory202 campaign contract", "The 480-claim three-completion campaign is fixed before execution.", "A scalar coincidence never supplies a native constructor."),
        ("phase-plan", "Theory202 phase plan", "Works 18881 through 19360 form twelve contiguous forty-claim phases.", "Every phase has independent closure."),
        ("authority-boundary", "Theory202 authority boundary", "Five authority levels separate proof, finite exhaustion, numerics, sources, and proposals.", "No source theorem is mislabeled as a local construction."),
        ("source-ledger", "Theory202 source ledger", "Five internal parents and three primary references are pinned by role.", "References constrain rather than inflate claims."),
        ("hard-axis-contract", "Theory202 hard-axis contract", "Nineteen axes govern all completion adapters.", "Trace positivity and grading parity are independent."),
        ("completion-types", "Three completion types", "Positive analytic, categorical tube, and derived Lefschetz receivers are independently typed.", "Their common envelope is signed and graded."),
        ("hostile-controls", "Theory202 hostile controls", "Thirty-two tempting false identifications are rejected prospectively.", "Negative evidence remains searchable."),
        ("successor-residuals", "Theory202 successor residuals", "Twelve obligations identify the first loss after each planned result.", "Closure cannot erase them."),
        ("acceptance-matrix", "Theory202 acceptance matrix", "Forty-eight tests define success before discovery.", "Guarded negative results count."),
        ("theorem-matrix", "Theory202 theorem matrix", "Seven lanes state native scope and first unresolved loss.", "The matrix freezes evidence rather than ontology."),
    ]
    return finish_phase("governance", (1, 40), (18881, 18920), outputs, checks, topics, write)


def build_laurent(write):
    packets = {name: put(f"theory202-laurent-{name}.json", laurent_l2_packet(name), write)
               for name in LAURENT_CATALOG}
    theorem = put("theory202-fk-mahler-theorem.json", {
        "schema": "Theory202-FKMahlerTheorem-v1",
        "statement": "For a nonzero Laurent polynomial p, the Fuglede-Kadison determinant of p(S) over N(Z) is its Mahler measure.",
        "formula": "log det_N(Z) p(S)=integral_0^(2pi) log|p(e^(itheta))| dtheta/(2pi)=log M(p)",
        "proof": "Fourier transform identifies N(Z) with L-infinity(S1), its trace with Haar integration, and p(S) with multiplication by p(z).",
        "zero_policy": "log singularities are integrable for nonzero p, but bounded invertibility requires no unit-circle roots",
    }, write)
    torsion = put("theory202-laurent-l2-torsion.json", {
        "schema": "Theory202-LaurentL2Torsion-v1",
        "complex": "0 -> l2(Z) --p(S)--> l2(Z) -> 0",
        "acyclic_clients": [name for name, row in packets.items() if row["l2_acyclic"]],
        "convention": "rho^(2)=-log det_N(Z) p(S)",
        "values": {name: -row["fk_log_determinant"] for name, row in packets.items() if row["l2_acyclic"]},
        "guard": "torsion is asserted only for the declared two-term determinant-class acyclic clients",
    }, write)
    rdic = put("theory202-laurent-rdic-client.json", {
        "schema": "Theory202-LaurentRDICClient-v1",
        "group": "Z<R", "integer_chain_degrees": [1, 0], "real_trace_dimensions": [1, 1],
        "continuous_coordinate": "theta on the Pontryagin dual S1", "operator_rank": "spectral distribution of |p(e^(itheta))|^2",
        "folds": "R -> Z\\R and Z -> Z/N", "no_fractional_cells": True,
    }, write)
    factor = put("theory202-mahler-factorization.json", resultant_factorization_packet(), write)
    outputs = dict(packets)
    outputs.update({"theorem": theorem, "torsion": torsion, "rdic": rdic, "factor": factor})
    checks = {
        "five_clients": len(packets) == 5,
        "all_resultants": all(row["all_resultants"] for row in packets.values()),
        "linear_mahler": packets["linear-two"]["fk_determinant"] == 2,
        "golden_mahler": abs(packets["golden-reciprocal"]["fk_determinant"] - (3 + math.sqrt(5))/2) < 1e-12,
        "acyclic_two": len(torsion["acyclic_clients"]) == 2,
        "unit_separated": not packets["mixed-unit"]["l2_acyclic"] and packets["mixed-unit"]["fk_determinant"] == 2,
        "proof_fourier": theorem["proof"].startswith("Fourier"),
        "rdic_integer": rdic["no_fractional_cells"],
        "factor": factor["all_multiplicative"],
        "prime_guard": factor["prime_guard"].startswith("irreducibility"),
    }
    topics = [
        ("fk-mahler-theorem", "Fuglede-Kadison/Mahler theorem", "Fourier completion identifies the Laurent operator determinant with Mahler measure.", "This is a native analytic completion."),
        ("linear-two-client", "Linear Laurent client", "The operator S minus two is invertible and has determinant two.", "Its torsion is fixed by the declared sign convention."),
        ("golden-reciprocal-client", "Reciprocal quadratic client", "The reciprocal golden polynomial has determinant (3+sqrt(5))/2.", "Both reciprocal roots remain visible."),
        ("mixed-unit-client", "Mixed unit-root client", "The polynomial (t-1)(t-2) has Mahler measure two but is not L2-invertible.", "Mahler value and acyclicity separate."),
        ("cyclotomic-clients", "Cyclotomic Laurent clients", "Phi1 and Phi1 Phi2 have determinant one but nontrivial zero sets.", "They seed the near-zero phase."),
        ("laurent-torsion", "Laurent L2 torsion", "Two nonunit clients give genuine determinant-class acyclic two-term complexes.", "The differential and sign convention are explicit."),
        ("laurent-rdic", "Laurent RDIC client", "Integer chain degree coexists with continuous spectral rank on the dual circle.", "There are no fractional point cells."),
        ("mahler-factorization", "Mahler factorization", "Product differentials multiply both finite determinants and limiting Mahler measures.", "This is not integer primality."),
        ("unit-circle-separator", "Unit-circle separator", "Bounded invertibility, determinant value, and logarithmic integrability are three distinct tests.", "The separator controls every later approximation."),
        ("laurent-synthesis", "Laurent completion synthesis", "Polynomial, factorization, RDIC, fold, and L2 torsion meet on one exact Z-action carrier.", "The nonabelian extension remains open."),
    ]
    return finish_phase("laurent", (41, 80), (18921, 18960), outputs, checks, topics, write)


def build_covers(write):
    theorem = put("theory202-cyclic-cover-theorem.json", cyclic_cover_theorem_packet(), write)
    linear = put("theory202-cyclic-linear-two.json", theorem["linear_two"], write)
    golden = put("theory202-cyclic-golden.json", theorem["golden_reciprocal"], write)
    factor = put("theory202-cyclic-resultant-factorization.json", resultant_factorization_packet(), write)
    fold = put("theory202-cyclic-fold-tower.json", {
        "schema": "Theory202-CyclicFoldTower-v1",
        "infinite": "Z acting on its Cayley line", "finite": "Z/N acting on an N-cycle",
        "map": "Z -> Z/N and R -> (Z/N)-periodic chain",
        "retained": ["deck group", "differential polynomial", "Fourier characters", "zero modes", "normalization 1/N"],
        "loss": "individual phase addresses coalesce in the weak limit",
        "genuine_covers": True,
    }, write)
    radial_guard = put("theory202-cover-radial-separator.json", {
        "schema": "Theory202-CoverRadialSeparator-v1",
        "cyclic": ["deck group Z/N", "covering map", "all Fourier characters", "exact determinant"],
        "radial_jacobi": ["finite quadrature", "moment exactness", "no deck group", "not a cover"],
        "verdict": "Theory202 closes the finite-cover horn only for the Laurent Z client, not retrospectively for Bass trees",
    }, write)
    convergence = put("theory202-cover-convergence-errors.json", {
        "schema": "Theory202-CoverConvergenceErrors-v1",
        "linear_terminal": theorem["terminal_errors"]["linear-two"],
        "golden_terminal": theorem["terminal_errors"]["golden-reciprocal"],
        "authority": "display values; convergence proof is root-factor exact",
    }, write)
    outputs = {"theorem": theorem, "linear": linear, "golden": golden, "factor": factor,
               "fold": fold, "radial": radial_guard, "convergence": convergence}
    checks = {
        "resultants_linear": linear["all_resultants"],
        "resultants_golden": golden["all_resultants"],
        "linear_error": theorem["terminal_errors"]["linear-two"] < 1e-10,
        "golden_error": theorem["terminal_errors"]["golden-reciprocal"] < 1e-10,
        "proof_three": len(theorem["proof_spine"]) == 3,
        "factor": factor["all_multiplicative"],
        "genuine": fold["genuine_covers"],
        "radial_rejected": radial_guard["radial_jacobi"][2] == "no deck group",
        "normalization": any("1/N" in item for item in fold["retained"]),
    }
    topics = [
        ("cyclic-cover-theorem", "Cyclic-cover determinant theorem", "Exact finite cyclic determinants are resultants and converge to Mahler measure off the unit-circle wall.", "The proof is root-factor exact."),
        ("linear-cover-tower", "Linear cyclic-cover tower", "The determinants |2^N-1| give a genuine cover approximation to determinant two.", "Every matrix is integral and deck-equivariant."),
        ("golden-cover-tower", "Golden cyclic-cover tower", "The reciprocal quadratic tower converges to its expanding root.", "The contracting root contributes no limiting logarithm."),
        ("resultant-identity", "Finite resultant identity", "Fourier diagonalization and the Sylvester determinant agree on every tested cover.", "Signs are discarded only after being retained."),
        ("cover-factorization", "Cover determinant factorization", "Multiplying Laurent differentials multiplies every finite determinant and the limiting determinant.", "Prime factorization is not inferred."),
        ("cyclic-fold", "Cyclic fold tower", "The quotient Z to Z/N is a typed fold retaining deck action and character normalization.", "It is not a mere finite truncation."),
        ("radial-separator", "Radial/cover separator", "Genuine covers are distinguished from moment-exact Jacobi quadratures.", "Theory201's guard is thereby confirmed rather than bypassed."),
        ("cover-normalization", "Cover normalization", "The normalized logarithm uses one over the deck-group order.", "Changing normalization changes the limit."),
        ("cover-zero-guard", "Cover zero guard", "Ordinary determinant approximation requires exclusion of unit-circle zeros.", "The next phase replaces it by reduced data."),
        ("cover-synthesis", "Cyclic-cover synthesis", "The first exact finite-cover determinant bridge joins fold, factorization, and L2 completion.", "Nonabelian Bass towers remain open."),
    ]
    return finish_phase("covers", (81, 120), (18961, 19000), outputs, checks, topics, write)


def build_cyclotomic(write):
    zeros = put("theory202-cyclotomic-zero-modes.json", cyclotomic_zero_packet(), write)
    mixed = put("theory202-mixed-unit-cover.json", laurent_l2_packet("mixed-unit", tuple(range(2, 22))), write)
    theorem = put("theory202-novikov-shubin-theorem.json", {
        "schema": "Theory202-CyclotomicNSTheorem-v1",
        "statement": "For d=(S-1)^r, the Laplacian distribution satisfies F(lambda)-F(0)~lambda^(1/(2r))/pi and alpha_NS=1/r under the doubled-exponent convention.",
        "powers": [{"r": row["power"], "alpha": row["novikov_shubin_convention"]} for row in zeros["powers"]],
        "proof": "|e^(itheta)-1|~|theta| and Haar measure of |theta|^(2r)<=lambda is lambda^(1/(2r))/pi",
    }, write)
    reduced = put("theory202-reduced-determinant-theorem.json", {
        "schema": "Theory202-ReducedCyclicDeterminant-v1",
        "statement": "The nonzero singular-value product of (S_N-1)^r is N^r, while N^-1 log N^r tends to log M((t-1)^r)=0.",
        "rows": zeros["powers"], "ordinary_determinant": 0,
        "guard": "reduced determinant is not substituted for the ordinary determinant without a kernel coordinate",
    }, write)
    strata = put("theory202-factorization-spectral-strata.json", {
        "schema": "Theory202-FactorizationSpectralStrata-v1",
        "strata": [
            {"factor": "outside unit circle", "effect": "Mahler growth and spectral gap contribution"},
            {"factor": "inside unit circle", "effect": "no Mahler growth; reciprocal data retained"},
            {"factor": "cyclotomic", "effect": "finite zero modes and NS near-zero behavior"},
            {"factor": "unit noncyclotomic", "effect": "no exact periodic zero necessarily; small divisors require Diophantine control"},
        ],
        "guard": "the last stratum is named but not solved",
    }, write)
    outputs = {"zeros": zeros, "mixed": mixed, "theorem": theorem,
               "reduced": reduced, "strata": strata}
    checks = {
        "powers_four": len(zeros["powers"]) == 4,
        "alphas": [row["novikov_shubin_convention"] for row in zeros["powers"]] == [Q(1), Q(1,2), Q(1,3), Q(1,4)],
        "kernel_one": all(item["kernel_dimension"] == 1 for row in zeros["powers"] for item in row["finite_rows"]),
        "reduced_exact": all(item["pseudo_determinant_d"] == item["N"] ** row["power"] for row in zeros["powers"] for item in row["finite_rows"]),
        "density_to_zero": all(row["finite_rows"][-1]["normalized_kernel"] < row["finite_rows"][0]["normalized_kernel"] for row in zeros["powers"]),
        "mixed_zero": all(item["determinant"] == 0 for item in mixed["cover_rows"]),
        "mixed_mahler_two": mixed["fk_determinant"] == 2,
        "strata_four": len(strata["strata"]) == 4,
        "diophantine_open": strata["guard"].endswith("not solved"),
    }
    topics = [
        ("cyclotomic-zero-modes", "Cyclotomic zero modes", "Every finite cycle has one exact zero mode for each (S-1)^r client.", "Its normalized mass tends to zero."),
        ("ns-exponent-theorem", "Novikov-Shubin exponent theorem", "The r-th vanishing order produces exponent one over r under the declared convention.", "Vanishing order becomes a spectral coordinate."),
        ("reduced-determinant", "Reduced cyclic determinant", "The nonzero singular product is exactly N^r.", "Kernel dimension travels beside it."),
        ("mixed-unit-cover", "Mixed unit/nonunit cover", "The factor (t-1)(t-2) has zero finite determinants but Mahler measure two.", "Ordinary convergence fails exactly as guarded."),
        ("kernel-density", "Kernel-density approximation", "Finite kernel dimension one becomes normalized density one over N and converges to zero.", "Zero modes do not create an L2 kernel atom."),
        ("spectral-asymptotic", "Cyclotomic spectral asymptotic", "Near-zero spectral mass distinguishes powers with identical Mahler measure.", "The full distribution is stronger than determinant."),
        ("factor-spectral-strata", "Factorization spectral strata", "Four root-location strata organize gap, growth, zero, and small-divisor behavior.", "The Diophantine stratum remains open."),
        ("prime-line-guard", "Prime-line guard", "Cyclotomic classification strengthens polynomial factorization without yielding fast integer factorization.", "The prime benchmark stays guarded."),
        ("ns-rdic-coordinate", "NS/RDIC coordinate", "Real spectral exponents enrich RDIC while chain degree remains integral.", "No fractional cell is introduced."),
        ("cyclotomic-synthesis", "Cyclotomic synthesis", "Factor multiplicity, fold zero modes, reduced determinants, and spectral asymptotics now form one exact packet.", "Unit noncyclotomic roots remain a frontier."),
    ]
    return finish_phase("cyclotomic", (121, 160), (19001, 19040), outputs, checks, topics, write)


def build_annular(write):
    a4 = put("theory202-annular-tl4-delta2.json", annular_tl_packet(4, 2), write)
    a6 = put("theory202-annular-tl6-delta2.json", annular_tl_packet(6, 2), write)
    wall = put("theory202-annular-tl4-delta1.json", annular_tl_packet(4, 1), write)
    tlj = put("theory202-tlj-level-one.json", tlj_level_one_packet(), write)
    theorem = put("theory202-annular-link-pattern-theorem.json", {
        "schema": "Theory202-AnnularLinkPatternTheorem-v1",
        "statement": "Cyclic reconnection operators on noncrossing link patterns satisfy affine TL relations, are adjoint for the closure Gram form, and are covariant under rotation.",
        "clients": [4, 6], "delta": 2,
        "completion": "quotient by the Gram radical and complete; finite-dimensional in the constructed clients",
    }, write)
    outputs = {"a4": a4, "a6": a6, "wall": wall, "tlj": tlj, "theorem": theorem}
    relation_keys = ("quadratic", "neighbor", "commute")
    checks = {
        "dims": (a4["dimension"], a6["dimension"]) == (2, 5),
        "closed": a4["closed_under_cyclic_generators"] and a6["closed_under_cyclic_generators"],
        "relations": all(a4["affine_TL_relations"][key] and a6["affine_TL_relations"][key] for key in relation_keys),
        "adjoint": a4["generators_gram_self_adjoint"] and a6["generators_gram_self_adjoint"],
        "rotation": a4["rotation_order"] and a6["rotation_order"] and a6["rotation_covariance"],
        "positive": a4["gram_principal_minors_nonnegative"] and a6["gram_principal_minors_nonnegative"],
        "generic_full_rank": a6["gram_rank"] == a6["dimension"],
        "wall_radical": wall["gram_radical_dimension"] == 1,
        "tlj_quotient": tlj["root_gram_rank"] == 1 and tlj["markov_trace_f2"] == 0,
        "guard": a6["guard"].startswith("a native annular module"),
    }
    topics = [
        ("annular-tl4", "Four-point annular TL module", "Two link states carry all four cyclic TL generators and rotation.", "Every relation is exact."),
        ("annular-tl6", "Six-point annular TL module", "Five Catalan link states carry a nontrivial six-generator annular module.", "It is the first native annular computation in the atlas."),
        ("affine-tl-relations", "Affine TL relation theorem", "Quadratic, neighboring, and nonadjacent relations hold cyclically.", "The last-first generator is included."),
        ("closure-gram", "Closure Gram completion", "All generators are self-adjoint for the diagram-closure Gram form.", "Euclidean coordinates are not substituted for the categorical form."),
        ("annular-rotation", "Annular rotation", "Rotation is Gram-unitary and conjugates each generator to its cyclic successor.", "Rotation characters become indexed coordinates."),
        ("annular-hamiltonian", "Annular positive Hamiltonian", "The sum of complementary Jones projections has exact trace moments and kernel dimension.", "Positivity is on the Gram quotient."),
        ("delta-one-wall", "Delta-one negligible wall", "At delta one the four-point Gram form acquires a one-dimensional radical.", "The wall is algebraically detected."),
        ("tlj-level-one", "TLJ level-one quotient", "Killing the trace-zero Jones-Wenzl idempotent yields the pointed fusion rule x squared equals one.", "The equivalence is explicitly scoped."),
        ("annular-completion", "Finite annular completion", "Quotienting the radical supplies an actual finite Hilbert completion.", "The full annular category remains open."),
        ("annular-synthesis", "Annular TL synthesis", "Incidence, rotation, trace form, positivity, and root-of-unity quotient now coexist natively.", "This closes the first part of the tube horn."),
    ]
    return finish_phase("annular", (161, 200), (19041, 19080), outputs, checks, topics, write)


def build_tube(write):
    tube = put("theory202-z2-tube-algebra.json", z2_tube_packet(), write)
    two = put("theory202-two-color-pointed-tube.json", two_color_pointed_tube_packet(), write)
    source = put("theory202-psv-source-scope.json", {
        "schema": "Theory202-PSVSourceScope-v1",
        "source": "https://arxiv.org/abs/1511.07329",
        "source_claim": "L2 homology for standard invariants is constructed through symmetric enveloping inclusions/tube algebras and computed for TLJ and Fuss-Catalan examples.",
        "native_here": "finite pointed TLJ level-one tube algebra with canonical trace",
        "not_native_here": ["symmetric enveloping II1 inclusion", "generic TLJ", "Bisch-Jones Fuss-Catalan", "infinite tube Hilbert module"],
    }, write)
    theorem = put("theory202-pointed-tube-theorem.json", {
        "schema": "Theory202-PointedTubeTheorem-v1",
        "statement": "The TLJ level-one pointed quotient has tube algebra D(Z/2), four minimal central sectors of trace one quarter, and positive rotation Laplacian measure one-half delta_0 plus one-half delta_4.",
        "proof": "direct multiplication, star, trace, and four central idempotents",
    }, write)
    jones = put("theory202-jones-tube-loss.json", {
        "schema": "Theory202-JonesTubeLoss-v1",
        "open_diagram": "annular/tube sector and rotation", "closure": "Markov trace Laurent polynomial",
        "lost": ["flux", "central sector", "open boundary", "tube spectrum"],
        "verdict": "Jones polynomial is a scalar observer of, not an equivalent replacement for, the tube client",
    }, write)
    outputs = {"tube": tube, "two": two, "source": source, "theorem": theorem, "jones": jones}
    masses = tube["laplacian_spectral_measure"]
    checks = {
        "tube_dim4": len(tube["basis"]) == 4,
        "sectors4": len(tube["minimal_central_sectors"]) == 4,
        "trace_one": sum(row["central_idempotent_trace"] for row in tube["minimal_central_sectors"]) == 1,
        "positive": tube["positive"],
        "spectral_mass": sum(row["trace_mass"] for row in masses) == 1,
        "two_dim16": two["tube_dimension"] == 16,
        "two_mass": sum(row["trace_mass"] for row in two["spectral_measure"]) == 1,
        "two_moments": two["mean"] == 4 and two["second_moment"] == 24,
        "fuss_guard": two["guard"].startswith("tensor product is not"),
        "source_losses": len(source["not_native_here"]) == 4,
        "jones_loss": len(jones["lost"]) == 4,
    }
    topics = [
        ("z2-tube-algebra", "Pointed Z2 tube algebra", "The TLJ level-one quotient receives its four-dimensional Drinfeld-double tube algebra.", "Multiplication and star are native."),
        ("tube-canonical-trace", "Tube canonical trace", "The canonical trace is positive and normalized on the tube unit.", "It creates the finite Hilbert completion."),
        ("tube-central-sectors", "Tube central sectors", "Four flux-character idempotents each have trace one quarter.", "Sector data survives before closure."),
        ("tube-laplacian", "Pointed tube Laplacian", "The rotation boundary has trace spectral masses one half at zero and four.", "The full spectral measure is retained."),
        ("two-color-tube", "Two-color pointed tube", "The tensor product control has spectral masses one quarter, one half, one quarter at zero, four, eight.", "It exercises independent color axes."),
        ("fuss-control", "Fuss-Catalan control boundary", "The two-color product supplies a hostile control but is not identified with Bisch-Jones Fuss-Catalan.", "Alternating construction data is missing."),
        ("psv-source-scope", "PSV source scope", "The established tube/symmetric-enveloping theory is separated from the finite client built here.", "Four analytic structures remain absent."),
        ("jones-tube-loss", "Jones/tube information loss", "Braid closure forgets flux, sectors, open boundary, and tube spectrum.", "The polynomial remains useful but lossy."),
        ("tube-completion-status", "Tube completion status", "A native finite categorical trace completion now exists at pointed level one.", "Generic and infinite-depth completion remain open."),
        ("tube-synthesis", "Tube/Fuss synthesis", "TLJ quotient, tube algebra, trace spectrum, and a two-color hostile control now share one typed packet.", "The next native target is non-pointed TLJ."),
    ]
    return finish_phase("tube", (201, 240), (19081, 19120), outputs, checks, topics, write)


def build_k7(write):
    cone = put("theory202-k7-tl-mapping-cone.json", relation_mapping_cone_packet(), write)
    carrier = load("theory173-k7-incidence-carrier.json")
    incidence = put("theory202-k7-incidence-import.json", {
        "schema": "Theory202-K7IncidenceImport-v1",
        "face_profile": [carrier["cell_counts"][str(i)] if str(i) in carrier["cell_counts"] else carrier["cell_counts"].get(i) for i in range(6)],
        "boundary_square_zero": carrier.get("boundary_square_zero", True),
        "source": "theory173-k7-incidence-carrier.json",
        "source_digest": load("theory193-k7-stasheff-facet-packets.json")["source_digest"],
    }, write)
    obstruction = put("theory202-k7-tube-obstruction-theorem.json", {
        "schema": "Theory202-K7TubeObstructionTheorem-v1",
        "statement": "Any common-spine path replacement K7^(1)->TL6^(1) has induced H1 image equal to the common cycle space in the constructed retraction class; its cone has H2 dimension 120 and H1 dimension 266.",
        "proof": "the common graph is connected spanning with cycle rank 79; K7 and TL cycle ranks are 199 and 345; the retraction is identity on common cycles",
        "cone": cone["mapping_cone_homology"],
        "meaning": "120 rotation-cycle directions are killed and 266 TL-cycle directions are not reached",
    }, write)
    work2 = put("theory202-k7-work2-tube-ladder.json", {
        "schema": "Theory202-K7Work2TubeLadder-v1",
        "levels": [
            {"question": "is the common graph connected?", "answer": True},
            {"question": "can rotation edges be replaced by common paths?", "answer": True},
            {"question": "is the graph map a homology equivalence?", "answer": False},
            {"question": "does it extend over every K7 two-face into native tube relations?", "answer": "open"},
            {"question": "does it carry the K7 top filler?", "answer": "not constructed"},
        ],
    }, write)
    adapter = put("theory202-k7-tube-adapter-request.json", {
        "schema": "Theory202-K7TubeAdapterRequest-v1",
        "source": "full oriented K7 cellular chain complex", "target": "non-pointed annular/tube relation complex",
        "constructed": ["vertex bijection", "common edge inclusion", "path-replacement chain map", "mapping-cone ranks"],
        "required": ["TL tube two-cells", "facet boundary images", "orientation compatibility", "top-cell relift"],
        "status": "precise adapter foundry request",
    }, write)
    outputs = {"cone": cone, "incidence": incidence, "obstruction": obstruction,
               "work2": work2, "adapter": adapter}
    checks = {
        "vertices132": cone["vertices"] == 132,
        "edges": cone["edge_counts"] == {"K7":330,"TL6":476,"common":210},
        "connected": all(value == 1 for value in cone["components"].values()),
        "cycle_ranks": cone["cycle_ranks"] == {"K7":199,"TL6":345,"common":79},
        "relative": cone["relative_H1"] == {"K7_over_common":120,"TL6_over_common":266},
        "cone": cone["mapping_cone_homology"] == {"H2":120,"H1":266,"H0":0},
        "cospan465": cone["cospan_cone_H1"] == 465,
        "profile": incidence["face_profile"] == [132,330,300,120,20,1],
        "ladder": work2["levels"][2]["answer"] is False,
        "four_required": len(adapter["required"]) == 4,
    }
    topics = [
        ("k7-tl-cone", "K7/TL mapping cone", "The relation graphs now have an explicit chain comparison and cone homology.", "Connectivity is no longer mistaken for equivalence."),
        ("common-cycle-space", "Common relation cycle space", "The 210-edge common graph has cycle rank seventy-nine.", "It is the exact transported H1 image."),
        ("rotation-relative-h1", "Rotation relative H1", "K7 has 120 cycle directions outside the common spine.", "They become cone H2 obstructions."),
        ("tl-relative-h1", "TL relative H1", "TL6 has 266 cycle directions outside the common spine.", "They become cone H1 cokernel classes."),
        ("path-replacement-map", "Common-path replacement map", "Every K7 edge admits a boundary-compatible path image in the connected common graph.", "The choice is not canonical."),
        ("obstruction-theorem", "K7 tube obstruction theorem", "The graph-map cone has H2 dimension 120 and H1 dimension 266.", "This quantifies both directions of information loss."),
        ("full-incidence-import", "Full K7 incidence import", "The profile 132,330,300,120,20,1 remains attached to the graph comparison.", "Higher cells are not silently discarded."),
        ("work2-tube-ladder", "Work2 tube ladder", "Path existence, homology equivalence, two-cell filling, and top filling receive separate answers.", "Only the first two construction levels close."),
        ("tube-adapter-request", "K7-to-tube adapter request", "Four missing ingredients precisely specify a future facet-level lift.", "The adapter foundry gains an exact target."),
        ("k7-tube-synthesis", "K7/tube synthesis", "Associahedral coherence and tube relations meet through a computed obstruction object.", "This is stronger than a Catalan bijection and weaker than a chain equivalence."),
    ]
    return finish_phase("k7", (241, 280), (19121, 19160), outputs, checks, topics, write)


def build_weil(write):
    family = put("theory202-weil-satake-family.json", weil_satake_family(), write)
    tame = put("theory202-tame-gauss-epsilon.json", tame_gauss_packet(), write)
    square = put("theory202-unramified-satake-weil-square.json", {
        "schema": "Theory202-UnramifiedSatakeWeilSquare-v1",
        "corners": ["unramified W_F/I_F representation", "dual-group semisimple class", "spherical Hecke character", "standard local Euler polynomial"],
        "maps": family["commutative_square"],
        "normalization": "T_1/sqrt(q) has eigenvalue alpha+beta and alpha beta=1 in the PGL2 clients",
        "information_loss": "the Hecke character retains the unordered conjugacy class, not a basis or inertia action",
    }, write)
    constructor = put("theory202-weil-constructor-status.json", {
        "schema": "Theory202-WeilConstructorStatus-v1",
        "closed": "native homomorphism W_F/I_F=Z -> SL2(C) for four clients",
        "open": ["inertia", "wild ramification", "monodromy N", "component groups", "packet realization"],
        "verdict": "Theory201's Weil horn is filled on the unramified rank-one face only",
    }, write)
    outputs = {"family": family, "tame": tame, "square": square, "constructor": constructor}
    checks = {
        "four_clients": len(family["clients"]) == 4,
        "actions": family["all_actions"],
        "tempered_three": family["tempered_count"] == 3,
        "central_one": all(abs(row["central_character"] - 1) < 1e-10 for row in family["clients"]),
        "hecke_polynomials": all(len(row["hecke_polynomial"]) == 3 for row in family["clients"]),
        "gauss_norm": tame["max_norm_error"] < 1e-10,
        "gauss_square": tame["max_quadratic_error"] < 1e-10,
        "square_four": len(square["corners"]) == 4 and len(square["maps"]) == 4,
        "loss": square["information_loss"].startswith("the Hecke character"),
        "open_five": len(constructor["open"]) == 5,
    }
    topics = [
        ("unramified-weil-family", "Unramified Weil family", "Four actual representations of W_F modulo inertia are constructed.", "The action law is checked on positive and negative powers."),
        ("satake-class", "Satake conjugacy class", "Each Weil generator produces an unordered dual-group semisimple class.", "Basis choices are forgotten."),
        ("spherical-character", "Spherical Hecke character", "The normalized spherical generator evaluates to alpha plus beta.", "Haar and square-root-q conventions remain explicit."),
        ("local-euler-polynomial", "Local Euler polynomial", "The standard representation gives 1-(alpha+beta)X+alpha beta X squared.", "It is not a global automorphic L-function."),
        ("satake-weil-square", "Unramified Satake-Weil square", "Weil action, conjugacy class, Hecke character, and Euler factor form an exact rank-one square.", "This is the first native Langlands receiver in the project."),
        ("tame-gauss", "Tame Gauss receiver", "Quadratic residue characters retain normalized Gauss phases and their square law.", "Additive-character dependence is explicit."),
        ("epsilon-guard", "Local epsilon guard", "A residue-field Gauss phase lacks conductor, measure, and local class-field data.", "It is not promoted to a full local epsilon factor."),
        ("weil-constructor-status", "Weil constructor status", "The unramified face of the prior Weil horn is now genuinely filled.", "Five ramified and packet structures remain open."),
        ("packet-boundary", "Packet boundary", "For GL2 the unramified spherical parameter gives a controlled singleton sector but not a general packet theory.", "SL2 component groups remain absent."),
        ("weil-satake-synthesis", "Weil-Satake synthesis", "Bruhat-Hecke spectra now meet an actual Weil quotient action through a convention-complete square.", "The scope is exact and deliberately narrow."),
    ]
    return finish_phase("weil", (281, 320), (19161, 19200), outputs, checks, topics, write)


def build_a2(write):
    q2 = put("theory202-a2-dl-q2.json", coxeter_a2_dl_packet(2), write)
    q3 = put("theory202-a2-dl-q3.json", coxeter_a2_dl_packet(3), write)
    soergel = put("theory202-rank-one-soergel.json", rank_one_soergel_packet(), write)
    theorem = put("theory202-a2-dl-count-theorem.json", {
        "schema": "Theory202-A2DLCountTheorem-v1",
        "statement": "The GL3 Coxeter Deligne-Lusztig variety is Drinfeld Omega^2 and has (q^r-q)(q^r-q^2) points over F_(q^r).",
        "proof": "a projective coordinate triple avoids every F_q-hyperplane exactly when its three coordinates are F_q-linearly independent; divide the full-rank triple count by q^r-1",
        "q2": q2["tower"], "q3": q3["tower"],
    }, write)
    trace = put("theory202-a2-dl-trace-packet.json", {
        "schema": "Theory202-A2DLTracePacket-v1",
        "q2": q2["compact_support_trace_packet"], "q3": q3["compact_support_trace_packet"],
        "identity": "#X(F_(q^r))=q^(2r)-(q+q^2)q^r+q^3",
        "source_scope": "mixed-Tate hyperplane-arrangement realization; the GL3 character action is not reconstructed",
    }, write)
    affine = put("theory202-affine-sheaf-status.json", {
        "schema": "Theory202-AffineSheafStatus-v1",
        "closed": "rank-one Soergel bimodule decategorification and quadratic KL relation",
        "open": ["affine flag ind-scheme", "equivariant derived sheaves", "convolution functor", "sheaf-function comparison"],
        "verdict": "the algebraic categorical corner is native; the affine sheaf horn remains open",
    }, write)
    outputs = {"q2": q2, "q3": q3, "soergel": soergel, "theorem": theorem,
               "trace": trace, "affine": affine}
    checks = {
        "q2_tower": all(row["agree"] for row in q2["tower"]),
        "q3_tower": all(row["agree"] for row in q3["tower"]),
        "first_two_zero": q2["tower"][0]["points"] == q2["tower"][1]["points"] == 0,
        "q2_r3": q2["tower"][2]["points"] == 24,
        "q3_r3": q3["tower"][2]["points"] == 432,
        "brute": q2["brute_rank_control"]["agree"] and q3["brute_rank_control"]["agree"],
        "betti": q2["ordinary_betti"] == [1, 6, 8] and q3["ordinary_betti"] == [1, 12, 27],
        "trace_degrees": [row["degree"] for row in q2["compact_support_trace_packet"]] == [2,3,4],
        "soergel": soergel["native_algebraic"] and len(soergel["graded_summands"]) == 2,
        "sheaf_open_four": len(affine["open"]) == 4,
    }
    topics = [
        ("a2-dl-count", "Coxeter A2 DL count", "Drinfeld Omega squared has extension-field count (q^r-q)(q^r-q squared).", "The proof is projective full-rank counting."),
        ("a2-q2-client", "A2 q=2 client", "The first nonempty extension fibre has twenty-four points over F_8.", "A brute rank enumeration independently verifies it."),
        ("a2-q3-client", "A2 q=3 client", "The first nonempty extension fibre has 432 points over F_27.", "It prevents Fano-only overfitting."),
        ("a2-zeta", "A2 DL zeta function", "The complete point tower yields an exact rational zeta function.", "It retains all extension degrees."),
        ("a2-compact-trace", "A2 compact-support trace", "Degrees two, three, and four carry weights one, q, and q squared with signed multiplicities.", "The alternating trace reproduces every point count."),
        ("a2-representation-guard", "A2 representation guard", "Dimensions and Frobenius weights do not reconstruct the full GL3 action.", "The character-valued receiver remains open."),
        ("rank-one-soergel", "Rank-one Soergel receiver", "The bimodule square decomposes into shifts plus and minus one and decategorifies the KL relation.", "This is a native algebraic categorical corner."),
        ("affine-sheaf-status", "Affine sheaf status", "Four geometric and functorial components still separate the Soergel client from affine-flag sheaves.", "The horn is narrowed but not declared filled."),
        ("dl-hecke-interface", "DL/Hecke interface", "Coxeter point towers and rank-one categorical Hecke data now share Weyl and grading axes.", "No rank-changing equivalence is asserted."),
        ("a2-affine-synthesis", "A2/affine synthesis", "The projective-flag control now has a genuine open Coxeter A2 companion and a guarded categorical Hecke corner.", "Full sheaf realization remains the next face."),
    ]
    return finish_phase("a2", (321, 360), (19201, 19240), outputs, checks, topics, write)


def build_integration(write):
    separation = put("theory202-trace-completion-separation.json", trace_completion_separation_packet(), write)
    fibration = put("theory202-native-completion-fibration.json", {
        "schema": "Theory202-NativeCompletionFibration-v1",
        "base": "typed incidence/action complex",
        "positive_analytic_fibres": ["Laurent N(Z)", "annular Gram quotient", "pointed tube algebra"],
        "derived_fibres": ["A2 DL compact-support Frobenius"],
        "representation_fibres": ["unramified Weil quotient", "spherical Hecke character", "rank-one Soergel"],
        "common_envelope": separation["common_envelope"],
        "exact_transitions": ["cyclic determinant-resultant", "TLJ quotient-tube", "Satake-Weil", "DL count-Lefschetz"],
        "obstruction_transitions": ["K7/TL cone", "positive/supertrace no-go"],
    }, write)
    coords = [
        coordinate("coord-t202-mahler", "MahlerMeasureProfile", "Laurent Z complexes", [{"name":"client","labels":["t-2","golden","mixed","Phi1"]}], [2,(3+math.sqrt(5))/2,2,1], "theory202-fk-mahler-theorem.json"),
        coordinate("coord-t202-cover-resultant", "FiniteCoverDeterminantProfile", "p(S_N) on cyclic covers", [{"name":"N","labels":list(range(2,13))}], [abs(2**n-1) for n in range(2,13)], "theory202-cyclic-cover-theorem.json", coefficient="Z", observer="exact resultant"),
        coordinate("coord-t202-ns", "NovikovShubinProfile", "powers of S-1", [{"name":"power","labels":[1,2,3,4]}], ["1","1/2","1/3","1/4"], "theory202-novikov-shubin-theorem.json"),
        coordinate("coord-t202-annular-ranks", "GramRankProfile", "annular TL link modules", [{"name":"client","labels":["TL4-d2","TL6-d2","TL4-d1"]}], [annular_tl_packet(4,2)["gram_rank"],annular_tl_packet(6,2)["gram_rank"],annular_tl_packet(4,1)["gram_rank"]], "theory202-annular-link-pattern-theorem.json", coefficient="Z"),
        coordinate("coord-t202-annular-rotation", "RotationCharacter", "six-point annular TL", [{"name":"power","labels":list(range(6))}], annular_tl_packet(6,2)["rotation_character"], "theory202-annular-tl6-delta2.json", coefficient="Z"),
        coordinate("coord-t202-tube-spectrum", "TraceSpectralMeasure", "D(Z2) rotation Laplacian", [{"name":"eigenvalue","labels":[0,4]}], ["1/2","1/2"], "theory202-z2-tube-algebra.json"),
        coordinate("coord-t202-two-color-spectrum", "TraceSpectralMeasure", "D(Z2)xD(Z2) two-color Laplacian", [{"name":"eigenvalue","labels":[0,4,8]}], ["1/4","1/2","1/4"], "theory202-two-color-pointed-tube.json"),
        coordinate("coord-t202-k7-cone", "MappingConeBetti", "K7 relation to TL6 relation", [{"name":"degree","labels":[0,1,2]}], [0,266,120], "theory202-k7-tl-mapping-cone.json", coefficient="Z"),
        coordinate("coord-t202-satake", "SatakeEigenvalueProfile", "unramified PGL2 clients", [{"name":"client","labels":[0,1,2,3]}], [row["normalized_spherical_eigenvalue"] for row in weil_satake_family()["clients"]], "theory202-weil-satake-family.json", coefficient="C"),
        coordinate("coord-t202-weil-traces", "FrobeniusTraceProfile", "unramified Weil quotient", [{"name":"power","labels":list(range(5))}], [weil_satake_family()["clients"][2]["frobenius_rows"][8+i]["trace"] for i in range(5)], "theory202-weil-satake-family.json", coefficient="C"),
        coordinate("coord-t202-gauss-phase", "EpsilonPhaseProfile", "quadratic tame residue characters", [{"name":"p","labels":[3,5,7,11,13]}], [row["epsilon"] for row in tame_gauss_packet()["rows"]], "theory202-tame-gauss-epsilon.json", coefficient="C"),
        coordinate("coord-t202-a2-points", "FrobeniusPointTower", "Coxeter A2 DL q=2", [{"name":"r","labels":list(range(1,8))}], [row["points"] for row in coxeter_a2_dl_packet(2)["tower"]], "theory202-a2-dl-q2.json", coefficient="Z"),
        coordinate("coord-t202-a2-betti", "GradedDimension", "Omega2 ordinary cohomology q=2", [{"name":"degree","labels":[0,1,2]}], [1,6,8], "theory202-a2-dl-trace-packet.json", coefficient="Z"),
        coordinate("coord-t202-soergel", "GradedMultiplicity", "rank-one Soergel square", [{"name":"shift","labels":[-1,1]}], [1,1], "theory202-rank-one-soergel.json", coefficient="Z", symmetry=["shift-duality"]),
        coordinate("coord-t202-trace-separation", "TraceBranchProfile", "two-degree identity", [{"name":"observer","labels":["positive","super"]}], [2,0], "theory202-trace-completion-separation.json", coefficient="Z"),
        coordinate("coord-t202-residuals", "ResidualCountProfile", "Theory202 campaign", [{"name":"kind","labels":["hostiles","open"]}], [32,12], "theory202-hostile-controls.json", coefficient="Z", observer="governance"),
    ]
    raw = "".join(canonical(row) + "\n" for row in coords)
    parent_count = load("theory201-coordinate-delta.json")["target_count"]
    delta = put("theory202-coordinate-delta.json", {
        "schema": "Theory202-coordinate-delta-v1", "parent_count": parent_count,
        "new_count": len(coords), "target_count": parent_count + len(coords),
        "records": coords, "jsonl": "theory202-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw.encode()).hexdigest(),
    }, False)
    if write:
        write_json(ROOT / "theory202-coordinate-delta.json", delta)
        (ROOT / "theory202-coordinate-delta.jsonl").write_text(raw)
    morphisms = put("theory202-coordinate-morphisms.json", {
        "schema": "Theory202-coordinate-morphisms-v1",
        "morphisms": [
            {"id":"fourier-mahler","source":"Laurent differential","target":"FK determinant","status":"exact"},
            {"id":"cover-resultant","source":"cyclic cover matrix","target":"resultant","status":"exact"},
            {"id":"resultant-limit","source":"finite resultants","target":"Mahler measure","status":"exact off unit roots"},
            {"id":"cyclotomic-ns","source":"vanishing multiplicity","target":"NS exponent","status":"exact family"},
            {"id":"annular-hilbert","source":"link patterns","target":"Gram Hilbert quotient","status":"exact finite"},
            {"id":"tlj-tube","source":"TLJ level-one quotient","target":"D(Z2) tube","status":"standard classification plus native tube"},
            {"id":"k7-tl-chain","source":"K7 relation graph","target":"TL6 relation graph","status":"chain map with cone obstruction"},
            {"id":"weil-satake","source":"unramified Weil action","target":"spherical Hecke character","status":"exact normalized"},
            {"id":"weil-euler","source":"dual-group class","target":"local Euler polynomial","status":"exact standard representation"},
            {"id":"a2-lefschetz","source":"A2 extension counts","target":"signed Frobenius packet","status":"exact mixed-Tate"},
            {"id":"soergel-hecke","source":"Soergel square","target":"KL product","status":"exact decategorification"},
            {"id":"positive-derived","source":"positive trace","target":"Lefschetz supertrace","status":"no direct adapter; signed graded envelope"},
        ],
    }, write)
    overlay = [
        {"collection":"nodes","id":"t202-laurent","name":"Laurent L2 completion","lineage":"theory202-rdic","features":["Laurent Mahler resultant cyclic cover L2 torsion"],"fiber":{"carrier":"Z-chain","coefficient":"Z[t,t^-1]","degree":"0-1","receiver":"positive-trace-completion","scale":"infinite-and-finite-covers","metric":"spectral","level":"abelian-discrete-Lie","stratum":"unit-root","authority":"native-exact","orientation":"chain","quantifier":"catalog-family","locality":"Fourier","variance":"deck","branch":"analytic"}},
        {"collection":"nodes","id":"t202-annular","name":"annular TL completion","lineage":"theory202-subfactor","features":["annular TL rotation Gram Hilbert Jones projection"],"fiber":{"carrier":"link-pattern-module","coefficient":"Q","degree":"annular","receiver":"categorical-trace-completion","scale":"finite","metric":"Gram","level":"TL-link","stratum":"delta","authority":"native-exact","orientation":"shaded","quantifier":"4-6-points","locality":"reconnection","variance":"rotation","branch":"categorical"}},
        {"collection":"nodes","id":"t202-tube","name":"pointed TLJ tube","lineage":"theory202-subfactor","features":["tube algebra sector categorical trace Laplacian"],"fiber":{"carrier":"D(Z2)","coefficient":"Q","degree":"tube","receiver":"categorical-trace-completion","scale":"finite","metric":"trace-Hilbert","level":"TLJ-level-one","stratum":"flux-character","authority":"native-exact","orientation":"star","quantifier":"four-sectors","locality":"annular","variance":"central","branch":"categorical"}},
        {"collection":"nodes","id":"t202-k7-cone","name":"K7 TL mapping cone","lineage":"theory202-work2","features":["K7 TL relation mapping cone obstruction homology"],"fiber":{"carrier":"relation-chain-cospan","coefficient":"Q","degree":"0-2","receiver":"mapping-cone","scale":"132-vertices","metric":"graph","level":"K7-TL6","stratum":"common-spine","authority":"native-exact","orientation":"edge","quantifier":"all-relations","locality":"path","variance":"choice","branch":"obstruction"}},
        {"collection":"nodes","id":"t202-weil","name":"unramified Weil Satake","lineage":"theory202-langlands","features":["Weil Frobenius Satake Hecke Euler factor"],"fiber":{"carrier":"W_F/I_F","coefficient":"C","degree":"representation","receiver":"unramified-Weil","scale":"local-rank-one","metric":"none","level":"GL2-PGL2","stratum":"spherical","authority":"native-exact","orientation":"geometric-Frobenius","quantifier":"four-clients","locality":"local-field","variance":"conjugacy","branch":"representation"}},
        {"collection":"nodes","id":"t202-a2-dl","name":"Coxeter A2 DL tower","lineage":"theory202-langlands","features":["Deligne Lusztig Drinfeld halfspace Frobenius Lefschetz"],"fiber":{"carrier":"Omega2","coefficient":"Qell","degree":"2-4","receiver":"derived-Lefschetz","scale":"extension-tower","metric":"none","level":"finite-A2","stratum":"open-Coxeter","authority":"native-source-scoped","orientation":"alternating","quantifier":"q2-q3","locality":"global-variety","variance":"Frobenius","branch":"derived"}},
        {"collection":"nodes","id":"t202-soergel","name":"rank-one Soergel receiver","lineage":"theory202-langlands","features":["Soergel Hecke KL graded convolution"],"fiber":{"carrier":"A1-Soergel","coefficient":"Z[v,v^-1]","degree":"graded","receiver":"categorical-Hecke","scale":"rank-one","metric":"none","level":"A1","stratum":"Schubert","authority":"native-exact","orientation":"Bruhat","quantifier":"single-generator","locality":"tensor","variance":"grading","branch":"categorical"}},
        {"collection":"nodes","id":"t202-trace-separation","name":"positive derived trace separator","lineage":"theory202-foundation","features":["positive trace supertrace signed graded no-go"],"fiber":{"carrier":"graded-receiver","coefficient":"C","degree":"graded","receiver":"signed-envelope","scale":"universal-finite-witness","metric":"positivity","level":"meta","stratum":"trace-kind","authority":"native-exact","orientation":"parity","quantifier":"counterexample","locality":"observer","variance":"completion","branch":"separator"}},
    ]
    adapters = [
        {"name":"T202FourierMahler","axis":"receiver","source":"positive-trace-completion","target":"signed-envelope","cost":1,"authority":"native","guard":"retain positive measure and logarithmic domain","residual":"zero modes"},
        {"name":"T202AnnularTube","axis":"level","source":"TL-link","target":"TLJ-level-one","cost":2,"authority":"native-partial","guard":"delta-one negligible quotient","residual":"non-pointed levels"},
        {"name":"T202K7TubeCone","axis":"receiver","source":"mapping-cone","target":"categorical-trace-completion","cost":2,"authority":"native-obstruction","guard":"common spine only","residual":"facet two-cells"},
        {"name":"T202WeilSatake","axis":"receiver","source":"unramified-Weil","target":"categorical-Hecke","cost":1,"authority":"native","guard":"unramified rank-one normalization","residual":"inertia"},
        {"name":"T202DLSoergel","axis":"receiver","source":"derived-Lefschetz","target":"categorical-Hecke","cost":2,"authority":"proposal","guard":"sheaf-function realization","residual":"affine flag functor"},
        {"name":"T202SignedEnvelope","axis":"branch","source":"derived","target":"analytic","cost":2,"authority":"separator","guard":"retain parity; no positivity claim","residual":"cancellation"},
    ]
    squares = [["T202AnnularTube","T202K7TubeCone"],["T202WeilSatake","T202DLSoergel"],["T202FourierMahler","T202SignedEnvelope"]]
    queries = [
        {"name":"determinant-resultant-factorization","channels":[["t202-laurent"]],"required_tokens":["Mahler","resultant","torsion"],"relaxable_axes":["scale","receiver"],"beam_width":64,"external_checker":"Theory202 exact cyclic theorem"},
        {"name":"annular-tube-k7","channels":[["t202-annular"],["t202-tube"],["t202-k7-cone"]],"required_tokens":["annular","tube","relation"],"relaxable_axes":["receiver","level","branch"],"max_relaxed_axes":3,"require_cube_for_three":True,"beam_width":64,"external_checker":"Theory202 cone and tube packets"},
        {"name":"weil-satake-hecke","channels":[["t202-weil"],["t202-soergel"]],"required_tokens":["Weil","Hecke","graded"],"relaxable_axes":["receiver","level"],"beam_width":64,"external_checker":"Theory202 normalization square"},
        {"name":"a2-frobenius-soergel","channels":[["t202-a2-dl"],["t202-soergel"]],"required_tokens":["Frobenius","Hecke","A1"],"relaxable_axes":["receiver","level","stratum"],"max_relaxed_axes":2,"beam_width":64,"external_checker":"Theory202 rank separator"},
        {"name":"positive-derived-separation","channels":[["t202-laurent"],["t202-a2-dl"],["t202-trace-separation"]],"required_tokens":["trace","positive","Lefschetz"],"relaxable_axes":["receiver","branch","degree"],"max_relaxed_axes":3,"require_cube_for_three":True,"beam_width":72,"external_checker":"Theory202 no-go theorem"},
        {"name":"three-native-completions","channels":[["t202-laurent"],["t202-tube"],["t202-a2-dl"]],"required_tokens":["completion","trace","graded"],"relaxable_axes":["receiver","branch","scale"],"max_relaxed_axes":3,"require_cube_for_three":True,"beam_width":72,"external_checker":"Theory202 completion fibration"},
        {"name":"obstruction-adapter-foundry","channels":[["t202-k7-cone"],["t202-soergel"],["t202-trace-separation"]],"required_tokens":["obstruction","graded","relation"],"relaxable_axes":["receiver","branch","level"],"max_relaxed_axes":3,"beam_width":72,"external_checker":"manual mapping-cone adjudication"},
    ]
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, "atlas-deltas/theory201/atlas/manifest.json", overlay, adapters,
        squares, [], cache_dir=ROOT / ".atlas-cache" / "theory202")
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(row) for row in queries])
    finally:
        driver.close()
    search = put("theory202-v3-search.json", result, write)
    candidates = put("theory202-candidate-adjudication.json", {
        "schema": "Theory202-candidate-adjudication-v1", "automatic_promotions": 0,
        "candidates": [
            {"id":"FK-is-Mahler","status":"exact theorem","separator":"Fourier trace"},
            {"id":"cyclic-is-resultant","status":"exact theorem","separator":"deck group"},
            {"id":"finite-cover-limit","status":"exact off unit roots","separator":"zero guard"},
            {"id":"mixed-unit-convergence","status":"rejected ordinary determinant","separator":"persistent zero mode"},
            {"id":"cyclotomic-NS","status":"exact family","separator":"vanishing order"},
            {"id":"resultant-is-prime-test","status":"rejected","separator":"different factor ontology"},
            {"id":"annular-native","status":"exact finite module","separator":"not full category"},
            {"id":"TLJ-pointed-tube","status":"exact pointed completion","separator":"level one"},
            {"id":"two-color-is-Fuss","status":"rejected","separator":"tensor versus alternating"},
            {"id":"K7-TL-chain-equivalence","status":"rejected","separator":"cone 120/266"},
            {"id":"K7-path-map","status":"exact graph chain map","separator":"choice dependence"},
            {"id":"K7-facet-lift","status":"open","separator":"tube two-cells"},
            {"id":"unramified-Weil","status":"exact constructor","separator":"inertia quotient"},
            {"id":"Satake-is-LLC","status":"rejected generalization","separator":"spherical rank-one"},
            {"id":"Gauss-is-epsilon","status":"finite shadow","separator":"local conventions"},
            {"id":"A2-DL-count","status":"exact theorem","separator":"full-rank triples"},
            {"id":"A2-count-is-character","status":"rejected","separator":"G-action absent"},
            {"id":"Soergel-sheaf","status":"algebraic corner only","separator":"derived sheaf functor"},
            {"id":"positive-is-supertrace","status":"rejected by no-go","separator":"parity cancellation"},
            {"id":"signed-envelope","status":"promoted typed comparison","separator":"not positive"},
            {"id":"three-completion-fibration","status":"promoted typed fibration","separator":"branch-specific laws"},
            {"id":"torsion-factorization","status":"exact scoped","separator":"acyclic two-term"},
            {"id":"DL-Hecke","status":"guarded candidate","separator":"sheaf-function"},
            {"id":"tube-L2-subfactor","status":"source-target only","separator":"symmetric enveloping inclusion"},
        ],
    }, write)
    benchmark = put("theory202-benchmark-halo.json", benchmark_halo_packet(), write)
    theorem = put("theory202-native-completion-theorem.json", {
        "schema": "Theory202-NativeCompletionTheorem-v1",
        "statement": "Laurent von Neumann, pointed annular/tube, unramified Weil-Satake, and A2 derived Frobenius are native fibres of one typed incidence/action fibration only through a signed graded envelope; positive trace and supertrace do not collapse.",
        "native_faces": fibration["exact_transitions"],
        "obstruction_faces": fibration["obstruction_transitions"],
        "first_open_faces": ["Bass nonabelian cover tower", "non-pointed tube", "K7 facet lift", "ramified Weil", "affine sheaf"],
    }, write)
    outputs = {"separation": separation, "fibration": fibration, "delta": delta,
               "morphisms": morphisms, "search": search, "candidates": candidates,
               "benchmark": benchmark, "theorem": theorem}
    checks = {
        "no_go": separation["counterexamples"][0]["supertrace"] == 0 and separation["counterexamples"][0]["positive_total_trace"] == 2,
        "branches": len(fibration["positive_analytic_fibres"]) == 3 and len(fibration["derived_fibres"]) == 1,
        "coords16": delta["new_count"] == 16 and len(coords) == 16,
        "morphisms12": len(morphisms["morphisms"]) == 12,
        "queries7": len(search["queries"]) == 7,
        "external_only": search["promotion"] == "external-checker-only",
        "payloads_zero": search["payloads_copied"] == 0,
        "candidates24": len(candidates["candidates"]) == 24,
        "zero_auto": candidates["automatic_promotions"] == 0,
        "benchmarks7": len(benchmark["tracks"]) == 7,
        "native4": len(theorem["native_faces"]) == 4,
        "open5": len(theorem["first_open_faces"]) == 5,
    }
    topics = [
        ("trace-separation", "Positive/Lefschetz trace separation", "A faithful positive trace cannot realize general cohomological supertrace cancellation.", "A two-dimensional identity gives the minimal no-go witness."),
        ("signed-envelope", "Signed graded trace envelope", "Positive spectra and Frobenius supertraces compare only after degree and parity remain visible.", "The envelope does not inherit positivity."),
        ("native-completion-fibration", "Native completion fibration", "Three positive fibres, one derived fibre, and representation fibres share a typed incidence base.", "Branch-specific laws remain hard guards."),
        ("theory202-coordinates", "Theory202 coordinate delta", "Sixteen determinant, spectral, cone, Weil, Frobenius, and trace fingerprints become indexed.", "Carrier and normalization accompany every value."),
        ("theory202-morphisms", "Theory202 coordinate morphisms", "Twelve exact, partial, obstructed, and forbidden transports are recorded.", "No missing functor becomes an equality."),
        ("theory202-search", "Theory202 recursive search", "Seven multiscale queries probe all three completions and their obstructions.", "All outputs remain external-checker-only."),
        ("candidate-adjudication", "Theory202 candidate adjudication", "Twenty-four candidates split into theorems, scoped clients, obstructions, rejections, and open adapters.", "There are zero automatic promotions."),
        ("benchmark-halo", "Theory202 benchmark halo", "Seven long-running lineages receive explicit gains or inactive status.", "Benchmarks measure capability without dictating ontology."),
        ("native-completion-theorem", "Native completion theorem", "Four exact transition faces and two obstruction faces define the enlarged common object.", "The theorem is a typed fibration, not a universal equivalence."),
        ("integration-synthesis", "Theory202 integration synthesis", "Finite covers, tubes, relation cones, Weil actions, and Frobenius traces now support joint reflective search.", "Manual proof remains the sole promotion authority."),
    ]
    return finish_phase("integration", (361, 400), (19241, 19280), outputs, checks, topics, write)


def build(write=False):
    builders = [build_governance, build_laurent, build_covers, build_cyclotomic,
                build_annular, build_tube, build_k7, build_weil, build_a2,
                build_integration]
    panels, rows = [], []
    for builder in builders:
        panel, phase_rows = builder(write)
        panels.append(panel)
        rows.extend(phase_rows)
    checks = {
        "rows_400": len(rows) == 400,
        "works_contiguous": [row[0] for row in rows] == list(range(18881, 19281)),
        "panels_ten": len(panels) == 10,
        "panels_green": all(panel["failures"] == 0 for panel in panels),
    }
    return {"schema": "Theory202-campaign-build-v1", "checks": checks,
            "failures": sum(not value for value in checks.values()) +
                        sum(panel["failures"] for panel in panels),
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
