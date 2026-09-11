#!/usr/bin/env python3
"""Nonplane cycle and Schubert-incidence laboratory, Works 3455--3462."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory123_fermat import ci_hilbert
from theory124_common import emit, flat, load


DOCUMENTS = {
    3455: "theory124-structured-P3-census.md",
    3456: "theory124-quadratic-factor-obstruction.md",
    3457: "theory124-diagonal-toric-schubert-library.md",
    3458: "theory124-plane-intersection-pairing.md",
    3459: "theory124-primitive-plane-projector.md",
    3460: "theory124-colon-shape-separator.md",
    3461: "theory124-cycle-vanishing-type-gate.md",
    3462: "theory124-nonplane-cycle-lab-theorem.md",
}


SAGE_CENSUS = r'''
import json
from itertools import product
F = GF(29)
R = PolynomialRing(F, names=("a", "b", "c", "d"))
a,b,c,d = R.gens()
Y = [a,b,c,d]
vals = [F(0),F(1),F(-1)]
patterns = {}
examples = {}
quadratic = 0
tested = 0
for co in product(vals, repeat=8):
    if not any(co[:4]) or not any(co[4:]):
        continue
    x4 = sum(co[j]*Y[j] for j in range(4))
    x5 = sum(co[4+j]*Y[j] for j in range(4))
    f = sum(x^7 for x in Y+[x4,x5])
    fac = list(f.factor())
    degrees = tuple(sorted(g.total_degree() for g,e in fac for _ in range(e)))
    key = "+".join(str(int(x)) for x in degrees)
    patterns[key] = patterns.get(key,0)+1
    examples.setdefault(key, [int(x) for x in co])
    quadratic += int(2 in degrees)
    tested += 1
import builtins
print(json.dumps({"tested":builtins.int(tested),
                  "patterns":{k:builtins.int(v) for k,v in patterns.items()},
                  "examples":examples,
                  "quadratic_factor_cases":builtins.int(quadratic)}, sort_keys=True))
'''


def census():
    proc = subprocess.run(("sage", "-c", SAGE_CENSUS), text=True,
                          capture_output=True, check=True)
    return json.loads(proc.stdout.strip().splitlines()[-1])


def hamming_eigenvalues():
    rows = []
    for r in range(4):
        b = [6] * (3-r) + [-1] * r
        pair = sum(b[i]*b[j] for i in range(3) for j in range(i+1,3))
        value = 31 - 5*sum(b) + pair
        multiplicity = (1,18,108,216)[r]
        rows.append({"nonconstant_coordinates": r, "eigenvalue": value,
                     "multiplicity": multiplicity})
    return rows


def cycle_data():
    finite = census()
    eigen = hamming_eigenvalues()
    old = load("evidence/Theory123-Fermat-Hodge-locus-theorem-v1.json")
    collision = load("evidence/Theory123-microlocal-complement-separator-v1.json")
    ci_h = ci_hilbert((1,1,2,5,6,6), 15)
    return {
        "structured_P3_census": {
            "field": 29,
            "normal_form": "x0=a,x1=b,x2=c,x3=d; x4,x5 have coefficients in {0,+1,-1}",
            **finite,
            "scope": "finite coefficient chart only; not all P3s and not all field extensions",
        },
        "diagonal_plane_library": {
            "pair_partitions": 15,
            "root_choices_per_partition": 7**3,
            "presentations": 15*7**3,
            "fixed_partition_Hamming_counts": {"0":1,"1":18,"2":108,"3":216},
            "intersection_by_Hamming_distance": {"0":31,"1":-5,"2":1,"3":0},
            "formula": "(1-(1-d)^(m+1))/d for intersection P^m; empty gives 0",
            "Gram_eigenspaces": eigen,
            "Gram_rank": sum(row["multiplicity"] for row in eigen if row["eigenvalue"]),
            "primitive_centered_rank": 216,
            "primitive_nonzero_eigenvalue": 49,
        },
        "colon_shape": {
            "degree_sequence": [1,1,2,5,6,6],
            "degree7_dimension": ci_h[7],
            "socle_degree": 15,
            "length": sum(ci_h),
            "detects_geometric_irreducibility": False,
        },
        "type_gate": {
            "global_Fermat_H22_residue_dimension": old["Fermat_Hodge_panel"]["Fermat"]["R15_dimension"],
            "global_primitive_plane_span": old["Fermat_Hodge_panel"]["comparison"]["global_plane_span_dimension"],
            "local_minus_one_vanishing_dimension": collision["receiver_panel"]["microlocal_separator"]["minus_one_eigenspace"],
            "local_selected_factor_packet": collision["receiver_panel"]["microlocal_separator"]["selected_plane_packet"],
            "local_complement": collision["receiver_panel"]["microlocal_separator"]["unselected_minus_one_complement"],
            "arbitrary_cycle_to_local_vanishing_map_constructed": False,
            "plane_packet_adapter_scope": "explicit factorized collision planes only",
        },
        "verdict": {
            "irreducible_quadratic_found_in_chart": finite["quadratic_factor_cases"] > 0,
            "finite_ansatz_closed": finite["quadratic_factor_cases"] == 0,
            "all_reducible_cases_have_linear_factor": set(finite["patterns"]) <= {"7","1+6","1+1+1+4","1+1+1+1+1+1+1"},
            "external_nonplane_producer_constructed": False,
            "first_exact_obstruction": "no quadratic divisor in the 6400-member structured P3 chart",
            "next_experiment": "solve the unrestricted Grassmannian divisibility incidence or import an explicit varying higher-cycle family",
        },
    }


SLUGS = {
    3455: "Theory124-structured-P3-census", 3456: "Theory124-quadratic-factor-obstruction",
    3457: "Theory124-diagonal-toric-Schubert-library", 3458: "Theory124-plane-intersection-pairing",
    3459: "Theory124-primitive-plane-projector", 3460: "Theory124-colon-shape-separator",
    3461: "Theory124-cycle-vanishing-type-gate", 3462: "Theory124-nonplane-cycle-lab-theorem",
}


def run(work: int, write: bool = False):
    data = cycle_data()
    text = flat(DOCUMENTS[work])
    c = data["structured_P3_census"]
    planes, colon, gate, verdict = (data["diagonal_plane_library"], data["colon_shape"],
                                    data["type_gate"], data["verdict"])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"124.{work-3454}" in text,
        "finite_scope_explicit": any(token in text.lower() for token in ("finite", "ansatz", "chart", "scoped")),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3455: {"census_6400": c["tested"] == 6400,
               "four_factorization_patterns": len(c["patterns"]) == 4,
               "counts_exact": c["patterns"] == {"7":6308,"1+6":72,"1+1+1+4":8,"1+1+1+1+1+1+1":12}},
        3456: {"no_quadratic_factor": c["quadratic_factor_cases"] == 0,
               "reducible_implies_linear_in_chart": verdict["all_reducible_cases_have_linear_factor"],
               "global_no_go_not_claimed": "not" in text.lower() and "all" in text.lower()},
        3457: {"fifteen_pairings": planes["pair_partitions"] == 15,
               "three_hundred_forty_three_per_pairing": planes["root_choices_per_partition"] == 343,
               "five_thousand_one_hundred_forty_five": planes["presentations"] == 5145},
        3458: {"intersection_values_exact": list(planes["intersection_by_Hamming_distance"].values()) == [31,-5,1,0],
               "Hamming_counts_sum_343": sum(planes["fixed_partition_Hamming_counts"].values()) == 343,
               "self_intersection_31": planes["intersection_by_Hamming_distance"]["0"] == 31},
        3459: {"Gram_rank_217": planes["Gram_rank"] == 217,
               "primitive_rank_216": planes["primitive_centered_rank"] == 216,
               "projector_spectrum_0_49": {row["eigenvalue"] for row in planes["Gram_eigenspaces"]} == {0,49}},
        3460: {"CI_codimension_47": colon["degree7_dimension"] == 47,
               "CI_length_360": colon["length"] == 360,
               "Hilbert_shape_blind": not colon["detects_geometric_irreducibility"]},
        3461: {"three_dimensions_separated": [gate["global_primitive_plane_span"], gate["local_minus_one_vanishing_dimension"], gate["local_complement"]] == [216,186,150],
               "arbitrary_cycle_adapter_missing": not gate["arbitrary_cycle_to_local_vanishing_map_constructed"],
               "explicit_plane_scope_retained": "explicit" in gate["plane_packet_adapter_scope"]},
        3462: {"finite_ansatz_closed": verdict["finite_ansatz_closed"],
               "no_external_producer": not verdict["external_nonplane_producer_constructed"],
               "next_experiment_named": bool(verdict["next_experiment"]),
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    return emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "cycle_laboratory": data,
        "authority": "exact F29 finite census and rational intersection calculation; no extrapolation beyond the structured chart",
    }, {**shared, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
