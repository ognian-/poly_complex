"""Prospective multi-level grammar used by Works 1905--1914.

Reachability in this module is heuristic visibility.  It never upgrades the
authority of a premise, rule, or conclusion.
"""

from __future__ import annotations

from collections import defaultdict, deque
from itertools import product


def rule(identifier, premises, conclusion, motif, guard, cost=1, authority="prospective-schema"):
    return {
        "id": identifier,
        "premises": tuple(premises),
        "conclusion": conclusion,
        "motif": motif,
        "guard": guard,
        "cost": cost,
        "authority": authority,
    }


SEEDS = (
    # Multi-level algebra.
    "a2_tower", "c6_action", "subgroup_lattice", "restriction_maps",
    "additive_orbit_transfer", "multiplicative_orbit_norm",
    "matrix_trace_norm", "conjugation_provenance", "projection_seed",
    "transitive_subgroups", "double_coset_witnesses", "mixed_word_orbits",
    "presented_subrings", "fixed_subrings", "trace_images",
    # Coloured chains.
    "coefficient_orbit_tower", "isotropy_stabilizers", "groupoid_weight",
    "trace_fibre_cycles", "norm_fibre_points", "cyclic_permutation_matrix",
    "diagonal_norm_map", "relative_chain_matrix", "coefficient_reduction",
    "bockstein_witness", "comparison_cones", "work2_attachment_policy",
    # Higher response.
    "kahler_dlog_blind", "padic_log_exp", "divided_log_bijection",
    "low_digit_partition", "carry_cocycle", "raw_unit_law",
    "hasse_coefficients", "angular_dlog", "residue_sign", "typed_eml_gate",
    "factor_labels", "norm_trace_log", "relative_information_rank",
    "trace_digit_square",
    # Pro-window and source ports.
    "coefficient_window_grid", "split_tau", "prefix_metric",
    "Z3_completeness", "native_prefix_moduli", "finite_pairing",
    "dual_bond_maps", "continuous_character_factor", "source_tau_limit",
    "source_ainf_dual", "open_comparison_faces",
    # Persistent lineage guards.
    "poly_orbit_expansion", "ETP_operation_colours", "hyperring_relation",
    "object_relative_rank_policy", "search_no_authority", "freeze_policy",
)


RULES = (
    rule("G001", ("a2_tower", "c6_action", "subgroup_lattice"), "multilevel_action_packet", "tower-action", "presented A0<A1<A2"),
    rule("G002", ("restriction_maps", "additive_orbit_transfer", "projection_seed"), "additive_projection_packet", "Mackey-projection", "typed subgroup source and target"),
    rule("G003", ("restriction_maps", "multiplicative_orbit_norm", "projection_seed"), "multiplicative_projection_packet", "norm-projection", "typed subgroup source and target"),
    rule("G004", ("additive_orbit_transfer", "transitive_subgroups"), "trace_transitivity_packet", "nested-transfer", "C6>C3>E tower"),
    rule("G005", ("multiplicative_orbit_norm", "transitive_subgroups"), "norm_transitivity_packet", "nested-norm", "C6>C3>E tower"),
    rule("G006", ("additive_projection_packet", "double_coset_witnesses", "conjugation_provenance"), "witnessed_mackey_formula", "double-coset", "explicit coset bijections"),
    rule("G007", ("multiplicative_projection_packet", "mixed_word_orbits"), "index_three_tambara_formula", "norm-of-sum", "index-three cyclic orbit words"),
    rule("G008", ("matrix_trace_norm", "trace_transitivity_packet", "norm_transitivity_packet"), "matrix_orbit_agreement", "matrix-orbit", "rank-six presentation"),
    rule("G009", ("presented_subrings", "fixed_subrings", "trace_images"), "ramified_mackey_prism", "three-level-residual", "finite 3-power coefficient"),
    rule("G010", ("multilevel_action_packet", "witnessed_mackey_formula", "index_three_tambara_formula", "matrix_orbit_agreement", "ramified_mackey_prism"), "finite_mackey_tambara_fragment", "multilevel-algebra", "finite cyclic laboratory only"),
    rule("G011", ("coefficient_orbit_tower", "isotropy_stabilizers", "groupoid_weight"), "stacky_degree_packet", "groupoid-cardinality", "action groupoids"),
    rule("G012", ("trace_fibre_cycles", "norm_fibre_points", "cyclic_permutation_matrix"), "two_colour_local_system", "coloured-linearization", "finite orbit base"),
    rule("G013", ("two_colour_local_system", "diagonal_norm_map", "relative_chain_matrix"), "relative_degree_three_chain", "relative-colour", "integral chain coefficients"),
    rule("G014", ("relative_degree_three_chain", "coefficient_reduction", "bockstein_witness"), "coefficient_sensitive_torsion", "Bockstein", "Z/27->Z/9->F3"),
    rule("G015", ("coefficient_sensitive_torsion", "comparison_cones"), "coefficient_change_prism", "mapping-cone", "parented comparison squares"),
    rule("G016", ("stacky_degree_packet", "two_colour_local_system", "coefficient_change_prism"), "exact_coloured_residual_chain", "stacky-chain", "groupoid and chain levels distinct"),
    rule("G017", ("exact_coloured_residual_chain", "work2_attachment_policy"), "work2_coloured_attachment", "topological-attachment", "attaching maps supplied"),
    rule("G018", ("kahler_dlog_blind", "divided_log_bijection", "low_digit_partition"), "reconstructive_response_ladder", "observer-kernel", "principal units modulo 27"),
    rule("G019", ("reconstructive_response_ladder", "carry_cocycle"), "attached_response_orders", "digit-extension", "base-three two-digit response"),
    rule("G020", ("raw_unit_law", "hasse_coefficients", "divided_log_bijection"), "hasse_linearization_packet", "divided-response", "finite R/9 polynomial"),
    rule("G021", ("angular_dlog", "residue_sign", "attached_response_orders"), "angular_thick_unit_chart", "bigraded-response", "unit locus"),
    rule("G022", ("typed_eml_gate", "divided_log_bijection"), "response_eml_quasigroup", "EML-adapter", "lattice and unit port colours"),
    rule("G023", ("response_eml_quasigroup", "attached_response_orders"), "typed_eml_fold_schema", "tree-fold", "adapter on every incidence"),
    rule("G024", ("factor_labels", "angular_thick_unit_chart", "norm_trace_log"), "response_factorization_packet", "factor-residual", "finite unit normal form"),
    rule("G025", ("relative_information_rank", "trace_digit_square", "attached_response_orders"), "relative_response_dimension", "object-per-dimension", "uniform observer maps"),
    rule("G026", ("response_factorization_packet", "relative_response_dimension"), "norm_residual_rank", "factor-fold", "angle sign trace-kernel factors"),
    rule("G027", ("coefficient_window_grid", "split_tau"), "split_pro_diagram", "virtual-window", "two independent parameters"),
    rule("G028", ("split_pro_diagram", "prefix_metric", "Z3_completeness"), "compact_pro_window", "pro-completion", "coordinate completeness used"),
    rule("G029", ("compact_pro_window", "native_prefix_moduli"), "continuous_native_fold_packet", "topological-fold", "explicit prefix moduli"),
    rule("G030", ("finite_pairing", "dual_bond_maps"), "finite_dual_direct_grid", "transpose-duality", "declared perfect pairings"),
    rule("G031", ("compact_pro_window", "finite_dual_direct_grid", "continuous_character_factor"), "continuous_character_dual", "limit-colimit", "circle characters"),
    rule("G032", ("continuous_native_fold_packet", "continuous_character_dual"), "internal_pro_duality_packet", "profinite-duality", "native X and X-dual"),
    rule("G033", ("source_tau_limit", "source_ainf_dual"), "sourced_iwasawa_region", "source-comparison", "paper hypotheses retained"),
    rule("G034", ("internal_pro_duality_packet", "sourced_iwasawa_region", "open_comparison_faces"), "narrowed_completion_boundary", "ComparisonNerve", "operator action and target dual absent", 2, "heuristic-candidate"),
    rule("G035", ("poly_orbit_expansion", "index_three_tambara_formula"), "polynomial_tambara_certificate", "poly-control", "finite orbit expansion"),
    rule("G036", ("ETP_operation_colours", "finite_mackey_tambara_fragment", "two_colour_local_system"), "multilevel_ETP_packet", "multi-operation-ETP", "colours and sources retained"),
    rule("G037", ("hyperring_relation", "ramified_mackey_prism", "exact_coloured_residual_chain"), "stacky_hyperring_coefficient", "valued-relational", "relation and monodromy retained"),
    rule("G038", ("object_relative_rank_policy", "relative_response_dimension", "work2_coloured_attachment"), "relative_rank_attachment_packet", "relative-dimension", "no absolute-rank coercion"),
    rule("G039", ("finite_mackey_tambara_fragment", "exact_coloured_residual_chain"), "chain_realized_mackey_fragment", "algebra-chain", "finite value and witness layers"),
    rule("G040", ("chain_realized_mackey_fragment", "attached_response_orders", "internal_pro_duality_packet"), "multiscale_transfer_response", "three-level-synthesis", "finite and profinite types separated"),
    rule("G041", ("polynomial_tambara_certificate", "typed_eml_fold_schema", "response_factorization_packet"), "poly_eml_factor_bridge", "three-lineage-adapter", "response chart only"),
    rule("G042", ("multilevel_ETP_packet", "stacky_hyperring_coefficient", "relative_rank_attachment_packet"), "typed_residual_coefficient_fibration", "typed-coefficient", "operation and residual colours"),
    rule("G043", ("multiscale_transfer_response", "poly_eml_factor_bridge", "typed_residual_coefficient_fibration"), "multilevel_unified_packet", "global-local-synthesis", "all adapters guarded"),
    rule("G044", ("multilevel_unified_packet", "narrowed_completion_boundary", "freeze_policy"), "multilevel_review_frontier", "reflective-frontier", "open faces remain searchable", 2, "heuristic-candidate"),
    # Forgetful/explanatory backedges preserve useful SCCs without converse authority.
    rule("G045", ("finite_mackey_tambara_fragment",), "multilevel_action_packet", "forget-formulas", "explanatory only", 1, "forgetful-view"),
    rule("G046", ("exact_coloured_residual_chain",), "two_colour_local_system", "forget-chain", "explanatory only", 1, "forgetful-view"),
    rule("G047", ("attached_response_orders",), "reconstructive_response_ladder", "forget-carry", "explanatory only", 1, "forgetful-view"),
    rule("G048", ("angular_thick_unit_chart",), "attached_response_orders", "restrict-principal", "principal chart", 1, "forgetful-view"),
    rule("G049", ("compact_pro_window",), "split_pro_diagram", "finite-projections", "forget topology", 1, "forgetful-view"),
    rule("G050", ("continuous_character_dual",), "finite_dual_direct_grid", "finite-support", "forget completion", 1, "forgetful-view"),
    rule("G051", ("response_factorization_packet",), "angular_thick_unit_chart", "project-factors", "unit locus", 1, "forgetful-view"),
    rule("G052", ("typed_residual_coefficient_fibration",), "multilevel_ETP_packet", "forget residual", "operation colours only", 1, "forgetful-view"),
    # Prospective recursive questions.
    rule("G053", ("finite_mackey_tambara_fragment", "coefficient_change_prism"), "higher_mackey_coherence_request", "coherence-search", "value laws do not choose fillers", 3, "heuristic-candidate"),
    rule("G054", ("carry_cocycle", "bockstein_witness"), "carry_bockstein_comparison_request", "connecting-morphism-search", "complexes currently distinct", 3, "heuristic-candidate"),
    rule("G055", ("ramified_mackey_prism", "reconstructive_response_ladder"), "higher_precision_prediction_request", "precision-extrapolation", "must freeze next modulus", 2, "heuristic-candidate"),
    rule("G056", ("continuous_character_dual", "narrowed_completion_boundary"), "module_dual_adapter_request", "dual-target-search", "circle versus module target", 4, "heuristic-candidate"),
    rule("G057", ("multilevel_review_frontier", "search_no_authority"), "recursive_candidate_queue", "reflection", "visibility only", 2, "heuristic-candidate"),
    rule("G058", ("recursive_candidate_queue", "freeze_policy"), "prospective_heldout_request", "prospective-freeze", "outcomes absent", 2, "heuristic-candidate"),
)


def saturate(seeds=SEEDS, rules=RULES):
    known = set(seeds)
    depths = {seed: 0 for seed in seeds}
    derivations = defaultdict(list)
    changed = True
    while changed:
        changed = False
        for row in rules:
            if not all(premise in known for premise in row["premises"]):
                continue
            witness = {"rule": row["id"], "premises": row["premises"], "authority": row["authority"], "guard": row["guard"], "cost": row["cost"]}
            if witness not in derivations[row["conclusion"]]:
                derivations[row["conclusion"]].append(witness)
            depth = 1 + max(depths[premise] for premise in row["premises"])
            if row["conclusion"] not in known:
                known.add(row["conclusion"]); depths[row["conclusion"]] = depth; changed = True
            elif depth < depths[row["conclusion"]]:
                depths[row["conclusion"]] = depth; changed = True
    return {
        "known": tuple(sorted(known)),
        "depths": depths,
        "derivations": {key: tuple(value) for key, value in derivations.items()},
    }


def dependency_edges(rules=RULES):
    return tuple((premise, row["conclusion"], row["id"]) for row in rules for premise in row["premises"])


def minimal_supports(seeds=SEEDS, rules=RULES):
    supports = {seed: {frozenset({seed})} for seed in seeds}
    changed = True
    while changed:
        changed = False
        for row in rules:
            if not all(premise in supports for premise in row["premises"]):
                continue
            candidates = {
                frozenset().union(*parts)
                for parts in product(*(supports[premise] for premise in row["premises"]))
            }
            combined = supports.get(row["conclusion"], set()) | candidates
            antichain = {item for item in combined if not any(other < item for other in combined)}
            if antichain != supports.get(row["conclusion"], set()):
                supports[row["conclusion"]] = antichain; changed = True
    return supports

