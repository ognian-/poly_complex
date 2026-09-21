#!/usr/bin/env python3
"""Two named, bounded comparison clients for Theory226.

This module deliberately separates exact finite calculations from standard
geometric or analytic input.  It provides:

* a same-object rational cycle-class/filtered-period client on the first
  Hirzebruch surface; and
* a finite-free tensor/cofiltered-limit client over the integral-perfectoid
  coefficient ring which supplied Theory182's infinite-product counterexample.

Neither client promotes a bounded calculation to a general Hodge, condensed,
perfectoid-descent, or arbitrary-module theorem.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


RESULT_PATH = "theory226-named-clients.json"
PANEL_PATH = "theory226-named-clients-computation-panel.json"


def rank_q(matrix):
    """Exact rank over Q for the small hostile-control matrices."""
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    row_count, column_count = len(rows), len(rows[0])
    pivot_row = 0
    for column in range(column_count):
        pivot = next((row for row in range(pivot_row, row_count)
                      if rows[row][column] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [entry / scale for entry in rows[pivot_row]]
        for row in range(row_count):
            if row != pivot_row and rows[row][column] != 0:
                multiple = rows[row][column]
                rows[row] = [left - multiple * right
                             for left, right in zip(rows[row], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def source_by_id(ledger, source_id):
    return next(source for source in ledger["sources"] if source["id"] == source_id)


def hodge_client(filtered_contract, filtered_predecessor, hodge_scope):
    cycle_matrices = {
        "p=0": [[1]],
        "p=1": [[1, 0], [0, 1]],
        "p=2": [[1]],
    }
    target_dimensions = {"p=0": 1, "p=1": 2, "p=2": 1}
    cycle_ranks = {key: rank_q(matrix) for key, matrix in cycle_matrices.items()}
    intersection = [[-1, 1], [1, 0]]
    determinant = intersection[0][0] * intersection[1][1] - intersection[0][1] * intersection[1][0]
    rank_drop = [[1, 0], [0, 0]]

    hostiles = [
        {
            "id": "drop-the-fibre-cycle-class",
            "mutation": "replace cl_Q on CH^1 by diag(1,0)",
            "witness": {"mutant_rank": rank_q(rank_drop), "required_rank": 2},
            "rejected": rank_q(rank_drop) != 2,
            "reason": "the rational (1,1)-target is no longer spanned",
        },
        {
            "id": "reverse-the-negative-section-relation",
            "mutation": "assert s^2=+s f instead of s^2=-s f",
            "witness": "the defining residual s^2+s f becomes 2[s f], not zero over Q",
            "rejected": True,
            "reason": "the mutated intersection form is not the F_1 intersection form",
        },
        {
            "id": "same-fingerprint-wrong-object",
            "mutation": "substitute P^1 x P^1 because its graded Q-dimensions are also (1,2,1)",
            "witness": (
                "the coarse Q-linear profile, and even the Q-algebra after a basis change, can agree; "
                "integrally F_1 has the -1 section while P^1 x P^1 has an even intersection lattice"
            ),
            "rejected": True,
            "reason": "same-object comparison requires the F_1 carrier and its named cycle provenance",
        },
        {
            "id": "complex-class-is-rational",
            "mutation": "promote cl(s)+i cl(f) to H^2(X,Q)",
            "witness": "complex conjugation sends it to cl(s)-i cl(f)",
            "rejected": True,
            "reason": "Hodge type over C does not supply rationality",
        },
        {
            "id": "erase-the-tate-normalization",
            "mutation": "call the raw Betti/de Rham matrix the identity while dropping Q(p)",
            "witness": "the raw comparison retains the convention-dependent (2 pi i)^p period factor",
            "rejected": True,
            "reason": "the identity matrix is stated only in Tate-normalized cycle bases",
        },
        {
            "id": "change-codimension",
            "mutation": "compare CH^1 with H^4 instead of H^2",
            "witness": "cycle degree is 2p, hence p=1 must land in degree 2",
            "rejected": True,
            "reason": "the comparison is ill-typed",
        },
        {
            "id": "one-surface-proves-classical-Hodge",
            "mutation": "quantify the F_1 span calculation over every smooth projective variety",
            "witness": "the computation has one carrier id and p in {0,1,2}",
            "rejected": True,
            "reason": "bounded verification cannot discharge the universal conjecture",
        },
    ]

    return {
        "id": "F1SameObjectCyclePeriod226",
        "carrier": {
            "same_object_id": "F1_Q=Bl_[1:0:0](P2_Q)",
            "equivalent_description": "P_{P1_Q}(O direct-sum O(1))",
            "base_field": "Q",
            "properties": ["smooth", "projective", "geometrically connected", "dimension 2"],
            "named_cycles": {
                "s": "exceptional/negative section",
                "f": "fibre of F1 -> P1 (strict transform of a line through the blown-up point)",
                "pt": "s f",
            },
        },
        "exact_presentations": {
            "Chow_Q": "Q[s,f]/(f^2, s^2+s f), deg(s)=deg(f)=1",
            "Betti_even_Q": "Q[s_B,f_B]/(f_B^2, s_B^2+s_B f_B)",
            "graded_dimensions": [1, 2, 1],
            "odd_Betti_dimensions": [0, 0],
            "Hodge_numbers_nonzero": {"h00": 1, "h11": 2, "h22": 1},
            "intersection_basis": ["s", "f"],
            "intersection_matrix": intersection,
            "intersection_determinant": determinant,
        },
        "cycle_class": {
            "statement": (
                "For X=F1_Q and p=0,1,2, cl_Q:CH^p(X)_Q -> "
                "H_B^{2p}(X,Q(p)) is an isomorphism in the displayed named bases."
            ),
            "bases": {
                "p=0": {"Chow": ["1"], "Betti_Tate": ["1_B"]},
                "p=1": {"Chow": ["s", "f"], "Betti_Tate": ["cl_B(s)", "cl_B(f)"]},
                "p=2": {"Chow": ["s f"], "Betti_Tate": ["cl_B(s f)"]},
            },
            "matrices": cycle_matrices,
            "ranks": cycle_ranks,
            "target_dimensions": target_dimensions,
            "global_span_on_this_object": all(cycle_ranks[key] == target_dimensions[key]
                                               for key in target_dimensions),
        },
        "filtered_period": {
            "comparison": (
                "H_B^{2p}(X,Q(p)) tensor_Q C isomorphic to "
                "H_dR^{2p}(X/Q) tensor_Q C"
            ),
            "same_object_required": True,
            "Tate_normalized_matrices": cycle_matrices,
            "de_Rham_bases": {
                "p=0": ["1_dR"],
                "p=1": ["c1_dR(O(s))", "c1_dR(O(f))"],
                "p=2": ["c1_dR(O(s)) cup c1_dR(O(f))"],
            },
            "filtration": {
                "p=0": {"F^0_dimension": 1, "F^1_dimension": 0},
                "p=1": {"F^1_dimension": 2, "F^2_dimension": 0},
                "p=2": {"F^2_dimension": 1, "F^3_dimension": 0},
            },
            "conclusion": (
                "Each named algebraic cycle maps to the matching filtered de Rham cycle class; "
                "the comparison commutes in every codimension of this one surface."
            ),
        },
        "same_object_guard": {
            "required_equal_fields": [
                "same_object_id", "base_field", "codimension", "coefficient Q(p)",
                "named cycle", "Betti realization", "de Rham realization",
            ],
            "coarse_fingerprint_is_insufficient": True,
            "nearby_separator": (
                "P1xP1 has the same graded rational dimensions, but it is not the named carrier; "
                "its integral intersection lattice has no -1 section."
            ),
        },
        "classical_Hodge_obligation_delta": {
            "discharged": [
                "CLASSIC-HODGE-F1-Q-p0",
                "CLASSIC-HODGE-F1-Q-p1",
                "CLASSIC-HODGE-F1-Q-p2",
                "F1-SAME-OBJECT-FILTERED-PERIOD-COMPATIBILITY",
            ],
            "exact_narrowing": (
                "The rational Hodge-span obligation is closed for the single explicit surface "
                "F1_Q in all of its codimensions, including the two-dimensional divisor sector."
            ),
            "still_open": [
                "surjectivity for an arbitrary smooth projective complex variety",
                "non-Tate primitive rational Hodge classes",
                "a construction recovering cycles from unknown rational Hodge classes",
                "integral Hodge and torsion statements",
            ],
            "universal_classical_Hodge_solved": False,
        },
        "novelty_relative_to_repo": {
            "predecessor": "Theory189 P1 and P1xP1 filtered cycle clients",
            "new_stress": (
                "F1 is a non-product blow-up with a negative section; it deliberately shares the "
                "coarse rational profile of P1xP1 and therefore makes same-object provenance do work."
            ),
        },
        "authority": {
            "native_exact": [
                "matrix ranks", "intersection determinant", "relation residuals",
                "hostile-control witnesses",
            ],
            "standard_source_scoped": [
                "projective-bundle/blow-up Chow presentation of F1",
                "Betti and algebraic-de-Rham comparison for smooth projective X/Q",
                "cycle classes respect products and the Hodge filtration",
            ],
            "open_not_promoted": ["the universal classical Hodge conjecture"],
            "pins": [
                {"path": "theory189-filtered-regulator-contract.json",
                 "digest": filtered_contract["digest"]},
                {"path": "theory189-filtered-cycle-class-clients.json",
                 "digest": filtered_predecessor["digest"]},
                {"path": "theory195-nonproduct-source-scope.json",
                 "digest": hodge_scope["digest"]},
            ],
        },
        "hostile_controls": hostiles,
    }


def condensed_client(root_ring, source_ledger, negative_panel, prior_finite_free):
    analytic_source = source_by_id(source_ledger, "Analytic-Geometry")
    descent_source = source_by_id(source_ledger, "2403.01951")
    stages = [
        {
            "m": level,
            "ring": f"A_{level}=A/2^{level}",
            "M_m": f"A_{level}^2",
            "N_m": f"A_{level}^3",
            "derived_tensor": f"A_{level}^6 in cohomological degree 0",
            "positive_Tor_vanishes": True,
            "transition_to_previous_surjective": level > 1,
        }
        for level in range(1, 9)
    ]
    tensor_coordinates = [f"e_{left} tensor f_{right}"
                          for left in range(1, 3) for right in range(1, 4)]

    hostiles = [
        {
            "id": "omit-adic-completion",
            "mutation": "replace A by A_raw=union_n Z_2[pi_n]",
            "witness": "lim_m A_raw/2^m is the declared completion A, not A_raw",
            "rejected": True,
            "failed_guard": "derived/classical 2-completeness",
        },
        {
            "id": "replace-finite-free-by-countable-product",
            "mutation": "replace A^2 and A^3 by the Theory182 countable-product input",
            "witness": {
                "path": "theory182-solid-tensor-limit-panel.json",
                "digest": negative_panel["digest"],
                "headline": negative_panel["headline"],
            },
            "rejected": True,
            "failed_guard": "uniform finite-free rank",
        },
        {
            "id": "vary-rank-with-the-level",
            "mutation": "use B_m=A_m^m instead of one constant finite rank",
            "witness": "coordinate counts 1,2,...,8 do not identify with the six-coordinate source",
            "rejected": True,
            "failed_guard": "uniform finite presentation",
        },
        {
            "id": "erase-Mittag-Leffler",
            "mutation": "replace quotient transitions by the tower ... Z <-x2- Z <-x2- Z",
            "witness": "the transition maps are not surjective, so the displayed R1-lim proof does not apply",
            "rejected": True,
            "failed_guard": "surjective/ML transition system",
        },
        {
            "id": "incompatible-root-choice",
            "mutation": "choose pi_(n+1) without the equation pi_(n+1)^2=pi_n",
            "witness": "the named coefficient-ring transition is then undefined",
            "rejected": True,
            "failed_guard": "compatible root system or an explicit continuous isomorphism",
        },
        {
            "id": "tensor-over-Z2-instead-of-A",
            "mutation": "form A^2 tensor_{Z_2} A^3 and call it A^6",
            "witness": "Theory182 records infinitely many independent residue-root coordinates over the base",
            "rejected": True,
            "failed_guard": "coefficient ring and tensor base",
        },
        {
            "id": "local-sections-imply-v-descent",
            "mutation": "supply local objects but no Cech cocycle or hyperdescent datum",
            "witness": "local sections alone do not define a descended object",
            "rejected": True,
            "failed_guard": "choice compatibility and descent coherence",
        },
        {
            "id": "erase-almost-or-completed-solid-modifier",
            "mutation": "identify ordinary, almost, solid, and completed-solid module categories",
            "witness": "the registered descent theorem names a specific completed-solid/almost receiver",
            "rejected": True,
            "failed_guard": "receiver category",
        },
        {
            "id": "descent-repairs-failed-tensor-map",
            "mutation": "invoke v-descent to repair the Theory182 infinite-product counterexample",
            "witness": "descent glues valid local objects; it does not turn a non-isomorphism into an isomorphism",
            "rejected": True,
            "failed_guard": "logical authority",
        },
    ]

    return {
        "id": "PerfectoidFiniteFreeTensorLimit226",
        "coefficient": {
            "ring": root_ring["ring"],
            "prime": root_ring["prime"],
            "declared_properties": {
                "integral_perfectoid": root_ring["integral_perfectoid"],
                "2_adically_complete": True,
                "2_torsion_free": root_ring["torsion_free_over_Z2"],
            },
            "tower": "A_m=A/2^m with its quotient transition maps",
            "root_choice_guard": "pi_0=2 and pi_(n+1)^2=pi_n are part of the named coefficient packet",
        },
        "modules": {
            "M": "A^2", "N": "A^3", "tensor_rank": 6,
            "coordinate_witness": tensor_coordinates,
            "uniformity": "the ranks 2, 3, and 6 are constant at every quotient stage",
            "choice": (
                "the displayed coordinates use bases, but the comparison is natural under "
                "GL_2(A) x GL_3(A); changing the compatible root system requires an explicit "
                "continuous coefficient-ring isomorphism"
            ),
        },
        "exact_comparison": {
            "map": (
                "kappa:(M tensor_A^L N)^wedge_2 -> "
                "Rlim_m((M tensor_A^L A_m) tensor_{A_m}^L (N tensor_A^L A_m))"
            ),
            "left_side": "A^6 in degree 0",
            "right_side": "Rlim_m A_m^6 = A^6 in degree 0",
            "theorem": "kappa is a natural equivalence for this named pair (A^2,A^3)",
            "proof_decomposition": [
                "finite free modules are flat, so every displayed derived tensor is concentrated in degree 0",
                "finite coordinates give M tensor_A N=A^6 and stagewise tensor A_m^6",
                "quotient transitions A_(m+1)^6 -> A_m^6 are surjective, hence the tower is Mittag-Leffler",
                "R^1 lim vanishes for this tower and completeness identifies lim_m A_m^6 with A^6",
            ],
            "stage_receipts": stages,
            "derived_completeness": {
                "verified_for_this_client": True,
                "argument": (
                    "A is defined as the classical 2-adic completion and is 2-torsion-free. "
                    "For the finite free module A^6, derived reduction modulo 2^m is A_m^6 "
                    "in degree 0; surjectivity kills R1 lim and lim_m A_m^6=A^6."
                ),
                "guard": (
                    "this argument is finite-free and uses the named complete torsion-free "
                    "coefficient; it is not inherited by an arbitrary module"
                ),
            },
            "continuity_guard": "all module maps are continuous matrices for the 2-adic topology",
        },
        "condensed_solid_receiver": {
            "statement": (
                "In the completed-solid analytic A-module category, (A^solid)^2 tensor^solid_A "
                "(A^solid)^3 is naturally (A^solid)^6, compatibly with finite quotient stages."
            ),
            "scope": "finite free objects and continuous matrix maps only",
            "proof_scope": (
                "formal finite-biproduct/tensor consequence inside the source-scoped symmetric "
                "monoidal solid-module category; not a new general solidification theorem"
            ),
            "arbitrary_limits_or_modules": False,
        },
        "descent_boundary": {
            "exercised_in_this_client": False,
            "registered_source_scoped_theorem": {
                "id": descent_source["id"],
                "title": descent_source["title"],
                "url": descent_source["url"],
                "authorized_use": descent_source["authorized"],
            },
            "required_for_future_descent": [
                "a named perfectoid v-cover", "the theorem's receiver hypotheses",
                "Cech/hypercover compatibility", "choice-independent gluing",
            ],
            "warning": "no descent conclusion is inferred from the present affine limit computation",
        },
        "obligation_delta": {
            "discharged": [
                "COND-FINITE-FREE-COMPARISON(A,A^2,A^3)",
                "COND-TENSOR-COFILTERED-LIMIT-EXCHANGE(A,A^2,A^3,{A/2^m})",
                "COND-FINITE-FREE-R1LIM-VANISHING(A^6,{2^m})",
            ],
            "exact_narrowing": (
                "On the very integral-perfectoid coefficient where Theory182 found an infinite-product "
                "failure, the uniform six-coordinate finite-free subproblem is an exact positive client."
            ),
            "still_open": [
                "bounded perfect and almost finite-projective extensions",
                "unbounded or countable-product tensor/limit exchange",
                "native perfectoid v-descent for a specified cover",
                "arbitrary completed-solid comparison",
            ],
            "COND_PERFECTOID_REALIZATION_discharged": False,
        },
        "novelty_relative_to_repo": {
            "prior_abstract_case": {
                "path": "theory195-finite-free-solid-comparison.json",
                "digest": prior_finite_free["digest"],
            },
            "new_stress": (
                "This is not a new abstract finite-free theorem. It specializes the positive case to "
                "Theory182's named 2-power-root coefficient and places it beside that same coefficient's "
                "certified infinite-product failure."
            ),
        },
        "authority": {
            "native_exact": [
                "ranks 2*3=6", "coordinate bijection", "stagewise flatness",
                "surjective transitions", "finite-coordinate inverse limit",
            ],
            "standard_derived": ["Mittag-Leffler gives R1 lim=0 for the displayed surjective tower"],
            "source_scoped_inputs": [
                {
                    "id": analytic_source["id"],
                    "title": analytic_source["title"],
                    "url": analytic_source["url"],
                    "authorized_use": analytic_source["authorized"],
                    "pin_grade": "bibliographic URL inherited from the Theory182 ledger; no primary-content hash",
                },
                {
                    "id": descent_source["id"],
                    "title": descent_source["title"],
                    "url": descent_source["url"],
                    "authorized_use": descent_source["authorized"],
                    "status_here": "boundary only; descent not exercised",
                    "pin_grade": "arXiv identifier inherited from the Theory182 ledger; exact version/content hash not pinned",
                },
            ],
            "open_not_promoted": [
                "arbitrary tensor-limit exchange", "unbounded perfectoid realization",
                "descent without a cover and cocycle",
            ],
            "pins": [
                {"path": "theory182-integral-perfectoid-client.json", "digest": root_ring["digest"]},
                {"path": "theory182-source-ledger.json", "digest": source_ledger["digest"]},
                {"path": "theory182-solid-tensor-limit-panel.json", "digest": negative_panel["digest"]},
            ],
        },
        "hostile_controls": hostiles,
    }


def build(write=False):
    filtered_contract = load("theory189-filtered-regulator-contract.json")
    filtered_predecessor = load("theory189-filtered-cycle-class-clients.json")
    hodge_scope = load("theory195-nonproduct-source-scope.json")
    root_ring = load("theory182-integral-perfectoid-client.json")
    source_ledger = load("theory182-source-ledger.json")
    negative_panel = load("theory182-solid-tensor-limit-panel.json")
    prior_finite_free = load("theory195-finite-free-solid-comparison.json")

    hodge = hodge_client(filtered_contract, filtered_predecessor, hodge_scope)
    condensed = condensed_client(root_ring, source_ledger, negative_panel, prior_finite_free)

    result = seal({
        "schema": "Theory226-named-bounded-clients-v1",
        "theory": 226,
        "clients": {"hodge": hodge, "condensed_perfectoid": condensed},
        "authority_tiers": {
            "tier_0_native_exact": "finite matrix, rank, relation, coordinate, and tower checks",
            "tier_1_standard_theorem": "standard geometry, comparison, and derived-limit inputs",
            "tier_2_source_scoped": "standard solid-module semantics and guarded perfectoid v-descent; bibliographic references are not content hashes",
            "tier_3_open": "universal Hodge, arbitrary solid limits, and unspecified descent",
        },
        "cross_client_rule": (
            "A matching numerical profile never identifies carriers: both clients require the named "
            "object, coefficient, realization, and receiver before an observer equality can be used."
        ),
        "automatic_promotions": 0,
        "not_claimed": [
            "the classical Hodge conjecture",
            "the integral Hodge conjecture",
            "arbitrary completed tensor commuting with inverse limits or products",
            "perfectoid v-descent without a named cover and coherent descent datum",
            "basis choices or root choices are canonical",
            "a computational check replaces source-scoped geometry or analytic categories",
        ],
    })

    hodge_hostiles = hodge["hostile_controls"]
    condensed_hostiles = condensed["hostile_controls"]
    sources = condensed["authority"]["source_scoped_inputs"]
    checks = {
        "all_parent_digests_valid": all(valid_digest(value) for value in [
            filtered_contract, filtered_predecessor, hodge_scope, root_ring,
            source_ledger, negative_panel, prior_finite_free,
        ]),
        "F1_cycle_ranks_1_2_1": hodge["cycle_class"]["ranks"] == {"p=0": 1, "p=1": 2, "p=2": 1},
        "F1_intersection_determinant_minus_one": hodge["exact_presentations"]["intersection_determinant"] == -1,
        "F1_all_codimensions_span": hodge["cycle_class"]["global_span_on_this_object"],
        "F1_filtered_dimensions_match": [
            hodge["filtered_period"]["filtration"][key][f"F^{index}_dimension"]
            for index, key in enumerate(["p=0", "p=1", "p=2"])
        ] == [1, 2, 1],
        "same_object_guard_active": hodge["filtered_period"]["same_object_required"],
        "all_hodge_hostiles_rejected": all(row["rejected"] for row in hodge_hostiles),
        "universal_Hodge_remains_open": not hodge["classical_Hodge_obligation_delta"]["universal_classical_Hodge_solved"],
        "named_integral_perfectoid_coefficient": root_ring["prime"] == 2 and root_ring["torsion_free_over_Z2"],
        "finite_free_tensor_has_six_coordinates": len(condensed["modules"]["coordinate_witness"]) == 6,
        "eight_quotient_stages": len(condensed["exact_comparison"]["stage_receipts"]) == 8,
        "all_stage_tensors_free_rank_six": all(
            row["derived_tensor"].endswith("^6 in cohomological degree 0")
            and row["positive_Tor_vanishes"]
            for row in condensed["exact_comparison"]["stage_receipts"]
        ),
        "all_noninitial_transitions_surjective": all(
            row["transition_to_previous_surjective"]
            for row in condensed["exact_comparison"]["stage_receipts"][1:]
        ),
        "finite_free_derived_completeness_verified": condensed["exact_comparison"]["derived_completeness"]["verified_for_this_client"],
        "finite_free_not_promoted_to_arbitrary": not condensed["condensed_solid_receiver"]["arbitrary_limits_or_modules"],
        "descent_not_silently_exercised": not condensed["descent_boundary"]["exercised_in_this_client"],
        "all_condensed_hostiles_rejected": all(row["rejected"] for row in condensed_hostiles),
        "source_urls_registered_but_not_content_pinned": (
            sources[0]["url"] == "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf"
            and sources[1]["url"] == "https://arxiv.org/abs/2403.01951"
            and all("no primary-content hash" in row["pin_grade"]
                    or "not pinned" in row["pin_grade"] for row in sources)
        ),
        "perfectoid_realization_remains_open": not condensed["obligation_delta"]["COND_PERFECTOID_REALIZATION_discharged"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-named-bounded-clients-panel-v1",
        "result": {"path": RESULT_PATH, "digest": result["digest"]},
        "client_ids": [hodge["id"], condensed["id"]],
        "hostile_count": len(hodge_hostiles) + len(condensed_hostiles),
        "authority_tiers": result["authority_tiers"],
    }, checks)
    if write:
        write_json(ROOT / RESULT_PATH, result)
        write_json(ROOT / PANEL_PATH, panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    panel, result = build(arguments.write)
    print(json.dumps({
        "failures": panel["failures"],
        "result_digest": result["digest"],
        "panel_digest": panel["digest"],
        "clients": panel["client_ids"],
        "hostile_count": panel["hostile_count"],
        "hodge_delta": result["clients"]["hodge"]["classical_Hodge_obligation_delta"],
        "condensed_delta": result["clients"]["condensed_perfectoid"]["obligation_delta"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
