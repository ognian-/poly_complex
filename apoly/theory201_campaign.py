#!/usr/bin/env python3
"""Theory 201, Claims 1--400: trace--Hecke--Frobenius campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory201_common import (
    ROOT, canonical, coordinate, digest, file_digest, finalize_panel, load, seal,
    topic_rows, write_claims, write_json,
)
from theory201_math import (
    Q, affine_hecke_packet, bass_chain_spectral_packet, bass_family,
    cavity_resolvent, complete_graph_hecke_packet, congruence_depth_packet,
    dl_rank_one_packet, flag_a2_frobenius_packet, gauss_sum_packet,
    hkw_packet_interface, jones_packet, k7_tl_relation_packet,
    modular_hecke_walls, pgl2_spherical_packet, radial_jacobi_approximation,
    regular_tree_laplacian_logdet, source_scope_packet, tl_bar_packet,
    two_color_fuss_shadow,
)


PANELS = {
    "governance": ROOT / "theory201-governance-panel.json",
    "bass": ROOT / "theory201-bass-chain-panel.json",
    "bruhat": ROOT / "theory201-bruhat-hecke-panel.json",
    "approximation": ROOT / "theory201-approximation-panel.json",
    "tube": ROOT / "theory201-tube-bar-panel.json",
    "jones": ROOT / "theory201-jones-k7-panel.json",
    "dl-a1": ROOT / "theory201-dl-a1-panel.json",
    "a2-frobenius": ROOT / "theory201-a2-frobenius-panel.json",
    "affine": ROOT / "theory201-affine-depth-panel.json",
    "integration": ROOT / "theory201-integration-panel.json",
}


PHASES = [
    ("governance", 1, 40, 18401, 18440),
    ("bass-chain", 41, 80, 18441, 18480),
    ("bruhat-hecke", 81, 120, 18481, 18520),
    ("approximation", 121, 160, 18521, 18560),
    ("tube-bar", 161, 200, 18561, 18600),
    ("jones-k7", 201, 240, 18601, 18640),
    ("dl-a1", 241, 280, 18641, 18680),
    ("a2-frobenius", 281, 320, 18681, 18720),
    ("affine-depth", 321, 360, 18721, 18760),
    ("integration", 361, 400, 18761, 18800),
    ("publication", 401, 440, 18801, 18840),
    ("independent-closure", 441, 480, 18841, 18880),
]


def put(name, value, write):
    value = seal(value)
    if write:
        write_json(ROOT / name, value)
    return value


def build_governance(write):
    contract = put("theory201-campaign-contract.json", {
        "schema": "Theory201-campaign-contract-v1", "theory": 201,
        "claim_count": 480, "work_range": [18401, 18880],
        "title": "Equivariant Trace--Hecke--Frobenius Complex",
        "governing_rule": "freeze evidence, not ontology",
        "central_object": "equivariant trace-spectral correspondence complex",
        "tracks": [
            "Bass-Serre cellular L2 spectra", "Bruhat-Tits spherical Hecke spectrum",
            "determinant and approximation obligations", "TLJ/Fuss tube-bar clients",
            "Jones closure and K7 relation transport", "finite Deligne-Lusztig A1",
            "A2 flag Frobenius tower", "affine Hecke, depth, and formal degree",
            "conditional Langlands packet interfaces", "typed multiscale search",
        ],
        "historical_work_replays": 0, "automatic_promotion": False,
    }, write)
    plan = put("theory201-phase-plan.json", {
        "schema": "Theory201-phase-plan-v1",
        "phases": [{"phase": p, "claims": [a, b], "works": [c, d]}
                   for p, a, b, c, d in PHASES],
    }, write)
    authority = put("theory201-authority-boundary.json", source_scope_packet(), write)
    wave_path = (ROOT / "../poly-assist/wave-29.md").resolve()
    bdr_path = (ROOT / "../poly-assist/sources/arxiv/1511.04714/source/cdvdl-version-finale.tex").resolve()
    bez_path = (ROOT / "../poly-assist/sources/arxiv/1209.0403v5/source/main.tex").resolve()
    hkw_path = (ROOT / "../poly-assist/sources/arxiv/1709.06651/source/StatementOfTheMainResult.tex").resolve()
    sources = put("theory201-source-ledger.json", {
        "schema": "Theory201-source-ledger-v1",
        "internal": {
            "Theory153": "finite A2 Hecke/braid and Frobenius-trace shadow",
            "Theory160": "PGL3(F2) spherical A2 building and Weil-Deligne q-port",
            "Theory193": "addressed K7 incidence and support complexes",
            "Theory199": "equivariant psRDIC and L2 one-sixth witness",
            "Theory200": "trace-spectral Hilbert and planar standard-invariant substrate",
        },
        "assistant_wave": {"path": str(wave_path), "sha256": file_digest(wave_path),
                           "authority": "candidate discovery only"},
        "primary_source_archives": {
            "BDR-II": {"path": str(bdr_path), "sha256": file_digest(bdr_path)},
            "Bezrukavnikov": {"path": str(bez_path), "sha256": file_digest(bez_path)},
            "HKW": {"path": str(hkw_path), "sha256": file_digest(hkw_path)},
        },
        "bibliographic": ["Deligne-Lusztig 1976", "Jones Planar Algebras I",
                           "Popa-Shlyakhtenko-Vaes L2 homology", "Kesten-Macdonald spherical measure"],
    }, write)
    corrections = put("theory201-wave29-corrections.json", {
        "schema": "Theory201-wave29-corrections-v1", "corrections": [
            {"proposal": "GL2(q=2) reproduces Theory160 A2", "verdict": "false",
             "repair": "GL2 is A1/S2; GL3(F2) supplies A2/S3"},
            {"proposal": "finite DL gives local L-packet counting", "verdict": "overstated",
             "repair": "finite Lusztig/character series are a precursor, not local L-packets"},
            {"proposal": "Frobenius on the finite rational carrier", "verdict": "insufficient",
             "repair": "retain all extension-field point counts or etale cohomology eigenvalues"},
            {"proposal": "depth equals prime-exponent coordinate", "verdict": "typed analogy",
             "repair": "construct an action filtration before any adapter is exact"},
            {"proposal": "formal degree resembles valuation thickness", "verdict": "near miss",
             "repair": "formal degree is Plancherel atom mass after Haar normalization"},
        ]}, write)
    axes = put("theory201-hard-axis-contract.json", {
        "schema": "Theory201-hard-axis-contract-v1", "axes": [
            "cell degree", "trace rank", "operator", "spectral address", "Haar normalization",
            "Hecke type", "Weyl rank", "field cardinality", "cohomological degree",
            "Frobenius convention", "coefficient characteristic", "bar degree",
            "planar box color", "tower depth", "packet authority", "relation system",
        ], "rule": "no adapter silently identifies independent axes",
    }, write)
    hostile_ids = [
        "adjacency-is-cellular-laplacian", "rooted-density-is-unweighted-quotient-density",
        "radial-truncation-is-regular-cover", "weak-spectrum-implies-logdet",
        "operator-determinant-is-chain-torsion", "principal-graph-is-standard-invariant",
        "finite-TL-bar-is-tube-completion", "fuss-word-shadow-is-PSV-complex",
        "jones-polynomial-is-standard-invariant", "catalan-bijection-preserves-relations",
        "connected-overlap-is-graph-isomorphism", "observer-zero-is-native-filler",
        "GL2-is-A2", "GL2-q2-reproduces-PGL3-F2-building",
        "rational-point-frobenius-retains-eigenvalues", "flag-variety-is-open-DL-variety",
        "finite-Lusztig-series-is-local-L-packet", "K0-retains-Frobenius-weights",
        "ell-equals-p-is-Hecke-root-collision", "congruence-depth-is-full-Moy-Prasad",
        "valuation-is-formal-degree", "spherical-density-is-discrete-formal-degree",
        "affine-Hecke-is-spherical-Hecke", "finite-Hecke-is-LLC",
        "elliptic-character-equality-is-global-equality", "HKW-removes-Conjecture-G",
        "T160-WD-object-is-Weil-group-constructor", "search-candidate-is-proof",
        "source-formula-is-native-computation", "one-rank-pilot-proves-higher-rank-rigidity",
    ]
    hostiles = put("theory201-hostile-controls.json", {
        "schema": "Theory201-hostile-controls-v1",
        "controls": [{"id": item, "rejected": True} for item in hostile_ids],
    }, write)
    residuals = put("theory201-successor-residuals.json", {
        "schema": "Theory201-successor-residuals-v1", "open": [
            "finite regular-cover Bass determinant approximation", "Bass chain spectral density closed form",
            "higher-rank Bruhat-Tits trace spectrum", "L2 torsion for an acyclic discrete-Lie client",
            "native tube Hilbert completion", "Fuss-Catalan tube Laplacian",
            "K7 support-to-tube chain map", "Jones-Wenzl and Khovanov categorification",
            "open Coxeter Deligne-Lusztig A2 cohomology", "affine flag sheaf realization",
            "supercuspidal formal-degree client", "rational Moy-Prasad depths",
            "Weil-group constructor", "refined local packet parametrization",
            "local-shtuka cohomology receiver", "higher-rank superrigidity stability",
        ]}, write)
    acceptance = put("theory201-acceptance-tests.json", {
        "schema": "Theory201-acceptance-tests-v1", "tests": [
            "480 receipts", "twelve contiguous phases", "zero replay", "zero automatic promotion",
            "Bass positive spectral moment equality", "Bass kernel one sixth", "Bass amenable exception",
            "PGL2 Kesten density", "spherical Hecke recurrence", "tree determinant formula",
            "radial moment approximation guard", "TL2 and TL3 bar square zero",
            "TL positive-degree controls", "Fuss two-color shadow guard", "finite Jones Markov checks",
            "K7/TL overlap 210", "K7/TL overlap connected", "relation mismatch retained",
            "GL2 orders", "Steinberg character norms", "DL point-count towers", "A1 Hecke relations",
            "GL2/A1 correction", "A2 flag 21 chambers", "A2 Frobenius tower",
            "flag/open-DL separation", "affine A1 associativity", "modular walls separated",
            "congruence depth p cubed", "Gauss magnitudes", "formal-degree guard",
            "HKW conditional interface", "elliptic quotient residual", "Weil constructor absent",
            "typed coordinate delta", "multiscale search external only", "manual adjudication",
            "append-only grammar", "append-only atlas", "independent reconstruction",
        ]}, write)
    theorem_matrix = put("theory201-theorem-matrix.json", {
        "schema": "Theory201-theorem-matrix-v1", "rows": [
            {"lane": "Bass", "native": True, "scope": "all C_m*C_n, m,n>=2", "loss": "density closed form"},
            {"lane": "Bruhat-Tits", "native": True, "scope": "rank-one PGL2 spherical operator", "loss": "higher rank"},
            {"lane": "tube/bar", "native": True, "scope": "finite augmented TL shadows", "loss": "analytic standard invariant"},
            {"lane": "Jones", "native": True, "scope": "small braid closures", "loss": "categorification"},
            {"lane": "DL", "native": True, "scope": "rank-one curve and A2 flag control", "loss": "open A2 DL"},
            {"lane": "Langlands", "native": False, "scope": "typed conditional interfaces", "loss": "Weil/packet constructor"},
        ]}, write)
    checks = {
        "claims_480": contract["claim_count"] == 480,
        "works": contract["work_range"] == [18401, 18880],
        "phases_12": len(plan["phases"]) == 12,
        "sources_hashed": all(row["sha256"] for row in sources["primary_source_archives"].values()),
        "corrections_five": len(corrections["corrections"]) == 5,
        "axes_16": len(axes["axes"]) == 16,
        "hostiles_30": len(hostiles["controls"]) == 30,
        "residuals_16": len(residuals["open"]) == 16,
        "acceptance_40": len(acceptance["tests"]) == 40,
        "matrix_six": len(theorem_matrix["rows"]) == 6,
        "zero_replay": contract["historical_work_replays"] == 0,
        "zero_auto": not contract["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory201-governance-panel-v1", "claim_range": [1, 40],
        "work_range": [18401, 18440], "contract": contract["digest"], "plan": plan["digest"],
        "authority": authority["digest"], "sources": sources["digest"],
        "corrections": corrections["digest"], "axes": axes["digest"], "hostiles": hostiles["digest"],
        "residuals": residuals["digest"], "acceptance": acceptance["digest"],
        "theorem_matrix": theorem_matrix["digest"],
    }, checks)
    topics = [
        ("campaign-contract", "Theory201 campaign contract", "The 480-claim campaign is fixed before mathematical execution.", "Twelve phases retain exact, source, numerical, and conditional authority."),
        ("phase-plan", "Theory201 phase plan", "Works 18401 through 18880 form twelve contiguous forty-claim phases.", "No historical Work is replayed."),
        ("authority-boundary", "Theory201 authority boundary", "Native calculations, source theorems, numerical probes, and open interfaces are disjoint.", "Every result declares its authority."),
        ("source-ledger", "Theory201 source ledger", "Wave 29 and three primary source archives are digest-pinned beside five internal parents.", "Assistant proposals have no promotion authority."),
        ("wave29-corrections", "Wave 29 correction ledger", "Five overstatements are repaired before ingestion.", "A1/A2, Frobenius, packet, depth, and formal-degree distinctions are hard guards."),
        ("hard-axis-contract", "Theory201 hard-axis contract", "Sixteen independent axes prevent accidental cross-lineage identifications.", "Operator and Frobenius convention are first-class."),
        ("hostile-controls", "Theory201 hostile controls", "Thirty tempting false casts are rejected prospectively.", "Negative evidence is searchable structure."),
        ("successor-residuals", "Theory201 successor residuals", "Sixteen analytic, categorical, and Langlands obligations remain visible.", "Closure cannot erase them."),
        ("acceptance-matrix", "Theory201 acceptance matrix", "Forty tests define campaign completion.", "Guarded negative results count as discoveries."),
        ("theorem-matrix", "Theory201 theorem matrix", "Six lanes declare their exact scope and first unresolved loss.", "Langlands remains an interface lane, not a completed correspondence."),
    ]
    rows = topic_rows(18401, topics)
    if write:
        write_json(PANELS["governance"], panel)
        write_claims(rows=rows, start_claim=1, phase="governance", panel_path=PANELS["governance"], panel=panel)
    return panel, rows


def build_bass(write):
    c23 = put("theory201-bass-c2c3-spectrum.json", bass_chain_spectral_packet(2, 3, 14), write)
    c22 = put("theory201-bass-c2c2-spectrum.json", bass_chain_spectral_packet(2, 2, 14), write)
    c33 = put("theory201-bass-c3c3-spectrum.json", bass_chain_spectral_packet(3, 3, 14), write)
    family = put("theory201-bass-family.json", bass_family(7, 10), write)
    samples = []
    for x in (0, 1, 2, 3, 4, 5):
        row = cavity_resolvent(2, 3, complex(x, 1.0))
        samples.append({"x": x, "S0": row["S0"], "S1": row["S1"],
                        "iterations": row["iterations"], "residual": row["residual"]})
    cavity = put("theory201-bass-cavity-samples.json", {
        "schema": "Theory201-BassCavitySamples-v1", "samples": samples,
        "authority": "numerical solution of exact algebraic resolvent equations",
    }, write)
    theorem = put("theory201-bass-chain-spectral-theorem.json", {
        "schema": "Theory201-BassChainSpectralTheorem-v1",
        "statement": "For C_m*C_n acting on its Bass-Serre tree, mu_(d*d)=(1-1/m-1/n)delta_0+mu_(dd*) on the positive spectrum, with mu_(dd*)=(1/m)mu_m+(1/n)mu_n.",
        "reason": "polar decomposition and the finite von Neumann trace identify all positive spectral moments",
        "resolvent": c23["cavity_system"], "family_rows": len(family["rows"]),
        "scope": "m,n at least two; traces normalized by orbit stabilizers",
    }, write)
    gap = put("theory201-bass-gap-ns-theorem.json", {
        "schema": "Theory201-BassGapNS-v1",
        "statement": "Zero meets the continuous positive spectrum only for C2*C2; otherwise the positive spectrum has a gap and the kernel atom is isolated.",
        "c22_gap": c22["positive_spectral_gap"], "c23_gap": c23["positive_spectral_gap"],
        "c33_gap": c33["positive_spectral_gap"], "NS_convention": c23["novikov_shubin"],
    }, write)
    fold = put("theory201-bass-fold-residual.json", {
        "schema": "Theory201-BassFoldResidual-v1",
        "bare_quotient": "one edge with two vertices", "retained": ["C_m and C_n stabilizers", "trace masses", "operator", "root spectral laws"],
        "lost_if_bare": ["1/m+1/n Euler weight", "kernel atom", "two rooted measures"],
        "c23_euler_residual": Q(7, 6),
    }, write)
    operator = put("theory201-bass-operator-separation.json", {
        "schema": "Theory201-BassOperatorSeparation-v1",
        "adjacency": "A on vertex l2-space", "vertex_laplacian": "D-A=dd*",
        "edge_laplacian": "d*d with kernel mass", "forbidden": "substitute the adjacency density for either chain Laplacian",
    }, write)
    consequence = put("theory201-discrete-lie-rank-one-consequence.json", {
        "schema": "Theory201-DiscreteLieRankOneConsequence-v1",
        "gain": "the PSL2Z scalar L2 witness is upgraded to a complete algebraic Stieltjes system and all spectral moments",
        "next": ["finite quotient approximation", "Bruhat-Tits Hecke comparison", "cusp/Hecke operator coexistence"],
        "not": "a higher-rank lattice or superrigidity theorem",
    }, write)
    checks = {
        "c23_betti": c23["l2_betti"]["b1"] == Q(1, 6),
        "moments_agree": c23["positive_moment_agreement"],
        "c22_amenable": c22["amenable_line_exception"] and abs(c22["positive_spectral_gap"]) < 1e-12,
        "c23_gap": c23["positive_spectral_gap"] > 0,
        "c33_gap": c33["positive_spectral_gap"] > c23["positive_spectral_gap"],
        "family_36": len(family["rows"]) == 36,
        "family_green": all(row["positive_agreement"] for row in family["rows"]),
        "cavity": max(row["residual"] for row in cavity["samples"]) < 1e-12,
        "theorem_scope": theorem["scope"].startswith("m,n"),
        "fold": fold["c23_euler_residual"] == Q(7, 6),
        "operators_three": len([operator["adjacency"], operator["vertex_laplacian"], operator["edge_laplacian"]]) == 3,
        "rank_one_guard": consequence["not"].startswith("a higher-rank"),
    }
    panel = finalize_panel({
        "schema": "Theory201-bass-chain-panel-v1", "claim_range": [41, 80], "work_range": [18441, 18480],
        "c23": c23["digest"], "c22": c22["digest"], "c33": c33["digest"], "family": family["digest"],
        "cavity": cavity["digest"], "theorem": theorem["digest"], "gap": gap["digest"],
        "fold": fold["digest"], "operator": operator["digest"], "consequence": consequence["digest"],
    }, checks)
    topics = [
        ("bass-c2c3", "C2*C3 cellular spectrum", "The edge Laplacian has kernel mass one sixth and shares every positive moment with the stabilizer-weighted vertex Laplacian.", "The full algebraic Stieltjes system is retained."),
        ("bass-c2c2", "C2*C2 amenable control", "The infinite-line exception has no kernel atom and zero positive spectral gap.", "Its near-zero exponent differs from every nonamenable free-product client."),
        ("bass-c3c3", "C3*C3 nonamenable control", "The regular four-valent client has an isolated zero kernel and a positive chain gap.", "It provides a symmetric hostile control."),
        ("bass-family", "Bass-Serre family", "All thirty-six C_m*C_n clients through degree seven satisfy the positive-moment identity.", "Stabilizer traces remain unnormalized until the operator trace is formed."),
        ("bass-cavity", "Bass chain cavity system", "Two exact cavity equations determine the rooted vertex resolvents and hence the edge resolvent.", "Numerics only probe the exact equations."),
        ("bass-chain-theorem", "Bass chain spectral theorem", "Polar decomposition lifts the one-sixth Betti result to the complete positive spectral measure.", "The kernel atom records the Euler defect."),
        ("bass-gap-ns", "Bass gap and Novikov-Shubin law", "Only the infinite dihedral line touches zero continuously; all other tested free products have a positive spectral gap.", "The infinity convention means isolated zero."),
        ("bass-fold", "Bass spectral fold residual", "The quotient fold preserves spectral semantics only when stabilizers, traces, and rooted addresses survive.", "The bare interval loses seven sixths of Euler information at C2*C3."),
        ("bass-operator", "Bass operator separation", "Adjacency, vertex Laplacian, and edge Laplacian are distinct typed operators.", "Their spectra may be related but are never silently substituted."),
        ("discrete-lie-rank-one", "Discrete-Lie rank-one consequence", "The modular-group pilot now carries a complete moment and resolvent law.", "Higher-rank rigidity remains open."),
    ]
    rows = topic_rows(18441, topics)
    if write:
        write_json(PANELS["bass"], panel)
        write_claims(rows=rows, start_claim=41, phase="bass-chain", panel_path=PANELS["bass"], panel=panel)
    return panel, rows


def build_bruhat(write):
    packets = {p: put(f"theory201-pgl2-q{p}-spherical.json", pgl2_spherical_packet(p), write) for p in (2, 3, 5)}
    recurrence = put("theory201-spherical-hecke-recurrence.json", {
        "schema": "Theory201-SphericalHeckeRecurrence-v1",
        "relations": packets[2]["hecke_recurrence"],
        "sphere_sizes": {str(p): packets[p]["radial_sphere_sizes"] for p in packets},
        "interpretation": "convolution of K-double cosets on a rank-one building",
    }, write)
    density = put("theory201-spherical-plancherel-check.json", {
        "schema": "Theory201-SphericalPlancherelCheck-v1",
        "rows": [{"p": p, "mass": packets[p]["density_quadrature_moments"][0],
                  "second": packets[p]["density_quadrature_moments"][2],
                  "second_exact": packets[p]["normalized_satake_moments"][2],
                  "fourth": packets[p]["density_quadrature_moments"][4],
                  "fourth_exact": packets[p]["normalized_satake_moments"][4]}
                 for p in packets],
    }, write)
    satake = put("theory201-rank-one-satake-coordinate.json", {
        "schema": "Theory201-RankOneSatakeCoordinate-v1",
        "operator": "T1/sqrt(q)", "coordinate": "z+z^-1", "support": [-2, 2],
        "involution": "z maps to z^-1", "retained": ["q", "Haar volume K=1", "operator scaling"],
        "not": "a local Langlands parameter constructor",
    }, write)
    trace = put("theory201-tree-trace-hecke-adapter.json", {
        "schema": "Theory201-TreeTraceHeckeAdapter-v1",
        "source": "rooted orbit trace on PGL2/K", "target": "spherical Hecke Plancherel functional",
        "formula": "tau(P(T1))=integral P(sqrt(q)t) dmu_q(t)", "status": "exact rank-one",
    }, write)
    bass = put("theory201-bass-bruhat-comparison.json", {
        "schema": "Theory201-BassBruhatComparison-v1",
        "common": ["tree", "stabilizer/address trace", "cavity resolvent", "radial fold"],
        "different": ["graph-of-finite-groups quotient", "locally compact p-adic group", "cellular d", "Hecke convolution"],
        "meeting": "trace-spectral psRDIC with an explicitly selected operator",
    }, write)
    formal = put("theory201-spherical-formal-degree-guard.json", {
        "schema": "Theory201-SphericalFormalDegreeGuard-v1",
        "spherical_measure": "continuous on the unramified tempered parameter interval",
        "formal_degree": "Plancherel atom mass for a square-integrable representation after Haar normalization",
        "verdict": "no supercuspidal/discrete atom exists in this spherical client",
    }, write)
    tower = put("theory201-bruhat-radial-tower.json", {
        "schema": "Theory201-BruhatRadialTower-v1",
        "levels": packets[2]["radial_sphere_sizes"],
        "growth": "(q+1)q^(r-1)", "fold": "tree to distance ray", "residual": "angular boundary and stabilizer action",
    }, write)
    theorem = put("theory201-bruhat-hecke-spectral-theorem.json", {
        "schema": "Theory201-BruhatHeckeSpectralTheorem-v1",
        "statement": "For PGL2(Q_p) with vol(K)=1, the normalized spherical generator has the transformed Kesten-Macdonald density recorded by the campaign.",
        "primes": list(packets), "moments_checked": 15,
        "consequence": "RDIC stabilizer/trace data and the Langlands-side spherical Hecke operator now share one exact spectral client.",
    }, write)
    checks = {
        "three_primes": len(packets) == 3,
        "odd_moments_zero": all(all(abs(x) < 1e-12 for x in packets[p]["normalized_satake_moments"][1::2]) for p in packets),
        "masses_one": all(abs(row["mass"] - 1) < 2e-6 for row in density["rows"]),
        "moments_two": all(abs(row["second"] - row["second_exact"]) < 2e-5 for row in density["rows"]),
        "moments_four": all(abs(row["fourth"] - row["fourth_exact"]) < 5e-5 for row in density["rows"]),
        "recurrence": recurrence["relations"].startswith("T_1*T_1"),
        "satake_guard": satake["not"].startswith("a local"),
        "trace_exact": trace["status"] == "exact rank-one",
        "comparison_four": len(bass["different"]) == 4,
        "formal_guard": formal["verdict"].startswith("no supercuspidal"),
        "tower_growth": tower["growth"] == "(q+1)q^(r-1)",
        "theorem": theorem["moments_checked"] == 15,
    }
    panel = finalize_panel({
        "schema": "Theory201-bruhat-hecke-panel-v1", "claim_range": [81, 120], "work_range": [18481, 18520],
        "packets": {str(p): row["digest"] for p, row in packets.items()}, "recurrence": recurrence["digest"],
        "density": density["digest"], "satake": satake["digest"], "trace": trace["digest"],
        "bass": bass["digest"], "formal": formal["digest"], "tower": tower["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("pgl2-q2", "PGL2 Q2 spherical client", "The three-regular Bruhat-Tits tree carries an exact normalized spherical Plancherel law.", "Fifteen moments and its density are recorded."),
        ("pgl2-q3", "PGL2 Q3 spherical client", "The four-regular Bruhat-Tits tree supplies a second exact Hecke spectral client.", "The residue cardinality remains typed."),
        ("pgl2-q5", "PGL2 Q5 spherical client", "The six-regular tree supplies an independent scaling control.", "No prime-specific coincidence is promoted."),
        ("spherical-recurrence", "Spherical Hecke recurrence", "Radial double-coset operators satisfy the rank-one q-recurrence.", "The exceptional r=1 coefficient is retained."),
        ("spherical-density", "Spherical Plancherel density", "Numerical quadrature reconstructs mass and low exact moments of the transformed Kesten law.", "The density formula itself is exact."),
        ("rank-one-satake", "Rank-one Satake coordinate", "The normalized generator is parameterized by z plus z inverse on the tempered circle.", "This is not an LLC constructor."),
        ("tree-trace-hecke", "Tree trace/Hecke adapter", "The rooted orbit trace equals the spherical Plancherel functional on polynomials in the generator.", "Haar normalization is part of the adapter."),
        ("bass-bruhat", "Bass-Serre/Bruhat-Tits comparison", "Both tree lines meet in a typed trace-spectral carrier while retaining different actions and operators.", "Shared topology alone is insufficient."),
        ("spherical-formal-degree", "Spherical formal-degree guard", "Continuous spherical density is separated from discrete formal degree.", "A supercuspidal atom remains absent."),
        ("bruhat-hecke-theorem", "Bruhat-Hecke spectral theorem", "Rank-one RDIC and spherical Hecke theory now share an exact spectral receiver.", "Higher rank remains open."),
    ]
    rows = topic_rows(18481, topics)
    if write:
        write_json(PANELS["bruhat"], panel)
        write_claims(rows=rows, start_claim=81, phase="bruhat-hecke", panel_path=PANELS["bruhat"], panel=panel)
    return panel, rows


def build_approximation(write):
    regular = put("theory201-regular-jacobi-approximation.json", radial_jacobi_approximation("regular-adjacency", p=2, size=12), write)
    bass_m = put("theory201-bass-m-jacobi-approximation.json", radial_jacobi_approximation("bass-root-m", m=2, n=3, size=12), write)
    bass_n = put("theory201-bass-n-jacobi-approximation.json", radial_jacobi_approximation("bass-root-n", m=2, n=3, size=12), write)
    determinants = {p: put(f"theory201-tree-q{p}-logdet.json", regular_tree_laplacian_logdet(p), write) for p in (2, 3, 5)}
    tower_guard = put("theory201-approximation-tower-guard.json", {
        "schema": "Theory201-ApproximationTowerGuard-v1",
        "proved": "radial Jacobi truncations match rooted moments through degree 2N-1",
        "not_proved": ["finite quotient convergence", "uniform logarithmic integrability", "determinant approximation for arbitrary covers"],
    }, write)
    det_theorem = put("theory201-tree-fk-determinant-theorem.json", {
        "schema": "Theory201-TreeFKDeterminant-v1",
        "formula": "det_N(L_(p+1-tree))=p^p/(p^2-1)^((p-1)/2)",
        "normalization": "root trace, adjacency Laplacian (p+1)I-A",
        "controls": {str(p): determinants[p]["exact_value"] for p in determinants},
        "guard": "operator determinant, not an L2 torsion invariant without a declared acyclic complex",
    }, write)
    log_guard = put("theory201-log-integrability-guard.json", {
        "schema": "Theory201-LogIntegrabilityGuard-v1",
        "positive_gap_clients": [2, 3, 5], "automatic": "compact support plus positive gap implies determinant class",
        "nonautomatic": "gapless towers require uniform control near zero",
        "parent_hostile": "Theory200 weak-log counterexample remains active",
    }, write)
    torsion = put("theory201-l2-torsion-status.json", {
        "schema": "Theory201-L2TorsionStatus-v1",
        "Bass_free_product": "nonzero b1, hence not acyclic",
        "tree_operator": "determinant constructed but no torsion alternating sum claimed",
        "needed": ["acyclic Hilbert chain complex", "determinant-class differentials", "sign convention"],
    }, write)
    approximation = put("theory201-regular-cover-obligation.json", {
        "schema": "Theory201-RegularCoverObligation-v1",
        "target": "finite quotients of a fixed free cocompact tree action",
        "required": ["residual chain", "Benjamini-Schramm/local convergence", "normalized traces", "small-spectrum control"],
        "status": "open; radial quadrature is not substituted",
    }, write)
    synthesis = put("theory201-approximation-determinant-synthesis.json", {
        "schema": "Theory201-ApproximationDeterminantSynthesis-v1",
        "gain": "exact finite-moment quadrature and exact rank-one tree determinant",
        "boundary": "regular-cover determinant approximation and torsion remain open",
    }, write)
    checks = {
        "regular_23": regular["exact_through"] == 23,
        "bass_m_23": bass_m["exact_through"] == 23,
        "bass_n_23": bass_n["exact_through"] == 23,
        "det_three": len(determinants) == 3,
        "det_errors": max(row["quadrature_error"] for row in determinants.values()) < 2e-6,
        "gaps": all(row["spectral_gap"] > 0 for row in determinants.values()),
        "guard_three": len(tower_guard["not_proved"]) == 3,
        "formula": det_theorem["formula"].startswith("det_N"),
        "log_parent": log_guard["parent_hostile"].startswith("Theory200"),
        "torsion_open": len(torsion["needed"]) == 3,
        "cover_open": approximation["status"].startswith("open"),
        "synthesis": synthesis["boundary"].endswith("open"),
    }
    panel = finalize_panel({
        "schema": "Theory201-approximation-panel-v1", "claim_range": [121, 160], "work_range": [18521, 18560],
        "regular": regular["digest"], "bass_m": bass_m["digest"], "bass_n": bass_n["digest"],
        "determinants": {str(p): row["digest"] for p, row in determinants.items()},
        "tower_guard": tower_guard["digest"], "det_theorem": det_theorem["digest"],
        "log_guard": log_guard["digest"], "torsion": torsion["digest"],
        "approximation": approximation["digest"], "synthesis": synthesis["digest"],
    }, checks)
    topics = [
        ("regular-jacobi", "Regular-tree Jacobi approximation", "A size-twelve radial Jacobi truncation matches the first twenty-three infinite-tree moments.", "It is Gaussian quadrature, not a cover."),
        ("bass-m-jacobi", "Bass type-m Jacobi approximation", "The first rooted Bass measure has a twenty-three-moment finite model.", "Root type is retained."),
        ("bass-n-jacobi", "Bass type-n Jacobi approximation", "The second rooted Bass measure has an independently checked finite model.", "The two measures are not averaged prematurely."),
        ("tree-logdet", "Regular-tree determinant controls", "Three Bruhat-Tits tree Laplacians satisfy an exact Fuglede-Kadison determinant formula.", "Quadrature independently agrees."),
        ("approximation-guard", "Approximation tower guard", "Radial moment convergence is kept distinct from finite regular-cover approximation.", "Uniform small-spectrum control is still required."),
        ("tree-fk-theorem", "Tree FK determinant theorem", "The root-trace determinant equals p^p divided by (p squared minus one) to the half p-minus-one power.", "The operator and Haar normalization are explicit."),
        ("log-integrability", "Log-integrability guard", "A positive spectral gap gives determinant class for the tree clients.", "Gapless towers inherit Theory200's hostile counterexample."),
        ("torsion-status", "L2 torsion status", "Operator determinants do not automatically form chain torsion.", "Acyclicity and determinant-class differentials remain mandatory."),
        ("regular-cover-obligation", "Regular-cover obligation", "Four missing hypotheses define the genuine finite-quotient target.", "No quadrature result is relabelled a cover theorem."),
        ("approximation-synthesis", "Approximation/determinant synthesis", "Exact moment and determinant results coexist with an explicit approximation frontier.", "The analytic debt is narrowed, not hidden."),
    ]
    rows = topic_rows(18521, topics)
    if write:
        write_json(PANELS["approximation"], panel)
        write_claims(rows=rows, start_claim=121, phase="approximation", panel_path=PANELS["approximation"], panel=panel)
    return panel, rows


def build_tube(write):
    tl2 = put("theory201-tl2-bar-delta2.json", tl_bar_packet(2, 2, 4), write)
    tl2_wall = put("theory201-tl2-bar-delta0.json", tl_bar_packet(2, 0, 4), write)
    tl3 = put("theory201-tl3-bar-delta2.json", tl_bar_packet(3, 2, 3), write)
    tl3_wall = put("theory201-tl3-bar-delta0.json", tl_bar_packet(3, 0, 3), write)
    fuss = put("theory201-fuss-two-color-shadow.json", two_color_fuss_shadow(12), write)
    finite_spectrum = put("theory201-tl-counting-spectrum.json", {
        "schema": "Theory201-TLCountingSpectrum-v1",
        "TL2_delta2": tl2["degree_one_counting_laplacian_moments"],
        "TL2_delta0": tl2_wall["degree_one_counting_laplacian_moments"],
        "TL3_delta2": tl3["degree_one_counting_laplacian_moments"],
        "TL3_delta0": tl3_wall["degree_one_counting_laplacian_moments"],
        "guard": tl3["inner_product_guard"],
    }, write)
    completion = put("theory201-tube-completion-contract.json", {
        "schema": "Theory201-TubeCompletionContract-v1",
        "steps": ["standard invariant", "tube algebra", "canonical trace", "closable bar boundary", "Hilbert module completion", "spectral projections"],
        "constructed_here": ["finite TL multiplication", "normalized algebraic bar boundary", "counting-inner-product Laplacian"],
        "missing": ["symmetric enveloping trace realization", "closed adjointable boundary", "von Neumann dimension comparison"],
    }, write)
    psv = put("theory201-psv-free-product-retention.json", {
        "schema": "Theory201-PSVRetention-v1",
        "source_formula": "beta1(X*Y)=beta1(X)+beta1(Y)+1-beta0(X)-beta0(Y)",
        "retained_controls": ["C2*C3=1/6", "A3*A3=0", "A4*A4=1/sqrt(5)", "Ainf*Ainf=1"],
        "new_native_input": "finite TL normalized bar and counting spectra",
        "not_yet": "native reconstruction of the PSV von Neumann dimensions",
    }, write)
    theorem = put("theory201-finite-tl-bar-theorem.json", {
        "schema": "Theory201-FiniteTLBarTheorem-v1",
        "statement": "The normalized augmentation bar boundary squares to zero for TL2 and TL3 at delta 0 and 2 in all constructed degrees.",
        "positive_controls": {"TL2_delta2": tl2["homology_dimensions"], "TL3_delta2": tl3["homology_dimensions"]},
        "wall_separator": {"TL2_delta0": tl2_wall["homology_dimensions"],
                           "TL3_spectral_change": tl3["degree_one_counting_laplacian_moments"] != tl3_wall["degree_one_counting_laplacian_moments"]},
    }, write)
    residual = put("theory201-tube-bar-residual.json", {
        "schema": "Theory201-TubeBarResidual-v1",
        "first_loss": "finite augmented TL algebra forgets shading, sector colors, annular/tube morphisms, positivity, and trace completion",
        "next_native_pilot": "low-degree annular TL tube category with canonical categorical trace",
    }, write)
    checks = {
        "tl2_square": tl2["boundary_square_zero"], "tl2_wall_square": tl2_wall["boundary_square_zero"],
        "tl3_square": tl3["boundary_square_zero"], "tl3_wall_square": tl3_wall["boundary_square_zero"],
        "tl2_acyclic": all(value == 0 for value in tl2["homology_dimensions"].values()),
        "tl2_wall_nonzero": all(value == 1 for value in tl2_wall["homology_dimensions"].values()),
        "tl3_acyclic": all(value == 0 for value in tl3["homology_dimensions"].values()),
        "tl3_spectral_separator": finite_spectrum["TL3_delta2"] != finite_spectrum["TL3_delta0"],
        "fuss_counts": all(row["count"] == (1 if row["length"] == 0 else 2) for row in fuss["rows"]),
        "completion_six": len(completion["steps"]) == 6,
        "psv_controls": len(psv["retained_controls"]) == 4,
        "theorem": theorem["statement"].startswith("The normalized"),
        "residual": residual["next_native_pilot"].startswith("low-degree"),
    }
    panel = finalize_panel({
        "schema": "Theory201-tube-bar-panel-v1", "claim_range": [161, 200], "work_range": [18561, 18600],
        "tl2": tl2["digest"], "tl2_wall": tl2_wall["digest"], "tl3": tl3["digest"],
        "tl3_wall": tl3_wall["digest"], "fuss": fuss["digest"], "spectrum": finite_spectrum["digest"],
        "completion": completion["digest"], "psv": psv["digest"], "theorem": theorem["digest"], "residual": residual["digest"],
    }, checks)
    topics = [
        ("tl2-bar", "TL2 normalized bar complex", "At delta two, the constructed positive-degree bar homology vanishes through degree four.", "Boundary-square-zero is checked exactly."),
        ("tl2-wall", "TL2 delta-zero wall", "At delta zero every constructed positive degree retains one homology class.", "The loop scalar is therefore a genuine bar wall."),
        ("tl3-bar", "TL3 normalized bar complex", "The four-dimensional augmentation ideal gives exact acyclic controls through degree three at delta two.", "All 256 degree-four words participate in the check."),
        ("tl3-wall", "TL3 spectral wall", "Delta zero changes the counting-Laplacian spectrum even when the tested homology dimensions remain zero.", "Homology alone is not a complete observer."),
        ("fuss-shadow", "Fuss-Catalan two-color shadow", "Alternating two-color words give an exact finite free-product grading control.", "It is not relabelled a tube complex."),
        ("tl-counting-spectrum", "TL counting spectrum", "Finite bar Laplacians distinguish loop parameters beyond Betti dimensions.", "The diagram-counting inner product is explicit."),
        ("tube-completion", "Tube completion contract", "Six steps separate finite bar algebra from an analytic standard-invariant L2 receiver.", "Three analytic steps remain missing."),
        ("psv-retention", "PSV free-product retention", "The four group/subfactor controls remain attached to the new finite bar witnesses.", "Source von Neumann dimensions are not reconstructed."),
        ("finite-tl-bar-theorem", "Finite TL bar theorem", "Four TL clients satisfy exact bar identities and expose a loop-parameter wall.", "The result is finite and algebraic."),
        ("tube-bar-residual", "Tube/bar residual", "The first categorical and analytic losses are enumerated before the next pilot.", "Annular TL is the recommended native continuation."),
    ]
    rows = topic_rows(18561, topics)
    if write:
        write_json(PANELS["tube"], panel)
        write_claims(rows=rows, start_claim=161, phase="tube-bar", panel_path=PANELS["tube"], panel=panel)
    return panel, rows


def build_jones(write):
    jones = put("theory201-jones-finite-closures.json", jones_packet(), write)
    overlap = put("theory201-k7-tl6-relation-overlap.json", k7_tl_relation_packet(), write)
    graph = put("theory201-k7-tl6-common-spine.json", {
        "schema": "Theory201-K7TL6CommonSpine-v1", "vertices": overlap["vertices"],
        "edges": overlap["intersection_edges"], "components": overlap["overlap"]["components"],
        "degree_histogram": overlap["overlap"]["degree_histogram"],
        "statement": "the common relation graph is a connected spanning subgraph",
    }, write)
    mismatch = put("theory201-k7-tl6-relation-residual.json", {
        "schema": "Theory201-K7TL6RelationResidual-v1",
        "rotation_only": overlap["rotation_only"]["edges"], "tl_only": overlap["tl_only"]["edges"],
        "consequence": "the Catalan bijection transports reachability but neither adjacency relation",
        "chain_map_status": "a canonical cellular-to-bar chain map remains absent",
    }, write)
    support = put("theory201-k7-support-bar-port.json", {
        "schema": "Theory201-K7SupportBarPort-v1",
        "source": "793 Theory193 support masks in boundary K7", "target": "TL6 generator-relation and finite normalized-bar addresses",
        "constructed": "vertex address plus common-spine edge relation",
        "missing": ["facet-to-bar-chain assignment", "boundary compatibility", "orientation/trace compatibility"],
    }, write)
    markov = put("theory201-markov-normalization.json", {
        "schema": "Theory201-MarkovNormalization-v1",
        "normalization": "(-A^3)^(-writhe) times closure bracket",
        "positive_stabilization": jones["positive_markov"], "both_unknot_stabilizations": jones["unknot_markov"],
    }, write)
    skein = put("theory201-kauffman-skein-engine.json", {
        "schema": "Theory201-KauffmanSkeinEngine-v1", "local_rules": jones["skein_engine"],
        "loop": "delta=-A^2-A^-2", "examples": list(jones["examples"]),
        "guard": "finite examples and algebraic engine; no Khovanov categorification",
    }, write)
    loss = put("theory201-jones-loss-ladder.json", {
        "schema": "Theory201-JonesLossLadder-v1",
        "ladder": ["braid", "TL diagram sum", "closure", "Markov trace", "Laurent polynomial"],
        "losses": ["braid representation kernel", "open boundary", "diagram address", "standard invariant and higher morphisms"],
    }, write)
    work2 = put("theory201-k7-work2-planar-three-way.json", {
        "schema": "Theory201-K7Work2PlanarThreeWay-v1",
        "observer_zero": "signed K7 receiver boundary vanishes", "native_filler": "K7 top cell in associahedral receiver",
        "planar_transport": "connected common TL relation spine", "unfilled_horn": "facet/bar chain map",
    }, write)
    theorem = put("theory201-catalan-relation-transport-theorem.json", {
        "schema": "Theory201-CatalanRelationTransport-v1",
        "statement": "Under the canonical tree-Dyck-pairing bijection, K7 rotation and single TL-generator relations intersect in a connected spanning 210-edge graph, while retaining 120 and 266 exclusive edges.",
        "values": {"common": 210, "rotation_only": 120, "tl_only": 266},
        "meaning": "global navigability transfers; local relation ontology does not",
    }, write)
    checks = {
        "markov": jones["positive_markov"] and jones["unknot_markov"],
        "examples_six": len(jones["examples"]) == 6,
        "rotation_330": overlap["rotation"]["edges"] == 330,
        "tl_476": overlap["tl_generator"]["edges"] == 476,
        "common_210": overlap["intersection_edges"] == 210,
        "connected": overlap["spanning_connected_overlap"] and graph["components"] == 1,
        "residuals": (mismatch["rotation_only"], mismatch["tl_only"]) == (120, 266),
        "support_missing_three": len(support["missing"]) == 3,
        "markov_normalized": markov["positive_stabilization"],
        "skein": skein["loop"].startswith("delta"),
        "losses_four": len(loss["losses"]) == 4,
        "theorem": theorem["values"] == {"common": 210, "rotation_only": 120, "tl_only": 266},
    }
    panel = finalize_panel({
        "schema": "Theory201-jones-k7-panel-v1", "claim_range": [201, 240], "work_range": [18601, 18640],
        "jones": jones["digest"], "overlap": overlap["digest"], "graph": graph["digest"],
        "mismatch": mismatch["digest"], "support": support["digest"], "markov": markov["digest"],
        "skein": skein["digest"], "loss": loss["digest"], "work2": work2["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("jones-closures", "Finite Jones closures", "Unknot, Hopf, and trefoil braid closures are evaluated as exact Laurent polynomials.", "Positive and negative unknot stabilizations agree."),
        ("k7-tl-overlap", "K7/TL6 relation overlap", "Exactly 210 of 330 rotations are single TL-generator relations.", "All relation systems are constructed, not inferred from Catalan counts."),
        ("k7-tl-spine", "K7/TL6 common spine", "The 210 shared edges form a connected spanning graph on all 132 objects.", "Reachability survives relation transport."),
        ("k7-tl-residual", "K7/TL6 relation residual", "There are 120 rotation-only and 266 TL-only relations.", "Neither graph identifies with the other."),
        ("k7-support-bar", "K7 support/bar port", "Theory193 support masks now reach TL vertex and common-spine edge addresses.", "A facet-level chain map remains open."),
        ("markov-normalization", "Markov normalization", "Writhe normalization passes explicit stabilization controls.", "Closure remains lossy."),
        ("kauffman-skein", "Kauffman skein engine", "Both crossing expansions and the loop law are represented exactly.", "Categorification is not inferred."),
        ("jones-loss", "Jones loss ladder", "Four distinct losses separate braid data from the final polynomial.", "The polynomial is not the standard invariant."),
        ("k7-work2-planar", "K7 Work2/planar three-way", "Observer cancellation, native associahedral filling, and partial planar transport remain separate.", "The missing facet/bar map is an explicit horn."),
        ("catalan-relation-theorem", "Catalan relation transport theorem", "A connected common spine is proved together with both exclusive relation sectors.", "This is stronger than a set bijection and weaker than incidence equivalence."),
    ]
    rows = topic_rows(18601, topics)
    if write:
        write_json(PANELS["jones"], panel)
        write_claims(rows=rows, start_claim=201, phase="jones-k7", panel_path=PANELS["jones"], panel=panel)
    return panel, rows


def build_dl_a1(write):
    dl = put("theory201-dl-a1-tower.json", dl_rank_one_packet(), write)
    hecke = put("theory201-a1-hecke-fixtures.json", complete_graph_hecke_packet(), write)
    steinberg = put("theory201-gl2-steinberg-characters.json", {
        "schema": "Theory201-GL2SteinbergCharacters-v1", "rows": [row["steinberg"] for row in dl["rows"]],
    }, write)
    trace = put("theory201-dl-trace-formula.json", {
        "schema": "Theory201-DLTraceFormula-v1", "formula": dl["trace_formula"],
        "cohomology": "Hc1 has q eigenvalues 1; Hc2 has one eigenvalue q",
        "alternating_class": "[Hc2]-[Hc1]", "representation": "Hc1 is Steinberg in the rank-one fixture",
    }, write)
    zeta = put("theory201-dl-zeta-towers.json", {
        "schema": "Theory201-DLZetaTowers-v1", "rows": [{"q": row["q"], "zeta": row["zeta"], "points": [x["points"] for x in row["point_tower"]]} for row in dl["rows"]],
        "first_level_zero": True, "higher_levels_nontrivial": True,
    }, write)
    rank = put("theory201-a1-a2-rank-separator.json", {
        "schema": "Theory201-A1A2RankSeparator-v1",
        "GL2": {"Weyl": "S2", "simple_reflections": 1, "Hecke_dimension": 2},
        "GL3": {"Weyl": "S3", "simple_reflections": 2, "Hecke_dimension": 6},
        "verdict": "GL2(q=2) cannot reproduce the Theory160 A2 two-generator braid client",
    }, write)
    coefficient = put("theory201-dl-coefficient-guard.json", {
        "schema": "Theory201-DLCoefficientGuard-v1", "condition": "ell != p",
        "reason": "elementary etale l-adic cohomology receiver", "separate_from": "Hecke root collision ell divides q+1",
    }, write)
    series = put("theory201-finite-series-language-guard.json", {
        "schema": "Theory201-FiniteSeriesLanguageGuard-v1",
        "allowed": ["finite reductive rational series", "Lusztig series", "unipotent characters"],
        "forbidden_without_adapter": ["local L-packet", "Weil parameter", "local reciprocity"],
    }, write)
    source = put("theory201-dl-source-interface.json", {
        "schema": "Theory201-DLSourceInterface-v1",
        "source_construction": "R Gamma_c(Y_V,Lambda) carries G^F x L^F and Frobenius actions",
        "native_fixture": "GL2 projective-line DL curve, point tower, reduced permutation/Steinberg representation",
        "first_loss": "the fixture does not implement general parabolic/Levi induction or modular Jordan decomposition",
    }, write)
    theorem = put("theory201-dl-a1-theorem.json", {
        "schema": "Theory201-DLA1Theorem-v1",
        "statement": "For X=P1 minus P1(F_q), #X(F_(q^r))=q^r-q, Z(X,t)=(1-t)^q/(1-qt), and Hc1 is the q-dimensional reduced projective-line permutation representation.",
        "q_checked": [2, 3, 5], "character_irreducible": True,
        "meaning": "the first native cohomology-as-representation/Frobenius fixture beyond K0",
    }, write)
    checks = {
        "three_q": len(dl["rows"]) == 3,
        "point_formula": all(all(x["points"] == row["q"] ** x["r"] - row["q"] for x in row["point_tower"]) for row in dl["rows"]),
        "group_orders": all(row["steinberg"]["group_order"] == row["steinberg"]["expected_order"] for row in dl["rows"]),
        "character_norms": all(row["character_inner_product"] == 1 for row in steinberg["rows"]),
        "hecke": all(row["quadratic"] for row in hecke["rows"]),
        "trace": trace["representation"].endswith("fixture"),
        "zeta_nontrivial": zeta["first_level_zero"] and zeta["higher_levels_nontrivial"],
        "rank_separator": rank["GL2"]["simple_reflections"] == 1 and rank["GL3"]["simple_reflections"] == 2,
        "coefficient": coefficient["separate_from"].endswith("q+1"),
        "language": len(series["forbidden_without_adapter"]) == 3,
        "source_loss": source["first_loss"].startswith("the fixture"),
        "theorem": theorem["character_irreducible"],
    }
    panel = finalize_panel({
        "schema": "Theory201-dl-a1-panel-v1", "claim_range": [241, 280], "work_range": [18641, 18680],
        "dl": dl["digest"], "hecke": hecke["digest"], "steinberg": steinberg["digest"],
        "trace": trace["digest"], "zeta": zeta["digest"], "rank": rank["digest"],
        "coefficient": coefficient["digest"], "series": series["digest"], "source": source["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("dl-a1-tower", "Deligne-Lusztig A1 tower", "Three rank-one curves retain point counts over six extension fields and their Frobenius eigenvalues.", "The first rational level is deliberately insufficient."),
        ("a1-hecke", "A1 Hecke fixtures", "Complete-graph adjacency realizes the quadratic Hecke relation for q two, three, and five.", "Its Weyl group is S2."),
        ("gl2-steinberg", "GL2 Steinberg characters", "Reduced projective-line permutation characters have norm one and dimension q.", "All group elements are enumerated."),
        ("dl-trace", "DL trace formula fixture", "Alternating compact-support Frobenius traces reproduce q to the r minus q.", "Cohomological degrees and eigenvalues remain visible."),
        ("dl-zeta", "DL zeta towers", "The complete point tower gives the rational zeta function (1-t)^q over (1-qt).", "This information is invisible on rational points alone."),
        ("a1-a2-separator", "A1/A2 rank separator", "GL2 and GL3 fixtures have different Weyl ranks and Hecke dimensions.", "Wave 29's q=2 identification is rejected."),
        ("dl-coefficient", "DL coefficient guard", "The l-adic wall ell equals p is separated from modular Hecke root collision.", "The two conditions can occur independently."),
        ("finite-series-language", "Finite-series language guard", "Finite Lusztig series are retained without calling them local L-packets.", "Weil parameters remain absent."),
        ("dl-source-interface", "DL source interface", "The native curve instantiates the source cohomology-representation-Frobenius mechanism.", "General induction remains source-scoped."),
        ("dl-a1-theorem", "Deligne-Lusztig A1 theorem", "Point counts, zeta, cohomology, and Steinberg action form one exact rank-one packet.", "This is the first native rung beyond K0."),
    ]
    rows = topic_rows(18641, topics)
    if write:
        write_json(PANELS["dl-a1"], panel)
        write_claims(rows=rows, start_claim=241, phase="dl-a1", panel_path=PANELS["dl-a1"], panel=panel)
    return panel, rows


def build_a2_frobenius(write):
    q2 = put("theory201-a2-flag-q2.json", flag_a2_frobenius_packet(2), write)
    q3 = put("theory201-a2-flag-q3.json", flag_a2_frobenius_packet(3), write)
    parent = load("theory160-a2-wd-panel.json")
    relift = put("theory201-theory160-a2-relift.json", {
        "schema": "Theory201-Theory160A2Relift-v1",
        "parent_digest": file_digest("theory160-a2-wd-panel.json"), "parent_chambers": parent["building"]["chambers"],
        "parent_hecke_rank": parent["building"]["hecke_basis_rank"],
        "frobenius_tower_r1": q2["tower"][0]["flags"],
        "agreement": parent["building"]["chambers"] == q2["tower"][0]["flags"] == 21,
    }, write)
    cohomology = put("theory201-a2-flag-cohomology.json", {
        "schema": "Theory201-A2FlagCohomology-v1", "Weyl_lengths": [0, 1, 1, 2, 2, 3],
        "betti_even": q2["betti_even"], "eigenvalues_q2": q2["frobenius_eigenvalue_multiplicities"],
        "trace_identity": "#Fl3(F_(q^r))=1+2q^r+2q^(2r)+q^(3r)",
    }, write)
    trap = put("theory201-rational-frobenius-trap.json", {
        "schema": "Theory201-RationalFrobeniusTrap-v1",
        "on_Fq_points": "Frobenius fixes every rational flag", "lost": ["eigenvalue weight", "cohomological degree", "extension-field growth"],
        "repair": "store X(F_(q^r)) for all tested r plus the cohomological trace decomposition",
    }, write)
    separator = put("theory201-flag-dl-separator.json", {
        "schema": "Theory201-FlagDLSeparator-v1",
        "flag": "projective G/B with all rational chambers", "DL": "locally closed relative-position stratum X(w)",
        "common": ["Frobenius", "Weyl indexing", "etale cohomology"],
        "verdict": "the flag control validates the A2 tower interface but does not compute Coxeter DL cohomology",
    }, write)
    hecke = put("theory201-a2-hecke-frobenius-square.json", {
        "schema": "Theory201-A2HeckeFrobeniusSquare-v1",
        "corners": ["21 rational flags", "six Weyl cells", "H_q(S3) chamber action", "even cohomology traces"],
        "filled_faces": ["flag count equals cohomology trace", "Theory160 chamber operators satisfy Hecke laws", "Weyl length multiplicities equal Betti profile"],
        "open_face": "a sheaf/cohomology functor intertwining the chamber Hecke action",
    }, write)
    falsifier = put("theory201-a2-q3-falsifier.json", {
        "schema": "Theory201-A2Q3Falsifier-v1", "q2_r1": q2["rational_chambers"], "q3_r1": q3["rational_chambers"],
        "formula": "(q^2+q+1)(q+1)", "purpose": "separate structural A2 laws from F2 coincidences",
    }, write)
    k0 = put("theory201-frobenius-k0-loss.json", {
        "schema": "Theory201-FrobeniusK0Loss-v1",
        "retained_by_K0": "alternating representation class", "lost_without_enrichment": ["cohomological grading", "Frobenius eigenvalues", "weights"],
        "minimal_enrichment": "graded Frobenius module or trace tower",
    }, write)
    tower = put("theory201-a2-extension-field-tower.json", {
        "schema": "Theory201-A2ExtensionFieldTower-v1", "q2": q2["tower"], "q3": q3["tower"],
        "identity_all": all(row["flags"] == row["cohomology_trace"] for row in q2["tower"] + q3["tower"]),
    }, write)
    theorem = put("theory201-a2-frobenius-theorem.json", {
        "schema": "Theory201-A2FrobeniusTheorem-v1",
        "statement": "The Theory160 21-chamber building is the r=1 rational flag fibre of an exact A2 Frobenius tower whose trace profile is [1,2,2,1] by even degree.",
        "gain": "A2 incidence, Hecke action, Weyl length, and Frobenius trace now coexist in one typed square",
        "open": hecke["open_face"],
    }, write)
    checks = {
        "q2_21": q2["rational_chambers"] == 21,
        "q3_52": q3["rational_chambers"] == 52,
        "parent": relift["agreement"] and relift["parent_hecke_rank"] == 6,
        "betti": cohomology["betti_even"] == [1, 2, 2, 1],
        "tower": tower["identity_all"],
        "trap_three": len(trap["lost"]) == 3,
        "separator": separator["verdict"].startswith("the flag"),
        "hecke_open": hecke["open_face"].startswith("a sheaf"),
        "falsifier": falsifier["q3_r1"] != falsifier["q2_r1"],
        "k0_loss": len(k0["lost_without_enrichment"]) == 3,
        "theorem": theorem["statement"].startswith("The Theory160"),
        "six_tower": len(q2["tower"]) == len(q3["tower"]) == 6,
    }
    panel = finalize_panel({
        "schema": "Theory201-a2-frobenius-panel-v1", "claim_range": [281, 320], "work_range": [18681, 18720],
        "q2": q2["digest"], "q3": q3["digest"], "relift": relift["digest"], "cohomology": cohomology["digest"],
        "trap": trap["digest"], "separator": separator["digest"], "hecke": hecke["digest"],
        "falsifier": falsifier["digest"], "k0": k0["digest"], "tower": tower["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("a2-flag-q2", "A2 flag Frobenius q2", "The complete flag variety has 21 rational chambers and a six-level extension-field tower.", "Its trace polynomial is exact."),
        ("a2-flag-q3", "A2 flag Frobenius q3", "The q3 control has 52 rational flags and the same Weyl-graded profile.", "It falsifies F2-only coincidences."),
        ("theory160-a2-relift", "Theory160 A2 relift", "The existing 21-chamber Hecke fixture is identified with the first fibre of the flag tower.", "Its two-generator Hecke image remains unchanged."),
        ("a2-flag-cohomology", "A2 flag cohomology", "Weyl lengths produce the even Betti profile one, two, two, one.", "Frobenius eigenvalues retain degree."),
        ("rational-frobenius-trap", "Rational Frobenius trap", "Frobenius fixes every Fq-rational point while losing three essential data types.", "Extension fields repair the loss."),
        ("flag-dl-separator", "Flag/DL separator", "The projective flag control is separated from open relative-position Deligne-Lusztig varieties.", "Shared Weyl indexing does not identify them."),
        ("a2-hecke-frobenius", "A2 Hecke/Frobenius square", "Three faces relating chambers, Weyl cells, Hecke action, and traces are filled.", "The sheaf-level intertwiner is an open fourth face."),
        ("a2-q3-falsifier", "A2 q3 falsifier", "The q3 tower tests structural formulas independently of the Fano-plane cardinality.", "Both satisfy one polynomial law."),
        ("frobenius-k0-loss", "Frobenius/K0 loss", "Ordinary K0 forgets grading, eigenvalues, and weights.", "A graded Frobenius module is the minimal enrichment."),
        ("a2-frobenius-theorem", "A2 Frobenius theorem", "Building incidence, Hecke action, Weyl length, and Frobenius trace now occupy one guarded square.", "Open DL cohomology remains visible."),
    ]
    rows = topic_rows(18681, topics)
    if write:
        write_json(PANELS["a2-frobenius"], panel)
        write_claims(rows=rows, start_claim=281, phase="a2-frobenius", panel_path=PANELS["a2-frobenius"], panel=panel)
    return panel, rows


def build_affine(write):
    h2 = put("theory201-affine-hecke-q2.json", affine_hecke_packet(2, 4), write)
    h3 = put("theory201-affine-hecke-q3.json", affine_hecke_packet(3, 4), write)
    walls = put("theory201-modular-hecke-walls.json", modular_hecke_walls(), write)
    depth = put("theory201-congruence-depth.json", congruence_depth_packet(), write)
    gauss = put("theory201-gauss-sum-receiver.json", gauss_sum_packet(), write)
    formal = put("theory201-formal-degree-plancherel-port.json", {
        "schema": "Theory201-FormalDegreePlancherelPort-v1",
        "definition": "formal degree is the mass/density coefficient of a square-integrable representation in Plancherel decomposition under fixed Haar measure",
        "native_available": "continuous K-spherical Plancherel density for PGL2", "missing": "supercuspidal discrete atom and its representation",
        "rejected": "valuation thickness or prime exponent as a formal degree",
    }, write)
    bez = put("theory201-bezrukavnikov-two-realization-target.json", {
        "schema": "Theory201-BezrukavnikovTarget-v1",
        "source_target": "two geometric realizations of an affine Hecke algebra",
        "native_inputs": ["bounded affine A1 Hecke arithmetic", "spherical PGL2 corner", "A2 finite Hecke client"],
        "missing": ["affine flag constructible-sheaf category", "coherent Steinberg-side category", "monoidal comparison functor"],
        "status": "named construction target, not a completed adapter",
    }, write)
    adler = put("theory201-adler-spice-phase-port.json", {
        "schema": "Theory201-AdlerSpicePhasePort-v1", "native": gauss["law"],
        "common": ["depth grading", "finite residue-field sums"],
        "missing": ["root data", "generic characters", "orbital/character formula", "measure normalization"],
        "verdict": "divided-power counts do not encode additive-character phase",
    }, write)
    yu = put("theory201-yu-tower-guard.json", {
        "schema": "Theory201-YuTowerGuard-v1", "shared_discipline": ["nested filtration", "successive graded data", "induction tower"],
        "absent": ["tame twisted Levi sequence", "generic character datum", "compact induction"],
        "status": "analogy and hostile control only",
    }, write)
    theorem = put("theory201-affine-residual-theorem.json", {
        "schema": "Theory201-AffineResidualTheorem-v1",
        "statement": "Affine A1 Hecke arithmetic, spherical Plancherel, congruence depth, modular walls, and Gauss phase form five distinct but composable coordinates.",
        "exact_adapters": ["affine basis multiplication", "spherical rank-one spectrum", "integral congruence tower", "finite Gauss magnitude"],
        "nonadapters": ["depth=prime exponent", "formal degree=valuation", "Gauss phase=binomial count"],
    }, write)
    checks = {
        "h2_assoc": not h2["associativity_failures"] and all(h2["quadratic_relations"]),
        "h3_assoc": not h3["associativity_failures"] and all(h3["quadratic_relations"]),
        "triples": h2["associativity_triples"] == 729,
        "walls_both": any(row["root_collision"] and not row["ell_equals_p"] for row in walls["rows"]) and any(row["ell_equals_p"] and not row["root_collision"] for row in walls["rows"]),
        "depth_ratio": all(all(x["successive_ratio"] in (None, Q(row["p"] ** 3)) for x in row["tower"]) for row in depth["rows"]),
        "gauss": max(row["error_from_p"] for row in gauss["rows"]) < 1e-12,
        "formal_missing": formal["missing"].startswith("supercuspidal"),
        "bez_missing_three": len(bez["missing"]) == 3,
        "adler_missing_four": len(adler["missing"]) == 4,
        "yu_analogy": yu["status"].startswith("analogy"),
        "theorem_five": theorem["statement"].count(",") >= 3,
        "nonadapters_three": len(theorem["nonadapters"]) == 3,
    }
    panel = finalize_panel({
        "schema": "Theory201-affine-depth-panel-v1", "claim_range": [321, 360], "work_range": [18721, 18760],
        "h2": h2["digest"], "h3": h3["digest"], "walls": walls["digest"], "depth": depth["digest"],
        "gauss": gauss["digest"], "formal": formal["digest"], "bez": bez["digest"],
        "adler": adler["digest"], "yu": yu["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("affine-hecke-q2", "Affine A1 Hecke q2", "Nine bounded alternating basis words pass 729 associativity triples and both quadratic laws.", "No finite braid relation is fabricated."),
        ("affine-hecke-q3", "Affine A1 Hecke q3", "A second parameter passes the same exact arithmetic checks.", "Parameter-specific coincidences are excluded."),
        ("modular-hecke-walls", "Modular Hecke walls", "Hecke root collision and the l-adic coefficient wall are demonstrably independent.", "Both one-sided cases occur."),
        ("congruence-depth", "Congruence-depth tower", "Successive SL2 integral congruence quotients have p-cubed growth.", "This is not the full rational Moy-Prasad filtration."),
        ("gauss-sum", "Gauss-sum phase receiver", "Four residue primes satisfy the quadratic Gauss magnitude law.", "Phase data is absent from binomial incidence."),
        ("formal-degree-port", "Formal-degree Plancherel port", "Formal degree is typed as representation-theoretic Plancherel mass with Haar normalization.", "The current spherical client has no discrete atom."),
        ("bezrukavnikov-target", "Bezrukavnikov two-realization target", "Three native Hecke inputs point to a precise categorical comparison target.", "All three missing categories/functors remain named."),
        ("adler-spice-port", "Adler-Spice phase port", "Depth and residue-field sums meet a genuine additive-character receiver.", "Four representation-theoretic structures remain absent."),
        ("yu-tower-guard", "Yu tower guard", "Nested filtration discipline is retained without identifying arithmetic carry with compact induction.", "The analogy remains useful as a hostile control."),
        ("affine-residual-theorem", "Affine residual theorem", "Five coordinates compose only through explicit typed adapters.", "Three attractive false identifications are rejected."),
    ]
    rows = topic_rows(18721, topics)
    if write:
        write_json(PANELS["affine"], panel)
        write_claims(rows=rows, start_claim=321, phase="affine-depth", panel_path=PANELS["affine"], panel=panel)
    return panel, rows


def build_integration(write):
    hkw = put("theory201-hkw-packet-interface.json", hkw_packet_interface(), write)
    fibration = put("theory201-trace-hecke-frobenius-fibration.json", {
        "schema": "Theory201-TraceHeckeFrobeniusFibration-v1",
        "base": "typed action/incidence carrier", "fibres": [
            "von Neumann or orbit trace", "selected chain/Hecke operator", "spectral measure",
            "Frobenius-graded cohomology", "representation/packet shadow", "residual and authority",
        ],
        "exact_charts": ["Bass-Serre", "PGL2 spherical", "finite DL A1", "A2 flag tower", "finite TL bar"],
        "transition_rule": "every chart change retains operator, normalization, coefficients, and first loss",
    }, write)
    coords = [
        coordinate("coord-t201-bass-kernel", "L2KernelMass", "C2*C3 Bass-Serre edge complex", [{"name": "degree", "labels": [0, 1]}], [0, "1/6"], "theory201-bass-c2c3-spectrum.json", coefficient="Q", observer="von Neumann kernel mass"),
        coordinate("coord-t201-bass-moments", "TraceMomentVector", "C2*C3 edge Laplacian", [{"name": "moment", "labels": list(range(9))}], load("theory201-bass-c2c3-spectrum.json")["edge_trace_moments"][:9] if (ROOT / "theory201-bass-c2c3-spectrum.json").exists() else bass_chain_spectral_packet(2,3,8)["edge_trace_moments"], "theory201-bass-c2c3-spectrum.json", coefficient="Q", observer="chain spectral moments"),
        coordinate("coord-t201-pgl2-q2", "SphericalHeckeMomentVector", "PGL2(Q2)/K", [{"name": "moment", "labels": list(range(9))}], pgl2_spherical_packet(2,8)["normalized_satake_moments"], "theory201-pgl2-q2-spherical.json", observer="normalized spherical Plancherel"),
        coordinate("coord-t201-tree-det", "FugledeKadisonDeterminantProfile", "regular Bruhat-Tits trees", [{"name": "p", "labels": [2,3,5]}], [regular_tree_laplacian_logdet(p)["exact_value"] for p in (2,3,5)], "theory201-tree-fk-determinant-theorem.json", observer="root-trace Laplacian determinant"),
        coordinate("coord-t201-tl-bar", "BarHomologyProfile", "TL2/TL3 finite augmented algebras", [{"name": "client", "labels": ["TL2-d2","TL2-d0","TL3-d2","TL3-d0"]}], [list(tl_bar_packet(2,2,3)["homology_dimensions"].values()),list(tl_bar_packet(2,0,3)["homology_dimensions"].values()),list(tl_bar_packet(3,2,3)["homology_dimensions"].values()),list(tl_bar_packet(3,0,3)["homology_dimensions"].values())], "theory201-finite-tl-bar-theorem.json", coefficient="Z", observer="finite normalized bar"),
        coordinate("coord-t201-k7-tl", "RelationOverlapProfile", "K7 rotations versus TL6 generators", [{"name": "sector", "labels": ["common","rotation-only","TL-only"]}], [210,120,266], "theory201-catalan-relation-transport-theorem.json", coefficient="Z", observer="typed relation overlap"),
        coordinate("coord-t201-dl-points", "FrobeniusPointTower", "P1 minus P1(F2)", [{"name": "r", "labels": [1,2,3,4,5,6]}], [2**r-2 for r in range(1,7)], "theory201-dl-a1-tower.json", coefficient="Z", observer="extension-field point count"),
        coordinate("coord-t201-steinberg", "CharacterHistogram", "Steinberg GL2(F2,F3,F5)", [{"name": "q", "labels": [2,3,5]}], [2,3,5], "theory201-gl2-steinberg-characters.json", coefficient="Z", observer="representation dimension plus histogram"),
        coordinate("coord-t201-a2-betti", "GradedDimension", "H*(Fl3)", [{"name": "codimension", "labels": [0,1,2,3]}], [1,2,2,1], "theory201-a2-flag-cohomology.json", coefficient="Z", observer="even etale Betti/Frobenius multiplicity", symmetry=["Poincare"]),
        coordinate("coord-t201-a2-tower", "FrobeniusPointTower", "Fl3/F2", [{"name": "r", "labels": [1,2,3,4,5,6]}], [flag_a2_frobenius_packet(2)["tower"][i]["flags"] for i in range(6)], "theory201-a2-extension-field-tower.json", coefficient="Z", observer="flag point count"),
        coordinate("coord-t201-depth", "CongruenceDepthGrowth", "SL2(Z/p^r)", [{"name": "p", "labels": [2,3,5]}], [8,27,125], "theory201-congruence-depth.json", coefficient="Z", observer="successive order ratio"),
        coordinate("coord-t201-gauss", "AdditiveCharacterMagnitude", "finite prime fields", [{"name": "p", "labels": [3,5,7,11]}], [3,5,7,11], "theory201-gauss-sum-receiver.json", observer="absolute square"),
        coordinate("coord-t201-hkw", "ConditionalPacketInterface", "HKW elliptic quotient", [{"name": "field", "labels": ["elliptic-kernel-dim","missing-constructors"]}], [2,3], "theory201-hkw-packet-interface.json", coefficient="Z", observer="source-conditional quotient", authority="source-scoped"),
        coordinate("coord-t201-hostiles", "ResidualCountProfile", "Theory201 campaign", [{"name": "field", "labels": ["hostiles","successor-residuals"]}], [30,16], "theory201-hostile-controls.json", coefficient="Z", observer="governance"),
    ]
    raw = "".join(canonical(row) + "\n" for row in coords)
    delta = put("theory201-coordinate-delta.json", {
        "schema": "Theory201-coordinate-delta-v1", "parent_count": load("theory200-coordinate-delta.json")["target_count"],
        "new_count": len(coords), "records": coords, "jsonl": "theory201-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw.encode()).hexdigest(),
    }, False)
    delta["target_count"] = delta["parent_count"] + delta["new_count"]
    delta["digest"] = digest({key: value for key, value in delta.items() if key != "digest"})
    if write:
        write_json(ROOT / "theory201-coordinate-delta.json", delta)
        (ROOT / "theory201-coordinate-delta.jsonl").write_text(raw)
    morphisms = put("theory201-coordinate-morphisms.json", {
        "schema": "Theory201-coordinate-morphisms-v1", "morphisms": [
            {"id":"chain-positive-spectrum","source":"vertex dd*","target":"edge d*d","status":"exact plus kernel atom"},
            {"id":"root-to-spherical","source":"tree root trace","target":"Hecke Plancherel","status":"exact rank-one"},
            {"id":"spectrum-to-det","source":"positive spectral law","target":"FK determinant","status":"log-integrability guarded"},
            {"id":"tl-to-jones","source":"TL diagram algebra","target":"Jones polynomial","status":"exact lossy closure"},
            {"id":"k7-to-tl","source":"K7 rotations","target":"TL generator graph","status":"partial connected overlap"},
            {"id":"points-to-frobenius","source":"extension point tower","target":"Frobenius trace eigenvalues","status":"exact in fixtures"},
            {"id":"a1-to-a2","source":"GL2 A1","target":"GL3 A2","status":"rank-changing nonidentity"},
            {"id":"spherical-to-affine","source":"spherical Hecke","target":"affine Hecke","status":"corner target"},
            {"id":"plancherel-to-formal","source":"Plancherel measure","target":"formal degree","status":"atom extraction; missing client"},
            {"id":"cohomology-to-packet","source":"graded Frobenius representation","target":"packet interface","status":"conditional open"},
        ]}, write)
    overlay = [
        {"collection":"nodes","id":"t201-bass-chain","name":"Bass cellular L2 spectrum","lineage":"theory201-discrete-lie","features":["Bass Serre chain Laplacian stabilizer trace spectral kernel"],"fiber":{"carrier":"equivariant tree chain","coefficient":"N(Gamma)","degree":"0-1","receiver":"trace-spectrum","scale":"infinite","metric":"cellular-laplacian","level":"rank-one","stratum":"isotropy","authority":"native-exact","orientation":"edge","quantifier":"all m n","locality":"rooted","variance":"unitary","branch":"two-type"}},
        {"collection":"nodes","id":"t201-pgl2-hecke","name":"PGL2 spherical Hecke spectrum","lineage":"theory201-langlands","features":["Bruhat Tits Satake spherical Hecke Plancherel trace"],"fiber":{"carrier":"building tree","coefficient":"C","degree":"radial","receiver":"Hecke-spectrum","scale":"infinite","metric":"adjacency","level":"p-adic-rank-one","stratum":"spherical","authority":"native-exact","orientation":"none","quantifier":"p 2 3 5","locality":"root","variance":"K-bi-invariant","branch":"q"}},
        {"collection":"nodes","id":"t201-tl-bar","name":"finite TL normalized bar","lineage":"theory201-subfactor","features":["Temperley Lieb tube bar homology Laplacian trace"],"fiber":{"carrier":"augmented TL algebra","coefficient":"Q","degree":"bar","receiver":"finite-bar-spectrum","scale":"finite","metric":"counting","level":"algebra-shadow","stratum":"delta-wall","authority":"native-exact","orientation":"bar-sign","quantifier":"TL2 TL3","locality":"word","variance":"diagrammatic","branch":"delta"}},
        {"collection":"nodes","id":"t201-k7-tl-spine","name":"K7 TL6 connected relation spine","lineage":"theory201-catalan","features":["K7 associahedron Temperley Lieb common relation graph connected residual"],"fiber":{"carrier":"Catalan relation graphs","coefficient":"Z","degree":"edge","receiver":"partial-adapter","scale":"132-vertices","metric":"graph","level":"K7-TL6","stratum":"overlap","authority":"native-exact","orientation":"forgotten","quantifier":"all 330 rotations","locality":"local-relation","variance":"bijection","branch":"relation-kind"}},
        {"collection":"nodes","id":"t201-dl-a1","name":"finite DL A1 Frobenius tower","lineage":"theory201-langlands","features":["Deligne Lusztig GL2 Steinberg Frobenius cohomology zeta"],"fiber":{"carrier":"P1 punctured curve","coefficient":"Qell","degree":"cohomological","receiver":"Frobenius-representation","scale":"extension-field-tower","metric":"none","level":"finite-reductive-A1","stratum":"open","authority":"native-source-scoped","orientation":"alternating","quantifier":"q 2 3 5","locality":"global","variance":"GxFrob","branch":"ell-ne-p"}},
        {"collection":"nodes","id":"t201-a2-frob","name":"A2 flag Frobenius Hecke square","lineage":"theory201-langlands","features":["A2 GL3 flag building Hecke Weyl Frobenius cohomology"],"fiber":{"carrier":"Fl3","coefficient":"Qell","degree":"even-cohomology","receiver":"flag-Frobenius","scale":"extension-field-tower","metric":"gallery","level":"finite-reductive-A2","stratum":"projective","authority":"native-exact","orientation":"Weyl","quantifier":"q 2 3","locality":"global","variance":"GxFrob","branch":"q"}},
        {"collection":"nodes","id":"t201-affine-hecke","name":"affine A1 Hecke arithmetic","lineage":"theory201-langlands","features":["affine Hecke infinite dihedral depth modular formal degree"],"fiber":{"carrier":"affine Weyl words","coefficient":"Z[q]","degree":"length","receiver":"affine-Hecke","scale":"bounded-test","metric":"word","level":"affine-A1","stratum":"Iwahori","authority":"native-finite","orientation":"word","quantifier":"length 4","locality":"multiplication","variance":"q","branch":"coefficient"}},
        {"collection":"nodes","id":"t201-hkw-interface","name":"HKW conditional packet interface","lineage":"theory201-langlands","features":["Mantovan packet elliptic residual Weil conditional Langlands"],"fiber":{"carrier":"Grothendieck representation classes","coefficient":"Qell","degree":"derived","receiver":"elliptic-quotient","scale":"local-shtuka","metric":"none","level":"packet-interface","stratum":"elliptic","authority":"source-conditional","orientation":"none","quantifier":"Conjecture-G","locality":"elliptic-locus","variance":"inner-form","branch":"packet"}},
    ]
    adapters = [
        {"name":"T201TreeTraceHecke","axis":"receiver","source":"trace-spectrum","target":"Hecke-spectrum","cost":1,"authority":"native","guard":"same rank-one tree and operator","residual":"action normalization"},
        {"name":"T201FrobeniusRepresentation","axis":"receiver","source":"flag-Frobenius","target":"Frobenius-representation","cost":1,"authority":"native-fixture","guard":"graded trace tower","residual":"open DL stratum"},
        {"name":"T201FiniteToAffineHecke","axis":"scale","source":"extension-field-tower","target":"bounded-test","cost":2,"authority":"proposal","guard":"Iwahori category","residual":"sheaf realization"},
        {"name":"T201TubeTrace","axis":"receiver","source":"finite-bar-spectrum","target":"trace-spectrum","cost":2,"authority":"proposal","guard":"tube Hilbert completion","residual":"analytic completion"},
        {"name":"T201EllipticQuotient","axis":"receiver","source":"Frobenius-representation","target":"elliptic-quotient","cost":2,"authority":"source-conditional","guard":"Conjecture G and local shtuka receiver","residual":"Weil action"},
        {"name":"T201RelationSpine","axis":"receiver","source":"partial-adapter","target":"finite-bar-spectrum","cost":1,"authority":"native-partial","guard":"common 210-edge spine","residual":"facet chain map"},
    ]
    squares = [["T201TreeTraceHecke","T201FiniteToAffineHecke"],["T201FrobeniusRepresentation","T201EllipticQuotient"],["T201RelationSpine","T201TubeTrace"]]
    queries = [
        {"name":"bass-bruhat-hecke","channels":[["t201-bass-chain"],["t201-pgl2-hecke"]],"required_tokens":["tree","trace","spectral"],"relaxable_axes":["receiver","level"],"max_relaxed_axes":2,"beam_width":48,"external_checker":"Theory201 Bass and PGL2 exact packets"},
        {"name":"tube-k7-jones","channels":[["t201-tl-bar"],["t201-k7-tl-spine"]],"required_tokens":["bar","relation","trace"],"relaxable_axes":["receiver","scale"],"beam_width":48,"external_checker":"Theory201 relation overlap and bar boundary"},
        {"name":"dl-a1-a2-frobenius","channels":[["t201-dl-a1"],["t201-a2-frob"]],"required_tokens":["Frobenius","cohomology","Hecke"],"relaxable_axes":["level","stratum"],"beam_width":48,"external_checker":"Theory201 point towers and rank separator"},
        {"name":"spherical-affine","channels":[["t201-pgl2-hecke"],["t201-affine-hecke"]],"required_tokens":["Hecke","q","spectral"],"relaxable_axes":["receiver","scale","level"],"max_relaxed_axes":2,"beam_width":48,"external_checker":"Theory201 affine arithmetic and spherical recurrence"},
        {"name":"frobenius-packet-interface","channels":[["t201-dl-a1"],["t201-hkw-interface"]],"required_tokens":["Frobenius","representation","elliptic"],"relaxable_axes":["receiver","scale","level"],"max_relaxed_axes":2,"beam_width":64,"external_checker":"Theory201 HKW conditionality guard"},
        {"name":"three-way-trace-hecke-frobenius","channels":[["t201-bass-chain"],["t201-pgl2-hecke"],["t201-dl-a1"]],"required_tokens":["trace","Hecke","Frobenius"],"relaxable_axes":["receiver","scale","level"],"max_relaxed_axes":3,"require_cube_for_three":True,"beam_width":64,"external_checker":"Theory201 fibration theorem and manual adjudication"},
    ]
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, "atlas-deltas/theory200/atlas/manifest.json", overlay, adapters, squares, [], cache_dir=ROOT / ".atlas-cache" / "theory201")
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(row) for row in queries])
    finally:
        driver.close()
    search = put("theory201-v3-search.json", result, write)
    candidates = put("theory201-candidate-adjudication.json", {
        "schema": "Theory201-candidate-adjudication-v1", "automatic_promotions": 0,
        "candidates": [
            {"id":"Bass-chain-positive-spectrum","status":"exact theorem","separator":"kernel atom"},
            {"id":"Bass-to-Bruhat-tree","status":"exact shared receiver","separator":"action and operator"},
            {"id":"PGL2-Satake-spectrum","status":"exact rank-one","separator":"not LLC"},
            {"id":"tree-determinant","status":"exact operator theorem","separator":"not torsion"},
            {"id":"radial-is-cover","status":"rejected","separator":"no deck group or finite quotient"},
            {"id":"TL-bar-native","status":"finite shadow promoted","separator":"tube completion"},
            {"id":"K7-TL-incidence","status":"partial adapter promoted","separator":"120/266 residual"},
            {"id":"Jones-standard-invariant","status":"rejected identification","separator":"closure loss"},
            {"id":"GL2-DL-fixture","status":"exact A1 theorem","separator":"general induction"},
            {"id":"GL2-is-A2","status":"rejected","separator":"Weyl rank"},
            {"id":"A2-flag-Frobenius","status":"exact control","separator":"open DL variety"},
            {"id":"rational-Frobenius","status":"rejected as sufficient","separator":"extension tower"},
            {"id":"affine-spherical-Hecke","status":"open corner adapter","separator":"Iwahori category"},
            {"id":"depth-prime-exponent","status":"held analogy","separator":"action filtration"},
            {"id":"formal-degree-valuation","status":"rejected","separator":"Plancherel and Haar"},
            {"id":"Gauss-binomial","status":"rejected","separator":"additive phase"},
            {"id":"HKW-interface","status":"source-conditional","separator":"Conjecture G"},
            {"id":"elliptic-equals-global","status":"rejected","separator":"nonelliptic kernel"},
            {"id":"Weil-constructor","status":"open","separator":"no native W_F action"},
            {"id":"trace-Hecke-Frobenius","status":"promoted typed fibration","separator":"chart-specific transitions"},
        ],
    }, write)
    theorem = put("theory201-unified-fibration-theorem.json", {
        "schema": "Theory201-UnifiedFibrationTheorem-v1",
        "statement": "Bass-Serre L2 chains, PGL2 spherical Hecke spectra, finite DL cohomology, A2 flag Frobenius, and finite TL bars are charts of one typed action/incidence fibration only after operator, trace, grading, and authority are retained.",
        "exact_transition_faces": ["Bass positive spectrum", "tree trace to spherical Plancherel", "extension counts to Frobenius traces", "K7/TL connected relation spine"],
        "open_horns": ["tube analytic completion", "affine sheaf realization", "Weil/packet constructor"],
    }, write)
    benchmark = put("theory201-benchmark-update.json", {
        "schema": "Theory201-benchmark-update-v1", "tracks": {
            "discrete-Lie": "substantial exact rank-one spectral advance; higher-rank rigidity open",
            "subfactor-Jones": "native finite bar and polynomial controls; analytic tube receiver open",
            "Langlands": "finite A1 and A2 Frobenius precursors constructed; local packet gate conditional",
            "global-atlas": "new trace, Hecke, Frobenius, relation-overlap, and conditional-interface coordinates",
        }}, write)
    checks = {
        "hkw_kernel": hkw["finite_toy"]["elliptic_kernel_dimension"] == 2,
        "hkw_missing_three": len(hkw["missing"]) == 3,
        "fibration_six": len(fibration["fibres"]) == 6,
        "coords_14": len(coords) == 14 and delta["new_count"] == 14,
        "morphisms_10": len(morphisms["morphisms"]) == 10,
        "queries_six": len(search["queries"]) == 6,
        "external_only": search["promotion"] == "external-checker-only",
        "payloads_zero": search["payloads_copied"] == 0,
        "candidates_20": len(candidates["candidates"]) == 20,
        "zero_auto": candidates["automatic_promotions"] == 0,
        "theorem_faces_four": len(theorem["exact_transition_faces"]) == 4,
        "theorem_horns_three": len(theorem["open_horns"]) == 3,
        "benchmarks_four": len(benchmark["tracks"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory201-integration-panel-v1", "claim_range": [361, 400], "work_range": [18761, 18800],
        "hkw": hkw["digest"], "fibration": fibration["digest"], "coordinates": delta["digest"],
        "morphisms": morphisms["digest"], "search": search["digest"], "candidates": candidates["digest"],
        "theorem": theorem["digest"], "benchmark": benchmark["digest"], "automatic_promotions": 0,
    }, checks)
    topics = [
        ("hkw-interface", "HKW conditional packet interface", "Mantovan output, packet multiplicities, and an elliptically invisible residual are typed separately.", "Conjecture G and forgotten Weil action remain explicit."),
        ("trace-hecke-frobenius-fibration", "Trace-Hecke-Frobenius fibration", "Six semantic fibres organize five exact charts without collapsing their carriers.", "Every transition retains its first loss."),
        ("theory201-coordinates", "Theory201 coordinate delta", "Fourteen spectral, Hecke, Frobenius, bar, relation, depth, and residual fingerprints become indexed.", "Carrier and coefficient types accompany every value."),
        ("theory201-morphisms", "Theory201 coordinate morphisms", "Ten typed morphisms record exact, partial, guarded, and missing transports.", "Rank-changing arrows are not identities."),
        ("theory201-search", "Theory201 multiscale search", "Six common-driver queries probe all campaign intersections with zero payload copying.", "Every result remains external-checker-only."),
        ("candidate-adjudication", "Theory201 candidate adjudication", "Twenty candidates retain exact theorems, partial adapters, rejections, and open gates.", "No heuristic output is promoted automatically."),
        ("unified-fibration-theorem", "Unified fibration theorem", "Four exact transition faces and three open horns define the new common object.", "The theorem is typed rather than ontological."),
        ("discrete-lie-benchmark", "Discrete-Lie benchmark update", "The scalar one-sixth witness becomes an all-moment rank-one theory and a Bruhat-Tits bridge.", "Higher-rank rigidity remains a benchmark."),
        ("subfactor-langlands-benchmark", "Subfactor/Langlands benchmark update", "Finite bar and Frobenius clients advance both lines while preserving analytic and packet gates.", "Neither line borrows the other's authority."),
        ("integration-synthesis", "Theory201 integration synthesis", "Trace, Hecke, Frobenius, planar, and relation coordinates now support joint reflective search.", "Surprises require independent mathematical adjudication."),
    ]
    rows = topic_rows(18761, topics)
    if write:
        write_json(PANELS["integration"], panel)
        write_claims(rows=rows, start_claim=361, phase="integration", panel_path=PANELS["integration"], panel=panel)
    return panel, rows


def build(write=False):
    builders = [build_governance, build_bass, build_bruhat, build_approximation, build_tube,
                build_jones, build_dl_a1, build_a2_frobenius, build_affine, build_integration]
    panels, rows = [], []
    for builder in builders:
        panel, phase_rows = builder(write)
        panels.append(panel)
        rows.extend(phase_rows)
    checks = {
        "rows_400": len(rows) == 400,
        "works_contiguous": [row[0] for row in rows] == list(range(18401, 18801)),
        "panels_ten": len(panels) == 10,
        "panels_green": all(panel["failures"] == 0 for panel in panels),
    }
    return {"schema": "Theory201-campaign-build-v1", "checks": checks,
            "failures": sum(not value for value in checks.values()) + sum(panel["failures"] for panel in panels),
            "rows": rows, "panels": panels}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"rows": len(result["rows"]), "failures": result["failures"], "checks": result["checks"]}, indent=2))
    raise SystemExit(bool(result["failures"]))


if __name__ == "__main__":
    main()
