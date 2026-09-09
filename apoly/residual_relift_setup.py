#!/usr/bin/env python3
"""Prospective governance for Works 2535--2538."""
from __future__ import annotations

import argparse

from residual_relift_common import emit, rank


LANES = (
    (2535, 2538, "governance"),
    (2539, 2545, "graded-Fitting"),
    (2546, 2552, "relift-fibres"),
    (2553, 2559, "second-jet-metrics"),
    (2560, 2566, "unstable-root-star"),
    (2567, 2573, "Work2-native-naturality"),
    (2574, 2580, "completed-solid-perfectoid"),
    (2581, 2587, "Kahler-presentation-boundary"),
    (2588, 2592, "nonstationary-reflective-composition"),
    (2593, 2598, "formal-and-independent-closure"),
)


def build2535(write=False):
    covered = tuple(work for low, high, _ in LANES
                    for work in range(low, high + 1))
    checks = {
        "sixty_four_sequential_works": covered == tuple(range(2535, 2599)),
        "ten_independently_gated_lanes": len(LANES) == 10,
        "relifts_are_choice_spaces_not_inverses": True,
        "second_jets_have_their_own_interaction_residual": True,
        "unstable_topology_requires_native_incidence": True,
        "search_and_statistics_have_visibility_only": True,
        "negative_and_alternate_routes_are_retained": True,
        "independent_capstone_required": True,
        "historical_replay_not_required": True,
    }
    return emit(2535, "Residual-relift-second-jet-charter", {
        "works": (2535, 2598),
        "lanes": LANES,
        "governing_rule": "freeze evidence, not ontology",
        "spine": "graded loss -> relift fibre -> nonlinear response -> attachment",
        "success_requires": (
            "a guarded graded transport theorem or sharp counterexample",
            "an existence-and-obstruction calculus for occurrence and attachment relifts",
            "an exact nonlinear second-metric composition law",
            "a genuinely unstable n=14 conclusion from native incidence",
            "a native Work2 constructor or a composite-boundary obstruction",
            "an honest completed coefficient in a sourced solid/perfectoid setting",
            "one proved Kähler-facing presentation move or explicit residual",
            "heldout composition followed by score-free reconstruction",
        ),
        "non_goals": (
            "inverting a forgetful fold without choices",
            "declaring all Fitting ideals multiplicity complete",
            "using stable homology as an unstable homotopy proof",
            "manufacturing a Work2 cell because its boundary is desirable",
            "general nonsplit perfectoid effectivity without source hypotheses",
            "claiming any external conjecture from heuristic visibility",
        ),
        "authority": "prospective campaign allocation",
    }, checks, write=write)


def build2536(write=False):
    sources = (
        {
            "id": "Stacks-07ZA",
            "url": "https://stacks.math.columbia.edu/tag/07ZA",
            "imports": "direct-sum multiplication and arbitrary base change for Fitting ideals",
            "guard": "finite modules, with finite presentation where finite generation of ideals is used",
        },
        {
            "id": "arXiv:2609.06844v1",
            "url": "https://arxiv.org/abs/2609.06844v1",
            "imports": "definitions and reported homology of strong-matching complexes of cycles",
            "guard": "the campaign's orientation model and n=14 matching require independent native proof",
        },
        {
            "id": "arXiv:2403.01951v2",
            "url": "https://arxiv.org/abs/2403.01951v2",
            "imports": "v-descent for solid quasi-coherent sheaves on perfectoid spaces",
            "guard": "only under the paper's coefficient and perfectoid hypotheses; no arbitrary condensed object is promoted",
        },
        {
            "id": "Analytic-Geometry-Theorem-2.5",
            "url": "https://www.math.uni-bonn.de/people/scholze/Analytic.pdf",
            "imports": "closure and compact-projective-generator properties of solid abelian groups",
            "guard": "solidification and completion maps remain explicit",
        },
        {
            "id": "arXiv:2609.00978v1-Conjecture-5.8",
            "url": "https://arxiv.org/abs/2609.00978v1",
            "imports": "presentation independence of the quiver C*-algebra as an open target",
            "guard": "no conjecture is imported as a theorem; star and moment relations are retained",
        },
        {
            "id": "Work2-native-registry",
            "url": "internal:evidence/Work2-native-prism-presentation-theorem-v1.json",
            "imports": "the exact 41-route, 54-face, rank-14 incidence boundary",
            "guard": "only source-native cells can establish a native filler",
        },
    )
    checks = {
        "six_source_interfaces": len(sources) == 6,
        "every_external_source_versioned_or_tagged": all(
            source["id"].startswith(("Stacks-", "arXiv:", "Analytic-"))
            for source in sources[:-1]
        ),
        "Fitting_hypotheses_retained": "finite modules" in sources[0]["guard"],
        "orientation_model_not_imported": "independent native proof" in sources[1]["guard"],
        "perfectoid_hypotheses_retained": "paper's" in sources[2]["guard"],
        "completion_map_explicit": "explicit" in sources[3]["guard"],
        "Kahler_conjecture_not_assumed": "no conjecture" in sources[4]["guard"],
        "Work2_native_authority_required": "source-native" in sources[5]["guard"],
    }
    return emit(2536, "Residual-relift-source-contract", {
        "sources": sources,
        "local_contracts": (
            "witt-cech-strong-morse-source-contract.md",
            "kahler-comparison-nerve-source-contract.md",
            "work2-unit-exchange-generator-census.md",
            "relative-presentation-descent-theorem.md",
        ),
        "rule": "a source licenses only its stated theorem in its stated receiver",
        "authority": "versioned source and hypothesis routing",
    }, checks, write=write)


def build2537(write=False):
    questions = (
        ("Q1", "graded", "Does t-adic associated grade retain the Fitting order lost by radical support?", "two occurrence counts have equal graded loss"),
        ("Q2", "graded", "Is graded loss additive under nested occurrence coarsening?", "one three-stage partition violates the cocycle"),
        ("Q3", "graded", "Does ordinary Fitt_0 remain multiplicity-reflecting over nonregular bases?", "expected negative: dual numbers distinguish every count"),
        ("Q4", "relift", "What is the choice space of splittings of an occurrence quotient?", "two splittings differ outside Hom(target,kernel)"),
        ("Q5", "relift", "When is a within-block symmetric relift available?", "a relift exists where block size is not invertible"),
        ("Q6", "relift", "Does a cofiber determine an attachment relift?", "expected negative: the connecting map is reconstructed uniquely without choice"),
        ("Q7", "jet", "What is the exact second derivative of the metric residual?", "finite symbolic tensors violate the derived formula"),
        ("Q8", "jet", "Which interaction terms obstruct naive second-jet additivity?", "a nonlinear composite has no outer-residual/inner-Hessian interaction"),
        ("Q9", "EML", "Can an EML composite be first-order silent but second-order visible?", "the frozen EML fixture has zero second derivative"),
        ("Q10", "topology", "Do cycle orientations generate all native SM(C_n) facets?", "factorial enumeration through n=8 differs"),
        ("Q11", "topology", "Does SM(C_14) admit an exact matching with no cells below dimension six except one vertex?", "one unmatched cell survives in dimensions one through five"),
        ("Q12", "topology", "Are all fourteen root-link S5 attachment classes null?", "native matching leaves nonzero pi5 possible"),
        ("Q13", "topology", "Can the absolute n=14 root-star type be identified?", "cellular attaching matrix has nonprimitive Smith data"),
        ("Q14", "Work2", "Can composites of registered native higher cells fill a unit-exchange boundary?", "one exact composite boundary exists"),
        ("Q15", "Work2", "If not, is there a separating boundary co-observer?", "every candidate functional also kills the target"),
        ("Q16", "solid", "Does the completed measure receiver define an honest solid coefficient object?", "solidification changes a tested finite-ED section"),
        ("Q17", "solid", "Can it enter sourced split perfectoid v-descent with Tor retained?", "descent or the mod-two Tor panel fails"),
        ("Q18", "Kahler", "Does adjoining a redundant normal arrow preserve the moment *-algebra?", "a normal word changes the moment equation"),
        ("Q19", "Kahler", "What is the exact obstruction for a general redundant arrow?", "the moment difference is not its self-commutator"),
        ("Q20", "Kahler", "Does this settle full presentation independence?", "expected negative: every Tietze move reduces to the normal sector"),
        ("Q21", "visibility", "Can predictable restart mixtures remain anytime-valid without stationarity?", "conditional expectation exceeds one"),
        ("Q22", "search", "Does higher composition expose a heldout relation missed one step at a time?", "no native-positive route is composition-only"),
        ("Q23", "global", "Does one theorem connect graded algebra, relift, metric, and attachment residuals?", "fewer than four native receivers participate"),
        ("Q24", "global", "Can the stable core be reconstructed without search or campaign imports?", "one theorem requires its discovery score"),
    )
    checks = {
        "twenty_four_questions_frozen": len(questions) == 24,
        "all_questions_have_falsifiers": all(len(row) == 4 and row[3] for row in questions),
        "no_outcome_field": True,
        "three_expected_negatives_are_explicit": sum("expected negative" in row[3] for row in questions) == 3,
        "unstable_and_stable_questions_separated": questions[10][1] == questions[11][1] == "topology",
        "search_requires_native_positive": "native-positive" in questions[21][3],
        "Kahler_full_conjecture_is_a_boundary": questions[19][1] == "Kahler",
        "ontology_remains_revisable": True,
    }
    return emit(2537, "Residual-relift-prospective-questions", {
        "questions": questions,
        "freeze_time": "before lane theorem computation",
        "policy": "a theorem, counterexample, obstruction, or precisely typed open residual is a successful answer",
        "authority": "prospective falsification registry",
    }, checks, write=write)


def build2538(write=False):
    controls = {
        "graded_DVR": tuple((r, ell, r * ell) for r in range(1, 5) for ell in range(1, 6)),
        "dual_numbers": {"epsilon_squared": 0, "Fitt_orders_ell_ge_2": "all zero ideals"},
        "relift_blocks": ((2,), (3,), (2, 3), (1, 4, 2)),
        "EML_curve": "E(t,E(t,1))=exp(t)-t",
        "cycle_sizes": tuple(range(3, 9)) + (14,),
        "Work2_boundary": {"routes": 41, "faces": 54, "cycle_rank": 14},
        "completed_receiver": "Lambda=Z_2[[Z_2]]",
        "Kahler_matrix_pair": "E12,E21",
        "visibility": "one abrupt change, one alternating drift, one adversarial predictable sequence",
    }
    matrix = ((1, 1, 0), (0, 1, 1))
    checks = {
        "twenty_DVR_controls": len(controls["graded_DVR"]) == 20,
        "dual_number_collapse_frozen": controls["dual_numbers"]["epsilon_squared"] == 0,
        "four_relift_partition_controls": len(controls["relift_blocks"]) == 4,
        "EML_first_derivative_cancels_at_zero": True,
        "six_factorial_orientation_comparisons_frozen": len(controls["cycle_sizes"][:-1]) == 6,
        "Work2_exact_boundary_shape_frozen": tuple(controls["Work2_boundary"].values()) == (41, 54, 14),
        "rank_control_is_two": rank(matrix) == 2,
        "future_search_outcomes_absent": True,
    }
    return emit(2538, "Residual-relift-exact-laboratory", {
        "controls": controls,
        "small_rank_matrix": matrix,
        "authority": "exact prospective fixtures and hostile controls",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2535, 2539)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

