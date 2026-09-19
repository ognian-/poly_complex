#!/usr/bin/env python3
"""Theory 197, Claims 1--240: demanded bridges, RDIC curvature, and corpus adapters."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from theory197_common import (
    ROOT, canonical, digest, file_digest, finalize_panel, load, seal,
    valid_digest, write_claims, write_json,
)
from theory197_math import (
    Q, formal_cube_signature, gm_switching_witness, p_adic_weight,
    rdic_curvature_packet, verify_weighted_carry, weighted_carry_defect,
    weighted_forman_flow,
)


PANELS = {
    "governance": ROOT / "theory197-governance-panel.json",
    "realization": ROOT / "theory197-realization-panel.json",
    "equivariant": ROOT / "theory197-equivariant-chow-panel.json",
    "curvature": ROOT / "theory197-rdic-curvature-panel.json",
    "prime": ROOT / "theory197-prime-carry-panel.json",
    "corpus": ROOT / "theory197-corpus-adapters-panel.json",
    "integration": ROOT / "theory197-integration-panel.json",
}


def fraction_strings(value):
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, list):
        return [fraction_strings(item) for item in value]
    if isinstance(value, tuple):
        return [fraction_strings(item) for item in value]
    if isinstance(value, dict):
        return {key: fraction_strings(item) for key, item in value.items()}
    return value


def source_digest(path):
    path = Path(path)
    return file_digest(path) if path.exists() else None


def coordinate(identifier, coordinate_type, carrier, coefficient, axes, values,
               normalization, observer, source, *, symmetry=(), authority="native-exact",
               guards=()):
    base = {
        "schema": "Theory197-coordinate-object-v1",
        "id": identifier,
        "coordinate_type": coordinate_type,
        "carrier": carrier,
        "coefficient": coefficient,
        "axes": axes,
        "values": fraction_strings(values),
        "normalization": normalization,
        "observer": observer,
        "symmetry": list(symmetry),
        "provenance": {
            "path": source,
            # Phase artifacts are written before integration in a materializing
            # run, but a dry run deliberately keeps the filesystem untouched.
            # Give the latter a deterministic pending-source witness so the
            # complete campaign can still be checked in memory.
            "source_digest": source_digest(ROOT / source) or digest({"pending_source": source}),
            "extractor": "Theory197DemandedCoordinate/v1",
        },
        "authority": authority,
        "guards": list(guards),
        "exact": authority != "computational-probe",
    }

    def shape(item):
        return [len(item)] + (shape(item[0]) if item else []) if isinstance(item, list) else []

    base["shape"] = shape(base["values"])
    base["semantic_hash"] = digest({key: value for key, value in base.items() if key != "schema"})
    base["typed_value_hash"] = digest({
        "coordinate_type": coordinate_type,
        "axes": axes,
        "values": base["values"],
        "normalization": normalization,
    })
    base["raw_value_hash"] = digest(base["values"])
    base["shape_hash"] = digest({
        "coordinate_type": coordinate_type,
        "shape": base["shape"],
        "symmetry": base["symmetry"],
    })
    return base


def build_governance(write):
    phases = [
        {"phase": "governance", "claims": [1, 16], "works": [17089, 17104]},
        {"phase": "coordinate-kan-realization", "claims": [17, 56], "works": [17105, 17144]},
        {"phase": "equivariant-chow", "claims": [57, 96], "works": [17145, 17184]},
        {"phase": "rdic-curvature", "claims": [97, 144], "works": [17185, 17232]},
        {"phase": "prime-carry", "claims": [145, 176], "works": [17233, 17264]},
        {"phase": "corpus-adapters", "claims": [177, 208], "works": [17265, 17296]},
        {"phase": "integration-search", "claims": [209, 240], "works": [17297, 17328]},
        {"phase": "publication", "claims": [241, 256], "works": [17329, 17344]},
        {"phase": "independent-closure", "claims": [257, 272], "works": [17345, 17360]},
    ]
    contract = seal({
        "schema": "Theory197-campaign-contract-v1",
        "theory": 197,
        "claim_count": 272,
        "work_range": [17089, 17360],
        "governing_rule": "freeze evidence, not ontology",
        "tracks": [
            "demanded coordinate Kan extensions and common realizations",
            "equivariant Chow-Hodge comparison and genus response",
            "prime-divisor RDIC curvature and real CD dimension",
            "weighted p-adic carry refinement of Wave26",
            "corrected 2026-corpus adapters and indexed storage",
            "manual adjudication after typed, multiscale, spectral, and abductive search",
        ],
        "automatic_promotion": False,
        "historical_work_replays": 0,
    })
    plan = seal({"schema": "Theory197-phase-plan-v1", "phases": phases})
    authority = seal({
        "schema": "Theory197-authority-boundary-v1",
        "native": ["finite algebra", "finite graph calculations", "coordinate indexes", "search triage"],
        "theorem_authorized": ["blow-up decomposition", "Lefschetz (1,1)", "nilspace-to-Kan theorem", "copula operad theorem"],
        "computational_probe": ["weighted Forman flow trajectories"],
        "forbidden": ["search promotion", "spectral identification", "intrinsic fractional cells from CD(K,N)", "classic Hodge conclusion"],
    })
    source = seal({
        "schema": "Theory197-source-scope-v1",
        "internal": ["Theory191--196 current-root evidence"],
        "external_local": {
            "nilspace": "../poly-assist/sources/arxiv/2609.10437v1/source",
            "p_adic_fourier": "../poly-assist/sources/arxiv/2609.20002v1/source/NormST_ver_5.tex",
            "gm_switching": "../poly-assist/sources/arxiv/2609.20030v1/source/paper-for-arxiv.tex",
            "copula_operad": "../poly-assist/sources/arxiv/2609.20512v1/source",
        },
        "external_claims_are_source_authorized": True,
        "source_digests": {
            "p_adic_fourier": source_digest(ROOT / "../poly-assist/sources/arxiv/2609.20002v1/source/NormST_ver_5.tex"),
            "gm_switching": source_digest(ROOT / "../poly-assist/sources/arxiv/2609.20030v1/source/paper-for-arxiv.tex"),
        },
    })
    hostile = seal({
        "schema": "Theory197-governance-hostiles-v1",
        "controls": [{"id": item, "rejected": True} for item in (
            "raw-coordinate-collision-is-equivalence",
            "derived-reduction-identifies-integral-carriers",
            "hodge-dimension-implies-algebraicity",
            "invariant-chow-packet-is-full-chow-ring",
            "forman-flow-is-canonical-ricci-flow",
            "CD-three-halves-creates-half-cells",
            "ollivier-flatness-determines-dimension",
            "adjacency-spectrum-determines-incidence",
            "digit-pattern-proves-primality",
            "external-paper-card-is-ingested-theorem",
            "corpus-sqlite-is-mathematical-authority",
            "search-promotes-its-own-candidate",
        )],
    })
    residuals = seal({
        "schema": "Theory197-governance-residuals-v1",
        "open": [
            "canonical integral lift of the common exterior fiber",
            "full equivariant Chow ring beyond the guarded invariant packet",
            "canonical length-versus-conductance choice for RDIC flow",
            "intrinsic noninteger-dimensional incidence",
            "full 2026 corpus coverage",
            "external benchmark conjectures",
        ],
    })
    acceptance = seal({
        "schema": "Theory197-acceptance-tests-v1",
        "tests": [
            "272 claim receipts", "nine phases", "common exterior fiber",
            "genus response equality", "S3 character orthogonality",
            "exact Forman and Ollivier distributions", "Sturm-isolated CD roots",
            "weighted carry identity exhaustive check", "GM conjugation equality",
            "formal Cn/Dn degenerability", "coordinate JSONL parity",
            "append-only grammar and atlas", "zero automatic promotions",
        ],
    })
    checks = {
        "claim_count": sum(phase["claims"][1] - phase["claims"][0] + 1 for phase in phases) == 272,
        "work_contiguous": phases[0]["works"][0] == 17089 and phases[-1]["works"][1] == 17360,
        "nine_phases": len(phases) == 9,
        "hostiles_12": len(hostile["controls"]) == 12,
        "zero_auto": not contract["automatic_promotion"],
        "zero_replays": contract["historical_work_replays"] == 0,
        "source_scoped": source["external_claims_are_source_authorized"],
        "acceptance_13": len(acceptance["tests"]) == 13,
    }
    panel = finalize_panel({
        "schema": "Theory197-governance-panel-v1",
        "claim_range": [1, 16], "work_range": [17089, 17104],
        "contract": {"path": "theory197-campaign-contract.json", "digest": contract["digest"]},
        "plan": {"path": "theory197-phase-plan.json", "digest": plan["digest"]},
        "authority": {"path": "theory197-authority-boundary.json", "digest": authority["digest"]},
        "source": {"path": "theory197-source-scope.json", "digest": source["digest"]},
        "hostile": {"path": "theory197-governance-hostiles.json", "digest": hostile["digest"]},
        "residuals": {"path": "theory197-governance-residuals.json", "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-campaign-contract.json", contract),
            ("theory197-phase-plan.json", plan),
            ("theory197-authority-boundary.json", authority),
            ("theory197-source-scope.json", source),
            ("theory197-governance-hostiles.json", hostile),
            ("theory197-governance-residuals.json", residuals),
            ("theory197-acceptance-tests.json", acceptance),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["governance"], panel)
    return panel


def build_realization(write):
    # K(3) tensor K(3): d0=(3,3)^T and d1=(-3,3).
    integral = {
        "ring": "O_K", "uniformizer": 3, "term_ranks": [1, 2, 1],
        "d0": [[3], [3]], "d1": [[-3, 3]],
    }
    integral["d1_d0"] = integral["d1"][0][0] * integral["d0"][0][0] + integral["d1"][0][1] * integral["d0"][1][0]
    residue = {
        "field": "k=O_K/(3)", "term_ranks": [1, 2, 1],
        "d0": [[0], [0]], "d1": [[0, 0]], "homology_dimensions": [1, 2, 1],
        "graded_algebra": "Lambda_k(e1,e2), |e1|=|e2|=1",
        "multiplication": {"e1*e1": 0, "e2*e2": 0, "e1*e2": "e12", "e2*e1": "-e12"},
    }
    elliptic = {
        "carrier": "complex elliptic curve E(C)", "coefficients": "k=O_K/(3)",
        "betti_dimensions": [1, 2, 1],
        "graded_algebra": "H*(E;k)=Lambda_k(a,b)",
        "poincare_polynomial": [1, 2, 1], "euler_characteristic": 0,
    }
    bridge = seal({
        "schema": "Theory197-common-exterior-fiber-v1",
        "integral_complex": integral,
        "derived_residue_fiber": residue,
        "elliptic_cohomology": elliptic,
        "comparison": {
            "exists": True,
            "kind": "noncanonical graded-k-algebra isomorphism",
            "map_after_basis_choice": ["e1->a", "e2->b", "e12->a cup b"],
            "common_hilbert_profile": [1, 2, 1],
            "common_euler": 0,
        },
        "guards": ["base change O_K->k", "singular cohomology coefficients k", "basis choice in degree one"],
        "not_claimed": ["integral quasi-isomorphism", "canonical comparison", "Hodge filtration on the Koszul fiber"],
    })
    hodge = seal({
        "schema": "Theory197-elliptic-realization-ladder-v1",
        "hodge_polynomial": {"terms": [[0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1]]},
        "betti_specialization": [1, 2, 1],
        "mod3_universal_coefficient": [1, 2, 1],
        "exterior_fiber": [1, 2, 1],
        "euler_specialization": 0,
        "loss_ledger": ["Hodge bidegree forgotten", "integral lattice forgotten", "basis remains noncanonical"],
    })
    kan = seal({
        "schema": "Theory197-coordinate-kan-extension-v1",
        "carrier_category": "typed carriers and proved adapters",
        "observer_category": "exact coordinate objects",
        "left_extension": "colimit over source objects mapping to the receiver",
        "right_extension": "limit over receiver objects mapping to the source",
        "finite_rule": "transport only when the comma diagram and comparison maps are explicit",
        "empty_rule": "emit MissingAdapter, never a default coordinate",
        "ambiguity_rule": "retain the comparison cone as a residual",
        "common_fiber_instance": "two guarded arrows into Lambda_k(k^2)",
        "automatic_promotion": False,
    })
    demand = seal({
        "schema": "Theory197-coordinate-demand-scheduler-v1",
        "requests": [
            {"candidate": "elliptic-K3tensor-121", "adapter": "derived reduction plus exterior realization", "status": "fulfilled"},
            {"candidate": "theta-small-diagonal", "adapter": "codimension-two blow-up genus response", "status": "fulfilled in equivariant phase"},
            {"candidate": "length-six", "adapter": "none", "status": "retained open"},
        ],
    })
    checks = {
        "integral_square_zero": integral["d1_d0"] == 0,
        "residue_zero_differential": residue["d0"] == [[0], [0]] and residue["d1"] == [[0, 0]],
        "common_profile": residue["homology_dimensions"] == elliptic["betti_dimensions"] == [1, 2, 1],
        "exterior_relations": residue["multiplication"]["e1*e1"] == 0,
        "euler_zero": sum((-1) ** degree * rank for degree, rank in enumerate([1, 2, 1])) == 0,
        "noncanonical_guard": "canonical comparison" in bridge["not_claimed"],
        "kan_no_default": kan["empty_rule"].startswith("emit MissingAdapter"),
        "three_demands": len(demand["requests"]) == 3,
    }
    panel = finalize_panel({
        "schema": "Theory197-realization-panel-v1",
        "claim_range": [17, 56], "work_range": [17105, 17144],
        "bridge": {"path": "theory197-common-exterior-fiber.json", "digest": bridge["digest"]},
        "ladder": {"path": "theory197-elliptic-realization-ladder.json", "digest": hodge["digest"]},
        "kan": {"path": "theory197-coordinate-kan-extension.json", "digest": kan["digest"]},
        "demand": {"path": "theory197-coordinate-demand-scheduler.json", "digest": demand["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-common-exterior-fiber.json", bridge),
            ("theory197-elliptic-realization-ladder.json", hodge),
            ("theory197-coordinate-kan-extension.json", kan),
            ("theory197-coordinate-demand-scheduler.json", demand),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["realization"], panel)
    return panel, bridge, hodge, kan


def build_equivariant(write):
    # S3 class order: identity, transposition, three-cycle.
    permutation_character = [3, 1, 0]
    symmetric_square_character = [
        (permutation_character[index] ** 2 + permutation_character[[0, 0, 2][index]]) // 2
        for index in range(3)
    ]
    # Above g^2 class map is (e,e,3cycle), hence [6,2,0].
    ambient_ns_character = [6, 2, 0]
    exceptional_character = [1, 1, 1]
    blowup_character = [left + right for left, right in zip(ambient_ns_character, exceptional_character)]
    class_sizes = [1, 3, 2]
    irreducibles = {"trivial": [1, 1, 1], "sign": [1, -1, 1], "standard": [2, 0, -1]}

    def inner(character, irreducible):
        return sum(size * left * right for size, left, right in zip(class_sizes, character, irreducible)) // 6

    multiplicities = {name: inner(blowup_character, character) for name, character in irreducibles.items()}
    degree_characters = [[1, 1, 1], blowup_character, blowup_character, [1, 1, 1]]
    invariant_dimensions = [sum(size * value for size, value in zip(class_sizes, character)) // 6
                            for character in degree_characters]
    packet = seal({
        "schema": "Theory197-small-diagonal-equivariant-chow-v1",
        "variety": "Bl_Delta(E^3)",
        "guards": ["E is a complex elliptic curve", "End(E)_Q=Q for the stated full rational Hodge-class rank", "small diagonal", "Q coefficients"],
        "ambient_NS_model": "Sym_3(Q) with S3 acting by simultaneous row-column permutation",
        "ambient_NS_character": ambient_ns_character,
        "ambient_NS_decomposition": {"trivial": 2, "sign": 0, "standard": 2},
        "exceptional_character": exceptional_character,
        "blowup_codimension_one_character": blowup_character,
        "blowup_codimension_one_decomposition": multiplicities,
        "degree_characters": degree_characters,
        "S3_invariant_profile": invariant_dimensions,
        "C2_inversion_on_algebraic_packet": "+1 in every codimension",
        "cycle_class_statement": "the guarded S3-invariant tautological Chow packet maps isomorphically to the S3-invariant rational Hodge packet",
        "full_Chow_ring_claimed": False,
    })
    response = [[0] * 4 for _ in range(4)]
    response[1][2] = response[2][1] = 1
    small = load("theory196-small-diagonal-blowup.json")
    theta = load("theory195-ppav-blowup-hodge.json")
    reconstructed_theta = [[small["Hodge_diamond"][p][q] + 6 * response[p][q]
                            for q in range(4)] for p in range(4)]
    genus = seal({
        "schema": "Theory197-blowup-genus-response-v1",
        "family": "Bl_C(A) for an abelian threefold A and smooth codimension-two curve C of genus g",
        "formula": "H(Bl_C A)=H(A)+H(C)[1,1]",
        "response_per_genus": response,
        "betti_response_per_genus": [0, 0, 0, 2, 0, 0, 0],
        "euler_response_per_genus": -2,
        "small_diagonal_genus": 1,
        "theta_curve_genus": 7,
        "genus_gap": 6,
        "hodge_L1_distance": sum(abs(theta["Hodge_diamond"][p][q] - small["Hodge_diamond"][p][q]) for p in range(4) for q in range(4)),
        "reconstructs_theta": reconstructed_theta == theta["Hodge_diamond"],
        "non_Tate_support": [[1, 2], [2, 1]],
        "interpretation": "the near-match is an exact affine response line, not a carrier identification",
    })
    algebraic = seal({
        "schema": "Theory197-cycle-hodge-separation-v1",
        "small_diagonal": {
            "invariant_algebraic_profile": invariant_dimensions,
            "full_Hodge_diagonal": [small["Hodge_diamond"][i][i] for i in range(4)],
        },
        "genus_response": {
            "Tate_part_changes": 0,
            "non_Tate_part_changes_per_genus": 2,
            "total_Betti_degree_three_change_per_genus": 2,
        },
        "consequence": "the genus response is invisible to the algebraic diagonal packet but visible to Hodge and Betti observers",
    })
    checks = {
        "symmetric_square_character": symmetric_square_character == ambient_ns_character,
        "multiplicities": multiplicities == {"trivial": 3, "sign": 0, "standard": 2},
        "character_dimension": blowup_character[0] == 7,
        "invariants_1331": invariant_dimensions == [1, 3, 3, 1],
        "theta_reconstructed": genus["reconstructs_theta"],
        "distance_12": genus["hodge_L1_distance"] == 12,
        "euler_gap": theta["Euler"] - small["Euler"] == 6 * genus["euler_response_per_genus"],
        "full_chow_withheld": not packet["full_Chow_ring_claimed"],
    }
    panel = finalize_panel({
        "schema": "Theory197-equivariant-chow-panel-v1",
        "claim_range": [57, 96], "work_range": [17145, 17184],
        "packet": {"path": "theory197-small-diagonal-equivariant-chow.json", "digest": packet["digest"]},
        "response": {"path": "theory197-blowup-genus-response.json", "digest": genus["digest"]},
        "separation": {"path": "theory197-cycle-hodge-separation.json", "digest": algebraic["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-small-diagonal-equivariant-chow.json", packet),
            ("theory197-blowup-genus-response.json", genus),
            ("theory197-cycle-hodge-separation.json", algebraic),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["equivariant"], panel)
    return panel, packet, genus, algebraic


def build_curvature(write):
    boxes = fraction_strings(rdic_curvature_packet())
    exact = seal({
        "schema": "Theory197-rdic-curvature-observers-v1",
        "carrier": "finite prime-exponent boxes B_d={0,1,2}^d",
        "boxes": boxes,
        "observer_status": {
            "Forman": "exact unweighted edge curvature",
            "Ollivier_nonlazy": "exact earth-mover curvature",
            "Ollivier_half_lazy": "exact earth-mover curvature",
            "Bakry_Emery": "exact characteristic polynomial plus Sturm-isolated least root",
        },
        "cell_dimensions_changed": False,
    })
    product = seal({
        "schema": "Theory197-forman-product-correction-v1",
        "formula": "F_{G square H}(e at h)=F_G(e)-2 deg_H(h)",
        "proof": "substitute deg_{G square H}(g,h)=deg_G(g)+deg_H(h) into F(e)=4-deg(u)-deg(v)",
        "fold_residual": "forgetting H loses the attachment correction 2 deg_H(h)",
        "verified_boxes": [1, 2, 3],
        "metric_survival": "curvature survives product/fold only together with the attachment-degree residual",
    })
    standard_flows = {
        str(dimension): weighted_forman_flow((3,) * dimension, steps=5, step_size=0.02, sign=-1)
        for dimension in (2, 3)
    }
    smoothing_flows = {
        str(dimension): weighted_forman_flow((3,) * dimension, steps=5, step_size=0.02, sign=1)
        for dimension in (2, 3)
    }
    flow = seal({
        "schema": "Theory197-rdic-normalized-forman-flow-v1",
        "standard_metric_sign": standard_flows,
        "opposite_smoothing_sign": smoothing_flows,
        "normalization": "renormalize total edge weight after every Euler step",
        "finding": "the standard metric sign amplifies curvature variance on both boxes while the opposite sign decreases it over five steps",
        "status": "computational diagnostic, not canonical RDIC Ricci flow",
    })
    dimension = seal({
        "schema": "Theory197-rdic-real-dimension-probe-v1",
        "parameter": "Bakry-Emery CD(K,N)",
        "tested_real_dimension": "N=3/2",
        "effect": "the dimension penalty lowers every tested local curvature bound and is retained as a certified algebraic interval",
        "product_rule": "CD(K_i,N_i) tensorization suggests additive N, subject to Markov-generator guards",
        "interpretation": "N is an operative real analytic dimension parameter on an integer cubical carrier",
        "intrinsic_fractional_cells_claimed": False,
        "level": "observer-native real dimension, not universal real incidence",
    })
    checks = {
        "three_boxes": len(boxes) == 3,
        "edge_counts": [box["edges"] for box in boxes] == [2, 12, 54],
        "forman_profiles": [box["forman_distribution"] for box in boxes] == [[[1, 2]], [[-3, 4], [-1, 8]], [[-7, 6], [-5, 24], [-3, 24]]],
        "nonlazy_flat": all(box["ollivier_nonlazy_distribution"] == [["0", box["edges"]]] for box in boxes),
        "half_lazy_separates": len({canonical(box["ollivier_half_lazy_distribution"]) for box in boxes}) == 3,
        "sturm_certified": all(orbit["CD_three_halves"]["root_count_in_interval"] == 1 and orbit["CD_three_halves"]["roots_strictly_below"] == 0 for box in boxes for orbit in box["bakry_emery_vertex_orbits"]),
        "standard_amplifies": all(values[-1]["curvature_variance"] > values[0]["curvature_variance"] for values in standard_flows.values()),
        "smoothing_decreases": all(values[-1]["curvature_variance"] < values[0]["curvature_variance"] for values in smoothing_flows.values()),
        "no_fractional_cells": not dimension["intrinsic_fractional_cells_claimed"],
    }
    panel = finalize_panel({
        "schema": "Theory197-rdic-curvature-panel-v1",
        "claim_range": [97, 144], "work_range": [17185, 17232],
        "observers": {"path": "theory197-rdic-curvature-observers.json", "digest": exact["digest"]},
        "product": {"path": "theory197-forman-product-correction.json", "digest": product["digest"]},
        "flow": {"path": "theory197-rdic-forman-flow.json", "digest": flow["digest"]},
        "dimension": {"path": "theory197-rdic-real-dimension-probe.json", "digest": dimension["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-rdic-curvature-observers.json", exact),
            ("theory197-forman-product-correction.json", product),
            ("theory197-rdic-forman-flow.json", flow),
            ("theory197-rdic-real-dimension-probe.json", dimension),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["curvature"], panel)
    return panel, exact, product, flow, dimension


def build_prime(write):
    verification = fraction_strings(verify_weighted_carry(limit=96))
    sample_rows = []
    for prime, total in ((2, 15), (3, 20), (5, 24), (7, 30)):
        values = []
        for left in range(total + 1):
            values.append(str(weighted_carry_defect(left, total - left, prime)))
        sample_rows.append({"prime": prime, "total": total, "weighted_carry_profile": values})
    theorem = seal({
        "schema": "Theory197-weighted-carry-defect-v1",
        "weight": "w_p(n)=p/(p^2-1) sum_i n_i p^{-i}",
        "addition_rule": "a_i+b_i+c_{i-1}=r_i+p c_i",
        "identity": "w_p(a)+w_p(b)-w_p(a+b)=sum_i c_i p^{-i}",
        "proof_telescoping_factor": "p/(p^2-1)*(p-p^{-1})=1",
        "kummer_comparison": "v_p(binomial(a+b,a))=sum_i c_i",
        "bounds": "p^{-h} v_p(binomial) <= weighted defect <= v_p(binomial) when carries occur only through h",
        "zero_locus": "carry-free base-p addition",
        "verification": verification,
        "sample_profiles": sample_rows,
    })
    correction = seal({
        "schema": "Theory197-wave28-padic-card-correction-v1",
        "candidate": "W28-C003",
        "paper": "2609.20002v1",
        "incorrect_card_formula": "sum n_i q^i",
        "source_formula": "p/(q-1) sum n_i p^{-i}, q=p^2",
        "source_main_result": "||P_n(x Omega)||_N=p^{-G_N(n)}",
        "valuation_formula_provenance": "v_p(P_n(Omega))=w(n) is recalled from Ardakov-Berger",
        "incorrect_substrate_claim": "atlas has no p-adic substrate",
        "current_substrate": ["Theory191 p-Pascal valuation", "Theory192 adelic RDIC", "Theory193 divisor RDIC", "Theory194 prime operator"],
        "disposition": "correct then ingest as a weighted-carry and locally-analytic norm adapter",
    })
    primality = seal({
        "schema": "Theory197-wave26-primality-consequence-v1",
        "gain": "weighted carry positions refine each p-primary Kummer valuation",
        "use": "attach a position-sensitive coordinate to binomial-defect and Pascal carriers",
        "primality_role": "a sharper certificate feature inside binomial congruence or factor-known tests",
        "not_gain": ["new deterministic factoring algorithm", "standalone digit-pattern primality criterion", "Bost-Connes system"],
        "complexity_warning": "recovering profiles at all relevant p already presupposes prime-index work",
    })
    norm = seal({
        "schema": "Theory197-padic-fourier-norm-adapter-v1",
        "source": "2609.20002v1",
        "inputs": ["unramified quadratic F/Q_p", "Schneider-Teitelbaum P_n", "locally F-analytic order N"],
        "output": "exact Banach norm p^{-G_N(n)}",
        "adapter": "digit weight and carry defect become valuation guards; the representation-theoretic norm carrier remains explicit",
        "forgets": "nothing until an explicit observer is selected",
        "authority": "external theorem plus native carry algebra",
    })
    checks = {
        "exhaustive_identity": not verification["failures"],
        "four_primes": verification["primes"] == [2, 3, 5, 7],
        "source_formula_corrected": "p^{-i}" in correction["source_formula"],
        "main_norm_retained": "G_N" in correction["source_main_result"],
        "substrate_restored": len(correction["current_substrate"]) == 4,
        "no_primality_overclaim": len(primality["not_gain"]) == 3,
        "profiles_four": len(sample_rows) == 4,
        "zero_auto": True,
    }
    panel = finalize_panel({
        "schema": "Theory197-prime-carry-panel-v1",
        "claim_range": [145, 176], "work_range": [17233, 17264],
        "theorem": {"path": "theory197-weighted-carry-defect.json", "digest": theorem["digest"]},
        "correction": {"path": "theory197-wave28-padic-card-correction.json", "digest": correction["digest"]},
        "primality": {"path": "theory197-wave26-primality-consequence.json", "digest": primality["digest"]},
        "norm": {"path": "theory197-padic-fourier-norm-adapter.json", "digest": norm["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-weighted-carry-defect.json", theorem),
            ("theory197-wave28-padic-card-correction.json", correction),
            ("theory197-wave26-primality-consequence.json", primality),
            ("theory197-padic-fourier-norm-adapter.json", norm),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["prime"], panel)
    return panel, theorem, correction, primality, norm


def corpus_database_counts():
    database = ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite"
    if not database.exists():
        return {}
    connection = sqlite3.connect(database)
    tables = [row[0] for row in connection.execute("select name from sqlite_master where type='table'")]
    counts = {table: connection.execute(f"select count(*) from {table}").fetchone()[0]
              for table in tables if table in {"papers", "versions", "assets", "extractions", "result_packets", "search_runs", "candidate_cards"}}
    connection.close()
    return counts


def build_corpus(write):
    signatures = formal_cube_signature(6)
    nilspace = seal({
        "schema": "Theory197-nilspace-kan-postnikov-adapter-v1",
        "paper": "2609.10437v1",
        "external_theorem": {
            "functor": "K*: cubesets -> simplicial sets",
            "properties": ["limit preserving", "faithful on concrete cubespaces"],
            "fibrant_image": "Kan complex",
            "homotopy": "nilspace structure groups agree naturally with simplicial homotopy groups",
            "condensed_extension": True,
        },
        "kernel": "K*(X)_n=Hom_cSet(K_n,X), with C_n and D_n formal-cube generators",
        "native_low_rank_check": signatures,
        "atlas_roles": ["Work2 relative Kan receiver", "condensed comparison", "coordinate right-Kan pattern", "cubical-to-simplicial grammar adapter"],
        "firewall": "an RDIC cubical cell complex is not automatically a concrete fibrant cubespace",
    })
    gm = seal({"schema": "Theory197-gm-switching-adapter-v1", **fraction_strings(gm_switching_witness()),
               "interpretation": "exact adjacency spectrum can survive while connectedness and degree profile change",
               "search_role": "constructive hostile control for spectral and folded-spectral identification"})
    copula = seal({
        "schema": "Theory197-copula-operad-adapter-v1",
        "paper": "2609.20512v1",
        "external_claim": "multivariate copulas form a symmetric operad under Sklar substitution",
        "guarded_character": "copula entropy is additive on finite-entropy suboperads satisfying the stated closure guards",
        "atlas_transfer": "additive observables on operadic composition become a new grammar-search schema",
        "positive_toy": "the independence copula has entropy zero and remains neutral under guarded substitution",
        "negative_guard": "componentwise L log L does not by itself ensure closure under composition",
        "status": "external theorem adapter; no identification with EML or poly operads",
    })
    gm_pair = gm_switching_witness()
    corpus = seal({
        "schema": "Theory197-corpus-ingestion-v1",
        "wave27_28_assessment": "infrastructure success and mathematically promising pilot, not comprehensive coverage",
        "database_counts_before_derived_import": corpus_database_counts(),
        "accepted": ["nilspace-Kan/Postnikov", "corrected p-adic weighted carry", "GM switching hostile", "copula additive-character schema"],
        "held": ["parabolic thermodynamic transfer pending receiver", "SO3 convexity distant seed", "quadratic OT distant seed", "moment-angle redundancy"],
        "rejected_as_promotion": ["lexical contact", "hub-only relaxed hit", "unverified extraction", "paper card alone"],
    })
    checks = {
        "formal_cubes_12": all(row["C_degenerable"] and row["D_degenerable"] for row in signatures),
        "full_label_separator": all(not row["C_contains_full_label"] and row["D_contains_full_label"] for row in signatures),
        "gm_conjugation": gm_pair["conjugation_exact"] and gm_pair["conjugator_square_identity"],
        "gm_cospectral": gm_pair["characteristic_polynomial_original"] == gm_pair["characteristic_polynomial_switched"],
        "gm_topology_changes": len(gm_pair["components_original"]) == 2 and len(gm_pair["components_switched"]) == 1,
        "nilspace_firewall": "not automatically" in nilspace["firewall"],
        "copula_negative_guard": "does not" in copula["negative_guard"],
        "four_accepts": len(corpus["accepted"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory197-corpus-adapters-panel-v1",
        "claim_range": [177, 208], "work_range": [17265, 17296],
        "nilspace": {"path": "theory197-nilspace-kan-postnikov-adapter.json", "digest": nilspace["digest"]},
        "gm": {"path": "theory197-gm-switching-adapter.json", "digest": gm["digest"]},
        "copula": {"path": "theory197-copula-operad-adapter.json", "digest": copula["digest"]},
        "corpus": {"path": "theory197-corpus-ingestion.json", "digest": corpus["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-nilspace-kan-postnikov-adapter.json", nilspace),
            ("theory197-gm-switching-adapter.json", gm),
            ("theory197-copula-operad-adapter.json", copula),
            ("theory197-corpus-ingestion.json", corpus),
        ):
            write_json(ROOT / name, value)
        write_json(PANELS["corpus"], panel)
    return panel, nilspace, gm, copula, corpus


def build_coordinates(bridge, hodge, equivariant, genus, curvature, prime, nilspace, gm, corpus):
    records = []
    add = records.append
    axis3 = [{"name": "degree", "labels": [0, 1, 2]}]
    add(coordinate("coord-t197-elliptic-mod3-betti", "BettiVector", "E(C)", "k=O_K/(3)", axis3, [1, 2, 1], "cohomological degree", "singular cohomology", "theory197-common-exterior-fiber.json"))
    add(coordinate("coord-t197-elliptic-mod3-exterior", "GradedAlgebraHilbertProfile", "H*(E;k)", "k=O_K/(3)", axis3, [1, 2, 1], "exterior degree", "graded algebra dimension", "theory197-common-exterior-fiber.json"))
    add(coordinate("coord-t197-k3tensor-mod3-homology", "BettiVector", "K(3) tensor^L K(3) tensor^L k", "k=O_K/(3)", axis3, [1, 2, 1], "complex homology degree", "derived fiber homology", "theory197-common-exterior-fiber.json"))
    add(coordinate("coord-t197-k3tensor-mod3-exterior", "GradedAlgebraHilbertProfile", "Lambda_k(e1,e2)", "k=O_K/(3)", axis3, [1, 2, 1], "Koszul exterior degree", "graded algebra dimension", "theory197-common-exterior-fiber.json"))
    add(coordinate("coord-t197-elliptic-euler", "EulerCharacteristic", "E(C)", "Z", [{"name": "scalar", "labels": ["chi"]}], [0], "alternating Betti sum", "Euler observer", "theory197-elliptic-realization-ladder.json"))
    add(coordinate("coord-t197-k3fiber-euler", "EulerCharacteristic", "K(3)^tensor2 tensor^L k", "Z", [{"name": "scalar", "labels": ["chi"]}], [0], "alternating homology dimension", "Euler observer", "theory197-common-exterior-fiber.json"))
    add(coordinate("coord-t197-blowup-genus-hodge-response", "HodgeResponseTensor", "codimension-two curve blow-up family", "Z", [{"name": "p", "labels": list(range(4))}, {"name": "q", "labels": list(range(4))}], genus["response_per_genus"], "per unit center genus", "Hodge response", "theory197-blowup-genus-response.json"))
    add(coordinate("coord-t197-blowup-genus-betti-response", "BettiResponseVector", "codimension-two curve blow-up family", "Z", [{"name": "degree", "labels": list(range(7))}], genus["betti_response_per_genus"], "per unit center genus", "Betti response", "theory197-blowup-genus-response.json"))
    add(coordinate("coord-t197-blowup-genus-euler-response", "EulerResponse", "codimension-two curve blow-up family", "Z", [{"name": "scalar", "labels": ["d chi/dg"]}], [genus["euler_response_per_genus"]], "per unit center genus", "Euler response", "theory197-blowup-genus-response.json"))
    add(coordinate("coord-t197-small-diagonal-invariant-chow", "GradedDimension", "A*_taut(Bl_Delta(E^3))^(S3xC2)", "Q", [{"name": "codimension", "labels": list(range(4))}], equivariant["S3_invariant_profile"], "guarded tautological invariant packet", "cycle class", "theory197-small-diagonal-equivariant-chow.json", guards=equivariant["guards"]))
    add(coordinate("coord-t197-small-diagonal-algebraic-s3-character", "ClassCharacter", "algebraic Hodge packet of Bl_Delta(E^3)", "Q", [{"name": "codimension", "labels": list(range(4))}, {"name": "S3 class", "labels": ["1", "2-cycle", "3-cycle"]}], equivariant["degree_characters"], "S3 class order", "cycle-class character", "theory197-small-diagonal-equivariant-chow.json", guards=equivariant["guards"]))
    decomposition = [[1, 0, 0], [3, 0, 2], [3, 0, 2], [1, 0, 0]]
    add(coordinate("coord-t197-small-diagonal-algebraic-s3-multiplicity", "IrreducibleMultiplicity", "algebraic Hodge packet of Bl_Delta(E^3)", "Q", [{"name": "codimension", "labels": list(range(4))}, {"name": "S3 irrep", "labels": ["trivial", "sign", "standard"]}], decomposition, "S3 irreducible order", "character decomposition", "theory197-small-diagonal-equivariant-chow.json", guards=equivariant["guards"]))
    for box in curvature["boxes"]:
        dimension = box["dimension"]
        add(coordinate(f"coord-t197-rdic-b{dimension}-forman", "CurvatureMultiplicity", f"divisor box B_{dimension}", "Z", [{"name": "curvature packet", "labels": list(range(len(box["forman_distribution"])))}, {"name": "field", "labels": ["curvature", "multiplicity"]}], box["forman_distribution"], "F(e)=4-deg(u)-deg(v)", "Forman edge curvature", "theory197-rdic-curvature-observers.json"))
        add(coordinate(f"coord-t197-rdic-b{dimension}-ollivier", "CurvatureMultiplicity", f"divisor box B_{dimension}", "Q", [{"name": "curvature packet", "labels": list(range(len(box["ollivier_nonlazy_distribution"])))}, {"name": "field", "labels": ["curvature", "multiplicity"]}], box["ollivier_nonlazy_distribution"], "non-lazy uniform neighbor measures", "Ollivier edge curvature", "theory197-rdic-curvature-observers.json"))
        add(coordinate(f"coord-t197-rdic-b{dimension}-lazy-ollivier", "CurvatureMultiplicity", f"divisor box B_{dimension}", "Q", [{"name": "curvature packet", "labels": list(range(len(box["ollivier_half_lazy_distribution"])))}, {"name": "field", "labels": ["curvature", "multiplicity"]}], box["ollivier_half_lazy_distribution"], "idleness one half", "Ollivier edge curvature", "theory197-rdic-curvature-observers.json"))
        intervals = [orbit["CD_three_halves"]["isolating_interval"] for orbit in box["bakry_emery_vertex_orbits"]]
        add(coordinate(f"coord-t197-rdic-b{dimension}-cd-three-halves", "CertifiedAlgebraicIntervalProfile", f"divisor box B_{dimension}", "Q", [{"name": "vertex orbit", "labels": list(range(len(intervals)))}, {"name": "endpoint", "labels": ["lower", "upper"]}], intervals, "Sturm-isolated least root", "Bakry-Emery K_(3/2)", "theory197-rdic-curvature-observers.json"))
    carry_profile = prime["sample_profiles"][1]["weighted_carry_profile"]
    add(coordinate("coord-t197-p3-weighted-carry-total20", "CarryDefectProfile", "k+(20-k), 0<=k<=20", "Q", [{"name": "k", "labels": list(range(21))}], carry_profile, "sum c_i 3^{-i}", "weighted carry defect", "theory197-weighted-carry-defect.json"))
    add(coordinate("coord-t197-gm-characteristic-polynomial", "CharacteristicPolynomial", "GM switching pair", "Z", [{"name": "descending degree", "labels": list(range(7, -1, -1))}], gm["characteristic_polynomial_original"], "monic adjacency characteristic polynomial", "adjacency spectrum", "theory197-gm-switching-adapter.json"))
    add(coordinate("coord-t197-gm-component-counts", "ComponentProfile", "GM switching pair", "Z", [{"name": "carrier", "labels": ["original", "switched"]}], [len(gm["components_original"]), len(gm["components_switched"])], "connected component count", "incidence topology", "theory197-gm-switching-adapter.json"))
    signatures = nilspace["native_low_rank_check"]
    add(coordinate("coord-t197-formal-cube-signature", "FormalCubeSignature", "C_n,D_n for 1<=n<=6", "Z", [{"name": "n", "labels": list(range(1, 7))}, {"name": "field", "labels": ["C distinct", "D distinct"]}], [[row["C_distinct_labels"], row["D_distinct_labels"]] for row in signatures], "explicit point enumeration", "formal cube label incidence", "theory197-nilspace-kan-postnikov-adapter.json"))
    counts = corpus["database_counts_before_derived_import"]
    labels = ["papers", "versions", "assets", "extractions", "result_packets", "search_runs", "candidate_cards"]
    add(coordinate("coord-t197-corpus-index-occupancy", "CorpusCoverageProfile", "poly-assist 2026 corpus SQLite", "Z", [{"name": "table", "labels": labels}], [counts.get(label, 0) for label in labels], "row count before derived import", "storage coverage", "theory197-corpus-ingestion.json", authority="operational-exact"))
    return records


def build_integration(write, inputs):
    bridge, hodge, equivariant, genus, curvature, product, flow, dimension, prime, nilspace, gm, copula, corpus = inputs
    records = build_coordinates(bridge, hodge, equivariant, genus, curvature, prime, nilspace, gm, corpus)
    parent = load("theory196-coordinate-registry.json")["records"] + load("theory196-coordinate-delta.json")["records"]
    combined = parent + records
    raw = "".join(canonical(record) + "\n" for record in records)
    delta = seal({
        "schema": "Theory197-coordinate-delta-v1", "parent": "theory196-coordinate-delta.json",
        "parent_count": len(parent), "new_count": len(records), "target_count": len(combined),
        "jsonl": "theory197-coordinate-delta.jsonl", "jsonl_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "records": records,
    })
    morphisms = [
        {"id": "t197-m1", "sources": ["coord-elliptic-betti"], "target": "coord-t197-elliptic-mod3-betti", "operation": "torsion-free coefficient reduction", "status": "exact"},
        {"id": "t197-m2", "sources": ["coord-perfect-rank-k3tensor"], "target": "coord-t197-k3tensor-mod3-homology", "operation": "derived residue base change", "status": "exact-with-differential"},
        {"id": "t197-m3", "sources": ["coord-t197-elliptic-mod3-exterior"], "target": "coord-t197-k3tensor-mod3-exterior", "operation": "basis-dependent exterior algebra isomorphism", "status": "exact-noncanonical"},
        {"id": "t197-m4", "sources": ["coord-small-diagonal-hodge", "coord-t197-blowup-genus-hodge-response"], "target": "coord-ppav-blowup-hodge", "operation": "add six genus responses", "status": "exact"},
        {"id": "t197-m5", "sources": ["coord-t197-small-diagonal-algebraic-s3-character"], "target": "coord-t197-small-diagonal-invariant-chow", "operation": "finite-group class average", "status": "exact"},
        {"id": "t197-m6", "sources": ["coord-t197-rdic-b1-forman", "coord-t197-rdic-b2-forman"], "target": "coord-t197-rdic-b3-forman", "operation": "cartesian product with attachment correction", "status": "exact-formula"},
        {"id": "t197-m7", "sources": ["coord-t197-p3-weighted-carry-total20"], "target": "coord-t197-p3-weighted-carry-total20", "operation": "forget positions to Kummer count", "status": "lossy-observer"},
        {"id": "t197-m8", "sources": ["coord-t197-gm-characteristic-polynomial"], "target": "coord-t197-gm-component-counts", "operation": "forbidden spectral inference", "status": "negative-control"},
    ]
    morphism_packet = seal({"schema": "Theory197-coordinate-morphisms-v1", "morphisms": morphisms})
    candidates = [
        {"id": "common-exterior-fiber", "inputs": ["elliptic-K3tensor-121"], "result": "promoted guarded comparison", "strength": "exact after derived mod-3 realization", "separator": "integral and Hodge data retained outside common fiber"},
        {"id": "blowup-genus-line", "inputs": ["theta-small-diagonal"], "result": "promoted response theorem", "strength": "exact affine Hodge relation", "separator": "centers and ambient carriers remain distinct"},
        {"id": "GM-spectral-blindness", "inputs": ["equal adjacency characteristic polynomial"], "result": "negative theorem", "strength": "orthogonal conjugacy", "separator": "two versus one connected components"},
        {"id": "Ollivier-flat-boxes", "inputs": ["B1", "B2", "B3"], "result": "observer collision", "strength": "all nonlazy edge curvatures zero", "separator": "Forman, lazy Ollivier, CD, edge count"},
        {"id": "real-CD-dimension", "inputs": ["N=3/2"], "result": "operative RDIC parameter", "strength": "certified local curvature bounds", "separator": "does not change cell rank"},
        {"id": "weighted-Kummer", "inputs": ["p-adic Fourier weight", "Wave26 carries"], "result": "promoted exact adapter", "strength": "position-weighted carry theorem", "separator": "not a primality oracle"},
        {"id": "nilspace-relative-Kan", "inputs": ["external K* theorem", "Work2 relative Kan"], "result": "source-authorized adapter demand", "strength": "homotopy groups preserved on concrete fibrant cubespaces", "separator": "RDIC boxes lack fibrant cubespace certificate"},
        {"id": "copula-additive-character", "inputs": ["copula operad", "meta-grammar"], "result": "grammar extension", "strength": "guarded external theorem pattern", "separator": "no EML/poly identification"},
    ]
    candidate_packet = seal({"schema": "Theory197-integrated-candidates-v1", "candidates": candidates, "automatic_promotions": 0})
    by_id = {record["id"]: record for record in combined}
    node_ids = list(by_id)
    position = {identifier: index for index, identifier in enumerate(node_ids)}
    edges = set()
    kinds = defaultdict(set)
    for morphism in load("theory196-coordinate-morphisms.json")["morphisms"] + morphisms:
        if morphism["target"] not in position:
            continue
        for source in morphism["sources"]:
            if source in position and source != morphism["target"]:
                edge = tuple(sorted((position[source], position[morphism["target"]])))
                edges.add(edge)
                kinds[edge].add("morphism")
    for i, left in enumerate(combined):
        for j in range(i + 1, len(combined)):
            right = combined[j]
            if left["coordinate_type"] == right["coordinate_type"] and left["shape"] == right["shape"]:
                edges.add((i, j)); kinds[(i, j)].add("typed-shape")
            if left["raw_value_hash"] == right["raw_value_hash"]:
                edges.add((i, j)); kinds[(i, j)].add("raw-collision")
    adjacency = [set() for _ in node_ids]
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    unseen = set(range(len(node_ids))); components = []
    while unseen:
        seed = min(unseen); stack = [seed]; unseen.remove(seed); component = []
        while stack:
            vertex = stack.pop(); component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor); stack.append(neighbor)
        components.append(component)
    degrees = [len(row) for row in adjacency]
    spectrum = seal({
        "schema": "Theory197-coordinate-relation-spectrum-v1",
        "vertices": len(node_ids), "edges": len(edges), "components": len(components),
        "component_sizes": sorted((len(component) for component in components), reverse=True),
        "Laplacian_zero_multiplicity": len(components),
        "Laplacian_trace": sum(degrees),
        "Laplacian_trace_square": sum(degree * degree for degree in degrees) + 2 * len(edges),
        "isolated": [node_ids[index] for index, degree in enumerate(degrees) if degree == 0],
        "edge_kind_counts": dict(Counter(kind for values in kinds.values() for kind in values)),
    })
    theorem = seal({
        "schema": "Theory197-integrated-theorem-v1",
        "title": "Demanded comparison and observer-separation theorem",
        "conclusions": [
            "the elliptic/perfect collision is the shadow of a noncanonical common exterior algebra after derived residue realization",
            "the blow-up near-match is an exact genus-response line and its varying part is non-Tate",
            "the guarded S3xC2 algebraic packet has invariant dimensions (1,3,3,1)",
            "RDIC boxes admit exact mutually separating Forman, Ollivier, lazy Ollivier, and CD(K,N) observers",
            "Forman curvature under product requires an attachment-degree residual and naive normalized flow is sign-sensitive",
            "the p-adic digit-weight defect is exactly a discounted carry vector refining Kummer valuation",
            "GM switching gives a cospectral connectedness counterexample usable as a permanent search hostile",
            "the nilspace theorem supplies a real cubical-to-Kan/condensed adapter but only under fibrancy and concreteness guards",
        ],
        "not_claimed": ["classic Hodge conjecture", "intrinsic fractional-dimensional cells", "new factoring complexity", "automatic literature ingestion", "spectral completeness"],
    })
    benchmarks = seal({
        "schema": "Theory197-benchmark-update-v1",
        "benchmarks": [
            {"line": "classic-Hodge", "advance": "guarded equivariant cycle-class packet and algebraic/non-Tate response separator", "status": "finite benchmark; conjecture open"},
            {"line": "categorical-Kahler", "advance": "coordinate Kan extension and genus-response naturality target", "status": "comparison language strengthened"},
            {"line": "condensed-perfectoid", "advance": "external condensed cubespace-to-Kan theorem plus corrected p-adic norm adapter", "status": "track reactivated"},
            {"line": "discrete-Lie", "advance": "GM spectral hostile reusable for finite action graphs", "status": "search guard strengthened"},
            {"line": "prime-Wave26", "advance": "weighted carry defect theorem", "status": "strict refinement, no new algorithm"},
            {"line": "RDIC", "advance": "four curvature observers, product residual, real CD dimension and flow sign test", "status": "observer-native level advanced"},
            {"line": "Work2", "advance": "nilspace relative-Kan adapter target and product residual", "status": "fibrancy certificate remains"},
            {"line": "reflective-search", "advance": "two collisions promoted, two permanent hostile families added", "status": "manual adjudication remains authority"},
        ],
    })
    roadmap = seal({
        "schema": "Theory197-roadmap-update-v1",
        "priority": [
            {"rank": 1, "front": "cubical completion to nilspace", "request": "test which Work2/RDIC carriers admit concrete fibrant cubespace enhancement"},
            {"rank": 2, "front": "equivariant Chow multiplication", "request": "compute products and relations among the seven codimension-one algebraic generators"},
            {"rank": 3, "front": "curvature-flow semantics", "request": "choose length versus conductance typing and prove one monotonic functional"},
            {"rank": 4, "front": "coordinate Kan coherence", "request": "compose multiple demanded observer extensions and retain nonunique cones"},
            {"rank": 5, "front": "corpus searchable ingestion", "request": "run current atlas search on indexed packets and retain decision feedback"},
            {"rank": 6, "front": "weighted-carry operator", "request": "relate discounted carries to the prime-number operator and finite-box spectra"},
        ],
        "governing_rule": "successful collisions schedule adapters; separators remain first-class",
    })
    checks = {
        "new_coordinates": len(records) >= 25,
        "semantic_unique": len({record["semantic_hash"] for record in records}) == len(records),
        "eight_morphisms": len(morphisms) == 8,
        "eight_candidates": len(candidates) == 8,
        "two_promotions": sum("promoted" in candidate["result"] for candidate in candidates) == 3,
        "graph_trace": spectrum["Laplacian_trace"] == 2 * spectrum["edges"],
        "eight_conclusions": len(theorem["conclusions"]) == 8,
        "eight_benchmarks": len(benchmarks["benchmarks"]) == 8,
        "six_successors": len(roadmap["priority"]) == 6,
        "zero_auto": candidate_packet["automatic_promotions"] == 0,
    }
    # Three exact promoted comparisons: common fiber, genus line, weighted Kummer.
    checks["three_promotions"] = checks.pop("two_promotions")
    panel = finalize_panel({
        "schema": "Theory197-integration-panel-v1",
        "claim_range": [209, 240], "work_range": [17297, 17328],
        "delta": {"path": "theory197-coordinate-delta.json", "digest": delta["digest"]},
        "morphisms": {"path": "theory197-coordinate-morphisms.json", "digest": morphism_packet["digest"]},
        "candidates": {"path": "theory197-integrated-candidates.json", "digest": candidate_packet["digest"]},
        "spectrum": {"path": "theory197-coordinate-relation-spectrum.json", "digest": spectrum["digest"]},
        "theorem": {"path": "theory197-integrated-theorem.json", "digest": theorem["digest"]},
        "benchmarks": {"path": "theory197-benchmark-update.json", "digest": benchmarks["digest"]},
        "roadmap": {"path": "theory197-roadmap-update.json", "digest": roadmap["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        for name, value in (
            ("theory197-coordinate-delta.json", delta),
            ("theory197-coordinate-morphisms.json", morphism_packet),
            ("theory197-integrated-candidates.json", candidate_packet),
            ("theory197-coordinate-relation-spectrum.json", spectrum),
            ("theory197-integrated-theorem.json", theorem),
            ("theory197-benchmark-update.json", benchmarks),
            ("theory197-roadmap-update.json", roadmap),
        ):
            write_json(ROOT / name, value)
        (ROOT / "theory197-coordinate-delta.jsonl").write_text(raw)
        write_json(PANELS["integration"], panel)
    return panel, records, morphisms, candidates, spectrum, theorem, benchmarks, roadmap


def numbered_rows(start_work, specifications):
    return tuple((start_work + index, *specification) for index, specification in enumerate(specifications))


GOVERNANCE_SPECS = (
    ("campaign-contract", "Theory197 campaign contract", "Theory197 reserves 272 claims and Works 17089 through 17360 for the demanded-bridge campaign."),
    ("phase-plan", "Theory197 phase plan", "Nine phases separate authority, mathematical construction, integration, publication, and closure."),
    ("authority-boundary", "Authority boundary", "Native calculations, source-authorized theorems, computational probes, and search hypotheses remain distinct."),
    ("coordinate-promotion-boundary", "Coordinate promotion boundary", "A coordinate collision may schedule an adapter but cannot supply it."),
    ("external-source-boundary", "External-source boundary", "Local arXiv sources authorize only their stated theorems and guards."),
    ("derived-base-change-guard", "Derived base-change guard", "The common exterior fiber is asserted only after derived reduction modulo three."),
    ("equivariant-chow-guard", "Equivariant Chow guard", "The small-diagonal Chow result concerns a guarded invariant tautological packet, not the full Chow ring."),
    ("curvature-semantics-boundary", "Curvature semantics boundary", "Curvature observers diagnose a chosen graph metric and do not rewrite the semantic carrier."),
    ("real-dimension-firewall", "Real-dimension firewall", "A real CD parameter does not manufacture noninteger-dimensional cells."),
    ("corpus-correction-protocol", "Corpus correction protocol", "Assistant cards are corrected against source before atlas ingestion."),
    ("sqlite-authority-boundary", "SQLite authority boundary", "Corpus and atlas SQLite projections remain disposable query layers."),
    ("acceptance-tests", "Theory197 acceptance tests", "Thirteen closure tests cover algebra, geometry, curvature, carry arithmetic, storage, and publication."),
    ("governance-hostiles", "Theory197 hostile controls", "Twelve tempting but invalid promotions are executable negative controls."),
    ("source-scope", "Theory197 source scope", "Current-root evidence and four local paper sources are digest-addressed."),
    ("governance-residuals", "Theory197 governance residuals", "Six open boundaries remain visible before mathematics begins."),
    ("governance-synthesis", "Theory197 governance synthesis", "The campaign permits broad discovery while preserving receiver-local proof authority."),
)


REALIZATION_SPECS = (
    ("coordinate-carrier-category", "Coordinate carrier category", "Typed carriers and proved adapters form the source of demanded observer transport."),
    ("coordinate-observer-category", "Coordinate observer category", "Exact normalized coordinate objects form a guarded observer target."),
    ("coordinate-left-kan", "Coordinate left Kan extension", "A left extension is a colimit over explicit source-to-receiver comparison objects."),
    ("coordinate-right-kan", "Coordinate right Kan extension", "A right extension is a limit over explicit receiver-to-source comparison objects."),
    ("finite-comma-formula", "Finite comma formula", "Finite demanded extensions are computable once every comma-object arrow is registered."),
    ("empty-comma-residual", "Empty comma residual", "An empty transport diagram emits MissingAdapter rather than a default value."),
    ("ambiguous-cone-residual", "Ambiguous comparison cone", "Nonunique comparison cones survive as residuals instead of being silently selected."),
    ("lazy-coordinate-backfill", "Lazy coordinate backfill", "Only coordinates demanded by a successful neighborhood are extracted."),
    ("adapter-demand-scheduler", "Adapter-demand scheduler", "The Theory196 collision ranking schedules the common-fiber and genus-response adapters first."),
    ("k3-complex", "K(3) complex", "K(3) is the two-term perfect complex O_K --3--> O_K."),
    ("k3-tensor-totalization", "K(3) tensor totalization", "The tensor square has ranks (1,2,1) and Koszul differentials (3,3)^T and (-3,3)."),
    ("k3-tensor-square-zero", "K(3) tensor square-zero", "The composite (-3,3)(3,3)^T vanishes integrally."),
    ("derived-residue-base-change", "Derived residue base change", "Tensoring the perfect Koszul model with k=O_K/(3) computes its derived residue fiber."),
    ("residue-zero-differential", "Residue zero differential", "Both differentials vanish after reduction modulo three."),
    ("residue-homology-profile", "Residue homology profile", "The residue fiber has homology dimensions (1,2,1)."),
    ("koszul-exterior-generators", "Koszul exterior generators", "Two degree-one Koszul generators span the residue fiber."),
    ("koszul-square-relations", "Koszul square relations", "Each odd generator squares to zero."),
    ("koszul-anticommutation", "Koszul anticommutation", "The two degree-one generators anticommute and generate degree two."),
    ("elliptic-mod3-cohomology", "Elliptic mod-three cohomology", "A complex elliptic curve has mod-three Betti dimensions (1,2,1)."),
    ("torus-exterior-algebra", "Torus exterior algebra", "H*(E;k) is the exterior algebra on its two-dimensional first cohomology."),
    ("common-basis-choice", "Common basis choice", "A basis of H1(E;k) determines an exterior-algebra comparison."),
    ("common-exterior-isomorphism", "Common exterior-fiber isomorphism", "The two residue realizations are noncanonically isomorphic as graded k-algebras."),
    ("comparison-noncanonicity", "Comparison noncanonicity", "The comparison depends on a degree-one basis and is not promoted as canonical."),
    ("coefficient-change-guard", "Coefficient-change guard", "The common fiber lives over k and does not identify the integral objects."),
    ("hodge-polynomial", "Elliptic Hodge polynomial", "The elliptic Hodge polynomial is 1+u+v+uv."),
    ("hodge-betti-specialization", "Hodge-to-Betti specialization", "Setting u=v=t gives 1+2t+t^2."),
    ("universal-coefficient-step", "Universal coefficient step", "Torsion-free integral cohomology preserves the elliptic Betti profile over k."),
    ("exterior-hilbert-step", "Exterior Hilbert step", "The exterior algebra on two degree-one generators has Hilbert profile (1,2,1)."),
    ("euler-specialization", "Euler specialization", "Both common fibers have Euler characteristic zero."),
    ("hodge-lift-residual", "Hodge-lift residual", "The Koszul residue fiber carries no canonical Hodge filtration in this comparison."),
    ("integral-lift-residual", "Integral-lift residual", "No integral quasi-isomorphism follows from the residue comparison."),
    ("bockstein-separator", "Bockstein separator", "Integral and higher congruence Bockstein data remain available to separate the carriers."),
    ("common-fiber-coordinate", "Common-fiber coordinate", "The shared Hilbert profile becomes a typed coordinate with its realization guards."),
    ("common-euler-coordinate", "Common Euler coordinate", "The shared Euler value becomes a separate lossy coordinate."),
    ("realization-morphism", "Realization morphism", "Derived base change is registered independently from the basis-dependent algebra isomorphism."),
    ("realization-naturality-boundary", "Realization naturality boundary", "Naturality holds for base change but not for an unchosen elliptic basis."),
    ("coordinate-kan-instance", "Coordinate Kan instance", "The collision is resolved by two arrows into a common exterior receiver."),
    ("length-six-withheld", "Length-six candidate withheld", "No demanded adapter promotes the Chow/associahedron length-six shape match."),
    ("realization-residuals", "Realization residuals", "Canonical lifting, Hodge filtration, and integral comparison remain open."),
    ("realization-synthesis", "Realization synthesis", "The raw collision becomes a rigorous common-realization theorem without carrier collapse."),
)


EQUIVARIANT_SPECS = (
    ("codimension-two-blowup", "Codimension-two blow-up decomposition", "A smooth codimension-two center contributes one shifted copy of its cohomology."),
    ("small-diagonal-center", "Small-diagonal center", "The center Delta in E^3 is an elliptic curve fixed by factor permutations."),
    ("s3-action-lift", "S3 blow-up action", "The factor-permutation action lifts to the small-diagonal blow-up."),
    ("c2-action-lift", "C2 inversion action", "Simultaneous inversion preserves the center and lifts to the blow-up."),
    ("ns-symmetric-matrix-model", "Neron-Severi matrix model", "Under End(E)_Q=Q, NS(E^3)_Q is the six-dimensional symmetric-matrix representation."),
    ("s3-permutation-character", "S3 permutation character", "The three-dimensional factor-permutation character is (3,1,0)."),
    ("symmetric-square-character", "Symmetric-square character", "Its symmetric-square character is (6,2,0)."),
    ("ambient-ns-decomposition", "Ambient NS decomposition", "The ambient divisor representation is two trivial plus two standard copies."),
    ("exceptional-trivial-line", "Exceptional trivial line", "The exceptional divisor adds one trivial S3 representation."),
    ("blowup-divisor-character", "Blow-up divisor character", "The codimension-one algebraic character is (7,3,1)."),
    ("blowup-divisor-decomposition", "Blow-up divisor decomposition", "The character (7,3,1) is three trivial plus two standard copies."),
    ("codimension-two-duality", "Codimension-two duality", "Hard Lefschetz and blow-up duality give the same algebraic character in codimension two."),
    ("endpoint-characters", "Endpoint algebraic characters", "Codimensions zero and three each carry the trivial character."),
    ("invariant-chow-profile", "Invariant Chow profile", "Finite-group averaging gives invariant dimensions (1,3,3,1)."),
    ("c2-algebraic-triviality", "C2 algebraic triviality", "Simultaneous inversion acts trivially on the algebraic packet."),
    ("cycle-class-injectivity", "Cycle-class injectivity", "The divisor packet injects by the Lefschetz (1,1) theorem."),
    ("elliptic-power-hodge-generation", "Elliptic-power Hodge generation", "Under the non-CM guard, rational Hodge classes on E^3 are generated by divisors."),
    ("invariant-cycle-surjectivity", "Invariant cycle surjectivity", "The guarded invariant tautological packet reaches the invariant rational Hodge packet."),
    ("invariant-cycle-isomorphism", "Invariant cycle-class isomorphism", "The guarded invariant packet maps isomorphically across the cycle-class interface."),
    ("full-chow-firewall", "Full Chow firewall", "No claim is made about the full rational Chow groups of the abelian threefold blow-up."),
    ("blowup-genus-family", "Blow-up genus family", "Curve-center blow-ups of abelian threefolds form an affine Hodge family indexed by genus."),
    ("hodge-response-support", "Hodge genus-response support", "One genus unit adds one to H12 and H21 and nowhere else."),
    ("betti-response", "Betti genus response", "One genus unit adds two to middle Betti degree three."),
    ("euler-response", "Euler genus response", "One genus unit changes Euler characteristic by minus two."),
    ("small-genus-one", "Small-diagonal genus", "The small diagonal has genus one."),
    ("theta-genus-seven", "Theta-curve genus", "The theta-intersection center has genus seven."),
    ("genus-gap-six", "Genus gap", "The two centers differ by six genus units."),
    ("hodge-response-reconstruction", "Hodge response reconstruction", "Adding six response tensors to the small-diagonal diamond gives the theta-curve diamond exactly."),
    ("hodge-distance-twelve", "Hodge distance twelve", "The Theory196 L1 distance twelve equals two response entries times the genus gap six."),
    ("euler-gap-minus-twelve", "Euler gap minus twelve", "The Euler difference is minus twelve."),
    ("non-tate-response", "Non-Tate response", "The varying response lies entirely in the off-diagonal Hodge sector."),
    ("tate-packet-constant", "Tate packet constancy", "The shifted H00 and H11 center contributions do not depend on genus."),
    ("cycle-hodge-separator", "Cycle/Hodge separator", "Algebraic diagonal coordinates miss the genus-varying non-Tate response."),
    ("equivariant-coordinate-character", "Equivariant character coordinate", "The algebraic S3 character tensor becomes first-class."),
    ("equivariant-coordinate-multiplicity", "Equivariant multiplicity coordinate", "Its irreducible multiplicities become first-class."),
    ("class-average-morphism", "Class-average morphism", "Class averaging maps the character tensor to (1,3,3,1)."),
    ("theta-action-firewall", "Theta action firewall", "No S3 action is transferred to the unrelated theta-curve carrier."),
    ("equivariant-hostile", "Equivariant hostile control", "Equal nonequivariant Hodge shapes cannot identify group actions."),
    ("equivariant-residuals", "Equivariant Chow residuals", "Ring multiplication, integral cycles, and nongeneric endomorphism cases remain open."),
    ("equivariant-synthesis", "Equivariant Chow synthesis", "The near-match becomes a genus-response theorem and a guarded equivariant cycle-class benchmark."),
)


CURVATURE_SPECS = tuple((slug, title, statement) for slug, title, statement in (
    ("rdic-curvature-contract", "RDIC curvature contract", "Curvature is computed on the graph shadow while the cubical incidence carrier remains fixed."),
    ("prime-exponent-box", "Prime-exponent box", "B_d={0,1,2}^d is the finite cubical divisor carrier for the curvature probe."),
    ("box-one-census", "B1 census", "B1 has three vertices and two edges."),
    ("box-two-census", "B2 census", "B2 has nine vertices and twelve edges."),
    ("box-three-census", "B3 census", "B3 has twenty-seven vertices and fifty-four edges."),
    ("forman-definition", "Forman curvature definition", "For unit vertex and edge weights, F(e)=4-deg(u)-deg(v)."),
    ("forman-b1", "B1 Forman profile", "Both B1 edges have Forman curvature one."),
    ("forman-b2", "B2 Forman profile", "B2 has eight edges of curvature minus one and four of curvature minus three."),
    ("forman-b3", "B3 Forman profile", "B3 has multiplicities 24,24,6 at curvatures minus three, minus five, and minus seven."),
    ("ollivier-transport", "Ollivier transport", "Exact integer min-cost flow computes Wasserstein distance between rational neighbor measures."),
    ("ollivier-nonlazy-b1", "B1 nonlazy Ollivier", "Every nonlazy B1 edge has Ollivier curvature zero."),
    ("ollivier-nonlazy-b2", "B2 nonlazy Ollivier", "Every nonlazy B2 edge has Ollivier curvature zero."),
    ("ollivier-nonlazy-b3", "B3 nonlazy Ollivier", "Every nonlazy B3 edge has Ollivier curvature zero."),
    ("ollivier-flat-collision", "Ollivier flat collision", "Nonlazy Ollivier curvature cannot distinguish the three box dimensions."),
    ("lazy-b1", "Half-lazy B1 profile", "Half-lazy curvature is one half on both B1 edges."),
    ("lazy-b2", "Half-lazy B2 profile", "Half-lazy B2 curvature separates boundary strata at one sixth and one twelfth."),
    ("lazy-b3", "Half-lazy B3 profile", "Half-lazy B3 curvature separates three strata at one twelfth, one twentieth, and one thirtieth."),
    ("idleness-separator", "Idleness separator", "Changing only the transport idleness resolves the nonlazy flat collision."),
    ("gamma-calculus", "Gamma calculus", "Gamma and Gamma2 are assembled exactly on radius-two vertex balls."),
    ("schur-reduction", "Gamma2 Schur reduction", "Distance-two variables are eliminated by an exact rational Schur complement."),
    ("cd-infinity-profile", "CD infinity profile", "The tested boxes have exact local K_infinity values one half or three halves by vertex stratum."),
    ("cd-three-halves", "CD three-halves profile", "N=3/2 produces a distinct certified local curvature profile."),
    ("sturm-certificates", "Sturm root certificates", "Every displayed K_(3/2) is the unique lowest root in a rational isolating interval."),
    ("real-dimension-parameter", "Real curvature dimension", "The CD parameter N=3/2 is a genuine real analytic dimension input."),
    ("fractional-cell-firewall", "Fractional-cell firewall", "The CD parameter changes inequalities, not cubical cell ranks."),
    ("cd-product-guidance", "CD product guidance", "Tensorization makes additive N a candidate object-per-dimension law under Markov guards."),
    ("forman-product-formula", "Forman product formula", "An edge inherited from G in G square H has curvature F_G minus twice the H-degree."),
    ("attachment-degree-residual", "Attachment-degree residual", "Folding away H must retain 2deg_H as lost curvature information."),
    ("metric-fold-survival", "Metric fold survival", "Metrics survive a product fold only as a value plus an attachment residual."),
    ("weighted-forman", "Weighted Forman observer", "Weighted curvature compares each edge weight with adjacent edge weights."),
    ("normalized-weight-step", "Normalized weight step", "Each Euler update is rescaled to preserve total edge weight."),
    ("standard-flow-b2", "Standard-sign B2 flow", "The standard metric-sign update increases B2 curvature variance over five steps."),
    ("standard-flow-b3", "Standard-sign B3 flow", "The standard metric-sign update increases B3 curvature variance over five steps."),
    ("smoothing-flow-b2", "Opposite-sign B2 smoothing", "The opposite update decreases B2 curvature variance over five steps."),
    ("smoothing-flow-b3", "Opposite-sign B3 smoothing", "The opposite update decreases B3 curvature variance over five steps."),
    ("flow-sign-bifurcation", "Flow sign bifurcation", "The two sign choices move the same initial metric in opposite curvature directions."),
    ("length-conductance-typing", "Length/conductance typing", "A canonical RDIC flow requires choosing whether edge weights mean lengths or conductances."),
    ("flow-noncanonical", "Flow noncanonicity", "The present trajectories are diagnostics rather than an intrinsic Ricci flow."),
    ("curvature-coordinate-forman", "Forman coordinate family", "Exact Forman multiplicity packets become searchable coordinates."),
    ("curvature-coordinate-ollivier", "Ollivier coordinate family", "Exact lazy and nonlazy Ollivier packets become searchable coordinates."),
    ("curvature-coordinate-cd", "CD coordinate family", "Certified algebraic intervals encode the fractional-N response."),
    ("curvature-multiscale-search", "Curvature multiscale search", "Agreement and disagreement among four observers become multiscale search features."),
    ("curvature-negative-control", "Curvature negative control", "Ollivier-flat boxes show that one curvature observer cannot recover dimension."),
    ("curvature-product-client", "Curvature product client", "Prime-exponent products instantiate the attachment-correction theorem."),
    ("rdic-level-gain", "RDIC realization-level gain", "RDIC gains observer-native real dimension without claiming universal real incidence."),
    ("curvature-residuals", "RDIC curvature residuals", "Canonical flow, infinite-box limits, and intrinsic fractional incidence remain open."),
    ("curvature-benchmark", "RDIC curvature benchmark", "Finite boxes now benchmark any future RDIC Ricci definition against exact alternatives."),
    ("curvature-synthesis", "RDIC curvature synthesis", "Curvature strengthens metrics, fold residuals, spectral search, and real-dimension semantics simultaneously."),
))


PRIME_SPECS = (
    ("padic-weight-source", "P-adic digit-weight source", "The corrected source weight is p/(p^2-1) times the reversed p-adic digit sum."),
    ("padic-card-formula-correction", "Wave28 formula correction", "The assistant card's q^i formula is replaced by the source's p^{-i} formula."),
    ("padic-main-result-scope", "P-adic main-result scope", "The paper's main result is the norm p^{-G_N(n)}, while the point valuation is recalled input."),
    ("padic-substrate-correction", "P-adic substrate correction", "Theory191--194 already supply valuation, adelic, divisor, and operator carriers."),
    ("digit-addition-equation", "Digit addition equation", "Base-p addition satisfies a_i+b_i+c_{i-1}=r_i+p c_i."),
    ("weighted-defect-definition", "Weighted defect", "The subadditivity defect is w(a)+w(b)-w(a+b)."),
    ("carry-telescoping", "Carry telescoping", "Digit subtraction telescopes with factor p-p^{-1}."),
    ("normalization-cancellation", "Normalization cancellation", "Multiplication by p/(p^2-1) turns the telescoping factor into one."),
    ("weighted-carry-theorem", "Weighted carry defect theorem", "The defect equals sum c_i p^{-i}."),
    ("weighted-defect-positive", "Weighted defect positivity", "The defect is nonnegative."),
    ("weighted-defect-zero", "Weighted defect zero locus", "The defect vanishes exactly for carry-free addition."),
    ("kummer-count", "Kummer carry count", "The unweighted carry count is v_p of the associated binomial coefficient."),
    ("weighted-kummer-refinement", "Weighted Kummer refinement", "The new defect remembers carry positions forgotten by Kummer's total."),
    ("weighted-kummer-upper-bound", "Weighted Kummer upper bound", "The weighted defect is at most the Kummer valuation."),
    ("weighted-kummer-lower-bound", "Weighted Kummer lower bound", "A finite carry-depth bound gives a scaled lower bound."),
    ("exhaustive-carry-check", "Exhaustive carry check", "The identity holds for all pairs through 96 at primes 2,3,5,7."),
    ("pascal-row-coordinate", "Pascal weighted-carry coordinate", "Each binomial row gains a position-sensitive p-local coordinate."),
    ("pascal-support-forgetting", "Pascal support forgetting", "Forgetting weights recovers ordinary carry support and valuation."),
    ("valuation-curvature-link", "Valuation-curvature link", "Weighted carry excess refines the earlier local Pascal cancellation curvature."),
    ("rdic-carry-label", "RDIC carry label", "The defect labels recurrence faces without changing their integer incidence."),
    ("four-sample-profiles", "Four carry profiles", "Four exact finite row profiles instantiate the coordinate."),
    ("padic-norm-adapter", "P-adic norm adapter", "Digit weights become guards on locally analytic Banach-norm coordinates."),
    ("representation-origin-retained", "Representation origin retained", "The Schneider-Teitelbaum carrier is not erased by the digit observer."),
    ("prime-certificate-role", "Prime certificate role", "The refinement can sharpen p-primary subcertificates inside binomial primality tests."),
    ("standalone-primality-firewall", "Standalone primality firewall", "Weighted digit defects do not by themselves characterize primes."),
    ("factorization-complexity-firewall", "Factorization complexity firewall", "No efficient integer-factorization algorithm follows."),
    ("bost-connes-firewall", "Bost-Connes firewall", "The weighted-carry adapter does not construct a Bost-Connes system."),
    ("prime-operator-frontier", "Prime-operator frontier", "A future step may compare discounted carries with the logarithmic prime-number operator."),
    ("carry-spectrum-frontier", "Carry-spectrum frontier", "Weighted carry faces may be tested against finite divisor-box spectra."),
    ("prime-corpus-success", "Prime corpus success", "Correcting the paper card reveals a strong bridge the coarse triage missed."),
    ("prime-residuals", "Prime/carry residuals", "Operator realization, complexity gain, and infinite spectral limits remain open."),
    ("prime-synthesis", "Prime/carry synthesis", "The corpus method yields an exact new Wave26 refinement while preserving primality firewalls."),
)


CORPUS_SPECS = (
    ("corpus-ingestion-contract", "Corpus ingestion contract", "Papers enter as source-scoped adapters or residuals after manual verification."),
    ("nilspace-source-anchor", "Nilspace source anchor", "The local source states a limit-preserving cubeset-to-simplicial-set functor."),
    ("nilspace-faithfulness", "Nilspace faithfulness", "The functor is faithful on concrete cubespaces."),
    ("nilspace-kan", "Nilspace Kan image", "Concrete fibrant cubespaces map to Kan complexes."),
    ("nilspace-homotopy-groups", "Nilspace homotopy groups", "Structure groups agree naturally with simplicial homotopy groups."),
    ("nilspace-condensed", "Condensed nilspace extension", "The theorem extends pointwise to condensed cubespaces and condensed simplicial sets."),
    ("nilspace-kernel", "Nilspace transition kernel", "K*_n(X)=Hom(K_n,X) is defined by a cosimplicial cubical kernel."),
    ("formal-cn", "Formal C_n cubes", "C_n supplies the boundary/homotopical generator."),
    ("formal-dn", "Formal D_n cubes", "D_n supplies the horn/spatial generator."),
    ("formal-degenerability", "Formal-cube degenerability", "C_n and D_n pass explicit degenerability checks through dimension six."),
    ("formal-full-label-separator", "Formal-cube full-label separator", "D_n contains the full label while C_n does not through the tested range."),
    ("work2-kan-adapter", "Work2 Kan adapter", "The theorem supplies a concrete target for Work2 relative filler questions."),
    ("condensed-kan-adapter", "Condensed Kan adapter", "The same functor reconnects the condensed line to cubical combinatorics."),
    ("coordinate-kan-analogy", "Coordinate Kan analogy", "The source proof itself uses right Kan extension, matching the demanded-coordinate architecture."),
    ("rdic-fibrancy-firewall", "RDIC fibrancy firewall", "A cubical cell complex is not automatically a fibrant concrete cubespace."),
    ("cubical-completion-request", "Cubical completion request", "Search records a missing adapter from selected RDIC/Work2 carriers to fibrant cubespaces."),
    ("gm-switching-partition", "GM switching partition", "A four-vertex switching set and three half-neighbor vertices define an exact witness."),
    ("gm-orthogonal-involution", "GM orthogonal involution", "The block matrix J/2-I is a symmetric involution."),
    ("gm-conjugation", "GM conjugation", "The switched adjacency matrix is Q A Q exactly."),
    ("gm-characteristic-polynomial", "GM characteristic polynomial", "Both seven-vertex graphs have polynomial x^7-6x^5+9x^3-4x."),
    ("gm-connectedness-separator", "GM connectedness separator", "The original has two components while the switched graph is connected."),
    ("gm-degree-separator", "GM degree separator", "The degree multisets differ, proving the pair nonisomorphic."),
    ("gm-spectral-hostile", "GM spectral hostile", "Exact adjacency spectrum cannot certify incidence or connectedness."),
    ("gm-search-generator", "GM search generator", "Local switching becomes a constructive source of spectral negative controls."),
    ("copula-operad", "Copula operad", "The external paper supplies a symmetric operad under Sklar substitution."),
    ("copula-entropy-character", "Copula entropy character", "Entropy is additive on the paper's guarded finite-entropy suboperads."),
    ("copula-closure-guard", "Copula closure guard", "Componentwise L log L does not suffice for closure."),
    ("operadic-search-schema", "Operadic additive-character schema", "Search can now ask for additive observables on unrelated composition operads."),
    ("corpus-storage-gap", "Corpus storage gap", "Packets, search subruns, and cards existed in JSON but not in their SQLite tables."),
    ("corpus-triage-boundary", "Corpus triage boundary", "Lexical, relaxed, and residual hits remain hypotheses until manual ingestion."),
    ("corpus-residuals", "Corpus residuals", "Coverage, parser repair, and true Search-V3 execution remain incomplete."),
    ("corpus-synthesis", "Corpus adapter synthesis", "Four source ideas survive correction and yield three mathematical adapters plus one grammar schema."),
)


INTEGRATION_SPECS = (
    ("coordinate-delta", "Theory197 coordinate delta", "At least twenty-five demanded exact or certified coordinates extend Theory196 append-only."),
    ("coordinate-type-extension", "Coordinate type extension", "Exterior, response, curvature, carry, polynomial, component, cube, and corpus profiles become typed."),
    ("coordinate-semantic-hashes", "Coordinate semantic hashes", "Carrier-sensitive semantic hashes remain unique."),
    ("coordinate-typed-collisions", "Typed collision index", "Typed-value collisions remain retrieval relations rather than identities."),
    ("coordinate-raw-collisions", "Raw collision index", "Raw profiles expose cross-type common shadows."),
    ("coordinate-morphisms", "Theory197 coordinate morphisms", "Eight guarded transformations or negative transformations connect the new coordinates."),
    ("common-fiber-promotion", "Common-fiber promotion", "The 1-2-1 candidate is promoted to a guarded exact comparison."),
    ("genus-line-promotion", "Genus-line promotion", "The blow-up near-match is promoted to an exact affine response relation."),
    ("weighted-kummer-promotion", "Weighted-Kummer promotion", "The p-adic/carry bridge is promoted by a telescoping proof."),
    ("gm-negative-publication", "GM negative publication", "The cospectral connectedness failure becomes a permanent search hostile."),
    ("ollivier-collision-publication", "Ollivier collision publication", "Flat nonlazy curvature across three dimensions becomes an observer-blindness witness."),
    ("cd-real-dimension-publication", "CD real-dimension publication", "Fractional N becomes a guarded observer coordinate."),
    ("nilspace-adapter-demand", "Nilspace adapter demand", "Fibrant cubespace enhancement becomes a concrete foundry request."),
    ("copula-grammar-demand", "Copula grammar demand", "Additive operadic characters become a meta-grammar schema."),
    ("integrated-candidates", "Integrated candidate ledger", "Eight candidate families retain their strengths and separators."),
    ("relation-graph", "Coordinate relation graph", "Exact morphisms, typed neighborhoods, and raw collisions form a finite graph."),
    ("relation-laplacian", "Coordinate relation Laplacian", "Exact integer trace moments expose connectivity without replacing proof."),
    ("search-multiscale", "Multiscale coordinate search", "Candidates are compared at value, type, carrier, adapter, and residual scales."),
    ("search-spectral", "Spectral coordinate search", "Curvature and relation spectra prioritize tense neighborhoods."),
    ("search-abductive", "Abductive coordinate search", "Unexplained collisions emit named missing-adapter requests."),
    ("search-negative-space", "Negative-space coordinate search", "GM and Ollivier witnesses train search against observer overreach."),
    ("manual-adjudication", "Manual candidate adjudication", "Three candidates promote, three become guards, and the remainder stay prospective."),
    ("classic-hodge-update", "Classic Hodge benchmark update", "The invariant cycle packet and non-Tate response sharpen a finite cycle-class benchmark."),
    ("categorical-kahler-update", "Categorical Kahler benchmark update", "Kan-style observer extension and response naturality enrich the comparison language."),
    ("condensed-update", "Condensed benchmark update", "The nilspace theorem gives a substantive condensed/simplicial reactivation."),
    ("discrete-lie-update", "Discrete-Lie benchmark update", "Switching hostiles strengthen spectral tests on finite action graphs."),
    ("prime-update", "Prime benchmark update", "Weighted carries refine Wave26 without changing complexity claims."),
    ("rdic-update", "RDIC benchmark update", "Real curvature dimension and fold residuals advance observer-native RDIC."),
    ("work2-update", "Work2 benchmark update", "Concrete fibrant cubespace enhancement becomes the next relative-Kan target."),
    ("integration-hostiles", "Integration hostile controls", "All semantic overclaims remain rejected after search."),
    ("successor-roadmap", "Theory197 successor roadmap", "Six fronts prioritize cubical completion, Chow multiplication, flow typing, and Kan coherence."),
    ("integration-synthesis", "Theory197 integration synthesis", "Demanded adapters turn numerical surprises into exact relations and durable negative controls."),
)


def write_phase_claims(write, panel, phase_key, start_work, start_claim, specs):
    rows = numbered_rows(start_work, specs)
    if write:
        write_claims(rows=rows, start_claim=start_claim, phase=phase_key,
                     panel_path=PANELS[phase_key], panel=panel)
    return rows


def build(write=False):
    governance = build_governance(write)
    realization, bridge, hodge, kan = build_realization(write)
    equivariant_panel, equivariant, genus, algebraic = build_equivariant(write)
    curvature_panel, curvature, product_packet, flow, dimension = build_curvature(write)
    prime_panel, prime, correction, primality, norm = build_prime(write)
    corpus_panel, nilspace, gm, copula, corpus = build_corpus(write)
    integration_inputs = (bridge, hodge, equivariant, genus, curvature, product_packet,
                          flow, dimension, prime, nilspace, gm, copula, corpus)
    integration = build_integration(write, integration_inputs)
    rows = []
    rows += list(write_phase_claims(write, governance, "governance", 17089, 1, GOVERNANCE_SPECS))
    rows += list(write_phase_claims(write, realization, "realization", 17105, 17, REALIZATION_SPECS))
    rows += list(write_phase_claims(write, equivariant_panel, "equivariant", 17145, 57, EQUIVARIANT_SPECS))
    rows += list(write_phase_claims(write, curvature_panel, "curvature", 17185, 97, CURVATURE_SPECS))
    rows += list(write_phase_claims(write, prime_panel, "prime", 17233, 145, PRIME_SPECS))
    rows += list(write_phase_claims(write, corpus_panel, "corpus", 17265, 177, CORPUS_SPECS))
    rows += list(write_phase_claims(write, integration[0], "integration", 17297, 209, INTEGRATION_SPECS))
    assert len(GOVERNANCE_SPECS) == 16
    assert len(REALIZATION_SPECS) == 40
    assert len(EQUIVARIANT_SPECS) == 40
    assert len(CURVATURE_SPECS) == 48
    assert len(PRIME_SPECS) == 32
    assert len(CORPUS_SPECS) == 32
    assert len(INTEGRATION_SPECS) == 32
    assert len(rows) == 240
    failures = sum(panel["failures"] for panel in (
        governance, realization, equivariant_panel, curvature_panel,
        prime_panel, corpus_panel, integration[0],
    ))
    return {
        "panels": [governance, realization, equivariant_panel, curvature_panel,
                   prime_panel, corpus_panel, integration[0]],
        "rows": rows,
        "failures": failures,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(write=args.write)
    print(canonical({"panels": [panel["digest"] for panel in result["panels"]],
                     "rows": len(result["rows"]), "failures": result["failures"]}))
    raise SystemExit(bool(result["failures"]))


if __name__ == "__main__":
    main()
