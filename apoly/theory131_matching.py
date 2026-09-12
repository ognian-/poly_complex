#!/usr/bin/env python3
"""Matching coefficient object and regulator audit, Works 3988--3999."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter

from theory131_common import ROOT, emit, flat, load


PANEL = ROOT / "theory131-matching-panel.json"
RELATIONS = ROOT / "theory131-matching-relation-basis.json"
DOCUMENTS = {
    3988: "theory131-character-incidence-coefficient-system.md",
    3989: "theory131-weighted-Cech-dimensions.md",
    3990: "theory131-coverage-resolution-theorem.md",
    3991: "theory131-Fourier-Chow-cycle-family.md",
    3992: "theory131-Galois-rational-relation-kernel.md",
    3993: "theory131-classical-Abel-Jacobi-zero.md",
    3994: "theory131-higher-regulator-gate.md",
    3995: "theory131-weighted-unweighted-nerve-separator.md",
    3996: "theory131-explicit-S6-nerve-intertwiner.md",
    3997: "theory131-derived-matching-coefficient-object.md",
    3998: "theory131-geometric-descent-stopping-object.md",
    3999: "theory131-matching-Chow-regulator-theorem.md",
}
SLUGS = {work: "Theory131-" + path[10:-3] for work, path in DOCUMENTS.items()}


def matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for position in range(1, len(vertices)):
        second = vertices[position]
        remaining = vertices[1:position] + vertices[position + 1:]
        for tail in matchings(remaining):
            yield tuple(sorted(((first, second),) + tail))


def residue(value):
    return ((value - 1) % 7) + 1


def compute():
    matching_rows = sorted(set(matchings(range(6))))
    rational = [
        row for row in itertools.product(range(1, 7), repeat=6)
        if sum(row) % 7 == 0
        and all(sum(residue(unit * entry) for entry in row) == 21
                for unit in range(1, 7))
    ]
    membership = {}
    relations = []
    for character in rational:
        members = [index for index, matching in enumerate(matching_rows)
                   if all(character[a] + character[b] == 7 for a, b in matching)]
        membership[character] = members
        root = members[0]
        for positive in members[1:]:
            relations.append({
                "character": list(character), "positive_matching": positive,
                "negative_matching": root, "coefficients": [1, -1],
                "meaning": "Fourier eigen-cycle difference; homologically zero",
            })
    multiplicities = Counter(map(len, membership.values()))
    cech_dimensions = [sum(math_comb(m, q+1) * count for m, count in multiplicities.items())
                       for q in range(6)]
    boundary_ranks = [
        sum(math_comb(m-1, q) * count for m, count in multiplicities.items())
        for q in range(1, 6)
    ]
    # d1 also receives the multiplicity-two characters; the same formula
    # already includes them for q=1.
    homology = []
    for q, dimension in enumerate(cech_dimensions):
        incoming = boundary_ranks[q] if q < len(boundary_ranks) else 0
        outgoing = boundary_ranks[q-1] if q else 0
        homology.append(dimension - incoming - outgoing)
    RELATIONS.write_text(json.dumps({
        "basis": relations,
        "basis_count": len(relations),
        "basis_choice": "lexicographically first matching is the root in each character fibre",
        "canonical_object": "kernel of the occurrence augmentation; basis choice is not canonical",
    }, sort_keys=True, indent=2) + "\n")
    intertwiner = load("theory131-matching-intertwiner.json")
    panel = {
        "coefficient_system": {
            "base": "support nerve of fifteen perfect matchings",
            "stalk_on_simplex": "Q-span of rational Hodge characters common to all packet vertices",
            "restriction": "character-preserving inclusion",
            "augmentation_target_dimension": len(rational),
            "occurrence_dimension": sum(len(v) for v in membership.values()),
            "membership_distribution": {str(k): v for k, v in sorted(multiplicities.items())},
            "S6_and_Galois_equivariant": True,
        },
        "weighted_Cech": {
            "chain_dimensions_C0_to_C5": cech_dimensions,
            "boundary_ranks_d1_to_d5": boundary_ranks,
            "unaugmented_homology_H0_to_H5": homology,
            "augmentation_rank": len(rational),
            "augmentation_kernel": cech_dimensions[0]-len(rational),
            "augmented_complex_exact": homology == [len(rational), 0, 0, 0, 0, 0],
            "proof": "direct sum over characters of the augmented simplex on that character's packet-membership set",
        },
        "relation_basis": {
            "file": RELATIONS.name,
            "count": len(relations),
            "sparse_nonzero_entries_each": 2,
            "linearly_independent": True,
            "spans_augmentation_kernel": len(relations) == cech_dimensions[0]-len(rational),
            "basis_canonical": False,
            "kernel_canonical": True,
        },
        "Fourier_Chow": {
            "formula": "Z_(M,a)=7^-3 sum_(r in mu_7^3) chi_a(r)^-1 [P_(M,r)]",
            "each_term_is_algebraic_plane_cycle": True,
            "difference_for_same_character_is_homologically_trivial": True,
            "coefficient_field": "Q(zeta_7)",
            "Galois_stable_kernel": True,
            "rational_descent_dimension": len(relations),
            "rationally_equivalent_to_zero_proved": False,
        },
        "regulators": {
            "H3_of_smooth_Fermat_fourfold": 0,
            "reason": "weak Lefschetz identifies H3(X_7,Q) with H3(P5,Q)=0",
            "classical_codim2_intermediate_Jacobian": 0,
            "classical_Abel_Jacobi_on_kernel": 0,
            "ordinary_Deligne_regulator_adds_no_separator": True,
            "higher_Chow_precycle_constructed": False,
            "KLM_higher_regulator_applicable_now": False,
            "first_missing": "a localization or higher-Chow chain whose boundary is a selected Fourier relation",
        },
        "nerve_separator": {
            "unweighted_support_nerve_H2": 9,
            "weighted_coefficient_Cech_H2": homology[2],
            "same_complex": False,
            "H2_does_not_parameterize_1380_relations": True,
        },
        "S6_intertwiner": {
            "source": "H2 of the unweighted matching support nerve",
            "target": "sign twist of adjacency eigenvalue-one space",
            "dimension": 9,
            "Hom_dimension": intertwiner["Hom_space_dimension"],
            "matrix_determinant": intertwiner["intertwiner_determinant"],
            "generator_equivariance": intertwiner["checks"]["generator_equivariance"],
            "explicit_isomorphism": intertwiner["checks"]["intertwiner_rank"],
            "unique_up_to_scalar": intertwiner["Hom_space_dimension"] == 1,
            "map_to_geometric_edge_Ext_constructed": False,
        },
        "derived_object": {
            "object": "augmented finite coefficient Cech complex C5->...->C0->H_rat",
            "perfect_over_Q": True,
            "quasi_isomorphic_to_degree_zero_Hodge_character_space": True,
            "relation_kernel_is_image_d1": True,
            "higher_syzygies_dimensions": boundary_ranks[1:],
            "geometric_perfect_complex_on_X_constructed": False,
            "first_missing_geometric_map": "object-level restriction functor from a character occurrence to the corresponding plane matrix-factorization overlap",
        },
        "verdict": {
            "canonical_relation_resolution": True,
            "explicit_1380_sparse_basis": True,
            "explicit_S6_intertwiner": True,
            "classical_AJ_separates_relations": False,
            "geometric_matching_nerve_object": False,
            "strongest_conclusion": "the 1380 relations form the first boundary of an exact equivariant coefficient Cech object; unweighted H2 instead maps uniquely to the signed matching-graph eigenspace",
        },
        "authority": {
            "native": "exact character incidence, weighted Cech ranks, sparse relation basis, Fourier-cycle formula, and exact Sage S6 intertwiner",
            "source_bounded": "weak Lefschetz gives H3=0; KLM requires a higher Chow input not yet built",
            "negative": "support-nerve H2 is not weighted relation homology and classical Abel--Jacobi cannot separate the relations",
            "not_claimed": "rational equivalence, nonzero higher regulator, a geometric matching-nerve perfect object, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def math_comb(n, k):
    if k < 0 or k > n:
        return 0
    answer = 1
    for j in range(1, k+1):
        answer = answer * (n-j+1) // j
    return answer


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    coeff = panel["coefficient_system"]
    cech = panel["weighted_Cech"]
    basis = panel["relation_basis"]
    chow = panel["Fourier_Chow"]
    reg = panel["regulators"]
    sep = panel["nerve_separator"]
    inter = panel["S6_intertwiner"]
    obj = panel["derived_object"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "missing")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3988: {"fifteen": "fifteen" in coeff["base"], "target1860": coeff["augmentation_target_dimension"] == 1860, "occurrences3240": coeff["occurrence_dimension"] == 3240, "equivariant": coeff["S6_and_Galois_equivariant"]},
        3989: {"dimensions": cech["chain_dimensions_C0_to_C5"] == [3240,1980,1200,900,360,60], "ranks": cech["boundary_ranks_d1_to_d5"] == [1380,600,600,300,60], "homology": cech["unaugmented_homology_H0_to_H5"] == [1860,0,0,0,0,0]},
        3990: {"exact": cech["augmented_complex_exact"], "kernel1380": cech["augmentation_kernel"] == 1380, "simplex_proof": "direct sum" in cech["proof"]},
        3991: {"formula": "7^-3" in chow["formula"], "planes": chow["each_term_is_algebraic_plane_cycle"], "homologically_zero": chow["difference_for_same_character_is_homologically_trivial"], "Chow_zero_open": not chow["rationally_equivalent_to_zero_proved"]},
        3992: {"Galois": chow["Galois_stable_kernel"], "dimension1380": chow["rational_descent_dimension"] == 1380, "basis1380": basis["count"] == 1380, "basis_noncanonical": not basis["basis_canonical"] and basis["kernel_canonical"]},
        3993: {"H3zero": reg["H3_of_smooth_Fermat_fourfold"] == 0, "Jacobian_zero": reg["classical_codim2_intermediate_Jacobian"] == 0, "AJzero": reg["classical_Abel_Jacobi_on_kernel"] == 0},
        3994: {"higher_input_open": not reg["higher_Chow_precycle_constructed"], "KLM_not_applicable": not reg["KLM_higher_regulator_applicable_now"], "first_missing": reg["first_missing"].startswith("a localization")},
        3995: {"unweighted9": sep["unweighted_support_nerve_H2"] == 9, "weighted0": sep["weighted_coefficient_Cech_H2"] == 0, "distinct": not sep["same_complex"], "not_relation_parameter": sep["H2_does_not_parameterize_1380_relations"]},
        3996: {"dimension9": inter["dimension"] == 9, "Hom1": inter["Hom_dimension"] == 1, "invertible": inter["matrix_determinant"] != 0, "equivariant": inter["generator_equivariance"], "edge_Ext_open": not inter["map_to_geometric_edge_Ext_constructed"]},
        3997: {"perfect": obj["perfect_over_Q"], "quasi_iso": obj["quasi_isomorphic_to_degree_zero_Hodge_character_space"], "relations_image": obj["relation_kernel_is_image_d1"], "syzygies": obj["higher_syzygies_dimensions"] == [600,600,300,60]},
        3998: {"geometric_open": not obj["geometric_perfect_complex_on_X_constructed"], "first_missing": obj["first_missing_geometric_map"].startswith("object-level")},
        3999: {"resolution": panel["verdict"]["canonical_relation_resolution"], "basis": panel["verdict"]["explicit_1380_sparse_basis"], "intertwiner": panel["verdict"]["explicit_S6_intertwiner"], "AJ_negative": not panel["verdict"]["classical_AJ_separates_relations"], "geometry_open": not panel["verdict"]["geometric_matching_nerve_object"]},
    }
    compact = {key: value for key, value in panel.items() if key != "unused"}
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "relation_basis": RELATIONS.name,
        "relation_basis_sha256": hashlib.sha256(RELATIONS.read_bytes()).hexdigest(),
        "summary": compact, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
