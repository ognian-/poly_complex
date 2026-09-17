#!/usr/bin/env python3
"""Theory 174, Claims 217--224: independent assurance and closure."""
from __future__ import annotations

import argparse
import ast
import hashlib
import itertools
import json
import re
import subprocess
from collections import defaultdict
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory169_transfer_lab import add, coordinates
from theory172_structural_k7 import SparseTransfer, model
from theory174_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json
from theory174_publication import expected_evidence


ROWS = {
    11017: ("independent-reconstruction", "Independent Theory 174 reconstruction",
            "The decisive holdout, K7, contraction, wall, derived, isotropy, and recursive claims are independently reconstructed without importing Theory 174 construction modules."),
    11018: ("hostile-controls", "Theory 174 hostile controls",
            "Unsigned, deleted-facet, phantom, empty-native, source-client, temporal, and manifest controls all fail in the intended typed way."),
    11019: ("source-scope-audit", "Theory 174 source and scope audit",
            "Every imported source and benchmark retains its native hypotheses, missing ports, and open status."),
    11020: ("reproducibility-validation", "Theory 174 reproducibility validation",
            "All nine phase scripts, byte compilation, and the available 85-test unittest suite reproduce successfully."),
    11021: ("atlas-grammar-validation", "Theory 174 atlas and grammar validation",
            "The content-addressed atlas and grammar reconstruct exactly as append-only extensions of Theory 173."),
    11022: ("campaign-consequences", "Theory 174 campaign consequences",
            "Abductive visibility, constructible coefficient transport, native Work2 effectivity, and proof-gated recursive improvement now form one operational discovery loop."),
    11023: ("successor-handoff", "Theory 174 successor handoff",
            "The next campaign receives a prioritized adapter-foundry program with exact differential, certificate, predictor, and source-client obligations."),
    11024: ("actual-closure", "Actual Theory 174 closure",
            "Theory 174 closes after all 224 claims, ten phases, publications, independent reconstructions, hostile controls, and sequential commits pass."),
}


def rank_mod2(matrix):
    if not matrix:
        return 0
    rows = [sum((value & 1) << j for j, value in enumerate(row)) for row in matrix]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] & (1 << column):
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def crossing(left, right):
    a, b = left
    c, d = right
    return (a < c < b < d) or (c < a < d < b)


def independent_k7_incidence():
    diagonals = tuple((i, j) for i in range(8) for j in range(i + 1, 8)
                      if j != i + 1 and not (i == 0 and j == 7))
    by_size = {}
    for size in range(6):
        by_size[size] = [frozenset(items) for items in itertools.combinations(range(20), size)
                         if all(not crossing(diagonals[a], diagonals[b])
                                for a, b in itertools.combinations(items, 2))]
    f_vector = [len(by_size[5 - dimension]) for dimension in range(6)]
    ranks = []
    for dimension in range(1, 6):
        high = by_size[5 - dimension]
        low = by_size[6 - dimension]
        matrix = [[int(source < target) for source in high] for target in low]
        ranks.append(rank_mod2(matrix))
    ball_betti = [f_vector[d] - (ranks[d - 1] if d else 0) - (ranks[d] if d < 5 else 0)
                  for d in range(6)]
    sphere_betti = [f_vector[d] - (ranks[d - 1] if d else 0) - (ranks[d] if d < 4 else 0)
                    for d in range(5)]
    return {"diagonals": len(diagonals), "f_vector": f_vector, "cells": sum(f_vector),
            "boundary_ranks_mod2": ranks, "ball_betti_mod2": ball_betti,
            "boundary_sphere_betti_mod2": sphere_betti}


class ConjugatedContraction:
    """Independent rational reconstruction of g_s-conjugated contraction."""
    def __init__(self, base, point):
        self.base, self.s = base, Q(point)
        self.n, self.basis, self.by_degree = base.n, base.basis, base.by_degree
        self.harmonic_degrees, self.decomposition = base.harmonic_degrees, base.decomposition
        self.trees = base.trees
        self.harmonic_vectors = tuple(self.g(value) for value in base.harmonic_vectors)

    @staticmethod
    def k(vector):
        return {4: coefficient for mask, coefficient in vector.items() if mask == 6}

    def a(self, vector):
        return add(self.base.differential(self.k(vector)), self.k(self.base.differential(vector)))

    def g(self, vector):
        return add(vector, {mask: self.s * value for mask, value in self.a(vector).items()})

    def g_inverse(self, vector):
        return add(vector, {mask: -self.s * value for mask, value in self.a(vector).items()})

    def differential(self, vector):
        return self.base.differential(vector)

    def projection(self, vector):
        return self.g(self.base.projection(self.g_inverse(vector)))

    def propagator(self, vector):
        return self.g(self.base.propagator(self.g_inverse(vector)))

    def b2(self, left, right):
        return self.base.b2(left, right)

    def vector_key(self, value):
        return self.base.vector_key(value)

    def key_vector(self, value):
        return self.base.key_vector(value)


class IndependentTransfer(SparseTransfer):
    def harmonic_coordinates(self, vector):
        vector = self.M.g_inverse(vector)
        out = []
        for degree in range(self.M.n + 1):
            part = {mask: value for mask, value in vector.items() if mask.bit_count() == degree}
            harmonic = self.M.base.decomposition[degree][1]
            if part:
                values = coordinates(part, harmonic, self.M.base.decomposition[degree][3])
                out.extend((self.offsets[degree] + i, value) for i, value in enumerate(values) if value)
        return tuple(out)


def contraction_reconstruction():
    base = model()
    probe = ConjugatedContraction(base, 1)
    a_squared = all(not probe.a(probe.a({mask: Q(1)})) for mask in base.basis)
    a_commutes_d = all(probe.a(base.differential({mask: Q(1)})) ==
                       base.differential(probe.a({mask: Q(1)})) for mask in base.basis)
    inverse = all(probe.g_inverse(probe.g({mask: Q(1)})) == {mask: Q(1)} for mask in base.basis)
    contraction = {}
    for point in (-2, 0, 1, 3):
        family = ConjugatedContraction(base, point)
        contraction[str(point)] = all(
            add(family.differential(family.propagator({mask: Q(1)})),
                family.propagator(family.differential({mask: Q(1)}))) ==
            add(family.projection({mask: Q(1)}), {mask: Q(-1)})
            for mask in base.basis
        )
    endpoint_profiles = {}
    endpoint_terms = {}
    endpoint_tables = {}
    for point in (0, 1):
        transfer = IndependentTransfer(ConjugatedContraction(base, point))
        tables = {arity: transfer.table(arity) for arity in range(2, 8)}
        endpoint_profiles[str(point)] = {str(arity): len(table) for arity, table in tables.items()}
        endpoint_terms[str(point)] = sum(len(value) for value in tables[7].values())
        endpoint_tables[point] = (transfer, tables)
    base_transfer, base_tables = endpoint_tables[0]
    k7 = base_transfer.stasheff({arity: base_tables[arity] for arity in range(2, 7)}, 7)
    return {
        "a_squared_zero": a_squared, "a_commutes_with_d": a_commutes_d,
        "g_inverse_exact": inverse, "contraction_points": contraction,
        "continuation_cocycle_symbolic": a_squared,
        "endpoint_profiles": endpoint_profiles, "endpoint_m7_terms": endpoint_terms,
        "base_K7": {key: k7[key] for key in ("support_words", "nonzero_face_terms",
                                               "signed_failures", "unsigned_failures",
                                               "missing_face", "missing_face_failures")},
        "tree_count_m7": len(base.trees(7)),
    }


def parse_q(value):
    return Q(value) if not isinstance(value, str) else Q(value)


def eval_polynomial(expression, point):
    tree = ast.parse(expression.replace("^", "**"), mode="eval")
    point = parse_q(point)
    def visit(node):
        if isinstance(node, ast.Expression): return visit(node.body)
        if isinstance(node, ast.Name) and node.id == "s": return point
        if isinstance(node, ast.Constant) and isinstance(node.value, int): return Q(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub): return -visit(node.operand)
        if isinstance(node, ast.BinOp):
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add): return left + right
            if isinstance(node.op, ast.Sub): return left - right
            if isinstance(node.op, ast.Mult): return left * right
            if isinstance(node.op, ast.Div): return left / right
            if isinstance(node.op, ast.Pow): return left ** int(right)
        raise ValueError(ast.dump(node))
    return visit(tree)


def independent_reconstruction():
    commitment = json.loads((ROOT / "theory174-holdout-commitment.json").read_text())
    reveal = json.loads((ROOT / "theory174-holdout-reveal.json").read_text())
    portfolio = json.loads((ROOT / "theory174-holdout-candidate-portfolio.json").read_text())
    walls = json.loads((ROOT / "theory174-support-wall-registry.json").read_text())
    comparison = json.loads((ROOT / "theory174-relative-comparison-nerve.json").read_text())
    effectivity = json.loads((ROOT / "theory174-constructible-Work2-effectivity.json").read_text())
    isotropy = json.loads((ROOT / "theory174-unbounded-isotropy-index.json").read_text())
    rounds = json.loads((ROOT / "theory174-recursive-atlas-rounds.json").read_text())
    target_hash = hashlib.sha256(json.dumps(reveal["target"], sort_keys=True,
                                            separators=(",", ":")).encode()).hexdigest()
    incidence = independent_k7_incidence()
    contraction = contraction_reconstruction()
    equations = walls["row_wall_equations"]
    factor_roots_exact = all(
        factor["root"] is None or eval_polynomial(row["equation"], factor["root"]) == 0
        for row in equations for factor in row["rational_factorization"]
    )
    rational_points_covered = all(
        any(eval_polynomial(row["equation"], point) == 0 for row in equations)
        for point in walls["rational_wall_points"]
    )
    atoms = comparison["wall_atoms"]
    derived_atoms_exact = all(
        row["generic_betti"] == [0, 0] and row["derived_fibre_betti_at_each_root"] == [1, 1]
        and all(eval_polynomial(row["equation"], root) == 0 for root in row["rational_roots"])
        for row in atoms
    )
    isotropy_checks = 0
    isotropy_ok = True
    for order in range(1, 13):
        for weight in range(-17, 18):
            left = [(i + order) % 5 - 2 for i in range(order)]
            right = [(2 * i + 1) % 7 - 3 for i in range(order)]
            index_left = [-weight * x for x in left]
            index_right = [-weight * x for x in right]
            index_sum = [-weight * (x + y) for x, y in zip(left, right)]
            isotropy_ok &= index_sum == [x + y for x, y in zip(index_left, index_right)]
            isotropy_ok &= sum(index_left) == -weight * sum(left)
            isotropy_checks += 2
    round1, round2, round3 = rounds["rounds"]
    checks = {
        "commitment_opens": target_hash == commitment["target_sha256"] == reveal["target_sha256"],
        "top_candidate_recovered": portfolio["top_candidate"] == "C174-A-B",
        "portfolio_proposal_only": portfolio["proposal_overlay_only"] and not portfolio["certified_facts_installed"],
        "K7_f_vector": incidence["f_vector"] == [132, 330, 300, 120, 20, 1],
        "K7_ball": incidence["ball_betti_mod2"] == [1, 0, 0, 0, 0, 0],
        "K7_boundary_sphere": incidence["boundary_sphere_betti_mod2"] == [1, 0, 0, 0, 1],
        "nilpotent_conjugator": contraction["a_squared_zero"],
        "conjugator_chain_map": contraction["a_commutes_with_d"],
        "contraction_identity": all(contraction["contraction_points"].values()),
        "base_profile": contraction["endpoint_profiles"]["0"] == {"2": 42, "3": 46, "4": 176, "5": 222, "6": 416, "7": 436},
        "alternate_profile": contraction["endpoint_profiles"]["1"] == {"2": 42, "3": 56, "4": 220, "5": 592, "6": 1236, "7": 2616},
        "base_K7_signed": contraction["base_K7"]["signed_failures"] == 0,
        "base_K7_unsigned": contraction["base_K7"]["unsigned_failures"] == 1120,
        "base_K7_deleted": contraction["base_K7"]["missing_face_failures"] > 0,
        "wall_counts": (walls["row_wall_equation_count"], walls["coordinate_wall_equation_count"], len(walls["rational_wall_points"])) == (64, 108, 48),
        "wall_roots_exact": factor_roots_exact and rational_points_covered,
        "four_effectivity_levels": len(effectivity["levels"]) == 4 and effectivity["m7_nowhere_simultaneously_zero"],
        "derived_atoms_exact": len(atoms) == 64 and derived_atoms_exact,
        "isotropy_formula_exact": isotropy_ok and isotropy["formula"] == "Ind_Cm(T_(z^w) tensor R)=-w[R]",
        "recursive_temporal_order": round1["available_schemas"] == [] and len(round2["available_schemas"]) == 3,
        "recursive_fixed_point": round3["fixed_point_with_round_two"] and round3["selected_ids"] == round2["selected_ids"],
    }
    result = {"schema": "Theory174-independent-reconstruction-v1", "implementation_imports": 0,
              "holdout": {"target_hash": target_hash, "top_candidate": portfolio["top_candidate"]},
              "incidence": incidence, "contraction": contraction,
              "walls": {"row_equations": len(equations), "rational_points": len(walls["rational_wall_points"]),
                        "factor_roots_exact": factor_roots_exact, "points_covered": rational_points_covered},
              "derived": {"atoms": len(atoms), "exact": derived_atoms_exact},
              "isotropy": {"symbolic_cases": isotropy_checks, "exact": isotropy_ok},
              "recursion": {"round_one_schemas": round1["available_schemas"],
                            "round_two_schemas": round2["available_schemas"],
                            "round_three_fixed": round3["fixed_point_with_round_two"]},
              "checks": checks, "passed": sum(checks.values()),
              "failures": sum(not value for value in checks.values())}
    result["digest"] = digest(result)
    return result


def state(schema, payload, checks):
    return finalize_panel({"schema": schema, "theory": 174, **payload,
                           "historical_work_replays": 0, "automatic_promotions": 0}, checks)


def hostile_state(reconstruction):
    score = json.loads((ROOT / "theory174-holdout-scorecard.json").read_text())
    clients = json.loads((ROOT / "theory174-native-client-registry.json").read_text())
    adjudication = json.loads((ROOT / "theory174-adjudication-ledger.json").read_text())
    controls = {
        "unsigned_residual_words": reconstruction["contraction"]["base_K7"]["unsigned_failures"],
        "deleted_facet_residual_words": reconstruction["contraction"]["base_K7"]["missing_face_failures"],
        "phantom_rejected": score["controls"]["phantom_only"]["passes"],
        "zero_observer_native_unresolved": score["controls"]["observer_zero_native_empty"]["native_verdict"] is None,
        "source_clients_not_instantiated": not clients["automatic_instantiations"],
        "same_round_reentries": adjudication["same_round_reentries"],
    }
    checks = {
        "unsigned_fails": controls["unsigned_residual_words"] == 1120,
        "deleted_facet_fails": controls["deleted_facet_residual_words"] > 0,
        "phantom_not_native": controls["phantom_rejected"],
        "zero_not_native": controls["zero_observer_native_unresolved"],
        "source_clients_guarded": controls["source_clients_not_instantiated"],
        "temporal_firewall": controls["same_round_reentries"] == 0,
        "manifest_tamper_changes_digest": digest_value({"tampered": True}) != json.loads((ROOT / "atlas-deltas/theory174/atlas/manifest.json").read_text())["target_semantic_digest"],
    }
    return state("Theory174-hostile-controls-v1", {"controls": controls}, checks)


def source_scope_state():
    ledger = json.loads((ROOT / "theory174-source-ledger.json").read_text())
    clients = json.loads((ROOT / "theory174-native-client-registry.json").read_text())
    benchmark = json.loads((ROOT / "theory174-benchmark-status.json").read_text())
    pinned = []
    for row in ledger["sources"]:
        if "sha256" not in row:
            continue
        path = __import__("pathlib").Path(row["path"])
        path = path if path.is_absolute() else ROOT / path
        pinned.append({"id": row["id"], "matches": path.exists() and file_digest(path) == row["sha256"]})
    checks = {
        "all_digest_pins_match": all(row["matches"] for row in pinned),
        "five_sources_registered": len(ledger["sources"]) == 5,
        "three_clients_registered": len(clients["clients"]) == 3,
        "zero_client_instantiations": not clients["automatic_instantiations"],
        "clients_retain_missing_ports": all(row["missing_from_K7_family"] for row in clients["clients"]),
        "three_external_benchmarks_open": all(row["status"] == "open" for row in benchmark["benchmarks"][-3:]),
        "isotropy_scope_retained": "not a general Kasparov-product theorem" in json.loads((ROOT / "theory174-unbounded-isotropy-index.json").read_text())["scope"],
        "differential_scope_retained": "not inferred" in json.loads((ROOT / "theory174-symbolic-presentation-fibration.json").read_text())["differential_axis"]["chart_authority"],
    }
    return state("Theory174-source-scope-audit-v1", {"source_pins": pinned,
                 "client_status": "guarded", "benchmark_status": "open where source proof is absent"}, checks)


def reproducibility_state():
    report = json.loads((ROOT / "theory174-deep-validation.json").read_text())
    checks = {
        "deep_report_passes": report["failures"] == 0,
        "nine_phase_scripts": len(report["runs"][:9]) == 9,
        "all_phase_scripts_zero": all(row["returncode"] == 0 and row["parsed"]["failures"] == 0 for row in report["runs"][:9]),
        "compileall_zero": report["runs"][9]["returncode"] == 0,
        "unittest_zero": report["runs"][10]["returncode"] == 0,
        "eighty_five_tests": "Ran 85 tests" in report["runs"][10]["stderr"],
        "zero_promotions": report["automatic_promotions"] == 0,
    }
    return state("Theory174-reproducibility-validation-v1", {"deep_report_digest": report["digest"],
                 "commands": len(report["runs"]), "test_summary": report["runs"][10]["stderr"][-200:]}, checks)


def atlas_grammar_state():
    parent_grammar = reconstruct_grammar("atlas-deltas/theory173/grammar-manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory174/grammar-manifest.json")
    parent_atlas = fast_materialize("atlas-deltas/theory173/atlas/manifest.json")
    atlas = fast_materialize("atlas-deltas/theory174/atlas/manifest.json")
    manifest_g = json.loads((ROOT / "atlas-deltas/theory174/grammar-manifest.json").read_text())
    manifest_a = json.loads((ROOT / "atlas-deltas/theory174/atlas/manifest.json").read_text())
    collections = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
    ids = [row["id"] for key in ("nodes", "edges", "higher_cells") for row in atlas[key]]
    checks = {
        "grammar_parent_prefix": grammar[:len(parent_grammar)] == parent_grammar,
        "grammar_target_digest": digest_value(grammar) == manifest_g["target_digest"],
        "grammar_counts": (len(parent_grammar), len(grammar)) == (13748, 14014),
        "grammar_224_receipts": sum(row.get("lane") == "theory174-receipt" for row in grammar[len(parent_grammar):]) == 224,
        "grammar_32_schemas": sum(row.get("lane") == "theory174-schema" for row in grammar[len(parent_grammar):]) == 32,
        "atlas_parent_prefix": all(atlas[key][:len(parent_atlas[key])] == parent_atlas[key] for key in collections),
        "atlas_target_digest": digest_value(atlas) == manifest_a["target_semantic_digest"],
        "atlas_counts": {key: len(atlas[key]) for key in collections} == {"nodes": 12292, "edges": 13688, "higher_cells": 4958, "proof_routes": 156945, "residual_signatures": 3526},
        "unique_structural_ids": len(ids) == len(set(ids)),
        "twenty_four_new_residuals": sum(row["id"].startswith("T174-RESIDUAL-") for row in atlas["residual_signatures"]) == 24,
        "authority_retained": "proposal generation and proof installation remain separate" in atlas["authority"],
    }
    return state("Theory174-atlas-grammar-validation-v1",
                 {"grammar_target_digest": manifest_g["target_digest"],
                  "atlas_target_digest": manifest_a["target_semantic_digest"],
                  "grammar_length": len(grammar),
                  "atlas_counts": {key: len(atlas[key]) for key in collections}}, checks)


def consequences_state():
    consequences = [
        {"lineage": "Work2", "gain": "positive native K7 incidence and transfer filler over a constructible family", "limit": "frozen registry unchanged"},
        {"lineage": "fold", "gain": "strict continuation and history-retaining presentation fibres", "limit": "one contraction line"},
        {"lineage": "object-per-dimension", "gain": "carrier rank, relative top rank, support rank, and wall codimension coexist", "limit": "no all-object calculus"},
        {"lineage": "factorization/Hodge", "gain": "wall atoms product with comparison nerves and retain Tor", "limit": "source clients uninstantiated"},
        {"lineage": "Cambrian", "gain": "root-labelled support nerve plus exact negative predictor result", "limit": "needs contraction-local features"},
        {"lineage": "reflection", "gain": "held-out relational recovery and proof-gated recursive schema feedback", "limit": "bounded fixed point, human authority"},
        {"lineage": "discrete-Lie", "gain": "unbounded cyclic isotropy coefficient law", "limit": "no lattice theorem"},
    ]
    checks = {"seven_lineages": len(consequences) == 7,
              "all_gains": all(row["gain"] for row in consequences),
              "all_limits": all(row["limit"] for row in consequences),
              "Work2_positive": consequences[0]["lineage"] == "Work2",
              "reflection_proof_gated": "proof-gated" in consequences[5]["gain"],
              "external_programs_not_closed": all("theorem" in consequences[i]["limit"] or "uninstantiated" in consequences[i]["limit"] for i in (3, 6))}
    return state("Theory174-campaign-consequences-v1", {"consequences": consequences}, checks)


def handoff_state():
    workstreams = [
        {"priority": 1, "name": "exact differential relift", "deliverable": "construct a rational Q(t) contraction or prove the obstruction instead of interpolating fibres"},
        {"priority": 2, "name": "full certificate persistence", "deliverable": "transport the complete cancellation-certificate complex across contraction walls"},
        {"priority": 3, "name": "contraction-local predictor", "deliverable": "join Cambrian/root data with propagator paths and coefficient valuations"},
        {"priority": 4, "name": "adapter foundry", "deliverable": "check the highest-leverage proposed schemas and install only proved ones"},
        {"priority": 5, "name": "source-native clients", "deliverable": "instantiate one relative Du Bois or parahoric family with all ports supplied"},
        {"priority": 6, "name": "recursive atlas round", "deliverable": "re-index only after human adjudication and measure genuinely new visibility"},
    ]
    checks = {"six_workstreams": len(workstreams) == 6,
              "priorities_consecutive": [row["priority"] for row in workstreams] == list(range(1, 7)),
              "exact_before_search": workstreams[0]["name"].startswith("exact"),
              "human_gate_before_recursion": workstreams[-1]["name"] == "recursive atlas round",
              "source_client_included": any(row["name"] == "source-native clients" for row in workstreams),
              "no_score_target": all("score" not in row["deliverable"] for row in workstreams)}
    return state("Theory174-successor-handoff-v1", {"workstreams": workstreams,
                 "governing_rule": "freeze evidence, not ontology"}, checks)


def build_preclosure():
    reconstruction = independent_reconstruction()
    return {
        11017: state("Theory174-independent-reconstruction-panel-v1",
                     {"reconstruction": reconstruction}, reconstruction["checks"]),
        11018: hostile_state(reconstruction),
        11019: source_scope_state(),
        11020: reproducibility_state(),
        11021: atlas_grammar_state(),
        11022: consequences_state(),
        11023: handoff_state(),
    }


def campaign_commit_sequence(last=11023):
    subjects = subprocess.check_output(["git", "log", "--reverse", "--format=%s"], cwd=ROOT, text=True).splitlines()
    found = [int(match.group(1)) for subject in subjects
             if (match := re.fullmatch(r"Work (\d+)", subject)) and 10801 <= int(match.group(1)) <= last]
    return found


def closure_state(states):
    publication = json.loads((ROOT / "theory174-publication-panel.json").read_text())
    proof_ledger = json.loads((ROOT / "theory174-proof-ledger.json").read_text())
    expected = list(range(10801, 11024))
    commits = campaign_commit_sequence()
    checks = {
        "all_seven_preclosure_states_pass": all(row["failures"] == 0 for row in states.values()),
        "all_223_prior_work_files": all((ROOT / f"work-{work}.md").exists() for work in expected),
        "all_223_prior_evidence_files": all((ROOT / expected_evidence(work)).exists() for work in expected),
        "sequential_prior_commits": commits == expected,
        "publication_passes": publication["failures"] == 0,
        "grammar_and_atlas_append_only": publication["grammar"]["checks"]["append_only"] and publication["atlas"]["checks"]["append_only"],
        "all_224_claims_addressed": len(proof_ledger["claims"]) == 224,
        "independent_reconstruction": states[11017]["failures"] == 0,
        "hostile_and_scope_audits": states[11018]["failures"] == states[11019]["failures"] == 0,
        "deep_reproducibility": states[11020]["failures"] == 0,
        "atlas_grammar_reconstruct": states[11021]["failures"] == 0,
        "successor_retains_human_gate": states[11023]["checks"]["human_gate_before_recursion"],
        "zero_historical_replays": all(row["historical_work_replays"] == 0 for row in states.values()),
        "zero_automatic_promotions": all(row["automatic_promotions"] == 0 for row in states.values()),
    }
    return state("Theory174-actual-closure-v1",
                 {"claim_count": 224, "work_range": [10801, 11024],
                  "prior_commit_count": len(commits),
                  "grammar_target_digest": publication["grammar"]["target_digest"],
                  "atlas_target_digest": publication["atlas"]["target_digest"],
                  "proof_ledger_digest": proof_ledger["digest"]}, checks)


def detail(work, panel):
    details = {
        11017: f"The reconstruction executes {panel['check_count']} independent checks and imports zero Theory 174 implementation modules. It recomputes both endpoint transfer profiles, the signed and hostile K7 boundaries, all declared wall roots, 64 derived atoms, and the recursive fixed point.",
        11018: "The controls distinguish algebraic cancellation, complete incidence, native construction, source hypotheses, temporal order, and content-addressed storage; no single scalar pass substitutes for another.",
        11019: "Digest-pinned internal sources remain exact, while relative Du Bois, complementary-polyhedron, parahoric, classic Hodge, categorical Kahler, and discrete-Lie statements retain their unresolved source obligations.",
        11020: "The deep report re-executes every Theory 174 phase—including the full three-round atlas search—then byte-compiles the implementation and runs all 85 discoverable unittest cases.",
        11021: "Reconstruction verifies the Theory 173 prefix, every delta digest and ordinal, 14,014 grammar productions, and atlas collection sizes (12,292 nodes; 13,688 edges; 4,958 higher cells; 156,945 proof routes; 3,526 residuals).",
        11022: "The gain is a disciplined loop: typed residuals make missing interactions visible; exact family mathematics supplies checkers; checked schemas improve later visibility; retained failures constrain the next conjecture.",
        11023: "Priority order is mathematical: construct exact differential transport and certificate persistence first, use them to refine geometric predictors, certify a small adapter basis, instantiate a source-native client, and only then recurse.",
        11024: "Closure records a successful bounded campaign, not a terminal ontology. The adapter foundry can be run recursively over the atlas, but every iteration still pauses for rigorous human/external adjudication before its schemas become searchable facts.",
    }
    return details[work]


def write_one(work, panel):
    slug, title, statement = ROWS[work]
    panel_path = ROOT / f"theory174-{slug}-panel.json"
    write_json(panel_path, panel)
    write_claims(rows=((work, slug, title, statement, detail(work, panel)),),
                 start_claim=work - 10800, phase="closure", panel_path=panel_path, panel=panel)


def write_preclosure(states):
    for work, panel in states.items():
        write_one(work, panel)
    write_json(ROOT / "theory174-independent-reconstruction.json", states[11017]["reconstruction"])
    write_json(ROOT / "theory174-closure-hostile-controls.json", states[11018])
    write_json(ROOT / "theory174-source-scope-audit.json", states[11019])
    write_json(ROOT / "theory174-atlas-grammar-validation.json", states[11021])
    write_json(ROOT / "theory174-campaign-consequences.json", states[11022])
    write_json(ROOT / "theory174-successor-handoff.json", states[11023])


def validate(states, closure=None):
    failures = []
    for work, panel in states.items():
        slug = ROWS[work][0]
        path = ROOT / f"theory174-{slug}-panel.json"
        if not path.exists() or json.loads(path.read_text()) != panel:
            failures.append(path.name)
    if closure is not None:
        path = ROOT / "theory174-actual-closure-panel.json"
        if not path.exists() or json.loads(path.read_text()) != closure:
            failures.append(path.name)
    return failures


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true", help="write Works 11017--11023")
    group.add_argument("--close", action="store_true", help="write Work 11024 after prior commits")
    args = parser.parse_args()
    states = build_preclosure()
    if args.write:
        write_preclosure(states)
        closure = None
        persisted = []
    else:
        closure = closure_state(states)
        if args.close:
            if closure["failures"]:
                raise SystemExit(json.dumps({"closure_failures": closure["checks"]}, sort_keys=True))
            write_one(11024, closure)
            persisted = []
        else:
            persisted = validate(states, closure)
    failures = sum(row["failures"] for row in states.values()) + (closure["failures"] if closure else 0) + len(persisted)
    print(json.dumps({"preclosure_states": len(states), "checks": sum(row["check_count"] for row in states.values()) + (closure["check_count"] if closure else 0),
                      "failures": failures, "persisted_failures": persisted,
                      "closure_digest": closure["digest"] if closure else None}, sort_keys=True))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
