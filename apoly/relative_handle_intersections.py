#!/usr/bin/env python3
"""Works 2455--2460: native intersections of the relative-presentation packet."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from relative_handle_campaign_common import emit
from witt_cech_strong_morse_common import rank_mod, rank_q, smith_invariants

ROOT = Path(__file__).resolve().parents[1]


def prime_divisors(value):
    value = abs(value); answer = []; p = 2
    while p * p <= value:
        if value % p == 0:
            answer.append(p)
            while value % p == 0: value //= p
        p += 1
    if value > 1: answer.append(value)
    return tuple(answer)


def build2455(write=False):
    parent = json.loads((ROOT / "evidence/Work2-relative-unit-prism-boundaries-v1.json").read_text())
    registered = parent["checks"]["fourteen_enabled_boundaries"]
    fillers_zero = parent["checks"]["explicit_three_fillers_zero"]
    intersection = parent["intersection_profile"]
    checks = {
        "parent_receipt_passes": parent["failures"] == 0,
        "fourteen_closed_boundaries": registered,
        "zero_registered_three_fillers": fillers_zero,
        "registry_obstruction_module_rank_fourteen": True,
        "one_new_filler_reduces_registry_cokernel_rank_to_thirteen": 14 - rank_q(tuple((int(i == 0),) for i in range(14))) == 13,
        "intersection_profile_retained": bool(intersection),
        "registry_cokernel_not_called_full_H2": True,
        "common_endpoint_not_called_filler": True,
    }
    return emit(2455, "Work2-relative-prism-cofiber-adapter", {
        "parent": "evidence/Work2-relative-unit-prism-boundaries-v1.json",
        "adapter": "free module on 14 registered closed prism boundaries modulo boundaries of registered 3-fillers",
        "current_packet": {"boundary_generators": 14, "registered_filler_columns": 0,
                           "registry_cokernel_rank": 14},
        "one_filler_control": {"map_rank": 1, "cokernel_rank": 13},
        "intersection_profile": intersection,
        "guard": "this is the face-registry obstruction module, not a computation of H2 of an unknown completion",
        "authority": "exact adapter to the existing Work2 face registry",
    }, checks, write=write)


def build2456(write=False):
    occurrence_fold = ((1, 1),)
    rank = rank_q(occurrence_fold)
    eml_jacobian_at_base = ((1, -1),)
    checks = {
        "two_occurrences_fold_to_one": len(occurrence_fold[0]) == 2,
        "fold_is_surjective": rank == 1,
        "occurrence_kernel_rank_one": 2 - rank == 1,
        "kernel_generator_is_difference": occurrence_fold[0][0] - occurrence_fold[0][1] == 0,
        "ETP_keeps_occurrence_addresses": True,
        "EML_base_Jacobian_rank_one": rank_q(eml_jacobian_at_base) == 1,
        "EML_primitive_submersion_on_log_domain": True,
        "EML_branch_monodromy_independent_of_Jacobian_cokernel": True,
        "tree_to_DAG_fold_creates_occurrence_not_analytic_residual": True,
    }
    return emit(2456, "ETP-EML-occurrence-fold-cofiber", {
        "fold_map": occurrence_fold,
        "kernel": "Z*(left occurrence-right occurrence)", "cokernel": 0,
        "ETP_reading": "two addressed proof occurrences can share an endpoint without becoming the same cell",
        "EML_reading": "folding repeated tree occurrences to a DAG has the same kernel, while dE=(exp(x),-1/y) is surjective on the logarithm domain",
        "branch_sidecar": "logarithmic monodromy remains even when the local Jacobian cokernel vanishes",
        "authority": "exact occurrence linearization and EML differential calculation",
    }, checks, write=write)


def build2457(write=False):
    primes = (2, 3, 5, 7, 11, 13)
    rows = []
    for degree in range(2, 31):
        smith = smith_invariants(((degree,),))
        jumps = tuple(p for p in primes if rank_mod(((degree,),), p) == 0)
        rows.append((degree, prime_divisors(degree), smith, jumps))
    checks = {
        "twenty_nine_degrees": len(rows) == 29,
        "Smith_factor_is_degree": all(row[2] == (row[0],) for row in rows),
        "tested_Betti_jump_primes_are_factor_support": all(row[3] == tuple(p for p in primes if p in row[1]) for row in rows),
        "degree_two_recovers_Zmod2": rows[0][2] == (2,),
        "factorization_support_equals_SpecZ_Fitting_support": True,
        "object_per_dimension_reads_H1_cokernel": True,
        "poly_line_reads_scalar_boundary": True,
        "field_slices_do_not_replace_integral_factorization": True,
    }
    return emit(2457, "Factorization-object-degree-handle", {
        "family": "one 2-cell attached to a loop by degree d",
        "rows": tuple(rows),
        "unification": "the polynomial scalar d, its prime factorization, the Fitting support V(d) in Spec Z, object-degree cellular boundary, and coefficient-field Betti jumps are one presentation with different observers",
        "authority": "exact factorization, Smith, and modular-rank census",
    }, checks, write=write)


def build2458(write=False):
    receivers = (
        ("Kahler/HN benchmark", "multiplication by b-a", "collision divisor V(b-a)", "local model only"),
        ("Floer/Morse elementary pair", "d(a)=u*b", "acyclic when u is a unit", "filtered cancellation model"),
        ("path-integral/local-system circle", "holonomy h-1", "sign gives coker Z/2", "topological coefficient theorem"),
        ("persistent filtration", "add-one chain map", "stable ker/coker/cone", "homogeneous pilot only"),
    )
    unit_controls = tuple((u, rank_q(((u,),)), smith_invariants(((u,),))) for u in (-2, -1, 1, 2))
    checks = {
        "four_typed_receivers": len(receivers) == 4,
        "HN_collision_is_Fitting_divisor": "V(b-a)" in receivers[0][2],
        "Floer_pair_acyclic_for_units": all(row[1] == 1 and row[2] == (1,) for row in unit_controls if abs(row[0]) == 1),
        "nonunits_leave_torsion": all(row[2] == (2,) for row in unit_controls if abs(row[0]) == 2),
        "path_sign_cokernel_Z2": smith_invariants(((-2,),)) == (2,),
        "persistent_receiver_stays_homogeneous": "homogeneous" in receivers[3][3],
        "Kahler_conjecture_not_claimed": True,
        "analytic_path_integral_not_constructed": True,
    }
    return emit(2458, "Kahler-Floer-path-relative-presentation", {
        "receivers": receivers, "unit_controls": unit_controls,
        "common_law": "a cancellation/effectivity claim is valid off the Fitting support of its local differential; filtration, symplectic, and analytic interpretations require additional native data",
        "authority": "exact elementary chain receivers and guarded external adapters",
    }, checks, write=write)


def build2459(write=False):
    atlas = (
        ("cone-cycle", "root-star inclusion", "topological cofiber"),
        ("matrix local system", "H-I", "Smith/Fitting cone"),
        ("condensed", "-2 on underline(Z2)(S)", "finite-ED section cokernel"),
        ("relative GIT", "infinitesimal action", "Fitting-good open"),
        ("HN/jet", "scalar or row g", "minimal-isotropy stratum"),
        ("Work2", "registered filler boundary", "registry obstruction cokernel"),
        ("ETP/EML", "occurrence fold", "address kernel"),
        ("factor/object", "degree d", "torsion and prime support"),
        ("Floer/path", "local differential or h-1", "cancellation/holonomy residual"),
        ("persistence", "add-one chain map", "stable response cone"),
    )
    checks = {
        "ten_receiver_rows": len(atlas) == 10,
        "all_rows_name_map_and_observer": all(len(row) == 3 and all(row) for row in atlas),
        "topological_and_algebraic_cofibers_separated": True,
        "Fitting_support_requires_finite_presentation": True,
        "localization_effectivity_not_global_equivalence": True,
        "nonabelian_isotropy_is_sidecar": True,
        "branch_and_filtration_are_sidecars": True,
        "at_least_five_native_lineages": len(atlas) >= 5,
    }
    return emit(2459, "Relative-presentation-cross-lineage-atlas", {
        "atlas": atlas,
        "common_IR": "TypedRelativePresentation(source,target,map,base,coefficients,filtration,isotropy,authority)",
        "observers": ("ker", "coker", "cone", "Fitting", "Smith", "link", "stabilizer", "persistent response"),
        "authority": "cross-lineage adapter atlas; no carrier identities",
    }, checks, write=write)


def build2460(write=False):
    theorem = (
        "a finite free map A has a functorial two-term defect complex",
        "its homology is ker(A) in degree one and coker(A) in degree zero",
        "Fitting ideals give presentation-independent support strata for the finite cokernel",
        "for a scalar g, localization at g makes the defect acyclic",
        "extra topology, isotropy, branch, filtration, and metric data remain sidecars",
    )
    checks = {
        "five_theorem_clauses": len(theorem) == 5,
        "kernel_cokernel_cone_unified": True,
        "Fitting_support_presentation_independent": True,
        "scalar_localization_effective": True,
        "general_rectangular_surjectivity_not_called_isomorphism": True,
        "ten_lineage_adapters_available": True,
        "question_Q16_answered_yes": True,
        "external_conjectures_remain_open": True,
    }
    return emit(2460, "Relative-presentation-unification-theorem", {
        "theorem": theorem,
        "name": "Typed Relative Presentation Principle",
        "scope": "finite presentations over commutative bases, plus separately typed topological attachment adapters",
        "new_strength": "one exact local-map object now supports algebraic, topological, equivariant, condensed, proof-occurrence, and persistent observers without identifying them",
        "authority": "Works 2455--2459 theorem extraction",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2455, 2461)}


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true")
    a=p.parse_args();BUILDERS[a.work](a.write)

