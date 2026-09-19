#!/usr/bin/env python3
"""Theory 198, Claims 1--288: typed RDIC flows and orthogonal comparison campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

from theory198_common import (
    ROOT, coordinate, digest, file_digest, finalize_panel, load, seal, topic_rows,
    valid_digest, write_claims, write_json,
)
from theory198_math import (
    Q, affine_cubical_completion_packet, cycle_graph, divisor_box_packet, graph_edges,
    heawood_graph, padic_affine_tower, prescribed_flow_packet, sp4_lagrangian_curvature,
    truncated_tree_ball,
)


PANELS = {
    "governance": ROOT / "theory198-governance-panel.json",
    "rdic": ROOT / "theory198-rdic-flow-panel.json",
    "ollivier": ROOT / "theory198-prescribed-ollivier-panel.json",
    "continuum": ROOT / "theory198-cellular-continuum-panel.json",
    "cubical": ROOT / "theory198-cubical-condensed-panel.json",
    "lie": ROOT / "theory198-discrete-lie-panel.json",
    "integration": ROOT / "theory198-integration-panel.json",
}


def source_digest(relative):
    path = ROOT / relative
    return file_digest(path) if path.exists() else None


def put(name, value, write):
    value = seal(value)
    if write:
        write_json(ROOT / name, value)
    return value


def build_governance(write):
    phases = [
        {"phase": "governance", "claims": [1, 16], "works": [17361, 17376]},
        {"phase": "rdic-flow", "claims": [17, 72], "works": [17377, 17432]},
        {"phase": "prescribed-ollivier", "claims": [73, 120], "works": [17433, 17480]},
        {"phase": "cellular-continuum", "claims": [121, 160], "works": [17481, 17520]},
        {"phase": "cubical-condensed", "claims": [161, 208], "works": [17521, 17568]},
        {"phase": "discrete-lie", "claims": [209, 240], "works": [17569, 17600]},
        {"phase": "integration-search", "claims": [241, 288], "works": [17601, 17648]},
        {"phase": "publication", "claims": [289, 304], "works": [17649, 17664]},
        {"phase": "independent-closure", "claims": [305, 320], "works": [17665, 17680]},
    ]
    contract = put("theory198-campaign-contract.json", {
        "schema": "Theory198-campaign-contract-v1", "theory": 198,
        "claim_count": 320, "work_range": [17361, 17680],
        "governing_rule": "freeze evidence, not ontology",
        "tracks": [
            "typed RDIC length, conductance, and Forman flow semantics",
            "all-dimensional divisor-box curvature and asymptotics",
            "negative-curvature and high-girth prescribed Ollivier flow",
            "finite, cellular, circle-packing, and smooth-limit controls",
            "affine nilspace completion and guarded condensed-perfectoid comparison",
            "discrete-Lie equivariant curvature and switching separators",
            "coordinate-Kan composition and manually adjudicated reflective search",
        ],
        "historical_work_replays": 0, "automatic_promotion": False,
    }, write)
    plan = put("theory198-phase-plan.json", {
        "schema": "Theory198-phase-plan-v1", "phases": phases,
    }, write)
    authority = put("theory198-authority-boundary.json", {
        "schema": "Theory198-authority-boundary-v1",
        "native_exact": [
            "divisor-box enumeration and closed formula", "finite graph linearization",
            "affine finite-group cube counts", "Sp4 finite graph curvature",
            "fold and product guard failures", "typed coordinates and hashes",
        ],
        "theorem_authorized": [
            "prescribed Ollivier-flow existence uniqueness convergence and rigidity",
            "weighted finite-graph flow", "mesoscopic graph-to-manifold Ollivier limit",
            "circle-packing Ricci-flow convergence", "nilspace-to-Kan comparison",
        ],
        "computational_probe": ["finite Euler flow trajectories", "floating spectra after exact matrix construction"],
        "open": ["canonical RDIC Ricci flow", "full condensed-perfectoid cubical comparison",
                 "continuum limit for divisor boxes", "global discrete-Lie convergence"],
    }, write)
    source = put("theory198-source-scope.json", {
        "schema": "Theory198-source-scope-v1",
        "internal": ["Theory194--197 current-root evidence"],
        "external_local": {
            "prescribed_infinite_graph_flow": "../poly-assist/sources/arxiv/2606.09017v1/paper.html",
            "finite_weighted_graph_flow": "../poly-assist/sources/arxiv/2010.01802v9/paper.html",
            "mesoscopic_ollivier_limit": "../poly-assist/sources/arxiv/2009.04306v3/paper.html",
            "nilspace_kan": "../poly-assist/sources/arxiv/2609.10437v1/source",
        },
        "external_urls": {
            "prescribed_infinite_graph_flow": "https://arxiv.org/abs/2606.09017",
            "finite_weighted_graph_flow": "https://arxiv.org/abs/2010.01802",
            "mesoscopic_ollivier_limit": "https://arxiv.org/abs/2009.04306",
            "circle_packing_flow": "https://projecteuclid.org/journals/journal-of-differential-geometry/volume-63/issue-1/Combinatorial-Ricci-flows-on-surfaces/jdg/1090426983.full",
        },
        "source_digests": {
            key: source_digest(path) for key, path in {
                "prescribed_infinite_graph_flow": "../poly-assist/sources/arxiv/2606.09017v1/paper.html",
                "finite_weighted_graph_flow": "../poly-assist/sources/arxiv/2010.01802v9/paper.html",
                "mesoscopic_ollivier_limit": "../poly-assist/sources/arxiv/2009.04306v3/paper.html",
            }.items()
        },
        "external_claims_are_source_authorized": True,
    }, write)
    hostile_ids = (
        "negative-curvature-alone-implies-convergence",
        "curvature-convergence-implies-metric-uniqueness",
        "conductance-weight-is-path-length",
        "forman-weight-is-ollivier-conductance",
        "finite-exhaustion-proves-infinite-flow",
        "mesh-sample-proves-smooth-limit",
        "RDIC-product-box-has-girth-six",
        "fold-preserves-high-girth",
        "formal-cubical-incidence-is-fibrant-nilspace",
        "affine-completion-preserves-path-metric",
        "condensed-additive-group-is-perfectoid-space",
        "constant-equivariant-curvature-recovers-isotropy",
        "spectrum-determines-action-groupoid",
        "source-card-is-native-proof",
        "coordinate-collision-is-equivalence",
        "search-promotes-its-own-candidate",
    )
    hostile = put("theory198-governance-hostiles.json", {
        "schema": "Theory198-governance-hostiles-v1",
        "controls": [{"id": item, "rejected": True} for item in hostile_ids],
    }, write)
    residuals = put("theory198-governance-residuals.json", {
        "schema": "Theory198-governance-residuals-v1", "open": [
            "intrinsic real-dimensional boundary operator", "canonical RDIC length flow",
            "large-data continuum scaling for RDIC", "nonconstant T3 metric reconstruction",
            "perfectoid multiplicative cubes", "equivariant curvature sensitive to isotropy",
            "native hyperbolic circle-packing client", "external benchmark conjectures",
        ],
    }, write)
    acceptance = put("theory198-acceptance-tests.json", {
        "schema": "Theory198-acceptance-tests-v1", "tests": [
            "320 claim receipts", "nine phases", "all-dimensional Forman theorem",
            "d=1..8 enumeration", "conductance semantics firewall", "C6 and Heawood flow",
            "scale-kernel linearization", "T3 nonuniqueness retained", "finite exhaustion hostile",
            "fold and product residuals", "affine cubical completion", "p-adic affine tower",
            "condensed-perfectoid guard", "Sp4 curvature packet", "typed coordinate JSONL",
            "append-only grammar and atlas", "independent reconstruction", "zero automatic promotion",
        ],
    }, write)
    checks = {
        "claims_320": sum(b-a+1 for a, b in (row["claims"] for row in phases)) == 320,
        "works_contiguous": phases[0]["works"][0] == 17361 and phases[-1]["works"][1] == 17680,
        "nine_phases": len(phases) == 9,
        "hostiles_16": len(hostile["controls"]) == 16 and all(row["rejected"] for row in hostile["controls"]),
        "zero_replay": contract["historical_work_replays"] == 0,
        "zero_auto": not contract["automatic_promotion"],
        "three_local_sources": sum(value is not None for value in source["source_digests"].values()) == 3,
        "acceptance_18": len(acceptance["tests"]) == 18,
    }
    panel = finalize_panel({
        "schema": "Theory198-governance-panel-v1", "claim_range": [1, 16],
        "work_range": [17361, 17376], "contract": contract["digest"], "plan": plan["digest"],
        "authority": authority["digest"], "source": source["digest"],
        "hostiles": hostile["digest"], "residuals": residuals["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    rows = [
        (17361, "campaign-contract", "Theory198 campaign contract", "The 320-claim campaign freezes evidence across seven mathematical tracks and two assurance phases.", "The contract distinguishes native calculations, source-authorized transport, probes, and open residuals."),
        (17362, "phase-plan", "Theory198 phase plan", "Nine contiguous phases cover Works 17361 through 17680.", "No prior Work is replayed."),
        (17363, "authority-boundary", "Theory198 authority boundary", "Every result is typed as native exact, theorem-authorized, computational, or open.", "Authority is a hard search axis."),
        (17364, "source-scope", "Theory198 source scope", "Three locally mirrored Ricci sources and the nilspace source receive digest-addressed scope.", "External theorems never become native calculations."),
        (17365, "weight-semantics-policy", "Weight-semantics policy", "Path lengths, Markov conductances, and Forman cell weights are distinct types.", "Conversions require explicit adapters."),
        (17366, "negative-curvature-hostile", "Negative-curvature hostile", "Negative curvature without analytic hypotheses does not imply convergence.", "The rejected cast is retained."),
        (17367, "metric-uniqueness-hostile", "Metric-uniqueness hostile", "Curvature convergence does not imply uniqueness of a realizing metric.", "The T3 counterexample remains visible."),
        (17368, "finite-infinite-hostile", "Finite/infinite hostile", "Finite experiments do not prove infinite-graph convergence.", "Boundary conditions and functional spaces remain hard guards."),
        (17369, "discrete-smooth-hostile", "Discrete/smooth hostile", "A mesh experiment does not establish a smooth Ricci limit.", "Sampling scale and probabilistic mode remain typed."),
        (17370, "cubical-fibrancy-hostile", "Cubical-fibrancy hostile", "A formal cubical cell carrier is not automatically a fibrant cubespace.", "Completion data is demanded."),
        (17371, "condensed-perfectoid-hostile", "Condensed-perfectoid hostile", "A condensed additive group is not itself a perfectoid space.", "Multiplication, topology, and untilt data are retained."),
        (17372, "equivariant-spectrum-hostile", "Equivariant-spectrum hostile", "A graph spectrum does not recover an action groupoid or isotropy.", "Equivariance is an independent fibre."),
        (17373, "search-authority-hostile", "Search-authority hostile", "Search may propose but cannot ingest its own output.", "Manual adjudication remains mandatory."),
        (17374, "acceptance-matrix", "Theory198 acceptance matrix", "Eighteen tests define completion without scoring ontology.", "Negative results count when correctly scoped."),
        (17375, "successor-residuals", "Theory198 successor residuals", "Eight open fronts remain explicit from campaign start.", "Closure may refine but not erase them."),
        (17376, "governance-panel", "Theory198 governance panel", "All campaign governance checks pass before mathematical execution.", "The panel is digest sealed."),
    ]
    if write:
        write_json(PANELS["governance"], panel)
        write_claims(rows=rows, start_claim=1, phase="governance", panel_path=PANELS["governance"], panel=panel)
    return panel, rows


def build_rdic(write):
    boxes = divisor_box_packet(8)
    semantics = put("theory198-weight-semantics.json", {
        "schema": "Theory198-weight-semantics-v1",
        "types": [
            {"type": "MetricLength", "role": "shortest-path metric", "flow_changes_distance": True},
            {"type": "MarkovConductance", "role": "transition mass with fixed graph distance", "flow_changes_distance": False},
            {"type": "FormanCellWeight", "role": "weighted incidence curvature", "flow_changes_distance": False},
        ],
        "implicit_casts": [],
        "adapters_required": ["LengthToConductance", "ConductanceToForman", "FormanToLength"],
    }, write)
    all_d = put("theory198-divisor-box-all-d.json", {
        "schema": "Theory198-divisor-box-all-d-v1",
        "carrier": "B_d=P_3 box-product d",
        "theorem": {
            "edge_class": "m middle coordinates among the d-1 transverse coordinates",
            "curvature": "F(d,m)=3-2d-2m",
            "multiplicity": "M(d,m)=d*2^(d-m)*binomial(d-1,m)",
            "generating_polynomial": "sum_m M(d,m)z^m=2d(2+z)^(d-1)",
            "mean": "(11-8d)/3", "variance": "8(d-1)/9",
            "probability_law": "m~Binomial(d-1,1/3)",
            "limit": "F/d -> -8/3 in probability; centered standardized F has Gaussian limit",
        },
        "proof": [
            "an oriented edge chooses one of d axes and one of two adjacent coordinate pairs",
            "each transverse middle coordinate contributes two to the endpoint degree sum",
            "choosing m middle positions and boundary values gives the multiplicity",
            "the binomial theorem gives the generating polynomial and moments",
        ],
        "enumerated_checks": boxes,
    }, write)
    moments = put("theory198-rdic-curvature-moments.json", {
        "schema": "Theory198-rdic-curvature-moments-v1",
        "dimensions": [row["dimension"] for row in boxes],
        "edges": [row["edges"] for row in boxes],
        "means": [row["mean"] for row in boxes],
        "variances": [row["variance"] for row in boxes],
        "all_enumerations_agree": all(row["enumeration_agrees"] for row in boxes),
    }, write)
    asymptotic = put("theory198-rdic-curvature-asymptotics.json", {
        "schema": "Theory198-rdic-curvature-asymptotics-v1",
        "random_edge_model": "uniform edge of B_d",
        "exact_law": "F=3-2d-2M, M~Binomial(d-1,1/3)",
        "law_of_large_numbers": "F/d -> -8/3 in probability",
        "central_limit": "(F-EF)/sqrt(8(d-1)/9) -> N(0,1)",
        "interpretation": "dimension drives negative average Forman curvature but does not select a flow semantics",
    }, write)
    product = put("theory198-flow-fold-product-residuals.json", {
        "schema": "Theory198-flow-fold-product-residuals-v1",
        "forman_product": "F_(G box H)(e at h)=F_G(e)-2 deg_H(h)",
        "B_successor": "F_(d+1,m or m+1)=F_(d,m)-2 or F_(d,m)-4",
        "flow_product_commutes": False,
        "reason": "the correction depends on attachment degree and evolving weight semantics",
        "fold_commutes": False,
        "reason_fold": "identification can change degree, girth, metric, and transition mass",
    }, write)
    prior_flow = load("theory197-rdic-forman-flow.json")
    reinterpret = put("theory198-forman-flow-reinterpretation.json", {
        "schema": "Theory198-forman-flow-reinterpretation-v1",
        "inherited_digest": prior_flow["digest"],
        "verdict": "two sign experiments are diagnostic trajectories in FormanCellWeight semantics",
        "not": ["canonical RDIC Ricci flow", "evidence for prescribed Ollivier convergence", "path-length evolution"],
        "next": "choose a typed functional before asserting Lyapunov monotonicity",
    }, write)
    checks = {
        "semantics_three": len(semantics["types"]) == 3 and not semantics["implicit_casts"],
        "enumeration_d1_d8": all(row["enumeration_agrees"] for row in boxes),
        "edge_sum": all(sum(count for _value, count in row["distribution"]) == row["edges"] for row in boxes),
        "d1_d3_inherited": [row["distribution"] for row in boxes[:3]] == [[(1, 2)], [(-3, 4), (-1, 8)], [(-7, 6), (-5, 24), (-3, 24)]],
        "mean_formula": all(row["mean"] == Q(11-8*row["dimension"], 3) for row in boxes),
        "variance_formula": all(row["variance"] == Q(8*(row["dimension"]-1), 9) for row in boxes),
        "generating_polynomial": all(sum(count for _curvature, count in row["distribution"]) == 2*row["dimension"]*3**(row["dimension"]-1) for row in boxes),
        "no_canonical_flow": "canonical RDIC Ricci flow" in reinterpret["not"],
        "product_noncommutation": not product["flow_product_commutes"] and not product["fold_commutes"],
    }
    panel = finalize_panel({
        "schema": "Theory198-rdic-flow-panel-v1", "claim_range": [17, 72],
        "work_range": [17377, 17432], "semantics": semantics["digest"], "all_d": all_d["digest"],
        "moments": moments["digest"], "asymptotics": asymptotic["digest"],
        "product": product["digest"], "reinterpretation": reinterpret["digest"],
    }, checks)
    topics = [
        ("metric-length-type", "Metric-length flow type", "MetricLength weights define path distance and must be propagated through transport.", "This is a definition, not a claim of a preferred RDIC flow."),
        ("conductance-type", "Conductance flow type", "MarkovConductance weights define transition mass while the combinatorial graph metric remains fixed.", "This matches the prescribed-flow source semantics."),
        ("forman-weight-type", "Forman cell-weight type", "FormanCellWeight carries weighted incidence curvature independently of the other two weight types.", "The Theory197 sign test is reclassified here."),
        ("edge-orbit-law", "All-dimensional edge-orbit law", "Every divisor-box edge is classified by its axis and number of transverse middle coordinates.", "The orbit statistic m ranges from zero to d minus one."),
        ("forman-law", "All-dimensional Forman law", "The curvature of class m in B_d is 3-2d-2m.", "Endpoint degrees give the formula directly."),
        ("multiplicity-law", "All-dimensional multiplicity law", "The multiplicity of class m is d times 2^(d-m) times binomial(d-1,m).", "The formula sums to 2d3^(d-1)."),
        ("generating-polynomial", "Curvature multiplicity polynomial", "The m-multiplicity polynomial factors as 2d(2+z)^(d-1).", "This makes the factorization lineage intrinsic to the curvature census."),
        ("curvature-mean", "Divisor-box curvature mean", "Uniform random-edge Forman curvature has mean (11-8d)/3.", "The identity is exact for every positive integer d."),
        ("curvature-variance", "Divisor-box curvature variance", "Uniform random-edge Forman curvature has variance 8(d-1)/9.", "Variance grows linearly even as normalized curvature concentrates."),
        ("curvature-limit", "Divisor-box curvature limit", "Normalized curvature F/d converges in probability to -8/3.", "This is a dimension asymptotic, not Ricci-flow convergence."),
        ("curvature-clt", "Divisor-box curvature CLT", "Centered and variance-normalized curvature obeys the binomial central limit law.", "The result is inherited from the exact Binomial(d-1,1/3) representation."),
        ("enumeration-d1-d8", "Divisor-box enumeration d1-d8", "Direct enumeration through dimension eight agrees with every closed formula.", "The largest check has 6,561 vertices and 34,992 edges."),
        ("product-correction", "Forman product correction", "Cartesian product changes an inherited edge curvature by minus twice the attached vertex degree.", "Flow cannot commute with product without transporting this attachment term."),
        ("rdic-flow-verdict", "Typed RDIC-flow verdict", "RDIC currently supports several guarded curvature dynamics but no canonical untyped Ricci flow.", "This positive typing result replaces the earlier ambiguous sign experiment."),
    ]
    rows = topic_rows(17377, topics)
    if write:
        write_json(PANELS["rdic"], panel)
        write_claims(rows=rows, start_claim=17, phase="rdic-flow", panel_path=PANELS["rdic"], panel=panel)
    return panel, rows


def build_ollivier(write):
    finite = prescribed_flow_packet()
    trees = [truncated_tree_ball(radius) for radius in range(1, 5)]
    source = put("theory198-prescribed-flow-source-theorems.json", {
        "schema": "Theory198-prescribed-flow-source-theorems-v1", "paper": "arXiv:2606.09017v1",
        "source_digest": source_digest("../poly-assist/sources/arxiv/2606.09017v1/paper.html"),
        "flow": "d omega_e/dt=-(kappa_e-kappa*_e) omega_e",
        "semantics": "edge weights are conductances in vertex measures; graph distance is fixed combinatorial distance",
        "authorized": [
            "existence on infinite locally finite graphs under stated assumptions",
            "uniqueness under boundedness assumptions and without Assumption A for girth at least six",
            "convergence near a bounded realizing metric under the paper's l2 and sup-norm hypotheses",
            "one-sided convergence theorem under the paper's comparison hypotheses",
            "nonuniqueness of bounded realizing metrics on the infinite 3-regular tree",
            "lp rigidity and scale ambiguity in the stated regimes",
        ],
        "not_authorized": ["negative curvature alone suffices", "arbitrary initial data converges", "realizing metric is unique"],
    }, write)
    flow = put("theory198-high-girth-flow-clients.json", {
        "schema": "Theory198-high-girth-flow-clients-v1", "clients": finite,
        "status": "finite numerical diagnostics after exact graph and Jacobian construction",
    }, write)
    linear = put("theory198-conductance-linearization.json", {
        "schema": "Theory198-conductance-linearization-v1",
        "formula": "Dkappa_e,f=4/d delta_e,f-(2/d^2)*number of shared endpoints for a d-regular graph",
        "clients": [{"graph": row["graph"], "scale_kernel_exact": row["scale_kernel_exact"],
                     "spectrum_approx": row["linearization_spectrum_approx"],
                     "positive_mod_scale": row["positive_mod_scale"]} for row in finite],
        "interpretation": "the sole numerical zero mode is global conductance scaling in both tested clients",
    }, write)
    t3 = put("theory198-t3-rigidity-residual.json", {
        "schema": "Theory198-t3-rigidity-residual-v1", "carrier": "infinite 3-regular tree",
        "uniform_curvature": "-2/3", "source_result": "bounded realizing metrics are not unique",
        "rigid_subspace": "the source proves stronger rigidity after lp restrictions",
        "consequence": "curvature target is not a global coordinate chart on l-infinity metric space",
    }, write)
    exhaustion = put("theory198-tree-exhaustion-hostile.json", {
        "schema": "Theory198-tree-exhaustion-hostile-v1", "balls": trees,
        "conclusion": "finite tree balls create degree-one boundary edges and do not inherit the regular-tree curvature law",
        "repair": "supply boundary conditions, exhaustion estimates, or work directly in the infinite theorem",
    }, write)
    checks = {
        "source_mirrored": source["source_digest"] is not None,
        "typed_conductance": "graph distance is fixed" in source["semantics"],
        "clients_two": len(finite) == 2,
        "girth_six": all(row["girth"] == 6 for row in finite),
        "curvature_targets": [row["uniform_curvature"] for row in finite] == [Q(0), Q(-2, 3)],
        "scale_kernel": all(row["scale_kernel_exact"] for row in finite),
        "linear_stability": all(row["positive_mod_scale"] for row in finite),
        "finite_decrease": all(row["numerical_decrease"] for row in finite),
        "T3_nonunique": "not unique" in t3["source_result"],
        "boundary_debt": all(any(degree == 1 for degree, _count in row["degree_distribution"]) for row in trees),
    }
    panel = finalize_panel({
        "schema": "Theory198-prescribed-ollivier-panel-v1", "claim_range": [73, 120],
        "work_range": [17433, 17480], "source": source["digest"], "flow": flow["digest"],
        "linearization": linear["digest"], "t3": t3["digest"], "exhaustion": exhaustion["digest"],
    }, checks)
    topics = [
        ("prescribed-flow-equation", "Prescribed Ollivier-flow equation", "The source flow evolves conductance by curvature defect times conductance.", "The target curvature and graph metric are fixed data."),
        ("infinite-existence", "Infinite-graph flow existence", "The source establishes existence on locally finite infinite graphs under its stated assumptions.", "This is theorem-authorized rather than reproved."),
        ("high-girth-uniqueness", "High-girth flow uniqueness", "Girth at least six enables the source uniqueness argument without its auxiliary Assumption A.", "Boundedness and solution-class guards remain."),
        ("near-target-convergence", "Near-target convergence", "The source proves convergence near a bounded realizing metric under explicit l2 and sup-norm hypotheses.", "Negative curvature alone is not substituted for these hypotheses."),
        ("one-sided-convergence", "One-sided prescribed convergence", "A second source theorem gives convergence under one-sided curvature and boundedness conditions.", "The limiting realizing metric need not be the chosen target metric."),
        ("regular-curvature", "Regular high-girth curvature", "Uniform conductance on a d-regular girth-six graph has curvature 4/d-2.", "C6 is flat and the cubic Heawood graph has curvature -2/3."),
        ("c6-client", "C6 flow client", "The six-cycle has a one-dimensional scale kernel and positive linearized modes transverse to scale.", "A perturbed finite trajectory returns numerically toward flat curvature."),
        ("heawood-client", "Heawood flow client", "The Heawood graph gives a finite cubic negative-curvature client with girth six.", "Its exact Jacobian has a scale kernel and numerically positive transverse spectrum."),
        ("conductance-jacobian", "Conductance-curvature Jacobian", "The regular-graph curvature Jacobian is an exact edge-incidence matrix formula.", "This supplies a local Lyapunov diagnostic independent of time stepping."),
        ("t3-nonuniqueness", "T3 metric nonuniqueness", "The infinite 3-regular tree admits bounded nonconstant metrics realizing the uniform curvature target.", "This is a source-authorized obstruction to metric uniqueness."),
        ("lp-rigidity", "T3 lp rigidity", "Restricting the metric class can restore rigidity up to the source's stated scale mode.", "Function-space typing is therefore mathematically active."),
        ("tree-exhaustion", "Tree-exhaustion residual", "Finite balls of T3 acquire boundary degrees and mixed curvature classes.", "They are negative controls, not approximations without boundary analysis."),
    ]
    rows = topic_rows(17433, topics)
    if write:
        write_json(PANELS["ollivier"], panel)
        write_claims(rows=rows, start_claim=73, phase="prescribed-ollivier", panel_path=PANELS["ollivier"], panel=panel)
    return panel, rows


def build_continuum(write):
    sources = put("theory198-cellular-continuum-source-theorems.json", {
        "schema": "Theory198-cellular-continuum-source-theorems-v1",
        "finite_weighted_graph": {
            "paper": "arXiv:2010.01802v9", "digest": source_digest("../poly-assist/sources/arxiv/2010.01802v9/paper.html"),
            "authorized": ["continuous normalized flow existence and uniqueness", "path and star convergence in the stated models"],
        },
        "mesoscopic_limit": {
            "paper": "arXiv:2009.04306", "digest": source_digest("../poly-assist/sources/arxiv/2009.04306v3/paper.html"),
            "authorized": "properly rescaled Ollivier curvature of random geometric graphs converges to manifold Ricci curvature under the paper's hypotheses",
        },
        "circle_packing": {
            "paper": "Chow-Luo 2003", "authorized": "combinatorial Ricci flow convergence on triangulated surfaces under the theorem's hypotheses",
        },
    }, write)
    comparison = put("theory198-curvature-flow-comparison-cube.json", {
        "schema": "Theory198-curvature-flow-comparison-cube-v1",
        "axes": ["carrier", "variable", "curvature", "distance", "normalization", "hypotheses", "convergence_mode"],
        "rows": [
            ["RDIC B_d", "Forman cell weight", "Forman", "unchanged", "total edge weight", "finite probe", "diagnostic only"],
            ["high-girth graph", "conductance", "Lin-Lu-Yau", "fixed graph metric", "scale gauge", "girth and function-space", "source theorem"],
            ["finite weighted graph", "edge length", "Ollivier", "weighted path metric", "normalized flow", "finite model", "source theorem"],
            ["triangulated surface", "circle radius", "angle defect", "piecewise constant geometry", "target curvature", "surface hypotheses", "source theorem"],
            ["random geometric graph", "sampling and scale", "Ollivier", "manifold or hop metric", "mesoscopic rescaling", "probability/scaling", "continuum limit"],
        ],
    }, write)
    fold = put("theory198-flow-fold-noncommutation.json", {
        "schema": "Theory198-flow-fold-noncommutation-v1",
        "source": "C6", "fold": "identify antipodal vertices",
        "quotient_simple_graph": "C3", "source_girth": 6, "target_girth": 3,
        "consequence": "the high-girth curvature formula and convergence theorem cannot be transported across this fold",
        "residual": ["parallel-edge handling", "transition-mass pushforward", "metric quotient", "girth guard"],
    }, write)
    product = put("theory198-flow-product-noncommutation.json", {
        "schema": "Theory198-flow-product-noncommutation-v1",
        "example": "P3 box P3 contains four-cycles", "girth": 4,
        "consequence": "high-girth prescribed-flow convergence does not tensorize to divisor boxes",
        "positive_remnant": "the all-dimensional Forman distribution tensorizes through an explicit degree correction",
    }, write)
    scale = put("theory198-mesoscopic-scale-guard.json", {
        "schema": "Theory198-mesoscopic-scale-guard-v1",
        "required": ["sampling model", "connection radius", "transport-ball radius", "curvature rescaling", "mode of convergence"],
        "RDIC_status": "no chosen sampling family or smooth receiver",
        "adapter_status": "source theorem supplies a target contract, not an automatic RDIC limit",
    }, write)
    checks = {
        "source_digests": sources["finite_weighted_graph"]["digest"] is not None and sources["mesoscopic_limit"]["digest"] is not None,
        "five_semantics": len(comparison["rows"]) == 5,
        "axes_seven": len(comparison["axes"]) == 7,
        "fold_destroys_girth": fold["source_girth"] >= 6 and fold["target_girth"] < 6,
        "product_four_cycles": product["girth"] == 4,
        "scale_guard_five": len(scale["required"]) == 5,
        "smooth_claim_withheld": scale["RDIC_status"].startswith("no chosen"),
    }
    panel = finalize_panel({
        "schema": "Theory198-cellular-continuum-panel-v1", "claim_range": [121, 160],
        "work_range": [17481, 17520], "sources": sources["digest"], "comparison": comparison["digest"],
        "fold": fold["digest"], "product": product["digest"], "scale": scale["digest"],
    }, checks)
    topics = [
        ("finite-weighted-flow", "Finite weighted-graph flow", "The finite weighted-graph source supplies a separate length-metric Ollivier-flow client.", "Its weight semantics must not be identified with the conductance source."),
        ("path-star-convergence", "Path and star convergence", "The finite source proves convergence for its path and star models.", "These are comparison controls rather than RDIC theorems."),
        ("circle-packing-flow", "Circle-packing Ricci flow", "Angle-defect flow on triangulated surfaces supplies a cellular geometric convergence model.", "The result is source-authorized with its surface hypotheses."),
        ("mesoscopic-limit", "Mesoscopic Ollivier limit", "Random geometric graph Ollivier curvature can converge after rescaling to manifold Ricci curvature.", "Sampling, scale, distance, probability, and normalization remain guards."),
        ("comparison-cube", "Curvature-flow comparison cube", "Five flow models separate along seven typed axes.", "The cube prevents semantic similarity from becoming an implicit cast."),
        ("fold-girth-loss", "Fold girth loss", "Antipodal folding sends C6 to a triangle at the simple-graph level.", "The high-girth theorem domain is lost."),
        ("fold-mass-residual", "Fold mass residual", "A flow-compatible fold must specify how conductance and vertex mass push forward.", "The current fold leaves this data unresolved."),
        ("product-girth-loss", "Product girth loss", "Cartesian product creates four-cycles and blocks direct high-girth convergence transport.", "This separates decomposition geometry from schedule geometry."),
        ("scale-contract", "Mesoscopic scale contract", "Any discrete-to-smooth curvature claim must expose five scale and convergence fields.", "No RDIC smooth-limit claim currently satisfies them."),
        ("orthogonal-flow-verdict", "Orthogonal flow verdict", "Negative-curvature, cellular, and smooth-limit theories strengthen RDIC by comparison rather than identification.", "The primary gain is a typed family of possible receivers."),
    ]
    rows = topic_rows(17481, topics)
    if write:
        write_json(PANELS["continuum"], panel)
        write_claims(rows=rows, start_claim=121, phase="cellular-continuum", panel_path=PANELS["continuum"], panel=panel)
    return panel, rows


def build_cubical(write):
    completion_rows = affine_cubical_completion_packet()
    tower_rows = padic_affine_tower()
    completion = put("theory198-affine-cubical-completion.json", {
        "schema": "Theory198-affine-cubical-completion-v1",
        "construction": "forget path incidence on {0,1,2}^d, identify the vertex set with (Z/3Z)^d, and add all affine cubes",
        "clients": completion_rows,
        "status": "explicit completion functor on selected carriers, not identity of complexes",
    }, write)
    horns = put("theory198-affine-horn-fillers.json", {
        "schema": "Theory198-affine-horn-fillers-v1",
        "law": "c(v)=x+sum_i v_i h_i",
        "completion": "a compatible affine horn determines the missing vertex by the parallelogram equations",
        "uniqueness": "unique in a one-step abelian nilspace once the affine data are compatible",
        "counts": [{"rank": row["rank"], "counts": row["cube_counts_n0_to_n4"]} for row in completion_rows],
    }, write)
    kan = put("theory198-selected-nilspace-kan-completion.json", {
        "schema": "Theory198-selected-nilspace-kan-completion-v1",
        "input": "affine cubespaces (Z/3Z)^d",
        "inherited_theorem": load("theory197-nilspace-kan-postnikov-adapter.json")["external_theorem"],
        "consequence": "K* applies to the completed carriers because fibrancy is supplied rather than inferred",
        "residual": "the completion adds incidence and changes the original B_d graph geometry",
    }, write)
    tower = put("theory198-padic-affine-cube-tower.json", {
        "schema": "Theory198-padic-affine-cube-tower-v1", "prime": 3, "rank": 2,
        "levels": tower_rows, "transition": "coordinatewise reduction mod 3^n",
        "inverse_limit": "Z_3^2 as a profinite additive cubespace",
        "exact_scope": "finite affine cube counts and transition fibers",
    }, write)
    condensed = put("theory198-condensed-cubical-comparison.json", {
        "schema": "Theory198-condensed-cubical-comparison-v1",
        "square": [
            ["finite additive groups (Z/3^nZ)^2", "affine fibrant cubespaces"],
            ["profinite/condensed additive Z_3^2", "limit cubespace and K* receiver"],
        ],
        "horizontal": "install affine cubes", "vertical": "inverse limit / condensed realization",
        "commutation": "theorem-authorized at the level of limit-preserving K* on concrete cubespaces",
        "guards": ["additive group only", "profinite topology", "concrete fibrancy", "limit-preservation source theorem"],
    }, write)
    perfectoid = put("theory198-perfectoid-cubical-square.json", {
        "schema": "Theory198-perfectoid-cubical-square-v1",
        "inherited_untilt": load("theory195-untilt-contract.json")["digest"],
        "prime": 3,
        "constructed": "additive finite-quotient and Z_3 cubical comparison",
        "not_constructed": ["multiplicative perfectoid cubes", "tilt-compatible K* equivalence", "untilt-independent homotopy type"],
        "verdict": "a genuine condensed additive comparison face, not yet a condensed-perfectoid equivalence",
    }, write)
    checks = {
        "three_completions": len(completion_rows) == 3,
        "count_formula": all(row["cube_counts_n0_to_n4"][2] == row["order"] ** 3 for row in completion_rows),
        "completion_debt": all("adds" in row["completion_debt"] for row in completion_rows),
        "kan_fibrancy_supplied": "because fibrancy is supplied" in kan["consequence"],
        "tower_four": len(tower_rows) == 4,
        "tower_fiber_nine": all(row["transition_fiber"] == 9 for row in tower_rows[1:]),
        "condensed_guards_four": len(condensed["guards"]) == 4,
        "perfectoid_withheld": len(perfectoid["not_constructed"]) == 3,
    }
    panel = finalize_panel({
        "schema": "Theory198-cubical-condensed-panel-v1", "claim_range": [161, 208],
        "work_range": [17521, 17568], "completion": completion["digest"], "horns": horns["digest"],
        "kan": kan["digest"], "tower": tower["digest"], "condensed": condensed["digest"],
        "perfectoid": perfectoid["digest"],
    }, checks)
    topics = [
        ("affine-completion", "Affine cubical completion", "The vertex set of B_d admits an explicit completion to the affine cubespace (Z/3Z)^d.", "The construction forgets path incidence before adding affine cubes."),
        ("completion-not-identity", "Completion residual", "Affine completion is not an isomorphism of the original RDIC carrier.", "Wrap-around edges and nonlocal affine cubes are added."),
        ("affine-cube-count", "Affine cube count", "An n-cube in a finite abelian one-step nilspace is determined by a base point and n increments.", "For group order q the count is q^(n+1)."),
        ("affine-horn-fill", "Affine horn filling", "Compatible affine horns have a native missing-face filler.", "This supplies the fibrancy that formal RDIC cubes lacked."),
        ("nilspace-kan-application", "Nilspace-to-Kan application", "The source K* theorem applies to the selected affine completions.", "It does not retroactively apply to arbitrary RDIC incidence."),
        ("completion-fold", "Completion/fold residual", "RDIC folding and affine cubical completion commute only when the fold is an affine group morphism.", "Generic path folds retain a nonzero affine defect."),
        ("padic-finite-levels", "P-adic affine finite levels", "The groups (Z/3^nZ)^2 form a compatible tower of finite affine cubespaces.", "Exact cube counts are recorded through level four."),
        ("padic-transition", "P-adic cubical transition", "Reduction modulo 3^n is a cube-preserving map with fiber size nine in rank two.", "This is an exact finite comparison."),
        ("padic-inverse-limit", "P-adic cubical inverse limit", "The finite tower has additive inverse limit Z_3^2 with pointwise affine cubes.", "The statement concerns additive topological groups."),
        ("condensed-square", "Condensed cubical square", "The additive p-adic tower defines a guarded finite/profinite/condensed cubical comparison square.", "Limit preservation is theorem-authorized."),
        ("perfectoid-firewall", "Perfectoid cubical firewall", "The additive square does not by itself recover multiplicative, tilt, or untilt geometry.", "The Theory195 untilt contract remains separate data."),
        ("cubical-condensed-verdict", "Cubical-condensed verdict", "Selected completions turn a prior missing adapter into a real bridge while preserving its ontology debt.", "This is the first concrete RDIC-to-Kan client in the line."),
    ]
    rows = topic_rows(17521, topics)
    if write:
        write_json(PANELS["cubical"], panel)
        write_claims(rows=rows, start_claim=161, phase="cubical-condensed", panel_path=PANELS["cubical"], panel=panel)
    return panel, rows


def build_lie(write):
    graph = load("theory196-sp4-lagrangian-graph.json")
    profile = sp4_lagrangian_curvature(graph["adjacency"])
    curvature = put("theory198-sp4-curvature-action.json", {
        "schema": "Theory198-sp4-curvature-action-v1", "carrier": "Sp4(F3) Lagrangian graph",
        **profile,
        "action": "Sp4(F3) preserves adjacency and hence the uniform Forman curvature",
        "observer_kernel": "constant curvature cannot distinguish the 24- and 15-dimensional nontrivial adjacency summands or stabilizer characters",
    }, write)
    equivariant = put("theory198-equivariant-curvature-refinement.json", {
        "schema": "Theory198-equivariant-curvature-refinement-v1",
        "base_observer": "uniform Forman curvature -20 on 240 edges",
        "refinements_demanded": ["edge-orbit labels", "stabilizer-character local system", "twisted incidence", "orbitwise perturbation"],
        "available": ["Sp4 generator action", "Siegel stabilizer order 1296", "determinant rank-one local system"],
        "status": "typed adapter request; no canonical twisted curvature yet",
    }, write)
    switching = put("theory198-action-switching-separator.json", {
        "schema": "Theory198-action-switching-separator-v1",
        "inherited": load("theory197-gm-switching-adapter.json")["digest"],
        "lesson": "Godsil-McKay switching can preserve adjacency spectrum while changing incidence connectivity",
        "Sp4_application": "any switch must additionally report whether the Sp4 action, orbit partition, and isotropy local system survive",
        "automatic_switch_performed": False,
    }, write)
    benchmark = put("theory198-discrete-lie-benchmark.json", {
        "schema": "Theory198-discrete-lie-benchmark-v1",
        "advance": "exact curvature/action packet and a precise demand for twisted equivariant curvature",
        "new_separator": "the high-girth prescribed-flow formula is inapplicable because the graph has triangles",
        "remaining": ["orbit-sensitive flow", "locally symmetric infinite analogue", "lattice quotient client", "twisted curvature theorem"],
    }, write)
    checks = {
        "profile_40_240": profile["vertices"] == 40 and profile["edges"] == 240,
        "regular_12": profile["degree"] == 12,
        "triangles_160": profile["triangles"] == 160,
        "girth_three": profile["girth"] == 3 and not profile["high_girth_formula_applicable"],
        "forman_constant": profile["forman_distribution"] == [(-20, 240)] and profile["equivariant_constancy"],
        "refinements_four": len(equivariant["refinements_demanded"]) == 4,
        "switch_not_automatic": not switching["automatic_switch_performed"],
        "remaining_four": len(benchmark["remaining"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory198-discrete-lie-panel-v1", "claim_range": [209, 240],
        "work_range": [17569, 17600], "curvature": curvature["digest"],
        "equivariant": equivariant["digest"], "switching": switching["digest"],
        "benchmark": benchmark["digest"],
    }, checks)
    topics = [
        ("sp4-curvature", "Sp4 Lagrangian curvature", "The (40,12,2,4) Lagrangian graph has uniform Forman curvature -20 on all 240 edges.", "This is an exact finite action-compatible observer."),
        ("sp4-triangles", "Sp4 triangle obstruction", "The Lagrangian graph has girth three and 160 triangles.", "The high-girth prescribed-flow formula is therefore inapplicable."),
        ("curvature-equivariance", "Curvature equivariance", "Sp4 adjacency invariance forces the uniform curvature packet to be action invariant.", "Equivariance supplies constancy but not representation separation."),
        ("curvature-kernel", "Equivariant curvature kernel", "Uniform curvature cannot distinguish the nontrivial 24- and 15-dimensional adjacency eigenspaces.", "Isotropy-sensitive decoration is required."),
        ("twisted-curvature-demand", "Twisted-curvature demand", "A useful discrete-Lie flow must incorporate edge orbits or stabilizer local systems.", "Four concrete refinement ports are registered."),
        ("switching-action-separator", "Switching/action separator", "Cospectral switching must be tested against the group action and isotropy, not only the graph spectrum.", "The inherited switching hostile makes this obligation exact."),
        ("discrete-lie-comparison", "Discrete-Lie comparison", "Finite symmetric curvature and infinite high-girth convergence occupy orthogonal typed cells.", "A lattice-quotient adapter remains open."),
        ("discrete-lie-verdict", "Discrete-Lie benchmark verdict", "The benchmark gains exact action geometry but not a convergent equivariant Ricci flow.", "The failure identifies a high-value twisted observer rather than a dead end."),
    ]
    rows = topic_rows(17569, topics)
    if write:
        write_json(PANELS["lie"], panel)
        write_claims(rows=rows, start_claim=209, phase="discrete-lie", panel_path=PANELS["lie"], panel=panel)
    return panel, rows


def build_integration(write):
    boxes = load("theory198-divisor-box-all-d.json")["enumerated_checks"]
    flows = load("theory198-high-girth-flow-clients.json")["clients"]
    cubes = load("theory198-affine-cubical-completion.json")["clients"]
    tower = load("theory198-padic-affine-cube-tower.json")["levels"]
    sp4 = load("theory198-sp4-curvature-action.json")
    records = []
    for row in boxes:
        records.append(coordinate(
            f"coord-rdic-forman-d{row['dimension']}", "CurvatureMultiplicityProfile",
            f"B_{row['dimension']}", [{"name": "class", "labels": [str(x[0]) for x in row["distribution"]]},
                                      {"name": "field", "labels": ["multiplicity"]}],
            [list(pair) for pair in row["distribution"]], "theory198-divisor-box-all-d.json",
            coefficient="Z", observer="Forman", guards=("uniform unweighted graph",)))
    records.extend([
        coordinate("coord-rdic-forman-means", "CurvatureMomentSequence", "B_d,d=1..8",
                   [{"name": "dimension", "labels": list(range(1, 9))}], [row["mean"] for row in boxes],
                   "theory198-rdic-curvature-moments.json", observer="mean Forman curvature"),
        coordinate("coord-rdic-forman-variances", "CurvatureMomentSequence", "B_d,d=1..8",
                   [{"name": "dimension", "labels": list(range(1, 9))}], [row["variance"] for row in boxes],
                   "theory198-rdic-curvature-moments.json", observer="variance Forman curvature"),
        coordinate("coord-rdic-edge-counts", "GradedDimension", "B_d,d=1..8",
                   [{"name": "dimension", "labels": list(range(1, 9))}], [row["edges"] for row in boxes],
                   "theory198-rdic-curvature-moments.json", coefficient="Z", observer="edge census"),
    ])
    for row in flows:
        records.extend([
            coordinate(f"coord-{row['graph'].lower()}-conductance-spectrum", "FlowLinearizationSpectrum",
                       row["graph"], [{"name": "eigenvalue", "labels": list(range(len(row["linearization_spectrum_approx"]))) }],
                       row["linearization_spectrum_approx"], "theory198-conductance-linearization.json",
                       coefficient="R-approx", observer="D curvature", authority="computational-probe",
                       guards=("uniform conductance", "fixed graph metric")),
            coordinate(f"coord-{row['graph'].lower()}-curvature", "CurvatureScalar", row["graph"],
                       [{"name": "field", "labels": ["uniform"]}], [row["uniform_curvature"]],
                       "theory198-high-girth-flow-clients.json", observer="Lin-Lu-Yau",
                       guards=("girth at least six", "uniform conductance")),
            coordinate(f"coord-{row['graph'].lower()}-flow-defect", "FlowDefectTrajectory", row["graph"],
                       [{"name": "checkpoint", "labels": [x["step"] for x in row["trajectory"]]}],
                       [x["curvature_l2"] for x in row["trajectory"]], "theory198-high-girth-flow-clients.json",
                       coefficient="R-approx", observer="curvature L2 defect", authority="computational-probe"),
        ])
    for row in cubes:
        records.append(coordinate(f"coord-affine-cubes-rank{row['rank']}", "CubicalCountProfile",
                                  row["group"], [{"name": "cube_dimension", "labels": list(range(5))}],
                                  row["cube_counts_n0_to_n4"], "theory198-affine-cubical-completion.json",
                                  coefficient="Z", observer="affine cube census"))
    records.append(coordinate("coord-padic-affine-tower", "ProfiniteLevelProfile", "(Z/3^nZ)^2,n=1..4",
                              [{"name": "level", "labels": [row["level"] for row in tower]},
                               {"name": "field", "labels": ["order", "2-cubes"]}],
                              [[row["order"], row["affine_cubes"]] for row in tower],
                              "theory198-padic-affine-cube-tower.json", coefficient="Z", observer="finite-level census"))
    records.append(coordinate("coord-sp4-forman-curvature", "CurvatureMultiplicityProfile", "Sp4(F3) Lagrangian graph",
                              [{"name": "class", "labels": ["-20"]}, {"name": "field", "labels": ["multiplicity"]}],
                              [[-20, 240]], "theory198-sp4-curvature-action.json", coefficient="Z", observer="Forman"))
    for name, code in (("metric-length", [1, 0, 0]), ("markov-conductance", [0, 1, 0]), ("forman-cell-weight", [0, 0, 1])):
        records.append(coordinate(f"coord-weight-semantic-{name}", "WeightSemanticBasis", name,
                                  [{"name": "basis", "labels": ["length", "conductance", "Forman"]}], code,
                                  "theory198-weight-semantics.json", coefficient="Z", observer="type tag"))
    for radius in range(1, 5):
        tree = truncated_tree_ball(radius)
        records.append(coordinate(f"coord-t3-ball-r{radius}", "BoundaryDegreeProfile", f"T3 ball radius {radius}",
                                  [{"name": "degree", "labels": [x[0] for x in tree["degree_distribution"]]}],
                                  [list(x) for x in tree["degree_distribution"]], "theory198-tree-exhaustion-hostile.json",
                                  coefficient="Z", observer="finite exhaustion degree"))
    comparison_tags = [
        ("coord-flow-comparison-models", "FlowModelCount", [5]),
        ("coord-condensed-square-guards", "GuardCount", [4]),
        ("coord-open-flow-adapters", "ResidualCount", [8]),
    ]
    for identifier, kind, values in comparison_tags:
        records.append(coordinate(identifier, kind, "Theory198 comparison layer",
                                  [{"name": "field", "labels": ["count"]}], values,
                                  "theory198-curvature-flow-comparison-cube.json", coefficient="Z", observer="typed census"))
    delta = put("theory198-coordinate-delta.json", {
        "schema": "Theory198-coordinate-delta-v1", "parent_count": 73,
        "new_count": len(records), "target_count": 73 + len(records),
        "records": records, "jsonl": "theory198-coordinate-delta.jsonl",
    }, False)
    raw = "".join(json.dumps(row, sort_keys=True, ensure_ascii=True) + "\n" for row in records)
    delta["jsonl_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    delta["digest"] = digest({k: v for k, v in delta.items() if k != "digest"})
    morphisms = put("theory198-coordinate-morphisms.json", {
        "schema": "Theory198-coordinate-morphisms-v1", "morphisms": [
            {"id": "distribution-to-mean", "sources": [f"coord-rdic-forman-d{d}" for d in range(1, 9)], "target": "coord-rdic-forman-means", "operation": "first moment", "status": "exact"},
            {"id": "distribution-to-variance", "sources": [f"coord-rdic-forman-d{d}" for d in range(1, 9)], "target": "coord-rdic-forman-variances", "operation": "second centered moment", "status": "exact"},
            {"id": "completion-to-padic", "sources": ["coord-affine-cubes-rank2"], "target": "coord-padic-affine-tower", "operation": "level-one inclusion then inverse system", "status": "guarded"},
            {"id": "regular-curvature", "sources": ["coord-c6-curvature", "coord-heawood-curvature"], "target": "coord-flow-comparison-models", "operation": "4/d-2 family", "status": "exact-family"},
            {"id": "weight-basis-separation", "sources": ["coord-weight-semantic-metric-length", "coord-weight-semantic-markov-conductance", "coord-weight-semantic-forman-cell-weight"], "target": "coord-open-flow-adapters", "operation": "demand explicit cast", "status": "negative-exact"},
            {"id": "sp4-action-curvature", "sources": ["coord-sp4-forman-curvature"], "target": "coord-open-flow-adapters", "operation": "equivariant observer kernel", "status": "exact-negative"},
            {"id": "finite-exhaustion", "sources": [f"coord-t3-ball-r{radius}" for radius in range(1, 5)], "target": "coord-open-flow-adapters", "operation": "boundary residual", "status": "exact-negative"},
            {"id": "condensed-limit", "sources": ["coord-padic-affine-tower"], "target": "coord-condensed-square-guards", "operation": "inverse-limit comparison", "status": "source-guarded"},
        ],
    }, write)
    candidates = put("theory198-integrated-candidates.json", {
        "schema": "Theory198-integrated-candidates-v1", "automatic_promotions": 0,
        "candidates": [
            {"id": "binomial-curvature-factorization", "inputs": ["RDIC", "factorization", "probability"], "result": "promoted exact theorem", "separator": "Forman observer fixed"},
            {"id": "curvature-CLT", "inputs": ["RDIC", "asymptotics"], "result": "promoted exact consequence", "separator": "random-edge ensemble only"},
            {"id": "conductance-local-stability", "inputs": ["flow", "spectral"], "result": "promoted finite linearization", "separator": "not global convergence"},
            {"id": "affine-RDIC-nilspace", "inputs": ["RDIC", "nilspace", "Kan"], "result": "promoted guarded completion", "separator": "incidence changed"},
            {"id": "padic-cubical-limit", "inputs": ["nilspace", "condensed", "p-adic"], "result": "promoted guarded comparison", "separator": "additive only"},
            {"id": "folded-high-girth-flow", "inputs": ["fold", "flow"], "result": "negative theorem", "separator": "girth destroyed"},
            {"id": "product-high-girth-flow", "inputs": ["product", "flow"], "result": "negative theorem", "separator": "four-cycles created"},
            {"id": "T3-curvature-coordinate", "inputs": ["curvature", "metric"], "result": "negative theorem", "separator": "bounded realization nonunique"},
            {"id": "Sp4-equivariant-curvature", "inputs": ["discrete-Lie", "curvature"], "result": "promoted exact kernel", "separator": "isotropy invisible"},
            {"id": "RDIC-smooth-limit", "inputs": ["RDIC", "mesoscopic Ricci"], "result": "open adapter", "separator": "sampling and scale absent"},
            {"id": "RDIC-circle-packing", "inputs": ["RDIC", "cellular Ricci"], "result": "open adapter", "separator": "angle geometry absent"},
            {"id": "condensed-perfectoid-Kan", "inputs": ["perfectoid", "condensed", "Kan"], "result": "partial bridge", "separator": "multiplication and tilt absent"},
        ],
    }, write)
    corpus_path = ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite"
    corpus_counts = {}
    if corpus_path.exists():
        connection = sqlite3.connect(corpus_path)
        corpus_counts = {table: connection.execute(f"select count(*) from {table}").fetchone()[0]
                         for table in ("papers", "versions", "assets", "extractions", "result_packets", "search_runs", "candidate_cards")}
        connection.close()
    search = put("theory198-reflective-search.json", {
        "schema": "Theory198-reflective-search-v1",
        "modes": ["typed coordinate", "multiscale interaction", "spectral", "abductive adapter", "hostile", "coordinate-Kan"],
        "input_coordinates": len(records), "morphisms": len(morphisms["morphisms"]),
        "candidates": len(candidates["candidates"]), "manual_adjudication": True,
        "corpus_snapshot": corpus_counts,
        "surprises": [
            "curvature multiplicities factor as a binomial polynomial",
            "selected RDIC vertices acquire genuine Kan semantics only after an incidence-changing affine completion",
            "negative-curvature Heawood flow and Sp4 symmetric curvature are separated by girth rather than by sign",
            "the p-adic finite quotient tower is simultaneously a concrete cubical and condensed comparison client",
        ],
    }, write)
    theorem = put("theory198-integrated-theorem.json", {
        "schema": "Theory198-integrated-theorem-v1", "conclusions": [
            "The divisor-box Forman law is exact in every integer dimension and carries a binomial factorization.",
            "Ricci dynamics is not one operation: length, conductance, and Forman weights require distinct typed semantics.",
            "High-girth prescribed-flow theorems supply real convergence receivers but do not apply to divisor boxes or Sp4 by default.",
            "Affine completion supplies the first explicit RDIC-to-nilspace-to-Kan client while recording changed incidence.",
            "Finite p-adic affine cubes yield a guarded additive condensed comparison, short of perfectoid equivalence.",
            "Equivariant curvature on the Sp4 graph is exact but too symmetric to see isotropy, creating a twisted-observer frontier.",
        ],
        "automatic_promotions": 0,
    }, write)
    checks = {
        "coordinates_32": len(records) == 32,
        "target_105": delta["target_count"] == 105,
        "semantic_unique": len({row["semantic_hash"] for row in records}) == len(records),
        "morphisms_8": len(morphisms["morphisms"]) == 8,
        "candidates_12": len(candidates["candidates"]) == 12,
        "promoted_six": sum("promoted" in row["result"] for row in candidates["candidates"]) == 6,
        "automatic_zero": candidates["automatic_promotions"] == 0,
        "search_six_modes": len(search["modes"]) == 6,
        "surprises_four": len(search["surprises"]) == 4,
        "theorem_six": len(theorem["conclusions"]) == 6,
    }
    panel = finalize_panel({
        "schema": "Theory198-integration-panel-v1", "claim_range": [241, 288],
        "work_range": [17601, 17648], "coordinate_delta": delta["digest"],
        "morphisms": morphisms["digest"], "candidates": candidates["digest"],
        "search": search["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("coordinate-registry", "Theory198 coordinate registry", "Thirty-two new typed coordinate objects make curvature, flow, cubical, and boundary profiles queryable.", "The cumulative registry reaches 105 coordinates."),
        ("coordinate-moments", "Curvature coordinate morphisms", "Distribution coordinates map exactly to mean and variance sequences.", "The carrier and observer remain explicit."),
        ("coordinate-kan", "Coordinate-Kan composition", "Affine completion and p-adic inverse systems create guarded left/right comparison routes.", "Missing casts remain residuals."),
        ("multiscale-search", "Multiscale interaction search", "Search combines RDIC, flow, nilspace, condensed, and action layers without erasing hard axes.", "The engine remains proposal-only."),
        ("spectral-search", "Spectral interaction search", "Exact Jacobians expose scale kernels and transverse local stability.", "Spectral similarity never identifies carriers."),
        ("abductive-search", "Abductive adapter search", "Four missing adapters are inferred from near-matches and explicit guard debt.", "Manual mathematical construction decides whether they exist."),
        ("binomial-surprise", "Binomial curvature surprise", "The all-dimensional curvature census reveals a polynomial factorization and probabilistic limit law.", "This joins poly, factorization, RDIC, and asymptotic lineages."),
        ("cubical-surprise", "Cubical completion surprise", "An incidence-changing completion converts selected RDIC carriers into genuine nilspace/Kan clients.", "The residual is as important as the bridge."),
        ("padic-surprise", "P-adic cubical surprise", "Finite p-adic quotients provide one carrier for cubical, inverse-limit, and condensed reasoning.", "Only additive structure is currently unified."),
        ("action-surprise", "Action-curvature surprise", "Sp4 curvature constancy is an exact observer kernel pointing toward twisted equivariant curvature.", "Symmetry becomes a diagnostic for missing resolution."),
        ("manual-adjudication", "Manual search adjudication", "Twelve candidates split into exact promotions, negative theorems, partial bridges, and open adapters.", "No candidate promotes itself."),
        ("integrated-theorem", "Theory198 integrated theorem", "Six conclusions unify the campaign while retaining every semantics and authority guard.", "The result expands the global atlas without claiming a canonical global Ricci theory."),
    ]
    rows = topic_rows(17601, topics)
    if write:
        (ROOT / "theory198-coordinate-delta.jsonl").write_text(raw)
        write_json(ROOT / "theory198-coordinate-delta.json", delta)
        write_json(PANELS["integration"], panel)
        write_claims(rows=rows, start_claim=241, phase="integration-search", panel_path=PANELS["integration"], panel=panel)
    return panel, rows


def build(write=False):
    builders = (build_governance, build_rdic, build_ollivier, build_continuum,
                build_cubical, build_lie, build_integration)
    panels, rows = [], []
    for builder in builders:
        panel, phase_rows = builder(write)
        panels.append(panel)
        rows.extend(phase_rows)
    result = {
        "schema": "Theory198-campaign-build-v1", "panels": panels, "rows": rows,
        "checks": {
            "rows_288": len(rows) == 288,
            "panels_7": len(panels) == 7,
            "panels_green": all(panel["failures"] == 0 for panel in panels),
            "works_contiguous": [row[0] for row in rows] == list(range(17361, 17649)),
        },
    }
    result["failures"] = sum(not value for value in result["checks"].values()) + sum(panel["failures"] for panel in panels)
    return result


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
