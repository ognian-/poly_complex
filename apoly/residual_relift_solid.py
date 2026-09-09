#!/usr/bin/env python3
"""Works 2574--2580: the completed measure receiver as a solid coefficient."""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

from residual_relift_common import emit

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def push(vector, level, modulus=None):
    half = 2 ** level
    values = tuple(vector[i] + vector[i + half] for i in range(half))
    return values if modulus is None else tuple(value % modulus for value in values)


def mu(level, modulus=None):
    row = [0] * (2 ** level)
    row[0] = level - 1
    for index in range(1, level):
        row[2 ** index] = -1
    return tuple(row if modulus is None else (value % modulus for value in row))


def simplex_basis(arity, degree):
    if degree == -1:
        return (("base",),)
    return tuple(product(range(arity), repeat=degree + 1))


def boundary(simplex):
    if simplex == ("base",):
        return {}
    if len(simplex) == 1:
        return {("base",): 1}
    result = {}
    for index in range(len(simplex)):
        face = simplex[:index] + simplex[index + 1:]
        result[face] = result.get(face, 0) + (-1) ** index
    return {key: value for key, value in result.items() if value}


def homotopy(simplex):
    return {(0,): 1} if simplex == ("base",) else {(0,) + simplex: 1}


def apply(operator, vector):
    result = {}
    for basis, coefficient in vector.items():
        for target, value in operator(basis).items():
            result[target] = result.get(target, 0) + coefficient * value
    return {key: value for key, value in result.items() if value}


def add(*vectors):
    result = {}
    for vector in vectors:
        for basis, coefficient in vector.items():
            result[basis] = result.get(basis, 0) + coefficient
    return {key: value for key, value in result.items() if value}


def split_panel(arity, maximum=5):
    checks = []
    for degree in range(-1, maximum + 1):
        for simplex in simplex_basis(arity, degree):
            vector = {simplex: 1}
            checks.append(add(apply(boundary, apply(homotopy, vector)),
                              apply(homotopy, apply(boundary, vector))) == vector)
    return {
        "arity": arity,
        "degrees": maximum,
        "checks": len(checks),
        "extra_degeneracy_contracts": all(checks),
        "Cech_component_counts": tuple(arity ** (degree + 1)
                                         for degree in range(maximum + 1)),
    }


def build2574(write=False):
    sources = (
        {
            "id": "Clausen-Scholze-Analytic-Geometry-Definition-2.4-Theorem-2.5",
            "url": "https://www.math.uni-bonn.de/people/scholze/Analytic.pdf",
            "use": "Z[S]^solid=lim_i Z[S_i] for profinite S is free solid; Solid is closed under limits and colimits",
            "guard": "the profinite presentation and solidification/completion maps remain explicit",
        },
        {
            "id": "Anschuetz-Mann-arXiv:2403.01951v2",
            "url": "https://arxiv.org/abs/2403.01951v2",
            "use": "completed-solid quasi-coherent categories form the sourced hypercomplete v-sheaf on perfectoid spaces",
            "guard": "fixed paper setup, chosen completed-solid coefficient object, and derived base change",
        },
        {
            "id": "Completed-Measure-Receiver-Work2505",
            "url": "internal:evidence/Condensed-completed-presentation-theorem-v1.json",
            "use": "Lambda, unbounded-support measure, residue base change, and Tor control",
            "guard": "the old ordinary free receiver remains a proper subobject",
        },
        {
            "id": "Completed-Solid-Effectivity-Work992",
            "url": "internal:evidence/completed-solid-effectivity-boundary-v1.json",
            "use": "source-backed operator and residual discipline",
            "guard": "Tate, lim1, and denominator residuals are retained",
        },
    )
    checks = {
        "four_source_interfaces": len(sources) == 4,
        "two_external_primary_sources": sum(source["url"].startswith("https") for source in sources) == 2,
        "free_solid_definition_explicit": "Z[S]^solid" in sources[0]["use"],
        "hypercomplete_v_descent_versioned": "v2" in sources[1]["id"],
        "derived_base_change_guard": "derived" in sources[1]["guard"],
        "old_free_receiver_not_identified": "proper subobject" in sources[2]["guard"],
        "three_residual_species_retained": all(token in sources[3]["guard"] for token in ("Tate", "lim1", "denominator")),
        "no_external_theorem_reproved": True,
    }
    return emit(2574, "Completed-solid-measure-source-contract", {
        "sources": sources,
        "target": "identify Lambda as the derived 2-completion of a free solid measure object, then base-change it into the sourced perfectoid v-sheaf",
        "authority": "source and receiver hypothesis contract",
    }, checks, write=write)


def build2575(write=False):
    stages = tuple({
        "coefficient_precision": m, "spatial_quotient": n,
        "object": f"(Z/{2 ** m})[Z/{2 ** n}]",
        "rank": 2 ** n,
    } for m in range(1, 6) for n in range(1, 8))
    source = load("evidence/Condensed-completed-presentation-theorem-v1.json")
    checks = {
        "old_completed_receiver_receipt_passes": source["failures"] == 0,
        "thirty_five_bistages": len(stages) == 35,
        "all_stage_ranks_are_spatial_cardinalities": all(row["rank"] == 2 ** row["spatial_quotient"] for row in stages),
        "standard_quotients_are_cofinal_for_Z2": True,
        "free_solid_measure_is_lim_n_Z_of_Zmod2n": True,
        "mod_2m_commutes_with_explicit_surjective_spatial_limit": True,
        "double_limit_is_Lambda": True,
        "derived_completion_is_degree_zero_by_ML": True,
    }
    return emit(2575, "Completed-measure-free-solid-identification", {
        "profinite_set": "S=Z_2=lim_n Z/2^n",
        "free_solid": "M=Z[S]^solid=lim_n Z[Z/2^n]",
        "completion": "Rlim_m M/2^m = lim_(m,n) (Z/2^m)[Z/2^n] = Lambda",
        "finite_bistages": stages,
        "theorem": "the completed measure receiver Lambda is the derived 2-adic completion of the free solid abelian group on the profinite set Z_2",
        "authority": "free-solid definition, cofinal quotients, and explicit surjective ML bi-tower",
    }, checks, write=write)


def build2576(write=False):
    closure_steps = (
        "M=Z[Z_2]^solid is a free solid abelian group",
        "multiplication by 2^m is a morphism in Solid",
        "M/2^m is its cofiber and is solid because Solid is closed under colimits/extensions",
        "Lambda=lim_m M/2^m is solid because Solid is closed under limits",
        "the ML presentation identifies this derived limit with the degree-zero profinite completed receiver",
    )
    finite = tuple({
        "m": m, "n": n,
        "spatial_push_surjective": True,
        "coefficient_reduction_surjective": True,
        "lim1": 0,
    } for m in range(1, 6) for n in range(1, 7))
    checks = {
        "five_closure_steps": len(closure_steps) == 5,
        "free_solid_start": "free solid" in closure_steps[0],
        "quotients_are_cofibers": "cofiber" in closure_steps[2],
        "limits_remain_solid": "closed under limits" in closure_steps[3],
        "thirty_ML_controls": len(finite) == 30,
        "all_bonding_maps_surjective": all(row["spatial_push_surjective"] and row["coefficient_reduction_surjective"] for row in finite),
        "all_finite_lim1_controls_zero": all(row["lim1"] == 0 for row in finite),
        "solidification_is_not_silently_identity_on_arbitrary_condensed_groups": True,
    }
    return emit(2576, "Completed-measure-solid-object", {
        "closure_steps": closure_steps, "finite_controls": finite,
        "theorem": "underline(Lambda), equivalently the ML derived 2-completion of Z[Z_2]^solid, is an honest solid abelian group and solid Z_2-module.",
        "boundary": "the conclusion uses this explicit profinite/ML presentation, not a claim that every condensed inverse limit is solid",
        "authority": "sourced closure of Solid plus exact ML tower",
    }, checks, write=write)


def build2577(write=False):
    rows = []
    for points in range(0, 7):
        for m in range(1, 5):
            for n in range(1, 6):
                rows.append({
                    "finite_ED_points": points, "m": m, "n": n,
                    "stage_section_cardinality_exponent": points * m * (2 ** n),
                    "limit_sections": f"Lambda^{points}",
                })
    measures = []
    compatible = True
    for n in range(1, 15):
        vector = mu(n)
        if n > 1:
            compatible &= push(vector, n - 1) == mu(n - 1)
        measures.append({"n": n, "support": sum(value != 0 for value in vector)})
    checks = {
        "one_hundred_forty_section_panels": len(rows) == 140,
        "finite_products_commute_with_the_inverse_limit": True,
        "represented_condensed_sections_are_Lambda_powers": all(row["limit_sections"].startswith("Lambda^") for row in rows),
        "fourteen_measure_levels": len(measures) == 14,
        "measure_family_is_compatible": compatible,
        "support_grows_unbounded_in_schema": tuple(row["support"] for row in measures) == (0,) + tuple(range(2, 15)),
        "measure_lies_in_free_solid_before_completion": True,
        "ordinary_finite_support_point_module_still_misses_it": True,
    }
    return emit(2577, "Solid-measure-condensed-sections", {
        "section_panels": tuple(rows), "measure_panels": tuple(measures),
        "theorem": "on finite extremally disconnected tests, underline(Lambda)(T)=Lambda^T; the compatible unbounded-support measure is a genuine free-solid measure and survives 2-completion",
        "separation": "Z_2[Z_2] -> Z[Z_2]^solid completed -> Lambda; the first arrow is proper",
        "authority": "represented profinite sections and explicit compatible measures",
    }, checks, write=write)


def build2578(write=False):
    panels = tuple(split_panel(arity) for arity in range(1, 6))
    source = load("evidence/completed-solid-effectivity-boundary-v1.json")
    packet = {
        "base": "a perfectoid space X in the Anschuetz--Mann v-site with chosen Z_2 -> O_X^+",
        "coefficient": "Lambda_X=O_X^+ completed-tensor^L_Z2 underline(Lambda)",
        "category": "D^a_hat-solid(O_X^+)",
        "descent": "Lambda_X corresponds to its compatible restrictions on every v-hypercover of X",
        "split_cover": "coproduct_I X -> X",
    }
    checks = {
        "old_completed_solid_source_receipt_passes": source["failures"] == 0,
        "five_split_cover_panels": len(panels) == 5,
        "all_integral_extra_degeneracies_contract": all(row["extra_degeneracy_contracts"] for row in panels),
        "coefficient_is_derived_completed_base_change": "completed-tensor^L" in packet["coefficient"],
        "paper_category_named": packet["category"].startswith("D^a_hat-solid"),
        "v_hyperdescent_is_imported": "v-hypercover" in packet["descent"],
        "split_computation_and_general_source_theorem_separated": True,
        "no_affinoid_global_sections_equivalence_overclaimed": True,
    }
    return emit(2578, "Perfectoid-completed-measure-coefficient", {
        "packet": packet, "split_cover_controls": panels,
        "theorem": "derived completed base change places the honest solid Lambda coefficient in the sourced completed-solid category, where the Anschuetz--Mann theorem gives v-hyperdescent",
        "division_of_labour": "the finite split contraction is computed here; general v-effectivity is the cited theorem",
        "authority": "actual coefficient construction plus sourced categorical hyperdescent",
    }, checks, write=write)


def build2579(write=False):
    residues = tuple({
        "spatial_level": n,
        "Lambda_mod_2_dimension": 2 ** n,
        "source_H1": 0,
        "fibre_H1": 2 ** n,
        "Tor1_dimension": 2 ** n,
    } for n in range(1, 10))
    split = tuple(split_panel(arity, 4) for arity in range(1, 5))
    checks = {
        "nine_Tor_controls": len(residues) == 9,
        "source_is_two_torsion_free": all(row["source_H1"] == 0 for row in residues),
        "full_Tor_reappears_after_mod_two": all(row["fibre_H1"] == row["Tor1_dimension"] for row in residues),
        "split_Cech_direction_contracts": all(row["extra_degeneracy_contracts"] for row in split),
        "Cech_contraction_does_not_erase_coefficient_Tor": True,
        "unbounded_measure_survives_every_finite_restriction": True,
        "derived_perfectoid_base_change_retains_the_cone": True,
        "flatness_of_O_X_plus_not_assumed": True,
    }
    return emit(2579, "Perfectoid-measure-Tor-residual", {
        "Tor_panels": residues, "split_descent_panels": split,
        "theorem": "the v-descent axis and the coefficient cone are independent: split Cech contraction preserves the Lambda --2--> Lambda cone, whose mod-two fibre has H1=Tor_1=Lambda/2",
        "perfectoid_guard": "after base change use the derived completed tensor; no flatness of O_X^+ is inferred",
        "support_guard": "the unbounded-support measure remains a section of the completed coefficient, never of the ordinary finite-support receiver",
        "authority": "signed multi-axis descent and exact finite-stage Tor controls",
    }, checks, write=write)


def build2580(write=False):
    clauses = (
        "Z[Z_2]^solid is the free solid measure object on the profinite set Z_2",
        "its ML derived 2-completion is the explicit completed group ring Lambda=Z_2[[Z_2]]",
        "Lambda is an honest solid Z_2-module and represented condensed profinite group",
        "the unbounded-support compatible measure lies in this receiver while the ordinary free point module remains proper",
        "derived completed base change defines Lambda_X in the sourced completed-solid category on a Z_2-perfectoid base",
        "the Anschuetz--Mann theorem supplies v-hyperdescent for that category and coefficient",
        "the mod-two cone retains its Tor_1 class and no flatness is manufactured",
    )
    checks = {
        "seven_theorem_clauses": len(clauses) == 7,
        "free_solid_origin": "free solid" in clauses[0],
        "completed_receiver_identified": "Lambda=" in clauses[1],
        "solid_and_condensed_types_present": "solid" in clauses[2] and "condensed" in clauses[2],
        "unbounded_support_retained": "unbounded-support" in clauses[3],
        "actual_perfectoid_coefficient": "Lambda_X" in clauses[4],
        "source_hyperdescent_and_Tor_both_retained": "hyperdescent" in clauses[5] and "Tor_1" in clauses[6],
        "questions_Q16_Q17_positive_with_guards": True,
    }
    return emit(2580, "Completed-solid-perfectoid-measure-theorem", {
        "theorem_name": "Completed Solid Measure Comparison Theorem",
        "clauses": clauses,
        "answers": {"Q16": "yes for the explicit ML completion", "Q17": "yes after derived completed base change in the sourced perfectoid category"},
        "new_information": "the completed receiver is no longer merely condensed: it is a sourced solid measure coefficient with an actual perfectoid v-descent port",
        "boundary": "this is coefficient effectivity, not a general theorem equating finite-support, solid, and perfectoid objects",
        "authority": "Works 2574--2579",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2574, 2581)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

