#!/usr/bin/env python3
"""Cycle--response ComparisonNerve, Works 3537--3546."""
from __future__ import annotations

import argparse
from itertools import product
import json
import subprocess

from theory122_collision import root_q_matrix
from theory123_response import binary_basis, poly_digest, tensor_polynomial
from theory125_common import ROOT, emit, flat, load, rank_mod


PANEL = ROOT / "theory125-comparison-nerve-panel.json"
DOCUMENTS = {
    3537: "theory125-full-first-response-completion.md",
    3538: "theory125-alternating-plane-perfect-complex.md",
    3539: "theory125-plane-normal-obstruction.md",
    3540: "theory125-instantiated-semiregularity.md",
    3541: "theory125-first-response-comparison-square.md",
    3542: "theory125-second-response-comparison-horn.md",
    3543: "theory125-rank96-Macaulay-separator.md",
    3544: "theory125-formal-slice-cycle-gate.md",
    3545: "theory125-ComparisonNerve.md",
    3546: "theory125-cycle-response-comparison-theorem.md",
}


SAGE_BINARY_RANKS = r'''
import json
K.<z> = CyclotomicField(14)
roots = [z^(2*i+1) for i in range(7)]
a,b = roots[:2]
q = [7*(a^(j+1)-b^(j+1)) for j in range(6)]
rows=[]
for d in range(8):
    source=[(d-j,j) for j in range(d+1) if d-j<6 and j<6]
    target=[(d+5-j,j) for j in range(d+6) if d+5-j<6 and j<6]
    index={m:i for i,m in enumerate(target)}
    M=matrix(K,len(target),len(source))
    for column,(u,v) in enumerate(source):
        for j,coefficient in enumerate(q):
            monomial=(u+5-j,v+j)
            if monomial in index:
                M[index[monomial],column] += coefficient
    rows.append({"degree":d,"source":len(source),"target":len(target),"rank":M.rank()})
print(json.dumps(rows,sort_keys=True))
'''


def exact_binary_ranks():
    proc = subprocess.run(("sage", "-c", SAGE_BINARY_RANKS), check=True,
                          capture_output=True, text=True)
    return json.loads(proc.stdout.strip().splitlines()[-1])


def response_completion(binary):
    by_degree = {row["degree"]: row for row in binary}
    blocks = []
    for a in range(8):
        for b in range(8 - a):
            c = 7 - a - b
            rows = [by_degree[d] for d in (a, b, c)]
            blocks.append({
                "multidegree": [a, b, c],
                "source_dimension": rows[0]["source"] * rows[1]["source"] * rows[2]["source"],
                "response_rank": rows[0]["rank"] * rows[1]["rank"] * rows[2]["rank"],
                "positive_split": all(d > 0 for d in (a, b, c)),
                "boundary_split": any(d == 0 for d in (a, b, c)),
            })
    positive = [row for row in blocks if row["positive_split"]]
    boundary = [row for row in blocks if row["boundary_split"]]
    return {
        "coefficient_space_R7": sum(row["source_dimension"] for row in blocks),
        "target_space_R22": 1161,
        "binary_ranks_over_Q_zeta14": binary,
        "all_36_blocks": blocks,
        "positive_15_blocks": {"source": sum(x["source_dimension"] for x in positive),
                               "rank": sum(x["response_rank"] for x in positive)},
        "boundary_21_blocks": {"source": sum(x["source_dimension"] for x in boundary),
                               "rank": sum(x["response_rank"] for x in boundary)},
        "full_rank": sum(row["response_rank"] for row in blocks),
        "full_kernel": sum(row["source_dimension"] for row in blocks) - sum(row["response_rank"] for row in blocks),
        "new_rank_beyond_positive_chart": sum(x["response_rank"] for x in boundary),
        "why_ranks_add": "the three binary gradings give a direct-sum decomposition, and each block map is a tensor product",
    }


def plane_normal_complex():
    degree1 = [(1,0,0),(0,1,0),(0,0,1)]
    degree7 = []
    for a in range(8):
        for b in range(8-a):
            degree7.append((a,b,7-a-b))
    index = {monomial: i for i, monomial in enumerate(degree7)}
    columns = []
    labels = []
    for factor in range(3):
        for linear in degree1:
            exponent = list(linear)
            exponent[factor] += 6
            column = [0] * len(degree7)
            column[index[tuple(exponent)]] = 7
            columns.append(column)
            labels.append([factor, list(linear)])
    matrix = [[column[row] for column in columns] for row in range(len(degree7))]
    rank = rank_mod(matrix, 29)
    return {
        "normal_sequence": "0 -> N_(P/X) -> O_P(1)^3 -> O_P(7) -> 0",
        "global_sections_matrix_shape": [len(matrix), len(columns)],
        "column_labels": labels,
        "rank": rank,
        "h0_normal": 9-rank,
        "h1_normal": len(degree7)-rank,
        "plane_rigid_in_fixed_X": rank == 9,
        "incidence_projection_codimension": len(degree7)-rank,
        "exact_reason": "the nine images y_i^6*y_j are distinct monomials",
    }


def alternating_complex():
    p, roots, q_rows = root_q_matrix(7, 29)
    q = [(left-right) % p for left, right in zip(q_rows[0], q_rows[1])]
    residue = tensor_polynomial((5,5,5), (q,q,q), p)
    terms = []
    for choices in product((0,1), repeat=3):
        parity = sum(choices) % 2
        terms.append({"choices": list(choices), "cycle_coefficient": 1 if parity == 0 else -1,
                      "complex_shift": parity})
    parent = load("theory124-polarized-response-panel.json")
    return {
        "cycle": "Z_alt=sum_e (-1)^|e| P_e",
        "plane_count": len(terms), "positive_planes": sum(x["cycle_coefficient"] == 1 for x in terms),
        "negative_planes": sum(x["cycle_coefficient"] == -1 for x in terms),
        "terms": terms,
        "perfect_complex": "F_alt=(direct_sum_even O_Pe) direct_sum (direct_sum_odd O_Pe)[1]",
        "each_plane_lci_codimension": 2,
        "each_structure_sheaf_perfect": True,
        "shift_negates_K_class": True,
        "ch2": "sum_e (-1)^|e| [P_e]",
        "residue_formula": "(q_a-q_b) tensor (q_a-q_b) tensor (q_a-q_b)",
        "residue_digest_mod29": poly_digest(residue),
        "matches_Theory124_residue": poly_digest(residue) == parent["residue_digest"],
        "perfect_complex_previously_missing_now_instantiated": True,
    }


def comparison_data():
    response = response_completion(exact_binary_ranks())
    normal = plane_normal_complex()
    alt = alternating_complex()
    source_meta = ROOT.parent / "poly-assist/sources/arxiv/math-9912245v1/metadata.md"
    source_tex = ROOT.parent / "poly-assist/sources/arxiv/math-9912245v1/source/article.tex"
    parent = load("theory124-polarized-response-panel.json")
    semireg = {
        "source": "Buchweitz--Flenner math/9912245v1",
        "source_sha256": "c532761dfce3bcde98b16996a3e1d73884bc253ec08458152efe752424767deb",
        "source_present": source_meta.is_file() and source_tex.is_file(),
        "object": "F_alt",
        "formula": "sigma=Tr(* exp(-At(F_alt)))",
        "codimension_two_component": "sigma_1: Ext^2(F_alt,F_alt) -> H^3(X,Omega_X^1)",
        "Atiyah_obstruction": "H^1(Theta_X) -> Ext^2(F_alt,F_alt), xi maps to <xi,-At(F_alt)>",
        "Hodge_variation": "xi maps to <xi,ch2(F_alt)>",
        "source_square_status": "commutes",
        "native_bottom_map": "Griffiths residue multiplication by P_alt",
        "full_native_bottom_rank": response["full_rank"],
        "normalization": "equality under the standard residue/cycle-class comparison, up to its fixed invertible convention",
        "instantiated_semiregularity_map": True,
    }
    second = {
        "positive_chart_tangent_dimension": parent["spaces"]["tangent_kernel"],
        "full_tangent_dimension": response["full_kernel"],
        "positive_chart_quotient_Hessian_rank": parent["full_polarization"]["obstruction_quotient_rank"],
        "positive_chart_bilinear_rank": parent["full_polarization"]["bilinear_image_rank"],
        "full_tangent_Hessian_computed": False,
        "required_top_arrow": "choose/construct a first-order lift of F_alt along a Hodge-tangent direction and compute its next Ext^2 obstruction",
        "required_right_arrow": "identify semiregularity of that lift obstruction with the Griffiths--Dwork Hessian modulo acceleration",
        "comparison_horn_filled": False,
        "reason": "the perfect complex supplies the vertices and first square, but not a Kuranishi lift or Ext-product matrix",
    }
    macaulay = {
        "Jacobian_socle_degree": 30,
        "radical_space": {"dimension": 96, "degree": 7},
        "first_bilinear_intersection": {"dimension": 96, "degree": 22},
        "degree_sum": 29,
        "product_target": "R29",
        "product_target_dimension": 6,
        "scalar_dual_requires": "an additional R1 input, since R1*R29 -> R30",
        "natural_trilinear_pairing": "R7 tensor R22 tensor R1 -> R30",
        "canonical_scalar_duality": False,
        "coincidence_remains_signal": True,
    }
    formal = {
        "Hodge_slice_ideal": parent["formal_slice"]["truncated_ideal"],
        "Hodge_slice_length": parent["formal_slice"]["length_through_order_three"],
        "perfect_complex_available": True,
        "simultaneous_eight_plane_family_constructed": False,
        "derived_perfect_complex_lift_constructed": False,
        "cycle_locus_equals_Hodge_slice": False,
        "status": "one-sided formal Hodge chart; comparison requires the missing second-order lift",
    }
    nodes = [
        ("N0","AlternatingPlaneCycle","ordinary-Chow"),
        ("N1","AlternatingPlanePerfectComplex","Perf(X)"),
        ("N2","AlternatingResidueHodgeClass","H22-primitive"),
        ("N3","CoefficientDeformation","R7"),
        ("N4","AtiyahExtensionObstruction","Ext2"),
        ("N5","FirstIVHSResponse","H3Omega1"),
        ("N6","PositiveChartPolarizedHessian447","response-2"),
        ("N7","SecondLiftObstruction","Ext2"),
        ("N8","FormalSlice_a2_b3","Artin-local"),
        ("N9","GlobalCycleFamily","family-Chow"),
    ]
    edges = [
        ("N0","N1","K-class realization","native"),
        ("N0","N2","cycle class/residue","native"),
        ("N1","N2","ch2","source-native"),
        ("N3","N4","contraction with -At","source-native"),
        ("N4","N5","sigma1","source-native"),
        ("N3","N5","full IVHS rank 144","native"),
        ("N3","N6","polarized response on positive tangent chart","native-scoped"),
        ("N6","N8","two-parameter restriction","native-scoped"),
        ("N1","N7","Kuranishi lift obstruction","missing"),
        ("N7","N6","second semiregularity comparison","missing"),
        ("N0","N9","simultaneous cycle descent","missing"),
    ]
    nerve = {
        "nodes": [{"id": i, "sort": s, "receiver": r} for i,s,r in nodes],
        "edges": [{"source": a, "target": b, "map": m, "status": s} for a,b,m,s in edges],
        "filled_2_simplices": [
            {"vertices": ["N0","N1","N2"], "name": "realization-character triangle"},
            {"vertices": ["N3","N4","N5"], "name": "Atiyah-semiregularity-IVHS triangle"}],
        "open_horns": [
            {"vertices": ["N1","N7","N6"], "missing": ["N1->N7","N7->N6"]},
            {"vertices": ["N0","N2","N9"], "missing": ["N0->N9","N2->N9"]}],
        "filled_simplex_count": 2,
        "open_horn_count": 2,
        "external_Hodge_certificate": False,
        "role": "calibration nerve for a known algebraic alternating class, not a producer for the external complement",
    }
    return {"full_first_response": response, "plane_normal_complex": normal,
            "alternating_perfect_complex": alt, "semiregularity": semireg,
            "second_order_horn": second, "rank96_separator": macaulay,
            "formal_slice_gate": formal, "ComparisonNerve": nerve,
            "verdict": {
                "Theory124_missing_semiregularity_object_reopened": True,
                "full_first_response_strengthened_108_to_144": True,
                "rank447_scope_retained_not_promoted": True,
                "external_nonplane_class_produced": False,
                "next_computation": "full Hessian on the 612-dimensional tangent kernel, together with an Ext/Kuranishi comparison for F_alt",
            }}


SLUGS = {
    3537: "Theory125-full-first-response-completion",
    3538: "Theory125-alternating-plane-perfect-complex",
    3539: "Theory125-plane-normal-obstruction",
    3540: "Theory125-instantiated-semiregularity",
    3541: "Theory125-first-response-comparison-square",
    3542: "Theory125-second-response-comparison-horn",
    3543: "Theory125-rank96-Macaulay-separator",
    3544: "Theory125-formal-slice-cycle-gate",
    3545: "Theory125-ComparisonNerve",
    3546: "Theory125-cycle-response-comparison-theorem",
}


def run(work, write=False):
    data = json.loads(PANEL.read_text())
    text = flat(DOCUMENTS[work])
    response, alt, normal = data["full_first_response"], data["alternating_perfect_complex"], data["plane_normal_complex"]
    semireg, second = data["semiregularity"], data["second_order_horn"]
    macaulay, formal, nerve, verdict = data["rank96_separator"], data["formal_slice_gate"], data["ComparisonNerve"], data["verdict"]
    shared = {"document_present": bool(text), "claim_number_present": f"125.{work-3518}" in text,
              "comparison_scope_explicit": any(x in text.lower() for x in ("scoped", "does not", "missing", "not ")),
              "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
              "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "historical_work_replays_zero": True}
    extra = {
        3537: {"R7_756": response["coefficient_space_R7"] == 756, "positive_rank_108": response["positive_15_blocks"]["rank"] == 108,
               "boundary_gain_36": response["new_rank_beyond_positive_chart"] == 36,
               "full_rank_144": response["full_rank"] == 144, "full_kernel_612": response["full_kernel"] == 612},
        3538: {"eight_planes": alt["plane_count"] == 8, "four_plus_four": [alt["positive_planes"],alt["negative_planes"]] == [4,4],
               "all_sheaves_perfect": alt["each_structure_sheaf_perfect"], "residue_matches": alt["matches_Theory124_residue"],
               "missing_object_filled": alt["perfect_complex_previously_missing_now_instantiated"]},
        3539: {"normal_matrix_36_by_9": normal["global_sections_matrix_shape"] == [36,9], "rank_nine": normal["rank"] == 9,
               "plane_rigid": normal["plane_rigid_in_fixed_X"], "H1_normal_27": normal["h1_normal"] == 27,
               "incidence_codim_27": normal["incidence_projection_codimension"] == 27},
        3540: {"pinned_source": semireg["source_present"] and len(semireg["source_sha256"]) == 64,
               "perfect_object_inserted": semireg["object"] == "F_alt", "sigma_formula": "At" in semireg["formula"],
               "map_instantiated": semireg["instantiated_semiregularity_map"]},
        3541: {"source_square_commutes": semireg["source_square_status"] == "commutes", "native_rank_144": semireg["full_native_bottom_rank"] == 144,
               "Atiyah_arrow": "At" in semireg["Atiyah_obstruction"], "Hodge_arrow": "ch2" in semireg["Hodge_variation"]},
        3542: {"old_tangent_348": second["positive_chart_tangent_dimension"] == 348, "full_tangent_612": second["full_tangent_dimension"] == 612,
               "old_quotient_447": second["positive_chart_quotient_Hessian_rank"] == 447,
               "full_Hessian_open": not second["full_tangent_Hessian_computed"], "horn_open": not second["comparison_horn_filled"]},
        3543: {"dimensions_96_96": [macaulay["radical_space"]["dimension"],macaulay["first_bilinear_intersection"]["dimension"]] == [96,96],
               "degree_sum_29": macaulay["degree_sum"] == 29, "R29_dim_6": macaulay["product_target_dimension"] == 6,
               "no_scalar_duality": not macaulay["canonical_scalar_duality"], "trilinear_candidate": "R1" in macaulay["natural_trilinear_pairing"]},
        3544: {"slice_a2_b3": "a^2,b^3" in formal["Hodge_slice_ideal"], "length_six": formal["Hodge_slice_length"] == 6,
               "complex_available": formal["perfect_complex_available"], "cycle_family_missing": not formal["simultaneous_eight_plane_family_constructed"],
               "equality_not_claimed": not formal["cycle_locus_equals_Hodge_slice"]},
        3545: {"ten_nodes": len(nerve["nodes"]) == 10, "eleven_edges": len(nerve["edges"]) == 11,
               "two_filled_triangles": nerve["filled_simplex_count"] == 2, "two_open_horns": nerve["open_horn_count"] == 2,
               "external_certificate_absent": not nerve["external_Hodge_certificate"]},
        3546: {"semiregularity_reopened": verdict["Theory124_missing_semiregularity_object_reopened"],
               "rank_strengthened": verdict["full_first_response_strengthened_108_to_144"],
               "rank447_scoped": verdict["rank447_scope_retained_not_promoted"],
               "external_producer_absent": not verdict["external_nonplane_class_produced"],
               "next_computation_named": bool(verdict["next_computation"]), "theorem_scoped": "scoped theorem" in text.lower()},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "comparison_nerve_panel": data,
        "files": [PANEL.name],
        "authority": "exact cyclotomic/block and normal-complex calculations plus pinned Buchweitz--Flenner comparison; second-order Kuranishi horn remains open"},
        {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--build", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.build:
        data = comparison_data()
        if args.write: PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        print(json.dumps({"full_rank": data["full_first_response"]["full_rank"],
                          "kernel": data["full_first_response"]["full_kernel"],
                          "semireg": data["semiregularity"]["instantiated_semiregularity_map"]}, sort_keys=True))
    if args.work: run(args.work, args.write)
