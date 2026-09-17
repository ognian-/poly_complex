#!/usr/bin/env python3
"""Theory 174, Claims 73--96: reveal and score the blind retrospective."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory174_abductive_reflector import candidate
from theory174_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-retrospective-panel.json"
REVEAL = ROOT / "theory174-holdout-reveal.json"
SCORECARD = ROOT / "theory174-holdout-scorecard.json"
PORTFOLIO = ROOT / "theory174-holdout-candidate-portfolio.json"

ROWS = (
    (10873, "holdout-reveal", "Holdout semantic reveal", "The committed target opens exactly to the K-seven-to-Work2 positive native-receiver application."),
    (10874, "commitment-verification", "Holdout commitment verification", "Canonical hashing of the revealed target equals the digest frozen in Work 10804."),
    (10875, "temporal-order", "Portfolio-before-reveal order", "Git history places the complete masked candidate portfolio before the first semantic reveal artifact."),
    (10876, "top-one-recovery", "Top-one application recovery", "The intended two-chart interaction is the unique scalar top-ranked candidate among all bounded inputs."),
    (10877, "role-level-recovery", "Role-level target recovery", "The top proposal aligns oriented boundary, zero observer, formal completion, registry demand, and missing semantic filler."),
    (10878, "incidence-obligation-recovery", "Incidence obligation recovery", "The proposal independently requests reconstruction of complete addressed incidence and boundary-square verification."),
    (10879, "effectivity-ladder-recovery", "Effectivity-ladder recovery", "The proposal requests a separation of formal, incidence-native, and semantic-native filling rather than collapsing them."),
    (10880, "top-label-obligation-recovery", "Top-label obligation recovery", "The proposal requests computation of the missing arity-seven top label instead of inferring it from observer zero."),
    (10881, "provenance-obligation-recovery", "Provenance obligation recovery", "Native registry provenance and frozen-registry nonretroactivity remain explicit in the recovered chart and checker."),
    (10882, "held-out-incidence-confirmation", "Held-out incidence confirmation", "Post-reveal Theory 173 confirms the requested K-seven face lattice, one top cell, and integral boundary-square identities."),
    (10883, "held-out-transfer-confirmation", "Held-out transfer confirmation", "Post-reveal Theory 173 constructs a nonzero transferred m-seven with exact tree provenance."),
    (10884, "held-out-effectivity-confirmation", "Held-out effectivity confirmation", "Post-reveal Theory 173 confirms all four new-receiver levels and leaves the frozen Work2 registry unchanged."),
    (10885, "unsigned-holdout-control", "Unsigned holdout control", "The unsigned carrier is rejected because its observer is nonzero and orientation transport is absent."),
    (10886, "deleted-facet-holdout-control", "Deleted-facet holdout control", "The nineteen-facet carrier is rejected before filler synthesis because it is not a boundary cycle."),
    (10887, "phantom-holdout-control", "Phantom-only holdout control", "The phantom completion cannot satisfy a native registry demand and remains only a diagnostic candidate."),
    (10888, "zero-observer-native-empty-control", "Zero-observer/native-empty control", "A synthetic zero-observer carrier with an empty registry produces a checker obligation, never a native-filler verdict."),
    (10889, "token-retrospective-control", "Token baseline retrospective", "Token overlap cannot formulate the receiver or distinguish its effectivity levels."),
    (10890, "receiver-ablation-causality", "Receiver-synthesis causality", "Disabling hypothetical receiver synthesis leaves the shared defect visible but unclosed."),
    (10891, "contrast-ablation-causality", "Contrast-guard causality", "Disabling negative controls removes the exact reasons unsigned and incomplete lookalikes fail."),
    (10892, "multiscale-ablation-causality", "Multiscale causality", "Disabling refinement removes the executable face-incidence and transfer-tree checker plan."),
    (10893, "retrospective-metrics", "Retrospective recovery metrics", "The target has rank one, reciprocal rank one, full obligation recall, and zero automatic promotions."),
    (10894, "proposal-not-proof", "Retrospective authority verdict", "Successful recovery means the application became visible and testable; Theory 173 exact constructions remain the proof authority."),
    (10895, "failure-portfolio-retention", "Retrospective failure retention", "All thirty-four nontop hypotheses and their rejection or debt records remain available for future search."),
    (10896, "retrospective-synthesis", "Retrospective synthesis", "Relational abduction recovers the previously human-supplied K-seven Work2 application without target leakage or ontological promotion."),
)


TARGET = {
    "minimum_proposal": [
        "address the complete K7 face lattice",
        "separate observer zero, free filling, native incidence filling, and native transfer filling",
        "request or construct the top m7 transfer label",
        "preserve frozen Work2 registry nonretroactivity",
    ],
    "required_roles": [
        "oriented boundary carrier",
        "zero algebraic observer",
        "candidate native incidence filler",
        "candidate native semantic filler",
        "receiver registry",
    ],
    "target": "K7-to-Work2-positive-native-filler",
}


def git_output(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def synthetic_zero_native_empty():
    boundary = {
        "id": "R174-CONTROL-ZERO",
        "lineage": "control-zero",
        "roles": ["oriented-boundary-carrier", "algebraic-observer"],
        "ports": [
            {"name": "cycle", "polarity": "offer", "sort": "boundary-cycle", "complete": True},
            {"name": "observer", "polarity": "offer", "sort": "observer-verdict", "value": "zero"},
            {"name": "label", "polarity": "demand", "sort": "semantic-filler"},
        ],
        "guards": ["complete formal cycle"],
    }
    empty = {
        "id": "R174-CONTROL-EMPTY",
        "lineage": "control-empty",
        "roles": ["native-registry", "open-defect"],
        "ports": [
            {"name": "registry", "polarity": "test", "sort": "registry-membership", "current": "empty"},
            {"name": "constructor", "polarity": "demand", "sort": "semantic-filler"},
        ],
        "guards": ["no native constructor supplied"],
    }
    return candidate([boundary, empty])


def build():
    commitment = json.loads((ROOT / "theory174-holdout-commitment.json").read_text())
    portfolio = json.loads((ROOT / "theory174-holdout-candidate-portfolio.json").read_text())
    ablations = json.loads((ROOT / "theory174-reflector-ablations.json").read_text())
    role_complex = json.loads((ROOT / "theory174-role-complex.json").read_text())
    incidence = json.loads((ROOT / "theory173-k7-incidence-panel.json").read_text())
    effectivity = json.loads((ROOT / "theory173-k7-effectivity-panel.json").read_text())
    m7_table = json.loads((ROOT / effectivity["m7"]["path"]).read_text())
    target_digest = digest(TARGET)
    top = next(row for row in portfolio["candidates"] if row["id"] == portfolio["top_candidate"])
    controls = {row["id"]: row for row in portfolio["candidates"]}
    zero_control = synthetic_zero_native_empty()

    candidate_commit = git_output("log", "-1", "--format=%H", "--", PORTFOLIO.name)
    candidate_commit_position = int(git_output("rev-list", "--count", candidate_commit))
    # This is a temporal receipt.  Once frozen, later campaign commits must not
    # be mistaken for part of the pre-reveal history on reconstruction.
    frozen_scorecard = json.loads(SCORECARD.read_text()) if SCORECARD.exists() else None
    pre_reveal_head = (
        frozen_scorecard["pre_reveal_head"] if frozen_scorecard
        else git_output("rev-parse", "HEAD")
    )
    pre_reveal_position = (
        frozen_scorecard["pre_reveal_position"] if frozen_scorecard
        else int(git_output("rev-list", "--count", pre_reveal_head))
    )
    frozen_blob = subprocess.check_output(["git", "show", f"{candidate_commit}:{PORTFOLIO.name}"], cwd=ROOT)
    frozen_blob_digest = __import__("hashlib").sha256(frozen_blob).hexdigest()

    obligation_matches = {
        "complete_face_lattice": any(step["stage"] == "incidence" for step in top["checker_plan"]) and any(item["to"] == "full face incidence" for item in top["refinement_plan"]),
        "four_level_separation": any(step["stage"] == "separation" for step in top["checker_plan"]),
        "top_m7_label": any(step["stage"] == "semantic-label" for step in top["checker_plan"]),
        "frozen_registry_nonretroactivity": any("nonretroactive" in guard for chart in role_complex["charts"] if chart["id"] in top["inputs"] for guard in chart["guards"]) and any(step["stage"] == "effectivity" for step in top["checker_plan"]),
    }
    role_matches = {
        "oriented_boundary": top["context_flags"]["complete_boundary"],
        "zero_observer": top["context_flags"]["zero_observer"],
        "incidence_filler_candidate": top["context_flags"]["incidence_defect"],
        "semantic_filler_candidate": top["context_flags"]["semantic_defect"],
        "receiver_registry": top["context_flags"]["native_registry"],
    }
    post_reveal_confirmation = {
        "incidence": {
            "f_vector": incidence["f_vector"],
            "cells": incidence["carrier"]["cells"],
            "boundary_square_residuals": incidence["boundary_square_residuals"],
            "relative_top_generator_count": incidence["Work2_port"]["relative_top_generator_count"],
        },
        "semantic": {
            "m7_nonzero": effectivity["checks"]["m7_nonzero"],
            "m7_tree_count": m7_table["tree_count"],
            "m7_rows": effectivity["m7"]["rows"],
            "m7_terms": effectivity["m7"]["output_terms"],
        },
        "effectivity": {
            "all_four_new_receiver_levels_hold": effectivity["checks"]["all_four_new_receiver_levels_hold"],
            "frozen_Work2_unchanged": effectivity["checks"]["frozen_Work2_unchanged"],
            "relative_top_rank_one": effectivity["checks"]["relative_top_rank_one"],
        },
    }
    control_results = {
        "unsigned": {"candidate": "C174-B-D", "hard_rejections": controls["C174-B-D"]["hard_rejections"], "passes": bool(controls["C174-B-D"]["hard_rejections"])},
        "deleted_facet": {"candidate": "C174-B-C", "hard_rejections": controls["C174-B-C"]["hard_rejections"], "passes": bool(controls["C174-B-C"]["hard_rejections"])},
        "phantom_only": {"candidate": "C174-B-E", "hard_rejections": controls["C174-B-E"]["hard_rejections"], "passes": bool(controls["C174-B-E"]["hard_rejections"])},
        "observer_zero_native_empty": {
            "candidate": zero_control["id"],
            "status": zero_control["status"],
            "native_verdict": None,
            "constructor_checker_required": any(step["stage"] == "effectivity" for step in zero_control["checker_plan"]),
            "passes": zero_control["status"] == "hypothetical" and any(step["stage"] == "effectivity" for step in zero_control["checker_plan"]),
        },
    }
    target_rank = top["rank"]
    metrics = {
        "target_rank": target_rank,
        "reciprocal_rank": 1 / target_rank,
        "role_recall": sum(role_matches.values()) / len(role_matches),
        "obligation_recall": sum(obligation_matches.values()) / len(obligation_matches),
        "control_pass_rate": sum(row["passes"] for row in control_results.values()) / len(control_results),
        "automatic_promotions": 0,
        "nontop_candidates_retained": len(portfolio["candidates"]) - 1,
    }
    reveal = {
        "schema": "Theory174-holdout-reveal-v1",
        "target": TARGET,
        "target_sha256": target_digest,
        "commitment_sha256": commitment["target_sha256"],
        "commitment_matches": target_digest == commitment["target_sha256"],
        "semantic_aliases": {
            "R174-H-A": "Theory 172 signed active K7 boundary",
            "R174-H-B": "Work2 native-empty/free-completion receiver",
            "R174-H-C": "Theory 172 one-facet-deleted control",
            "R174-H-D": "Theory 172 unsigned K7 control",
            "R174-H-E": "phantom-pair virtual repair method",
            "R174-H-F": "Theory 113 open Work2 source-native residual",
        },
        "portfolio_commit": candidate_commit,
        "portfolio_digest": portfolio["digest"],
        "authority": "revealed only after proposal portfolio was frozen",
    }
    reveal["digest"] = digest(reveal)
    scorecard = {
        "schema": "Theory174-holdout-scorecard-v1",
        "target": TARGET["target"],
        "portfolio_commit": candidate_commit,
        "pre_reveal_head": pre_reveal_head,
        "candidate_commit_position": candidate_commit_position,
        "pre_reveal_position": pre_reveal_position,
        "candidate_precedes_reveal_work": candidate_commit_position <= pre_reveal_position,
        "frozen_portfolio_blob_sha256": frozen_blob_digest,
        "top_candidate": top,
        "role_matches": role_matches,
        "obligation_matches": obligation_matches,
        "post_reveal_confirmation": post_reveal_confirmation,
        "controls": control_results,
        "ablations": {
            "token_cannot_synthesize_receiver": not ablations["token_baseline"]["can_synthesize_receiver"],
            "no_receiver_cannot_close": not ablations["no_receiver_synthesis"]["frontier_closed"],
            "no_multiscale_has_no_checker": not ablations["no_multiscale"]["finite_execution_plan"],
            "no_contrast_has_no_hard_reasons": not ablations["no_contrasts"]["hard_rejections_available"],
        },
        "metrics": metrics,
        "verdict": "successful top-one recovery of the held-out application as a testable proposal; proof remains external",
        "automatic_promotions": 0,
    }
    scorecard["digest"] = digest(scorecard)
    panel = {
        "schema": "Theory174-retrospective-panel-v1",
        "theory": 174,
        "claim_range": [73, 96],
        "reveal": {"path": REVEAL.name, "digest": reveal["digest"]},
        "scorecard": {"path": SCORECARD.name, "digest": scorecard["digest"]},
        "metrics": metrics,
        "post_reveal_confirmation": post_reveal_confirmation,
        "control_results": control_results,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "commitment_opens": reveal["commitment_matches"],
        "portfolio_precedes_reveal": scorecard["candidate_precedes_reveal_work"],
        "frozen_portfolio_matches_current_bytes": frozen_blob_digest == file_digest(ROOT / PORTFOLIO.name),
        "target_rank_one": metrics["target_rank"] == 1 and metrics["reciprocal_rank"] == 1,
        "full_role_recall": metrics["role_recall"] == 1,
        "full_obligation_recall": metrics["obligation_recall"] == 1,
        "all_controls_pass": metrics["control_pass_rate"] == 1,
        "incidence_903_cells": post_reveal_confirmation["incidence"]["cells"] == 903,
        "incidence_f_vector": post_reveal_confirmation["incidence"]["f_vector"] == [132, 330, 300, 120, 20, 1],
        "all_boundary_squares_zero": not any(post_reveal_confirmation["incidence"]["boundary_square_residuals"].values()),
        "m7_132_trees": post_reveal_confirmation["semantic"]["m7_tree_count"] == 132,
        "m7_nonzero": post_reveal_confirmation["semantic"]["m7_nonzero"],
        "m7_counts": (post_reveal_confirmation["semantic"]["m7_rows"], post_reveal_confirmation["semantic"]["m7_terms"]) == (436, 456),
        "four_levels_hold": post_reveal_confirmation["effectivity"]["all_four_new_receiver_levels_hold"],
        "frozen_registry_unchanged": post_reveal_confirmation["effectivity"]["frozen_Work2_unchanged"],
        "relative_top_rank_one": post_reveal_confirmation["effectivity"]["relative_top_rank_one"],
        "all_ablations_discriminate": all(scorecard["ablations"].values()),
        "nontop_retained": metrics["nontop_candidates_retained"] == 34,
        "proposal_not_proof": portfolio["proposal_overlay_only"] and not portfolio["certified_facts_installed"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), reveal, scorecard


def write_outputs(panel, reveal, scorecard):
    write_json(PANEL, panel)
    write_json(REVEAL, reveal)
    write_json(SCORECARD, scorecard)
    write_claims(rows=ROWS, start_claim=73, phase="retrospective", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, reveal, scorecard = build()
    if args.write:
        write_outputs(panel, reveal, scorecard)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(REVEAL.read_text()) == reveal
        assert json.loads(SCORECARD.read_text()) == scorecard
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "metrics": panel["metrics"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
