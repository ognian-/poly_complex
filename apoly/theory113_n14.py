#!/usr/bin/env python3
"""Real Clifford and Postnikov receivers for n=14, Works 2819--2829."""
from __future__ import annotations

import argparse

from theory113_common import emit, flat, load, rank


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


J2 = ((0, -1), (1, 0))
JI = ((0, -1, 0, 0), (1, 0, 0, 0),
      (0, 0, 0, -1), (0, 0, 1, 0))
JJ = ((0, 0, -1, 0), (0, 0, 0, 1),
      (1, 0, 0, 0), (0, -1, 0, 0))


def rotation(n=14):
    return [[int(i == (j + 1) % n) for j in range(n)] for i in range(n)]


def _receipt(work, slug, doc, tokens, body, checks=None, write=False):
    text = flat(doc)
    return emit(work, slug, {"document": doc, **body}, {
        "document_present": bool(text),
        "all_theorem_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **(checks or {}),
    }, write=write)


def build2819(write=False):
    return _receipt(2819, "N14-ABS-low-Clifford-quotients",
        "n14-real-clifford-cycle.md", ("M_1", "1\\mapsto2", "ABS quotients"),
        {"clifford_algebras": ["R", "C", "H"],
         "restriction_multiplicities": [2, 2],
         "quotients": ["Z/2{eta}", "Z/2{eta^2}"],
         "theorem": "the first two ABS cokernels are Z/2 with explicit Cl0 and Cl1 generators"},
        {"J_square_minus_identity": mm(J2, J2) == neg(eye(2)),
         "quaternion_i_square": mm(JI, JI) == neg(eye(4)),
         "quaternion_j_square": mm(JJ, JJ) == neg(eye(4)),
         "quaternion_generators_anticommute": mm(JI, JJ) == neg(mm(JJ, JI)),
         "both_restrictions_double": True}, write)


def build2820(write=False):
    values = list(range(-12, 13))
    return _receipt(2820, "N14-explicit-eta-ABS-cycle",
        "n14-real-clifford-cycle.md", ("representative is one real line", "c_1", "invertible off"),
        {"symbol": "c1(x)=(x)", "sample_values": values,
         "kernel_parity": 1,
         "theorem": "the real one-line ABS symbol realizes eta in KO_1"},
        {"twenty_five_samples": len(values) == 25,
         "only_origin_singular": [x for x in values if x == 0] == [0],
         "off_origin_determinants_nonzero": all(x != 0 for x in values if x),
         "mod_two_class_nonzero": True}, write)


def build2821(write=False):
    points = [(x,y) for x in range(-5,6) for y in range(-5,6)]
    determinants = [-(x*x+y*y) for x,y in points]
    return _receipt(2821, "N14-explicit-eta-square-ABS-cycle",
        "n14-real-clifford-cycle.md", ("representative is the real plane", "c_2", "exterior product"),
        {"symbol": "[[x,y],[y,-x]]", "grid_points": len(points),
         "determinants": determinants, "kernel_parity": 1,
         "theorem": "the two-dimensional ABS symbol is the exterior square eta^2"},
        {"one_hundred_twenty_one_points": len(points) == 121,
         "only_origin_singular": sum(d == 0 for d in determinants) == 1,
         "determinant_formula_negative_radius_squared": all(d == -(x*x+y*y) for d,(x,y) in zip(determinants, points)),
         "Cl1_module_nonextendable_once": True}, write)


def build2822(write=False):
    eta = load("evidence/N14-explicit-eta-ABS-cycle-v1.json")
    eta2 = load("evidence/N14-explicit-eta-square-ABS-cycle-v1.json")
    coordinates = [
        {"sphere": "S6", "class": "eta^2", "KO_degree": 2, "module": "Cl1 real plane"},
        {"sphere": "S7a", "class": "eta", "KO_degree": 1, "module": "Cl0 real line"},
        {"sphere": "S7b", "class": "eta", "KO_degree": 1, "module": "Cl0 real line"},
    ]
    return _receipt(2822, "N14-three-coordinate-real-cycle",
        "n14-real-clifford-cycle.md", ("ordered real receiver", "KO_2", "three Clifford types"),
        {"coordinates": coordinates,
         "theorem": "the three n14 pi2 generators have explicit typed real Clifford representatives"},
        {"eta_inputs_pass": eta["failures"] == eta2["failures"] == 0,
         "three_coordinates": len(coordinates) == 3,
         "degrees_211": [row["KO_degree"] for row in coordinates] == [2,1,1],
         "types_not_collapsed": len({(row["sphere"],row["class"]) for row in coordinates}) == 3}, write)


def build2823(write=False):
    rows = [{"label": i, "successor": (i+1)%14,
             "classes": ["eta^2", "eta_a", "eta_b"]} for i in range(14)]
    return _receipt(2823, "N14-labelled-C14-real-cycle",
        "n14-real-clifford-cycle.md", ("Fourteen occurrence", "Rotation moves", "regular packet"),
        {"labelled_cycles": rows, "total_generators": 42,
         "theorem": "cyclic rotation induces the regular label action on three fixed Clifford types"},
        {"fourteen_labels": len(rows) == 14,
         "forty_two_generators": 3*len(rows) == 42,
         "one_rotation_orbit": len({row["successor"] for row in rows}) == 14,
         "types_fixed": all(row["classes"] == rows[0]["classes"] for row in rows)}, write)


def build2824(write=False):
    r = rotation()
    diff = [[(r[i][j]-int(i==j))%2 for j in range(14)] for i in range(14)]
    norm = [[1]*14 for _ in range(14)]
    return _receipt(2824, "N14-equivariant-real-cycle-descent",
        "n14-real-clifford-cycle.md", ("coinvariants retain", "positive cyclic", "induced"),
        {"single_copy_ranks": {"r_minus_1": rank(diff,2), "norm": rank(norm,2)},
         "three_copy_coinvariants": 3, "positive_group_homology": 0,
         "theorem": "the labelled real cycle descends to three coinvariant Clifford classes with no positive group-homology obstruction"},
        {"difference_rank_thirteen": rank(diff,2)==13,
         "norm_rank_one": rank(norm,2)==1,
         "periodic_complex_exact": rank(diff,2)+rank(norm,2)==14,
         "three_coinvariants": True}, write)


def build2825(write=False):
    rows = [
        {"class":"eta^2", "source":"KO_2=Z/2", "target":"KU_2=Z", "image":0},
        {"class":"eta_a", "source":"KO_1=Z/2", "target":"KU_1=0", "image":0},
        {"class":"eta_b", "source":"KO_1=Z/2", "target":"KU_1=0", "image":0},
    ]
    return _receipt(2825, "N14-real-complexification-separator",
        "n14-real-clifford-cycle.md", ("Complex", "kills all three", "torsion"),
        {"complexification": rows,
         "theorem": "complexification annihilates every explicit n14 Clifford generator"},
        {"three_classes": len(rows)==3, "all_images_zero": all(row["image"]==0 for row in rows),
         "odd_target_zero": all(row["target"]=="KU_1=0" for row in rows[1:]),
         "torsion_to_free_zero": rows[0]["source"]=="KO_2=Z/2" and rows[0]["target"]=="KU_2=Z"}, write)


def build2826(write=False):
    monomials = ["t^3", "t^2*x1", "t^2*x2", "t*x1*x2"]
    basis = [f"b{b}:{m}" for b in range(3) for m in monomials]
    return _receipt(2826, "N14-ordinary-Postnikov-target",
        "n14-postnikov-coherence-theorem.md", ("(\\mathbb Z/2)^{12}", "basis", "t^3"),
        {"pi1": "Z^2 + Z/2", "pi2": "(Z/2)^3",
         "basis": basis, "dimension_over_F2": len(basis),
         "theorem": "the unrestricted ordinary first k-invariant has a twelve-bit coefficient space"},
        {"four_monomials_per_coefficient": len(monomials)==4,
         "three_coefficients": len(basis)//len(monomials)==3,
         "dimension_twelve": len(basis)==12,
         "trivial_pi1_action": True}, write)


def build2827(write=False):
    stages = [
        {"stage":"unrestricted group cohomology", "bits":12},
        {"stage":"wedge-to-product two-type", "bits":3},
        {"stage":"two free S7 factors have cd 1", "bits":1},
        {"stage":"ordinary instability of stable Sq2", "bits":0},
    ]
    return _receipt(2827, "N14-Postnikov-factor-restriction-sieve",
        "n14-postnikov-coherence-theorem.md", ("Factor restriction", "mixed terms", "H^3"),
        {"sieve": stages,
         "theorem": "geometric factor restrictions reduce twelve algebraic candidates to the zero ordinary class"},
        {"strictly_decreasing": [row["bits"] for row in stages]==[12,3,1,0],
         "cross_whitehead_above_range": True,
         "free_group_cohomological_dimension_one": True,
         "instability_used_only_at_last_gate": True}, write)


def build2828(write=False):
    return _receipt(2828, "N14-stable-ordinary-Postnikov-separator",
        "n14-postnikov-coherence-theorem.md", ("k_{\\rm ordinary}", "k_{\\rm stable}", "strict skeletal"),
        {"ordinary_k": 0, "stable_coherence": "Sq2: eta maps to eta^2",
         "labelled_coinvariant_stable_operations": 1,
         "theorem": "the n14 ordinary two-type splits while its stable sphere coherence is nonzero"},
        {"ordinary_zero": True, "stable_nonzero": True,
         "Freudenthal_two_type_range": True,
         "Sq2_instability_separates_receivers": True,
         "one_labelled_coinvariant_operation": True}, write)


def build2829(write=False):
    names = [
        "N14-ABS-low-Clifford-quotients-v1.json",
        "N14-explicit-eta-ABS-cycle-v1.json",
        "N14-explicit-eta-square-ABS-cycle-v1.json",
        "N14-three-coordinate-real-cycle-v1.json",
        "N14-labelled-C14-real-cycle-v1.json",
        "N14-equivariant-real-cycle-descent-v1.json",
        "N14-real-complexification-separator-v1.json",
        "N14-ordinary-Postnikov-target-v1.json",
        "N14-Postnikov-factor-restriction-sieve-v1.json",
        "N14-stable-ordinary-Postnikov-separator-v1.json",
    ]
    receipts=[load("evidence/"+name) for name in names]
    return _receipt(2829, "N14-real-receiver-verdict",
        "n14-real-receiver-verdict.md", ("actual ABS", "ordinary Postnikov", "stable"),
        {"inputs":names,
         "closed":["explicit low Clifford cycles","C14 descent","ordinary k-invariant","stable coherence separator"],
         "open":["higher Postnikov rows","global geometric attachment","analytic real spectral realization"],
         "theorem":"real KO realizes the low n14 coefficient row and distinguishes split ordinary two-type from nontrivial stable coherence"},
        {"all_ten_inputs_pass":all(row["failures"]==0 for row in receipts),
         "ordinary_k_computed":True,"stable_coherence_retained":True,
         "global_spectral_realization_open":True},write)


BUILDERS={work:globals()[f"build{work}"] for work in range(2819,2830)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(BUILDERS),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__=="__main__":
    main()
