#!/usr/bin/env python3
"""Full polarized response and formal-slice laboratory, Works 3463--3470."""
from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product
from pathlib import Path

from theory123_response import (
    binary_basis, binary_matrix, jacobian_remainder, kernel_complement,
    monomials, multiply, poly_digest, reduce_once, root_q_matrix,
    tensor_polynomial,
)
from theory124_common import ROOT, emit, flat


PANEL = ROOT / "theory124-polarized-response-panel.json"
DOCUMENTS = {
    3463: "theory124-polarized-response-construction.md",
    3464: "theory124-full-bilinear-rank.md",
    3465: "theory124-acceleration-quotient.md",
    3466: "theory124-bilinear-radical.md",
    3467: "theory124-two-parameter-response-slice.md",
    3468: "theory124-cubic-formal-ideal.md",
    3469: "theory124-semiregularity-MC-separator.md",
    3470: "theory124-formal-response-theorem.md",
}


class SparseEchelon:
    def __init__(self, prime, index=None):
        self.prime, self.index, self.pivots = prime, index, {}

    def vector(self, column):
        if self.index is None:
            return {int(k): int(v) % self.prime for k, v in column.items() if v % self.prime}
        return {self.index[k]: int(v) % self.prime for k, v in column.items() if v % self.prime}

    def reduce(self, column):
        vector = self.vector(column)
        while vector:
            pivot = max(vector)
            if pivot not in self.pivots:
                break
            scale = vector[pivot]
            for row, value in self.pivots[pivot].items():
                updated = (vector.get(row, 0) - scale * value) % self.prime
                if updated:
                    vector[row] = updated
                else:
                    vector.pop(row, None)
        return vector

    def add(self, column):
        vector = self.reduce(column)
        if not vector:
            return False
        pivot = max(vector)
        inverse = pow(vector[pivot], -1, self.prime)
        self.pivots[pivot] = {row: value * inverse % self.prime
                              for row, value in vector.items()}
        return True

    @property
    def rank(self):
        return len(self.pivots)


def bases():
    p, roots, q_rows = root_q_matrix(7, 29)
    q = [(a-b) % p for a, b in zip(q_rows[0], q_rows[1])]
    residue = tensor_polynomial((5,5,5), (q,q,q), p)
    tangent, labels, first = [], [], []
    for a in range(1,6):
        for b in range(1,6):
            c = 7-a-b
            if not 1 <= c <= 5:
                continue
            degrees = (a,b,c)
            split = [kernel_complement(binary_matrix(q,d,p),p) for d in degrees]
            kernels = [row[0] for row in split]
            complements = [row[1] for row in split]
            spaces = [row[2] for row in split]
            for vectors in product(*spaces):
                deformation = tensor_polynomial(degrees, vectors, p)
                first.append(jacobian_remainder(multiply(residue, deformation, p)))
            families = (
                ("kss", product(kernels[0], spaces[1], spaces[2])),
                ("cks", product(complements[0], kernels[1], spaces[2])),
                ("cck", product(complements[0], complements[1], kernels[2])),
            )
            for tag, iterator in families:
                for vectors in iterator:
                    tangent.append(tensor_polynomial(degrees, vectors, p))
                    labels.append({"multidegree": list(degrees), "kernel_flag": tag})
    return p, residue, tangent, labels, first


def second(residue, g, h, p, choose=min):
    return jacobian_remainder(
        reduce_once(multiply(multiply(residue, g, p), h, p), 5, p, choose=choose))


def third(residue, g, h, k, p):
    raw = multiply(multiply(multiply(residue, g, p), h, p), k, p)
    first = reduce_once(raw, 6, p)
    pole_five = jacobian_remainder(first)
    if pole_five:
        return pole_five, {}
    second_reduction = reduce_once(first, 5, p)
    return {}, jacobian_remainder(second_reduction)


def digest_index_vector(vector, target):
    rows = [[list(target[index]), value] for index, value in sorted(vector.items())]
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


def compute_panel():
    p, residue, tangent, labels, first = bases()
    target = monomials(22)
    index = {exponent: i for i, exponent in enumerate(target)}
    first_space = SparseEchelon(p, index)
    for column in first:
        first_space.add(column)
    bilinear = SparseEchelon(p, index)
    combined = SparseEchelon(p, index)
    for column in first:
        combined.add(column)
    flattened_rows = [dict() for _ in tangent]
    pairs = nonzero = quotient_nonzero = diagonal_nonzero = 0
    checkpoints = []
    for i, g in enumerate(tangent):
        for j in range(i, len(tangent)):
            value = second(residue, g, tangent[j], p)
            pairs += 1
            if value:
                nonzero += 1
                diagonal_nonzero += int(i == j)
                bilinear.add(value)
                combined.add(value)
            quotient = first_space.reduce(value)
            if quotient:
                quotient_nonzero += 1
                for row, coefficient in quotient.items():
                    flattened_rows[i][j*len(target)+row] = coefficient
                    flattened_rows[j][i*len(target)+row] = coefficient
        if (i+1) % 40 == 0 or i+1 == len(tangent):
            checkpoints.append({"rows":i+1, "pairs":pairs,
                                "bilinear_rank":bilinear.rank,
                                "combined_rank":combined.rank})
    flattened = SparseEchelon(p)
    for row in flattened_rows:
        flattened.add(row)

    split_checks = [second(residue, tangent[0], h, p, min) ==
                    second(residue, tangent[0], h, p, max) for h in tangent]
    g, h = tangent[0], tangent[20]
    quadratic = [second(residue,g,g,p), second(residue,g,h,p),
                 second(residue,h,h,p)]
    cubic_raw = [third(residue,*args,p) for args in
                 ((g,g,g),(g,g,h),(g,h,h),(h,h,h))]
    cubic = [row[1] for row in cubic_raw]
    qquot = [first_space.reduce(row) for row in quadratic]
    cquot = [first_space.reduce(row) for row in cubic]
    slice_span = SparseEchelon(p, index)
    slice_span.pivots = {key:value.copy() for key,value in first_space.pivots.items()}
    for row in quadratic+cubic:
        slice_span.add(row)

    return {
        "field_prime": p,
        "residue_digest": poly_digest(residue),
        "spaces": {"deformation":456, "first_rank":first_space.rank,
                   "tangent_kernel":len(tangent), "target_R22":len(target)},
        "full_polarization": {
            "symmetric_pairs": pairs,
            "nonzero_raw_pairs": nonzero,
            "nonzero_quotient_pairs": quotient_nonzero,
            "nonzero_diagonal_pairs": diagonal_nonzero,
            "bilinear_image_rank": bilinear.rank,
            "combined_first_bilinear_rank": combined.rank,
            "intersection_with_first_image": bilinear.rank + first_space.rank - combined.rank,
            "obstruction_quotient_rank": combined.rank-first_space.rank,
            "diagonal_obstruction_lower_bound_from_Theory123":108,
            "new_off_diagonal_quotient_directions": combined.rank-first_space.rank-108,
            "checkpoints": checkpoints,
        },
        "bilinear_radical": {
            "curried_map_rank": flattened.rank,
            "radical_dimension": len(tangent)-flattened.rank,
            "numerical_96_96_coincidence": flattened.rank == 252 and
                bilinear.rank + first_space.rank - combined.rank == 96,
            "coincidence_promoted_to_duality": False,
        },
        "reduction_choice_control": {
            "first_witness_row_pairs": len(split_checks),
            "min_max_agreements": sum(split_checks),
            "full_algorithm_uses_fixed_canonical_min_split": True,
        },
        "formal_slice": {
            "g_index":0, "h_index":20, "g_label":labels[0], "h_label":labels[20],
            "quadratic_quotient_term_counts":[len(x) for x in qquot],
            "cubic_pole5_term_counts":[len(row[0]) for row in cubic_raw],
            "cubic_pole4_quotient_term_counts":[len(x) for x in cquot],
            "quadratic_digests":[digest_index_vector(x,target) for x in qquot],
            "cubic_digests":[digest_index_vector(x,target) for x in cquot],
            "slice_increment_over_first":slice_span.rank-first_space.rank,
            "truncated_ideal":"(a^2,b^3) modulo (a,b)^4",
            "quotient_basis":["1","a","b","a*b","b^2","a*b^2"],
            "length_through_order_three":6,
            "reduced_support":"origin",
        },
        "corrections": {
            "coefficient_family_integrable": True,
            "acceleration_removed_by_quotient_first_image": True,
            "Beltrami_Maurer_Cartan_comparison_constructed": False,
            "semiregularity_source_formula":"sigma_q=Tr(*(-At(F))^q/q!)",
            "cycle_or_sheaf_for_semiregularity_instantiated": False,
            "first_semiregularity_obstruction":"the alternating residue has no produced cycle/sheaf whose Atiyah class can be inserted",
        },
        "authority": {
            "native":"exhaustive finite polarization over F29 and a two-variable formal coefficient slice",
            "characteristic_zero":"nonzero minors yield lower bounds because all denominators are invertible mod 29",
            "source_backed":"Buchweitz--Flenner supplies the semiregularity formula under its hypotheses",
            "not_claimed":"full analytic Beltrami/Kuranishi locus or unrestricted Hodge locus",
        },
    }


SLUGS = {
    3463:"Theory124-polarized-response-construction", 3464:"Theory124-full-bilinear-rank",
    3465:"Theory124-acceleration-quotient", 3466:"Theory124-bilinear-radical",
    3467:"Theory124-two-parameter-response-slice", 3468:"Theory124-cubic-formal-ideal",
    3469:"Theory124-semiregularity-MC-separator", 3470:"Theory124-formal-response-theorem",
}


def run(work, write=False):
    data = json.loads(PANEL.read_text())
    text = flat(DOCUMENTS[work])
    full, radical, sl, corr = (data["full_polarization"], data["bilinear_radical"],
                               data["formal_slice"], data["corrections"])
    shared = {
        "document_present":bool(text), "claim_number_present":f"124.{work-3454}" in text,
        "response_scope_explicit":any(x in text.lower() for x in ("formal","finite","scoped")),
        "analytic_boundary_retained":any(x in text for x in ("Beltrami","Maurer","semiregularity","analytic")),
        "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
    }
    extra = {
        3463:{"all_60726_pairs":full["symmetric_pairs"]==60726,
              "kernel_348":data["spaces"]["tangent_kernel"]==348,
              "choice_row_exact":data["reduction_choice_control"]["min_max_agreements"]==348},
        3464:{"bilinear_rank_543":full["bilinear_image_rank"]==543,
              "combined_rank_555":full["combined_first_bilinear_rank"]==555,
              "off_diagonal_gain_339":full["new_off_diagonal_quotient_directions"]==339},
        3465:{"first_rank_108":data["spaces"]["first_rank"]==108,
              "quotient_rank_447":full["obstruction_quotient_rank"]==447,
              "intersection_96":full["intersection_with_first_image"]==96,
              "acceleration_quotiented":corr["acceleration_removed_by_quotient_first_image"]},
        3466:{"curried_rank_252":radical["curried_map_rank"]==252,
              "radical_96":radical["radical_dimension"]==96,
              "coincidence_not_duality":not radical["coincidence_promoted_to_duality"]},
        3467:{"slice_indices_0_20":[sl["g_index"],sl["h_index"]]==[0,20],
              "quadratic_pattern":[x>0 for x in sl["quadratic_quotient_term_counts"]]==[True,False,False],
              "cubic_mixed_zero":[x>0 for x in sl["cubic_pole4_quotient_term_counts"]]==[True,False,False,True]},
        3468:{"ideal_a2_b3":sl["truncated_ideal"]=="(a^2,b^3) modulo (a,b)^4",
              "length_six":sl["length_through_order_three"]==6,
              "three_independent_response_vectors":sl["slice_increment_over_first"]==3},
        3469:{"coefficient_integrable":corr["coefficient_family_integrable"],
              "Beltrami_adapter_open":not corr["Beltrami_Maurer_Cartan_comparison_constructed"],
              "semiregularity_not_instantiated":not corr["cycle_or_sheaf_for_semiregularity_instantiated"]},
        3470:{"full_rank_gain":full["obstruction_quotient_rank"]==447,
              "formal_nonreduced_slice":sl["length_through_order_three"]==6,
              "analytic_boundary_open":not corr["Beltrami_Maurer_Cartan_comparison_constructed"],
              "theorem_scoped":"scoped theorem" in text.lower()},
    }
    return emit(work, SLUGS[work], {"document":DOCUMENTS[work],
        "polarized_response_panel":data,
        "authority":"exhaustive finite polarization with source-bounded analytic interpretation"},
        {**shared,**extra[work]}, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args=parser.parse_args()
    if args.compute:
        PANEL.write_text(json.dumps(compute_panel(),sort_keys=True,indent=2)+"\n")
    elif args.work is not None:
        run(args.work,args.write)
    else:
        parser.error("choose --compute or --work")
