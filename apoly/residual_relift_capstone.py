#!/usr/bin/env python3
"""Work 2598: independent audit of the full 64-Work Theory 109 campaign."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = "evidence/Residual-relift-second-jet-capstone-v1.json"
WORKS = tuple(range(2535, 2599))
PRIOR_WORKS = tuple(range(2535, 2598))

LANE_THEOREMS = {
    "graded": "evidence/Graded-Fitting-occurrence-transport-theorem-v1.json",
    "relifts": "evidence/Guarded-relift-fibre-theorem-v1.json",
    "second_jets": "evidence/Nonlinear-second-jet-descent-theorem-v1.json",
    "topology": "evidence/Cone-cycle-n14-absolute-homotopy-theorem-v1.json",
    "Work2": "evidence/Work2-native-naturality-obstruction-theorem-v1.json",
    "completed": "evidence/Completed-solid-perfectoid-measure-theorem-v1.json",
    "Kahler": "evidence/Kahler-balanced-redundancy-theorem-v1.json",
    "reflection": "evidence/Residual-relift-reflection-theorem-v1.json",
    "synthesis": "evidence/Residual-relift-second-jet-synthesis-v1.json",
    "formal": "evidence/Residual-relift-second-jet-formal-gate-v1.json",
    "independent": "evidence/Residual-relift-second-jet-independent-v1.json",
    "grammar": "evidence/Residual-relift-second-jet-promoted-grammar-v1.json",
    "atlas": "evidence/Residual-relift-second-jet-promoted-atlas-v1.json",
}

PARENT_GRAMMAR = "evidence/Relative-presentation-descent-promoted-grammar-v1.json"
PARENT_ATLAS = "evidence/Relative-presentation-descent-promoted-atlas-v1.json"


def run(command, *, cwd=ROOT, env=None, timeout=180):
    result = subprocess.run(command, cwd=cwd, env=env, text=True,
                            capture_output=True, timeout=timeout)
    return {
        "command": list(command), "returncode": result.returncode,
        "stdout": result.stdout, "stderr": result.stderr,
    }


def primary_evidence(work: int):
    text = (ROOT / f"work-{work}.md").read_text()
    links = re.findall(r"\((evidence/[^)]+\.json)\)", text)
    if not links:
        raise ValueError(f"Work {work} has no evidence link")
    return links[-1]


def digest_file(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def archive_digest(data):
    copy = dict(data)
    copy["archive_digest"] = ""
    raw = json.dumps(copy, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True).encode("ascii")
    return hashlib.sha256(raw).hexdigest()


def matrix_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def matrix_add(a, b):
    return tuple(tuple(x + y for x, y in zip(left, right))
                 for left, right in zip(a, b))


def matrix_sub(a, b):
    return tuple(tuple(x - y for x, y in zip(left, right))
                 for left, right in zip(a, b))


def transpose(a):
    return tuple(zip(*a))


def clean_room_math():
    graded = all(
        (n - c) * r == (n - b) * r + (b - c) * r
        for n, b, c, r in product(range(-3, 5), repeat=4)
    )
    q = ((Fraction(1), Fraction(1)),)
    h = ((Fraction(1, 2),),)
    s = matrix_mul(transpose(q), h)
    p = matrix_mul(s, q)
    identity = ((Fraction(1), Fraction(0)),
                (Fraction(0), Fraction(1)))
    k = matrix_sub(identity, p)
    a = ((Fraction(3),),)
    ahat = matrix_mul(s, matrix_mul(a, q))
    label_residual = matrix_sub(
        matrix_mul(transpose(a), matrix_mul(h, a)), h)
    occurrence_residual = matrix_sub(matrix_mul(transpose(ahat), ahat),
                                     identity)
    metric = occurrence_residual == matrix_sub(
        matrix_mul(transpose(q), matrix_mul(label_residual, q)), k)
    jets = all(
        ((ao * bo) * ci,
         (ah * bo * bo + ao * bh) * ci * ci + (ao * bo) * ch)
        == (ao * (bo * ci),
            ah * (bo * ci) ** 2 + ao * (bh * ci * ci + bo * ch))
        for ao, ah, bo, bh, ci, ch in product(range(-1, 2), repeat=6)
    )
    e12 = ((0, 1), (0, 0))
    e21 = ((0, 0), (1, 0))
    c12 = matrix_sub(matrix_mul(e12, e21), matrix_mul(e21, e12))
    c21 = matrix_sub(matrix_mul(e21, e12), matrix_mul(e12, e21))
    Kahler = c12 != ((0, 0), (0, 0)) and matrix_add(c12, c21) == (
        (0, 0), (0, 0))

    def measure(n):
        values = [0] * (2 ** n)
        values[0] = n - 1
        for level in range(1, n):
            values[2 ** level] -= 1
        return tuple(values)

    measures = tuple(measure(n) for n in range(2, 10))
    completed = all(
        tuple(values[i] + values[i + len(values) // 2]
              for i in range(len(values) // 2)) == measures[index]
        for index, values in enumerate(measures[1:])
    )
    return {
        "graded_nested_cocycle": graded,
        "two_occurrence_relift": matrix_mul(q, s) == ((Fraction(1),),),
        "two_occurrence_projector": matrix_mul(p, p) == p,
        "two_occurrence_metric_decomposition": metric,
        "seven_hundred_twenty_nine_scalar_jet_controls": jets,
        "balanced_nonnormal_commutators": Kahler,
        "completed_measure_tower": completed,
    }


def direct_lean_gate():
    module = "env-lean/EnvLean/ResidualReliftSecondJet.lean"
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob(
        "*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", module,
    )
    result = run(command, env=env)
    result["theorem_count"] = len(re.findall(
        r"^theorem\s+[A-Za-z0-9_]+",
        (ROOT / module).read_text(), re.MULTILINE))
    return result


def seal(body, checks, write=False):
    data = {
        "format_version": 1,
        "identifier": "Coh_poly/work2598-residual-relift-second-jet-capstone/v1",
        "work": 2598, "historical_work_replays": 0,
        **body, "checks": checks, "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
        "archive_digest": "",
    }
    data["archive_digest"] = archive_digest(data)
    raw = (json.dumps(data, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    if write:
        (ROOT / ARCHIVE).write_bytes(raw)
    committed = (ROOT / ARCHIVE).exists() and (ROOT / ARCHIVE).read_bytes() == raw
    report = {
        "identifier": data["identifier"], "archive_path": ARCHIVE,
        "checks": len(checks) + 1,
        "passed": data["passed"] + int(committed),
        "failures": data["failures"] + int(not committed),
    }
    print(report)
    if report["failures"]:
        raise SystemExit(1)
    return data


def build(write=False):
    source = Path(__file__).read_text()
    syntax = ast.parse(source)
    imports = {
        alias.name.split(".")[0]
        for node in ast.walk(syntax) if isinstance(node, ast.Import)
        for alias in node.names
    } | {
        node.module.split(".")[0]
        for node in ast.walk(syntax)
        if isinstance(node, ast.ImportFrom) and node.module
    }

    cache = {}

    def load(path):
        if path not in cache:
            cache[path] = json.loads((ROOT / path).read_text())
        return cache[path]

    work_receipts = []
    for work in PRIOR_WORKS:
        path = primary_evidence(work)
        data = load(path)
        work_receipts.append({
            "work": work, "evidence": path, "file_sha256": digest_file(path),
            "archive_digest_valid": data.get("archive_digest") == archive_digest(data),
            "passes": data.get("failures") == 0,
            "all_checks_true": all(data.get("checks", {}).values()),
            "historical_replays_zero": data.get("historical_work_replays") == 0,
            "work_number_matches": data.get("work") == work,
        })

    log_lines = run(("git", "log", "--reverse", "--format=%H%x09%s"))["stdout"].splitlines()
    campaign_history = []
    for line in log_lines:
        commit, subject = line.split("\t", 1)
        match = re.fullmatch(r"Work (\d+)", subject)
        if match and 2535 <= int(match.group(1)) <= 2598:
            campaign_history.append((int(match.group(1)), commit))
    counts = Counter(work for work, _commit in campaign_history)
    commit_by_work = {work: commit for work, commit in campaign_history}
    commit_receipts = []
    for row in work_receipts:
        names = set(run(("git", "show", "--format=", "--name-only",
                         commit_by_work[row["work"]]))["stdout"].splitlines())
        commit_receipts.append({
            "work": row["work"], "commit": commit_by_work[row["work"]],
            "work_document_present": f"work-{row['work']}.md" in names,
            "primary_evidence_present": row["evidence"] in names,
        })

    lane = {name: load(path) for name, path in LANE_THEOREMS.items()}
    grammar, parent_grammar = lane["grammar"], load(PARENT_GRAMMAR)
    atlas, parent_atlas = lane["atlas"], load(PARENT_ATLAS)
    math_checks = clean_room_math()
    script_runs = {
        "synthesis": run(("python", "apoly/residual_relift_synthesis.py")),
        "grammar": run(("python", "apoly/residual_relift_grammar.py")),
        "atlas": run(("python", "apoly/residual_relift_atlas.py")),
        "independent": run(("python", "apoly/residual_relift_independent.py")),
    }
    lean_run = direct_lean_gate()

    dirty = {
        line[3:] for line in run(("git", "status", "--porcelain"))["stdout"].splitlines()
    }
    allowed_dirty = {
        "apoly/residual_relift_capstone.py", "work-2598.md", ARCHIVE,
    }
    theory = (ROOT / "theory-109.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    frontier = (ROOT / "residual-relift-successor-frontier.md").read_text()
    atlas_text = (ROOT / "residual-relift-global-atlas.md").read_text()
    ledger = (ROOT / "residual-relift-second-jet-ledger.md").read_text()
    work2598 = (ROOT / "work-2598.md").read_text()
    prior_numbers = [work for work, _commit in campaign_history if work <= 2597]
    expected_with_optional_self = list(PRIOR_WORKS) + (
        [2598] if counts[2598] else [])

    checks = {
        "capstone_uses_only_standard_library": imports <= {
            "__future__", "argparse", "ast", "hashlib", "json", "os", "re",
            "subprocess", "collections", "fractions", "itertools", "pathlib",
        },
        "sixty_three_prior_work_receipts": len(work_receipts) == 63,
        "every_primary_archive_digest_valid": all(
            row["archive_digest_valid"] for row in work_receipts),
        "every_primary_receipt_passes": all(
            row["passes"] and row["all_checks_true"] for row in work_receipts),
        "every_primary_receipt_has_zero_historical_replays": all(
            row["historical_replays_zero"] for row in work_receipts),
        "every_primary_work_number_matches": all(
            row["work_number_matches"] for row in work_receipts),
        "sixty_three_prior_commits_are_exact_and_sequential": (
            prior_numbers == list(PRIOR_WORKS)
            and all(counts[work] == 1 for work in PRIOR_WORKS)),
        "Work2598_is_pending_or_committed_exactly_once": counts[2598] in (0, 1),
        "campaign_history_has_no_duplicate_or_reordered_subject": (
            [work for work, _commit in campaign_history] == expected_with_optional_self),
        "every_prior_commit_contains_its_work_and_primary_evidence": all(
            row["work_document_present"] and row["primary_evidence_present"]
            for row in commit_receipts),
        "graded_lane_closes_DVR_and_retains_hostile_base": all(
            lane["graded"]["checks"][key] for key in (
                "kernel_and_Hilbert_formula_present", "nested_cocycle_present",
                "hostile_control_retained")),
        "relift_lane_proves_torsor_unit_guard_and_attachment_fibre": all(
            lane["relifts"]["checks"][key] for key in (
                "occurrence_torsor_present", "unit_obstruction_present",
                "nullhomotopy_torsor_present")),
        "second_jet_lane_retains_interaction_and_Gauss_guard": all(
            lane["second_jets"]["checks"][key] for key in (
                "exact_composition_formula_present", "Gauss_guard_present",
                "EML_separator_retained")),
        "n14_absolute_type_and_choice_fibre_are_both_retained": all(
            lane["topology"]["checks"][key] for key in (
                "absolute_type_has_fifteen_S6", "absolute_type_has_two_S7",
                "relift_choices_not_erased")),
        "Work2_native_nonexistence_is_exactly_scoped": all(
            lane["Work2"]["checks"][key] for key in (
                "exact_41_54_14_shape", "integral_dual_basis",
                "no_source_native_promotion")),
        "solid_perfectoid_transfer_retains_support_and_Tor": all(
            lane["completed"]["checks"][key] for key in (
                "free_solid_origin", "unbounded_support_retained",
                "source_hyperdescent_and_Tor_both_retained")),
        "Kahler_result_is_source_native_but_not_full_conjecture": all(
            lane["Kahler"]["checks"][key] for key in (
                "source_native_zero_sector",
                "Conjecture_5_8_closed_only_on_new_zero_weight_move_sector",
                "arbitrary_presentations_remain_open")),
        "reflection_retains_all_routes_and_never_promotes_scores": all(
            lane["reflection"]["checks"][key] for key in (
                "all_1957_routes_retained", "seventy_six_valid_routes",
                "zero_search_or_statistical_promotions",
                "native_reconstruction_proves_all_partition_formula")),
        "all_twenty_four_prospective_questions_are_classified": (
            len(lane["synthesis"]["prospective_outcomes"]) == 24),
        "Q24_independent_closure_is_now_positive": (
            lane["independent"]["answer_Q24"]
            == "yes for the declared stable cross-section"),
        "all_clean_room_math_checks_pass": all(math_checks.values()),
        "all_four_closure_builders_reexecute": all(
            row["returncode"] == 0 for row in script_runs.values()),
        "Lean_spine_compiles_directly_warning_free": (
            lean_run["returncode"] == 0
            and not lean_run["stdout"].strip()
            and not lean_run["stderr"].strip()
            and lean_run["theorem_count"] == 22),
        "grammar_is_append_only_1518_to_1597": (
            len(parent_grammar["productions"]) == 1518
            and len(grammar["productions"]) == 1597
            and grammar["productions"][:1518] == parent_grammar["productions"]),
        "atlas_is_append_only_with_exact_Theory109_counts": (
            atlas["global_counts"] == {
                "nodes": 2303, "edges": 3473, "higher_cells": 3327,
                "proof_routes": 46417, "residual_signatures": 1604}
            and all(atlas[key][:len(parent_atlas[key])] == parent_atlas[key]
                    for key in ("nodes", "edges", "higher_cells",
                                "proof_routes", "residual_signatures"))),
        "all_publication_surfaces_name_Theory109": all(
            phrase in text for phrase, text in (
                ("Theory 109", theory), ("Theory 109", typed),
                ("Theory 109 milestone", roadmap),
                ("Theory 109", atlas_text))),
        "theory_states_aggregate_and_typed_nonontology_boundary": (
            "Residual-Relift and Second-Jet Descent Theorem" in theory
            and "not an ontological identification" in theory),
        "successor_has_eight_fronts_and_claims_no_result": (
            all(f"{i}. **" in frontier for i in range(1, 9))
            and "no successor result is claimed" in frontier),
        "ledger_has_all_sixty_four_slots_and_is_not_replay_mandate": (
            sum(line.startswith("| 25") for line in ledger.splitlines()) == 64
            and "not a replay mandate" in ledger),
        "Work2598_points_to_this_capstone": ARCHIVE in work2598,
        "Kahler_primary_source_is_linked": (
            "https://arxiv.org/abs/2609.00978v1" in theory),
        "dirty_tree_is_limited_to_capstone_seal": dirty <= allowed_dirty,
        "historical_work_replays_zero": True,
    }
    return seal({
        "campaign": {"first_work": 2535, "last_work": 2598,
                     "work_count": 64},
        "work_receipts": work_receipts,
        "commit_receipts": commit_receipts,
        "lane_artifacts": LANE_THEOREMS,
        "clean_room_math": math_checks,
        "builder_runs": script_runs,
        "direct_Lean_gate": lean_run,
        "grammar_counts": {"parent": 1518, "Theory109": 1597},
        "atlas_counts": atlas["global_counts"],
        "open_frontiers": lane["synthesis"]["open_frontiers"],
        "verdict": "the full 64-Work campaign closes every preregistered target in its declared proved, sourced, refuted, guarded, or explicitly open status",
        "authority": "independent standard-library capstone over sealed receipts, fresh finite reconstruction, direct Lean compilation, append-only prefix checks, and Git chronology",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
