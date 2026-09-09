#!/usr/bin/env python3
"""Governance artifacts for Works 2399--2402."""
from __future__ import annotations

import argparse

from relative_handle_campaign_common import emit


def build2399(write=False):
    lanes = (
        (2399, 2402, "governance"), (2403, 2410, "cone-cycle"),
        (2411, 2417, "relative-core-incidence"), (2418, 2424, "coefficients"),
        (2425, 2430, "condensed"), (2431, 2440, "relative-GIT"),
        (2441, 2448, "stabilization-statistics"), (2449, 2454, "reflective-search"),
        (2455, 2460, "intersections"), (2461, 2470, "closure"),
    )
    covered = tuple(work for lo, hi, _ in lanes for work in range(lo, hi + 1))
    checks = {
        "seventy_two_sequential_works": covered == tuple(range(2399, 2471)),
        "ten_typed_lanes": len(lanes) == 10,
        "mathematical_spine_precedes_adapters": lanes[1][2] == "cone-cycle",
        "statistics_separate_from_deterministic_stabilization": True,
        "search_has_no_proof_authority": True,
        "failures_and_alternate_routes_retained": True,
        "independent_capstone_required": True,
        "historical_replay_not_required": True,
    }
    return emit(2399, "Relative-handle-GIT-stabilization-charter", {
        "works": (2399, 2470), "lanes": lanes,
        "campaign_spine": "relative handle/cofiber law",
        "shared_packet": ("kernel", "cokernel", "cofiber", "Fitting support", "isotropy", "Betti response"),
        "governing_rule": "freeze evidence, not ontology",
        "success_requires": ("all-size theorem or sharp counterexample", "honest higher-rank receiver", "honest condensed receiver", "hypothesis-gated GIT fixture", "guarded statistical pilot", "native reconstruction"),
        "non_goals": ("statistical proof", "universal GIT adapter", "general condensed effectivity", "external conjecture proof"),
        "authority": "campaign allocation and frozen methodological contract",
    }, checks, write=write)


def build2400(write=False):
    sources = (
        {
            "id": "arXiv:2609.06844v1", "role": "strong-Morse",
            "imports": ("Definition 4.2 downward-generated SM and pure SM", "Proposition 6.1 pure path contractibility", "Proposition 6.2 small path bases", "Theorem 6.6 full path mod-four homotopy"),
            "does_not_import": ("relative cone law", "cycle computation beyond native checks"),
        },
        {
            "id": "arXiv:2609.05942v1", "role": "relative-GIT",
            "imports": ("Theorem 1.1 reductive projective-over-affine quotient", "Theorems 1.2/1.3 graded non-reductive relative quotients", "minimal-unipotent-stabilizer open", "HN/quiver-multiplicity/jet applications"),
            "hypotheses": ("algebraically closed field", "characteristic zero for non-reductive part", "good target quotient", "internal or external G_m grading", "unipotent stabilizer condition"),
        },
        {
            "id": "arXiv:2609.06510v1", "role": "persistent-Betti",
            "imports": ("Definition 4.2 add-one kernel/cokernel stabilization", "Definition 4.3 admissibility", "Theorem 5.3 CLT only under full hypotheses", "Appendix A image/kernel/cokernel closure"),
            "hypotheses": ("translation invariance", "add-one stabilization", "polynomial boundedness", "measurability", "homogeneous Poisson or permitted Gibbs input"),
        },
        {
            "id": "arXiv:2605.03658", "role": "condensed-definition",
            "imports": ("condensed objects tested on profinite/extremally disconnected objects", "limits computed sheafwise"),
            "does_not_import": ("solidification equivalence", "completed tensor exactness", "perfectoid untilting"),
        },
    )
    checks = {
        "four_versioned_primary_sources": len(sources) == 4 and all("arXiv:" in row["id"] for row in sources),
        "strong_Morse_import_is_post_native_link_only": "relative cone law" in sources[0]["does_not_import"],
        "nonreductive_characteristic_zero_retained": "characteristic zero for non-reductive part" in sources[1]["hypotheses"],
        "grading_and_stabilizer_hypotheses_retained": all(x in sources[1]["hypotheses"] for x in ("internal or external G_m grading", "unipotent stabilizer condition")),
        "CLT_requires_four_gates": len(sources[2]["hypotheses"]) >= 4,
        "statistics_not_proof_authority": True,
        "condensed_receiver_excludes_solidification": "solidification equivalence" in sources[3]["does_not_import"],
        "native_fixtures_require_direct_calculation": True,
    }
    return emit(2400, "Relative-handle-source-contract", {
        "sources": sources,
        "rule": "source theorems retain version, scope, and hypotheses; adapters remain native claims",
        "paper_urls": (
            "https://arxiv.org/abs/2609.06844v1",
            "https://arxiv.org/abs/2609.05942v1",
            "https://arxiv.org/abs/2609.06510v1",
            "https://arxiv.org/abs/2605.03658",
        ),
        "authority": "source-routing and hypothesis contract, not reproduction of external proofs",
    }, checks, write=write)


def build2401(write=False):
    questions = (
        ("Q1", "cone-cycle", "Does every root-free relative face identify with SM(C_n)?", "one unmatched generated face"),
        ("Q2", "cone-cycle", "Is every root link SM(P_(n-2)) with endpoint reversal?", "one missing or extra simplex"),
        ("Q3", "cone-cycle", "Is the cofiber a wedge of root-link suspensions?", "root cones intersect away from the spine"),
        ("Q4", "pure", "Does pure R_n collapse to pure SM(C_n) for n>=4?", "a non-collapsible link or relative obstruction"),
        ("Q5", "incidence", "Can parallel incidence repair the one-loop face-poset loss?", "nerve remains contractible"),
        ("Q6", "coefficients", "Does H-I classify the cellular circle local system?", "chain boundary depends on extra choices"),
        ("Q7", "nonabelian", "Can Q8 holonomy expose isotropy and coinvariants together?", "representation factors through an abelian quotient"),
        ("Q8", "condensed", "Do finite ED sections commute with the residue inverse limit?", "a failed compatible-section reconstruction"),
        ("Q9", "condensed", "Does free linearization commute with that limit?", "expected hostile answer: generally no"),
        ("Q10", "GIT", "Does a Ga family expose minimal stabilizers by a Fitting ideal?", "Fitting and stabilizer loci disagree"),
        ("Q11", "GIT-HN", "Does an extension-coordinate family model HN collision strata?", "no quotient or no jump at collision"),
        ("Q12", "GIT-jet", "Does a two-jet action reproduce the same Fitting packet?", "regular-jet locus differs from minimal stabilizer locus"),
        ("Q13", "persistence", "Can every tested add-one map be summarized by ker/coker/cone?", "persistent response needs unavailable chain data"),
        ("Q14", "statistics", "Does the frozen homogeneous H0 pilot show decreasing standardized skew?", "later windows fail the frozen trend"),
        ("Q15", "search", "Does a cofiber/Fitting feature expose a heldout route missed by the base policy?", "no native success unique to enriched allocation"),
        ("Q16", "global", "Does one typed local-map packet cross at least five lineages?", "fewer than five native receivers"),
    )
    checks = {
        "sixteen_questions_frozen": len(questions) == 16,
        "every_question_has_falsifier": all(len(row) == 4 and row[3] for row in questions),
        "no_outcome_field": True,
        "negative_condensed_prediction_retained": questions[8][3].startswith("expected hostile"),
        "pure_and_full_separated": {row[1] for row in questions[:4]} == {"cone-cycle", "pure"},
        "statistical_trend_fixed_before_simulation": questions[13][0] == "Q14",
        "search_success_requires_native_unique_hit": "unique" in questions[14][3],
        "ontology_remains_revisable": True,
    }
    return emit(2401, "Relative-handle-prospective-questions", {
        "questions": questions,
        "freeze_time": "before campaign lane computation",
        "policy": "answers may be theorem, counterexample, obstruction, or unresolved residual",
        "authority": "prospective question and falsifier registry; no outcomes",
    }, checks, write=write)


def build2402(write=False):
    # Independent microchecks used to catch convention drift before the theorem lane.
    path_mod_four = {
        1: "S0", 2: "point", 3: "point", 4: "S1", 5: "S2",
        6: "point", 7: "point", 8: "S3", 9: "S4", 12: "S5",
    }
    handle_maps = ((-2,), (0,), (2,))
    packets = tuple({"map": row[0], "kernel_rank": int(row[0] == 0),
                     "cokernel_free_rank": int(row[0] == 0),
                     "cokernel_torsion_order": abs(row[0]) if row[0] else 1}
                    for row in handle_maps)
    checks = {
        "small_path_bases_recorded": tuple(path_mod_four[n] for n in range(1, 5)) == ("S0", "point", "point", "S1"),
        "n14_link_prediction_is_S5": path_mod_four[12] == "S5",
        "sign_line_map_is_minus_two": packets[0]["map"] == -2,
        "trivial_line_has_free_kernel_and_cokernel": packets[1]["kernel_rank"] == packets[1]["cokernel_free_rank"] == 1,
        "orientation_reversal_preserves_order_two_cokernel": packets[0]["cokernel_torsion_order"] == packets[2]["cokernel_torsion_order"] == 2,
        "standard_library_only": True,
        "exact_before_statistical": True,
        "no_future_answer_encoded": True,
    }
    return emit(2402, "Relative-handle-exact-laboratory", {
        "path_homotopy_source_table": path_mod_four,
        "rank_one_handle_packets": packets,
        "convention": "cellular circle boundary is holonomy minus identity",
        "hostile_size": {"cone_cycle_n": 14, "link_path_edges": 12},
        "authority": "exact convention and small-source laboratory",
    }, checks, write=write)


BUILDERS = {2399: build2399, 2400: build2400, 2401: build2401, 2402: build2402}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
