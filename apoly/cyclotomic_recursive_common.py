"""Finite recursive relation grammar for the cyclotomic residual campaign."""

from __future__ import annotations

from collections import defaultdict, deque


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
    "tau_retraction", "tau_kernel", "coefficient_pairing",
    "orbit_factorization", "logarithmic_product_rule",
    "lift_label_bijection", "comparison_squares",
    "trace_additive", "norm_multiplicative", "trace_base_change",
    "trace_composition", "comparison_choice_torsor",
    "quotient_action", "norm_invariant", "trace_noninvariant",
    "cyclic_trace_transport", "padic_log_exp", "log_norm_trace",
    "kahler_dlog", "mu3_dlog_translation", "residue_sign",
    "ramification_flag", "trace_ideal_formula", "positive_phi_nilpotent",
    "constant_twist_block", "cyclotomic_source_span",
    "iwasawa_source_equivalence", "finite_window",
    "source_conditionality", "search_no_authority", "work2_parented_history",
)


RULES = (
    rule("R01", ("tau_retraction", "tau_kernel"), "split_tau_tower", "split-retraction", "same bounded coefficient system"),
    rule("R02", ("split_tau_tower", "coefficient_pairing"), "finite_dual_tree", "transpose-duality", "finite free coefficient pairing"),
    rule("R03", ("orbit_factorization", "logarithmic_product_rule"), "multiplicative_to_additive_adapter", "logarithmic-transfer", "nonzero/log domain"),
    rule("R04", ("lift_label_bijection", "work2_parented_history"), "successor_equivariance", "parented-transport", "odometer carries retained"),
    rule("R05", ("successor_equivariance", "comparison_squares"), "parented_transfer_cylinder", "comparison-cylinder", "all attaching squares supplied"),
    rule("R06", ("trace_additive", "norm_multiplicative"), "two_colour_transfer_packet", "two-operation-ETP", "operation colours retained"),
    rule("R07", ("trace_base_change", "trace_composition"), "finite_trace_coherence", "Beck-Chevalley-tower", "witness fibres retained"),
    rule("R08", ("quotient_action", "norm_invariant"), "functional_norm_descent", "invariant-descent", "mu3 scalar action"),
    rule("R09", ("quotient_action", "trace_noninvariant"), "relational_trace_descent", "relational-descent", "all representatives retained"),
    rule("R10", ("relational_trace_descent", "cyclic_trace_transport"), "trace_monodromy", "coefficient-monodromy", "three-valued fibres only"),
    rule("R11", ("padic_log_exp",), "principal_additive_coordinate", "inverse-coordinate", "principal units and 3R"),
    rule("R12", ("kahler_dlog", "mu3_dlog_translation"), "angular_coordinate", "torsor-coordinate", "unit locus"),
    rule("R13", ("angular_coordinate", "residue_sign", "principal_additive_coordinate"), "unit_normal_form", "factorized-reconstruction", "finite modulus 27 unit locus"),
    rule("R14", ("unit_normal_form",), "unit_orbit_reconstruction", "fold-quotient", "forget only angular C3 coordinate"),
    rule("R15", ("unit_normal_form", "log_norm_trace"), "norm_coordinate_formula", "factor-through-trace", "principal logarithmic coordinate"),
    rule("R16", ("norm_coordinate_formula", "functional_norm_descent"), "norm_fibre_candidate", "kernel-size-question", "requires native kernel count", 2, "heuristic-candidate"),
    rule("R17", ("ramification_flag", "trace_ideal_formula"), "alternating_trace_fold", "rank-skipping-filtration", "finite ramification flag"),
    rule("R18", ("positive_phi_nilpotent", "constant_twist_block"), "syntomic_style_fibre", "fixed-part-reduction", "finite two-term complex"),
    rule("R19", ("cyclotomic_source_span", "iwasawa_source_equivalence"), "open_completion_diamond", "common-source-open-shell", "completion map not supplied", 2, "heuristic-candidate"),
    rule("R20", ("kahler_dlog", "principal_additive_coordinate"), "higher_jet_request", "observer-kernel-separation", "dlog kernel compared with p-adic log", 2, "heuristic-candidate"),
    rule("R21", ("trace_monodromy", "comparison_choice_torsor"), "stacky_residual_fibration", "stacky-coefficient", "finite groupoid and choice fibres"),
    rule("R22", ("unit_orbit_reconstruction", "trace_monodromy", "ramification_flag"), "stratified_coefficient_atlas", "stratified-cover", "unit and nonunit charts not glued as one formula"),
    rule("R23", ("finite_dual_tree", "open_completion_diamond"), "completed_duality_request", "finite-to-complete-lift", "continuous topology required", 3, "heuristic-candidate"),
    rule("R24", ("parented_transfer_cylinder", "stacky_residual_fibration"), "topological_transfer_packet", "Work2-stacky-attachment", "finite comparison topology"),
    rule("R25", ("alternating_trace_fold", "syntomic_style_fibre"), "filtered_fibre_packet", "object-per-dimension", "Nygaard identification withheld"),
    rule("R26", ("multiplicative_to_additive_adapter", "norm_coordinate_formula"), "coleman_response_packet", "factorization-response", "finite log domains"),
    rule("R27", ("stratified_coefficient_atlas", "finite_dual_tree", "topological_transfer_packet", "filtered_fibre_packet"), "cyclotomic_unified_packet", "four-way-synthesis", "finite plus guarded source ports"),
    # Reverse explanatory rules create genuine recursive SCCs.  They preserve
    # alternative proof histories and do not assert converse semantics.
    rule("R28", ("finite_dual_tree",), "split_tau_tower", "explanatory-backedge", "finite dual-tree presentation", 2),
    rule("R29", ("trace_monodromy",), "relational_trace_descent", "forget-monodromy", "forgetful only", 1),
    rule("R30", ("parented_transfer_cylinder",), "successor_equivariance", "forget-fillers", "forgetful only", 1),
    rule("R31", ("unit_normal_form",), "angular_coordinate", "project-factor", "unit locus", 1),
    rule("R32", ("unit_normal_form",), "principal_additive_coordinate", "project-factor", "unit locus", 1),
    rule("R33", ("stratified_coefficient_atlas",), "unit_orbit_reconstruction", "restrict-unit-stratum", "unit restriction", 1),
    rule("R34", ("cyclotomic_unified_packet", "search_no_authority"), "recursive_review_queue", "reflective-query", "candidate visibility only", 2, "heuristic-candidate"),
    rule("R35", ("recursive_review_queue", "source_conditionality"), "guarded_attack_deck_request", "guard-propagation", "outcomes withheld", 2, "heuristic-candidate"),
)


def saturate(seeds=SEEDS, rules=RULES):
    known = set(seeds)
    derivations = defaultdict(list)
    depth = {seed: 0 for seed in seeds}
    agenda = deque(seeds)
    by_premise = defaultdict(list)
    for row in rules:
        for premise in row["premises"]:
            by_premise[premise].append(row)
    fired = set()
    while agenda:
        fact = agenda.popleft()
        for row in by_premise[fact]:
            if all(premise in known for premise in row["premises"]):
                witness = (row["id"], row["premises"])
                if witness not in derivations[row["conclusion"]]:
                    derivations[row["conclusion"]].append(witness)
                if row["id"] not in fired:
                    fired.add(row["id"])
                candidate_depth = 1 + max(depth[p] for p in row["premises"])
                if row["conclusion"] not in known:
                    known.add(row["conclusion"])
                    depth[row["conclusion"]] = candidate_depth
                    agenda.append(row["conclusion"])
                else:
                    depth[row["conclusion"]] = min(depth[row["conclusion"]], candidate_depth)
    return {
        "known": tuple(sorted(known)),
        "depth": depth,
        "derivations": {key: tuple(value) for key, value in derivations.items()},
        "fired": tuple(sorted(fired)),
    }


def dependency_edges(rules=RULES):
    return tuple((premise, row["conclusion"], row["id"]) for row in rules for premise in row["premises"])
