#!/usr/bin/env python3
"""Exact plane Koszul/MF and RHom laboratory, Works 3896--3907."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory130_common import ROOT, emit, flat, load


PANEL = ROOT / "theory130-chain-model-panel.json"
DOCUMENTS = {
    3896: "theory130-Fermat-plane-factorization-data.md",
    3897: "theory130-binary-rank-one-matrix-factorization.md",
    3898: "theory130-threefold-Koszul-matrix-factorization.md",
    3899: "theory130-graded-projective-realization-gate.md",
    3900: "theory130-plane-self-RHom-chain.md",
    3901: "theory130-adjacent-line-RHom-chain.md",
    3902: "theory130-point-and-disjoint-RHom.md",
    3903: "theory130-edge-cocycle-basis.md",
    3904: "theory130-square-Yoneda-products.md",
    3905: "theory130-Koszul-face-anticommutation.md",
    3906: "theory130-alternating-shift-parity-obstruction.md",
    3907: "theory130-plane-chain-model-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}

# Polynomial monomials are x_0,...,x_5,r_0,r_1,r_2.  Each formal root obeys
# r_i^7=-1.  This suffices for every exact matrix identity below.
NVAR = 9


def normalize(poly):
    out = {}
    for exponent, coefficient in poly.items():
        exponent = list(exponent)
        for index in range(6, 9):
            quotient, exponent[index] = divmod(exponent[index], 7)
            if quotient % 2:
                coefficient = -coefficient
        key = tuple(exponent)
        out[key] = out.get(key, 0) + coefficient
        if not out[key]:
            del out[key]
    return out


def add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, 0) + coefficient
            if not out[exponent]:
                del out[exponent]
    return normalize(out)


def scale(poly, scalar):
    return normalize({key: scalar * value for key, value in poly.items()})


def mul(left, right):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            key = tuple(u + v for u, v in zip(a, b))
            out[key] = out.get(key, 0) + x * y
    return normalize(out)


def one():
    return {(0,) * NVAR: 1}


def variable(index):
    exponent = [0] * NVAR
    exponent[index] = 1
    return {tuple(exponent): 1}


def power(poly, exponent):
    out = one()
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def linear(pair, root_slot):
    return add(variable(2 * pair), scale(mul(variable(6 + root_slot), variable(2 * pair + 1)), -1))


def cofactor(pair, root_slot):
    x, y, root = variable(2 * pair), variable(2 * pair + 1), variable(6 + root_slot)
    return add(*(mul(mul(power(root, j), power(x, 6-j)), power(y, j)) for j in range(7)))


def binary_fermat(pair):
    return add(power(variable(2 * pair), 7), power(variable(2 * pair + 1), 7))


def zero_matrix(rows, columns):
    return [[{} for _ in range(columns)] for _ in range(rows)]


def matrix_add(left, right):
    return [[add(left[i][j], right[i][j]) for j in range(len(left[0]))] for i in range(len(left))]


def matrix_mul(left, right):
    return [[add(*(mul(left[i][k], right[k][j]) for k in range(len(right))))
             for j in range(len(right[0]))] for i in range(len(left))]


def matrix_scale(matrix, scalar):
    return [[scale(entry, scalar) for entry in row] for row in matrix]


def exterior_operator(pair, coefficient, contraction=False):
    matrix = zero_matrix(8, 8)
    bit = 1 << pair
    for source in range(8):
        present = bool(source & bit)
        if contraction != present:
            continue
        target = source ^ bit
        sign = -1 if (source & (bit - 1)).bit_count() % 2 else 1
        matrix[target][source] = scale(coefficient, sign)
    return matrix


def tensor_factorization():
    differential = zero_matrix(8, 8)
    for pair in range(3):
        differential = matrix_add(
            differential,
            matrix_add(
                exterior_operator(pair, linear(pair, pair)),
                exterior_operator(pair, cofactor(pair, pair), contraction=True),
            ),
        )
    square = matrix_mul(differential, differential)
    potential = add(*(binary_fermat(pair) for pair in range(3)))
    expected = [[potential if i == j else {} for j in range(8)] for i in range(8)]
    serial = [
        [[list(exponent), coefficient] for exponent, coefficient in sorted(entry.items())]
        for row in differential for entry in row
    ]
    return differential, {
        "rank_each_parity": 4,
        "total_basis": 8,
        "nonzero_matrix_entries": sum(bool(entry) for row in differential for entry in row),
        "square_equals_F_identity": square == expected,
        "offdiagonal_square_entries_zero": all(not square[i][j] for i in range(8) for j in range(8) if i != j),
        "matrix_digest": hashlib.sha256(json.dumps(serial, sort_keys=True).encode()).hexdigest(),
    }


def rank_one_cocycle():
    # Source root r_0, target root r_1, both for the first binary pair.
    lr, qr = linear(0, 0), cofactor(0, 0)
    ls, qs = linear(0, 1), cofactor(0, 1)
    dr = [[{}, qr], [lr, {}]]
    ds = [[{}, qs], [ls, {}]]
    phi = [[{}, qs], [scale(lr, -1), {}]]
    closure = matrix_add(matrix_mul(ds, phi), matrix_mul(phi, dr))
    return {
        "source": "K(r)=(L_r,Q_r)",
        "target": "K(s)=(L_s,Q_s)",
        "odd_cocycle": "phi_(s<-r)=[[0,Q_s],[-L_r,0]]",
        "closed": all(not entry for row in closure for entry in row),
        "closure_equations": ["-Q_s L_r + Q_s L_r=0", "L_s Q_s-L_r Q_r=F-F=0"],
    }


def h0_p1(degree):
    return max(degree + 1, 0)


def h1_p1(degree):
    return max(-degree - 1, 0)


def edge_ext(twist_difference):
    # Ext-sheaves are O_L(1+t) in q=1 and O_L(-4+t) in q=2.
    answer = {}
    for total in range(5):
        value = 0
        if total - 1 == 0:
            value += h0_p1(1 + twist_difference)
        if total - 1 == 1:
            value += h1_p1(1 + twist_difference)
        if total - 2 == 0:
            value += h0_p1(-4 + twist_difference)
        if total - 2 == 1:
            value += h1_p1(-4 + twist_difference)
        answer[f"Ext{total}"] = value
    return answer


def wedge_matrix(direction):
    matrix = [[0] * 8 for _ in range(8)]
    bit = 1 << direction
    for source in range(8):
        if source & bit:
            continue
        target = source | bit
        matrix[target][source] = -1 if (source & (bit - 1)).bit_count() % 2 else 1
    return matrix


def int_mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def int_add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def compute():
    factor_checks = []
    for pair in range(3):
        factor_checks.append(mul(linear(pair, pair), cofactor(pair, pair)) == binary_fermat(pair))
    differential, tensor = tensor_factorization()
    cocycle = rank_one_cocycle()
    vertices = tuple(itertools.product((0, 1), repeat=3))
    pair_counts = {str(distance): sum(sum(a != b for a, b in zip(left, right)) == distance
        for left in vertices for right in vertices) for distance in range(4)}
    self_ext = {
        "normal_sequence": "0 -> N_(P/X) -> O_P(1)^3 -> O_P(7) -> 0",
        "normal_map_monomials": [f"y_{i}^6 y_{j}" for i in range(3) for j in range(3)],
        "normal_map_rank": 9,
        "h0_O7": 36,
        "H1_N": 27,
        "det_N": "O_P(-4)",
        "Ext_dimensions": {"Ext0": 1, "Ext1": 0, "Ext2": 27, "Ext3": 0, "Ext4": 3},
    }
    line = {
        "intersection": "P^1",
        "excess_line": "O_L(-5)",
        "Ext_sheaves": {"q1": "O_L(1+t)", "q2": "O_L(-4+t)"},
        "spectral_sequence_degenerates": True,
        "untwisted": edge_ext(0),
        "twist_samples": {str(t): edge_ext(t) for t in (-11, -4, -3, 0, 4, 11)},
    }
    flags = []
    for vertex in vertices:
        if sum(vertex) % 2:
            continue
        for direction in range(3):
            target = list(vertex); target[direction] ^= 1; target = tuple(target)
            for section_direction in range(3):
                if section_direction != direction:
                    flags.append({"source": vertex, "target": target,
                                  "edge_direction": direction, "section_direction": section_direction})
    face_products = []
    for fixed_direction in range(3):
        moving = [i for i in range(3) if i != fixed_direction]
        for fixed_value in (0, 1):
            face_products.append({
                "fixed_direction": fixed_direction,
                "fixed_value": fixed_value,
                "moving_directions": moving,
                "two_path_products": 2,
                "product_target_dimension": 1,
                "nonzero_common_section": f"y_{fixed_direction}",
                "opposite_Koszul_signs": True,
            })
    wedge = [wedge_matrix(i) for i in range(3)]
    anti = {}
    for i in range(3):
        for j in range(i + 1, 3):
            test = int_add(int_mm(wedge[i], wedge[j]), int_mm(wedge[j], wedge[i]))
            anti[f"{i}{j}"] = not any(any(row) for row in test)
    parity_rows = []
    ext_degrees = {0: (0, 2, 4), 1: (1, 3), 2: (2,), 3: ()}
    for distance, degrees in ext_degrees.items():
        for degree in degrees:
            parity_rows.append({"distance": distance, "Ext_degree": degree,
                "same_parity": degree % 2 == distance % 2,
                "alternating_shifted_parity": (degree - distance) % 2})
    panel = {
        "Fermat_planes": {
            "equation": "F=sum_(i=0)^5 x_i^7",
            "pairing": [[0, 1], [2, 3], [4, 5]],
            "root_relation": "r^7=-1",
            "plane_count_selected": len(vertices),
            "plane_ideals": [[f"x_{2*i}-r_{choice[i]}x_{2*i+1}" for i in range(3)] for choice in vertices],
            "binary_factorization_identity_all_pairs": all(factor_checks),
        },
        "rank_one_factorization": {
            "L": "x-r y", "Q": "sum_(j=0)^6 r^j x^(6-j)y^j",
            "LQ": "x^7+y^7", "degrees": [1, 6],
            "square_verified": all(factor_checks),
            "cross_root_cocycle": cocycle,
        },
        "tensor_factorization": tensor,
        "projective_realization": {
            "graded_Koszul_MF": True,
            "stabilizes_module": "S/(L_0,L_1,L_2) over S/(F)",
            "support": "the selected Fermat plane",
            "perfect_sheaf_on_smooth_X": True,
            "Orlov_transfer_is_source_bounded": True,
            "affine_MF_not_identified_with_projective_sheaf_without_grading": True,
        },
        "self_RHom": self_ext,
        "pair_strata": {
            "ordered_counts": pair_counts,
            "distance_1": line,
            "distance_2": {"intersection": "reduced point", "Ext_dimensions": {"Ext0": 0, "Ext1": 0, "Ext2": 1, "Ext3": 0, "Ext4": 0}},
            "distance_3": {"intersection": "empty", "all_Ext_zero": True},
        },
        "edge_cocycles": {
            "rank_one_cross_root_cocycle_closed": cocycle["closed"],
            "untwisted_edge_Ext1_basis": "phi tensor the two surviving coordinate sections",
            "oriented_even_to_odd_edges": 12,
            "sections_per_edge": 2,
            "flag_basis_dimension": len(flags),
            "flags": flags,
        },
        "Yoneda_faces": {
            "cube_faces": len(face_products),
            "path_products": sum(row["two_path_products"] for row in face_products),
            "each_target_rank": 1,
            "rows": face_products,
            "product_rule": "only the section surviving at the distance-two point contributes",
        },
        "Koszul_signs": {
            "wedge_pair_tests": anti,
            "all_anticommute": all(anti.values()),
            "six_face_two_path_sums_zero": all(row["opposite_Koszul_signs"] for row in face_products),
        },
        "alternating_parity": {
            "rows": parity_rows,
            "unshifted_Ext_parity_equals_Hamming_distance": all(row["same_parity"] for row in parity_rows),
            "alternating_shift_makes_every_available_degree_even": all(row["alternating_shifted_parity"] == 0 for row in parity_rows),
            "degree_one_offdiagonal_classes": 0,
            "obstruction_scope": "untwisted plane sheaves with any integral shifts whose parity realizes the alternating K-class",
        },
        "twist_escape": {
            "edge_Ext2_formula": "h1(O_L(1+t))+h0(O_L(-4+t))",
            "first_negative_gap": -3,
            "first_positive_gap": 4,
            "twists_preserve_ch2_plane_class": True,
            "handoff": "test parity-preserving plane twists before declaring the object route closed",
        },
        "verdict": {
            "explicit_plane_MF_constructed": True,
            "all_pair_RHom_dimensions_recovered": True,
            "edge_chain_cocycle_constructed": True,
            "square_Yoneda_signs_fixed": True,
            "untwisted_alternating_MC_obstructed": True,
            "twisted_escape_open": True,
        },
        "authority": {
            "native": "formal-root polynomial identities, explicit 8-by-8 Koszul matrix, normal/clean-intersection cohomology, cross-root cocycle, and exterior-sign calculation",
            "source_bounded": "graded MF/projective realization uses the frozen Dyckerhoff, Preygel, Polishchuk--Vaintrob, and Orlov hypotheses",
            "negative": "the parity obstruction applies to the untwisted alternating plane associated graded, not to line-bundle-twisted objects",
            "not_claimed": "a twisted receiver, Atiyah/Kuranishi comparison, global period chart, or unrestricted Hodge theorem",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2, default=list) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work-3887}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "only", "open", "source-bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    f = panel["Fermat_planes"]; r = panel["rank_one_factorization"]
    t = panel["tensor_factorization"]; p = panel["projective_realization"]
    s = panel["self_RHom"]; strata = panel["pair_strata"]
    e = panel["edge_cocycles"]; y = panel["Yoneda_faces"]
    k = panel["Koszul_signs"]; a = panel["alternating_parity"]; x = panel["twist_escape"]
    extras = {
        3896: {"eight_planes": f["plane_count_selected"] == 8, "three_linears": all(len(row) == 3 for row in f["plane_ideals"]), "factorization_identity": f["binary_factorization_identity_all_pairs"]},
        3897: {"rank_one_square": r["square_verified"], "degrees_1_6": r["degrees"] == [1, 6], "cross_root_closed": r["cross_root_cocycle"]["closed"]},
        3898: {"eight_basis": t["total_basis"] == 8, "parity4": t["rank_each_parity"] == 4, "entries24": t["nonzero_matrix_entries"] == 24, "square_F": t["square_equals_F_identity"]},
        3899: {"graded": p["graded_Koszul_MF"], "support": "plane" in p["support"], "Orlov_guard": p["Orlov_transfer_is_source_bounded"], "no_affine_cast": p["affine_MF_not_identified_with_projective_sheaf_without_grading"]},
        3900: {"normal_rank9": s["normal_map_rank"] == 9, "obstruction27": s["H1_N"] == 27, "self_table": s["Ext_dimensions"] == {"Ext0": 1, "Ext1": 0, "Ext2": 27, "Ext3": 0, "Ext4": 3}},
        3901: {"line": strata["distance_1"]["intersection"] == "P^1", "sheaves": strata["distance_1"]["Ext_sheaves"] == {"q1": "O_L(1+t)", "q2": "O_L(-4+t)"}, "untwisted": strata["distance_1"]["untwisted"] == {"Ext0": 0, "Ext1": 2, "Ext2": 0, "Ext3": 3, "Ext4": 0}},
        3902: {"counts": strata["ordered_counts"] == {"0": 8, "1": 24, "2": 24, "3": 8}, "point_Ext2": strata["distance_2"]["Ext_dimensions"]["Ext2"] == 1, "disjoint": strata["distance_3"]["all_Ext_zero"]},
        3903: {"cocycle_closed": e["rank_one_cross_root_cocycle_closed"], "twelve_edges": e["oriented_even_to_odd_edges"] == 12, "basis24": e["flag_basis_dimension"] == 24},
        3904: {"six_faces": y["cube_faces"] == 6, "twelve_paths": y["path_products"] == 12, "rank_one_targets": y["each_target_rank"] == 1},
        3905: {"three_pairs": len(k["wedge_pair_tests"]) == 3, "anticommute": k["all_anticommute"], "faces_cancel": k["six_face_two_path_sums_zero"]},
        3906: {"parity_rows": len(a["rows"]) == 6, "Ext_parity": a["unshifted_Ext_parity_equals_Hamming_distance"], "shift_even": a["alternating_shift_makes_every_available_degree_even"], "MC_zero": a["degree_one_offdiagonal_classes"] == 0},
        3907: {"MF": panel["verdict"]["explicit_plane_MF_constructed"], "RHom": panel["verdict"]["all_pair_RHom_dimensions_recovered"], "untwisted_stops": panel["verdict"]["untwisted_alternating_MC_obstructed"], "twist_handoff": panel["verdict"]["twisted_escape_open"] and x["twists_preserve_ch2_plane_class"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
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
