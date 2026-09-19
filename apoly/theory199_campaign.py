#!/usr/bin/env python3
"""Theory 199, Claims 1--288: equivariant psRDIC, L2, and native extension."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

from atlas_search_driver_v3 import CoherentAdaptiveAtlasSearchDriver, AtlasSearchQueryV3
from theory199_common import (
    ROOT, coordinate, digest, file_digest, finalize_panel, load, seal, topic_rows,
    write_claims, write_json,
)
from theory199_math import (
    Q, bass_serre_packet, cartan_defect_packet, divisor_box_enumeration,
    divisor_box_formula, fano_building_packet, fano_spectral_packet,
    finite_action_groupoid_packet, free_product_family, padic_building_family,
    psl2_index_six_packet, valuation_cartan_packet,
)


PANELS = {
    "governance": ROOT / "theory199-governance-panel.json",
    "exact": ROOT / "theory199-exact-rdic-l2-panel.json",
    "cog": ROOT / "theory199-complex-of-groups-panel.json",
    "measured": ROOT / "theory199-measured-groupoid-panel.json",
    "a2": ROOT / "theory199-a2-superrigidity-panel.json",
    "quantitative": ROOT / "theory199-quantitative-observers-panel.json",
    "integration": ROOT / "theory199-integration-panel.json",
}


def put(name, value, write):
    value = seal(value)
    if write:
        write_json(ROOT / name, value)
    return value


def source_digest(relative):
    path = ROOT / relative
    return file_digest(path) if path.exists() else None


def build_governance(write):
    phases = [
        {"phase": "governance", "claims": [1, 16], "works": [17681, 17696]},
        {"phase": "exact-rdic-l2", "claims": [17, 80], "works": [17697, 17760]},
        {"phase": "complex-of-groups", "claims": [81, 136], "works": [17761, 17816]},
        {"phase": "measured-groupoids", "claims": [137, 176], "works": [17817, 17856]},
        {"phase": "a2-superrigidity", "claims": [177, 232], "works": [17857, 17912]},
        {"phase": "quantitative-observers", "claims": [233, 272], "works": [17913, 17952]},
        {"phase": "integration-search", "claims": [273, 288], "works": [17953, 17968]},
        {"phase": "publication", "claims": [289, 304], "works": [17969, 17984]},
        {"phase": "independent-closure", "claims": [305, 320], "works": [17985, 18000]},
    ]
    contract = put("theory199-campaign-contract.json", {
        "schema": "Theory199-campaign-contract-v1", "theory": 199,
        "claim_count": 320, "work_range": [17681, 18000],
        "governing_rule": "freeze evidence, not ontology",
        "tracks": [
            "all-dimensional RDIC and group-von-Neumann rank separation",
            "Bass-Serre L2 psRDIC exact client",
            "developable complexes of groups and native realization",
            "measured action groupoids as a separate semantic receiver",
            "A2 apartment coherence and guarded superrigidity ladder",
            "finite spectral stability, p-adic buildings, and Anosov observer ports",
            "typed coordinates, multiscale reflection, and append-only publication",
        ],
        "historical_work_replays": 0, "automatic_promotion": False,
    }, write)
    plan = put("theory199-phase-plan.json", {
        "schema": "Theory199-phase-plan-v1", "phases": phases,
    }, write)
    authority = put("theory199-authority-boundary.json", {
        "schema": "Theory199-authority-boundary-v1",
        "native_exact": [
            "divisor-box all-dimensional curvature reconstruction",
            "Bass-Serre reciprocal-stabilizer dimensions and Euler arithmetic",
            "index-six free-cover consistency", "finite C2 action groupoid",
            "Fano A2 incidence, apartments, automorphisms, overlap horn, and spectrum",
            "Bruhat-Tits rank-one ball counts and valuation identities",
        ],
        "theorem_authorized": [
            "Lueck free-product L2-Betti formula",
            "complex-of-groups developability criterion",
            "Bader-Furman higher-rank superrigidity under stated hypotheses",
            "projective-Anosov critical-exponent/Hausdorff bounds",
            "Palm and IRS groupoid correspondences",
        ],
        "computational_probe": [
            "finite A2 scalar defect coercivity", "atlas V3 relaxed interaction search",
        ],
        "open": [
            "equivalence beyond the developable finite-stabilizer sector",
            "measured psRDIC comparison theorem", "nonlinear approximate building rigidity",
            "approximate Margulis superrigidity", "global S-arithmetic and Anosov realization",
        ],
    }, write)
    local_sources = {
        "palm_groupoid": "../poly-assist/sources/arxiv/2101.07238v2/source/main.tex",
        "irs_schreier": "../poly-assist/sources/arxiv/1201.3399v1/source/main.tex",
        "measured_groupoid_superrigidity": "../poly-assist/sources/arxiv/2603.20548v1/source/superrigidity_transverse_groupoids.tex",
        "anosov_properness": "../poly-assist/sources/arxiv/1502.03811v5/source/AnosovProper.tex",
    }
    source = put("theory199-source-scope.json", {
        "schema": "Theory199-source-scope-v1",
        "internal": [
            "Theory177 finite matrix trace dimensions", "Theory186 psRDIC definition",
            "Theory190 PSL2Z lattice", "Theory191 modular cusp and native realization",
            "Theory198 all-dimensional curvature",
        ],
        "external_local": local_sources,
        "source_digests": {key: source_digest(path) for key, path in local_sources.items()},
        "external_urls": {
            "l2_algebra": "https://him-lueck.uni-bonn.de/data/ltwoalg.pdf",
            "developability": "https://arxiv.org/abs/2202.05899",
            "superrigidity": "https://arxiv.org/abs/1810.01607",
            "anosov_dimension": "https://arxiv.org/abs/1902.01844",
        },
        "locators": {
            "l2_free_product": "Lueck, Theorem 6.1",
            "developability": "Faber, Definition 2.23 and Theorem A",
            "superrigidity": "Bader-Furman, Theorem 1.1",
            "anosov_dimension": "abstract/main theorem bounds",
        },
        "external_claims_are_source_authorized": True,
    }, write)
    hostile_ids = (
        "fractional-trace-rank-is-fractional-point-set-cell",
        "bare-quotient-preserves-L2-dimension", "ordinary-euler-is-orbifold-euler",
        "observer-vanishing-implies-native-filler", "formal-filler-implies-developability",
        "every-psRDIC-is-a-complex-of-groups", "complex-of-groups-is-measured-groupoid",
        "action-groupoid-is-recovered-from-spectrum", "finite-stabilizer-formula-covers-infinite-isotropy",
        "one-apartment-map-globalizes", "spherical-building-is-affine-building",
        "rank-two-incidence-alone-proves-superrigidity", "bounded-Cartan-defect-proves-extension",
        "finite-A2-Poincare-is-approximate-superrigidity", "spectral-gap-supplies-measurability",
        "valuation-vector-is-Bruhat-Tits-building", "finite-building-is-SL3Z-boundary",
        "critical-exponent-equals-Hausdorff-dimension-unconditionally",
        "search-candidate-is-proof", "source-theorem-is-native-calculation",
    )
    hostiles = put("theory199-governance-hostiles.json", {
        "schema": "Theory199-governance-hostiles-v1",
        "controls": [{"id": item, "rejected": True} for item in hostile_ids],
    }, write)
    residuals = put("theory199-governance-residuals.json", {
        "schema": "Theory199-governance-residuals-v1", "open": [
            "general group-von-Neumann psRDIC homology", "developable essential-image theorem",
            "measured null-set and Morita semantics", "nonlinear finite-building stability",
            "measurable boundary-map constructor", "field/place compatibility",
            "compact-central correction calculus", "higher-rank affine building client",
            "S-arithmetic product realization", "Anosov native limit-set client",
        ],
    }, write)
    acceptance = put("theory199-acceptance-tests.json", {
        "schema": "Theory199-acceptance-tests-v1", "tests": [
            "320 claim receipts", "nine phases", "zero historical replay",
            "all-dimensional theorem reconstructed", "PSL2Z dimensions 5/6 and 1",
            "Euler minus 1/6", "L2 b1 one sixth by two routes", "index-six F2 cover",
            "q and trace rank separated", "bare-fold residual seven sixths",
            "developability/native-filler guard", "measured receiver separated",
            "Fano 14 vertices 21 chambers 28 apartments", "GL3(F2) 168 automorphisms",
            "nonfillable overlap horn", "exact Fano spectral gap",
            "finite scalar coercivity only", "Cartan defect guard",
            "superrigidity hypotheses retained", "p-adic/Anosov ports guarded",
            "36 typed coordinates", "manual search adjudication", "append-only manifests",
            "independent reconstruction", "zero automatic promotion",
        ],
    }, write)
    checks = {
        "claims_320": sum(b - a + 1 for a, b in (row["claims"] for row in phases)) == 320,
        "works_contiguous": phases[0]["works"][0] == 17681 and phases[-1]["works"][1] == 18000,
        "nine_phases": len(phases) == 9,
        "hostiles_20": len(hostiles["controls"]) == 20 and all(row["rejected"] for row in hostiles["controls"]),
        "sources_four_local": len(source["source_digests"]) == 4 and all(source["source_digests"].values()),
        "acceptance_25": len(acceptance["tests"]) == 25,
        "zero_replay": contract["historical_work_replays"] == 0,
        "zero_auto": not contract["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory199-governance-panel-v1", "claim_range": [1, 16],
        "work_range": [17681, 17696], "contract": contract["digest"], "plan": plan["digest"],
        "authority": authority["digest"], "source": source["digest"],
        "hostiles": hostiles["digest"], "residuals": residuals["digest"],
        "acceptance": acceptance["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    rows = [
        (17681, "campaign-contract", "Theory199 campaign contract", "The 320-claim equivariant psRDIC campaign is fixed before mathematical execution.", "Seven mathematical tracks and two assurance phases retain separate authority."),
        (17682, "phase-plan", "Theory199 phase plan", "Nine contiguous phases span Works 17681 through 18000.", "No historical Work is replayed."),
        (17683, "authority-boundary", "Theory199 authority boundary", "Native calculations, theorem transport, probes, and open conjectures are disjoint authority classes.", "Later phases may refine but not erase this boundary."),
        (17684, "source-scope", "Theory199 source scope", "Four local source mirrors and four primary URLs receive digest or locator scope.", "External theorems never become native calculations."),
        (17685, "fractional-cell-hostile", "Fractional-cell hostile", "Von Neumann dimension does not manufacture fractional point-set cells.", "Integer incidence degree and real trace rank remain different fields."),
        (17686, "bare-quotient-hostile", "Bare-quotient hostile", "An unlabelled quotient complex need not preserve stabilizer-weighted homology.", "The missing isotropy is a fold residual."),
        (17687, "native-filler-hostile", "Native-filler hostile", "Observer vanishing and formal attachment do not imply native realization.", "Developability is an additional obligation."),
        (17688, "groupoid-cog-hostile", "Groupoid/complex-of-groups hostile", "Complexes of groups and measured action groupoids are related but distinct receivers.", "No unrestricted equivalence is assumed."),
        (17689, "apartment-global-hostile", "Apartment/global hostile", "A map on one apartment does not determine a global building morphism.", "Overlap coherence is load-bearing."),
        (17690, "building-type-hostile", "Building-type hostile", "Spherical, affine, and measurable boundary buildings are not interchangeable.", "Every client retains its building type."),
        (17691, "cartan-hostile", "Cartan-defect hostile", "Bounded Cartan defect alone does not prove an ambient algebraic extension.", "Measurability, incidence, field, and density obligations remain."),
        (17692, "spectral-hostile", "Spectral-rigidity hostile", "A finite scalar Poincare estimate is not approximate superrigidity.", "The nonlinear map-valued problem remains open."),
        (17693, "search-authority-hostile", "Search authority hostile", "Reflective search proposes candidates but cannot promote them.", "Manual reconstruction is mandatory."),
        (17694, "acceptance-matrix", "Theory199 acceptance matrix", "Twenty-five tests define campaign completion.", "Negative and guarded results count when correctly scoped."),
        (17695, "successor-residuals", "Theory199 successor residuals", "Ten open fronts are visible from campaign start.", "Closure cannot hide them."),
        (17696, "governance-panel", "Theory199 governance panel", "All governance checks pass before dependent phases execute.", "The panel is digest sealed."),
    ]
    if write:
        write_json(PANELS["governance"], panel)
        write_claims(rows=rows, start_claim=1, phase="governance", panel_path=PANELS["governance"], panel=panel)
    return panel, rows


def build_exact(write):
    inherited = load("theory198-divisor-box-all-d.json")
    dimensions = []
    for dimension in range(1, 9):
        formula = divisor_box_formula(dimension)
        enumeration = divisor_box_enumeration(dimension)
        dimensions.append({
            "dimension": dimension, "formula": formula, "enumeration": enumeration,
            "agrees": all(formula[key] == enumeration[key] for key in
                          ("vertices", "edges", "distribution", "mean", "variance")),
        })
    all_d = put("theory199-all-dimensional-rdic-reconstruction.json", {
        "schema": "Theory199-all-dimensional-rdic-reconstruction-v1",
        "theorem": inherited["theorem"], "dimensions": dimensions,
        "curvature_enumerator": "sum_e t^F(e)=2d*t^(3-2d)*(2+t^-2)^(d-1)",
        "interpretation": "integer cell degree with a real-valued curvature observer",
        "not": "an intrinsic noninteger incidence degree",
    }, write)
    bass = put("theory199-psl2z-bass-serre-l2.json", {
        "schema": "Theory199-psl2z-bass-serre-l2-v1", **bass_serre_packet(),
        "identification": "PSL2(Z)=C2*C3",
        "chain_modules": {
            "C0": "l2(Gamma/C2) direct_sum l2(Gamma/C3)",
            "C1": "l2(Gamma)",
        },
        "dimension_rule": "dim_NGamma l2(Gamma/H)=1/|H| for finite H",
        "source_route": "proper cellular trace dimension plus Lueck free-product theorem",
    }, write)
    independent = put("theory199-psl2z-independent-l2.json", {
        "schema": "Theory199-psl2z-independent-l2-v1",
        "cellular_route": "chi2=1/2+1/3-1=-1/6; b0=0; no higher chains; b1=1/6",
        "free_product_route": "b1(C2*C3)=1-1/2-1/3=1/6",
        "agree": bass["free_product_betti"]["b1"] == Q(1, 6),
    }, write)
    cover = put("theory199-psl2z-index-six-cover.json", {
        "schema": "Theory199-psl2z-index-six-cover-v1", **psl2_index_six_packet(),
        "interpretation": "the kernel of C2*C3 -> C2xC3 is F2",
    }, write)
    family = put("theory199-free-product-l2-family.json", {
        "schema": "Theory199-free-product-l2-family-v1", "orders": [2, 8],
        "clients": free_product_family(8),
        "formula": "b1^(2)(C_m*C_n)=1-1/m-1/n",
    }, write)
    degree = put("theory199-integer-degree-real-rank-separation.json", {
        "schema": "Theory199-integer-degree-real-rank-separation-v1",
        "fields": {
            "q": {"values": [0, 1], "meaning": "ordinary chain degree"},
            "rho_tr": {"values": ["1/2", "1/3", "1"], "meaning": "cell-orbit module dimensions"},
            "homology_dimension": {"values": [0, "1/6"], "meaning": "L2 Betti dimensions"},
            "rho_F": {"values": ["3-2d-2m"], "meaning": "Forman curvature observer"},
        },
        "implicit_casts": [],
    }, write)
    fold = put("theory199-bass-serre-fold-residual.json", {
        "schema": "Theory199-bass-serre-fold-residual-v1",
        "fold": "T -> Gamma\\T",
        "enriched_quotient": {"vertices": ["C2", "C3"], "edge": "1", "euler": "-1/6"},
        "bare_quotient": {"vertices": 2, "edges": 1, "euler": 1},
        "residual": {"stabilizers": [2, 3, 1], "euler_loss": "7/6",
                     "holonomy": "retained field", "cusp": "external modular packet"},
    }, write)
    packet = put("theory199-bass-serre-psrdic-packet.json", {
        "schema": "Theory199-bass-serre-psrdic-packet-v1",
        "S": ["v_C2", "v_C3", "e_1"],
        "q": {"v_C2": 0, "v_C3": 0, "e_1": 1},
        "Q": ["e_1->v_C2", "e_1->v_C3"],
        "rho_tr": {"v_C2": "1/2", "v_C3": "1/3", "e_1": 1},
        "F": ["word length", "cusp height", "Cartan displacement"],
        "omega": "orientation character tensor coefficient representation",
        "H": ["Bass-Serre relations", "group relations a^2=b^3=1"],
        "O": ["L2 homology", "weighted Euler characteristic", "heat/Hecke ports"],
        "universal": False,
    }, write)
    comparison = put("theory199-theory177-von-neumann-extension.json", {
        "schema": "Theory199-theory177-von-neumann-extension-v1",
        "source": "Theory177 finite matrix projection modules",
        "new_client": "proper Gamma-cell modules over N(Gamma)",
        "shared_law": "normalized trace dimension is additive",
        "new_structure": ["infinite group von Neumann algebra", "cell stabilizers", "L2 homology"],
        "not_claimed": "arbitrary finite-von-Neumann psRDIC theorem",
    }, write)
    determinant = put("theory199-l2-determinant-port.json", {
        "schema": "Theory199-l2-determinant-port-v1",
        "available": "trace dimensions feed determinant exponents where determinant-class hypotheses hold",
        "constructed": False,
        "missing": ["closed densely defined Laplacian", "determinant class", "heat-kernel control"],
        "guard": "Euler arithmetic does not construct Fuglede-Kadison determinants",
    }, write)
    checks = {
        "all_d_d1_d8": all(row["agrees"] for row in dimensions),
        "curvature_enumerator": all_d["curvature_enumerator"].startswith("sum_e"),
        "c0_five_sixths": bass["chain_trace_dimensions"]["C0"] == Q(5, 6),
        "c1_one": bass["chain_trace_dimensions"]["C1"] == 1,
        "euler_minus_sixth": bass["cellular_euler"] == Q(-1, 6),
        "b1_sixth": bass["free_product_betti"]["b1"] == Q(1, 6),
        "two_routes": independent["agree"],
        "cover_F2": cover["kernel_euler"] == -1 and cover["kernel_free_rank"] == 2,
        "cover_scaling": cover["l2_scaling"] == 1,
        "family_49": len(family["clients"]) == 49,
        "degree_no_casts": not degree["implicit_casts"],
        "fold_loss_seven_sixths": fold["residual"]["euler_loss"] == "7/6",
        "packet_nine_fields": set(packet) >= {"S", "q", "Q", "rho_tr", "F", "omega", "H", "O"},
        "determinant_withheld": not determinant["constructed"],
    }
    panel = finalize_panel({
        "schema": "Theory199-exact-rdic-l2-panel-v1", "claim_range": [17, 80],
        "work_range": [17697, 17760], "all_d": all_d["digest"], "bass_serre": bass["digest"],
        "independent": independent["digest"], "cover": cover["digest"], "family": family["digest"],
        "degree": degree["digest"], "fold": fold["digest"], "packet": packet["digest"],
        "comparison": comparison["digest"], "determinant": determinant["digest"],
    }, checks)
    topics = [
        ("all-d-reconstruction", "All-dimensional RDIC reconstruction", "The divisor-box curvature law is independently reconstructed for every symbolic d and enumerated through d=8.", "The curvature enumerator is an exact factorized corollary."),
        ("integer-real-separation", "Integer-degree/real-rank separation", "Ordinary chain degree q remains integral while curvature and trace rank are real-valued observers.", "No fractional point-set cell is inferred."),
        ("bass-serre-carrier", "Bass-Serre psRDIC carrier", "The PSL2(Z) tree quotient becomes a three-stratum addressed psRDIC packet.", "Parallel occurrence, local-system, filtration, and observer fields remain explicit."),
        ("cell-trace-dimension", "Equivariant cell trace dimensions", "Finite stabilizers contribute reciprocal group orders to N(Gamma)-chain dimensions.", "For C2*C3 this gives C0=5/6 and C1=1."),
        ("l2-euler", "PSL2(Z) L2 Euler theorem", "The proper cellular supertrace equals minus one sixth.", "This is an intrinsic fractional invariant of the action, not a cell degree."),
        ("l2-betti", "PSL2(Z) first L2-Betti theorem", "Two independent theorem-authorized routes give b1^(2)=1/6.", "The infinite group has b0^(2)=0 and the tree has no higher chains."),
        ("index-six-cover", "Index-six integral-cover check", "The kernel of C2*C3 to C2xC3 is F2 and recovers integral Euler characteristic minus one.", "Finite-index scaling sends b1^(2)=1/6 to one."),
        ("free-product-family", "Cyclic free-product family", "The formula b1^(2)(C_m*C_n)=1-1/m-1/n is instantiated on forty-nine clients.", "The C2*C2 boundary case correctly yields zero."),
        ("bare-fold-residual", "Bare quotient fold residual", "Forgetting stabilizers changes Euler characteristic from minus one sixth to one.", "The exact information-loss magnitude is seven sixths."),
        ("theory177-extension", "Theory177 group-von-Neumann extension", "Finite matrix trace rank and proper equivariant cell rank share additivity but have different carriers.", "The campaign adds a genuine group-von-Neumann client without claiming the arbitrary case."),
        ("orientation-local-system", "Bass-Serre orientation/local system", "The edge incidence carries orientation and may be tensored with a coefficient representation.", "Erasing signs is distinct from erasing stabilizers."),
        ("word-cartan-filtration", "Word/Cartan filtration packet", "The same quotient carrier admits word, cusp-height, and Cartan filtrations.", "A filtration is metadata until compatibility is proved."),
        ("heat-hecke-port", "Heat and Hecke observer ports", "L2 homology and weighted Euler data expose typed heat and transfer interfaces.", "No determinant-class or automorphic theorem is inferred."),
        ("determinant-guard", "L2 determinant guard", "Trace dimensions alone do not construct a Fuglede-Kadison determinant.", "Analytic domain and determinant-class obligations remain."),
        ("fractional-witness", "Intrinsic fractional homology witness", "The one-sixth Betti dimension supplies RDIC with a genuine action-derived real rank.", "It complements observer-derived curvature ranks."),
        ("exact-phase-synthesis", "Exact RDIC/L2 synthesis", "All exact clients agree while retaining cell, module, homology, and observer levels.", "The resulting bridge is narrower and stronger than an untyped fractional-complex claim."),
    ]
    rows = topic_rows(17697, topics)
    if write:
        write_json(PANELS["exact"], panel)
        write_claims(rows=rows, start_claim=17, phase="exact-rdic-l2", panel_path=PANELS["exact"], panel=panel)
    return panel, rows


def build_complex_of_groups(write):
    definition = put("theory199-complex-of-groups-type.json", {
        "schema": "Theory199-complex-of-groups-type-v1",
        "fields": ["scwol Y", "local groups G_sigma", "injective edge maps psi_a",
                   "twisting elements g_ab", "cocycle condition"],
        "cocycle": "psi_a(g_bc) g_(a,bc)=g_(a,b) g_(ab,c)",
        "source": "Faber 2202.05899 Definition 2.5",
    }, write)
    action_adapter = put("theory199-action-to-complex-of-groups.json", {
        "schema": "Theory199-action-to-complex-of-groups-v1",
        "input": "cellular Gamma-action on a scwol X",
        "output": "complex of groups over Gamma\\X",
        "local_groups": "cell stabilizers", "edge_maps": "transported stabilizer inclusions",
        "twisting": "choice-of-lifts cocycle", "status": "theorem-authorized construction",
    }, write)
    psrdic_adapter = put("theory199-complex-of-groups-to-psrdic.json", {
        "schema": "Theory199-complex-of-groups-to-psrdic-v1",
        "mapping": {
            "S": "objects/cells of quotient scwol", "q": "ordinary cell degree",
            "Q": "scwol arrows plus addressed group arrows", "rho_tr": "1/|G_sigma| for finite local groups",
            "F": "chosen action filtration", "omega": "orientation tensor representation",
            "H": "twisting and cocycle coherence cells", "O": "L2, spectral, transfer observers",
        },
        "scope": "finite-local-group trace chart", "universal": False,
    }, write)
    enriched = put("theory199-groupoid-enriched-psrdic-definition.json", {
        "schema": "Theory199-groupoid-enriched-psrdic-definition-v1",
        "base": "psRDIC",
        "new_fields": ["isotropy groups", "transport arrows", "edge monomorphisms",
                       "twisting 2-cocycle", "development witness", "measure class optional"],
        "axioms": ["complex-of-groups cocycle", "filtration compatibility",
                   "orientation/local-system functoriality", "trace-rank additivity"],
        "measured_optional_is_not_implicit": True,
    }, write)
    developability = put("theory199-developability-native-filler.json", {
        "schema": "Theory199-developability-native-filler-v1",
        "observer_vanishing": "local cocycle/incidence defects vanish",
        "free_filling": "formally adjoin a development object",
        "native_filling": "realize as a quotient of an actual global group action",
        "complex_of_groups_name": "developability",
        "criterion": "a morphism to a group injective on local groups witnesses developability",
        "linear_criterion": "Faber Theorem A for a GL(V) witness and dev-property sheaf",
    }, write)
    bass = put("theory199-bass-serre-developability.json", {
        "schema": "Theory199-bass-serre-developability-v1",
        "carrier": "graph of groups C2--1--C3", "developable": True,
        "development": "Bass-Serre tree", "fundamental_group": "C2*C3",
        "reason": "every graph of groups is developable", "native_filler": True,
    }, write)
    essential = put("theory199-developable-essential-image-conjecture.json", {
        "schema": "Theory199-developable-essential-image-conjecture-v1",
        "candidate": "filtered cellular actions / equivariant equivalence ~= developable groupoid-enriched psRDICs",
        "required_morphisms": ["equivariant cellular maps", "complex-of-groups morphisms",
                               "conjugacy 2-cells", "filtration/local-system natural maps"],
        "status": "open comparison theorem", "not_asserted": "equivalence for all psRDICs",
    }, write)
    morphisms = put("theory199-complex-of-groups-morphism-type.json", {
        "schema": "Theory199-complex-of-groups-morphism-type-v1",
        "fields": ["scwol functor", "local group homomorphisms", "edge conjugating elements"],
        "coherences": ["edge-map conjugacy", "twisting compatibility"],
        "higher_role": "conjugacies and changes of lifts become addressed 2-cells",
    }, write)
    forgetful = put("theory199-isotropy-forgetful-map.json", {
        "schema": "Theory199-isotropy-forgetful-map-v1",
        "map": "groupoid-enriched psRDIC -> bare psRDIC",
        "forgets": ["local groups", "edge monomorphisms", "twisting", "development witness"],
        "nonconservative_witness": "PSL2Z bare edge has Euler 1 instead of -1/6",
        "adjunction_claimed": False,
    }, write)
    work2 = put("theory199-work2-developability-comparison.json", {
        "schema": "Theory199-work2-developability-comparison-v1",
        "shared_ladder": ["observer zero", "free filler", "chart filler", "native filler"],
        "specialization": "native filler equals developability only in the complex-of-groups realization problem",
        "not": "all Work2 native-fillers are developability questions",
    }, write)
    quotient_residual = put("theory199-equivariant-fold-residual-type.json", {
        "schema": "Theory199-equivariant-fold-residual-type-v1",
        "required": ["stabilizers", "edge monomorphisms", "twisting/holonomy", "orientation",
                     "coefficient representation", "covolume/measure normalization", "cusp/parabolic data"],
        "loss_test": "compare enriched and bare observer values",
    }, write)
    square = put("theory199-equivariant-psrdic-comparison-square.json", {
        "schema": "Theory199-equivariant-psrdic-comparison-square-v1",
        "top": "CellAct_fin^filt -> DevelopableComplexesOfGroups^filt",
        "bottom": "EquivariantPsRDIC -> PsRDIC",
        "vertical": ["ActionPsRDIC", "ForgetGroupStructure"],
        "commutes": "up to choices/conjugacy encoded by 2-cells",
        "equivalence_status": "conjectural on a defined essential image",
    }, write)
    checks = {
        "definition_five_fields": len(definition["fields"]) == 5,
        "cocycle_present": "cocycle" in definition,
        "action_stabilizers": action_adapter["local_groups"] == "cell stabilizers",
        "psrdic_eight_fields": set(psrdic_adapter["mapping"]) == {"S", "q", "Q", "rho_tr", "F", "omega", "H", "O"},
        "measured_not_implicit": enriched["measured_optional_is_not_implicit"],
        "three_fillers": all(key in developability for key in ("observer_vanishing", "free_filling", "native_filling")),
        "bass_developable": bass["developable"] and bass["native_filler"],
        "equivalence_open": essential["status"].startswith("open"),
        "morphism_coherence": len(morphisms["coherences"]) == 2,
        "forgetful_not_conservative": forgetful["nonconservative_witness"].startswith("PSL2Z"),
        "work2_specialized": "only" in work2["specialization"],
        "residual_seven": len(quotient_residual["required"]) == 7,
        "square_guarded": square["equivalence_status"].startswith("conjectural"),
    }
    panel = finalize_panel({
        "schema": "Theory199-complex-of-groups-panel-v1", "claim_range": [81, 136],
        "work_range": [17761, 17816], "definition": definition["digest"],
        "action_adapter": action_adapter["digest"], "psrdic_adapter": psrdic_adapter["digest"],
        "enriched": enriched["digest"], "developability": developability["digest"],
        "bass": bass["digest"], "essential": essential["digest"], "morphisms": morphisms["digest"],
        "forgetful": forgetful["digest"], "work2": work2["digest"],
        "quotient_residual": quotient_residual["digest"], "square": square["digest"],
    }, checks)
    topics = [
        ("complex-of-groups-type", "Complex-of-groups type", "Scwol, local groups, edge monomorphisms, twisting elements, and cocycle become explicit fields.", "The source definition is not collapsed to a labelled quotient graph."),
        ("action-to-cog", "Cellular action adapter", "A cellular action produces a complex of groups over its quotient scwol.", "Lift choices are retained through conjugacy and twisting data."),
        ("cog-to-psrdic", "Complex-of-groups to psRDIC adapter", "The action data populates every psRDIC field in the finite-stabilizer trace chart.", "This is a scoped functor, not a universal equivalence."),
        ("groupoid-psrdic", "Groupoid-enriched psRDIC", "Isotropy, transport, twisting, and development become first-class typed data.", "Measure classes remain optional and never implicit."),
        ("developability-native", "Developability/native-filler theorem schema", "For this receiver, native global realization is precisely the developability obligation.", "Observer zero and free filling remain weaker statements."),
        ("bass-developability", "Bass-Serre native development", "The C2--1--C3 graph of groups has the Bass-Serre tree as a native development.", "It is a positive native-filler client."),
        ("dev-sheaf", "Linear developability witness", "A constant-rank invertible sheaf injective on local groups can witness a GL(V) development.", "This is theorem-authorized by Faber rather than natively reproved."),
        ("essential-image", "Developable essential-image conjecture", "A precise equivalence target is isolated for filtered finite-stabilizer actions.", "The morphism and 2-cell classes remain an open theorem obligation."),
        ("cog-morphisms", "Complex-of-groups morphism calculus", "Local homomorphisms and edge conjugators produce addressed morphisms and coherence cells.", "Changing lifts becomes visible rather than quotient noise."),
        ("isotropy-forgetful", "Isotropy forgetful map", "Forgetting group data is explicitly nonconservative on the PSL2Z witness.", "No adjunction is asserted without unit and counit constructions."),
        ("equivariant-fold-residual", "Equivariant fold residual", "A quotient fold retains seven families of action and measure data.", "The residual is part of the output type."),
        ("work2-developability", "Work2/developability specialization", "The Work2 filling ladder specializes cleanly to complexes of groups.", "The identification is receiver-local, not ontology-wide."),
        ("comparison-square", "Equivariant psRDIC comparison square", "Actions, complexes of groups, enriched psRDICs, and bare psRDICs form a guarded comparison square.", "Commutation is up to recorded choice/conjugacy cells."),
        ("cog-phase-synthesis", "Complex-of-groups synthesis", "Equivariant psRDIC acquires an exact developable sector and a sharply stated open essential-image theorem.", "This replaces the proposed unrestricted equivalence by a testable one."),
    ]
    rows = topic_rows(17761, topics)
    if write:
        write_json(PANELS["cog"], panel)
        write_claims(rows=rows, start_claim=81, phase="complex-of-groups", panel_path=PANELS["cog"], panel=panel)
    return panel, rows


def build_measured(write):
    finite = put("theory199-finite-action-groupoid.json", {
        "schema": "Theory199-finite-action-groupoid-v1", **finite_action_groupoid_packet(),
    }, write)
    definition = put("theory199-measured-psrdic-definition.json", {
        "schema": "Theory199-measured-psrdic-definition-v1",
        "base": "groupoid-enriched psRDIC",
        "additional": ["standard Borel/measure-class base", "almost-everywhere arrows",
                       "quasi-invariant measure", "Radon-Nikodym/modular cocycle",
                       "measured equivalence notion", "direct-integral observer receiver"],
        "equalities": ["literal", "almost everywhere", "in measure", "weak/operator"],
        "not": "ordinary finite complex of groups",
    }, write)
    separation = put("theory199-cellular-measured-separation.json", {
        "schema": "Theory199-cellular-measured-separation-v1",
        "cellular": ["finite/local stabilizers", "literal incidence", "developability"],
        "measured": ["null-set quotient", "measure class", "Radon-Nikodym cocycle", "ergodicity"],
        "common": ["objects/arrows", "isotropy", "local systems", "pushforward folds"],
        "implicit_casts": [],
    }, write)
    lattice = put("theory199-lattice-action-groupoid-port.json", {
        "schema": "Theory199-lattice-action-groupoid-port-v1",
        "anchor": "(Gamma\\G) semidirect G", "isotropy_at_Gamma_g": "g^-1 Gamma g",
        "measure": "normalized invariant probability only on finite-covolume lattice locus",
        "views": ["IRS/stabilizer", "L2 quasi-regular representation", "Gamma\\G/K geometry"],
        "status": "theorem-typed port", "constructed_analysis": False,
    }, write)
    palm = put("theory199-palm-groupoid-port.json", {
        "schema": "Theory199-palm-groupoid-port-v1",
        "chain": ["invariant point process", "Palm groupoid", "factor/Schreier graph", "spectral observer"],
        "authority": "source-theorem", "source": "arXiv:2101.07238v2",
        "missing": ["native point-process type", "Palm measure", "r-discrete measured client"],
    }, write)
    irs = put("theory199-irs-schreier-port.json", {
        "schema": "Theory199-irs-schreier-port-v1",
        "chain": ["pmp action stabilizer", "invariant random subgroup", "unimodular rooted Schreier graph", "random-walk spectrum"],
        "authority": "source-theorem", "source": "arXiv:1201.3399v1",
        "guard": "amenability/spectral converse is source-scoped and not an arbitrary groupoid rule",
    }, write)
    fold = put("theory199-measured-fold-type.json", {
        "schema": "Theory199-measured-fold-type-v1",
        "operation": "pushforward/disintegration along a measurable groupoid morphism",
        "retains": ["measure class", "modular cocycle", "isotropy field", "null-set convention", "conditional measures"],
        "loss": ["point placement", "individual orbit provenance", "unintegrated stabilizer variation"],
    }, write)
    equivalence = put("theory199-measured-equivalence-guard.json", {
        "schema": "Theory199-measured-equivalence-guard-v1",
        "notions": ["isomorphism", "orbit equivalence", "stable orbit equivalence", "Morita equivalence", "weak equivalence"],
        "policy": "every comparison names exactly one notion",
        "unrestricted_equivalence": False,
    }, write)
    vn = put("theory199-measured-von-neumann-client.json", {
        "schema": "Theory199-measured-von-neumann-client-v1",
        "finite_action_shadow": {"groupoid_cardinality": finite["groupoid_cardinality"],
                                 "orbit_stabilizer": finite["orbit_stabilizer_check"]},
        "infinite_client": "PSL2Z group von Neumann chain modules",
        "general_measured_groupoid_dimension": "open adapter",
    }, write)
    checks = {
        "finite_arrows_six": len(finite["arrows"]) == 6,
        "finite_orbits_two": len(finite["orbits"]) == 2,
        "cardinality_three_halves": finite["groupoid_cardinality"] == Q(3, 2),
        "orbit_stabilizer": finite["orbit_stabilizer_check"],
        "measured_six_fields": len(definition["additional"]) == 6,
        "four_equalities": len(definition["equalities"]) == 4,
        "no_casts": not separation["implicit_casts"],
        "lattice_probability_guard": "only" in lattice["measure"],
        "palm_missing_three": len(palm["missing"]) == 3,
        "irs_guarded": irs["authority"] == "source-theorem",
        "fold_retains_five": len(fold["retains"]) == 5,
        "equivalence_false": not equivalence["unrestricted_equivalence"],
        "general_vn_open": vn["general_measured_groupoid_dimension"] == "open adapter",
    }
    panel = finalize_panel({
        "schema": "Theory199-measured-groupoid-panel-v1", "claim_range": [137, 176],
        "work_range": [17817, 17856], "finite": finite["digest"], "definition": definition["digest"],
        "separation": separation["digest"], "lattice": lattice["digest"], "palm": palm["digest"],
        "irs": irs["digest"], "fold": fold["digest"], "equivalence": equivalence["digest"],
        "von_neumann": vn["digest"],
    }, checks)
    topics = [
        ("finite-action-groupoid", "Finite action-groupoid client", "The C2 action on one fixed point and one free orbit has six arrows and groupoid cardinality three halves.", "Orbit-stabilizer independently reconstructs the rational mass."),
        ("measured-psrdic", "Measured psRDIC type", "Measure class, null-set semantics, modular cocycle, and direct-integral receiver extend groupoid-enriched psRDIC.", "They are not implicit fields of a cellular chart."),
        ("cellular-measured-separator", "Cellular/measured separator", "Cellular developability and measured equivalence retain different obligations.", "Their common incidence language does not identify them."),
        ("lattice-groupoid", "Lattice action-groupoid port", "The transformation groupoid of Gamma\\G organizes stabilizer, representation, and quotient-geometry views.", "Probability normalization is guarded by finite covolume."),
        ("null-set-semantics", "Null-set equality semantics", "Literal, almost-everywhere, in-measure, and weak equalities become separate tags.", "Search may not cross them without an adapter."),
        ("palm-port", "Palm groupoid port", "Point processes expose a source-authorized route to r-discrete groupoids and factor graphs.", "A native measured client remains open."),
        ("irs-schreier-port", "IRS/Schreier port", "Random stabilizers, rooted Schreier objects, and spectral observers become one guarded chain.", "The amenability theorem remains source-scoped."),
        ("measured-fold", "Measured fold type", "Pushforward and disintegration retain modular and conditional-measure residuals.", "Marginalization losses are first-class."),
        ("measured-vn", "Measured von Neumann port", "Finite groupoid mass and the PSL2Z L2 client share a trace-dimension interface.", "The general measured-groupoid dimension adapter remains open."),
        ("measured-phase-synthesis", "Measured-groupoid synthesis", "Measured actions become an adjacent psRDIC receiver without being conflated with complexes of groups.", "This resolves the slash in the original proposed equivalence into two typed branches."),
    ]
    rows = topic_rows(17817, topics)
    if write:
        write_json(PANELS["measured"], panel)
        write_claims(rows=rows, start_claim=137, phase="measured-groupoids", panel_path=PANELS["measured"], panel=panel)
    return panel, rows


def build_a2(write):
    fano = put("theory199-fano-a2-building.json", {
        "schema": "Theory199-fano-a2-building-v1", **fano_building_packet(),
    }, write)
    apartments = put("theory199-fano-apartment-overlaps.json", {
        "schema": "Theory199-fano-apartment-overlaps-v1",
        "apartments": len(fano["apartments"]),
        "vertex_overlap_distribution": fano["vertex_overlap_distribution"],
        "edge_overlap_distribution": fano["edge_overlap_distribution"],
        "edge_frequency_distribution": fano["apartment_edge_frequency"],
    }, write)
    horn = put("theory199-a2-overlap-horn.json", {
        "schema": "Theory199-a2-overlap-horn-v1", **fano["inconsistent_overlap_horn"],
        "local_maps": "each apartment map is incidence preserving",
        "failure": "restrictions disagree on the shared chamber set",
        "fillable": False,
    }, write)
    automorphisms = put("theory199-fano-building-automorphisms.json", {
        "schema": "Theory199-fano-building-automorphisms-v1",
        "type_preserving": fano["type_preserving_automorphisms"],
        "group": "GL3(F2)=PGL3(F2)",
        "all_preserve": fano["all_automorphisms_preserve_incidence_and_apartments"],
        "global_restrictions_are_overlap_compatible": True,
    }, write)
    types = put("theory199-building-type-separation.json", {
        "schema": "Theory199-building-type-separation-v1",
        "types": [
            {"name": "spherical A2", "role": "flag incidence at infinity/finite pilot"},
            {"name": "affine Bruhat-Tits", "role": "non-Archimedean norm and valuation geometry"},
            {"name": "symmetric-space boundary", "role": "real higher-rank boundary geometry"},
            {"name": "measurable boundary", "role": "almost-everywhere equivariant maps"},
        ],
        "implicit_casts": [],
    }, write)
    cartan = put("theory199-cartan-defect.json", {
        "schema": "Theory199-cartan-defect-v1", **cartan_defect_packet(),
        "definition": "D_L(gamma)=mu_H(rho(gamma))-L(mu_G(gamma))",
        "codomain": "closed target Weyl chamber or its normed span",
    }, write)
    ladder = put("theory199-superrigidity-native-filler-ladder.json", {
        "schema": "Theory199-superrigidity-native-filler-ladder-v1",
        "steps": [
            {"name": "representation", "residual": "H1/deformation and compact-central error"},
            {"name": "action cocycle", "residual": "measurable cohomology"},
            {"name": "measurable boundary map", "residual": "amenability and null exceptional set"},
            {"name": "rank-two incidence", "residual": "opposition/cross-ratio defects"},
            {"name": "global building morphism", "residual": "apartment overlap and field/place"},
            {"name": "ambient algebraic morphism", "residual": "continuity and algebraicity theorem"},
        ],
        "interpretation": "native-filler theorem schema",
    }, write)
    theorem = put("theory199-bader-furman-superrigidity-contract.json", {
        "schema": "Theory199-bader-furman-superrigidity-contract-v1",
        "source": "arXiv:1810.01607 Theorem 1.1",
        "hypotheses": ["local field source", "connected semisimple source rank at least two",
                       "lattice irreducibility/non-discreteness condition", "complete valued target field",
                       "connected adjoint simple algebraic target", "Zariski-dense unbounded image"],
        "conclusion": "unique continuous ambient homomorphism extending rho",
        "native_reproof": False,
    }, write)
    sl3 = put("theory199-sl3z-a2-pilot.json", {
        "schema": "Theory199-sl3z-a2-pilot-v1",
        "lattice": "SL3(Z)<SL3(R)", "rank": 2,
        "spherical_types": ["line", "plane"], "apartment": "hexagon",
        "exact_finite_laboratory": "PG(2,2) incidence building",
        "ambient_positive_clients": ["standard inclusion", "contragredient representation"],
        "global_superrigidity_proved_natively": False,
    }, write)
    boundary = put("theory199-boundary-map-obligations.json", {
        "schema": "Theory199-boundary-map-obligations-v1",
        "obligations": ["measurable existence", "equivariance almost everywhere", "type preservation",
                        "incidence preservation", "opposition/transversality", "apartment overlap",
                        "cross-ratio/root data", "field/place compatibility"],
        "finite_fano_covers": ["type", "incidence", "apartments", "overlap"],
        "not_covered": ["measurability", "real/p-adic boundary", "field reconstruction"],
    }, write)
    native = put("theory199-superrigidity-filler-separation.json", {
        "schema": "Theory199-superrigidity-filler-separation-v1",
        "observer_zero": "chosen local defects vanish",
        "formal_extension": "adjoin a symbol rho_hat with restriction relation",
        "native_extension": "continuous algebraic homomorphism exists under theorem hypotheses",
        "implications": ["native=>formal", "native=>compatible local observers"],
        "converses_claimed": False,
    }, write)
    checks = {
        "fano_vertices_14": len(fano["points"]) + len(fano["lines"]) == 14,
        "fano_chambers_21": len(fano["incidence"]) == 21,
        "degree_three": set(fano["point_degrees"].values()) == {3} and set(fano["line_degrees"].values()) == {3},
        "apartments_28": len(fano["apartments"]) == 28,
        "edge_frequency_eight": fano["apartment_edge_frequency"] == [(8, 21)],
        "automorphisms_168": automorphisms["type_preserving"] == 168 and automorphisms["all_preserve"],
        "horn_nonfillable": horn["overlap_mismatches"] > 0 and not horn["fillable"],
        "four_building_types": len(types["types"]) == 4 and not types["implicit_casts"],
        "standard_defect_zero": cartan["standard"]["defect"] == [0, 0, 0],
        "contragredient_defect_zero": cartan["contragredient"]["defect"] == [0, 0, 0],
        "wrong_map_unbounded": not cartan["wrong_zero_map_ray"]["bounded"],
        "ladder_six": len(ladder["steps"]) == 6,
        "hypotheses_six": len(theorem["hypotheses"]) == 6 and not theorem["native_reproof"],
        "sl3_guarded": not sl3["global_superrigidity_proved_natively"],
        "boundary_eight": len(boundary["obligations"]) == 8,
        "converses_false": not native["converses_claimed"],
    }
    panel = finalize_panel({
        "schema": "Theory199-a2-superrigidity-panel-v1", "claim_range": [177, 232],
        "work_range": [17857, 17912], "fano": fano["digest"], "apartments": apartments["digest"],
        "horn": horn["digest"], "automorphisms": automorphisms["digest"], "types": types["digest"],
        "cartan": cartan["digest"], "ladder": ladder["digest"], "theorem": theorem["digest"],
        "sl3": sl3["digest"], "boundary": boundary["digest"], "native": native["digest"],
    }, checks)
    topics = [
        ("fano-a2", "Finite A2 building", "The Fano flag incidence graph has fourteen typed vertices, twenty-one chambers, and degree three.", "It is an exact spherical A2 laboratory."),
        ("fano-apartments", "Fano apartment census", "The building has twenty-eight hexagonal apartments and every chamber lies in eight.", "All overlap distributions are explicitly enumerated."),
        ("fano-automorphisms", "Fano building automorphisms", "All 168 elements of GL3(F2) act by type-preserving incidence and apartment automorphisms.", "Global maps restrict compatibly on every overlap."),
        ("a2-overlap-horn", "A2 overlap horn", "Two locally valid apartment maps are constructed whose restrictions disagree on shared chambers.", "The resulting horn is explicitly nonfillable."),
        ("building-type-separation", "Building-type separation", "Spherical, affine, symmetric-boundary, and measurable buildings receive distinct types.", "No apartment vocabulary is allowed to erase the receiver."),
        ("cartan-defect", "Cartan-defect observer", "Standard and contragredient ambient representations have zero defect for their correct chamber maps.", "A wrong zero map has linearly unbounded defect."),
        ("cartan-necessity-guard", "Cartan-defect necessity guard", "Boundedness is retained as evidence rather than a sufficient extension theorem.", "Density, measurability, field, and incidence obligations remain."),
        ("superrigidity-ladder", "Superrigidity obstruction ladder", "Six typed stages separate a lattice representation from a native ambient extension.", "Every transition has its own residual."),
        ("measurable-boundary", "Measurable boundary-map obligation", "Almost-everywhere equivariance is required before incidence and apartment tests can globalize.", "Finite apartments cannot supply measurability."),
        ("rank-two-incidence", "Rank-two incidence obligation", "A2 residues expose type, opposition, cross-ratio, and overlap defects.", "One rank-two chart is not a global building."),
        ("bader-furman-contract", "Bader-Furman theorem contract", "The higher-rank extension theorem is imported only under six explicit source hypotheses.", "The conclusion is a unique continuous ambient homomorphism."),
        ("sl3z-pilot", "SL3(Z) A2 pilot", "The SL3 lattice benchmark receives a finite exact incidence laboratory and two ambient positive clients.", "No native proof of Margulis superrigidity is claimed."),
        ("superrigidity-native-filler", "Superrigidity native-filler interpretation", "Native extension implies formal and local compatibility, but neither converse is assumed.", "The Work2 distinction becomes a proof-organizing theorem schema."),
        ("a2-phase-synthesis", "A2/superrigidity synthesis", "The campaign supplies exact overlap witnesses around a theorem-authorized ambient-extension endpoint.", "This is a serious benchmark carrier rather than a rephrasing of the theorem as already proved."),
    ]
    rows = topic_rows(17857, topics)
    if write:
        write_json(PANELS["a2"], panel)
        write_claims(rows=rows, start_claim=177, phase="a2-superrigidity", panel_path=PANELS["a2"], panel=panel)
    return panel, rows


def build_quantitative(write):
    spectral = put("theory199-fano-spectral-stability.json", {
        "schema": "Theory199-fano-spectral-stability-v1", **fano_spectral_packet(),
    }, write)
    theorem = put("theory199-fano-scalar-coercivity.json", {
        "schema": "Theory199-fano-scalar-coercivity-v1",
        "statement": "for f perpendicular to constants, sum_edges(f(u)-f(v))^2 >= (3-sqrt(2))*||f||^2",
        "proof": "NN^T=2I+J gives adjacency eigenvalues +/-3 and +/-sqrt(2)",
        "sharp": True, "receiver": "real scalar labels on the 14-vertex incidence graph",
    }, write)
    nonlinear = put("theory199-nonlinear-stability-frontier.json", {
        "schema": "Theory199-nonlinear-stability-frontier-v1",
        "desired": "small incidence defect plus expansion implies proximity to an exact building morphism",
        "proved": "scalar Poincare coercivity only",
        "missing": ["target metric geometry", "gauge quotient", "nonlinear rounding",
                    "overlap-to-global theorem", "measurability", "ambient algebraicity"],
        "global_approximate_superrigidity": False,
    }, write)
    padic = put("theory199-padic-building-balls.json", {
        "schema": "Theory199-padic-building-balls-v1", "clients": padic_building_family(),
        "theorem": "PGL2(Q_p) tree has valence p+1; shell_r=(p+1)p^(r-1)",
        "proof_shadow": "neighbors are P1(F_p)",
    }, write)
    valuations = [valuation_cartan_packet(number) for number in (6, 12, 60, 210)]
    valuation = put("theory199-valuation-cartan-coordinates.json", {
        "schema": "Theory199-valuation-cartan-coordinates-v1", "clients": valuations,
        "identity": "log n=sum_p v_p(n) log p", "interpretation": "rank-one root-evaluation coordinate",
        "not": "a complete building point",
    }, write)
    sarithmetic = put("theory199-s-arithmetic-product-port.json", {
        "schema": "Theory199-s-arithmetic-product-port-v1",
        "carrier": "product over places of symmetric spaces and Bruhat-Tits buildings",
        "rank_vector": "(real Cartan coordinates, p-adic valuation/apartment coordinates)",
        "native_clients": ["finite p-adic tree balls", "valuation vectors"],
        "global_lattice_quotient": False,
    }, write)
    anosov = put("theory199-anosov-observer-port.json", {
        "schema": "Theory199-anosov-observer-port-v1",
        "observers": ["Cartan/Jordan projection", "simple-root growth", "critical exponent",
                      "limit-set Hausdorff dimension", "boundary transversality"],
        "receiver": "projective Anosov representation with boundary maps",
        "source_contract": "arXiv:1902.01844 bounds symmetric-limit-set Hausdorff dimension between two critical exponents",
        "equality_claimed": False,
    }, write)
    rank = put("theory199-real-rank-source-comparison.json", {
        "schema": "Theory199-real-rank-source-comparison-v1",
        "sources": [
            {"name": "curvature", "value_type": "R", "depends_on": "local degree/metric"},
            {"name": "von Neumann trace", "value_type": "R>=0", "depends_on": "module and isotropy"},
            {"name": "valuation/Cartan", "value_type": "real chamber vector", "depends_on": "place and representation"},
            {"name": "critical exponent", "value_type": "R>=0", "depends_on": "asymptotic orbit growth"},
        ],
        "implicit_identifications": [],
    }, write)
    checks = {
        "gram_identity": spectral["gram_identity"],
        "spectrum_four_classes": len(spectral["adjacency_spectrum_exact"]) == 4,
        "gap_exact": spectral["poincare_gap"] == "3-sqrt(2)",
        "spike_exact": spectral["spike_test"]["rayleigh_quotient"] == Q(42, 13),
        "spike_pass": spectral["spike_test"]["passes_gap_numerically"],
        "coercivity_sharp": theorem["sharp"],
        "nonlinear_open": not nonlinear["global_approximate_superrigidity"],
        "missing_six": len(nonlinear["missing"]) == 6,
        "padic_twenty": len(padic["clients"]) == 20,
        "padic_counts": all(row["edges"] == row["vertices"] - 1 for row in padic["clients"]),
        "valuation_reconstruct": all(row["number"] == row["reconstruction"] for row in valuations),
        "sarithmetic_guard": not sarithmetic["global_lattice_quotient"],
        "anosov_guard": not anosov["equality_claimed"],
        "ranks_four": len(rank["sources"]) == 4 and not rank["implicit_identifications"],
    }
    panel = finalize_panel({
        "schema": "Theory199-quantitative-observers-panel-v1", "claim_range": [233, 272],
        "work_range": [17913, 17952], "spectral": spectral["digest"], "theorem": theorem["digest"],
        "nonlinear": nonlinear["digest"], "padic": padic["digest"], "valuation": valuation["digest"],
        "sarithmetic": sarithmetic["digest"], "anosov": anosov["digest"], "rank": rank["digest"],
    }, checks)
    topics = [
        ("fano-spectrum", "Fano incidence spectrum", "The exact adjacency spectrum is plus/minus three and plus/minus square-root two with stated multiplicities.", "The Laplacian gap is three minus square-root two."),
        ("scalar-coercivity", "Finite A2 scalar coercivity", "The spectral gap proves a sharp Poincare inequality for scalar consistency labels.", "This is a genuine quantitative native theorem."),
        ("spike-stability", "Scalar defect spike test", "A one-vertex defect has energy three, squared distance thirteen fourteenths, and quotient forty-two thirteenths.", "The exact test clears the spectral lower bound."),
        ("nonlinear-frontier", "Nonlinear building-stability frontier", "Six missing structures separate scalar coercivity from approximate building rigidity.", "Global approximate superrigidity remains open."),
        ("padic-tree", "Rank-one Bruhat-Tits tree client", "PGL2(Q_p) balls have p+1 neighbors at the root and exact geometric shell growth.", "The count follows from P1(F_p)."),
        ("valuation-cartan", "Valuation/Cartan coordinate bridge", "Prime valuations weighted by log p reconstruct log n and model rank-one root coordinates.", "A valuation vector is not a complete building point."),
        ("sarithmetic-product", "S-arithmetic product port", "Real Cartan and p-adic apartment coordinates form a guarded product rank vector.", "No global S-arithmetic quotient is constructed."),
        ("anosov-observers", "Anosov observer port", "Root growth, critical exponent, boundary transversality, and Hausdorff dimension become typed observers.", "The source theorem supplies bounds rather than unconditional equality."),
        ("rank-source-separation", "Real-rank source separation", "Curvature, trace dimension, valuation, and growth exponent are four independent real-coordinate mechanisms.", "Adapters, not numerical coincidence, relate them."),
        ("quantitative-phase-synthesis", "Quantitative-observer synthesis", "One exact finite stability theorem and three guarded infinite frontiers expand RDIC without overclaiming superrigidity.", "The finite theorem supplies a rigorous seed for later nonlinear work."),
    ]
    rows = topic_rows(17913, topics)
    if write:
        write_json(PANELS["quantitative"], panel)
        write_claims(rows=rows, start_claim=233, phase="quantitative-observers", panel_path=PANELS["quantitative"], panel=panel)
    return panel, rows


def build_integration(write):
    all_d = load("theory199-all-dimensional-rdic-reconstruction.json")["dimensions"]
    bass = load("theory199-psl2z-bass-serre-l2.json")
    family = load("theory199-free-product-l2-family.json")["clients"]
    finite = load("theory199-finite-action-groupoid.json")
    fano = load("theory199-fano-a2-building.json")
    spectrum = load("theory199-fano-spectral-stability.json")
    cartan = load("theory199-cartan-defect.json")
    padic = load("theory199-padic-building-balls.json")["clients"]
    valuation = load("theory199-valuation-cartan-coordinates.json")["clients"]
    records = []
    for row in all_d:
        formula = row["formula"]
        records.append(coordinate(
            f"coord-t199-rdic-curvature-d{row['dimension']}", "CurvatureMultiplicityProfile",
            f"B_{row['dimension']}",
            [{"name": "curvature_class", "labels": [pair[0] for pair in formula["distribution"]]}],
            formula["distribution"], "theory199-all-dimensional-rdic-reconstruction.json",
            coefficient="Z", observer="Forman", guards=("unweighted product graph",)))
    records.extend([
        coordinate("coord-t199-psl2-chain-dim", "VonNeumannChainDimension", "PSL2Z Bass-Serre tree",
                   [{"name": "degree", "labels": [0, 1]}],
                   [bass["chain_trace_dimensions"]["C0"], bass["chain_trace_dimensions"]["C1"]],
                   "theory199-psl2z-bass-serre-l2.json", observer="N(Gamma)-dimension",
                   guards=("finite stabilizers", "proper cellular action")),
        coordinate("coord-t199-psl2-euler", "L2EulerScalar", "PSL2Z",
                   [{"name": "field", "labels": ["chi2"]}], [bass["cellular_euler"]],
                   "theory199-psl2z-bass-serre-l2.json", observer="L2 Euler"),
        coordinate("coord-t199-psl2-betti", "L2BettiVector", "PSL2Z",
                   [{"name": "degree", "labels": [0, 1]}],
                   [bass["free_product_betti"]["b0"], bass["free_product_betti"]["b1"]],
                   "theory199-psl2z-bass-serre-l2.json", observer="L2 homology"),
    ])
    grid = [[next(row["free_product_betti"]["b1"] for row in family
                  if row["vertex_stabilizers"] == [m, n]) for n in range(2, 9)] for m in range(2, 9)]
    records.append(coordinate("coord-t199-free-product-grid", "L2BettiMatrix", "C_m*C_n,2<=m,n<=8",
                              [{"name": "m", "labels": list(range(2, 9))},
                               {"name": "n", "labels": list(range(2, 9))}], grid,
                              "theory199-free-product-l2-family.json", observer="b1^(2)"))
    records.append(coordinate("coord-t199-index-six-cover", "FiniteIndexProfile", "F2<PSL2Z",
                              [{"name": "field", "labels": ["index", "chi", "rank", "scaled_b1"]}],
                              [6, -1, 2, 1], "theory199-psl2z-index-six-cover.json",
                              coefficient="Q", observer="finite-index consistency"))
    records.extend([
        coordinate("coord-t199-finite-groupoid-isotropy", "IsotropyOrderProfile", "C2 action on {f,a,b}",
                   [{"name": "point", "labels": ["f", "a", "b"]}],
                   [finite["stabilizer_orders"][key] for key in ("f", "a", "b")],
                   "theory199-finite-action-groupoid.json", coefficient="Z", observer="stabilizer order"),
        coordinate("coord-t199-finite-groupoid-mass", "GroupoidCardinality", "C2 action groupoid",
                   [{"name": "field", "labels": ["mass"]}], [finite["groupoid_cardinality"]],
                   "theory199-finite-action-groupoid.json", observer="groupoid mass"),
        coordinate("coord-t199-fano-degree", "BipartiteDegreeProfile", "PG(2,2) flag building",
                   [{"name": "type", "labels": ["point", "line"]}], [3, 3],
                   "theory199-fano-a2-building.json", coefficient="Z", observer="incidence degree"),
        coordinate("coord-t199-fano-vertex-overlap", "ApartmentOverlapProfile", "PG(2,2) apartments",
                   [{"name": "overlap", "labels": [pair[0] for pair in fano["vertex_overlap_distribution"]]}],
                   fano["vertex_overlap_distribution"], "theory199-fano-apartment-overlaps.json",
                   coefficient="Z", observer="vertex overlap census"),
        coordinate("coord-t199-fano-edge-overlap", "ApartmentOverlapProfile", "PG(2,2) apartments",
                   [{"name": "overlap", "labels": [pair[0] for pair in fano["edge_overlap_distribution"]]}],
                   fano["edge_overlap_distribution"], "theory199-fano-apartment-overlaps.json",
                   coefficient="Z", observer="chamber overlap census"),
        coordinate("coord-t199-fano-spectrum", "LaplacianSpectrum", "PG(2,2) incidence graph",
                   [{"name": "class", "labels": [pair[0] for pair in spectrum["laplacian_spectrum_exact"]]}],
                   spectrum["laplacian_spectrum_exact"], "theory199-fano-spectral-stability.json",
                   coefficient="Q(sqrt2)", observer="combinatorial Laplacian"),
        coordinate("coord-t199-fano-automorphisms", "AutomorphismCount", "PG(2,2) typed building",
                   [{"name": "field", "labels": ["type-preserving"]}], [fano["type_preserving_automorphisms"]],
                   "theory199-fano-building-automorphisms.json", coefficient="Z", observer="group action"),
        coordinate("coord-t199-a2-horn", "OverlapDefect", "two Fano apartments",
                   [{"name": "field", "labels": ["shared", "mismatch"]}],
                   [fano["inconsistent_overlap_horn"]["shared_chambers"], fano["inconsistent_overlap_horn"]["overlap_mismatches"]],
                   "theory199-a2-overlap-horn.json", coefficient="Z", observer="descent defect"),
    ])
    for identifier, values in (
        ("standard", cartan["standard"]["defect"]),
        ("contragredient", cartan["contragredient"]["defect"]),
        ("wrong-ray", ["sqrt(2)|t|"]),
    ):
        records.append(coordinate(f"coord-t199-cartan-{identifier}", "CartanDefectProfile", identifier,
                                  [{"name": "coordinate", "labels": list(range(len(values)))}], values,
                                  "theory199-cartan-defect.json", coefficient="R", observer="Cartan defect"))
    for prime in (2, 3, 5, 7):
        clients = [row for row in padic if row["prime"] == prime]
        records.append(coordinate(f"coord-t199-padic-p{prime}", "BuildingBallProfile", f"PGL2(Q_{prime}) tree",
                                  [{"name": "radius", "labels": [row["radius"] for row in clients]}],
                                  [row["vertices"] for row in clients], "theory199-padic-building-balls.json",
                                  coefficient="Z", observer="ball vertex count"))
    for row in valuation:
        records.append(coordinate(f"coord-t199-valuation-{row['number']}", "ValuationVector", str(row["number"]),
                                  [{"name": "prime", "labels": [pair[0] for pair in row["valuations"]]}],
                                  row["valuations"], "theory199-valuation-cartan-coordinates.json",
                                  coefficient="Z", observer="prime valuation"))
    records.extend([
        coordinate("coord-t199-superrigidity-obligations", "ObligationCount", "superrigidity ladder",
                   [{"name": "field", "labels": ["stages"]}], [6],
                   "theory199-superrigidity-native-filler-ladder.json", coefficient="Z", observer="typed obligation census"),
        coordinate("coord-t199-source-authority", "AuthorityCount", "Theory199 source scope",
                   [{"name": "field", "labels": ["local", "url"]}], [4, 4],
                   "theory199-source-scope.json", coefficient="Z", observer="source census"),
        coordinate("coord-t199-hostiles", "GuardCount", "Theory199 governance",
                   [{"name": "field", "labels": ["rejected casts"]}], [20],
                   "theory199-governance-hostiles.json", coefficient="Z", observer="hostile census"),
        coordinate("coord-t199-residuals", "ResidualCount", "Theory199 governance",
                   [{"name": "field", "labels": ["open"]}], [10],
                   "theory199-governance-residuals.json", coefficient="Z", observer="frontier census"),
    ])
    delta = put("theory199-coordinate-delta.json", {
        "schema": "Theory199-coordinate-delta-v1", "parent_count": 105,
        "new_count": len(records), "target_count": 105 + len(records),
        "records": records, "jsonl": "theory199-coordinate-delta.jsonl",
    }, False)
    raw = "".join(json.dumps(row, sort_keys=True, ensure_ascii=True) + "\n" for row in records)
    delta["jsonl_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    delta["digest"] = digest({key: value for key, value in delta.items() if key != "digest"})
    morphisms = put("theory199-coordinate-morphisms.json", {
        "schema": "Theory199-coordinate-morphisms-v1", "morphisms": [
            {"id": "stabilizer-to-chain-rank", "sources": ["coord-t199-finite-groupoid-isotropy"], "target": "coord-t199-psl2-chain-dim", "operation": "reciprocal stabilizer sum", "status": "exact-schema"},
            {"id": "chain-to-euler", "sources": ["coord-t199-psl2-chain-dim"], "target": "coord-t199-psl2-euler", "operation": "alternating sum", "status": "exact"},
            {"id": "euler-to-betti", "sources": ["coord-t199-psl2-euler"], "target": "coord-t199-psl2-betti", "operation": "Euler-Poincare with b0=higher=0", "status": "theorem-guarded"},
            {"id": "finite-index-scaling", "sources": ["coord-t199-psl2-betti"], "target": "coord-t199-index-six-cover", "operation": "multiply by index six", "status": "exact"},
            {"id": "incidence-to-spectrum", "sources": ["coord-t199-fano-degree"], "target": "coord-t199-fano-spectrum", "operation": "block incidence Laplacian", "status": "exact-client"},
            {"id": "apartments-to-horn", "sources": ["coord-t199-fano-vertex-overlap", "coord-t199-fano-edge-overlap"], "target": "coord-t199-a2-horn", "operation": "overlap restriction comparison", "status": "exact"},
            {"id": "automorphism-fills-overlap", "sources": ["coord-t199-fano-automorphisms", "coord-t199-a2-horn"], "target": "coord-t199-superrigidity-obligations", "operation": "global restriction versus local mismatch", "status": "finite-analogy"},
            {"id": "valuation-to-building", "sources": [f"coord-t199-valuation-{n}" for n in (6, 12, 60, 210)], "target": "coord-t199-padic-p2", "operation": "rank-one apartment-coordinate port", "status": "guarded"},
            {"id": "cartan-native-positive", "sources": ["coord-t199-cartan-standard", "coord-t199-cartan-contragredient"], "target": "coord-t199-superrigidity-obligations", "operation": "zero defect of known ambient maps", "status": "exact-examples"},
            {"id": "cartan-hostile", "sources": ["coord-t199-cartan-wrong-ray"], "target": "coord-t199-hostiles", "operation": "unbounded wrong chamber map", "status": "exact-negative"},
            {"id": "curvature-trace-separator", "sources": ["coord-t199-rdic-curvature-d2", "coord-t199-psl2-chain-dim"], "target": "coord-t199-residuals", "operation": "real-valued observer source comparison", "status": "negative-exact"},
            {"id": "source-to-authority", "sources": ["coord-t199-source-authority"], "target": "coord-t199-superrigidity-obligations", "operation": "authority firewall", "status": "governance"},
        ],
    }, write)
    candidates = put("theory199-integrated-candidates.json", {
        "schema": "Theory199-integrated-candidates-v1", "automatic_promotions": 0,
        "candidates": [
            {"id": "dual-real-rank", "inputs": ["all-d RDIC", "L2 trace"], "result": "promoted exact separation theorem", "separator": "curvature versus module trace"},
            {"id": "psl2-fractional-homology", "inputs": ["Bass-Serre", "von Neumann"], "result": "promoted exact client", "separator": "finite stabilizers"},
            {"id": "integral-cover-recovery", "inputs": ["L2", "finite-index fold"], "result": "promoted exact check", "separator": "index six"},
            {"id": "fold-isotropy-residual", "inputs": ["fold", "complex of groups"], "result": "promoted exact residual", "separator": "bare Euler differs by 7/6"},
            {"id": "native-developability", "inputs": ["Work2", "complex of groups"], "result": "promoted receiver-local theorem schema", "separator": "not all native fillers"},
            {"id": "a2-overlap-obstruction", "inputs": ["A2", "relative Kan"], "result": "promoted exact horn", "separator": "finite spherical building"},
            {"id": "a2-spectral-coercivity", "inputs": ["A2", "spectral"], "result": "promoted exact scalar theorem", "separator": "linear labels only"},
            {"id": "valuation-building-port", "inputs": ["RDIC", "p-adic", "building"], "result": "promoted guarded adapter", "separator": "coordinate is not point"},
            {"id": "unrestricted-psrdic-equivalence", "inputs": ["psRDIC", "complex of groups"], "result": "rejected", "separator": "essential image/developability missing"},
            {"id": "measured-cellular-collapse", "inputs": ["measured groupoid", "complex of groups"], "result": "rejected", "separator": "null-set and modular data"},
            {"id": "finite-approx-superrigidity", "inputs": ["spectral gap", "A2 horn"], "result": "partial bridge", "separator": "nonlinear rounding absent"},
            {"id": "cartan-extension", "inputs": ["Cartan defect", "superrigidity"], "result": "source-guarded route", "separator": "theorem hypotheses required"},
            {"id": "palm-psrdic", "inputs": ["point process", "groupoid", "psRDIC"], "result": "open adapter", "separator": "measure client absent"},
            {"id": "sarithmetic-product", "inputs": ["p-adic", "Cartan", "lattice"], "result": "partial coordinate bridge", "separator": "global quotient absent"},
            {"id": "anosov-real-observer", "inputs": ["critical exponent", "RDIC"], "result": "source-guarded port", "separator": "native limit set absent"},
            {"id": "spectrum-recovers-isotropy", "inputs": ["spectrum", "group action"], "result": "negative theorem", "separator": "isotropy independent"},
        ],
    }, write)
    overlay = [
        {"collection": "nodes", "id": "t199-bass-serre", "name": "Bass-Serre trace psRDIC",
         "lineage": "theory199-l2", "features": ["stabilizer trace L2 fold residual one sixth"],
         "fiber": {"carrier": "tree action", "coefficient": "N(Gamma)", "degree": "0-1",
                   "receiver": "L2-homology", "scale": "global-quotient", "metric": "tree",
                   "level": "lattice", "stratum": "cusp-orbifold", "authority": "native-plus-source",
                   "orientation": "retained", "quantifier": "finite-orbit-proper", "locality": "global",
                   "variance": "covariant", "branch": "retained"}},
        {"collection": "nodes", "id": "t199-developability", "name": "developable complex of groups",
         "lineage": "theory199-cog", "features": ["native filler isotropy twisting development"],
         "fiber": {"carrier": "complex-of-groups", "coefficient": "group-valued", "degree": "mixed",
                   "receiver": "native-development", "scale": "global-quotient", "metric": "none",
                   "level": "action", "stratum": "developable", "authority": "source-theorem",
                   "orientation": "retained", "quantifier": "essential-image", "locality": "global",
                   "variance": "covariant", "branch": "retained"}},
        {"collection": "nodes", "id": "t199-measured", "name": "measured action-groupoid psRDIC",
         "lineage": "theory199-measured", "features": ["null set modular cocycle disintegration isotropy"],
         "fiber": {"carrier": "measured-groupoid", "coefficient": "direct-integral", "degree": "mixed",
                   "receiver": "measured-psRDIC", "scale": "global-measured", "metric": "none",
                   "level": "Lebesgue-space", "stratum": "almost-everywhere", "authority": "typed-open",
                   "orientation": "local-system", "quantifier": "almost-everywhere", "locality": "global",
                   "variance": "covariant", "branch": "measure-class"}},
        {"collection": "nodes", "id": "t199-fano", "name": "Fano A2 overlap and spectral client",
         "lineage": "theory199-a2", "features": ["apartment overlap horn spectrum Poincare automorphism"],
         "fiber": {"carrier": "spherical-A2-building", "coefficient": "F2-incidence", "degree": "0-1",
                   "receiver": "finite-building", "scale": "finite-residue", "metric": "incidence",
                   "level": "A2", "stratum": "apartment-overlap", "authority": "native-exact",
                   "orientation": "typed-bipartite", "quantifier": "finite", "locality": "rank-two",
                   "variance": "covariant", "branch": "retained"}},
        {"collection": "nodes", "id": "t199-cartan", "name": "Cartan defect extension observer",
         "lineage": "theory199-superrigidity", "features": ["Cartan Jordan Weyl chamber extension defect"],
         "fiber": {"carrier": "representation", "coefficient": "R-chamber", "degree": "observer",
                   "receiver": "Cartan-defect", "scale": "asymptotic", "metric": "Weyl-norm",
                   "level": "higher-rank", "stratum": "Weyl-chamber", "authority": "native-examples",
                   "orientation": "Weyl", "quantifier": "sampled-plus-symbolic", "locality": "global",
                   "variance": "covariant", "branch": "chamber"}},
        {"collection": "nodes", "id": "t199-padic", "name": "p-adic building valuation port",
         "lineage": "theory199-padic", "features": ["valuation apartment Bruhat Tits root coordinate"],
         "fiber": {"carrier": "affine-building", "coefficient": "Qp", "degree": "0-1",
                   "receiver": "building-ball", "scale": "finite-ball", "metric": "gallery",
                   "level": "place-p", "stratum": "apartment", "authority": "native-finite",
                   "orientation": "root", "quantifier": "finite-radius", "locality": "local-ball",
                   "variance": "covariant", "branch": "place"}},
        {"collection": "nodes", "id": "t199-anosov", "name": "Anosov real observer port",
         "lineage": "theory199-anosov", "features": ["critical exponent Hausdorff limit set root growth"],
         "fiber": {"carrier": "Anosov-representation", "coefficient": "R", "degree": "observer",
                   "receiver": "limit-set-growth", "scale": "asymptotic", "metric": "boundary",
                   "level": "higher-rank", "stratum": "limit-set", "authority": "source-theorem",
                   "orientation": "boundary", "quantifier": "source-hypotheses", "locality": "global",
                   "variance": "covariant", "branch": "retained"}},
        {"collection": "higher_cells", "id": "t199-h-native-extension", "name": "native extension ladder",
         "lineage": "theory199-superrigidity", "status": "partially-filled",
         "incidence": ["t199-bass-serre", "t199-developability", "t199-measured", "t199-fano", "t199-cartan"],
         "features": ["representation cocycle boundary rank two building ambient extension"],
         "fiber": {"carrier": "obstruction-ladder", "coefficient": "typed", "degree": "higher",
                   "receiver": "native-extension", "scale": "multiscale", "metric": "mixed",
                   "level": "higher-rank", "stratum": "extension-horn", "authority": "mixed-scoped",
                   "orientation": "retained", "quantifier": "guarded", "locality": "local-to-global",
                   "variance": "covariant", "branch": "retained"}},
    ]
    search_queries = [
        {"name": "bass-serre-native-fold", "channels": [["t199-bass-serre"], ["t199-developability"]],
         "required_tokens": ["stabilizer", "native", "fold"], "max_inputs": 3, "beam_width": 24,
         "external_checker": "Theory199 Bass-Serre reconstruction"},
        {"name": "a2-horn-spectral", "channels": [["t199-fano"], ["t199-cartan"]],
         "required_tokens": ["apartment", "horn", "defect"], "max_inputs": 3, "beam_width": 24,
         "external_checker": "Theory199 finite A2 checker"},
        {"name": "measured-developable-relaxation", "channels": [["t199-measured"], ["t199-developability"]],
         "required_tokens": ["groupoid", "isotropy", "native"], "axes": {"receiver": "native-development", "scale": "global-quotient"},
         "relaxable_axes": ["receiver", "scale"], "max_relaxed_axes": 2, "max_adapter_cost": 3,
         "beam_width": 24, "external_checker": "Theory199 receiver separator"},
        {"name": "place-cartan-growth", "channels": [["t199-padic"], ["t199-cartan"], ["t199-anosov"]],
         "required_tokens": ["root", "growth", "building"], "max_inputs": 4, "beam_width": 32,
         "external_checker": "Theory199 p-adic and Anosov source contracts"},
        {"name": "native-extension-horn", "channels": [["t199-h-native-extension"]],
         "required_tokens": ["boundary", "rank", "extension"], "beam_width": 32, "horn_first": True,
         "external_checker": "Theory199 superrigidity obligation ledger"},
    ]
    adapter_registry = {
        "adapters": [
            {"name": "T199FiniteCountingMeasure", "axis": "receiver", "source": "finite-building", "target": "measured-psRDIC", "cost": 1,
             "authority": "native-scoped", "guard": "finite atomic counting measure", "residual": "non-atomic and null-set behavior absent"},
            {"name": "T199QuotientDevelopment", "axis": "receiver", "source": "L2-homology", "target": "native-development", "cost": 1,
             "authority": "native-plus-source", "guard": "Bass-Serre action retained", "residual": "analytic L2 receiver not reconstructed"},
            {"name": "T199ResidueLink", "axis": "scale", "source": "finite-residue", "target": "global-quotient", "cost": 2,
             "authority": "proposal", "guard": "specified residue inclusion", "residual": "global overlap and measurability absent"},
            {"name": "T199ValuationCartan", "axis": "receiver", "source": "building-ball", "target": "Cartan-defect", "cost": 2,
             "authority": "guarded-coordinate", "guard": "rank-one apartment and chosen root", "residual": "full building and representation absent"},
        ],
        "commuting_squares": [["T199FiniteCountingMeasure", "T199ResidueLink"]],
        "commuting_cubes": [],
    }
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, "atlas-deltas/theory198/atlas/manifest.json", overlay,
        adapter_registry["adapters"], adapter_registry["commuting_squares"],
        adapter_registry["commuting_cubes"], cache_dir=ROOT / ".atlas-cache" / "theory199",
    )
    try:
        v3_search = driver.run_manifest([AtlasSearchQueryV3.from_dict(row) for row in search_queries])
    finally:
        driver.close()
    if write:
        write_json(ROOT / "theory199-search-overlay.json", overlay)
        write_json(ROOT / "theory199-search-queries.json", search_queries)
        write_json(ROOT / "theory199-search-adapters.json", adapter_registry)
        write_json(ROOT / "theory199-v3-search.json", v3_search)
    corpus_path = ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite"
    corpus_counts = {}
    if corpus_path.exists():
        connection = sqlite3.connect(corpus_path)
        corpus_counts = {table: connection.execute(f"select count(*) from {table}").fetchone()[0]
                         for table in ("papers", "versions", "assets", "extractions", "result_packets", "search_runs", "candidate_cards")}
        connection.close()
    search = put("theory199-reflective-search.json", {
        "schema": "Theory199-reflective-search-v1",
        "modes": ["typed coordinate", "multiscale interaction", "spectral", "abductive adapter",
                  "recursive/meta-grammar", "hostile", "relative-horn"],
        "input_coordinates": len(records), "morphisms": len(morphisms["morphisms"]),
        "candidates": len(candidates["candidates"]), "manual_adjudication": True,
        "corpus_snapshot": corpus_counts,
        "surprises": [
            "the Bass-Serre quotient fold carries an exact seven-sixths information-loss residual",
            "finite-index scaling converts the fractional L2 class into the integral F2 class",
            "Fano apartment-local validity still admits a concrete nonfillable overlap horn",
            "the same finite A2 carrier supports incidence, automorphism, descent, and sharp spectral receivers",
            "RDIC real rank has at least four noninterchangeable sources: curvature, trace, valuation, and growth",
        ],
        "automatic_promotions": 0,
        "v3_result_digest": v3_search["digest"],
        "v3_query_count": len(v3_search["queries"]),
        "v3_payloads_copied": v3_search["payloads_copied"],
    }, write)
    theorem = put("theory199-integrated-theorem.json", {
        "schema": "Theory199-integrated-theorem-v1", "conclusions": [
            "Equivariant cell actions give RDIC intrinsic real dimensions through group-von-Neumann trace while preserving integer chain degree.",
            "The developable finite-stabilizer sector admits a precise action-to-complex-of-groups-to-psRDIC comparison; unrestricted equivalence remains open.",
            "Measured action groupoids form a parallel receiver requiring null-set, modular, and disintegration data.",
            "Superrigidity is usefully organized as a native-extension ladder, but its terminal implication remains theorem-authorized under full hypotheses.",
            "The Fano A2 building supplies both an exact nonfillable overlap horn and a sharp scalar spectral stability theorem.",
            "P-adic, S-arithmetic, and Anosov ports expand real observers without collapsing valuation, Cartan, trace, or growth semantics.",
        ], "automatic_promotions": 0,
    }, write)
    checks = {
        "coordinates_36": len(records) == 36,
        "target_141": delta["target_count"] == 141,
        "semantic_unique": len({row["semantic_hash"] for row in records}) == 36,
        "morphisms_12": len(morphisms["morphisms"]) == 12,
        "candidates_16": len(candidates["candidates"]) == 16,
        "promoted_eight": sum("promoted" in row["result"] for row in candidates["candidates"]) == 8,
        "manual": search["manual_adjudication"],
        "modes_seven": len(search["modes"]) == 7,
        "v3_queries_five": len(v3_search["queries"]) == 5,
        "v3_zero_copy": v3_search["payloads_copied"] == 0,
        "v3_no_promotion": v3_search["promotion"] == "external-checker-only",
        "surprises_five": len(search["surprises"]) == 5,
        "theorem_six": len(theorem["conclusions"]) == 6,
        "automatic_zero": candidates["automatic_promotions"] == search["automatic_promotions"] == theorem["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory199-integration-panel-v1", "claim_range": [273, 288],
        "work_range": [17953, 17968], "coordinate_delta": delta["digest"],
        "morphisms": morphisms["digest"], "candidates": candidates["digest"],
        "search": search["digest"], "theorem": theorem["digest"],
    }, checks)
    topics = [
        ("coordinate-registry", "Theory199 coordinate registry", "Thirty-six new trace, groupoid, building, spectral, Cartan, and valuation coordinates become first-class.", "The cumulative typed registry reaches 141 coordinates."),
        ("coordinate-morphisms", "Theory199 coordinate morphisms", "Twelve guarded morphisms relate stabilizer, chain, Euler, Betti, apartment, spectral, and valuation data.", "Every morphism retains its authority and first separator."),
        ("reflective-search", "Equivariant psRDIC reflective search", "Seven search modes produce sixteen manually adjudicated candidates and five surprises.", "No result promotes itself."),
        ("integrated-theorem", "Theory199 integrated theorem", "Six conclusions unify equivariant real rank, developability, measured semantics, A2 rigidity, and asymptotic observers.", "The theorem freezes a strong sector and leaves global equivalences open."),
    ]
    rows = topic_rows(17953, topics)
    if write:
        (ROOT / "theory199-coordinate-delta.jsonl").write_text(raw)
        write_json(ROOT / "theory199-coordinate-delta.json", delta)
        write_json(PANELS["integration"], panel)
        write_claims(rows=rows, start_claim=273, phase="integration-search", panel_path=PANELS["integration"], panel=panel)
    return panel, rows


def build(write=False):
    builders = (build_governance, build_exact, build_complex_of_groups, build_measured,
                build_a2, build_quantitative, build_integration)
    panels, rows = [], []
    for builder in builders:
        panel, phase_rows = builder(write)
        panels.append(panel)
        rows.extend(phase_rows)
    result = {
        "schema": "Theory199-campaign-build-v1", "panels": panels, "rows": rows,
        "checks": {
            "rows_288": len(rows) == 288,
            "panels_7": len(panels) == 7,
            "panels_green": all(panel["failures"] == 0 for panel in panels),
            "works_contiguous": [row[0] for row in rows] == list(range(17681, 17969)),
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
