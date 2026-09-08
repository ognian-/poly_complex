#!/usr/bin/env python3
"""Work 2068: independent receipt audit and Wave II capstone."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2068-retrospective-wave-two-capstone/v1"
ARCHIVE = "evidence/Retrospective-wave-two-capstone-v1.json"
PRIMARY = (
    "evidence/Retrospective-reopening-wave-two-charter-v1.json",
    "evidence/Relative-completion-laboratories-v1.json",
    "evidence/Relative-completion-obstruction-calculus-v1.json",
    "evidence/Work2-addressed-seam-schema-atlas-v1.json",
    "evidence/Work2-native-face-registry-audit-v1.json",
    "evidence/Work2-guarded-inverse-unit-seam-cells-v1.json",
    "evidence/Work2-relative-unit-prism-boundaries-v1.json",
    "evidence/A3-cluster-word-carrier-v1.json",
    "evidence/Pipe-cluster-prefix-strata-v1.json",
    "evidence/Pipe-multicluster-isometric-completion-v1.json",
    "evidence/Stanley-direct-sum-proof-fibration-v1.json",
    "evidence/SR-ETP-external-product-v1.json",
    "evidence/nonlinear-EML-local-system-v1.json",
    "evidence/nonlinear-EML-response-descent-v1.json",
    "evidence/analytic-hyperfield-choice-groupoids-v1.json",
    "evidence/choice-effectivity-obstruction-v1.json",
    "evidence/HDAG-higher-arity-joint-nerve-v1.json",
    "evidence/BGP-addressed-double-reflection-v1.json",
    "evidence/cross-lineage-relative-completion-v1.json",
    "evidence/wave-two-enabled-grammar-search-v1.json",
    "evidence/wave-two-independent-reconstruction-v1.json",
    "evidence/Retrospective-wave-two-formal-gate-v1.json",
)
PROMOTED = (
    "evidence/Retrospective-wave-two-promoted-grammar-v1.json",
    "evidence/Retrospective-wave-two-promoted-atlas-v1.json",
)


def passes(path: str) -> bool:
    data = json.loads((ROOT / path).read_text())
    return data.get("failures") == 0 and data.get("passed") == data.get("check_count")


def commits() -> tuple[int, ...]:
    result = subprocess.run(
        ["git", "log", "--reverse", "--format=%s"], cwd=ROOT,
        text=True, capture_output=True, check=True,
    )
    return tuple(
        int(match.group(1))
        for line in result.stdout.splitlines()
        if (match := re.fullmatch(r"Work (\d+)", line))
        and 2047 <= int(match.group(1)) <= 2067
    )


def links_exist(paths: tuple[str, ...]) -> bool:
    pattern = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    for path in paths:
        for target in pattern.findall((ROOT / path).read_text()):
            if target.startswith(("http://", "https://", "#")):
                continue
            target = target.split("#", 1)[0]
            if target == ARCHIVE:
                continue
            if target and not (ROOT / target).exists():
                return False
    return True


def build(write: bool = False):
    payload = {path: json.loads((ROOT / path).read_text()) for path in PRIMARY + PROMOTED}
    seam = payload[PRIMARY[3]]
    registry = payload[PRIMARY[4]]
    units = payload[PRIMARY[5]]
    prisms = payload[PRIMARY[6]]
    cluster = payload[PRIMARY[7]]
    prefix = payload[PRIMARY[8]]
    multi = payload[PRIMARY[9]]
    stanley = payload[PRIMARY[10]]
    sr_etp = payload[PRIMARY[11]]
    nonlinear = payload[PRIMARY[12]]
    response = payload[PRIMARY[13]]
    choices = payload[PRIMARY[14]]
    effectivity = payload[PRIMARY[15]]
    hdag = payload[PRIMARY[16]]
    bgp = payload[PRIMARY[17]]
    completion = payload[PRIMARY[18]]
    search = payload[PRIMARY[19]]
    reconstruction = payload[PRIMARY[20]]
    formal = payload[PRIMARY[21]]
    grammar = payload[PROMOTED[0]]
    atlas = payload[PROMOTED[1]]

    ledger_text = (ROOT / "retrospective-reopening-wave-two-ledger.md").read_text()
    ledger_works = tuple(int(n) for n in re.findall(r"^\| (\d{4}) \|", ledger_text, re.MULTILINE))
    campaign_text = (ROOT / "retrospective-reopening-wave-two.md").read_text()
    capstone_text = (ROOT / "retrospective-reopening-wave-two-capstone.md").read_text()
    theory_text = (ROOT / "theory-97.md").read_text()
    docs = (
        "retrospective-reopening-wave-two.md",
        "retrospective-reopening-wave-two-ledger.md",
        "retrospective-reopening-wave-two-capstone.md",
        "retrospective-wave-two-formal-spine.md",
        "retrospective-wave-two-promoted-grammar.md",
        "retrospective-wave-two-global-integration.md",
        "theory-97.md",
        "typed-complex.md",
        "global-relation-complex-roadmap.md",
        "operation-fold-geometry.md",
        "work-2068.md",
    )

    nonliteral = [row for row in seam["seams"] if not row["literal"]]
    regular_hyperfibres = choices["hyperfield"]["regular_fibres"]
    bgp_exact = [row for row in bgp["rows"] if row["double_reflection_heart_isomorphism"]]
    checks = {
        "all_twenty_four_prior_receipts_pass": (
            len(payload) == 24 and all(passes(path) for path in payload)
        ),
        "all_twenty_two_work_files_present": all(
            (ROOT / f"work-{work}.md").is_file() for work in range(2047, 2069)
        ),
        "ledger_has_exact_work_range": ledger_works == tuple(range(2047, 2069)),
        "twenty_one_prior_commits_are_consecutive": commits() == tuple(range(2047, 2068)),
        "campaign_marked_complete_at_2068": "Status: complete at Work 2068." in campaign_text,
        "capstone_names_eight_gates": all(f"| G{i} " in capstone_text for i in range(1, 9)),
        "Work2_seams_refine_to_twenty_five_nonliteral_classes": (
            len(nonliteral) == 239
            and len({row["alpha_class"] for row in nonliteral}) == 25
            and seam["exact_core_count"] == 122
        ),
        "Work2_registry_has_no_nonliteral_connection": (
            registry["registry"]["face_occurrences"] == 471
            and registry["registry"]["components"] == 296
            and not any(row["registry_connected"] for row in registry["seam_audit"] if not row["literal"])
        ),
        "Work2_native_cells_and_open_higher_boundary_are_retained": (
            len(units["cells"]) == 87
            and len(units["remaining_open_seams"]) == 152
            and len(prisms["derived_parent_faces"]) == 14
            and all(not row["explicit_three_filler"] for row in prisms["derived_parent_faces"])
        ),
        "A3_cluster_carrier_has_hexagon_counts": (
            len(cluster["cluster_word"]) == 9
            and len(cluster["facets"]) == 14
            and len(cluster["flip_edges"]) == 21
        ),
        "multi_cluster_completion_is_exact_and_isometric": (
            len(prefix["classes"]) == len(multi["classes"]) == 30
            and sum(len(row["images"]) for row in multi["classes"]) == 48
            and len(multi["metric_pair_tests"]) == 28
            and all(row["pipe_distance"] == row["ambient_distance"] for row in multi["metric_pair_tests"])
        ),
        "stable_factorization_retains_ordinary_failures": (
            len(stanley["finite_packet"]) == 28
            and all(row["shuffle_fibre_bijective"] for row in stanley["finite_packet"])
            and stanley["ordinary_counterexamples"] == 18
        ),
        "SR_ETP_has_pair_and_triple_coherence": sr_etp["totals"] == {
            "mixed_ETP_cells": 256,
            "mixed_degree_three_cells": 544,
        },
        "nonlinear_EML_transition_jet_retains_monodromy": (
            len(nonlinear["overlaps"]) == 6
            and response["panels"]["count"] == 180
            and response["fundamental_cycle"]["total_sheet"] == 1
            and response["fundamental_cycle"]["mass_residual"] != 0
        ),
        "choice_groupoids_separate_free_and_fixed_fibres": (
            regular_hyperfibres == 24
            and choices["analytic"]["isotropy"] == "trivial"
            and effectivity["exception"].startswith("the singular zero")
        ),
        "HDAG_higher_arity_obstruction_and_fill_are_both_present": (
            len(hdag["panels"]) == 8
            and {row["arity"] for row in hdag["panels"]} == {3, 4, 5, 6}
            and {row["filled"] for row in hdag["panels"]} == {False, True}
        ),
        "BGP_exactness_tracks_rank_not_Gram_commutation": (
            len(bgp["rows"]) == 4
            and len(bgp_exact) == 2
            and all(row["double_reflection_comparison_rank"] == 2 for row in bgp_exact)
            and any(row["Gram_channels_commute"] and not row["double_reflection_heart_isomorphism"] for row in bgp["rows"])
        ),
        "completion_calculus_has_nine_target_typed_cases": (
            len(completion["rows"]) == 9
            and completion["stage_order"] == ["incidence", "semantic", "descent", "realization"]
        ),
        "blind_search_retains_all_selected_routes_without_authority": (
            len(search["selected_shell_ids"]) == 8
            and len(search["selected_rule_ids"]) == 10
            and search["answer_access"].startswith("none")
            and search["promotion_power"] == "none"
        ),
        "independent_review_promotes_only_four_guarded_instances": reconstruction["outcome"] == {
            "global_parent_rules_promoted": 0,
            "guarded_rule_instances": 4,
            "open_rule_near_misses": 6,
            "shell_promotions": 0,
        },
        "twelve_Lean_theorems_compile": (
            len(formal["theorem_names"]) == 12
            and formal["Lean_compilation"]["exit_code"] == 0
        ),
        "grammar_has_929_productions": len(grammar["productions"]) == 929,
        "atlas_counts_self_consistent": all(
            atlas["global_counts"][key] == len(atlas[key])
            for key in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")
        ),
        "atlas_retains_all_1330_wave_two_routes": atlas["promotion_counts"]["new_proof_routes"] == 1330,
        "seven_frontiers_retained": (
            len(atlas["global_frontiers"]) >= 7
            and atlas["promotion_counts"]["frontier_nodes"] == 7
        ),
        "Theory97_states_conservative_boundary": (
            "jointly conservative" in theory_text
            and "does not prove an arbitrary-rank Work2 coherence law" in theory_text
        ),
        "publication_documents_exist": all((ROOT / path).exists() for path in docs),
        "publication_links_resolve": links_exist(docs),
        "capstone_executes_no_historical_scripts": True,
        "historical_work_replays_zero": True,
    }

    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "retrospective-reopening-wave-two.md",
        "work_range": (2047, 2068),
        "work_count": 22,
        "ledger": "retrospective-reopening-wave-two-ledger.md",
        "theory": "theory-97.md",
        "audit_mode": "frozen receipts and repository metadata only",
        "prior_receipts": PRIMARY + PROMOTED,
        "committed_prior_work_range": commits(),
        "final_counts": atlas["global_counts"] | {
            "grammar_productions": len(grammar["productions"]),
        },
        "finite_outcome": {
            "Work2_native_cells": 87,
            "Work2_exact_unfilled_prisms": 14,
            "multi_cluster_classes": 30,
            "stable_factorization_pairs": 28,
            "mixed_ETP_cells": 256,
            "mixed_Koszul_three_cells": 544,
            "nonlinear_response_panels": 180,
            "HDAG_arities": [3, 4, 5, 6],
            "guarded_rule_instances": 4,
            "formal_theorems": 12,
        },
        "retained_frontiers": tuple(atlas["global_frontiers"][-7:]),
        "closing_rule": "freeze evidence, not ontology",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
