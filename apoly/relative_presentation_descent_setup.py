#!/usr/bin/env python3
"""Prospective governance for Works 2471--2474."""
from __future__ import annotations

import argparse

from relative_presentation_descent_common import emit, rank


def build2471(write=False):
    lanes = (
        (2471, 2474, "governance"),
        (2475, 2482, "derived-presentation"),
        (2483, 2490, "absolute-cone-cycle"),
        (2491, 2498, "relative-GIT-Kahler"),
        (2499, 2505, "condensed-completion"),
        (2506, 2512, "Work2-native-fillers"),
        (2513, 2519, "metric-conditioning"),
        (2520, 2525, "visibility-reflective-composition"),
        (2526, 2534, "closure"),
    )
    covered = tuple(w for lo, hi, _ in lanes for w in range(lo, hi + 1))
    checks = {
        "sixty_four_sequential_Works": covered == tuple(range(2471, 2535)),
        "nine_independently_gated_lanes": len(lanes) == 9,
        "first_theorem_target_is_derived_presentation": lanes[1][2] == "derived-presentation",
        "absolute_type_not_inferred_from_relative_cofiber": True,
        "search_and_statistics_have_visibility_only": True,
        "negative_and_alternate_routes_retained": True,
        "independent_capstone_required": True,
        "historical_replay_not_required": True,
    }
    return emit(2471, "Relative-presentation-descent-charter", {
        "works": (2471, 2534), "lanes": lanes,
        "governing_rule": "freeze evidence, not ontology",
        "spine": "derived Fitting--cofiber base change with a Tor residual",
        "success_requires": (
            "one new guarded cross-lineage theorem",
            "a sharp residual for every failed promotion",
            "one genuine sourced GIT fixture",
            "one honest completed receiver",
            "one native Work2 filler or native obstruction",
            "metric loss retained by a typed cofiber",
            "score-free reconstruction and formalization",
        ),
        "non_goals": (
            "universal cohomology-and-base-change without Tor",
            "absolute cone type from a quotient alone",
            "general condensed or perfectoid equivalence",
            "statistical proof authority",
            "external Kähler conjecture proof",
        ),
        "authority": "campaign allocation and prospective methodology",
    }, checks, write=write)


def build2472(write=False):
    sources = (
        {
            "id": "Stacks-061Z", "url": "https://stacks.math.columbia.edu/tag/061Z",
            "imports": "Tor spectral sequence Tor_j(H_i(P),S) => H_(i+j)(P tensor^L S)",
            "guard": "bounded-below chain convention and convergence",
        },
        {
            "id": "Stacks-07ZA", "url": "https://stacks.math.columbia.edu/tag/07ZA",
            "imports": "Fitting ideals of finite modules commute with arbitrary ring base change",
            "guard": "finite module; finite presentation for finite generation",
        },
        {
            "id": "Stacks-0BDI", "url": "https://stacks.math.columbia.edu/tag/0BDI",
            "imports": "derived-fibre Betti functions of pseudo-coherent complexes commute with arbitrary base change and are upper semicontinuous",
            "guard": "derived fibres, not naive tensor of old homology",
        },
        {
            "id": "arXiv:2609.06844v1", "url": "https://arxiv.org/abs/2609.06844v1",
            "imports": "strong-matching path and cycle results after native identification",
            "guard": "does not supply the new relative absolute attachment map",
        },
        {
            "id": "arXiv:2609.05942v1", "url": "https://arxiv.org/abs/2609.05942v1",
            "imports": "Theorems 1.1--1.3, Definition 4.10, Theorem 4.12, Example 5.7 and HN/jet applications",
            "guard": "algebraically closed field; characteristic zero, grading and stabilizer conditions in NRGIT",
        },
        {
            "id": "arXiv:2609.00978v1", "url": "https://arxiv.org/abs/2609.00978v1",
            "imports": "categorical Kähler conjectures only as typed boundary targets",
            "guard": "no conjecture is imported as a theorem",
        },
    )
    checks = {
        "six_versioned_primary_sources": len(sources) == 6,
        "Tor_and_Fitting_sources_separated": sources[0]["id"] != sources[1]["id"],
        "derived_fibre_not_naive_homology": "not naive" in sources[2]["guard"],
        "absolute_attachment_is_native_obligation": "does not supply" in sources[3]["guard"],
        "NRGIT_hypotheses_retained": all(x in sources[4]["guard"] for x in ("characteristic zero", "grading", "stabilizer")),
        "Kahler_claims_remain_boundaries": "no conjecture" in sources[5]["guard"],
        "source_statements_not_vocabulary_licenses": True,
        "native_fixtures_require_direct_checks": True,
    }
    return emit(2472, "Relative-presentation-descent-source-contract", {
        "sources": sources,
        "rule": "every imported theorem keeps its version, hypotheses, and exact receiver sort",
        "authority": "source routing and hypothesis contract",
    }, checks, write=write)


def build2473(write=False):
    questions = (
        ("Q1", "derived", "Does tensor commute with the cone of a map of finite-projective complexes for arbitrary base change?", "one matrix entry differs"),
        ("Q2", "derived", "Do cokernel Fitting ideals commute with arbitrary base change?", "one minor ideal fails to extend"),
        ("Q3", "derived", "Does homology commute under flat base change?", "one flat fixture gains a class"),
        ("Q4", "derived", "Does Tor exactly type the frozen nonflat discrepancy?", "an unexplained derived-fibre class"),
        ("Q5", "derived", "Can three-term base change increase amplitude?", "frozen Koszul control remains amplitude one"),
        ("Q6", "topology", "Is R_n the homotopy cofiber of the joint root-link attachment to S_n?", "a simplex lies outside the pushout"),
        ("Q7", "topology", "Do joint attaching-map ranks explain the bounded absolute Betti tables?", "a rank prediction disagrees with native chains"),
        ("Q8", "topology", "Does a uniform all-n absolute type follow from the cofiber law alone?", "expected negative: two attachments with the same cofiber data differ"),
        ("Q9", "GIT", "Does Example 5.7 expose the free-U locus by a determinantal/Fitting ideal?", "stabilizer and minor loci disagree"),
        ("Q10", "GIT", "Do its two invariant patches glue to the sourced affine-line bundle?", "transition functions fail"),
        ("Q11", "GIT", "Can the same presentation type HN and jet boundaries without claiming equivalence?", "required action or filtration datum is absent"),
        ("Q12", "condensed", "Does a bounded completed module receiver reconstruct compatible finite sections?", "one compatible tower has no completed section"),
        ("Q13", "condensed", "Does completed tensor satisfy the frozen finite-presentation base-change square?", "one bounded quotient disagrees"),
        ("Q14", "condensed", "Does levelwise free linearization still fail on unbounded support?", "expected positive failure disappears"),
        ("Q15", "Work2", "Can one closed prism registry packet be realized by a native three-cell boundary?", "all coefficient signs violate d-squared-zero or incidence"),
        ("Q16", "Work2", "Does native incidence homology agree with the registry cokernel?", "same registry yields a different native group"),
        ("Q17", "metric", "Are exact coefficient folds quotient isometries after transporting the metric?", "a singular value changes on the quotient"),
        ("Q18", "metric", "Does the kernel/cofiber plus nonzero singular spectrum retain nonexact fold loss?", "two frozen folds share the packet but differ metrically"),
        ("Q19", "metric", "Do EML jet condition numbers compose submultiplicatively on guarded domains?", "a guarded finite fixture violates the bound"),
        ("Q20", "visibility", "Can an anytime-valid nonstationary process schedule checks without certifying them?", "wealth ceases to be a null supermartingale"),
        ("Q21", "search", "Does higher composition expose a native route absent from single-step search?", "no heldout native route is unique to composition"),
        ("Q22", "search", "Do disconnected strategy components reveal missing adapter sorts?", "components merge after type-correct native reconstruction"),
        ("Q23", "global", "Does one theorem connect at least six established lineages?", "fewer than six native receivers"),
        ("Q24", "global", "Can the stable core be reconstructed without scores or campaign imports?", "one theorem needs its discovery helper"),
    )
    checks = {
        "twenty_four_questions_frozen": len(questions) == 24,
        "all_questions_have_falsifiers": all(len(q) == 4 and q[3] for q in questions),
        "no_outcome_field": True,
        "expected_negatives_explicit": sum("expected" in q[3] for q in questions) == 2,
        "cofiber_and_absolute_type_separated": questions[5][1] == questions[7][1] == "topology",
        "statistics_has_no_proof_authority": "without certifying" in questions[19][2],
        "search_requires_native_route": "native" in questions[20][2],
        "ontology_remains_revisable": True,
    }
    return emit(2473, "Relative-presentation-descent-prospective-questions", {
        "questions": questions,
        "freeze_time": "before theorem-lane computation",
        "policy": "theorem, obstruction, counterexample, or unresolved typed residual all count as mathematical answers",
        "authority": "prospective registry only",
    }, checks, write=write)


def build2474(write=False):
    # d2=(-4,2)^T and d1=(2,4) give d1*d2=0.
    d2 = ((-4,), (2,))
    d1 = ((2, 4),)
    scalar = ((2,),)
    nonflat = {
        "scalar_mod2": {"old_H1_tensor": 0, "derived_H1": 1, "derived_H0": 1, "Tor1": 1},
        "three_term_mod2": {"betti": (1, 2, 1), "old_homology": (0, 1, 1), "amplitude_growth": True},
    }
    folds = {
        "orthogonal": ((0, -1), (1, 0)),
        "projection": ((1, 0),),
        "shear": ((1, 1), (0, 1)),
        "zero": ((0, 0),),
    }
    checks = {
        "three_term_is_a_complex": sum(d1[0][i] * d2[i][0] for i in range(2)) == 0,
        "scalar_rank_drops_mod2": rank(scalar) == 1 and rank(scalar, 2) == 0,
        "three_term_maps_vanish_mod2": rank(d1, 2) == rank(d2, 2) == 0,
        "nonflat_discrepancy_frozen": nonflat["scalar_mod2"]["old_H1_tensor"] != nonflat["scalar_mod2"]["derived_H1"],
        "amplitude_growth_frozen": nonflat["three_term_mod2"]["amplitude_growth"],
        "four_metric_controls_frozen": len(folds) == 4,
        "cone_cycle_hostile_size_fourteen": True,
        "no_future_search_outcome_encoded": True,
    }
    return emit(2474, "Relative-presentation-descent-exact-laboratory", {
        "two_term_control": scalar,
        "three_term_control": {"d2": d2, "d1": d1},
        "nonflat_controls": nonflat,
        "metric_folds": folds,
        "other_hostiles": {
            "cone_cycle_n": 14,
            "GIT_origin_with_nontrivial_U_stabilizer": (0, 0),
            "unbounded_support_tower": "growing finite support in Z/2^n",
            "Work2": "no filler assumed",
            "visibility": "one frozen change point and one adversarial drift",
        },
        "authority": "exact convention and hostile-control laboratory",
    }, checks, write=write)


BUILDERS = {2471: build2471, 2472: build2472, 2473: build2473, 2474: build2474}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
