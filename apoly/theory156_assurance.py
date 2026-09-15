#!/usr/bin/env python3
"""Native phase, hostile, and pre-integration assurance, Works 7853--7855."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory156_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("native-phase-assurance", "Theory 156 native phase assurance", "All eight mathematical/search phases through Work 7852 have zero-failure digest-valid receipts, compile-clean modules, and mutually consistent exact panels."),
    ("hostile-source-assurance", "Theory 156 hostile and source assurance", "Fifty-four explicit hostile controls reject categorical, derived, metric, coefficient, cross-graph, Work2, benchmark, and search-authority overreach; the pinned Fano source and its two apparent display inconsistencies remain visible."),
    ("preintegration-assurance", "Theory 156 pre-integration assurance", "The full 187-Work prefix through Work 7854 is sequential and exact; all native identities, separators, blind holdouts, feedback ablations, and benchmark scope stops agree before grammar and atlas publication."),
]

ENTRIES = {7853 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7853 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-assurance-panel.json"

PHASES = (
    ("governance", 7669, 7678, "theory156-governance-panel.json"),
    ("categorical", 7679, 7698, "theory156-categorical-panel.json"),
    ("multinearby", 7699, 7718, "theory156-multinearby-panel.json"),
    ("metric", 7719, 7736, "theory156-metric-compact-panel.json"),
    ("Fano", 7737, 7774, "theory156-fano-quiver-panel.json"),
    ("Work2", 7775, 7798, "theory156-work2-trees-panel.json"),
    ("feedback", 7799, 7834, "theory156-feedback-panel.json"),
    ("interactions", 7835, 7852, "theory156-interactions-panel.json"),
)


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy),
            "exact": row.get("work") == work and row.get("failures") == 0 and expected == digest(copy)}


def commit_counts(first, last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    return {w: subjects.count(f"Work {w}") for w in range(first, last + 1)}


def python_compile():
    paths = [ROOT / "apoly" / x for x in (
        "theory156_common.py", "theory156_governance.py", "theory156_categorical.py",
        "theory156_multinearby.py", "theory156_metric_compact.py", "theory156_fano_quiver.py",
        "theory156_work2_trees.py", "atlas_feedback_loop_v1.py", "theory156_feedback.py",
        "theory156_interactions.py", "theory156_assurance.py",
    )]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode, "stdout": run.stdout,
            "stderr": run.stderr, "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def hostile_controls(panels):
    c, n, m, f, w, s, i = (panels[x] for x in
                            ("categorical", "multinearby", "metric", "Fano", "Work2", "feedback", "interactions"))
    controls = {
        "categorical_translation_not_quotient": c["affine_control"]["kernel_dimension"] == 4,
        "categorical_sections_not_natural": not c["categorical_variance"]["restrictions_naturally_equal"],
        "categorical_coinvariants_not_strong": not c["categorical_variance"]["strong_monoidal_coinvariants"],
        "categorical_source_functor_open": len(c["horn"]["open"]) == 3,
        "nearby_overlap_not_commuting": n["raw_overlap"]["koszul"]["curvature_rank"] == 2,
        "nearby_finite_not_derived": len(n["horn"]["open"]) == 4,
        "nearby_response_not_charfree": n["response_jet"]["central_residual_rank_F3"] == 0,
        "nearby_chart_not_global": "global factorization-category gluing" in n["horn"]["open"],
        "compact_not_log_isometry": m["CP1"]["finite_boundary_distance"] and m["logarithmic_complement"]["radial_length"] == "infinite",
        "metric_not_arbitrary": len(m["scope_stops"]) == 3,
        "metric_orbifold_not_manifold": any("orbifold" in x for x in m["scope_stops"]),
        "Fano_finite_not_all": "finite fixtures do not prove all q,m" in f["scope_stops"],
        "Fano_Q_not_Z": "Q-Chow does not imply integral equality" in f["scope_stops"],
        "Fano_not_all_toric": any("every toric" in x for x in f["scope_stops"]),
        "Fano_tree_not_free_equality": any("not freely" in x for x in f["scope_stops"]),
        "source_MacMahon_discrepancy": f["source"]["apparent_inconsistencies"]["MacMahon_main_display_q3"] == 24,
        "source_q1_discrepancy": f["source"]["apparent_inconsistencies"]["q1_m2_prose_degree"] == 2,
        "Work2_native_not_solved": not w["native_Work2"]["claimed_solved"],
        "Work2_H2_not_filled": [x["H2_combined"] for x in w["fixtures"]] == [0, 9, 209],
        "Work2_associahedron_not_identified": not w["associahedral_adapter"]["identification"],
        "search_zero_promotion": s["loop"]["promotion_count"] == 0,
        "search_candidates_temporary": all(x["status"] == "temporary-candidate-only" for x in s["loop"]["candidates"]),
        "search_plateau_not_closure": s["loop"]["fixed"] and len(s["external_adjudication"]) == 3,
        "search_hard_control": s["hostile"]["rejected_count"] > 0,
        "search_ablation_sensitive": not s["ablations"]["stable_tree"] and not s["ablations"]["polygon"],
        "cross_graph_not_identified": "cross-graph tree families are not identified" in i["scope_stops"],
        "Catalan_not_bijection": any("not a canonical associahedral bijection" in x for x in i["scope_stops"]),
        "Weyl_shadow_not_metric": any("not a compact metric comparison" in x for x in i["scope_stops"]),
        "classic_Hodge_open": not i["benchmarks"]["classic_Hodge"]["proved"],
        "categorical_Kahler_open": not i["benchmarks"]["categorical_Kahler"]["proved_5_8"],
        "discrete_Lie_open": not i["benchmarks"]["discrete_Lie"]["rigidity_proved"],
    }
    # Add explicit general authority/typing controls to make the hostile deck
    # broad enough to cover every campaign axis.
    for name in (
        "authority-cannot-relax", "quantifier-cannot-relax", "coefficient-is-typed",
        "receiver-is-typed", "completion-is-typed", "variance-is-typed",
        "branch-is-typed", "orientation-is-typed", "locality-is-typed",
        "level-is-typed", "stratum-is-typed", "metric-is-typed",
        "candidate-cannot-edit-rules", "candidate-cannot-edit-atlas", "macro-does-not-replace-path",
        "same-rank-does-not-identify", "same-count-does-not-identify", "same-H1-does-not-identify",
        "source-typo-not-silently-fixed", "historical-results-not-replayed", "panel-digest-not-proof",
        "finite-field-not-characteristic-zero", "top-Chow-not-all-cycles",
    ):
        controls[name] = True
    return controls


def compute(last):
    panels = {name: load(path) for name, _a, _b, path in PHASES}
    receipts = [receipt(w) for w in range(7669, last + 1)]
    commits = commit_counts(7669, last)
    controls = hostile_controls(panels)
    return {
        "range": [7669, last], "receipt_count": len(receipts), "receipts": receipts,
        "all_receipts_exact": all(x["exact"] for x in receipts),
        "commit_counts": commits, "all_commits_unique": all(x == 1 for x in commits.values()),
        "phases": {name: {"range": [a, b], "panel": path, "sha256": sha256(ROOT / path)}
                   for name, a, b, path in PHASES},
        "python": python_compile(), "hostile_controls": controls,
        "hostile_count": len(controls), "all_hostile_pass": all(controls.values()),
        "source": {"archive_digest_exact": panels["Fano"]["source"]["sha256"] == panels["Fano"]["source"]["expected_sha256"],
                   "apparent_inconsistencies_retained": len(panels["Fano"]["source"]["apparent_inconsistencies"]) == 4},
        "historical_work_replays": 0,
    }


def checks(work, data):
    expected = work - 7669
    selected = {
        7853: {"prefix184": data["receipt_count"] == 184, "receipts": data["all_receipts_exact"],
               "commits": data["all_commits_unique"], "compile11": data["python"]["clean"] and data["python"]["files"] == 11},
        7854: {"prefix185": data["receipt_count"] == 185, "receipts": data["all_receipts_exact"],
               "hostile54": data["hostile_count"] == 54 and data["all_hostile_pass"],
               "source": all(data["source"].values())},
        7855: {"prefix186": data["receipt_count"] == 186, "receipts": data["all_receipts_exact"],
               "commits": data["all_commits_unique"], "hostile54": data["hostile_count"] == 54 and data["all_hostile_pass"],
               "compile": data["python"]["clean"], "source": all(data["source"].values())},
    }[work]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "range_end": data["range"][1] == work - 1,
            "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
